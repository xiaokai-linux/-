/**
 * 线性代数复习页 · 右侧 AI 助教抽屉
 *
 * 由三个复习页在 </body> 前用一行 <script src="_chat/panel.js" defer></script> 引入。
 * 抽屉里是一个 iframe，指向 DeepSeek 官方 chat-demo（React 组件）构建出来的聊天界面，
 * 所有网络请求都经过本机 _chat/server.mjs；Key 由后端加密保存，浏览器里没有明文。
 *
 * 通过 file:// 直接打开复习页也能用：会自动连 http://127.0.0.1:8099。
 * 手机：同一 Wi-Fi 下用 start-lan.cmd 启动，手机浏览器打开 http://电脑IP:8099/。
 */
;(function () {
  if (window.__dsaiPanelLoaded) return
  window.__dsaiPanelLoaded = true

  var DEFAULT_SERVER = 'http://127.0.0.1:8099'
  var STORE_KEY = 'dsai-panel-width'
  var SMALL = 560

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

  var coarsePointer = false
  try {
    coarsePointer = window.matchMedia('(pointer:coarse)').matches
  } catch (e) {}

  var state = { open: false, view: '', status: null, frameSrc: '', frameBase: '' }

  /* ---------------------------------------------------------------- 样式 */
  var css = [
    /* 胶囊按钮 */
    '.dsai-btn{position:fixed;right:22px;bottom:calc(84px + env(safe-area-inset-bottom,0px));z-index:640;display:flex;align-items:center;gap:8px;',
    'height:44px;padding:0 15px;border-radius:999px;cursor:pointer;font:600 13px/1 var(--sans,system-ui,sans-serif);',
    'letter-spacing:.02em;color:var(--ink,#22201d);background:var(--card,#fff);border:1px solid var(--line-2,#d9d2c3);',
    'box-shadow:0 10px 26px rgba(0,0,0,.14);transition:transform .16s ease,box-shadow .16s ease,border-color .16s;',
    'touch-action:manipulation;-webkit-tap-highlight-color:transparent;user-select:none}',
    '.dsai-btn:hover{transform:translateY(-2px);border-color:var(--red,#a8352a);box-shadow:0 14px 30px rgba(0,0,0,.18)}',
    '.dsai-btn:active{transform:scale(.97)}',
    '.dsai-btn .dot{width:8px;height:8px;border-radius:50%;background:var(--red,#a8352a);flex:0 0 auto}',
    '.dsai-btn[data-state="off"] .dot{background:#b9b2a4}',
    /* 遮罩 */
    '.dsai-scrim{position:fixed;inset:0;z-index:695;background:rgba(20,18,15,.26);opacity:0;pointer-events:none;transition:opacity .22s;',
    'touch-action:none;overscroll-behavior:contain}',
    '.dsai-scrim.open{opacity:1;pointer-events:auto}',
    /* 抽屉：手机上是整屏，桌面是右侧 440px */
    '.dsai-drawer{position:fixed;top:0;right:0;height:100vh;height:100dvh;width:440px;max-width:100vw;z-index:700;',
    'display:flex;flex-direction:column;box-sizing:border-box;background:var(--paper,#fbf9f4);color:var(--ink,#22201d);',
    'border-left:1px solid var(--line,#e4ded0);box-shadow:-24px 0 60px rgba(0,0,0,.18);',
    'padding-bottom:env(safe-area-inset-bottom,0px);overscroll-behavior:contain;',
    'transform:translateX(102%);transition:transform .26s cubic-bezier(.22,.61,.36,1)}',
    '.dsai-drawer.open{transform:none}',
    /* 顶栏 */
    '.dsai-drawer .hd{flex:0 0 auto;display:flex;align-items:center;gap:10px;padding:0 8px 0 16px;',
    'padding-top:env(safe-area-inset-top,0px);min-height:50px;box-sizing:border-box;',
    'border-bottom:1px solid var(--line,#e4ded0);background:color-mix(in srgb,var(--card,#fff) 88%,transparent)',
    ';backdrop-filter:blur(8px)}',
    '.dsai-drawer .ttl{font:700 14px/1.2 var(--sans,system-ui,sans-serif);display:flex;align-items:center;gap:8px;white-space:nowrap}',
    '.dsai-drawer .ttl i{width:8px;height:8px;border-radius:50%;background:var(--red,#a8352a);display:inline-block}',
    '.dsai-drawer .sub{font:400 11.5px/1.2 var(--sans,system-ui,sans-serif);color:var(--muted,#7c7466);',
    'white-space:nowrap;overflow:hidden;text-overflow:ellipsis;flex:1 1 auto}',
    '.dsai-drawer .ibtn{width:38px;height:38px;border-radius:9px;border:0;background:transparent;color:var(--muted,#7c7466);',
    'cursor:pointer;display:grid;place-items:center;font-size:16px;line-height:1;touch-action:manipulation;flex:0 0 auto}',
    '.dsai-drawer .ibtn:hover{background:var(--line,#e4ded0);color:var(--ink,#22201d)}',
    '.dsai-drawer .bd{flex:1 1 auto;min-height:0;position:relative;display:flex}',
    '.dsai-drawer iframe{flex:1 1 auto;width:100%;height:100%;border:0;background:var(--paper,#fbf9f4)}',
    '.dsai-drawer .grip{position:absolute;left:-3px;top:0;bottom:0;width:7px;cursor:col-resize;z-index:2}',
    /* 设置 / 离线面板 */
    '.dsai-pane{flex:1 1 auto;overflow:auto;-webkit-overflow-scrolling:touch;overscroll-behavior:contain;',
    'padding:20px 20px calc(26px + env(safe-area-inset-bottom,0px));font:400 14px/1.7 var(--sans,system-ui,sans-serif)}',
    '.dsai-pane h4{margin:0 0 6px;font:700 15px/1.4 var(--sans,system-ui,sans-serif)}',
    '.dsai-pane p{margin:0 0 14px;color:var(--muted,#7c7466);font-size:13px}',
    '.dsai-pane label{display:block;margin:16px 0 6px;font:600 12px/1.4 var(--sans,system-ui,sans-serif);color:var(--muted,#7c7466)}',
    '.dsai-field{position:relative;display:flex;align-items:center}',
    '.dsai-pane input{width:100%;box-sizing:border-box;padding:11px 12px;border-radius:9px;border:1px solid var(--line-2,#d9d2c3);',
    'background:var(--card,#fff);color:var(--ink,#22201d);font:400 13px/1.4 ui-monospace,monospace}',
    '.dsai-field input{padding-right:58px}',
    '.dsai-eye{position:absolute;right:6px;height:30px;padding:0 10px;border:0;border-radius:7px;background:transparent;',
    'color:var(--muted,#7c7466);font:600 12px/1 var(--sans,system-ui,sans-serif);cursor:pointer}',
    '.dsai-pane input:focus{outline:2px solid color-mix(in srgb,var(--red,#a8352a) 40%,transparent);outline-offset:1px}',
    '.dsai-adv{margin-top:12px}',
    '.dsai-adv summary{cursor:pointer;font:600 12px/1.6 var(--sans,system-ui,sans-serif);color:var(--muted,#7c7466);list-style:none}',
    '.dsai-adv summary::-webkit-details-marker{display:none}',
    '.dsai-adv summary::before{content:"＋ ";color:var(--faint,#a49b8b)}',
    '.dsai-adv[open] summary::before{content:"－ "}',
    '.dsai-chip{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:12px 0 4px;padding:10px 12px;',
    'border-radius:9px;background:color-mix(in srgb,var(--red,#a8352a) 8%,transparent);border:1px solid var(--line,#e4ded0)}',
    '.dsai-chip b{font:600 12.5px/1.4 ui-monospace,monospace;color:var(--ink,#22201d)}',
    '.dsai-chip span{font:400 11px/1.3 var(--sans,system-ui,sans-serif);color:var(--muted,#7c7466);white-space:nowrap}',
    '.dsai-row{display:flex;gap:8px;margin-top:18px;flex-wrap:wrap}',
    '.dsai-row button{flex:0 0 auto;min-height:40px;padding:9px 16px;border-radius:9px;cursor:pointer;',
    'font:600 13px/1 var(--sans,system-ui,sans-serif);touch-action:manipulation;',
    'border:1px solid var(--line-2,#d9d2c3);background:var(--card,#fff);color:var(--ink,#22201d)}',
    '.dsai-row button.pri{background:var(--red,#a8352a);border-color:var(--red,#a8352a);color:#fff}',
    '.dsai-row button:disabled{opacity:.5;cursor:not-allowed}',
    '.dsai-msg{margin-top:14px;font-size:12.5px;line-height:1.65;white-space:pre-wrap;word-break:break-word}',
    '.dsai-msg.ok{color:#20734a}.dsai-msg.bad{color:#a8352a}.dsai-msg.wait{color:var(--muted,#7c7466)}',
    '.dsai-code{font:400 12px/1.65 ui-monospace,monospace;background:var(--card,#fff);border:1px solid var(--line,#e4ded0);',
    'border-radius:8px;padding:10px 12px;margin:10px 0;overflow:auto;white-space:pre;-webkit-overflow-scrolling:touch}',
    '.dsai-tip{font-size:12px;color:var(--muted,#7c7466);line-height:1.7}',
    '.dsai-tip a{color:var(--red,#a8352a)}',
    /* 手机 */
    '@media (max-width:560px){',
    '.dsai-drawer{width:100%;border-left:0;box-shadow:none}',
    '.dsai-drawer .sub{display:none}',
    '.dsai-drawer .hd{padding-right:4px}',
    '.dsai-drawer .ibtn{width:42px;height:42px}',
    '.dsai-pane{padding:16px 16px calc(24px + env(safe-area-inset-bottom,0px))}',
    '.dsai-pane input{font-size:16px}',   /* 16px 才不会触发 iOS 聚焦缩放 */
    '.dsai-row button{flex:1 1 auto;min-height:44px;padding:10px 12px}',
    '.dsai-btn{right:12px;bottom:calc(74px + env(safe-area-inset-bottom,0px));height:42px;padding:0 13px;font-size:12.5px}',
    '}',
    '@media (pointer:coarse){.dsai-drawer .grip{display:none}}',
    '@media (max-height:430px){.dsai-btn{bottom:calc(16px + env(safe-area-inset-bottom,0px))}}',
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
    '<button class="ibtn" data-act="settings" title="API 设置" aria-label="API 设置">⚙</button>' +
    '<button class="ibtn" data-act="close" title="关闭 (Esc)" aria-label="关闭">✕</button></div>' +
    '<div class="bd"><div class="grip"></div><div class="dsai-pane" hidden></div>' +
    '<iframe class="dsai-frame" title="DeepSeek 对话" src="about:blank" loading="lazy" ' +
    'allow="clipboard-write; clipboard-read; microphone" hidden></iframe></div>' +
    '</aside>' +
    '<button class="dsai-btn" data-act="toggle" data-state="idle" title="打开 AI 助教 (Alt+J)" aria-expanded="false">' +
    '<span class="dot"></span><span>AI 助教</span></button>'
  document.body.appendChild(wrap)

  var drawer = wrap.querySelector('.dsai-drawer')
  var scrim = wrap.querySelector('.dsai-scrim')
  var pane = wrap.querySelector('.dsai-pane')
  var frame = wrap.querySelector('.dsai-frame')
  var btn = wrap.querySelector('.dsai-btn')

  /* ---------------------------------------------------------------- 地址 */
  function themeFrame() {
    var dark = document.documentElement.getAttribute('data-theme') === 'dark'
    return SERVER + '/chat/?theme=' + (dark ? 'dark' : 'light')
  }

  function openChat(options) {
    var base = themeFrame()
    var next = base
    // reset=1：清掉聊天界面里自己填过的 Key，重新用后端保存的那个
    if (options && options.reset) next = base + '&reset=1&t=' + Date.now()
    state.view = 'chat'
    state.frameBase = base
    pane.hidden = true
    frame.hidden = false
    if (next !== state.frameSrc) {
      state.frameSrc = next
      frame.src = next
    }
  }

  /* ---------------------------------------------------------------- 手机视口
   * iOS / Android 的地址栏、软键盘都会改变可见高度：跟随 visualViewport 调整抽屉，
   * 否则输入框会被键盘盖住。
   */
  function syncViewport() {
    var vv = window.visualViewport
    if (!state.open || !vv || window.innerWidth > SMALL) {
      drawer.style.height = ''
      drawer.style.top = ''
      return
    }
    drawer.style.height = Math.round(vv.height) + 'px'
    drawer.style.top = Math.round(vv.offsetTop) + 'px'
  }

  /* ---------------------------------------------------------------- 滚动锁 */
  var savedOverflow = ''
  function lockScroll() {
    savedOverflow = document.documentElement.style.overflow
    document.documentElement.style.overflow = 'hidden'
    document.body.style.overscrollBehavior = 'none'
  }
  function unlockScroll() {
    document.documentElement.style.overflow = savedOverflow || ''
    document.body.style.overscrollBehavior = ''
  }

  /* ---------------------------------------------------------------- 抽屉开关 */
  function setOpen(open) {
    if (state.open === open) return
    state.open = open
    drawer.classList.toggle('open', open)
    scrim.classList.toggle('open', open)
    drawer.setAttribute('aria-hidden', open ? 'false' : 'true')
    btn.setAttribute('aria-expanded', open ? 'true' : 'false')
    if (open) {
      lockScroll()
      if (!state.view || state.view === 'offline') void boot()
      // 关着的时候切了明暗主题：再打开时按新主题重新载入（会话历史在本地库里，不会丢）
      if (state.view === 'chat' && themeFrame() !== state.frameBase) openChat({})
      setTimeout(syncViewport, 0)
      var input = pane.querySelector('input')
      if (input) setTimeout(function () { input.focus() }, 300)
    } else {
      unlockScroll()
      drawer.style.height = ''
      drawer.style.top = ''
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
    if (act.dataset.act === 'settings') {
      if (!state.open) setOpen(true)
      return renderSetup('edit')
    }
    if (act.dataset.act === 'retry') return void boot()
  })

  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape' && state.open) setOpen(false)
    if (event.altKey && (event.key === 'j' || event.key === 'J')) {
      event.preventDefault()
      toggle()
    }
  })

  if (window.visualViewport) {
    window.visualViewport.addEventListener('resize', syncViewport)
    window.visualViewport.addEventListener('scroll', syncViewport)
  }
  window.addEventListener('resize', syncViewport)
  window.addEventListener('orientationchange', function () { setTimeout(syncViewport, 250) })

  // 记住用户拖出来的宽度（手机上不需要，整屏）
  try {
    var savedWidth = parseInt(localStorage.getItem(STORE_KEY) || '', 10)
    if (!coarsePointer && savedWidth >= 340) drawer.style.width = savedWidth + 'px'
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

  function renderLoading() {
    state.view = 'loading'
    showPane('<h4>连接本机服务…</h4><p>' + SERVER + '</p>')
  }

  function renderOffline() {
    state.view = 'offline'
    state.frameSrc = ''
    showPane(
      '<h4>后端还没启动</h4>' +
      '<p>聊天走本机服务 <b>' + SERVER + '</b>，Key 加密存在那里，所以每次打开都不用再填。</p>' +
      '<div class="dsai-code">双击 _chat\\start.cmd\n或：node server.mjs</div>' +
      '<p class="dsai-tip">启动后点下面的“重试”。<br>本面板只连本机 / 你的局域网，Key 不经过任何第三方。</p>' +
      '<div class="dsai-row"><button class="pri" data-act="retry">重试</button></div>'
    )
  }

  function renderSetup(mode) {
    state.view = 'setup'
    var status = state.status || {}
    var hasKey = Boolean(status.hasKey)
    var first = mode !== 'edit' || !hasKey
    var maskText = status.keyMask || ''
    var broken = Boolean(status.keyBroken)

    showPane(
      '<h4>' + (first ? '填一次 API Key' : 'API 设置') + '</h4>' +
      '<p>' + (first
        ? '只填一次：加密保存在本机，以后打开任何讲义都直接用。'
        : '已经加密保存，留空就是“不修改”。') + '</p>' +
      (hasKey
        ? '<div class="dsai-chip"><b data-role="mask">' + maskText + '</b><span>AES-256-GCM 加密 · 本机</span></div>'
        : '') +
      (broken
        ? '<div class="dsai-msg bad">保存的密文解不开（_chat\\data\\secret.key 丢了或被替换）。请重新填一次。</div>'
        : '') +
      '<label for="dsai-key">DeepSeek API Key</label>' +
      '<div class="dsai-field"><input id="dsai-key" type="password" data-field="key" inputmode="text" ' +
      'autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" ' +
      'placeholder="' + (hasKey ? 'sk-…（留空不改）' : 'sk-…') + '">' +
      '<button type="button" class="dsai-eye" data-act="eye" aria-label="显示或隐藏">显示</button></div>' +
      '<details class="dsai-adv"><summary>接口地址（一般不用改）</summary>' +
      '<input type="text" data-field="upstream" spellcheck="false" autocapitalize="off" ' +
      'value="' + (status.upstream || 'https://api.deepseek.com') + '"></details>' +
      '<div class="dsai-row">' +
      '<button class="pri" data-act="save"' + (hasKey ? '' : ' disabled') + '>' + (hasKey ? '保存新 Key' : '加密保存') + '</button>' +
      (hasKey ? '<button data-act="test">测试连接</button>' : '') +
      (hasKey ? '<button data-act="back">返回对话</button>' : '') +
      (hasKey ? '<button data-act="clear">清除</button>' : '') +
      '</div>' +
      '<div class="dsai-msg wait" data-role="msg">' + (first
        ? 'Key 在这里拿：platform.deepseek.com → API keys'
        : '要换 Key 就填新的再点“保存新 Key”。') + '</div>' +
      '<p class="dsai-tip">Key 只发给本机服务，加密后落盘；复习页的 JS 和聊天界面都拿不到明文。</p>'
    )

    var keyInput = pane.querySelector('[data-field="key"]')
    var upstreamInput = pane.querySelector('[data-field="upstream"]')
    var msg = pane.querySelector('[data-role="msg"]')
    var saveBtn = pane.querySelector('[data-act="save"]')

    function say(kind, text) {
      msg.className = 'dsai-msg ' + kind
      msg.textContent = text
    }

    var lastTestText = ''
    function testKey() {
      say('wait', '正在用 /models 验证 Key…')
      return fetch(API + '/test', {
        method: 'POST',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify({}),
      })
        .then(function (r) { return r.json() })
        .then(function (result) {
          if (result.ok) {
            lastTestText = '连接成功（' + result.ms + ' ms）' +
              (result.models && result.models.length ? '\n可用模型：' + result.models.join('、') : '')
            say('ok', lastTestText)
            return true
          }
          lastTestText = '验证失败' + (result.status ? '（HTTP ' + result.status + '）' : '') +
            '\n' + (result.message || 'Key 或网络有问题') + '\n（Key 已经保存了，改好再点“测试连接”）'
          say('bad', lastTestText)
          return false
        })
        .catch(function (error) {
          lastTestText = '请求失败：' + error.message
          say('bad', lastTestText)
          return false
        })
    }

    function save() {
      var data = { upstream: upstreamInput.value.trim() }
      if (keyInput.value.trim()) data.apiKey = keyInput.value.trim()
      if (!hasKey && !data.apiKey) {
        say('bad', '先粘贴 Key 再保存')
        return Promise.resolve(false)
      }
      saveBtn.disabled = true
      say('wait', '正在加密保存…')
      return fetch(API + '/config', {
        method: 'POST',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify(data),
      })
        .then(function (r) { return r.json() })
        .then(function (status) {
          state.status = status
          var chip = pane.querySelector('[data-role="mask"]')
          if (chip && status.keyMask) chip.textContent = status.keyMask
          if (!status.hasKey) {
            say('bad', '没保存成功：' + ((status.error && status.error.message) || '后端没返回 Key'))
            return false
          }
          say('ok', '已加密保存 ✓（AES-256-GCM），正在验证…')
          btn.dataset.state = 'on'
          keyInput.value = ''
          return testKey().then(function (ok) {
            if (ok) {
              setTimeout(function () { openChat({ reset: true }) }, 700)
              return ok
            }
            // 测试失败也要回到“已保存”的样子：显示新掩码、返回对话、测试连接
            renderSetup('edit')
            var next = pane.querySelector('[data-role="msg"]')
            if (next) {
              next.className = 'dsai-msg bad'
              next.textContent = lastTestText
            }
            return ok
          })
        })
        .catch(function (error) {
          say('bad', '保存失败：' + error.message + '\n后端启动了吗？')
          return false
        })
        .then(function (ok) {
          saveBtn.disabled = false
          return ok
        })
    }

    // 没有输入时禁用保存，避免点了没反应（第一次和“换 Key”都成立）
    function syncSave() {
      saveBtn.disabled = !keyInput.value.trim()
    }
    keyInput.addEventListener('input', syncSave)
    syncSave()
    keyInput.addEventListener('keydown', function (event) {
      if (event.key === 'Enter') {
        event.preventDefault()
        if (!saveBtn.disabled) void save()
      }
    })
    // 用 onclick 覆盖，避免重绘后重复绑定
    pane.onclick = function (event) {
      var act = event.target.closest('[data-act]')
      if (!act) return
      var name = act.dataset.act
      if (name === 'eye') {
        var show = keyInput.type === 'password'
        keyInput.type = show ? 'text' : 'password'
        act.textContent = show ? '隐藏' : '显示'
        keyInput.focus()
        return
      }
      if (name === 'back') return void openChat({})
      if (name === 'save') return void save()
      if (name === 'test') {
        act.disabled = true
        void testKey().then(function () { act.disabled = false })
      }
      if (name === 'clear') {
        act.disabled = true
        fetch(API + '/config', {
          method: 'POST',
          headers: { 'content-type': 'application/json' },
          body: JSON.stringify({ clearKey: true }),
        })
          .then(function (r) { return r.json() })
          .then(function (status) {
            state.status = status
            state.frameSrc = ''
            frame.src = 'about:blank'
            btn.dataset.state = 'off'
            renderSetup('first')
          })
          .catch(function () {
            act.disabled = false
            say('bad', '清除失败：后端没响应')
          })
      }
    }
  }

  /* ---------------------------------------------------------------- 启动 */
  function boot() {
    renderLoading()
    return fetch(API + '/status', { cache: 'no-store' })
      .then(function (response) {
        if (!response.ok) throw new Error('HTTP ' + response.status)
        return response.json()
      })
      .then(function (status) {
        state.status = status
        btn.dataset.state = status.hasKey ? 'on' : 'off'
        if (status.hasKey) openChat({})
        else renderSetup(status.keyBroken ? 'first' : 'first')
      })
      .catch(function () {
        btn.dataset.state = 'off'
        renderOffline()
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
