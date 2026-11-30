> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# HappyOyster iOS SDK API参考

> HappyOyster iOS SDK 入口为进程级单例 HappyOysterEngine.shared ，业务方法均为 async throws ，失败时抛出 OysterSDKError 。一次体验由 OysterTravel 句柄承载，支持 UIKit 与 SwiftUI。

<Note>
  HappyOyster 当前仅提供 Adventure 模式；Directing 与 Acting 暂不支持。本文涉及 Directing / Acting 模式的方法仅供 SDK 能力参考。
</Note>

本文档是 HappyOyster iOS SDK 的<strong>对外功能描述 + 接口细节参考</strong>：逐个说明公开类型与方法的<strong>参数、使用时机、用法与简单示例</strong>。

<strong>完整接入流程</strong>（工程搭建、依赖配置、服务端配合、端到端跑通）见 [HappyOyster iOS SDK 接入指南](/api-reference/world-model/happyoyster-ios-sdk-integration-guide)，本文不再重复。

## 核心概念 <span id="ho-ios-concepts-h" />

先建立几个名词，便于阅读后文。

<table><colgroup><col style={{ width: "18.518519%" }} /><col style={{ width: "81.481481%" }} /></colgroup><thead><tr><th><p><strong>概念</strong></p></th><th><p><strong>说明</strong></p></th></tr></thead><tbody><tr><td><p><strong>token</strong></p></td><td><p><strong>HTTP 鉴权 token（千问AI平台临时 API Key）</strong>。由你的服务端调用千问AI平台接口换取后下发，经 <code>updateToken(\_:)</code> 注入；SDK 以 HTTP Bearer 方式携带它请求网关。SDK 只保存最新一个，不持久化、不刷新，过期后由你重新换取并再次注入。</p></td></tr><tr><td><p><strong>ticket</strong></p></td><td><p><strong>一次性体验凭证</strong>。由你的服务端调用开放平台 <code>get-travel-credential</code> 换取（前缀 <code>tk\_</code>，有效期 <strong>30 分钟</strong>，一次性），作为 <code>createTravel(ticket:)</code> 入参；体验结束或过期后即失效，不可复用。</p></td></tr><tr><td><p><strong>World</strong></p></td><td><p>AI 世界，含角色、场景。由你的服务端创建与管理，SDK 不涉及。</p></td></tr><tr><td><p><strong>Travel</strong></p></td><td><p>一次实时体验，对应一个 <code>OysterTravel</code> 句柄。<strong>单次使用</strong>，到达终态后失效，需经 engine 重新 <code>createTravel</code>。</p></td></tr><tr><td><p><strong>会话状态</strong></p></td><td><p><code>OysterTravelStatus</code>：<code>idle → prepare → running → pausing → paused</code>（paused 经重连回 <code>prepare → running</code>），外加两终态 <code>ended</code> / <code>failed</code>（详见"事件与状态"章节）。</p></td></tr><tr><td><p><strong>模式</strong></p></td><td><p><code>adventure</code>（世界探索，方向/视角/动作指令）、<code>directing</code>（实时导演，文本驱动剧情）或 <code>acting</code>（角色演绎，文本驱动人物演绎）。<code>start()</code> 返回的 <code>mode</code> 据此决定 UI，各模式可用的接口见"概览"章节。</p></td></tr></tbody></table>

## 概览 <span id="ho-ios-overview-h" />

集成本 SDK 后，你的 App 可进入由 AI 实时生成的「世界」，以<strong>世界探索模式（adventure）</strong>、<strong>实时导演模式（directing）</strong>或<strong>角色演绎模式（acting）</strong>进行实时互动视频体验：开始体验 → 实时播放 → 实时互动 → 过程控制（暂停/恢复/回溯/结束）→ 状态与错误回调。

各模式可用的能力不同，请按 `start()` 返回的 `mode` 决定 UI：

<table><colgroup><col style={{ width: "40%" }} /><col style={{ width: "20%" }} /><col style={{ width: "20%" }} /><col style={{ width: "20%" }} /></colgroup><thead><tr><th><p><strong>能力</strong></p></th><th><p><strong>adventure</strong></p></th><th><p><strong>directing</strong></p></th><th><p><strong>acting</strong></p></th></tr></thead><tbody><tr><td><p><code>sendCommand</code>（方向/视角/动作）</p></td><td><p>支持</p></td><td><p>不支持</p></td><td><p>不支持</p></td></tr><tr><td><p><code>sendInstruct</code>（文本指令）</p></td><td><p>不支持</p></td><td><p>支持</p></td><td><p><strong>支持</strong></p></td></tr><tr><td><p><code>pause()</code> / <code>resume()</code></p></td><td><p>不支持</p></td><td><p>支持</p></td><td><p><strong>支持</strong></p></td></tr><tr><td><p><code>rewind(toSec:)</code></p></td><td><p>不支持</p></td><td><p>支持</p></td><td><p><strong>不支持，请隐藏入口</strong></p></td></tr><tr><td><p><code>end()</code></p></td><td><p>支持</p></td><td><p>支持</p></td><td><p>支持</p></td></tr><tr><td><p><code>start(maxExperienceTimeSec:)</code></p></td><td><p>生效</p></td><td><p>忽略</p></td><td><p>忽略</p></td></tr></tbody></table>

<Note>
  `acting` 世界为竖屏优先：`start()` 返回的 `aspectRatio` 给出本次体验的画幅（`9:16` / `16:9`），建议在拉流前据此决定播放器方向与容器尺寸（见"数据模型"章节）。
</Note>

`import HappyOysterSDK`，核心入口是两个类型。

<strong>`HappyOysterEngine`</strong> —— 编排入口，进程级单例 `HappyOysterEngine.shared`。

<table><colgroup><col style={{ width: "40%" }} /><col style={{ width: "60%" }} /></colgroup><thead><tr><th><p><strong>方法 / 属性</strong></p></th><th><p><strong>说明</strong></p></th></tr></thead><tbody><tr><td><p><code>initialize(config:)</code></p></td><td><p>初始化运行时并自动注册实时引擎（<code>createTravel</code> 前一次）</p></td></tr><tr><td><p><code>updateToken(\_:)</code></p></td><td><p>注入 / 更新 HTTP 鉴权 token</p></td></tr><tr><td><p><code>createTravel(ticket:)</code></p></td><td><p>用一次性凭证创建会话句柄</p></td></tr><tr><td><p><code>cleanup()</code></p></td><td><p>释放资源（可再 <code>initialize</code>）</p></td></tr><tr><td><p><code>version</code></p></td><td><p>当前 SDK 版本号</p></td></tr></tbody></table>

<strong>`OysterTravel`</strong> —— 一次体验的会话句柄，由 `createTravel(ticket:)` 创建。

<table><colgroup><col style={{ width: "40%" }} /><col style={{ width: "60%" }} /></colgroup><thead><tr><th><p><strong>方法 / 属性</strong></p></th><th><p><strong>说明</strong></p></th></tr></thead><tbody><tr><td><p><code>videoView</code> / <code>OysterVideoView(travel:)</code></p></td><td><p>播放视图（UIKit / SwiftUI）</p></td></tr><tr><td><p><code>events</code> / <code>status</code></p></td><td><p>状态变更 + 错误推送流 / 可观察的当前状态</p></td></tr><tr><td><p><code>start()</code> / <code>start(maxExperienceTimeSec:)</code></p></td><td><p>建连播放（可选请求世界探索模式体验的最大时长）</p></td></tr><tr><td><p><code>sendInstruct(content:)</code></p></td><td><p>实时导演模式文本指令</p></td></tr><tr><td><p><code>sendCommand(\_:)</code> / <code>flushCommands()</code></p></td><td><p>世界探索模式操控</p></td></tr><tr><td><p><code>pause()</code> / <code>resume()</code></p></td><td><p>暂停 / 恢复（<code>directing</code> 与 <code>acting</code> 支持）</p></td></tr><tr><td><p><code>rewind(toSec:)</code></p></td><td><p>回溯（仅 paused）</p></td></tr><tr><td><p><code>end()</code></p></td><td><p>结束（幂等，务必调用）</p></td></tr><tr><td><p><code>pauseLocalAudioCapture()</code> / <code>resumeLocalAudioCapture()</code></p></td><td><p>临时让出 / 恢复麦克风</p></td></tr></tbody></table>

此外还有几个辅助导出：`OysterLog` 用于接管 SDK 内部日志；`HappyOysterEngine.version` 读取版本号；`OysterVideoView` 是 SwiftUI 播放视图（与 `videoView` 等价）。用法见后文。

生命周期：<strong>初始化 → 注入 token → 创建会话 → 挂载视频 + 订阅事件 → start 播放 → 互动 → end</strong>。SDK 不负责世界的创建与管理（由你的服务端完成），也不暴露底层实时通信细节。

## 快速上手 <span id="ho-ios-quickstart-h" />

一段从初始化到结束的完整流程，分步注释。各 API 的细节见"API 参考"章节。

```swift
import HappyOysterSDK

// 1) 初始化（App 启动后尽早，createTravel 前一次）
let engine = HappyOysterEngine.shared
engine.initialize(config: OysterConfig(
    apiHost: "maas.qianwenaiapi.com",// 网关地址获取参考千问AI平台文档
    model: "happyoyster-1.0-adventure"                  // 已开通的模型名（含版本），必填；取值见 HappyOyster 系列模型文档
))

// 2)（可选）接管日志：设置等级 + 自定义打印
OysterLog.setMinimumLevel(.info)
OysterLog.setHandler { level, tag, message in
    print("[Oyster][\(level)][\(tag)] \(message)")
}

// 3) 注入 HTTP 鉴权 token（千问AI平台临时 API Key，由你的服务端下发）
engine.updateToken(temporaryApiKey)

// 4) 用一次性 ticket 创建会话句柄（尚未建连）
let travel = try engine.createTravel(ticket: ticket)

Task { @MainActor in
    // 5) 挂载视频（UIKit；SwiftUI 用 OysterVideoView(travel:)）
    containerView.addSubview(travel.videoView)

    // 6) start 前就订阅事件，避免漏掉早期状态
    let eventTask = Task {
        for await event in travel.events {
            switch event {
            case .statusChanged(let status): render(status)   // 见"事件与状态"章节
            case .error(let error):          handle(error)     // 见"错误码"章节 error.code / error.kind
            }
        }
    }

    do {
        // 7) 建连播放
        let data = try await travel.start()

        // 8) 按模式互动：adventure 走操控指令，directing / acting 走文本指令
        if data.mode == .adventure {
            travel.sendCommand(OysterAdventureCommand(translation: .front))
        } else {
            _ = try await travel.sendInstruct(content: "突然下起了大雨")
        }
    } catch let error as OysterSDKError {
        handle(error)
    }

    // 9) 任意退出路径都收口到一次 end()
    _ = try? await travel.end()
    eventTask.cancel()
}

// 退出 SDK / 切换网关：await engine.cleanup()
```

<Note>
  工程搭建、依赖配置（含必须引入的 AliRTC 适配器与厂商二进制）、服务端配合与端到端跑通，见示例工程文档。
</Note>

## 环境要求 <span id="ho-ios-env-h" />

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "75%" }} /></colgroup><thead><tr><th><p><strong>项</strong></p></th><th><p><strong>要求</strong></p></th></tr></thead><tbody><tr><td><p>最低系统</p></td><td><p>iOS 15.0+（公开类型均标 <code>@available(iOS 15.0, \*)</code>）</p></td></tr><tr><td><p>语言</p></td><td><p>Swift（<code>async/await</code>）</p></td></tr><tr><td><p>并发</p></td><td><p>主线程访问（入口类型标 <code>@MainActor</code>）</p></td></tr><tr><td><p>网络</p></td><td><p>需可访问公网</p></td></tr><tr><td><p>权限</p></td><td><p><code>Info.plist</code> 须配 <code>NSMicrophoneUsageDescription</code>（见下）</p></td></tr></tbody></table>

<strong>麦克风权限</strong>：实时互动视频体验需要建立一条<strong>双向（上行 + 下行）实时音视频通道</strong>，因此 SDK 运行期间会占用本地麦克风——<strong>这并非录音</strong>。`Info.plist` 必须提供 `NSMicrophoneUsageDescription`，否则启动实时采集时会崩溃。当你需要独占麦克风（如语音识别）时，用 `pauseLocalAudioCapture()` / `resumeLocalAudioCapture()` 临时让出与恢复（见"OysterTravel"章节）。

## 引入与鉴权 <span id="ho-ios-import-auth-h" />

### 引入与依赖 <span id="ho-ios-import-h" />

代码层面 `import HappyOysterSDK` 即可。SDK 以预编译二进制（xcframework）按 CocoaPods subspec 分发，已发布到 CocoaPods 公开 Trunk——在 `Podfile` 中声明依赖：

```ruby
# HappyOysterSDK / AliVCSDK_ARTC 均发布在 CocoaPods 公开源。
pod 'HappyOysterSDK', '1.0.3'              # 聚合入口（Core + World）
pod 'HappyOysterSDK/UI', '1.0.3'           # 可选：默认 UI 组件（视频视图、操控 HUD）
pod 'HappyOysterSDK/StreamAliRTC', '1.0.3' # 视频流 + AliRTC 引擎适配器（已依赖 Stream）

# RTC 厂商二进制：SDK 弱引用、不随 SDK 分发，由集成方自行引入。
pod 'AliVCSDK_ARTC', '7.11.0'
```

<Note>
  引入 `HappyOysterSDK/StreamAliRTC` 时 <strong>`AliVCSDK_ARTC` 为必需</strong>：缺失时 SDK 会静默回落 Loopback——能连上、状态走到 `running`，但<strong>黑屏不报错</strong>。
</Note>

工程搭建与端到端初始化流程由示例工程承担，见示例工程文档。本文聚焦接口本身。

### 鉴权模型 <span id="ho-ios-auth-h" />

SDK <strong>不获取、不刷新 token</strong>，保持轻量。鉴权分两层，集成方负责生命周期管理：

1. <strong>HTTP 鉴权 token（千问AI平台临时 API Key）</strong>：由你的服务端调用千问AI平台接口换取后下发，经 `updateToken(_:)` 注入。SDK 内部部分服务<strong>直接调用千问AI平台网关</strong>，携带该 token 鉴权——因此它必须是千问AI平台侧签发的临时 API Key，而非你自有业务服务的 token。SDK 只保存最新一个，不持久化、不刷新；过期后由你重新换取并再次注入。
2. <strong>一次性体验凭证</strong> `ticket`：由你的服务端调用开放平台 `get-travel-credential` 换取（前缀 `tk_`，有效期 <strong>30 分钟</strong>，一次性），作为 `createTravel(ticket:)` 入参；体验结束（正常或异常）或过期后即失效，不可复用。

<Note>
  AK、签名密钥等高权限只存在于你的服务端，客户端 SDK 永不接触；客户端拿到的始终是短时效临时 API Key。
</Note>

<Note>
  <strong>Feature Gate（远程开关 / 强制升级）</strong>：服务端可远程关停 SDK 或设定最低支持版本。被禁用时，受控调用（`start` / `pause` / `resume` / `rewind` / `sendInstruct` / `sendCommand`）会拒绝并透出 `108001`，进行中的体验会被 SDK 主动终止（见"错误码"章节）；`OysterSDKError.raw` 里带可读的禁用原因，版本过低时请引导用户升级。
</Note>

<strong>处理 token 过期</strong>：上述 HTTP 鉴权 token 过期后，需立即向你的服务端重新请求 token，再通过 `updateToken(_:)` 注入。有两处需判断 token 是否过期：

1. 调用 `engine.createTravel`、`travel.start` 等 API 时，处理 error，判断 token 过期/无效的 error 类型（`101001` / `101002`），注入新 token 后重新调用对应 API。
2. 监听 `OysterTravelEvent` 的 `.error` 事件时，判断 token 过期/无效的 error 类型，重新请求 token 并注入。

## API 参考 <span id="ho-ios-api-h" />

入口为两个类型，均 `@MainActor`、`@available(iOS 15.0, *)`。业务方法为 `async throws`，失败抛 `OysterSDKError`；有返回值的方法均标 `@discardableResult`。

### HappyOysterEngine <span id="ho-ios-engine-h" />

进程级单例，编排入口。`init` 非 public——统一用 `HappyOysterEngine.shared`，不要自行实例化（底层实时引擎也是进程单例）。

```swift
@MainActor @available(iOS 15.0, *)
public final class HappyOysterEngine {
    public static let shared: HappyOysterEngine            // 进程级唯一实例
    public static let version: String                      // 当前 SDK 版本号

    @discardableResult
    public func initialize(config: OysterConfig) -> Bool   // 初始化（createTravel 前一次）
    public func updateToken(_ token: String)               // 注入/更新 HTTP 鉴权 token
    public func createTravel(ticket: String) throws -> OysterTravel  // 用一次性凭证创建会话句柄
    public func cleanup() async                            // 释放资源（可再 initialize）
}
```

#### initialize(config:) <span id="ho-ios-initialize-h" />

初始化运行时并<strong>自动注册实时引擎</strong>（无需宿主手动注册）。

<strong>使用时机</strong>：`createTravel` 前调用一次，App 启动后尽早调用。

<strong>注意</strong>：空闲时再调即以新 config 重新装配（换 `apiHost` / `model` 都不必先 `cleanup()`，已注入的 token 保留）；仅当有进行中的 Travel 时为 no-op 并告警，需先 `end()`。config 非法时保持现状，已生效的运行时不受影响。

##### 签名 <span id="ho-ios-initialize-signature-h" />

```swift
@discardableResult
public func initialize(config: OysterConfig) -> Bool
```

##### 返回值 <span id="ho-ios-initialize-returns-h" />

`Bool` —— 本次传入的 `config` 是否已生效。`false` 有两种情况：config 非法（`apiHost` / `model` 为空或拼不出合法网关 URL），或有进行中的 Travel 导致本次调用被忽略；两种情况下运行时都保持原状。

<Note>
  <strong>换 config 时不要用 `isReady` 判断成败</strong>：重新 `initialize` 若被拒，之前那份 config 仍在生效，`isReady` 照样是 `true`。`isReady` 回答"引擎现在可用吗"，本返回值回答"我刚传的这份 config 生效了吗"。
</Note>

##### 参数 <span id="ho-ios-initialize-params-h" />

<table><colgroup><col style={{ width: "18.518519%" }} /><col style={{ width: "18.518519%" }} /><col style={{ width: "13.888889%" }} /><col style={{ width: "49.074074%" }} /></colgroup><thead><tr><th><p><strong>字段</strong></p></th><th><p><strong>类型</strong></p></th><th><p><strong>是否必填</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>config</code></p></td><td><p><code>OysterConfig</code></p></td><td><p>是</p></td><td><p><code>config.apiHost</code> 是<strong>千问AI平台网关地址，不是你的业务服务器</strong>，<strong>必填</strong>；预发/试用环境必须显式传入对应网关，否则请求失败（如 <code>106001</code> 域名无法解析）。<code>config.model</code> 是<strong>已开通的模型名（含版本）</strong>，同样<strong>必填、无默认值</strong>——HappyOyster 按模式拆成了不同子模型，SDK 无从推断该用哪个。两者须与注入的 token <strong>同账号、成套</strong>使用。其余字段见"数据模型"章节 <code>OysterConfig</code>。</p></td></tr></tbody></table>

<Note>
  <strong>模型与 `mode` 一一对应</strong>：按模式拆分后，每个模型是一条独立的网关路由，<strong>一次 `initialize` 只服务一种 `mode` 的世界</strong>。若你的 App 同时提供多种模式的世界，在进入不同模式的世界前用对应模型再 `initialize()` 一次即可——空闲时以最新 config 为准，不需要 `cleanup()`，已注入的 token 也保留；有进行中的 Travel 时该调用被忽略，需先 `end()`。模型与世界 `mode` 不匹配时，网关以 `AccessDenied` 拒绝并归一为 `106003`。
</Note>

#### OysterLog <span id="ho-ios-oysterlog-h" />

配置并接管 SDK 内部的日志，打印到你自己的日志模块中。提供 `setMinimumLevel(_:)` 设置等级、`setHandler(_:)` 自定义打印（见"快速上手"示例）。

#### updateToken(\_:) <span id="ho-ios-updatetoken-h" />

注入 / 更新 HTTP 鉴权 token（千问AI平台临时 API Key，见"鉴权模型"章节）。

<strong>使用时机</strong>：`initialize` 之后、可随时调用；token 过期或收到鉴权类错误（`101001` / `101002`）后重新换取并再次调用。

<strong>注意</strong>：未 `initialize` 时为 no-op 并告警。

##### 签名 <span id="ho-ios-updatetoken-signature-h" />

```swift
public func updateToken(_ token: String)
```

##### 参数 <span id="ho-ios-updatetoken-params-h" />

<table><colgroup><col style={{ width: "18.518519%" }} /><col style={{ width: "18.518519%" }} /><col style={{ width: "13.888889%" }} /><col style={{ width: "49.074074%" }} /></colgroup><thead><tr><th><p><strong>字段</strong></p></th><th><p><strong>类型</strong></p></th><th><p><strong>是否必填</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>token</code></p></td><td><p><code>String</code></p></td><td><p>是</p></td><td><p>HTTP 鉴权 token（千问AI平台临时 API Key，见"鉴权模型"章节）。</p></td></tr></tbody></table>

#### createTravel(ticket:) <span id="ho-ios-createtravel-h" />

用一次性 `ticket` 创建一次会话句柄。

<strong>使用时机</strong>：每次开始新体验前调用；返回的句柄<strong>尚未建连</strong>，需再调 `travel.start()`。视频从返回句柄取（见"OysterTravel"章节）。

<strong>注意</strong>（同步 `throws`）：未 `initialize` 抛 `100001`；上一个 Travel 未 `end()` 前再次调用抛 `103004`（每个 engine 同时只允许一个 active Travel）。

##### 签名 <span id="ho-ios-createtravel-signature-h" />

```swift
public func createTravel(ticket: String) throws -> OysterTravel
```

##### 参数 <span id="ho-ios-createtravel-params-h" />

<table><colgroup><col style={{ width: "18.518519%" }} /><col style={{ width: "18.518519%" }} /><col style={{ width: "13.888889%" }} /><col style={{ width: "49.074074%" }} /></colgroup><thead><tr><th><p><strong>字段</strong></p></th><th><p><strong>类型</strong></p></th><th><p><strong>是否必填</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>ticket</code></p></td><td><p><code>String</code></p></td><td><p>是</p></td><td><p>一次性凭证，创建后即视为本次体验占用。</p></td></tr></tbody></table>

##### 返回值 <span id="ho-ios-createtravel-returns-h" />

返回 `OysterTravel` 会话句柄；<strong>尚未建连</strong>，需再调 `start()`。

##### 错误 <span id="ho-ios-createtravel-errors-h" />

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "75%" }} /></colgroup><thead><tr><th><p><strong>code</strong></p></th><th><p><strong>说明</strong></p></th></tr></thead><tbody><tr><td><p><code>100001</code></p></td><td><p>未 <code>initialize</code></p></td></tr><tr><td><p><code>103004</code></p></td><td><p>上一个 Travel 未 <code>end()</code> 前再次调用（每个 engine 同时只允许一个 active Travel）</p></td></tr></tbody></table>

#### cleanup() <span id="ho-ios-cleanup-h" />

释放 SDK 资源（结束 active travel、运行时配置、token）。

<strong>使用时机</strong>：彻底退出 SDK 或需要更换 `config` 时。

<strong>注意</strong>：`async`——内部先确定性地 `end()` 当前 active travel，再拆运行时，不留 fire-and-forget。释放后可再次 `initialize`。

##### 签名 <span id="ho-ios-cleanup-signature-h" />

```swift
public func cleanup() async
```

### OysterTravel <span id="ho-ios-travel-h" />

由 `createTravel` 创建的会话句柄；<strong>单次使用</strong>，到达终态（`end` / 服务端结束 / 失败）后失效，需经 engine 重新 `createTravel`。同时是 `ObservableObject`（`@Published status`，可直接驱动 SwiftUI）。

```swift
@MainActor @available(iOS 15.0, *)
public final class OysterTravel: ObservableObject {
    @Published public private(set) var status: OysterTravelStatus   // 当前对外状态（可观察）
    public var isEnded: Bool { get }                                // 是否已到达终态（同步可读）
    public var videoView: UIView { get }                            // UIKit 播放视图；SwiftUI 用 OysterVideoView(travel:)
    public var events: AsyncStream<OysterTravelEvent> { get }       // 状态变更 + 错误，多订阅

    @discardableResult public func start() async throws -> OysterStartTravelData   // 建连播放
    @discardableResult public func start(maxExperienceTimeSec: Int?) async throws -> OysterStartTravelData  // 建连播放 + 请求最大体验时长（仅世界探索模式）
    @discardableResult public func pause() async throws -> OysterTravelStateData   // 暂停（directing / acting）
    @discardableResult public func resume() async throws -> OysterTravelStateData  // 恢复
    @discardableResult public func rewind(toSec: TimeInterval) async throws -> OysterRewindTravelData  // 回溯（仅 paused）
    @discardableResult public func end() async throws -> OysterEndTravelData       // 结束（幂等，务必调用）
    @discardableResult public func sendInstruct(content: String) async throws -> OysterSendInstructData  // 实时导演模式文本指令

    public func sendCommand(_ command: OysterAdventureCommand)      // 世界探索模式操控（fire-and-forget）
    public func flushCommands()                                     // 松键时补发最后一帧
    public func pauseLocalAudioCapture() async                      // 临时让出麦克风
    public func resumeLocalAudioCapture() async                     // 恢复麦克风占用
}
```

#### videoView / OysterVideoView(travel:) <span id="ho-ios-videoview-h" />

远端画面渲染入口，「SDK 出视图、宿主摆放」。UIKit 取 `travel.videoView`；SwiftUI 用 `OysterVideoView(travel:)`。

<strong>使用时机</strong>：句柄创建后即可取（多次访问返回同一视图），挂进任意层级，引擎就绪<strong>自动渲染</strong>，`start()` 前后挂载均可、不黑屏。

<strong>注意</strong>：会话结束时 SDK 自动释放渲染绑定，你按需把视图移出层级。

##### 签名 <span id="ho-ios-videoview-signature-h" />

```swift
public var videoView: UIView { get }
```

#### events / status / isEnded <span id="ho-ios-events-status-h" />

`events` 是状态变更 + 错误的推送流；`status` 是可观察的当前对外状态；`isEnded` 同步可读是否终态。

<strong>使用时机</strong>：`events` 建议在 `start()` <strong>之前</strong>就开始消费，避免漏掉早期状态。

<strong>注意</strong>：每次访问 `events` 返回一条独立流，支持多订阅；取消订阅 = 结束 `for await` 迭代（或销毁持有的 `Task`）。SwiftUI 可直接 `@StateObject`/`@ObservedObject` 观察 `status`（错误仍走 `events`）。详见"事件与状态"章节。

##### 签名 <span id="ho-ios-events-status-signature-h" />

```swift
@Published public private(set) var status: OysterTravelStatus
public var isEnded: Bool { get }
public var events: AsyncStream<OysterTravelEvent> { get }
```

#### start() / start(maxExperienceTimeSec:) <span id="ho-ios-start-h" />

用 create 时捕获的 `ticket` 换取 travel + RTC 入会配置并建连播放。成功后 SDK <strong>自动建立实时连接并开始内部状态轮询</strong>，状态经 `events` 透出。

<strong>注意（无推流自动结束）</strong>：服务端下发「无推流超时」（默认约 30s）。若建连后在该时长内仍未收到推流（迟迟不进 `running`），SDK <strong>自动结束本次体验</strong>，状态转 `failed`、经 `events` 的 `.error` 透出 <strong>`105006`</strong>（致命，按回到开始前界面处理，无需自行计时）。

##### 签名 <span id="ho-ios-start-signature-h" />

```swift
@discardableResult public func start() async throws -> OysterStartTravelData
@discardableResult public func start(maxExperienceTimeSec: Int?) async throws -> OysterStartTravelData
```

##### 参数 <span id="ho-ios-start-params-h" />

<table><colgroup><col style={{ width: "18.518519%" }} /><col style={{ width: "18.518519%" }} /><col style={{ width: "13.888889%" }} /><col style={{ width: "49.074074%" }} /></colgroup><thead><tr><th><p><strong>字段</strong></p></th><th><p><strong>类型</strong></p></th><th><p><strong>是否必填</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>maxExperienceTimeSec</code></p></td><td><p><code>Int?</code></p></td><td><p>否</p></td><td><p>（可选）——请求本次<strong>世界探索（adventure）体验的最大持续时长（秒）</strong>。参数原样发给服务端，<strong>允许值、实际生效时长与到期自动结束时机均由服务端决定</strong>，SDK 不做本地校验；传 <code>nil</code>（或调用无参 <code>start()</code>）时使用服务端默认时长。<strong>实时导演（directing）模式忽略该参数</strong>。到期后由服务端结束体验，宿主经 <code>events</code> 收到 <code>ended</code> 终态（同服务端主动结束，见"事件与状态"章节）。</p></td></tr></tbody></table>

##### 返回值 <span id="ho-ios-start-returns-h" />

`OysterStartTravelData`（`mode` / `version` / `encryptedTravelId` 等，见"数据模型"章节），据此决定互动 UI。

<Note>
  <strong>`ticket` 的世界 `mode` 必须与 `initialize` 传入的 `model` 匹配（调用方保证）</strong>：模型按 mode 拆分后，每个模型是一条独立的网关路由，`start()` 是把 `ticket` 发往<strong>当前模型</strong>那条路由。SDK <strong>不会也无法</strong>在调用前替你校验这一点——`mode` 由本次 `start()` 的响应下发（即 `OysterStartTravelData.mode`），调用前 SDK 手里只有不透明的 `ticket` 和模型名，没有可比对的 mode；而从模型名反推 mode 属于对服务端命名的猜测，SDK 不做。

  因此：<strong>换一种 mode 的世界之前，用对应模型再 `initialize()` 一次</strong>（空闲时以最新 config 为准，无需 `cleanup()`，token 保留；有进行中的 Travel 时该调用被忽略，需先 `end()`）。不匹配时本次 `start()` 会在网关侧失败，排查时请优先核对"当前 `model` 与本次 `ticket` 所属世界的 `mode` 是否成套"，再看下表的凭证类错误码。
</Note>

##### 错误 <span id="ho-ios-start-errors-h" />

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "75%" }} /></colgroup><thead><tr><th><p><strong>code</strong></p></th><th><p><strong>说明</strong></p></th></tr></thead><tbody><tr><td><p><code>401010</code></p></td><td><p>凭证无效（也包括：凭证有效，但所属世界的 <code>mode</code> 与当前 <code>model</code> 不是同一条网关路由）</p></td></tr><tr><td><p><code>401011</code></p></td><td><p>凭证已用</p></td></tr><tr><td><p><code>403002</code></p></td><td><p>世界未就绪</p></td></tr><tr><td><p><code>403007</code></p></td><td><p>当前规格未开通（如角色演绎（acting）规格）</p></td></tr><tr><td><p><code>429001</code> / <code>429002</code></p></td><td><p>并发已满 / 可用容量不足</p></td></tr><tr><td><p><code>500001</code></p></td><td><p>资源/服务端失败</p></td></tr><tr><td><p><code>103004</code></p></td><td><p>并发开始</p></td></tr></tbody></table>

#### pause() / resume() <span id="ho-ios-pause-resume-h" />

暂停 / 恢复体验（幂等）。

<strong>使用时机</strong>：<strong>`directing`（实时导演）与 `acting`（角色演绎）世界支持</strong>，`adventure` 不支持。可用 `start()` 返回的 `mode` 提前决定是否展示暂停按钮。`pause` 要求当前 `running`；`resume` 要求 `paused`。

##### 签名 <span id="ho-ios-pause-resume-signature-h" />

```swift
@discardableResult public func pause() async throws -> OysterTravelStateData
@discardableResult public func resume() async throws -> OysterTravelStateData
```

##### 返回值 <span id="ho-ios-pause-resume-returns-h" />

返回 `OysterTravelStateData`（字段见"数据模型"章节）。

##### 错误 <span id="ho-ios-pause-resume-errors-h" />

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "75%" }} /></colgroup><thead><tr><th><p><strong>code</strong></p></th><th><p><strong>说明</strong></p></th></tr></thead><tbody><tr><td><p><code>103001</code></p></td><td><p>无活跃体验</p></td></tr><tr><td><p><code>103002</code></p></td><td><p>状态/版本不允许</p></td></tr><tr><td><p><code>103003</code></p></td><td><p>模式不匹配</p></td></tr></tbody></table>

#### rewind(toSec:) <span id="ho-ios-rewind-h" />

回溯到指定秒数。成功后 SDK 自动用原始 rtcConfig 重新入会回到播放。

<strong>使用时机</strong>：<strong>仅</strong> `paused` 状态可发起，且<strong>只有 `directing`（实时导演）世界支持</strong>——`acting` 与 `adventure` 均不支持回溯，请在这两种模式下隐藏回溯入口，不要调用。

##### 签名 <span id="ho-ios-rewind-signature-h" />

```swift
@discardableResult public func rewind(toSec: TimeInterval) async throws -> OysterRewindTravelData
```

##### 参数 <span id="ho-ios-rewind-params-h" />

<table><colgroup><col style={{ width: "18.518519%" }} /><col style={{ width: "18.518519%" }} /><col style={{ width: "13.888889%" }} /><col style={{ width: "49.074074%" }} /></colgroup><thead><tr><th><p><strong>字段</strong></p></th><th><p><strong>类型</strong></p></th><th><p><strong>是否必填</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>toSec</code></p></td><td><p><code>TimeInterval</code></p></td><td><p>是</p></td><td><p>回溯到的目标秒数。</p></td></tr></tbody></table>

##### 返回值 <span id="ho-ios-rewind-returns-h" />

返回 `OysterRewindTravelData`（字段见"数据模型"章节）。

##### 错误 <span id="ho-ios-rewind-errors-h" />

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "75%" }} /></colgroup><thead><tr><th><p><strong>code</strong></p></th><th><p><strong>说明</strong></p></th></tr></thead><tbody><tr><td><p><code>103001</code></p></td><td><p>无活跃体验</p></td></tr><tr><td><p><code>103002</code></p></td><td><p>状态不允许</p></td></tr></tbody></table>

#### end() <span id="ho-ios-end-h" />

结束体验（幂等，可重复调用）。调用成功或异常退出后，SDK <strong>自动断开实时连接、停止轮询、释放全部会话资源</strong>，`ticket` 同时失效，句柄进入终态。

<strong>使用时机 / 注意</strong>：无论用户主动退出还是被动结束（计时到期、收到 `.ended`/`.failed`、页面销毁），都要确保走到一次 `end()`，否则远端资源释放可能不及时。建议把所有退出路径收口到同一个幂等清理方法。

##### 签名 <span id="ho-ios-end-signature-h" />

```swift
@discardableResult public func end() async throws -> OysterEndTravelData
```

##### 返回值 <span id="ho-ios-end-returns-h" />

返回 `OysterEndTravelData`（字段见"数据模型"章节）。

#### sendInstruct(content:)（实时导演模式） <span id="ho-ios-sendinstruct-h" />

发送文本指令驱动剧情。

<strong>使用时机</strong>：实时导演模式；`running` 时直发，`paused` 时缓存、待 resume 重连进 `running` 后随首帧补发。

##### 签名 <span id="ho-ios-sendinstruct-signature-h" />

```swift
@discardableResult public func sendInstruct(content: String) async throws -> OysterSendInstructData
```

##### 参数 <span id="ho-ios-sendinstruct-params-h" />

<table><colgroup><col style={{ width: "18.518519%" }} /><col style={{ width: "18.518519%" }} /><col style={{ width: "13.888889%" }} /><col style={{ width: "49.074074%" }} /></colgroup><thead><tr><th><p><strong>字段</strong></p></th><th><p><strong>类型</strong></p></th><th><p><strong>是否必填</strong></p></th><th><p><strong>描述</strong></p></th></tr></thead><tbody><tr><td><p><code>content</code></p></td><td><p><code>String</code></p></td><td><p>是</p></td><td><p>要发送的文本指令内容。</p></td></tr></tbody></table>

##### 返回值 <span id="ho-ios-sendinstruct-returns-h" />

返回 `OysterSendInstructData`（字段见"数据模型"章节）。

##### 错误 <span id="ho-ios-sendinstruct-errors-h" />

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "75%" }} /></colgroup><thead><tr><th><p><strong>code</strong></p></th><th><p><strong>说明</strong></p></th></tr></thead><tbody><tr><td><p><code>103001</code></p></td><td><p>无活跃体验</p></td></tr><tr><td><p><code>103002</code></p></td><td><p>状态不允许</p></td></tr><tr><td><p><code>103003</code></p></td><td><p>在世界探索模式下调用</p></td></tr><tr><td><p><code>403004</code></p></td><td><p>输入内容违规（内容安审）</p></td></tr><tr><td><p><code>404000</code></p></td><td><p>Travel 不存在</p></td></tr></tbody></table>

#### sendCommand(\_:) / flushCommands()（世界探索模式） <span id="ho-ios-sendcommand-h" />

- `sendCommand`：发送方向/视角/动作控制指令（见"数据模型"章节 `OysterAdventureCommand`，fire-and-forget，无返回、不 throws）。仅<strong>世界探索模式</strong>、`running` 时有效。<strong>外部可每帧高频持续输入，SDK 内部做节流</strong>（latest-wins 采样、按 RTC 线速合帧），宿主无需自行节流。注意服务端对指令的响应本身有延迟，实际生效时间不固定。
- `flushCommands`：「松键 / 输入释放」瞬间调用，立即补发队列里<strong>已等待的最后一条</strong>指令；无待发指令时为纯 no-op，不生成新指令。

##### 签名 <span id="ho-ios-sendcommand-signature-h" />

```swift
public func sendCommand(_ command: OysterAdventureCommand)
public func flushCommands()
```

##### 错误 <span id="ho-ios-sendcommand-errors-h" />

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "75%" }} /></colgroup><thead><tr><th><p><strong>code</strong></p></th><th><p><strong>说明</strong></p></th></tr></thead><tbody><tr><td><p><code>103001</code></p></td><td><p>无活跃体验</p></td></tr><tr><td><p><code>103003</code></p></td><td><p>在实时导演模式下调用</p></td></tr><tr><td><p><code>105004</code></p></td><td><p>实时通道未就绪/发送失败</p></td></tr></tbody></table>

（均经 `events` 的 `.error` 透出，非 `throws`。）

#### pauseLocalAudioCapture() / resumeLocalAudioCapture() <span id="ho-ios-audio-h" />

临时释放 / 恢复 SDK 对本地麦克风采集的占用。

<strong>使用时机</strong>：语音识别等需要独占麦克风时先 `pause`，结束后 `resume`。

##### 签名 <span id="ho-ios-audio-signature-h" />

```swift
public func pauseLocalAudioCapture() async
public func resumeLocalAudioCapture() async
```

## 事件与状态 <span id="ho-ios-events-h" />

事件挂在 `OysterTravel.events` 上，是 SDK 对你的<strong>主动推送通道</strong>，用于透出非你主动调用触发的情况（如内部自动维护的实时连接或状态轮询出现问题）。

```swift
var events: AsyncStream<OysterTravelEvent> { get }

@available(iOS 15.0, *)
public enum OysterTravelEvent {
    case statusChanged(OysterTravelStatus)
    // SDK 内部流程出错，例如内部接口请求出错、推流出错，注意这里必须判断 token 过期并重新请求 token
    case error(OysterSDKError)
}
```

消费方式二选一：

- <strong>SwiftUI</strong>：`OysterTravel` 是 `ObservableObject`，直接 `@StateObject`/`@ObservedObject` 观察 `status` 驱动 UI；错误仍从 `events` 取。
- <strong>命令式 / UIKit</strong>：在 `Task` 中 `for await event in travel.events { ... }`，`switch` 处理 `.statusChanged` / `.error`；结束时取消持有的 `Task`。

```swift
let task = Task {
    for await event in travel.events {
        switch event {
        case .statusChanged(let status): render(status)   // 见下表
        case .error(let error):          handle(error)     // error.code / error.kind，见"错误码"章节
        }
    }
}
// 结束时：task.cancel()
```

`OysterTravelStatus`（5 个过程态 + 2 个终态）：

<table><colgroup><col style={{ width: "16.666667%" }} /><col style={{ width: "50%" }} /><col style={{ width: "33.333333%" }} /></colgroup><thead><tr><th><p><strong>状态</strong></p></th><th><p><strong>说明</strong></p></th><th><p><strong>典型处理</strong></p></th></tr></thead><tbody><tr><td><p><code>idle</code></p></td><td><p>create 后、start 前</p></td><td><p>—</p></td></tr><tr><td><p><code>prepare</code></p></td><td><p>建连 / 重连中（内部 connecting / reconnecting）</p></td><td><p>展示连接 / 重连提示</p></td></tr><tr><td><p><code>running</code></p></td><td><p>流已就绪、可交互（内部 playing）</p></td><td><p>显示画面与操控</p></td></tr><tr><td><p><code>pausing</code></p></td><td><p>暂停已受理、等待服务端确认</p></td><td><p>展示「暂停中…」</p></td></tr><tr><td><p><code>paused</code></p></td><td><p>已暂停（确认）</p></td><td><p>展示暂停态（仅 <code>directing</code> 展示回溯入口）</p></td></tr><tr><td><p><code>ended</code></p></td><td><p>已结束（主动 end 或服务端结束）。终态</p></td><td><p>收尾并关闭页面</p></td></tr><tr><td><p><code>failed</code></p></td><td><p>失败。终态</p></td><td><p>展示错误并收尾</p></td></tr></tbody></table>

<Note>
  进入 `ended` / `failed` 后会话已终止，所有会话操作（pause/resume/sendCommand…）都不再生效。回调可能在主线程触发，更新 UI 可直接使用。
</Note>

<Note>
  SDK 内部状态轮询时会<strong>自动上报客户端拉流/播放态心跳</strong>（connecting / playing / paused / reconnecting / disconnected），供服务端区分推流侧与客户端侧状态——纯 SDK 内部行为，宿主无需感知或参与。
</Note>

## 数据模型 <span id="ho-ios-datamodel-h" />

<Note>
  所有公开类型均标 `@available(iOS 15.0, *)`。下列返回值/参数是 <strong>SDK 出参</strong>，由内部就地构造、用 Swift 原生类型（`Date` / `TimeInterval` / `OysterTravelStatus`），<strong>不是</strong> `Codable`、不暴露 wire（snake\_case）细节——wire 解码发生在 SDK 内部。
</Note>

```swift
// 配置
public struct OysterConfig: Sendable {
    public let apiHost: String             // 千问AI平台网关地址（非业务 Server），必填、由宿主显式传入
    public let model: String               // 模型名含版本（如 "happyoyster-1.0-adventure"），必填、无默认值
    public let logLevel: OysterLogLevel?   // .debug/.info/.warning/.error；nil 时默认 .warning
    public let callbackTimeoutMs: Int      // 全局回调超时，默认 30000；超时按 105005 透出
    public init(apiHost: String, model: String, logLevel: OysterLogLevel? = nil, callbackTimeoutMs: Int = 30_000)
}

public enum OysterLogLevel: Int, Comparable, CaseIterable, Sendable {
    case debug, info, warning, error
}

// 对外会话状态（见"事件与状态"章节）
public enum OysterTravelStatus: String, Equatable, Sendable, CustomStringConvertible {
    case idle      // create 后、start 前
    case prepare   // 建连 / 重连中
    case running   // 流已就绪、可交互
    case pausing   // 暂停已受理、等待服务端确认
    case paused    // 已暂停（确认）
    case ended     // 终态：主动 end 或服务端结束
    case failed    // 终态：失败
}

// 开放字符串值（保留未知值，便于服务端扩展；编解码为裸 JSON 字符串 "running"）
public struct OysterRawValue: RawRepresentable, Equatable, Hashable, Codable, Sendable {
    public let rawValue: String
    public init(rawValue: String) { self.rawValue = rawValue }
}
public typealias OysterModeValue = OysterRawValue
public extension OysterModeValue {
    static let adventure = OysterModeValue(rawValue: "adventure")
    static let directing  = OysterModeValue(rawValue: "directing")
    static let acting     = OysterModeValue(rawValue: "acting")
}

// start() 返回（SDK 出参，非 Codable）
public struct OysterStartTravelData: Equatable, Sendable {
    public let encryptedTravelId: String  // 本次体验标识
    public let encryptedWorldId: String
    public let mode: OysterModeValue       // adventure / directing / acting
    public let playUrl: String?            // 当前服务端固定返回 null
    public let firstFrame: String?         // 首帧图地址，可能为 null（异步产生）
    public let version: String             // 世界版本标识（诊断用；互动 UI 请按 mode 决策）
    public let aspectRatio: String?        // 画幅（"9:16" / "16:9"）；仅 acting 有值，其余模式为 nil
}

// 控制接口返回（SDK 出参，非 Codable；status 为对外枚举 OysterTravelStatus）
public struct OysterTravelStateData: Equatable, Sendable { public let encryptedTravelId: String; public let status: OysterTravelStatus }
public struct OysterRewindTravelData: Equatable, Sendable { public let encryptedTravelId: String; public let status: OysterTravelStatus; public let resumedAtSec: TimeInterval }
public struct OysterEndTravelData: Equatable, Sendable { public let encryptedTravelId: String; public let status: OysterTravelStatus; public let endedAt: Date; public let duration: TimeInterval }
public struct OysterSendInstructData: Equatable, Sendable { public let encryptedTravelId: String; public let content: String; public let accepted: Bool }

// 世界探索模式操控指令（强类型枚举；取值与内部 WorldControlParams 对齐）
public struct OysterAdventureCommand: Equatable, Sendable {
    public enum Translation: String { case none, front, back, left, right, frontLeft, frontRight, backLeft, backRight }
    public enum Rotation: String { case none, mouseUp, mouseDown, mouseLeft, mouseRight, mouseUpLeft, mouseUpRight, mouseDownLeft, mouseDownRight }
    public enum Interaction: String { case none, jump, attack, crouch, sprint }
    public let translation: Translation   // 本条指令的移动方向；持续移动时按帧提交，松开后停止提交
    public let rotation: Rotation          // 本条指令的视角方向；持续转动时按帧提交，松开后停止提交
    public let interaction: Interaction    // 本条指令的单次动作；调用一次即可
    public init(translation: Translation = .none, rotation: Rotation = .none, interaction: Interaction = .none)
    public init(_ params: WorldControlParams)   // 由默认控件 WorldControlParams 便捷桥接（rawValue 一致）
}

// 统一错误（见"错误码"章节）
public struct OysterSDKError: Error {
    public let code: Int
    public let raw: Any?                  // 原始信息（内部 OysterError、网关 request_id 等），不承诺结构稳定
    public var kind: OysterErrorKind      // 数字 code 的类型化视图，便于穷尽 switch（计算属性）
    public init(code: Int, raw: Any? = nil)
    // 错误码常量见嵌套的 OysterSDKError.Code（如 .notInitialized = 100001）
}

// 错误码的类型化语义视图：本地码为具名 case，服务端 4xxxxx/5xxxxx 收敛为 .server(code:)
public enum OysterErrorKind: Equatable, Sendable {
    case notInitialized, tokenMissing, tokenInvalid, noActiveTravel, invalidState, sendCommandInDirecting
    case concurrentTravel, realtimeConnectFailed, realtimeJoinTimeout, firstFrameTimeout
    case channelNotReady, callbackTimeout, localNetwork, responseDecodeFailed
    case streamAutoEnd, proxyOrUnrecognized, featureGateDisabled
    case server(code: Int), unknown(code: Int)
}
```

<Note>
  - 操控指令 rawValue 为小写驼峰（如 `front` / `mouseLeft` / `jump`），以上述枚举取值为准。
  - `mode` 对外取值为 `adventure`（世界探索）/ `directing`（实时导演）/ `acting`（角色演绎），以 `OysterModeValue` 定义为准。
  - `aspectRatio` 为开放字符串（当前 `9:16` / `16:9`，后续可能扩展）。判断横竖屏请按 `宽:高` 解析比值，不要穷举已知取值。
</Note>

## 错误码 <span id="ho-ios-errorcodes-h" />

SDK <strong>统一以</strong> `OysterSDKError` 报错，类型一律通过 `code` 区分，<strong>不要依据「从哪条路径拿到的错误」判断类型</strong>——同一个 `code` 既可能从业务方法（`async throws`）抛出、也可能经 `events` 的 `.error` 透出。需要类型化匹配时用 `error.kind`（见"数据模型"章节 `OysterErrorKind`）。

错误码：<strong>服务端</strong>`4xxxxx`/`5xxxxx`，<strong>客户端本地</strong>`1xxxxx`。

### 服务端错误码（常见） <span id="ho-ios-errorcodes-biz-h" />

<table><colgroup><col style={{ width: "25%" }} /><col style={{ width: "50%" }} /><col style={{ width: "25%" }} /></colgroup><thead><tr><th><p><strong>code</strong></p></th><th><p><strong>含义</strong></p></th><th><p><strong>建议处理</strong></p></th></tr></thead><tbody><tr><td><p><code>400000</code></p></td><td><p>参数非法（枚举非法等）</p></td><td><p>检查请求参数或 SDK 版本</p></td></tr><tr><td><p><code>401010</code></p></td><td><p>体验凭证（<code>ticket</code>）无效或已过期</p></td><td><p>让服务端重新下发凭证</p></td></tr><tr><td><p><code>401011</code></p></td><td><p>体验凭证（<code>ticket</code>）已被使用</p></td><td><p>凭证一次性，重新下发</p></td></tr><tr><td><p><code>403001</code></p></td><td><p>World 不存在、已删除或不属于当前开发者（含凭证内世界已删除）</p></td><td><p>重新选择有效 World</p></td></tr><tr><td><p><code>403002</code></p></td><td><p>世界状态非就绪</p></td><td><p>等世界就绪后再开始</p></td></tr><tr><td><p><code>403003</code></p></td><td><p>当前接口仅允许主 API Key</p></td><td><p>临时 Key 不可用于该接口</p></td></tr><tr><td><p><code>403004</code></p></td><td><p>输入内容违规（内容安审）；适用于 <code>sendInstruct</code> 文本指令</p></td><td><p>修改输入内容后重试</p></td></tr><tr><td><p><code>403007</code></p></td><td><p>当前规格未开通</p></td><td><p><strong>不可按容量满重试</strong>；换已开通规格或联系开通（典型：账号未开通角色演绎（acting）规格）</p></td></tr><tr><td><p><code>403008</code></p></td><td><p>容量配置暂不可用</p></td><td><p>稍后重试</p></td></tr><tr><td><p><code>404000</code></p></td><td><p>资源不存在（世界 / Travel 归属或无产物）</p></td><td><p>核对 ID / 状态</p></td></tr><tr><td><p><code>409000</code></p></td><td><p>请求与当前资源状态冲突</p></td><td><p>检查体验状态</p></td></tr><tr><td><p><code>429001</code></p></td><td><p>当前规格并发已满</p></td><td><p>等已有会话结束后重试（勿与 <code>500001</code> 混淆）</p></td></tr><tr><td><p><code>429002</code></p></td><td><p>当前可用容量不足</p></td><td><p>稍后重试</p></td></tr><tr><td><p><code>500000</code></p></td><td><p>系统内部错误</p></td><td><p>稍后重试 / 反馈</p></td></tr><tr><td><p><code>500001</code></p></td><td><p>推理资源分配/服务内部失败</p></td><td><p>稍后重试</p></td></tr></tbody></table>

### 客户端本地错误码 <span id="ho-ios-errorcodes-local-h" />

<table><colgroup><col style={{ width: "16.666667%" }} /><col style={{ width: "33.333333%" }} /><col style={{ width: "16.666667%" }} /><col style={{ width: "33.333333%" }} /></colgroup><thead><tr><th><p><strong>code</strong></p></th><th><p><strong>含义</strong></p></th><th><p><strong>SDK 是否自动终止会话</strong></p></th><th><p><strong>建议处理</strong></p></th></tr></thead><tbody><tr><td><p><code>100001</code></p></td><td><p>SDK 未初始化即调用；也包括 <code>initialize</code> 因 <code>apiHost</code>/<code>model</code> 为空或非法而未生效的情况</p></td><td><p>否（同步抛出，拒绝该次调用）</p></td><td><p>先 <code>initialize</code>，并确认 <code>apiHost</code> 与 <code>model</code> 都已正确填写</p></td></tr><tr><td><p><code>101001</code></p></td><td><p>未注入 HTTP 鉴权 token</p></td><td><p>否</p></td><td><p><code>updateToken</code> 后重试</p></td></tr><tr><td><p><code>101002</code></p></td><td><p>HTTP 鉴权 token 无效 / 被拒</p></td><td><p>否</p></td><td><p>重新换取 token 后 <code>updateToken</code> 重试</p></td></tr><tr><td><p><code>103001</code></p></td><td><p>当前无活跃体验</p></td><td><p>否（拒绝该次调用）</p></td><td><p>先 <code>createTravel</code> + <code>start</code></p></td></tr><tr><td><p><code>103002</code></p></td><td><p>当前状态/版本不允许该操作</p></td><td><p>否（拒绝该次调用）</p></td><td><p>检查体验状态 / <code>version</code></p></td></tr><tr><td><p><code>103003</code></p></td><td><p>模式不匹配（如非 <code>adventure</code> 世界调用 <code>sendCommand</code>）</p></td><td><p>否（拒绝该次调用）</p></td><td><p>按 <code>mode</code> 选对应接口，见"概览"章节能力表</p></td></tr><tr><td><p><code>103004</code></p></td><td><p>并发创建/开始体验</p></td><td><p>否（同步抛出）</p></td><td><p>串行化调用，先 <code>end</code> 旧会话</p></td></tr><tr><td><p><code>105001</code></p></td><td><p>实时连接失败</p></td><td><p><strong>是</strong></p></td><td><p>结束并重新开始</p></td></tr><tr><td><p><code>105002</code></p></td><td><p>实时入会超时</p></td><td><p><strong>是</strong></p></td><td><p>结束并重新开始</p></td></tr><tr><td><p><code>105003</code></p></td><td><p>等待视频首帧超时</p></td><td><p><strong>是</strong></p></td><td><p>结束并重新开始</p></td></tr><tr><td><p><code>105004</code></p></td><td><p>实时通道未就绪/发送失败</p></td><td><p>按场景（主动发送失败；心跳仅上报）</p></td><td><p>待 <code>running</code> 后再发送</p></td></tr><tr><td><p><code>105005</code></p></td><td><p>回调超时（默认 30s）</p></td><td><p>否</p></td><td><p>重试，必要时调大 <code>callbackTimeoutMs</code></p></td></tr><tr><td><p><code>105006</code></p></td><td><p>入会后无推流，SDK 自动结束体验</p></td><td><p><strong>是</strong></p></td><td><p>结束并重新开始</p></td></tr><tr><td><p><code>106001</code></p></td><td><p>本地网络错误</p></td><td><p>否</p></td><td><p>可重试</p></td></tr><tr><td><p><code>106002</code></p></td><td><p>响应解析失败</p></td><td><p>按场景</p></td><td><p>升级 SDK / 反馈</p></td></tr><tr><td><p><code>106003</code></p></td><td><p>未携带可识别错误码 / 代理字符串错误码</p></td><td><p>否</p></td><td><p>可重试</p></td></tr><tr><td><p><code>108001</code></p></td><td><p>被服务端功能开关远程禁用（整体关停或版本过低；原因见 <code>raw</code>）</p></td><td><p><strong>是</strong></p></td><td><p>按 <code>raw</code> 提示用户；版本过低时引导升级</p></td></tr></tbody></table>

<strong>致命性怎么判断</strong>：致命性<strong>不再以布尔字段暴露</strong>（`OysterSDKError` 没有 `isFatal`）。语义上「致命」专指 <strong>SDK 是否主动终止会话</strong>（断开 RTC、释放整次会话）——

- <strong>会自动终止会话的错误</strong>（如 `105001/105002/105003/105006/108001`）：宿主从<strong>状态机终态</strong>感知（`status → failed`，经 `events` 的 `.statusChanged` 透出），据此回到「开始体验」前的界面即可，无需自行判定致命性。
- <strong>调用拒绝类错误</strong>（`100001/103001/103002/103003/103004`）：在你主动调用时同步抛出 / 拒绝该次调用，<strong>不</strong>终止会话。
- <strong>其余非致命错误</strong>（如 `101001/101002/105005/106001/106003`）：不终止会话，按建议重试或重新注入 token 后继续。

<Note>
  <strong>`106001`</strong> 可能有两种原因：本地网络错误，或 `apiHost` 配置错误。若重试无法恢复，检查 `apiHost` 是否配置正确。
</Note>

<Note>
  <strong>`106003`</strong> 若在填写 `model` 后出现，优先检查模型名称及版本是否正确、是否已为当前账号开通，并确认 `apiHost`、token 与模型属于同一账号——不匹配时网关以 `AccessDenied` 拒绝并归一到本码。
</Note>
