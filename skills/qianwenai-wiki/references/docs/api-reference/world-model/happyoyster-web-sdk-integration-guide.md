> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# HappyOyster Web SDK 接入指南

> 本文面向前端 / 全栈开发者，说明如何在生产环境中稳定接入 HappyOyster Web SDK 。

<Note>
  HappyOyster 当前仅提供 Adventure 模式；Directing 与 Acting 暂不支持。本文涉及 Directing / Acting 模式的内容仅供 SDK 能力参考。
</Note>

具体 API 需参考 [HappyOyster Web SDK API Reference](/api-reference/world-model/happyoyster-web-sdk-api-reference)。

## 最小接入示例 <span id="ho-bp-quickstart-h" />

如果你已经从服务端拿到了千问AI平台临时 api-key `token` 和 Travel `ticket`，前端接入 SDK 的最小链路大致如下：

```ts
import { HappyOysterEngine, isSdkError } from "@happy-oyster/js-sdk";

const engine = new HappyOysterEngine({
  APIHost: "open-platform.example.com",
  model: "happyoyster-1.0-adventure", // 必填；此处以 Adventure 模型为例
  logLevel: "warn",
});

engine.updateToken(token);

const videoElement = document.querySelector("video") as HTMLVideoElement;
const travel = engine.createTravel({
  ticket,
  videoElement,
  maxExperienceTimeSec: 90, // 可选，仅 Adventure 生效：60 / 90 / 120
});

const offStatus = travel.on("statusChanged", (status) => {
  // 用 status 驱动 loading、按钮禁用、播放器状态等 UI。
});

const offError = travel.onError((error) => {
  // 这里通常做日志、toast；如果是 token 过期，重新向服务端申请 token 后 updateToken。
  if (isSdkError(error)) console.error(error.code, error.message);
});

try {
  await travel.start();
  // running 后再通过 travel.can(action) 开放操控或 Directing 输入。
} finally {
  offStatus();
  offError();
  await travel.end();
}
```

这段代码只覆盖 SDK 侧。创建世界、等待世界 ready、申请 `ticket`、申请千问AI平台临时 api-key `token` 都应该在业务服务端或经由业务服务端完成。

## 端到端链路 Overview <span id="ho-bp-overview-h" />

一次完整的体验主要涉及以下参与方。

### 参与方 <span id="ho-bp-participants-h" />

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "75%" }} /></colgroup><thead><tr><th><p><strong>参与方</strong></p></th><th><p><strong>职责</strong></p></th></tr></thead><tbody><tr><td><p>业务前端</p></td><td><p>UI、<code>\<video></code>、会话编排、调用 SDK</p></td></tr><tr><td><p>业务服务端</p></td><td><p>保管主 API Key、代调开放平台世界类 API、下发千问AI平台平台临时凭证</p></td></tr><tr><td><p>HappyOyster OpenApi</p></td><td><p>提供 HappyOyster 世界模型所需 API 的对外接口。</p></td></tr><tr><td><p>HappyOyster SDK</p></td><td><p>业务前端所调用的 SDK，主要负责客户端侧管理 Travel 会话，视频流接入等。</p></td></tr></tbody></table>

<img src="https://g-adoc.alcasset.com/media/maas_docs/sfm/zh/images/6a4b3c2d1e0f9fd8.png" alt="端到端参与方示意图" width="720" />

### 故事链路 <span id="ho-bp-storyline-h" />

<table><colgroup><col style={{ width: "18%" }} /><col style={{ width: "22%" }} /><col style={{ width: "28%" }} /><col style={{ width: "32%" }} /></colgroup><thead><tr><th><p><strong>阶段</strong></p></th><th><p><strong>执行方</strong></p></th><th><p><strong>动作</strong></p></th><th><p><strong>说明</strong></p></th></tr></thead><tbody><tr><td><p>① 创建世界</p></td><td><p>业务服务端 → HappyOyster OpenApi</p></td><td><p><code>POST /openapi/v1/worlds</code></p></td><td><p>返回 <code>encryptedWorldId</code>、<code>status</code>、<code>firstFrame</code></p></td></tr><tr><td><p>② 等待就绪</p></td><td><p>业务服务端 → HappyOyster OpenApi</p></td><td><p><code>GET /openapi/v1/worlds/build-status</code></p></td><td><p>轮询至 <code>status === ready</code>（创建时已 ready 可跳过）</p></td></tr><tr><td><p>③ 体验凭证</p></td><td><p>业务服务端 → HappyOyster OpenApi</p></td><td><p><code>POST /openapi/v1/worlds/get-travel-credential</code></p></td><td><p>返回 <code>ticket</code>（一次性，供 enter-travel）</p></td></tr><tr><td><p>④ 申请临时 api-key token</p></td><td><p>业务服务端 → HappyOyster OpenApi</p></td><td><p><code>POST /api/v1/tokens?expire\_in\_seconds=1800</code></p></td><td><p>返回临时 api-key <code>token</code>，过期时间建议不要过短，否则可能无法完成整套体验或频繁更新 <code>token</code></p></td></tr><tr><td><p>⑤ 下发临时 api-key token 以及体验凭证</p></td><td><p>业务前端 → 业务服务端 → 业务前端</p></td><td><p>申请临时 api-key 和 体验凭证</p></td><td><p>前端拿到 <code>token</code> 和 <code>ticket</code> 后，进入 SDK 启动流程</p></td></tr><tr><td><p>⑥ 进入体验</p></td><td><p>业务前端 → HappyOyster SDK</p></td><td><p>见下文「SDK 启动子链路」</p></td><td><p><code>new HappyOysterEngine/updateToken</code> → <code>createTravel</code> → <code>start()</code></p></td></tr></tbody></table>

### SDK 游玩子链路（阶段 ⑥ 展开） <span id="ho-bp-subflow-h" />

#### 启动一个 Travel <span id="ho-bp-subflow-start-h" />

<img src="https://g-adoc.alcasset.com/media/maas_docs/sfm/zh/images/6a4b3c2d1e0f9fdf.png" alt="Travel 启动流程" width="720" />

<strong>调用顺序要点</strong>

<table><colgroup><col style={{ width: "10%" }} /><col style={{ width: "30%" }} /><col style={{ width: "60%" }} /></colgroup><thead><tr><th><p><strong>步骤</strong></p></th><th><p><strong>API</strong></p></th><th><p><strong>说明</strong></p></th></tr></thead><tbody><tr><td><p>1</p></td><td><p><code>new HappyOysterEngine()</code></p></td><td><p>同一 <code>APIHost + model</code> 建议复用实例</p></td></tr><tr><td><p>2</p></td><td><p><code>updateToken()</code></p></td><td><p>在 <code>start()</code> 前完成</p></td></tr><tr><td><p>3</p></td><td><p><code>createTravel()</code></p></td><td><p>必须传入 <code>videoElement</code></p></td></tr><tr><td><p>4</p></td><td><p><code>travel.on(...)</code></p></td><td><p>建议在 <code>start()</code> 前注册</p></td></tr><tr><td><p>5</p></td><td><p><code>await travel.start()</code></p></td><td><p>成功后进入 <code>running</code></p></td></tr></tbody></table>

#### 在 Adventure 模式下进行游玩 <span id="ho-bp-subflow-adventure-h" />

<img src="https://g-adoc.alcasset.com/media/maas_docs/sfm/zh/images/6a4b3c2d1e0f9fde.png" alt="Adventure 实时操控流程" width="720" />

#### 在 Directing / 角色演绎模式下进行游玩 <span id="ho-bp-subflow-directing-h" />

<img src="https://g-adoc.alcasset.com/media/maas_docs/sfm/zh/images/6a4b3c2d1e0f9fdd.png" alt="Directing / 角色演绎 指令流程" width="720" />

Adventure、Directing 和角色演绎可以先按下表理解：

<table><colgroup><col style={{ width: "15%" }} /><col style={{ width: "20%" }} /><col style={{ width: "25%" }} /><col style={{ width: "40%" }} /></colgroup><thead><tr><th><p><strong>模式</strong></p></th><th><p><strong>主要能力</strong></p></th><th><p><strong>常见场景</strong></p></th><th><p><strong>注意点</strong></p></th></tr></thead><tbody><tr><td><p>Adventure（<code>1</code>）</p></td><td><p><code>sendCommand()</code></p></td><td><p>键盘、摇杆、按钮等实时操控</p></td><td><p>只在 <code>running</code> 后发送；<code>maxExperienceTimeSec</code> 仅对该模式生效</p></td></tr><tr><td><p>Directing（<code>2</code>）</p></td><td><p><code>sendInstruct()</code>、<code>pause()</code>、<code>resume()</code>、<code>rewind()</code></p></td><td><p>用自然语言推进剧情、控制播放节奏</p></td><td><p>暂停、恢复和回退由会话能力决定；先用 <code>travel.can(action)</code> 判断</p></td></tr><tr><td><p>角色演绎（<code>3</code>）</p></td><td><p><code>sendInstruct()</code>、<code>pause()</code>、<code>resume()</code></p></td><td><p>演出型体验与画幅配置</p></td><td><p>暂停、恢复由会话能力决定；不支持 <code>rewind()</code>，且 <code>scriptlist</code> 不支持 <code>sendInstruct()</code></p></td></tr></tbody></table>

### 业务服务端相关实践（概要） <span id="ho-bp-server-h" />

服务端这边只抓住几件事就好：

- <strong>主 API Key 仅驻留业务服务端</strong>，浏览器只拿短效 `token`（Demo：`POST /server-api/temp-api-key`）
- <strong>体验凭证由服务端代申请</strong>，按世界 / 用户鉴权后再下发 `ticket`；不要在前端硬编码或长期缓存
- <strong>世界未 ready 不要签发凭证</strong>，否则 enter-travel 可能失败或体验不完整
- <strong>业务服务端与 SDK 指向同一开放平台环境</strong>：业务服务端可使用完整 OpenAPI 地址；SDK 的 `APIHost` 只传裸 host，例如 `open-platform.example.com`

## SDK 核心概念 <span id="ho-bp-concepts-h" />

在端到端链路中，SDK 只承担「进入 Travel → 播放 → 操控 → 结束」段。两个核心对象：

<table><colgroup><col style={{ width: "30%" }} /><col style={{ width: "70%" }} /></colgroup><thead><tr><th><p><strong>对象</strong></p></th><th><p><strong>作用</strong></p></th></tr></thead><tbody><tr><td><p><code>HappyOysterEngine</code></p></td><td><p>配置 <code>APIHost</code> 和 <code>model</code>、千问AI平台临时 api-key token（<code>updateToken</code>）、创建 Travel</p></td></tr><tr><td><p><code>Travel</code></p></td><td><p>一次会话：<code>start</code> 连 RTC，<code>sendCommand</code> / <code>sendInstruct</code> / 生命周期方法</p></td></tr></tbody></table>

<strong>会话状态</strong>（`statusChanged`）：

```text
idle ──start()──► prepare ──video 可播放──► running ⇄ paused ──end()──► idle
```

<strong>三条约束</strong>（后文展开）：

- 每个 Engine 同时只允许一个 active Travel
- `videoElement` 必须在 `createTravel` 时传入
- 千问AI平台临时 api-key token 与 travel ticket 用途不同（见「故事链路」阶段 ④⑤ 与「双凭证模型」）

## 初始化与 Token 管理 <span id="ho-bp-init-h" />

### Engine 实例化 <span id="ho-bp-engine-init-h" />

<strong>必须</strong>

- 配置 `APIHost`（开放平台裸 host，不含 `https://`、协议头或路径，例如 `open-platform.example.com`）
- 同一 `APIHost + model` 复用一个 `HappyOysterEngine`；切换 host 或模型前，先结束当前 Travel，再使用目标配置的 Engine

<strong>推荐</strong>

- 开发环境 `logLevel: 'debug'`，生产环境 `'warn'` 或 `'none'`
- Engine 在会话编排层创建，不用每次 start 都 new

常用配置可以先按这张表理解：

<table><colgroup><col style={{ width: "20%" }} /><col style={{ width: "10%" }} /><col style={{ width: "70%" }} /></colgroup><thead><tr><th><p><strong>配置项</strong></p></th><th><p><strong>必填</strong></p></th><th><p><strong>建议</strong></p></th></tr></thead><tbody><tr><td><p><code>APIHost</code></p></td><td><p>是</p></td><td><p>只传裸 host，例如 <code>open-platform.example.com</code>；不要带 <code>https\://</code> 或路径</p></td></tr><tr><td><p><code>model</code></p></td><td><p>是</p></td><td><p>必填，无默认值；与业务服务端创建世界、签发 ticket 使用的模型保持一致。Engine 创建后固定，不会根据 <code>mode</code> 或 ticket 自动推断</p></td></tr><tr><td><p><code>token</code></p></td><td><p>否</p></td><td><p>可以构造时传，也可以后续用 <code>updateToken(token)</code> 设置；token 过期后也用 <code>updateToken</code> 刷新</p></td></tr><tr><td><p><code>logLevel</code></p></td><td><p>否</p></td><td><p>开发环境用 <code>debug</code>，生产环境用 <code>warn</code> 或 <code>none</code></p></td></tr><tr><td><p><code>streamReadyTimeout</code></p></td><td><p>否</p></td><td><p>网络或渲染链路较慢时可调大；超时后建议给用户重试入口</p></td></tr></tbody></table>

<strong>避免</strong>

- 在 render / 热路径中重复 `new HappyOysterEngine()`
- 传入完整 URL（例如带 `https://`）或省略 `APIHost` 后再调用 SDK 后端接口

### 双凭证模型 <span id="ho-bp-dual-token-h" />

对应故事链路阶段 ③④⑤：

<table><colgroup><col style={{ width: "20%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "30%" }} /></colgroup><thead><tr><th><p><strong>凭证</strong></p></th><th><p><strong>来源</strong></p></th><th><p><strong>设置方式</strong></p></th><th><p><strong>用途</strong></p></th></tr></thead><tbody><tr><td><p>千问AI平台临时 api-key token</p></td><td><p>业务服务端下发短效 Key</p></td><td><p><code>sdk.updateToken(token)</code></p></td><td><p>SDK 与开放平台请求认证</p></td></tr><tr><td><p>Travel ticket</p></td><td><p>业务服务端代申请体验凭证</p></td><td><p><code>createTravel(\{ ticket })</code></p></td><td><p>Travel 的单次游玩凭证</p></td></tr></tbody></table>

<strong>必须</strong>

- 在 `travel.start()` 之前完成两者准备
- SDK <strong>不持久化、不自动刷新</strong> token

<strong>推荐</strong>

- token 过期或心跳 `onError` 后，经业务服务端重新申请并 `updateToken`

<strong>避免</strong>

- 混用两种 token
- 把主 API Key 放到业务前端

## Travel 生命周期 <span id="ho-bp-lifecycle-h" />

### 创建与启动 <span id="ho-bp-lc-start-h" />

<strong>必须</strong>

- `createTravel({ ticket, videoElement })` — `ticket` 为单次 Travel 凭证，`videoElement` 在此时传入
- 先注册 `statusChanged` / `onError`，再 `await travel.start()`，保证错误和状态感知

<strong>推荐</strong>

- `prepare` 阶段展示 connecting UI，防止重复点击；监听 `travelInfoReady` 尽早读取会话信息，`firstFrameGenerated` 可用于展示首帧占位图

<strong>避免</strong>

- DOM 元素尚未就绪时 create Travel

### 运行中 <span id="ho-bp-lc-running-h" />

- `statusChanged` 驱动 UI：`prepare` = 等待画面，`running` = 可交互
- `pause` / `resume` / `rewind` 的使用场景与前置条件（由会话能力决定；`rewind` 需在 `paused` 且流已中断）

### 结束与重建 <span id="ho-bp-lc-end-h" />

<strong>必须</strong>

- 结束会话：`await travel.end()`
- 创建新 Travel 前确保上一次已 end
- 页面卸载 / 路由离开时在 cleanup 中 `travel.end()`

<strong>推荐</strong>

- 失败后走「end → 清理监听 → 从故事链路 ③ 或 ⑤ 重试」
- 重试时重新申请体验凭证（若一次性）

<strong>避免</strong>

- 不 end 就 createTravel 第二次（同步 throw）
- 页面离开未 cleanup，导致 RTC 资源泄漏

## 视频元素与浏览器策略 <span id="ho-bp-video-h" />

<strong>必须</strong>

- `<video>` 设置 `playsInline`（iOS 必需）
- 了解浏览器自动播放策略对 `autoPlay` / `muted` 的影响

<strong>推荐</strong>

- `prepare` 阶段用首帧图 + 遮罩，`running` 后隐藏
- 按需配置 `streamReadyTimeout`（默认 15000ms），超时给出重试入口
- 播放器容器预留固定宽高比

<strong>避免</strong>

- video 未挂载到 DOM 时传入元素引用
- 忽略 `paused` / 断流，UI 仍显示可交互

## 事件订阅与错误处理 <span id="ho-bp-events-h" />

### 事件订阅 <span id="ho-bp-events-sub-h" />

<strong>必须</strong>

- 事件挂在 `Travel` 上，不是 `HappyOysterEngine` 上
- 保存 `travel.on(...)` / `travel.onError(...)` 返回的 unsubscribe 函数

<strong>推荐</strong>

- 集中注册、集中清理；切换 Travel 前先取消旧监听

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "75%" }} /></colgroup><thead><tr><th><p><strong>事件</strong></p></th><th><p><strong>用途</strong></p></th></tr></thead><tbody><tr><td><p><code>statusChanged</code></p></td><td><p>状态展示、画面就绪判断（<code>running</code>）、按钮 enable/disable</p></td></tr><tr><td><p><code>travelInfoReady</code></p></td><td><p>RTC 连接前获取 <code>encryptedTravelId</code>、模式、首帧、体验时长与 角色演绎画幅；也可用 <code>travel.getInfo()</code> 读取</p></td></tr><tr><td><p><code>firstFrameGenerated</code></p></td><td><p>有非空首帧时，在 <code>travelInfoReady</code> 后触发；可用于在 <code>prepare</code> 阶段展示占位图</p></td></tr><tr><td><p><code>error</code>（via <code>onError</code>）</p></td><td><p>日志、toast、触发 token 刷新</p></td></tr></tbody></table>

### 错误分层 <span id="ho-bp-events-err-h" />

- <strong>启动失败</strong>：`travel.start()` reject（enter-travel / RTC / 超时）
- <strong>运行时错误</strong>：`travel.onError`（RTC、心跳鉴权失败等）
- 业务服务端 / 开放平台错误在故事链路 ①–④ 阶段由业务层处理，不进 SDK

<strong>避免</strong>

- 只 catch `start()` 不监听 `onError`
- 重复注册监听但不 unsubscribe

## 指令发送：Command 与 Instruct <span id="ho-bp-commands-h" />

### sendCommand（实时操控） <span id="ho-bp-cmd-command-h" />

`sendCommand()` 用于 Adventure（模式 `1`）下的实时操控，经 RTC DataChannel 发送，仅在会话处于 `running` 状态时可用。

SDK 最多约每 42ms（约 24FPS）发送一次指令：距上次发送已超过一个周期时立即发送；同一周期内调用多次时，只发送最后一次调用的完整指令。`translation`、`rotation`、`interaction` 是三个独立的控制维度，未传字段按 `None` 发送，SDK 不会跨调用合并字段，也不会周期性重复上一条指令或自动发送 `None`。

<strong>单次动作</strong>

跳跃、攻击等单次触发动作调用一次即可：

```ts
await travel.sendCommand({ interaction: "Jump" });
```

<strong>持续动作</strong>

移动、持续转动视角等动作，按住期间应持续调用。前端应用无需自行按 42ms 节流，SDK 会将高频调用合并为约 24FPS 的发送频率；松开时应显式发送一次 `None` 复位：

```ts
// 按住期间持续调用
void travel.sendCommand({ translation: "Front" });

// 松开时停止移动
void travel.sendCommand({ translation: "None" });
```

<strong>避免</strong>

- `prepare` 阶段大量发送
- 用 sendCommand 发送自然语言实时导演内容

### sendInstruct（实时导演指令） <span id="ho-bp-cmd-instruct-h" />

<strong>必须</strong>

- Directing（模式 `2`）或 角色演绎（模式 `3`，非 `scriptlist`）会话；`await travel.sendInstruct({ content })`

<strong>推荐</strong>

- 发送前检查 content 非空，防止重复提交
- 根据返回的 `accepted` 等字段反馈用户

## 常见问题与排障 <span id="ho-bp-faq-h" />

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "35%" }} /><col style={{ width: "40%" }} /></colgroup><thead><tr><th><p><strong>现象</strong></p></th><th><p><strong>常见原因</strong></p></th><th><p><strong>建议处理</strong></p></th></tr></thead><tbody><tr><td><p>初始化就报参数错误</p></td><td><p><code>APIHost</code> 传了完整 URL，例如带 <code>https\://</code> 或路径</p></td><td><p>只传裸 host，例如 <code>open-platform.example.com</code></p></td></tr><tr><td><p><code>travel.start()</code> 失败，提示 ticket 无效或已使用</p></td><td><p><code>ticket</code> 是一次性凭证，可能过期、重复使用，或世界还没 ready</p></td><td><p>重新从服务端申请 <code>ticket</code>；确保世界状态为 ready 后再进入</p></td></tr><tr><td><p>运行一段时间后 <code>onError</code> 收到鉴权错误</p></td><td><p>千问AI平台临时 api-key <code>token</code> 过期</p></td><td><p>前端向业务服务端重新申请 token，然后调用 <code>engine.updateToken(newToken)</code></p></td></tr><tr><td><p>画面一直 loading 或 <code>start()</code> 超时</p></td><td><p>远端推流未就绪、网络慢、<code>streamReadyTimeout</code> 太短</p></td><td><p>给用户重试入口；必要时调大 <code>streamReadyTimeout</code>，并检查服务端/RTC 日志</p></td></tr><tr><td><p>第二次 <code>createTravel()</code> 报已有会话</p></td><td><p>上一次 Travel 没有 <code>end()</code></p></td><td><p>页面切换、重试、退出时都调用 <code>await travel.end()</code> 并清理监听</p></td></tr><tr><td><p>按键或指令没有反应</p></td><td><p>当前状态不是 <code>running</code>，或 Adventure / Directing / 角色演绎模式用错 API</p></td><td><p>用 <code>statusChanged</code> 控制按钮可用性；调用前用 <code>travel.can(action)</code> 判断</p></td></tr></tbody></table>

排查问题时建议同时记录三类信息：SDK `ErrorCode`、当前 `TravelStatus`、业务服务端请求日志。这样基本可以判断问题是在凭证、状态、网络，还是渲染链路上。
