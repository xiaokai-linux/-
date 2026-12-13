#!/usr/bin/env node
/**
 * 线性代数复习页 · AI 助教 本地后端（零依赖，Node 18+）
 *
 * 做三件事：
 *   1) 保管 DeepSeek API Key（存在 _chat/data/config.json，权限 600，只有本机能读）
 *   2) 把 /models、/anthropic/*、/v1/* … 原样转发到 DeepSeek，代替浏览器直接带上 Key
 *   3) 顺便当静态服务器：/ 是导航页，/01_*.html 等是原来的复习页，/chat/ 是 DeepSeek 官方
 *      chat-demo 组件构建出的聊天界面（复习页右侧抽屉的 iframe 就指向它）
 *
 * 启动：node server.mjs        （或双击 start.cmd）
 */
import fs from 'node:fs'
import http from 'node:http'
import path from 'node:path'
import { spawn } from 'node:child_process'
import { Readable } from 'node:stream'
import { pipeline } from 'node:stream/promises'
import { fileURLToPath } from 'node:url'

const CHAT_DIR = path.dirname(fileURLToPath(import.meta.url))
const SITE_DIR = path.resolve(CHAT_DIR, '..')
const WEB_DIR = path.join(CHAT_DIR, 'web')
const DATA_DIR = path.join(CHAT_DIR, 'data')
const CONFIG_FILE = path.join(DATA_DIR, 'config.json')

const HOST = process.env.HOST || '127.0.0.1'
const PORT = Number(process.env.PORT || 8099)
const DEFAULT_UPSTREAM = 'https://api.deepseek.com'
const MAX_BODY = 40 * 1024 * 1024
/** 聊天界面里种下的占位令牌：见到它就把请求换成后端保存的真实 Key */
const PLACEHOLDER_TOKEN = 'local-proxy'

/* ------------------------------------------------------------------ 配置存取 */

const readConfig = () => {
  try {
    const raw = JSON.parse(fs.readFileSync(CONFIG_FILE, 'utf8'))
    return {
      upstream: typeof raw.upstream === 'string' && raw.upstream ? raw.upstream : DEFAULT_UPSTREAM,
      apiKey: typeof raw.apiKey === 'string' ? raw.apiKey : '',
      updatedAt: raw.updatedAt || 0,
    }
  } catch {
    return { upstream: DEFAULT_UPSTREAM, apiKey: '', updatedAt: 0 }
  }
}

const saveConfig = (next) => {
  fs.mkdirSync(DATA_DIR, { recursive: true, mode: 0o700 })
  const tmp = `${CONFIG_FILE}.tmp`
  fs.writeFileSync(tmp, JSON.stringify({ ...next, updatedAt: Date.now() }, null, 2), {
    mode: 0o600,
  })
  fs.renameSync(tmp, CONFIG_FILE)
  try {
    fs.chmodSync(CONFIG_FILE, 0o600)
  } catch {
    /* Windows 上 chmod 基本无效，忽略 */
  }
}

/** 只给前端看「有没有、长什么样」，永远不回传 Key 明文 */
const mask = (key) => {
  if (!key) return ''
  if (key.length <= 10) return '••••'
  return `${key.slice(0, 6)}••••${key.slice(-4)}`
}

const normalizeUpstream = (value) => {
  const text = String(value || '').trim().replace(/\/+$/, '')
  if (!/^https?:\/\/[^\s]+$/i.test(text)) return null
  return text
}

const statusPayload = () => {
  const config = readConfig()
  return {
    ok: true,
    hasKey: Boolean(config.apiKey),
    keyMask: mask(config.apiKey),
    upstream: config.upstream,
    updatedAt: config.updatedAt,
    appReady: fs.existsSync(path.join(WEB_DIR, 'index.html')),
    port: PORT,
  }
}

/* ------------------------------------------------------------------ 小工具 */

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.map': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.webp': 'image/webp',
  '.gif': 'image/gif',
  '.ico': 'image/x-icon',
  '.woff2': 'font/woff2',
  '.woff': 'font/woff',
  '.ttf': 'font/ttf',
  '.md': 'text/markdown; charset=utf-8',
  '.txt': 'text/plain; charset=utf-8',
}

const sendJson = (res, code, payload) => {
  const body = JSON.stringify(payload)
  res.writeHead(code, {
    'content-type': 'application/json; charset=utf-8',
    'content-length': Buffer.byteLength(body),
    'cache-control': 'no-store',
  })
  res.end(body)
}

const readBody = (req) =>
  new Promise((resolve, reject) => {
    const chunks = []
    let size = 0
    req.on('data', (chunk) => {
      size += chunk.length
      if (size > MAX_BODY) {
        reject(Object.assign(new Error('body_too_large'), { status: 413 }))
        req.destroy()
        return
      }
      chunks.push(chunk)
    })
    req.on('end', () => resolve(Buffer.concat(chunks)))
    req.on('error', reject)
  })

const readJsonBody = async (req) => {
  const buffer = await readBody(req)
  if (!buffer.length) return {}
  try {
    const value = JSON.parse(buffer.toString('utf8'))
    return value && typeof value === 'object' ? value : {}
  } catch {
    throw Object.assign(new Error('invalid_json'), { status: 400 })
  }
}

/** 只允许站点目录里的文件，挡住 ../ 之类的路径穿越 */
const resolveIn = (dir, urlPath) => {
  const decoded = decodeURIComponent(urlPath).replace(/^\/+/, '')
  const full = path.resolve(dir, decoded)
  const base = path.resolve(dir) + path.sep
  if (full !== path.resolve(dir) && !full.startsWith(base)) return null
  return full
}

const serveFile = (req, res, file, { cacheable = true } = {}) => {
  let stat
  try {
    stat = fs.statSync(file)
  } catch {
    return false
  }
  if (stat.isDirectory()) return false
  const etag = `W/"${stat.size}-${Number(stat.mtimeMs).toString(36)}"`
  if (req.headers['if-none-match'] === etag) {
    res.writeHead(304, { etag })
    res.end()
    return true
  }
  res.writeHead(200, {
    'content-type': MIME[path.extname(file).toLowerCase()] || 'application/octet-stream',
    'content-length': stat.size,
    etag,
    // 页面本体（讲义、练习）常改，聊天前端带 hash 可以放心缓存
    'cache-control': cacheable ? 'public, max-age=31536000, immutable' : 'no-cache',
  })
  if (req.method === 'HEAD') {
    res.end()
    return true
  }
  fs.createReadStream(file).pipe(res)
  return true
}

/* ------------------------------------------------------------------ 转发代理 */

/** 与 DeepSeek 官方 chat-demo 里的转发白名单保持一致 */
const PROXY_PREFIXES = ['/models', '/anthropic/', '/v1/', '/beta/', '/chat/completions', '/user/balance']

const isProxyPath = (pathname) =>
  PROXY_PREFIXES.some(
    (prefix) => pathname === prefix.replace(/\/$/, '') || pathname.startsWith(prefix)
  )

/** 不转发给上游的请求头（逐跳头 + 客户端的假 Key） */
const SKIP_REQUEST_HEADERS = new Set([
  'host',
  'connection',
  'keep-alive',
  'proxy-authenticate',
  'proxy-authorization',
  'te',
  'trailer',
  'transfer-encoding',
  'upgrade',
  'content-length',
  'accept-encoding',
  'origin',
  'referer',
  'cookie',
  'authorization',
  'x-api-key',
])

/** 不转发回浏览器的响应头（长度/编码由我们自己算） */
const SKIP_RESPONSE_HEADERS = new Set([
  'content-length',
  'content-encoding',
  'connection',
  'keep-alive',
  'transfer-encoding',
  'set-cookie',
  'strict-transport-security',
])

const proxy = async (req, res, url) => {
  const config = readConfig()
  /**
   * 浏览器默认带的是占位令牌 local-proxy，这时用后端保存的 Key；
   * 如果用户在聊天界面的「设置」里自己填了 Key，就优先用他自己填的（不覆盖他的操作）。
   */
  const clientToken = (() => {
    const headerKey = req.headers['x-api-key']
    if (typeof headerKey === 'string' && headerKey.trim()) return headerKey.trim()
    const auth = req.headers.authorization
    const match = typeof auth === 'string' ? /^bearer\s+(.+)$/i.exec(auth.trim()) : null
    return match ? match[1].trim() : ''
  })()
  const apiKey = clientToken && clientToken !== PLACEHOLDER_TOKEN ? clientToken : config.apiKey

  if (!apiKey) {
    return sendJson(res, 503, {
      error: { type: 'not_configured', message: '本地后端还没有保存 API Key，请在右侧面板里先填写' },
    })
  }

  const headers = {}
  for (const [name, value] of Object.entries(req.headers)) {
    if (value === undefined || SKIP_REQUEST_HEADERS.has(name)) continue
    headers[name] = Array.isArray(value) ? value.join(', ') : value
  }
  headers.authorization = `Bearer ${apiKey}`
  headers['accept-encoding'] = 'identity'
  const wantsAnthropicHeader = typeof req.headers['x-api-key'] === 'string'
  if (wantsAnthropicHeader) headers['x-api-key'] = apiKey

  const hasBody = !['GET', 'HEAD', 'OPTIONS'].includes(req.method || 'GET')
  let body
  if (hasBody) {
    try {
      body = await readBody(req)
    } catch (error) {
      if (error.status === 413) return sendJson(res, 413, { error: { message: '请求体过大' } })
      throw error
    }
  }

  const controller = new AbortController()
  const abort = () => {
    if (!res.writableEnded) controller.abort()
  }
  req.on('aborted', abort)
  res.on('close', abort)

  let upstream
  try {
    upstream = await fetch(`${config.upstream}${url.pathname}${url.search}`, {
      method: req.method,
      headers,
      body: hasBody ? body : undefined,
      signal: controller.signal,
      redirect: 'manual',
    })
  } catch (error) {
    if (controller.signal.aborted) return res.destroy()
    console.error('[proxy] 连不上上游:', error.message)
    return sendJson(res, 502, {
      error: { type: 'upstream_unreachable', message: `无法连接 ${config.upstream}` },
    })
  }

  res.statusCode = upstream.status
  for (const [name, value] of upstream.headers) {
    if (!SKIP_RESPONSE_HEADERS.has(name)) res.setHeader(name, value)
  }
  // SSE 必须逐帧透传，别让任何中间层攒着
  res.setHeader('x-accel-buffering', 'no')
  if (!res.hasHeader('cache-control')) res.setHeader('cache-control', 'no-store')
  res.flushHeaders?.()

  if (!upstream.body) {
    res.end()
    return
  }
  try {
    await pipeline(Readable.fromWeb(upstream.body), res)
  } catch {
    res.destroy()
  }
}

/* ------------------------------------------------------------------ 路由 */

const handleApi = async (req, res, url) => {
  // 也允许用 file:// 直接打开复习页时跨域访问本机接口（仅本机监听，无需鉴权）
  res.setHeader('access-control-allow-origin', '*')
  res.setHeader('access-control-allow-headers', 'content-type')
  res.setHeader('access-control-allow-methods', 'GET, POST, OPTIONS')
  if (req.method === 'OPTIONS') {
    res.writeHead(204)
    return res.end()
  }

  if (url.pathname === '/api/status' && req.method === 'GET') {
    return sendJson(res, 200, statusPayload())
  }

  if (url.pathname === '/api/config' && req.method === 'POST') {
    const body = await readJsonBody(req)
    const current = readConfig()
    const next = { ...current }

    if (body.upstream !== undefined) {
      const upstream = normalizeUpstream(body.upstream)
      if (!upstream) return sendJson(res, 400, { error: { message: '接口地址必须以 http:// 或 https:// 开头' } })
      next.upstream = upstream
    }
    if (typeof body.apiKey === 'string' && body.apiKey.trim()) {
      next.apiKey = body.apiKey.trim()
    }
    if (body.clearKey === true) next.apiKey = ''

    saveConfig(next)
    return sendJson(res, 200, statusPayload())
  }

  // 用 /models 验一下 Key 是否可用（不产生费用）
  if (url.pathname === '/api/test' && req.method === 'POST') {
    const body = await readJsonBody(req)
    const config = readConfig()
    const apiKey = (typeof body.apiKey === 'string' && body.apiKey.trim()) || config.apiKey
    const upstream = normalizeUpstream(body.upstream) || config.upstream
    if (!apiKey) return sendJson(res, 400, { ok: false, message: '还没有填写 API Key' })

    const started = Date.now()
    try {
      const response = await fetch(`${upstream}/models`, {
        headers: { authorization: `Bearer ${apiKey}`, accept: 'application/json' },
        signal: AbortSignal.timeout(15000),
      })
      const text = await response.text()
      let models = []
      try {
        const parsed = JSON.parse(text)
        models = (parsed.data || []).map((item) => item.id).filter(Boolean)
      } catch {
        /* 非 JSON 就原样返回片段 */
      }
      return sendJson(res, 200, {
        ok: response.ok,
        status: response.status,
        ms: Date.now() - started,
        models,
        message: response.ok ? '' : text.slice(0, 300),
      })
    } catch (error) {
      return sendJson(res, 200, { ok: false, ms: Date.now() - started, message: error.message })
    }
  }

  return sendJson(res, 404, { error: { message: '接口不存在' } })
}

const handler = async (req, res) => {
  const url = new URL(req.url || '/', `http://${req.headers.host || 'localhost'}`)
  const pathname = url.pathname

  if (pathname === '/healthz') return sendJson(res, 200, { ok: true, name: 'la-chat-server' })

  if (pathname.startsWith('/api/')) {
    try {
      return await handleApi(req, res, url)
    } catch (error) {
      if (error.status === 400) return sendJson(res, 400, { error: { message: '请求体不是合法 JSON' } })
      if (error.status === 413) return sendJson(res, 413, { error: { message: '请求体过大' } })
      console.error('[api]', error)
      return sendJson(res, 500, { error: { message: error.message } })
    }
  }

  // 聊天接口是 POST，所以先转发、再做「静态资源只读」的限制
  if (isProxyPath(pathname)) {
    return proxy(req, res, url)
  }

  if (req.method !== 'GET' && req.method !== 'HEAD') {
    return sendJson(res, 405, { error: { message: '静态资源只支持 GET' } })
  }

  // 聊天前端（官方 chat-demo 构建产物）
  if (pathname === '/chat' || pathname.startsWith('/chat/')) {
    const rel = pathname === '/chat' ? '/' : pathname.slice('/chat'.length)
    const file = resolveIn(WEB_DIR, rel === '/' ? '/index.html' : rel)
    if (file && serveFile(req, res, file)) return
    if (pathname === '/chat/') return sendJson(res, 503, { error: { message: '聊天前端还没构建：请运行 pnpm build 后复制 dist 到 _chat/web' } })
    res.writeHead(404, { 'content-type': 'text/plain; charset=utf-8' })
    return res.end('404')
  }

  if (pathname === '/') {
    if (serveFile(req, res, path.join(CHAT_DIR, 'landing.html'), { cacheable: false })) return
  }

  // 复习页本体：只放行白名单后缀，避免把 .git 之类暴露出去
  const ext = path.extname(pathname).toLowerCase()
  if (['.html', '.md', '.css', '.js', '.png', '.jpg', '.jpeg', '.svg', '.webp', '.woff2'].includes(ext)) {
    const file = resolveIn(SITE_DIR, pathname)
    if (file && serveFile(req, res, file, { cacheable: false })) return
  }

  res.writeHead(404, { 'content-type': 'text/plain; charset=utf-8' })
  res.end('404 Not Found')
}

const server = http.createServer((req, res) => {
  handler(req, res).catch((error) => {
    console.error('[server]', error)
    if (!res.headersSent) {
      res.writeHead(500, { 'content-type': 'text/plain; charset=utf-8' })
    }
    res.end('500')
  })
})

server.listen(PORT, HOST, () => {
  const config = readConfig()
  const url = `http://${HOST === '0.0.0.0' ? '127.0.0.1' : HOST}:${PORT}/`
  console.log('')
  console.log('  线性代数 · AI 助教 本地服务已启动')
  console.log(`  打开： ${url}`)
  console.log(`  密钥： ${config.apiKey ? `已保存 ${mask(config.apiKey)}` : '尚未填写（页面右侧抽屉里填）'}`)
  console.log(`  上游： ${config.upstream}`)
  console.log(`  聊天前端： ${fs.existsSync(path.join(WEB_DIR, 'index.html')) ? '已就绪' : '未构建'}`)
  console.log('  Ctrl+C 停止')
  console.log('')

  // start.cmd 传 --open 时顺手把浏览器叫起来
  if (process.argv.includes('--open')) {
    setTimeout(() => {
      const command =
        process.platform === 'win32' ? ['cmd', ['/c', 'start', '', url]] : ['xdg-open', [url]]
      try {
        spawn(command[0], command[1], { detached: true, stdio: 'ignore' }).unref()
      } catch {
        /* 打不开就算了，控制台里有地址 */
      }
    }, 400)
  }
})
