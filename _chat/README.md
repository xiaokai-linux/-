# AI 助教 · 复习页右侧抽屉

三份讲义页面右侧多了一个「AI 助教」抽屉：点右下角胶囊按钮（或按 `Alt` + `J`）就能随时提问，
回答支持公式（KaTeX）、代码、表格、思维导图（Mermaid），和题目一起看很顺手。

- 聊天界面是 **DeepSeek 官方开源 demo `chat-demo-mobile` 的 React 组件原样构建**，没有重写一套。
- **API Key 只存一次、且加密保存**：浏览器里没有明文，之后打开任何讲义都不用再填。
- **手机上也能用**：抽屉在手机上是整屏，跟随软键盘调整，不吃 iOS 安全区。

---

## 快速开始

### 电脑

1. 双击 **`_chat\start.cmd`**（或在该目录执行 `node server.mjs`）
2. 浏览器会打开 `http://127.0.0.1:8099/`，点任意讲义
3. 第一次点右下角「AI 助教」→ 粘贴 `sk-...` → 点「加密保存」，看到「连接成功」就完事

以后：开服务 → 打开讲义 → 直接用。不再问 Key。

> 也可以直接双击讲义 html（`file://`）打开，面板会自动去连 `127.0.0.1:8099`。
> 这种打开方式下聊天界面是跨基 iframe，功能一样，只是页面 JS 碰不到它内部。

需要 Node 18+（推荐 20/22 LTS），无任何 npm 依赖。

### 手机（同一个 Wi-Fi）

1. 电脑双击 **`_chat\start-lan.cmd`**（它把服务绑到 `0.0.0.0`，控制台会打印 `http://192.168.x.x:8099/`）
2. 第一次会弹 Windows 防火墙 → 允许「专用网络」
3. 手机浏览器打开那个地址，打开讲义，点右下角「AI 助教」

手机会自己识别服务地址（页面是从哪台机器来的就连哪台），不用改代码。
用 `file://` 传到手机上的 html 连不到电脑，得走上面的局域网地址。

---

## 要换 Key / 删 Key

抽屉右上角 **⚙**：

- 填新 Key → 「保存新 Key」：直接覆盖旧的，并顺手验证一次
- 留空点「测试连接」：验证当前已保存的 Key
- 「清除」：删掉密文，回到第一次填写的状态

聊天界面自己的「设置」里也能填 Key，但那只写浏览器 localStorage，**推荐用 ⚙ 这里**（一次就好、加密落盘）。

---

## 目录里有什么

```
_chat/
├─ server.mjs       后端：加密存 Key + 转发 DeepSeek + 静态服务器（零依赖）
├─ panel.js         抽屉本体：胶囊按钮、侧栏、配置表单、手机适配、主题联动
├─ landing.html     首页导航（三份讲义 + 服务状态）
├─ web/             聊天界面（由 chat-demo-mobile 构建产出，别手改）
│  ├─ index.html
│  └─ static/       打包后的 JS / CSS / KaTeX 字体
├─ data/            运行时生成
│  ├─ config.json   【密文】上游地址 + 加密后的 Key
│  └─ secret.key    【主密钥】随机 32 字节，首次启动生成
├─ start.cmd        双击启动（Windows，本机）
├─ start-lan.cmd    双击启动（Windows，手机/局域网访问）
└─ README.md        本文件
```

三份讲义只在 `</body>` 前加了一行 `<script src="_chat/panel.js" defer></script>`，
其余内容一个字没动。

---

## 工作原理

```
讲义页 panel.js
   └─ <iframe src="/chat/?theme=dark">
        └─ chat-demo 前端（React）
             └─ fetch /anthropic/v1/messages     请求里带的是占位令牌 local-proxy
                  └─ server.mjs 解密 data/config.json 里的 Key，替换令牌后转发
                       └─ https://api.deepseek.com
```

### Key 是怎么加密的

| 文件 | 内容 | 权限 |
| --- | --- | --- |
| `data/config.json` | `{ version:2, upstream, key:{ alg:"aes-256-gcm", iv, tag, data } }` —— 没有 `apiKey` 字段 | 600 |
| `data/secret.key` | 32 字节随机主密钥（hex），首次启动自动生成，之后不再变 | 600 |

- 用 AES-256-GCM 加密，主密钥经 `scrypt` 派生；每次加密用新的随机 IV，带认证标签（改一个字节就解不开）。
- **两个文件要一起才解得开**：单独拷走 config.json、误提交到 git、同步到网盘，都看不到 Key。
- 旧版本留下的明文 `apiKey` 会在第一次启动时自动升级成密文，并删掉明文字段。
- 想更彻底：把主密钥放到环境变量里，`data/` 里就只剩密文和密文：
  ```powershell
  $env:DSAI_MASTER_SECRET = "<64 位 hex>"; node server.mjs
  ```
- `secret.key` 丢了 / 换了电脑：密文解不开，面板会提示「重新填一次」（聊天历史还在浏览器本地）。
- Windows 上 `chmod 600` 基本无效，重要的话可以手动收权限：
  ```powershell
  icacls _chat\data\config.json /inheritance:r /grant:r "$env:USERNAME:F"
  ```

### 几个细节

| 点 | 说明 |
| --- | --- |
| 占位令牌 | `local-proxy`。转发时看到它就换成后端解出来的 Key；**别的值**（比如你在聊天界面「设置」里自己填的 Key）优先用你填的，不覆盖。 |
| 改完后端 Key | 抽屉重载 iframe 时带 `?reset=1`，清掉聊天界面里自己存的 Key，确保用后端这个。 |
| 跨域白名单 | 只放行：同源、`file://`（Origin: null）、`localhost` / `127.0.0.1`、与请求 Host 相同的局域网页面。别的网站一律 403 —— 否则任何网页都能借这个代理花你的额度。 |
| 请求前缀 | `/models`、`/anthropic/*`、`/v1/*`、`/beta/*`、`/user/balance`、`/chat/completions` 才转发，其余一律 404。 |
| 会话历史 | 存在浏览器 IndexedDB（聊天界面自己的机制），换机器不会带过去。 |
| 主题 | 讲义切深色后，重新打开抽屉，聊天界面跟着变深（`?theme=dark`）。 |
| 两处填 Key | 抽屉里的表单 → 加密写后端文件（推荐）；聊天界面里的「设置」→ 只写浏览器 localStorage（临时覆盖用）。 |

---

## 想改聊天界面

组件源码在隔壁 `..\chat-demo-mobile`（`src/components` 下的 `chatInput` / `messages` / `markdown` …）。
改完重新构建，产物会自动覆盖 `_chat/web`：

```powershell
cd ..\chat-demo-mobile
npm install              # 首次
npm run embed            # = node scripts/build-embed.mjs
```

`scripts/build-embed.mjs` 只做三件事：rspack 生产构建 → 复制 dist → 在 index.html 里注入一小段
启动脚本（把 apiOrigin 指成同源、种下占位令牌、同步主题、支持 `?reset=1`）。`chat-demo-mobile` 的源码一行没改。

---

## 安全与边界

- 默认只监听 `127.0.0.1`（`start-lan.cmd` 才绑 `0.0.0.0`），**没有登录鉴权**。
- 所以：别把 8099 端口映射到公网、别在公司大网里随手开着；局域网里别人知道地址也能用你的 Key 聊天。
- 不想要了：删掉 `_chat` 目录 + 三份讲义里那一行 `<script>` 即可，讲义本体无副作用。

## 常见问题

**面板说「后端还没启动」**
先 `node _chat\server.mjs`；端口被占用就 `$env:PORT=8100; node server.mjs`，
同时在讲义里指定地址：`window.DSAI_SERVER = 'http://127.0.0.1:8100'`（写在那行 `<script>` 之前）。

**提示「密文解不开」**
`_chat\data\secret.key` 丢了或被替换了。删掉 `config.json`，在面板里重新填一次 Key。

**保存后测试返回 401**
Key 抄错或已被删除。到 platform.deepseek.com → API keys 重新建一个，⚙ 里换掉。

**返回 402 / Insufficient Balance**
DeepSeek 账户余额不足，充值后重试。

**返回 429**
请求太频繁（DeepSeek 侧限流），等一会儿再发。

**手机上键盘挡住输入框 / 抽屉高度怪**
已按 `visualViewport` 自适应；如果还怪，试着把浏览器地址栏收起或转回竖屏。
iOS 上输入框用了 16px 字号，聚焦时不会自动放大页面。

**中文乱码 / 页面打不开**
用 `http://127.0.0.1:8099/` 打开；`file://` 方式必须先把本机服务跑起来。

**想换端口**
启动前设 `PORT`，并同步改 `panel.js` 顶部的 `DEFAULT_SERVER`（或页面里设 `window.DSAI_SERVER`）。
