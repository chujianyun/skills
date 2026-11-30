> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# HappyOyster Web SDK API参考

> HappyOysterEngine 负责配置 Open Platform host 与模型、更新千问AI平台临时 API Key token，并创建 Travel 会话。 Travel 是 createTravel() 返回的会话对象，调用 travel.start() 后才会进入并启动会话。

<Note>
  HappyOyster 当前仅提供 Adventure 模式；Directing 与 Acting 暂不支持。本文涉及 Directing / Acting 模式的方法仅供 SDK 能力参考。
</Note>

## 核心名词概念 <span id="ho-web-concepts-h" />

<table><colgroup><col style={{ width: "20%" }} /><col style={{ width: "60%" }} /><col style={{ width: "20%" }} /></colgroup><thead><tr><th><p><strong>名词</strong></p></th><th><p><strong>含义</strong></p></th><th><p><strong>备注</strong></p></th></tr></thead><tbody><tr><td><p><strong>token</strong></p></td><td><p><strong>千问AI平台临时 api-key token：</strong>在浏览器、移动 App 等不可信环境中调用千问AI平台模型服务时，通过安全的后端服务生成临时 API Key，避免永久 API Key 泄露。SDK 以 HTTP Bearer 方式携带该 token 请求 Open Platform。</p></td><td><p>[获取鉴权凭证](/api-reference/world-model/happyoyster-auth-setup)</p></td></tr><tr><td><p><strong>ticket</strong></p></td><td><p><strong>HappyOyster 世界体验凭证：</strong>三方服务端通过 AK 鉴权（网关 Header）调用此接口，换取一个短时效的体验凭证（<code>ticket</code>），供客户端进入房间使用。此接口完成世界归属校验，不创建实际 Travel 记录。</p></td><td><p>[获取鉴权凭证](/api-reference/world-model/happyoyster-auth-setup)</p></td></tr></tbody></table>

## 方法概览 <span id="ho-web-overview-h" />

本 SDK 主要对象如下：

### HappyOysterEngine <span id="ho-web-overview-engine-h" />

<table><colgroup><col style={{ width: "33.333333%" }} /><col style={{ width: "66.666667%" }} /></colgroup><thead><tr><th><p><strong>API</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>new HappyOysterEngine(config)</code></p></td><td><p>创建 Engine 实例。</p></td></tr><tr><td><p><code>updateToken(token)</code></p></td><td><p>更新后续 Open Platform API 请求使用的千问AI平台临时 api-key token。</p></td></tr><tr><td><p><code>createTravel(config)</code></p></td><td><p>创建一次 Travel 会话。</p></td></tr><tr><td><p><code>HappyOysterEngine.version</code></p></td><td><p>当前 SDK 版本号。</p></td></tr><tr><td><p><code>HappyOysterEngine.metadata</code></p></td><td><p>当前 SDK 包名、版本和包渠道。</p></td></tr></tbody></table>

### Travel <span id="ho-web-overview-travel-h" />

<table><colgroup><col style={{ width: "33.333333%" }} /><col style={{ width: "66.666667%" }} /></colgroup><thead><tr><th><p><strong>API</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>start()</code></p></td><td><p>启动当前 Travel 会话。</p></td></tr><tr><td><p><code>on("statusChanged", handler)</code></p></td><td><p>订阅会话状态变化。</p></td></tr><tr><td><p><code>on("firstFrameGenerated", handler)</code></p></td><td><p>订阅首帧 URL 生成通知。</p></td></tr><tr><td><p><code>on("travelInfoReady", handler)</code></p></td><td><p>订阅进入会话后即可获得的会话元信息。</p></td></tr><tr><td><p><code>onError(handler)</code></p></td><td><p>订阅会话运行时错误。</p></td></tr><tr><td><p><code>can(action)</code></p></td><td><p>判断当前是否可以调用指定动作。</p></td></tr><tr><td><p><code>getInfo()</code></p></td><td><p>获取已返回的会话元信息；尚未返回时为 <code>null</code>。</p></td></tr><tr><td><p><code>sendCommand(params)</code></p></td><td><p>发送实时操控指令。</p></td></tr><tr><td><p><code>sendInstruct(params)</code></p></td><td><p>发送实时导演或提示词内容。</p></td></tr><tr><td><p><code>pause()</code></p></td><td><p>暂停当前会话。</p></td></tr><tr><td><p><code>resume()</code></p></td><td><p>恢复已暂停的会话。</p></td></tr><tr><td><p><code>rewind(params)</code></p></td><td><p>将 Directing 会话回退到指定秒数。</p></td></tr><tr><td><p><code>end()</code></p></td><td><p>结束当前会话并释放相关资源。</p></td></tr></tbody></table>

### 其他导出 <span id="ho-web-overview-exports-h" />

<table><colgroup><col style={{ width: "33.333333%" }} /><col style={{ width: "66.666667%" }} /></colgroup><thead><tr><th><p><strong>导出</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>ErrorCode</code></p></td><td><p>SDK 对外暴露的错误码常量对象。</p></td></tr><tr><td><p><code>isSdkError(error)</code></p></td><td><p>判断未知错误是否为 SDK 标准错误。</p></td></tr><tr><td><p>Types</p></td><td><p><code>SDKConfig</code>、<code>Travel</code>、<code>StartTravelResult</code>、<code>AdventureCommand</code> 等公开类型。</p></td></tr></tbody></table>

## 示例 <span id="ho-web-example-h" />

```typescript
import { HappyOysterEngine, isSdkError } from '@happy-oyster/js-sdk'

const engine = new HappyOysterEngine({
  APIHost: 'open-platform.example.com',
  model: 'happyoyster-1.0-adventure', // 必填；此处以 Adventure 模型为例
  token: 'temporary-api-key-token',
  logLevel: 'warn',
  streamReadyTimeout: 15_000,
})

const videoElement = document.getElementById('player') as HTMLVideoElement
const travel = engine.createTravel({
  ticket: 'travel-ticket',
  videoElement,
  maxExperienceTimeSec: 90,
})

const unsubscribeStatus = travel.on('statusChanged', (status) => {
  console.log('Travel status:', status)
})

const unsubscribeFirstFrame = travel.on('firstFrameGenerated', (firstFrame) => {
  console.log('First frame URL:', firstFrame)
})

const unsubscribeInfo = travel.on('travelInfoReady', (info) => {
  console.log('Travel info is ready before RTC playback:', info)
})

const unsubscribeError = travel.onError((error) => {
  console.error('Travel error:', error)
})

try {
  const { encryptedTravelId, mode, creationModel, firstFrame, maxExperienceTimeSec, aspectRatio } = await travel.start()

  // Adventure（模式 1）
  await travel.sendCommand({
    translation: 'Front',
    rotation: 'Mouse_Left',
    interaction: 'Jump',
  })

  // Directing（模式 2）或角色演绎（模式 3；非 scriptlist）
  await travel.sendInstruct({ content: '镜头转向城堡，主角开始奔跑' })

  await travel.pause()
  await travel.resume()
} catch (err) {
  if (isSdkError(err)) {
    console.error('SDK error:', err.code, err.message)
  } else {
    console.error('Unexpected error:', err)
  }
} finally {
  unsubscribeStatus()
  unsubscribeFirstFrame()
  unsubscribeInfo()
  unsubscribeError()
  await travel.end()
}

engine.updateToken('new-temporary-api-key-token')
```

## HappyOysterEngine <span id="ho-web-engine-overview-h" />

`HappyOysterEngine` 是 Web SDK 的入口对象，用于配置 Open Platform host、维护后续请求使用的千问AI平台临时 api-key token，并创建 `Travel` 会话。

<Note>
  一个 Engine 实例同一时间只管理一个 active `Travel`（当前限制）。如果需要开始新的会话，请先结束当前 `Travel`。

  设置 token（构造时或通过 `updateToken()`）后，SDK 内部会自动拉取功能开关（Feature Gate）。该能力用于远程关停 SDK 或强制升级旧版本；请求失败时 SDK 会 fail-open，不阻塞正常体验。
</Note>

<table><colgroup><col style={{ width: "33.333333%" }} /><col style={{ width: "66.666667%" }} /></colgroup><thead><tr><th><p><strong>API</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>new HappyOysterEngine(config)</code></p></td><td><p>创建 Engine 实例，配置必填的 API host、模型及可选的 token 和日志等级。</p></td></tr><tr><td><p><code>updateToken(token)</code></p></td><td><p>更新后续 Open Platform 请求使用的千问AI平台临时 api-key token。</p></td></tr><tr><td><p><code>createTravel(config)</code></p></td><td><p>创建一次尚未启动的 Travel 会话。</p></td></tr></tbody></table>

## new HappyOysterEngine <span id="ho-web-engine-h" />

创建一个 `HappyOysterEngine` 实例。

### 签名 <span id="ho-web-engine-signature-h" />

```typescript
new HappyOysterEngine(config: SDKConfig)
```

### 参数 <span id="ho-web-engine-params-h" />

#### SDKConfig <span id="ho-web-engine-sdkconfig-h" />

<table><colgroup><col style={{ width: "18.518519%" }} /><col style={{ width: "18.518519%" }} /><col style={{ width: "13.888889%" }} /><col style={{ width: "49.074074%" }} /></colgroup><thead><tr><th><p><strong>字段</strong></p></th><th><p><strong>类型</strong></p></th><th><p><strong>是否必填</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p>APIHost</p></td><td><p>string</p></td><td><p>是</p></td><td><p>Open Platform API host，必须是裸 host，例如 <code>open-platform.example.com</code>；不能包含 <code>https\://</code>、协议头或路径。</p></td></tr><tr><td><p>model</p></td><td><p>string</p></td><td><p>是</p></td><td><p>要使用的 Open Platform 模型标识。必填，无默认值；在 Engine 创建时固定，其所有 Travel 共用此配置。</p></td></tr><tr><td><p>token</p></td><td><p>string</p></td><td><p>否</p></td><td><p>构造时设置的千问AI平台临时 api-key token。也可之后通过 <code>updateToken()</code> 设置。</p></td></tr><tr><td><p>logLevel</p></td><td><p>LogLevel</p></td><td><p>否</p></td><td><p>SDK 日志等级，默认 <code>none</code>。</p></td></tr><tr><td><p>streamReadyTimeout</p></td><td><p>number</p></td><td><p>否</p></td><td><p>等待 <code>\<video></code> 可播放、停止或恢复的超时时间，单位毫秒，默认 <code>15000</code>。</p></td></tr></tbody></table>

`model` 应填写模型标识，例如 Adventure 模型 `happyoyster-1.0-adventure`；实际值应与目标服务环境一致。SDK 不会根据体验 `mode` 自动选择模型，也不会解析 ticket 推断模型。

一个 Engine 固定对应 `APIHost + model`，可复用于同一服务和模型的多次 Travel。切换任一配置前，先结束当前 Travel，再使用目标配置的 Engine；世界创建和 ticket 签发也应指向同一服务目标。

### 返回值 <span id="ho-web-engine-returns-h" />

返回 `HappyOysterEngine` 实例。

### 错误 <span id="ho-web-engine-errors-h" />

`config` 缺失，或 `APIHost`、`model`、`token`、`logLevel`、`streamReadyTimeout` 类型/取值不合法时，会同步抛出 `SdkError`，错误码为 `ErrorCode.INVALID_ARGUMENT`（`10010001`）。`APIHost` 传入完整 URL、空字符串或带路径的字符串都属于非法入参。

`model` 为必填项，必须是去除首尾空白后非空的字符串；`null`、非字符串和纯空白字符串均为非法值。省略或传 `undefined` 同样会报参数错误；SDK 不提供默认模型。

## updateToken <span id="ho-web-updatetoken-h" />

更新后续 Open Platform API 请求使用的千问AI平台临时 api-key token。

### 签名 <span id="ho-web-updatetoken-signature-h" />

```typescript
updateToken(token: string): void
```

### 参数 <span id="ho-web-updatetoken-params-h" />

<table><colgroup><col style={{ width: "18.518519%" }} /><col style={{ width: "18.518519%" }} /><col style={{ width: "13.888889%" }} /><col style={{ width: "49.074074%" }} /></colgroup><thead><tr><th><p><strong>字段</strong></p></th><th><p><strong>类型</strong></p></th><th><p><strong>是否必填</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p>token</p></td><td><p>string</p></td><td><p>是</p></td><td><p>千问AI平台临时 api-key token。传入空白字符串会清空当前 token。</p></td></tr></tbody></table>

### 返回值 <span id="ho-web-updatetoken-returns-h" />

无返回值。

### 错误 <span id="ho-web-updatetoken-errors-h" />

`token` 不是字符串时，会同步抛出 `SdkError`，错误码为 `ErrorCode.INVALID_ARGUMENT`（`10010001`）。

## createTravel <span id="ho-web-createtravel-h" />

创建一次 Travel 会话实例，但不启动会话。

### 签名 <span id="ho-web-createtravel-signature-h" />

```typescript
createTravel(config: CreateTravelConfig): Travel
```

### 参数 <span id="ho-web-createtravel-params-h" />

#### CreateTravelConfig <span id="ho-web-createtravel-config-h" />

<table><colgroup><col style={{ width: "18.518519%" }} /><col style={{ width: "18.518519%" }} /><col style={{ width: "13.888889%" }} /><col style={{ width: "49.074074%" }} /></colgroup><thead><tr><th><p><strong>字段</strong></p></th><th><p><strong>类型</strong></p></th><th><p><strong>是否必填</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p>ticket</p></td><td><p>string</p></td><td><p>是</p></td><td><p>用于之后启动 Travel 的 ticket。</p></td></tr><tr><td><p>videoElement</p></td><td><p>HTMLVideoElement</p></td><td><p>是</p></td><td><p>用于渲染会话视频的 <code>\<video></code> 元素。须在创建 Travel 时传入。</p></td></tr><tr><td><p>maxExperienceTimeSec</p></td><td><p>60 | 90 | 120</p></td><td><p>否</p></td><td><p>Adventure 最大体验时间，单位秒；Directing 和角色演绎会忽略该字段，省略时由服务端使用默认值。</p></td></tr></tbody></table>

### 返回值 <span id="ho-web-createtravel-returns-h" />

返回已创建但尚未启动的 `Travel` 会话对象。调用方需要再执行 `await travel.start()` 才会正式进入会话并等待视频可播放。

每个 `HappyOysterEngine` 实例同一时间只允许存在一个 active `Travel`。如需创建下一次 Travel，请先调用 `await travel.end()`。

### 错误 <span id="ho-web-createtravel-errors-h" />

`createTravel()` 会在以下情况同步抛出 `SdkError`：

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "75%" }} /></colgroup><thead><tr><th><p><strong>ErrorCode</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>10010001</code></p></td><td><p><code>config</code>、<code>ticket</code>、<code>videoElement</code> 或 <code>maxExperienceTimeSec</code> 不合法</p></td></tr><tr><td><p><code>10010101</code></p></td><td><p>当前已有进行中的 Travel，需先调用 <code>travel.end()</code></p></td></tr></tbody></table>

启动阶段的错误由 `travel.start()` 暴露。

## Travel <span id="ho-web-travel-overview-h" />

`Travel` 表示一次由 `HappyOysterEngine.createTravel()` 创建的会话。创建后会话尚未启动，调用 `travel.start()` 后，SDK 会进入会话并等待视频可播放。

Travel 提供会话启动、暂停、恢复、回退、结束、实时操控指令和提示词发送能力，也提供状态变化和运行时错误订阅。

### 方法 <span id="ho-web-travel-methods-h" />

<table><colgroup><col style={{ width: "33.333333%" }} /><col style={{ width: "66.666667%" }} /></colgroup><thead><tr><th><p><strong>方法</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>start()</code></p></td><td><p>启动当前 Travel 会话。</p></td></tr><tr><td><p><code>on("statusChanged", handler)</code></p></td><td><p>订阅会话状态变化。</p></td></tr><tr><td><p><code>on("firstFrameGenerated", handler)</code></p></td><td><p>订阅首帧 URL 生成通知。</p></td></tr><tr><td><p><code>on("travelInfoReady", handler)</code></p></td><td><p>订阅进入会话后即可获得的会话元信息。</p></td></tr><tr><td><p><code>onError(handler)</code></p></td><td><p>订阅会话运行时错误。</p></td></tr><tr><td><p><code>can(action)</code></p></td><td><p>判断当前是否可以调用指定动作。</p></td></tr><tr><td><p><code>getInfo()</code></p></td><td><p>获取已返回的会话元信息；尚未返回时为 <code>null</code>。</p></td></tr><tr><td><p><code>sendCommand(params)</code></p></td><td><p>发送实时操控指令。</p></td></tr><tr><td><p><code>sendInstruct(params)</code></p></td><td><p>发送实时导演或提示词内容。</p></td></tr><tr><td><p><code>pause()</code></p></td><td><p>暂停当前会话。</p></td></tr><tr><td><p><code>resume()</code></p></td><td><p>恢复已暂停的会话。</p></td></tr><tr><td><p><code>rewind(params)</code></p></td><td><p>将当前会话回退到指定秒数。</p></td></tr><tr><td><p><code>end()</code></p></td><td><p>结束当前会话并释放相关资源。</p></td></tr></tbody></table>

### 状态 <span id="ho-web-travel-status-h" />

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "75%" }} /></colgroup><thead><tr><th><p><strong>状态</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>idle</code></p></td><td><p>会话尚未启动。</p></td></tr><tr><td><p><code>prepare</code></p></td><td><p>会话正在启动并等待视频可播放。</p></td></tr><tr><td><p><code>running</code></p></td><td><p>会话正在运行。</p></td></tr><tr><td><p><code>paused</code></p></td><td><p>会话已暂停，可继续恢复或回退。</p></td></tr><tr><td><p><code>completed</code></p></td><td><p>会话已正常结束并释放资源。</p></td></tr></tbody></table>

### 事件 <span id="ho-web-travel-events-h" />

通过 `travel.on(event, handler)` 订阅事件。订阅方法返回取消订阅函数。

<table><colgroup><col style={{ width: "20.061728%" }} /><col style={{ width: "30.092593%" }} /><col style={{ width: "49.845679%" }} /></colgroup><thead><tr><th><p><strong>事件</strong></p></th><th><p><strong>回调</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p>statusChanged</p></td><td><p>(status: TravelStatus) => void</p></td><td><p>会话状态变化。</p></td></tr><tr><td><p>firstFrameGenerated</p></td><td><p>(firstFrame: string) => void</p></td><td><p>在 <code>start()</code> 过程中，Open Platform 返回非空首帧 URL 时触发；早于 <code>start()</code> resolve 和视频可播放。</p></td></tr><tr><td><p>travelInfoReady</p></td><td><p>(info: TravelInfo) => void</p></td><td><p>enter-travel 返回后、RTC 连接前触发。可通过 <code>getInfo()</code> 读取同一份数据；若有首帧，随后仍会触发 <code>firstFrameGenerated</code>。</p></td></tr><tr><td><p>error</p></td><td><p>(error: unknown) => void</p></td><td><p>会话运行时错误。</p></td></tr></tbody></table>

## Travel.can <span id="ho-web-can-h" />

判断当前状态和会话能力下是否可以调用指定动作。

### 签名 <span id="ho-web-can-signature-h" />

```typescript
can(action: TravelAction): boolean
```

### 参数 <span id="ho-web-can-params-h" />

<table><colgroup><col style={{ width: "18.518519%" }} /><col style={{ width: "18.518519%" }} /><col style={{ width: "13.888889%" }} /><col style={{ width: "49.074074%" }} /></colgroup><thead><tr><th><p><strong>字段</strong></p></th><th><p><strong>类型</strong></p></th><th><p><strong>是否必填</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p>action</p></td><td><p>TravelAction</p></td><td><p>是</p></td><td><p>要检查的动作：<code>start</code> / <code>sendCommand</code> / <code>sendInstruct</code> / <code>pause</code> / <code>resume</code> / <code>rewind</code> / <code>end</code>。</p></td></tr></tbody></table>

### 返回值 <span id="ho-web-can-returns-h" />

返回 `boolean`。`true` 表示当前可以调用该动作；`false` 表示当前状态、模式或会话能力不满足前置条件。

### 可用条件 <span id="ho-web-can-availability-h" />

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "75%" }} /></colgroup><thead><tr><th><p><strong>action</strong></p></th><th><p><strong>可用条件</strong></p></th></tr></thead><tbody><tr><td><p><code>start</code></p></td><td><p>Travel 仍为 <code>idle</code>，未关闭，且尚未启动过。</p></td></tr><tr><td><p><code>sendCommand</code></p></td><td><p><code>running</code> 且 Travel mode 为 Adventure（<code>1</code>）。</p></td></tr><tr><td><p><code>sendInstruct</code></p></td><td><p><code>running</code> 或 <code>paused</code>，且 mode 为 Directing（<code>2</code>）或角色演绎（<code>3</code>），并且不是 <code>scriptlist</code>。</p></td></tr><tr><td><p><code>pause</code></p></td><td><p><code>running</code>，且当前会话支持暂停。</p></td></tr><tr><td><p><code>resume</code></p></td><td><p><code>paused</code>，且当前会话支持恢复。</p></td></tr><tr><td><p><code>rewind</code></p></td><td><p><code>paused</code>，且为支持回退的 Directing 会话；角色演绎不支持。</p></td></tr><tr><td><p><code>end</code></p></td><td><p>Travel 未关闭。</p></td></tr></tbody></table>

### 错误 <span id="ho-web-can-errors-h" />

当前方法不会主动抛出业务错误；未知动作会返回 `false`。

## Travel.start <span id="ho-web-start-h" />

启动当前 Travel 会话。

### 签名 <span id="ho-web-start-signature-h" />

```typescript
start(): Promise<StartTravelResult>
```

### 参数 <span id="ho-web-start-params-h" />

无参数。

### 返回值 <span id="ho-web-start-returns-h" />

返回 `Promise<StartTravelResult>`。Promise 在会话启动完成、视频可播放后 resolve。

enter-travel 返回后，SDK 会在连接 RTC 前触发 `travelInfoReady`。晚订阅方可调用 `travel.getInfo()`；尚未返回时为 `null`。若响应中含非空 `firstFrame`，仍会紧随该事件触发 `firstFrameGenerated`。

#### StartTravelResult <span id="ho-web-start-result-h" />

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "50%" }} /></colgroup><thead><tr><th><p><strong>字段</strong></p></th><th><p><strong>类型</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p>encryptedTravelId</p></td><td><p>string</p></td><td><p>当前 Travel 会话 ID。</p></td></tr><tr><td><p>mode</p></td><td><p>number</p></td><td><p>会话模式：<code>1</code> = Adventure（漫游），<code>2</code> = Directing（剧情），<code>3</code> = 角色演绎。</p></td></tr><tr><td><p>creationModel</p></td><td><p>string</p></td><td><p>世界创建模型，常见值为 <code>simple</code> 或 <code>scriptlist</code>。</p></td></tr><tr><td><p>firstFrame</p></td><td><p>string | null</p></td><td><p>首帧图片 URL；服务端未返回时为 <code>null</code>。</p></td></tr><tr><td><p>maxExperienceTimeSec</p></td><td><p>60 | 90 | 120 | null</p></td><td><p>Adventure 最大体验时间（秒）；Directing、角色演绎或服务端未返回该字段时为 <code>null</code>。</p></td></tr><tr><td><p>aspectRatio</p></td><td><p>"9:16" | "16:9" | null</p></td><td><p>角色演绎画幅；其他模式或服务端未返回该字段时为 <code>null</code>。</p></td></tr></tbody></table>

### 错误 <span id="ho-web-start-errors-h" />

`start()` 会在以下情况 reject，并触发 `error` 事件。可通过 `isSdkError(err)` 判断，并读取 `err.code` 与 `err.message`。

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "75%" }} /></colgroup><thead><tr><th><p><strong>ErrorCode</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>10010002</code></p></td><td><p>SDK 功能开关关闭（<code>SDK\_FEATURE\_DISABLED</code>）</p></td></tr><tr><td><p><code>10020101</code></p></td><td><p>无法启动：当前状态不允许、Open Platform 未配置，或进入会话失败</p></td></tr><tr><td><p><code>10020102</code></p></td><td><p>无法启动：服务端返回的会话配置不完整</p></td></tr><tr><td><p><code>10020103</code></p></td><td><p>无法启动：建立视频流连接失败，或 SDK 功能开关请求失败</p></td></tr><tr><td><p><code>10020104</code></p></td><td><p>无法启动：等待视频流就绪超时（取 <code>streamReadyTimeout</code> 与服务端 <code>noStreamAutoEndTimeoutSec</code> 的较大值）</p></td></tr><tr><td><p><code>10020105</code></p></td><td><p>无法启动：等待视频可播放超时（受 <code>streamReadyTimeout</code> 控制，默认 15 秒）</p></td></tr><tr><td><p><code>10000001</code>–<code>10000012</code></p></td><td><p>Open Platform 参数、资源或服务端错误</p></td></tr></tbody></table>

## Travel.on("statusChanged") <span id="ho-web-onstatuschanged-h" />

订阅会话状态变化。

### 签名 <span id="ho-web-onstatuschanged-signature-h" />

```typescript
on("statusChanged", handler: (status: TravelStatus) => void): () => void
```

### 参数 <span id="ho-web-onstatuschanged-params-h" />

<table><colgroup><col style={{ width: "18.518519%" }} /><col style={{ width: "18.518519%" }} /><col style={{ width: "13.888889%" }} /><col style={{ width: "49.074074%" }} /></colgroup><thead><tr><th><p><strong>字段</strong></p></th><th><p><strong>类型</strong></p></th><th><p><strong>是否必填</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p>handler</p></td><td><p>(status: TravelStatus) => void</p></td><td><p>是</p></td><td><p>状态变化时调用的回调。</p></td></tr></tbody></table>

### 返回值 <span id="ho-web-onstatuschanged-returns-h" />

返回取消订阅函数。`TravelStatus` 取值为 `idle` / `prepare` / `running` / `paused` / `completed`。

### 错误 <span id="ho-web-onstatuschanged-errors-h" />

当前方法不会主动抛出业务错误。

## Travel.on("firstFrameGenerated") <span id="ho-web-onfirstframe-h" />

订阅首帧 URL 生成通知。

### 签名 <span id="ho-web-onfirstframe-signature-h" />

```typescript
on("firstFrameGenerated", handler: (firstFrame: string) => void): () => void
```

### 参数 <span id="ho-web-onfirstframe-params-h" />

<table><colgroup><col style={{ width: "18.518519%" }} /><col style={{ width: "18.518519%" }} /><col style={{ width: "13.888889%" }} /><col style={{ width: "49.074074%" }} /></colgroup><thead><tr><th><p><strong>字段</strong></p></th><th><p><strong>类型</strong></p></th><th><p><strong>是否必填</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p>handler</p></td><td><p>(firstFrame: string) => void</p></td><td><p>是</p></td><td><p>首帧 URL 可用时调用的回调。</p></td></tr></tbody></table>

### 返回值 <span id="ho-web-onfirstframe-returns-h" />

返回取消订阅函数。

### 行为 <span id="ho-web-onfirstframe-behavior-h" />

仅在 `travel.start()` 过程中触发。SDK 调用 Open Platform enter-travel 并拿到非空 `firstFrame` 后立即 emit，通常发生在 `statusChanged("prepare")` 之后、`start()` resolve 和视频可播放之前。若响应未返回首帧 URL，则不会触发。

### 错误 <span id="ho-web-onfirstframe-errors-h" />

当前方法不会主动抛出业务错误。

## Travel.onError <span id="ho-web-onerror-h" />

订阅会话运行时错误。

### 签名 <span id="ho-web-onerror-signature-h" />

```typescript
onError(handler: (error: unknown) => void): () => void
```

### 参数 <span id="ho-web-onerror-params-h" />

<table><colgroup><col style={{ width: "18.518519%" }} /><col style={{ width: "18.518519%" }} /><col style={{ width: "13.888889%" }} /><col style={{ width: "49.074074%" }} /></colgroup><thead><tr><th><p><strong>字段</strong></p></th><th><p><strong>类型</strong></p></th><th><p><strong>是否必填</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p>handler</p></td><td><p>(error: unknown) => void</p></td><td><p>是</p></td><td><p>运行时错误发生时调用的回调。</p></td></tr></tbody></table>

### 返回值 <span id="ho-web-onerror-returns-h" />

返回取消订阅函数。错误对象可通过 `isSdkError` 收窄为 `SdkError`。

### 错误 <span id="ho-web-onerror-errors-h" />

当前方法不会主动抛出业务错误。

## Travel.sendCommand <span id="ho-web-sendcommand-h" />

发送实时操控指令。

### 签名 <span id="ho-web-sendcommand-signature-h" />

```typescript
sendCommand(params: AdventureCommand): Promise<void>
```

### 参数 <span id="ho-web-sendcommand-params-h" />

#### AdventureCommand <span id="ho-web-sendcommand-adventurecommand-h" />

<table><colgroup><col style={{ width: "18.518519%" }} /><col style={{ width: "18.518519%" }} /><col style={{ width: "13.888889%" }} /><col style={{ width: "49.074074%" }} /></colgroup><thead><tr><th><p><strong>字段</strong></p></th><th><p><strong>类型</strong></p></th><th><p><strong>是否必填</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p>translation</p></td><td><p>string</p></td><td><p>否</p></td><td><p>移动方向。未传时按 <code>None</code> 发送。</p></td></tr><tr><td><p>rotation</p></td><td><p>string</p></td><td><p>否</p></td><td><p>视角旋转。未传时按 <code>None</code> 发送。</p></td></tr><tr><td><p>interaction</p></td><td><p>string</p></td><td><p>否</p></td><td><p>交互动作。未传时按 <code>None</code> 发送。</p></td></tr></tbody></table>

#### 控制指令参考 <span id="ho-web-sendcommand-reference-h" />

##### `translation` — 移动方向 <span id="ho-web-sendcommand-translation-h" />

描述角色的移动方向，支持 8 个方向及组合。

<table><colgroup><col style={{ width: "50%" }} /><col style={{ width: "50%" }} /></colgroup><thead><tr><th><p><strong>值</strong></p></th><th><p><strong>方向</strong></p></th></tr></thead><tbody><tr><td><p><code>"Front"</code></p></td><td><p>前</p></td></tr><tr><td><p><code>"Back"</code></p></td><td><p>后</p></td></tr><tr><td><p><code>"Left"</code></p></td><td><p>左</p></td></tr><tr><td><p><code>"Right"</code></p></td><td><p>右</p></td></tr><tr><td><p><code>"Front\_Left"</code></p></td><td><p>左前</p></td></tr><tr><td><p><code>"Front\_Right"</code></p></td><td><p>右前</p></td></tr><tr><td><p><code>"Back\_Left"</code></p></td><td><p>左后</p></td></tr><tr><td><p><code>"Back\_Right"</code></p></td><td><p>右后</p></td></tr><tr><td><p><code>"None"</code></p></td><td><p>静止</p></td></tr></tbody></table>

##### `rotation` — 视角旋转 <span id="ho-web-sendcommand-rotation-h" />

模拟鼠标方向的视角转动，支持 8 个方向。

<table><colgroup><col style={{ width: "50%" }} /><col style={{ width: "50%" }} /></colgroup><thead><tr><th><p><strong>值</strong></p></th><th><p><strong>方向</strong></p></th></tr></thead><tbody><tr><td><p><code>"Mouse\_Up"</code></p></td><td><p>上</p></td></tr><tr><td><p><code>"Mouse\_Down"</code></p></td><td><p>下</p></td></tr><tr><td><p><code>"Mouse\_Left"</code></p></td><td><p>左</p></td></tr><tr><td><p><code>"Mouse\_Right"</code></p></td><td><p>右</p></td></tr><tr><td><p><code>"Mouse\_Up\_Left"</code></p></td><td><p>左上</p></td></tr><tr><td><p><code>"Mouse\_Up\_Right"</code></p></td><td><p>右上</p></td></tr><tr><td><p><code>"Mouse\_Down\_Left"</code></p></td><td><p>左下</p></td></tr><tr><td><p><code>"Mouse\_Down\_Right"</code></p></td><td><p>右下</p></td></tr><tr><td><p><code>"None"</code></p></td><td><p>无</p></td></tr></tbody></table>

##### `interaction` — 交互动作 <span id="ho-web-sendcommand-interaction-h" />

<table><colgroup><col style={{ width: "50%" }} /><col style={{ width: "50%" }} /></colgroup><thead><tr><th><p><strong>值</strong></p></th><th><p><strong>动作</strong></p></th></tr></thead><tbody><tr><td><p><code>"Jump"</code></p></td><td><p>跳跃</p></td></tr><tr><td><p><code>"Attack"</code></p></td><td><p>攻击</p></td></tr><tr><td><p><code>"Crouch"</code></p></td><td><p>蹲下</p></td></tr><tr><td><p><code>"Sprint"</code></p></td><td><p>冲刺</p></td></tr><tr><td><p><code>"None"</code></p></td><td><p>无</p></td></tr></tbody></table>

### 返回值 <span id="ho-web-sendcommand-returns-h" />

返回 `Promise<void>`。指令提交完成后 resolve。

### 错误 <span id="ho-web-sendcommand-errors-h" />

`sendCommand()` 会在以下情况 reject：

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "75%" }} /></colgroup><thead><tr><th><p><strong>ErrorCode</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>10010001</code></p></td><td><p><code>params</code>、移动、视角旋转或交互动作参数不合法</p></td></tr><tr><td><p><code>10020501</code></p></td><td><p>当前状态/会话模式不允许发送指令，或视频流侧指令发送失败</p></td></tr></tbody></table>

## Travel.sendInstruct <span id="ho-web-sendinstruct-h" />

发送实时导演或提示词内容。

### 签名 <span id="ho-web-sendinstruct-signature-h" />

```typescript
sendInstruct(params: InstructData): Promise<void>
```

### 参数 <span id="ho-web-sendinstruct-params-h" />

#### InstructData <span id="ho-web-sendinstruct-data-h" />

<table><colgroup><col style={{ width: "18.518519%" }} /><col style={{ width: "18.518519%" }} /><col style={{ width: "13.888889%" }} /><col style={{ width: "49.074074%" }} /></colgroup><thead><tr><th><p><strong>字段</strong></p></th><th><p><strong>类型</strong></p></th><th><p><strong>是否必填</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p>content</p></td><td><p>string</p></td><td><p>是</p></td><td><p>要发送的提示词内容。</p></td></tr></tbody></table>

### 返回值 <span id="ho-web-sendinstruct-returns-h" />

返回 `Promise<void>`。Open Platform 接收并处理完成后 resolve。

### 错误 <span id="ho-web-sendinstruct-errors-h" />

`sendInstruct()` 会在以下情况 reject，并触发 `error` 事件：

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "75%" }} /></colgroup><thead><tr><th><p><strong>ErrorCode</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>10020101</code></p></td><td><p>会话尚未启动</p></td></tr><tr><td><p><code>10020601</code></p></td><td><p>发送实时导演指令失败</p></td></tr><tr><td><p><code>10000001</code>–<code>10000012</code></p></td><td><p>Open Platform 参数、资源或服务端错误</p></td></tr></tbody></table>

## Travel.pause <span id="ho-web-pause-h" />

暂停当前会话。

### 签名 <span id="ho-web-pause-signature-h" />

```typescript
pause(): Promise<void>
```

### 参数 <span id="ho-web-pause-params-h" />

无参数。

### 返回值 <span id="ho-web-pause-returns-h" />

返回 `Promise<void>`。视频停止播放后 resolve。

### 错误 <span id="ho-web-pause-errors-h" />

`pause()` 会在以下情况 reject：

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "75%" }} /></colgroup><thead><tr><th><p><strong>ErrorCode</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>10020201</code></p></td><td><p>当前状态、会话模式或会话能力不允许暂停，或暂停请求失败</p></td></tr><tr><td><p><code>10020202</code></p></td><td><p>等待 backend 上报视频流状态为 paused 超时（15 秒）</p></td></tr><tr><td><p><code>10000001</code>–<code>10000012</code></p></td><td><p>Open Platform 参数、资源或服务端错误</p></td></tr></tbody></table>

## Travel.resume <span id="ho-web-resume-h" />

恢复已暂停的会话。

### 签名 <span id="ho-web-resume-signature-h" />

```typescript
resume(): Promise<void>
```

### 参数 <span id="ho-web-resume-params-h" />

无参数。

### 返回值 <span id="ho-web-resume-returns-h" />

返回 `Promise<void>`。视频恢复可播放后 resolve。

### 错误 <span id="ho-web-resume-errors-h" />

`resume()` 会在以下情况 reject：

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "75%" }} /></colgroup><thead><tr><th><p><strong>ErrorCode</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>10020301</code></p></td><td><p>当前状态、会话模式或会话能力不允许恢复，或恢复请求失败</p></td></tr><tr><td><p><code>10020302</code></p></td><td><p>等待视频恢复可播放超时（15 秒）</p></td></tr><tr><td><p><code>10000001</code>–<code>10000012</code></p></td><td><p>Open Platform 参数、资源或服务端错误</p></td></tr></tbody></table>

## Travel.rewind <span id="ho-web-rewind-h" />

将当前会话回退到指定秒数。

### 签名 <span id="ho-web-rewind-signature-h" />

```typescript
rewind(params: RewindTravelParams): Promise<RewindTravelResult>
```

### 参数 <span id="ho-web-rewind-params-h" />

#### RewindTravelParams <span id="ho-web-rewind-params-type-h" />

<table><colgroup><col style={{ width: "18.518519%" }} /><col style={{ width: "18.518519%" }} /><col style={{ width: "13.888889%" }} /><col style={{ width: "49.074074%" }} /></colgroup><thead><tr><th><p><strong>字段</strong></p></th><th><p><strong>类型</strong></p></th><th><p><strong>是否必填</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p>rewindToSec</p></td><td><p>number</p></td><td><p>是</p></td><td><p>要回退到的秒数，仅支持 4 的整数倍（如 <code>4</code>、<code>8</code>、<code>12</code>）。非整数倍由服务端向下取整（如传 <code>7</code> 取 <code>4</code>）。</p></td></tr></tbody></table>

### 返回值 <span id="ho-web-rewind-returns-h" />

返回 `Promise<RewindTravelResult>`。回退完成并恢复播放后 resolve。

#### RewindTravelResult <span id="ho-web-rewind-result-h" />

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "50%" }} /></colgroup><thead><tr><th><p><strong>字段</strong></p></th><th><p><strong>类型</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p>resumedAtSec</p></td><td><p>number</p></td><td><p>服务端实际恢复播放的秒数。</p></td></tr></tbody></table>

### 错误 <span id="ho-web-rewind-errors-h" />

`rewind()` 会在以下情况 reject，并触发 `error` 事件：

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "75%" }} /></colgroup><thead><tr><th><p><strong>ErrorCode</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>10020101</code></p></td><td><p>会话尚未启动</p></td></tr><tr><td><p><code>10020401</code></p></td><td><p>无法回退：须先暂停且视频已停止播放，或回退请求/重连 RTC 失败</p></td></tr><tr><td><p><code>10020402</code></p></td><td><p>回退后等待视频恢复超时（15 秒）</p></td></tr><tr><td><p><code>10000001</code>–<code>10000012</code></p></td><td><p>Open Platform 参数、资源或服务端错误</p></td></tr></tbody></table>

## Travel.end <span id="ho-web-end-h" />

结束当前会话并释放相关资源。

### 签名 <span id="ho-web-end-signature-h" />

```typescript
end(): Promise<void>
```

### 参数 <span id="ho-web-end-params-h" />

无参数。

### 返回值 <span id="ho-web-end-returns-h" />

返回 `Promise<void>`。清理流程结束后 resolve。

### 错误 <span id="ho-web-end-errors-h" />

清理过程中的错误不会向调用方抛出；`end()` 会尽量完成资源释放。

## 错误处理 <span id="ho-web-errorcodes-h" />

SDK 通过 Promise reject 或 `error` 事件暴露运行时错误。错误对象为 `SdkError`，可通过 `isSdkError(err)` 判断，并读取 `err.code` 与 `err.message`。

Open Platform 返回的可识别错误会映射到 `10000001`–`10000012` 区间；`err.message` 为平台返回的说明文案。各 Travel 方法特有的错误码见对应 API 的错误小节。

### ErrorCode 一览 <span id="ho-web-errorcodes-list-h" />

错误码分段约定：

- `100000xx`：Open Platform 映射错误
- `1001xxxx`：Engine 客户端错误
- `1002xxxx`：Travel 客户端错误

<table><colgroup><col style={{ width: "20.061728%" }} /><col style={{ width: "30.092593%" }} /><col style={{ width: "49.845679%" }} /></colgroup><thead><tr><th><p><strong>code</strong></p></th><th><p><strong>name</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>10000001</code></p></td><td><p><code>OPEN\_PLATFORM\_PARAM\_INVALID</code></p></td><td><p>请求参数无效（Open Platform 返回）</p></td></tr><tr><td><p><code>10000002</code></p></td><td><p><code>OPEN\_PLATFORM\_RESOURCE\_NOT\_FOUND</code></p></td><td><p>资源不存在（Travel 不存在 / 不归属 / 跨 workspace / 产物未就绪）</p></td></tr><tr><td><p><code>10000003</code></p></td><td><p><code>OPEN\_PLATFORM\_WORLD\_NOT\_OWNED</code></p></td><td><p>世界不存在、已删除或不属于当前开发者</p></td></tr><tr><td><p><code>10000004</code></p></td><td><p><code>OPEN\_PLATFORM\_SYSTEM\_ERROR</code></p></td><td><p>系统错误</p></td></tr><tr><td><p><code>10000005</code></p></td><td><p><code>OPEN\_PLATFORM\_TICKET\_INVALID</code></p></td><td><p>ticket 无效或已过期</p></td></tr><tr><td><p><code>10000006</code></p></td><td><p><code>OPEN\_PLATFORM\_TICKET\_USED</code></p></td><td><p>ticket 已使用（一次性凭证）</p></td></tr><tr><td><p><code>10000007</code></p></td><td><p><code>OPEN\_PLATFORM\_WORLD\_NOT\_READY</code></p></td><td><p>世界状态非 ready，不可进入</p></td></tr><tr><td><p><code>10000008</code></p></td><td><p><code>OPEN\_PLATFORM\_INFERENCE\_ALLOCATE\_FAILED</code></p></td><td><p>推理资源分配失败（席位不足、推流创建失败、Session 初始化失败等）</p></td></tr><tr><td><p><code>10000009</code></p></td><td><p><code>OPEN\_PLATFORM\_MAIN\_API\_KEY\_REQUIRED</code></p></td><td><p>当前接口仅允许主 API Key（临时 API Key 不可用）</p></td></tr><tr><td><p><code>10000010</code></p></td><td><p><code>OPEN\_PLATFORM\_CONTENT\_MODERATION</code></p></td><td><p>输入内容违规（内容安审拦截）</p></td></tr><tr><td><p><code>10000011</code></p></td><td><p><code>OPEN\_PLATFORM\_CONTENT\_COPYRIGHT</code></p></td><td><p>输入图片版权 / IP 违规</p></td></tr><tr><td><p><code>10000012</code></p></td><td><p><code>OPEN\_PLATFORM\_STATE\_CONFLICT</code></p></td><td><p>请求与当前资源状态冲突</p></td></tr><tr><td><p><code>10010001</code></p></td><td><p><code>INVALID\_ARGUMENT</code></p></td><td><p>SDK 客户端入参校验失败（非 Open Platform 映射）</p></td></tr><tr><td><p><code>10010002</code></p></td><td><p><code>SDK\_FEATURE\_DISABLED</code></p></td><td><p>SDK 功能开关关闭</p></td></tr><tr><td><p><code>10010101</code></p></td><td><p><code>ACTIVE\_TRAVEL\_EXISTS</code></p></td><td><p>已有进行中的 Travel</p></td></tr><tr><td><p><code>10020001</code></p></td><td><p><code>STREAM\_DISCONNECTED\_WHILE\_PLAYING</code></p></td><td><p>播放中视频流断流</p></td></tr><tr><td><p><code>10020101</code></p></td><td><p><code>START\_REQUEST\_FAILED</code></p></td><td><p>启动会话请求失败</p></td></tr><tr><td><p><code>10020102</code></p></td><td><p><code>START\_RTC\_CONFIG\_MISSING</code></p></td><td><p>启动时视频流配置缺失</p></td></tr><tr><td><p><code>10020103</code></p></td><td><p><code>START\_JOIN\_CHANNEL\_FAILED</code></p></td><td><p>视频流连接失败</p></td></tr><tr><td><p><code>10020104</code></p></td><td><p><code>START\_REMOTE\_USER\_TIMEOUT</code></p></td><td><p>等待视频流就绪超时</p></td></tr><tr><td><p><code>10020105</code></p></td><td><p><code>START\_STREAM\_TIMEOUT</code></p></td><td><p>等待视频可播放超时</p></td></tr><tr><td><p><code>10020201</code></p></td><td><p><code>PAUSE\_REQUEST\_FAILED</code></p></td><td><p>暂停请求失败</p></td></tr><tr><td><p><code>10020202</code></p></td><td><p><code>PAUSE\_STREAM\_TIMEOUT</code></p></td><td><p>等待视频暂停超时</p></td></tr><tr><td><p><code>10020301</code></p></td><td><p><code>RESUME\_REQUEST\_FAILED</code></p></td><td><p>恢复请求失败</p></td></tr><tr><td><p><code>10020302</code></p></td><td><p><code>RESUME\_STREAM\_TIMEOUT</code></p></td><td><p>等待视频恢复超时</p></td></tr><tr><td><p><code>10020401</code></p></td><td><p><code>REWIND\_REQUEST\_FAILED</code></p></td><td><p>回退请求失败</p></td></tr><tr><td><p><code>10020402</code></p></td><td><p><code>REWIND\_STREAM\_TIMEOUT</code></p></td><td><p>回退后等待视频恢复超时</p></td></tr><tr><td><p><code>10020501</code></p></td><td><p><code>SEND\_COMMAND\_FAILED</code></p></td><td><p>发送实时操控指令失败</p></td></tr><tr><td><p><code>10020601</code></p></td><td><p><code>INSTRUCT\_REQUEST\_FAILED</code></p></td><td><p>发送实时导演指令失败</p></td></tr><tr><td><p><code>10020701</code></p></td><td><p><code>END\_REQUEST\_FAILED</code></p></td><td><p>结束会话请求失败</p></td></tr></tbody></table>

## 其他导出 <span id="ho-web-exports-h" />

### Runtime exports <span id="ho-web-runtime-exports-h" />

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "50%" }} /></colgroup><thead><tr><th><p><strong>导出</strong></p></th><th><p><strong>类型</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>HappyOysterEngine</code></p></td><td><p>class</p></td><td><p>SDK client，负责配置 Open Platform、更新 token 和创建 Travel。</p></td></tr><tr><td><p><code>HappyOysterEngine.version</code></p></td><td><p>string</p></td><td><p>当前 SDK 版本号。</p></td></tr><tr><td><p><code>HappyOysterEngine.metadata</code></p></td><td><p>SDKMetadata</p></td><td><p>当前 SDK 包名、版本和包渠道。</p></td></tr><tr><td><p><code>ErrorCode</code></p></td><td><p>const</p></td><td><p>SDK 对外暴露的错误码常量对象。</p></td></tr><tr><td><p><code>isSdkError</code></p></td><td><p>function</p></td><td><p>判断未知错误是否为 SDK 标准错误。</p></td></tr></tbody></table>

### ErrorCode <span id="ho-web-errorcode-h" />

SDK 对外暴露的错误码常量对象。调用方可以用它和 `SdkError.code` 做稳定比较，避免在业务代码里散落数字字面量。

```typescript
import { ErrorCode } from '@happy-oyster/js-sdk'
```

### isSdkError <span id="ho-web-issdkerror-h" />

判断未知错误是否为 SDK 标准错误。返回 `true` 后，TypeScript 会把错误收窄为 `SdkError`，可以安全读取 `code` 与 `message`。

```typescript
isSdkError(error: unknown): error is SdkError
```

```typescript
try {
  await travel.start()
} catch (err) {
  if (isSdkError(err) && err.code === ErrorCode.OPEN_PLATFORM_TICKET_INVALID) {
    // Request a new Travel ticket, then create a new Travel.
  }
}
```

## 公开类型 <span id="ho-web-public-types-h" />

以下类型从 package entry 导出，可直接从 `@happy-oyster/js-sdk` 引入。它们只在 TypeScript 编译期存在，不会产生运行时代码。

<table><colgroup><col style={{ width: "33.333333%" }} /><col style={{ width: "66.666667%" }} /></colgroup><thead><tr><th><p><strong>类型</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>SDKConfig</code></p></td><td><p><code>HappyOysterEngine</code> 构造参数类型。</p></td></tr><tr><td><p><code>LogLevel</code></p></td><td><p>SDK 日志等级：<code>verbose</code> / <code>debug</code> / <code>info</code> / <code>warn</code> / <code>error</code> / <code>none</code>。</p></td></tr><tr><td><p><code>SDKMetadata</code></p></td><td><p>SDK 包元信息：<code>version</code>、<code>packageName</code>、<code>packageChannel</code>。</p></td></tr><tr><td><p><code>SDKPackageChannel</code></p></td><td><p>SDK 包渠道：<code>internal</code> / <code>public</code> / <code>unknown</code>。</p></td></tr><tr><td><p><code>CreateTravelConfig</code></p></td><td><p><code>createTravel(config)</code> 的参数类型。</p></td></tr><tr><td><p><code>StartTravelResult</code></p></td><td><p><code>start()</code> resolve 后返回的会话元信息。</p></td></tr><tr><td><p><code>TravelInfo</code></p></td><td><p>在 <code>travelInfoReady</code> 事件、<code>getInfo()</code> 和 <code>StartTravelResult</code> 中使用的会话元信息。</p></td></tr><tr><td><p><code>TravelAspectRatio</code></p></td><td><p>角色演绎画幅：<code>"9:16"</code> / <code>"16:9"</code>。</p></td></tr><tr><td><p><code>Travel</code></p></td><td><p><code>createTravel()</code> 返回的 public session contract。</p></td></tr><tr><td><p><code>TravelStatus</code></p></td><td><p>SDK 本地会话状态：<code>idle</code> / <code>prepare</code> / <code>running</code> / <code>paused</code> / <code>completed</code>。</p></td></tr><tr><td><p><code>TravelAction</code></p></td><td><p><code>can(action)</code> 支持的动作名。</p></td></tr><tr><td><p><code>AdventureCommand</code></p></td><td><p><code>sendCommand(params)</code> 的参数类型。</p></td></tr><tr><td><p><code>InstructData</code></p></td><td><p><code>sendInstruct(params)</code> 的参数类型。</p></td></tr><tr><td><p><code>RewindTravelParams</code></p></td><td><p><code>rewind(params)</code> 的参数类型。</p></td></tr><tr><td><p><code>RewindTravelResult</code></p></td><td><p><code>rewind(params)</code> resolve 后返回的数据类型。</p></td></tr><tr><td><p><code>SDKError</code></p></td><td><p>包含 <code>code</code> 和 <code>message</code> 的 SDK 错误形状。</p></td></tr><tr><td><p><code>SdkError</code></p></td><td><p>运行时 <code>Error</code> 与 <code>SDKError</code> 组合后的错误类型。</p></td></tr><tr><td><p><code>ErrorCodeValue</code></p></td><td><p><code>ErrorCode</code> 对象中所有错误码值的联合类型。</p></td></tr></tbody></table>
