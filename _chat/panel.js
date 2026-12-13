/**
 * 线性代数复习页 · 右侧 AI 助教抽屉
 *
 * 由三个复习页在 </body> 前用一行 <script src="_chat/panel.js" defer></script> 引入。
 * 抽屉里是一个 iframe，指向 DeepSeek 官方 chat-demo（React 组件）构建出来的聊天界面，
 * 所有网络请求都经过本机 _chat/server.mjs，Key 只存在后端，浏览器里没有明文。
 *
 * 通过 file:// 直接打开复习页也能用：会自动连 http://127.0.0.1:8099。
 */
;(function () {
  if (window.__dsaiPanelLoaded) return
  window.__dsaiPanelLoaded = true

  var DEFAULT_SERVER = 'http://127.0.0.1:8099'
  var STORE_KEY = 'dsai-panel-width'

  var self = document.currentScript
  var scriptUrl = null
  try {
    scriptUrl = self && self.src ? new URL(self.src, location.href) : null
  } catch (e) {}
  var isHttpPage = location.protocol === 'http:' || location.protocol === 'https:'
  var SERVER = String(
    window.DSAI_SERVER || (isHttpPage && scriptUrl ? scriptUrl.origin : DEFAULT_SERVER)
  ).replace(/\/+$/, '')
  var API = SERVER + '/api'
  /** 聊天界面跟着复习页的明暗走：theme=dark/light 由内嵌的启动脚本写进 localStorage */
  function frameUrl() {
    var dark = document.documentElement.getAttribute('data-theme') === 'dark'
    return SERVER + '/chat/?theme=' + (dark ? 'dark' : 'light')
  }

  var state = { open: false, view: '', status: null, frameLoaded: false, frameSrc: '' }

  /* ---------------------------------------------------------------- 样式 */
  var css = [
    '.dsai-btn{position:fixed;right:22px;bottom:84px;z-index:640;display:flex;align-items:center;gap:8px;',
    'height:44px;padding:0 15px;border-radius:999px;cursor:pointer;font:600 13px/1 var(--sans,system-ui,sans-serif);',
    'letter-spacing:.02em;color:var(--ink,#22201d);background:var(--card,#fff);border:1px solid var(--line-2,#d9d2c3);',
    'box-shadow:0 10px 26px rgba(0,0,0,.14);transition:transform .16s ease,box-shadow .16s ease,border-color .16s}',
    '.dsai-btn:hover{transform:translateY(-2px);border-color:var(--red,#a8352a);box-shadow:0 14px 30px rgba(0,0,0,.18)}',
    '.dsai-btn .dot{width:8px;height:8px;border-radius:50%;background:var(--red,#a8352a);flex:0 0 auto}',
    '.dsai-btn[data-state="off"] .dot{background:#b9b2a4}',
    '.dsai-scrim{position:fixed;inset:0;z-index:695;background:rgba(20,18,15,.26);opacity:0;pointer-events:none;transition:opacity .22s}',
    '.dsai-scrim.open{opacity:1;pointer-events:auto}',
    '.dsai-drawer{position:fixed;top:0;right:0;height:100dvh;height:100vh;width:440px;max-width:100vw;z-index:700;',
    'display:flex;flex-direction:column;background:var(--paper,#fbf9f4);color:var(--ink,#22201d);',
    'border-left:1px solid var(--line,#e4ded0);box-shadow:-24px 0 60px rgba(0,0,0,.18);',
    'transform:translateX(102%);transition:transform .26s cubic-bezier(.22,.61,.36,1)}',
    '.dsai-drawer.open{transform:none}',
    '.dsai-drawer .hd{flex:0 0 auto;height:50px;display:flex;align-items:center;gap:10px;padding:0 10px 0 16px;',
    'border-bottom:1px solid var(--line,#e4ded0);background:color-mix(in srgb,var(--card,#fff) 88%,transparent);backdrop-filter:blur(8px)}',
    '.dsai-drawer .ttl{font:700 14px/1.2 var(--sans,system-ui,sans-serif);display:flex;align-items:center;gap:8px;white-space:nowrap}',
    '.dsai-drawer .ttl i{width:8px;height:8px;border-radius:50%;background:var(--red,#a8352a);display:inline-block}',
    '.dsai-drawer .sub{font:400 11.5px/1.2 var(--sans,system-ui,sans-serif);color:var(--muted,#7c7466);',
    'white-space:nowrap;overflow:hidden;text-overflow:ellipsis;flex:1 1 auto}',
    '.dsai-drawer .ibtn{width:32px;height:32px;border-radius:8px;border:0;background:transparent;color:var(--muted,#7c7466);',
    'cursor:pointer;display:grid;place-items:center;font-size:16px;line-height:1}',
    '.dsai-drawer .ibtn:hover{background:var(--line,#e4ded0);color:var(--ink,#22201d)}',
    '.dsai-drawer .bd{flex:1 1 auto;min-height:0;position:relative;display:flex}',
    '.dsai-drawer iframe{flex:1 1 auto;width:100%;height:100%;border:0;background:var(--paper,#fbf9f4)}',
    '.dsai-drawer .grip{position:absolute;left:-3px;top:0;bottom:0;width:7px;cursor:col-resize;z-index:2}',
    '.dsai-pane{flex:1 1 auto;overflow:auto;padding:20px 20px 26px;font:400 14px/1.7 var(--sans,system-ui,sans-serif)}',
    '.dsai-pane h4{margin:0 0 6px;font:700 15px/1.4 var(--sans,system-ui,sans-serif)}',
    '.dsai-pane p{margin:0 0 14px;color:var(--muted,#7c7466);font-size:13px}',
    '.dsai-pane label{display:block;margin:14px 0 6px;font:600 12px/1.4 var(--sans,system-ui,sans-serif);color:var(--muted,#7c7466)}',
    '.dsai-pane input{width:100%;box-sizing:border-box;padding:9px 11px;border-radius:8px;border:1px solid var(--line-2,#d9d2c3);',
    'background:var(--card,#fff);color:var(--ink,#22201d);font:400 13px/1.4 ui-monospace,monospace}',
    '.dsai-pane input:focus{outline:2px solid color-mix(in srgb,var(--red,#a8352a) 40%,transparent);outline-offset:1px}',
    '.dsai-row{display:flex;gap:8px;margin-top:18px;flex-wrap:wrap}',
    '.dsai-row button{flex:0 0 auto;padding:9px 16px;border-radius:8px;cursor:pointer;font:600 13px/1 var(--sans,system-ui,sans-serif);',
    'border:1px solid var(--line-2,#d9d2c3);background:var(--card,#fff);color:var(--ink,#22201d)}',
    '.dsai-row button.pri{background:var(--red,#a8352a);border-color:var(--red,#a8352a);color:#fff}',
    '.dsai-row button:disabled{opacity:.55;cursor:progress}',
    '.dsai-msg{margin-top:14px;font-size:12.5px;line-height:1.6;white-space:pre-wrap;word-break:break-all}',
    '.dsai-msg.ok{color:#20734a}.dsai-msg.bad{color:#a8352a}.dsai-msg.wait{color:var(--muted,#7c7466)}',
    '.dsai-code{font:400 12px/1.6 ui-monospace,monospace;background:var(--card,#fff);border:1px solid var(--line,#e4ded0);',
    'border-radius:8px;padding:10px 12px;margin:10px 0;overflow:auto;white-space:pre}',
    '.dsai-tip{font-size:12px;color:var(--muted,#7c7466);line-height:1.7}',
    '.dsai-tip a{color:var(--red,#a8352a)}',
    '@media (max-width:520px){.dsai-drawer{width:100%}.dsai-btn{right:14px;bottom:74px;height:40px;padding:0 13px;font-size:12.5px}}',
  ].join('')

  var style = document.createElement('style')
  style.textContent = css
  document.head.appendChild(style)

  /* ---------------------------------------------------------------- 结构 */
  var wrap = document.createElement('div')
  wrap.className = 'dsai-wrap'
  wrap.innerHTML =
    '<div class="dsai-scrim" data-act="close"></div>' +
    '<aside class="dsai-drawer" role="dialog" aria-label="AI 助教" aria-hidden="true">' +
    '<div class="hd"><div class="ttl"><i></i>AI 助教</div><div class="sub">随时问 · 复习页旁的 DeepSeek</div>' +
    '<button class="ibtn" data-act="settings" title="API 设置">⚙</button>' +
    '<button class="ibtn" data-act="close" title="关闭 (Esc)">✕</button></div>' +
    '<div class="bd"><div class="grip"></div><div class="dsai-pane" hidden></div>' +
    '<iframe class="dsai-frame" title="DeepSeek 对话" src="about:blank" loading="lazy" ' +
    'allow="clipboard-write; clipboard-read; microphone" hidden></iframe></div>' +
    '</aside>' +
    '<button class="dsai-btn" data-act="toggle" data-state="idle" title="打开 AI 助教 (Alt+J)">' +
    '<span class="dot"></span><span>AI 助教</span></button>'
  document.body.appendChild(wrap)

  var drawer = wrap.querySelector('.dsai-drawer')
  var scrim = wrap.querySelector('.dsai-scrim')
  var pane = wrap.querySelector('.dsai-pane')
  var frame = wrap.querySelector('.dsai-frame')
  var btn = wrap.querySelector('.dsai-btn')

  /* ---------------------------------------------------------------- 抽屉开关 */
  function setOpen(open) {
    state.open = open
    drawer.classList.toggle('open', open)
    scrim.classList.toggle('open', open)
    drawer.setAttribute('aria-hidden', open ? 'false' : 'true')
    if (open && (!state.view || state.view === 'offline')) void boot()
    // 关着的时候切了明暗主题：再打开时按新主题重新载入（会话历史在本地库里，不会丢）
    if (open && state.view === 'chat' && state.frameSrc && state.frameSrc !== frameUrl()) {
      state.frameSrc = frameUrl()
      frame.src = state.frameSrc
    }
    if (open) {
      var input = pane.querySelector('input')
      if (input) setTimeout(function () { input.focus() }, 280)
    }
  }

  function toggle() {
    setOpen(!state.open)
  }

  wrap.addEventListener('click', function (event) {
    var act = event.target.closest('[data-act]')
    if (!act) return
    if (act.dataset.act === 'toggle') return toggle()
    if (act.dataset.act === 'close') return setOpen(false)
    if (act.dataset.act === 'settings') return showSetup('edit')
  })

  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape' && state.open) setOpen(false)
    if (event.altKey && (event.key === 'j' || event.key === 'J')) {
      event.preventDefault()
      toggle()
    }
  })

  // 记住用户拖出来的宽度
  try {
    var savedWidth = parseInt(localStorage.getItem(STORE_KEY) || '', 10)
    if (savedWidth >= 340) drawer.style.width = savedWidth + 'px'
  } catch (e) {}

  ;(function enableResize() {
    var grip = wrap.querySelector('.grip')
    var dragging = false
    grip.addEventListener('mousedown', function (event) {
      dragging = true
      event.preventDefault()
      document.body.style.userSelect = 'none'
    })
    window.addEventListener('mousemove', function (event) {
      if (!dragging) return
      var width = Math.min(Math.max(window.innerWidth - event.clientX, 340), Math.min(760, window.innerWidth))
      drawer.style.width = width + 'px'
    })
    window.addEventListener('mouseup', function () {
      if (!dragging) return
      dragging = false
      document.body.style.userSelect = ''
      try { localStorage.setItem(STORE_KEY, String(parseInt(drawer.style.width, 10) || 440)) } catch (e) {}
    })
  })()

  /* ---------------------------------------------------------------- 视图 */
  function showPane(html) {
    pane.innerHTML = html
    pane.hidden = false
    frame.hidden = true
  }

  function showFrame() {
    state.view = 'chat'
    pane.hidden = true
    frame.hidden = false
    if (!state.frameLoaded) {
      state.frameSrc = frameUrl()
      frame.src = state.frameSrc
      state.frameLoaded = true
    }
  }

  function showOffline() {
    state.view = 'offline'
    showPane(
      '<h4>后端还没启动</h4>' +
      '<p>聊天走本机服务 <b>' + SERVER + '</b>，Key 存在那里，所以每次打开都不用再填。</p>' +
      '<div class="dsai-code">cd "线性代数 - 副本\\_chat"\nnode server.mjs</div>' +
      '<p class="dsai-tip">或双击 <b>_chat\\start.cmd</b>。启动后这里点“重试”。<br>' +
      '本面板只能连本机：Key 不经过任何第三方。</p>' +
      '<div class="dsai-row"><button class="pri" data-act="retry">重试</button>' +
      '<button data-act="settings">手动填 Key</button></div>'
    )
    pane.querySelector('[data-act="retry"]').addEventListener('click', function () { void boot() })
  }

  function showSetup(mode) {
    state.view = 'setup'
    var status = state.status || {}
    var hasKey = Boolean(status.hasKey)
    showPane(
      '<h4>' + (mode === 'edit' ? 'API 设置' : '先填一次 API Key') + '</h4>' +
      '<p>只填一次，保存在本机 <b>_chat\\data\\config.json</b>（权限 600），以后打开页面直接用。</p>' +
      '<label>DeepSeek API Key' + (hasKey ? '（已保存 ' + status.keyMask + '，留空表示不修改）' : '') + '</label>' +
      '<input type="password" data-field="key" autocomplete="off" spellcheck="false" placeholder="' +
      (hasKey ? 'sk-...（留空不修改）' : 'sk-...') + '">' +
      '<label>接口地址</label>' +
      '<input type="text" data-field="upstream" spellcheck="false" value="' +
      (status.upstream || 'https://api.deepseek.com') + '">' +
      '<div class="dsai-row"><button class="pri" data-act="save-test">保存并测试</button>' +
      '<button data-act="test">仅测试</button>' +
      (hasKey ? '<button data-act="clear">清除已存 Key</button>' : '') +
      (hasKey ? '<button data-act="back">返回对话</button>' : '') +
      '</div>' +
      '<div class="dsai-msg wait" data-role="msg">在第 1 步填 Key：platform.deepseek.com → API keys</div>' +
      '<p class="dsai-tip">Key 只发给本机服务，再由它转发给 DeepSeek；复习页的 JS 拿不到明文。</p>'
    )

    var keyInput = pane.querySelector('[data-field="key"]')
    var upstreamInput = pane.querySelector('[data-field="upstream"]')
    var msg = pane.querySelector('[data-role="msg"]')

    function say(kind, text) {
      msg.className = 'dsai-msg ' + kind
      msg.textContent = text
    }

    function payload() {
      var data = {}
      if (keyInput.value.trim()) data.apiKey = keyInput.value.trim()
      data.upstream = upstreamInput.value.trim()
      return data
    }

    function test(options) {
      say('wait', '正在用 /models 验证 Key…')
      return fetch(API + '/test', {
        method: 'POST',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify(options || {}),
      })
        .then(function (r) { return r.json() })
        .then(function (result) {
          if (result.ok) {
            say('ok', '连接成功（' + result.ms + ' ms）' + (result.models && result.models.length ? '\n可用模型：' + result.models.join('、') : ''))
            return true
          }
          say('bad', '验证失败' + (result.status ? '（HTTP ' + result.status + '）' : '') + '\n' + (result.message || 'Key 或网络有问题'))
          return false
        })
        .catch(function (error) {
          say('bad', '请求失败：' + error.message)
          return false
        })
    }

    // 每次重绘都会换掉整块内容，用 onclick 覆盖而不是 addEventListener，避免重复绑定
    pane.onclick = function (event) {
      var act = event.target.closest('[data-act]')
      if (!act) return
      var name = act.dataset.act
      if (name === 'back') {
        showFrame()
        return
      }
      if (name === 'test') {
        act.disabled = true
        void test(payload()).then(function () { act.disabled = false })
      }
      if (name === 'save-test') {
        act.disabled = true
        var data = payload()
        fetch(API + '/config', {
          method: 'POST',
          headers: { 'content-type': 'application/json' },
          body: JSON.stringify(data),
        })
          .then(function (r) { return r.json() })
          .then(function (status) {
            state.status = status
            if (!status.hasKey) return false
            return test({})
          })
          .then(function (ok) {
            act.disabled = false
            if (ok) {
              state.frameLoaded = false
              btn.dataset.state = 'on'
              setTimeout(showFrame, 600)
            }
          })
          .catch(function (error) {
            act.disabled = false
            say('bad', '保存失败：' + error.message)
          })
      }
      if (name === 'clear') {
        fetch(API + '/config', {
          method: 'POST',
          headers: { 'content-type': 'application/json' },
          body: JSON.stringify({ clearKey: true, upstream: upstreamInput.value.trim() }),
        })
          .then(function (r) { return r.json() })
          .then(function (status) {
            state.status = status
            state.frameLoaded = false
            frame.src = 'about:blank'
            btn.dataset.state = 'off'
            showSetup('edit')
          })
      }
    }
  }

  /* ---------------------------------------------------------------- 启动 */
  function boot() {
    state.view = 'loading'
    showPane('<h4>连接本机服务…</h4><p>' + SERVER + '</p>')
    return fetch(API + '/status', { cache: 'no-store' })
      .then(function (response) {
        if (!response.ok) throw new Error('HTTP ' + response.status)
        return response.json()
      })
      .then(function (status) {
        state.status = status
        btn.dataset.state = status.hasKey ? 'on' : 'off'
        if (status.hasKey) showFrame()
        else showSetup('first')
      })
      .catch(function () {
        btn.dataset.state = 'off'
        showOffline()
      })
  }

  // 提前探一下后端，好让按钮上的小圆点反映状态（不阻塞页面）
  setTimeout(function () {
    fetch(API + '/status', { cache: 'no-store' })
      .then(function (r) { return r.json() })
      .then(function (status) {
        state.status = status
        btn.dataset.state = status.hasKey ? 'on' : 'off'
      })
      .catch(function () {
        btn.dataset.state = 'off'
        btn.title = '本机服务未启动，点这里查看办法'
      })
  }, 400)
})()
