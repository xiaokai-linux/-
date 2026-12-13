# AI 助教 · 复习页右侧抽屉

三个讲义页面右侧多了一个「AI 助教」抽屉：点右下角胶囊按钮（或按 `Alt` + `J`）就能随时提问，
回答支持公式（KaTeX）、代码、表格、思维导图（Mermaid），和题目一起看很顺手。

- 聊天界面是 **DeepSeek 官方开源 demo `chat-demo-mobile` 的 React 组件原样构建**，没有重写一套。
- **API Key 只保存一次**，存在本机 `_chat/data/config.json`，之后打开任何讲义都不用再填。
- 浏览器里没有 Key 明文：页面请求发到本机 `127.0.0.1:8099`，由它注入 Key 再转发给 DeepSeek。

---

## 快速开始

1. 双击 **`_chat\start.cmd`**（或在该目录执行 `node server.mjs`）
2. 浏览器会打开 `http://127.0.0.1:8099/`，点任意讲义
3. 第一次点右下角「AI 助教」→ 粘贴 `sk-...` → 「保存并测试」，看到「连接成功」就完事

以后：开服务 → 打开讲义 → 直接用。不再问 Key。

> 也可以直接双击讲义 html（`file://`）打开，面板会自动去连 `127.0.0.1:8099`。
> 只是这种打开方式下，聊天界面是跨域 iframe，功能一样，只是页面 JS 碰不到它内部。

需要 Node 18+（推荐 20/22 LTS），无任何 npm 依赖。

---

## 目录里有什么

```
_chat/
├─ server.mjs      后端：存 Key + 转发 DeepSeek + 静态服务器（零依赖）
├─ panel.js        抽屉本体：胶囊按钮、侧栏、首配表单、主题联动
├─ landing.html    首页导航（三份讲义 + 服务状态）
├─ web/            聊天界面（由 chat-demo-mobile 构建产出，勿手改）
│  ├─ index.html
│  └─ static/      打包后的 JS / CSS / KaTeX 字体
├─ data/           运行时生成
│  └─ config.json  API Key（权限 600）
├─ start.cmd       双击启动（Windows）
└─ README.md       本文件
```

三份讲义只在 `</body>` 前加了一行 `<script src="_chat/panel.js" defer></script>`，
其余内容一个字没动。

---

## 工作原理

```
讲义页 panel.js
   └─ <iframe src="/chat/?theme=dark">
         └─ chat-demo 前端（React）
               └─ fetch /anthropic/v1/messages    ← 请求里带的是占位令牌 local-proxy
                      └─ server.mjs 把 local-proxy 换成 data/config.json 里的真 Key
                             └─ https://api.deepseek.com
```

几个细节，改之前先看：

| 点 | 说明 |
| --- | --- |
| 占位令牌 | `local-proxy`。转发时看到它就换成后端保存的 Key；**别的值**（比如你在聊天界面「设置」里自己填的 Key）优先用你填的，不覆盖。 |
| 请求前缀 | `/models`、`/anthropic/*`、`/v1/*`、`/beta/*`、`/user/balance`、`/chat/completions` 才转发，其余一律 404。 |
| 会话历史 | 存在浏览器 IndexedDB（聊天界面自己的机制），换机器不会带过去。 |
| 主题 | 讲义切深色后，重新打开抽屉，聊天界面跟着变深（`?theme=dark`）。 |
| 两处填 Key | 抽屉里的表单 → 写后端文件（推荐，一次就好）；聊天界面里的「设置」→ 只写浏览器 localStorage（临时覆盖用）。 |

---

## 想改聊天界面？

组件源码在隔壁 `..\chat-demo-mobile`（`src/components` 下的 `chatInput` / `messages` / `markdown` …）。
改完重新构建，产物会自动覆盖 `_chat/web`：

```powershell
cd ..\chat-demo-mobile
npm install              # 首次
npm run embed            # = node scripts/build-embed.mjs
```

`scripts/build-embed.mjs` 只做三件事：rspack 生产构建 → 复制 dist → 在 index.html 里注入一小段
启动脚本（把 apiOrigin 指成同源、种下占位令牌、同步主题）。`chat-demo-mobile` 的源码一行没改。

---

## 安全与边界

- 后端只监听 `127.0.0.1`，默认端口 `8099`（`HOST` / `PORT` 环境变量可改）。
- `data/config.json` 里是 **明文 Key**（文件权限 600）。别把这个目录提交到公开仓库，
  也别把这个服务暴露到公网 —— 它没有鉴权。
- 换 Key：抽屉右上角 ⚙ → 填新的 → 保存并测试；或「清除已存 Key」。
- 想彻底删掉：删掉 `_chat` 目录 + 三份讲义里那一行 `<script>` 即可，讲义本体无副作用。

## 常见问题

**面板说「后端还没启动」**
先 `node _chat\server.mjs`；如果端口被占用，`$env:PORT=8100; node server.mjs`，
同时在讲义里手动指定地址：`window.DSAI_SERVER = 'http://127.0.0.1:8100'`（写在那行 `<script>` 之前）。

**保存并测试返回 401**
Key 抄错或已被删除。到 platform.deepseek.com → API keys 重新建一个。

**返回 402 / Insufficient Balance**
DeepSeek 账户余额不足，充值后重试。

**返回 429**
请求太频繁（DeepSeek 侧限流），等一会儿再发。

**中文乱码 / 页面打不开**
用 `http://127.0.0.1:8099/` 打开；`file://` 方式必须先把本机服务跑起来。

**想换端口**
`node server.mjs` 前设 `PORT`，并同步改 `panel.js` 顶部的 `DEFAULT_SERVER`（或页面里设 `window.DSAI_SERVER`）。
