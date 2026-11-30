> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-LiveTranslate-Realtime AOQ 接入

> Qwen-LiveTranslate-Realtime AOQ 接入

AOQ 将媒体与模型事件分轨传输。SDK 负责媒体采集、编解码、传输和播放；应用通过 Data 轨发送模型事件并处理回复。本页使用 Qwen-LiveTranslate-Realtime 的媒体方向和事件协议。

## 适用范围

本文面向 Qwen-LiveTranslate-Realtime 系列，模型清单参见[实时音视频翻译](/developer-guides/speech/realtime-translation#8f2355abeb4ei)。本页示例使用 `qwen3.8-livetranslate-flash-realtime`。`qwen3.5-livetranslate-flash-realtime` 的配置和事件字段不同，详见[客户端事件](/api-reference/speech-translation/livetranslate-realtime/client-events)。

- 使用对应业务空间的 [API Key](/api-reference/preparation/api-key) 与 Workspace ID。

- API Key 只保存在服务端，不放入浏览器或移动端应用。

- 使用麦克风采集音频时，按平台要求申请麦克风权限。

- 从 [SDK 下载](/api-reference/realtime-api/sdk-download#sdkdl-h2-aoq)获取对应平台的 SDK。

## 鉴权与连接凭证 <span id="authentication" />

<Note>
  如需了解完整的鉴权流程，请参见[建连鉴权详解](/api-reference/realtime-api/overview#tkauth-auth-detail-title)。
</Note>

由业务 AppServer 发起以下请求。请先[配置 API Key 到环境变量](/api-reference/preparation/export-api-key-env)，`clientIp` 选填，不填时使用请求网关的 IP。

```bash
export ENDPOINT="maas.qianwenaiapi.com"
curl -X POST \
  "https://${ENDPOINT}/api/v1/webrtc/realtime?model=qwen3.8-livetranslate-flash-realtime" \
  -H "Authorization: Bearer ${DASHSCOPE_API_KEY}" \
  -H "Content-Type: application/json" \
  -H "x-dashscope-rtc-transport: moq" \
  -d '{}'
```

如需指定客户端公网 IP，将请求体中的 `-d '{}'` 替换为 `-d '{"clientIp":"<客户端公网 IP>"}'`。

#### 参数说明

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "33.33%" }} /><col style={{ width: "33.33%" }} /><col style={{ width: "33.34%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}><p><strong>配置项</strong></p></th><th style={{ verticalAlign: "top" }}><p><strong>值</strong></p></th><th style={{ verticalAlign: "top" }}><p><strong>说明</strong></p></th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>endpoint</p></td><td style={{ verticalAlign: "top" }}><p>根据业务情况选择接入域名</p></td><td style={{ verticalAlign: "top" }}><p>指定对应的接入域名。如果使用<a href="/token-plan/overview">Token Plan</a>，接入域名中的 <code>WorkspaceId</code> 固定为 <code>token-plan</code>。</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>Content-Type</p></td><td style={{ verticalAlign: "top" }}><p><code>application/json</code></p></td><td style={{ verticalAlign: "top" }}><p>指定消息类型</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>Authorization</p></td><td style={{ verticalAlign: "top" }}><p><code>Bearer \<YOUR\_API\_KEY></code></p></td><td style={{ verticalAlign: "top" }}><p>填写API Key</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>x-dashscope-rtc-transport</p></td><td style={{ verticalAlign: "top" }}><p><code>moq</code></p></td><td style={{ verticalAlign: "top" }}><p>指定使用 AOQ 协议</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>clientIp</p></td><td style={{ verticalAlign: "top" }}><p>客户端真实公网 IP</p></td><td style={{ verticalAlign: "top" }}><p>选填。不填写时，默认使用请求千问AI平台网关的 IP；填写后以 clientIp 为准。服务 会根据客户端 IP 分配最佳的 Relay 接入点</p></td></tr></tbody></table>

#### 响应示例

```json
{
    "sid": "1d06b55683db49bba67a407902f62d02:1782706970:69aecdc5...",
    "aoqTokenForClient": "ecc1a46015d5496ca4ff7a48281eb739",
    "clientRelayEndpoints": [{"endpoint": "121.199.XX.XX", "port": 8443, "route_index": 0}],
    "clientRelayCertFingerprint": "sha256/99843495...",
    "extraInfo": {"workspaceIdHash": "2021b6f98cea4cff"}
}
```

#### 响应参数说明

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "50%" }} />

    <col style={{ width: "50%" }} />
  </colgroup>

  <thead><tr><th style={{ verticalAlign: "top" }}><p><strong>字段</strong></p></th><th style={{ verticalAlign: "top" }}><p><strong>说明</strong></p></th></tr></thead>

  <tbody>
    <tr><td style={{ verticalAlign: "top" }}><p>sid</p></td><td style={{ verticalAlign: "top" }}><p>会话唯一标识</p></td></tr>
    <tr><td style={{ verticalAlign: "top" }}><p>aoqTokenForClient</p></td><td style={{ verticalAlign: "top" }}><p>客户端连接令牌，传给 SDK 的 token 字段</p></td></tr>

    <tr>
      <td style={{ verticalAlign: "top" }}><p>clientRelayEndpoints</p></td>

      <td style={{ verticalAlign: "top" }}>
        Relay 接入点数组。响应示例中的数组元素包含以下字段：

        <Accordion title="属性">
          <strong>endpoint</strong>

          Relay 接入点地址。

          <strong>port</strong>

          Relay 接入点端口。

          <strong>route\_index</strong>

          下方 iOS 示例在该字段缺省时使用数组下标。
        </Accordion>
      </td>
    </tr>

    <tr><td style={{ verticalAlign: "top" }}><p>clientRelayCertFingerprint</p></td><td style={{ verticalAlign: "top" }}><p>Relay TLS 证书指纹</p></td></tr>
    <tr><td style={{ verticalAlign: "top" }}><p>sidExpiresInSecs</p></td><td style={{ verticalAlign: "top" }}><p>临时建连 Token 的有效期（秒）。仅当请求设置 <code>tokenExpiresInSecs</code> 时返回，值与请求一致；未设置时不返回。</p></td></tr>

    <tr>
      <td style={{ verticalAlign: "top" }}><p>extraInfo</p></td>

      <td style={{ verticalAlign: "top" }}>
        附加信息。

        <Accordion title="属性">
          <strong>workspaceIdHash</strong>

          工作区 ID 哈希。
        </Accordion>
      </td>
    </tr>
  </tbody>
</table>

#### AOQ Client SDK 连接示例

<Note>
  `clientIp` 为请求体中的选填字段。不填写时，默认使用请求千问AI平台网关的 IP 作为客户端 IP；填写后则以指定的 clientIp 为准。建议由业务 AppServer 获取客户端真实 IP 后填入，以获得最佳的 Relay 接入点。
</Note>

<CodeGroup dropdown>
  ```swift iOS (Swift) expandable
  let resp = try JSONDecoder().decode(AllocateResponse.self, from: responseData)

  let config = AoqConnectConfig()
  config.token = resp.aoqTokenForClient
  config.sid = resp.sid
  config.certFingerprint = resp.clientRelayCertFingerprint
  config.relayEndpoints = resp.clientRelayEndpoints.enumerated().map { index, item in
      let ep = AoqRelayEndpoint()
      // route_index 缺省时按数组下标兜底
      ep.routeIndex = item.routeIndex ?? index
      ep.endpoint = item.endpoint
      ep.port = item.port
      return ep
  }
  config.workspaceIdHash = resp.extraInfo?.workspaceIdHash ?? ""

  let audioTrack = AoqTrackParam()
  audioTrack.trackType = .audio
  let dataTrack = AoqTrackParam()
  dataTrack.trackType = .data
  config.publishTracks = [audioTrack, dataTrack]
  config.subscribeTracks = [audioTrack, dataTrack]

  engine.connect(config)
  ```

  ```java Android (Java) height="500" expandable
  JSONObject obj = new JSONObject(responseText);
  AoqClientEngine.AoqConnectConfig cfg = new AoqClientEngine.AoqConnectConfig();
  cfg.token = obj.optString("aoqTokenForClient", "");
  cfg.sid = obj.optString("sid", "");
  cfg.certFingerprint = obj.optString("clientRelayCertFingerprint", "");

  JSONArray arr = obj.optJSONArray("clientRelayEndpoints");
  if (arr != null) {
      for (int i = 0; i < arr.length(); i++) {
          JSONObject o = arr.optJSONObject(i);
          AoqClientEngine.AoqRelayEndpoint ep = new AoqClientEngine.AoqRelayEndpoint();
          // route_index 缺省时按数组下标兜底
          ep.routeIndex = o.has("route_index") ? o.optInt("route_index", i) : i;
          ep.endpoint = o.optString("endpoint", "");
          ep.port = o.optInt("port", 0);
          cfg.relayEndpoints.add(ep);
      }
  }

  JSONObject ext = obj.optJSONObject("extraInfo");
  cfg.workspaceIdHash = ext != null ? ext.optString("workspaceIdHash", "") : "";

  AoqClientEngine.AoqTrackParam audio = new AoqClientEngine.AoqTrackParam();
  audio.trackType = AoqClientEngine.AoqTrackType.AoqTrackTypeAudio;
  AoqClientEngine.AoqTrackParam data = new AoqClientEngine.AoqTrackParam();
  data.trackType = AoqClientEngine.AoqTrackType.AoqTrackTypeData;
  cfg.publishTracks.add(audio);
  cfg.publishTracks.add(data);
  cfg.subscribeTracks.add(audio);
  cfg.subscribeTracks.add(data);

  engine.connect(cfg);
  ```

  ```javascript OHOS (ArkTS) expandable
  const obj = JSON.parse(responseText) as Record<string, Object | undefined>;
  const cfg: AoqConnectConfig = {
      token: String(obj['aoqTokenForClient'] ?? ''),
      sid: String(obj['sid'] ?? ''),
      certFingerprint: String(obj['clientRelayCertFingerprint'] ?? ''),
      // route_index 缺省时按数组下标兜底
      relayEndpoints: (obj['clientRelayEndpoints'] as Array<any>).map((item, index) => ({
          routeIndex: Number(item['route_index'] ?? index),
          endpoint: String(item['endpoint'] ?? ''),
          port: Number(item['port'] ?? 0)
      })),
      workspaceIdHash: String((obj['extraInfo'] as any)?.['workspaceIdHash'] ?? ''),
      publishTracks: [
          { trackType: AoqTrackType.AoqTrackTypeAudio },
          { trackType: AoqTrackType.AoqTrackTypeData }
      ],
      subscribeTracks: [
          { trackType: AoqTrackType.AoqTrackTypeAudio },
          { trackType: AoqTrackType.AoqTrackTypeData }
      ]
  };
  engine.connect(cfg);
  ```
</CodeGroup>

## 整体流程

<Image src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/zh/images/6a4b3c2d1e0f92fa.png" alt="AOQ 接入时序图" width={600} noZoom={false} />

1. 客户端通过业务 AppServer 获取连接凭证。
2. 创建 SDK 引擎并注册回调。
3. 配置媒体和 Data 轨道，关闭上行媒体发送。
4. 建立 AOQ 连接，等待连接成功。
5. 按模型协议完成配置，收到确认后开启所需媒体发送。
6. 完成交互后断开连接并释放资源。

<Note>
  - 媒体数据由 AOQ SDK 接管，负责采集、处理、发送、接收和播放；Data 数据需要调用方遵循目标模型的事件定义进行发送和接收。

  - 连接成功表示与模型的传输通道已建立，客户端应在模型初始化完成后再开启所需的上行媒体。对于本页示例型号 `qwen3.8-livetranslate-flash-realtime`，发送 `session.update` 后需等待 `session.updated`，再开启媒体发送。
</Note>

## 1. 获取连接凭证

客户端向业务 AppServer 请求凭证。AppServer 使用本模型的 Realtime 建连地址，并携带 API Key 和 `x-dashscope-rtc-transport: moq` 请求网关。完整地址、请求和字段说明见 [Token 鉴权](#authentication)。

将响应映射到 `AoqConnectConfig`：

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "32%" }} />

    <col style={{ width: "68%" }} />
  </colgroup>

  <thead>
    <tr><th style={{ verticalAlign: "top" }}>网关响应</th><th style={{ verticalAlign: "top" }}>SDK 配置</th></tr>
  </thead>

  <tbody>
    <tr><td style={{ verticalAlign: "top" }}><code>aoqTokenForClient</code></td><td style={{ verticalAlign: "top" }}><code>token</code></td></tr>
    <tr><td style={{ verticalAlign: "top" }}><code>sid</code></td><td style={{ verticalAlign: "top" }}><code>sid</code></td></tr>
    <tr><td style={{ verticalAlign: "top" }}><code>clientRelayCertFingerprint</code></td><td style={{ verticalAlign: "top" }}><code>certFingerprint</code></td></tr>
    <tr><td style={{ verticalAlign: "top" }}><code>clientRelayEndpoints</code></td><td style={{ verticalAlign: "top" }}><code>relayEndpoints</code>，按结构转换各接入点</td></tr>
    <tr><td style={{ verticalAlign: "top" }}><code>extraInfo</code> 中的 <code>workspaceIdHash</code></td><td style={{ verticalAlign: "top" }}><code>workspaceIdHash</code></td></tr>
  </tbody>
</table>

新建连接时获取新的连接凭证。同一连接内能否复用会话或启动下一轮任务，由目标模型协议决定。

## 2. 初始化 SDK 并注册回调

创建引擎并注册连接状态、Data 消息和错误回调。以 iOS Swift 为例：

```swift
let createConfig = AoqCreateConfig()
createConfig.workDir = workDir
createConfig.enableDumpAudio = false
engine = AoqClientEngine.createEngine(createConfig, delegate: self)
```

实现 `AoqEngineDelegate`，在 `onConnectionStatusChange` 中维护连接状态，在 `onDataMsg` 中解析目标模型事件，在 `onError` 中处理 SDK 错误。模型返回的错误事件也需要在 Data 消息处理逻辑中单独处理。SDK 接口及错误说明请参见 [各平台 SDK](/api-reference/realtime-api/aoq-sdk-intro)和[功能参考](/api-reference/realtime-api/connection-management)。

## 3. 配置 SDK

### 配置媒体方向

以下“推”和“拉”均以客户端为视角。按业务实际使用的输入、输出模态配置，不需要的方向不添加媒体轨道。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "26%" }} />

    <col style={{ width: "37%" }} />

    <col style={{ width: "37%" }} />
  </colgroup>

  <thead>
    <tr><th style={{ verticalAlign: "top" }}>方向</th><th style={{ verticalAlign: "top" }}>配置内容</th><th style={{ verticalAlign: "top" }}>典型用途</th></tr>
  </thead>

  <tbody>
    <tr><td style={{ verticalAlign: "top" }}>推音频</td><td style={{ verticalAlign: "top" }}>发布 Audio 轨，设置音频编码器，配置内置或外部采集</td><td style={{ verticalAlign: "top" }}>语音翻译</td></tr>
    <tr><td style={{ verticalAlign: "top" }}>拉音频</td><td style={{ verticalAlign: "top" }}>订阅 Audio 轨，设置音频解码器，配置播放器或外部播放</td><td style={{ verticalAlign: "top" }}>译音播放</td></tr>
    <tr><td style={{ verticalAlign: "top" }}>推视频</td><td style={{ verticalAlign: "top" }}>按所选版本及场景支持范围配置 Video 轨、摄像头或外部视频输入</td><td style={{ verticalAlign: "top" }}>向支持视觉输入的模型发送画面</td></tr>
    <tr><td style={{ verticalAlign: "top" }}>拉视频</td><td style={{ verticalAlign: "top" }}>本模型不支持视频输出</td><td style={{ verticalAlign: "top" }}>不配置视频订阅</td></tr>
  </tbody>
</table>

Data 轨独立于媒体轨道：发布 Data 轨用于发送模型事件，订阅 Data 轨用于接收回复，文本译文通过 Data 轨返回。

### 本模型的媒体方向 <span id="conn-aoq-model-media-title" />

下表列出本模型的媒体方向。模型范围见[适用范围](#适用范围)，其他接入方式参见[Qwen-LiveTranslate-Realtime](/api-reference/speech-translation/livetranslate-realtime/directory)。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "30%" }} />

    <col style={{ width: "18%" }} />

    <col style={{ width: "18%" }} />

    <col style={{ width: "17%" }} />

    <col style={{ width: "17%" }} />
  </colgroup>

  <thead>
    <tr><th style={{ verticalAlign: "top" }}>模型/应用</th><th style={{ verticalAlign: "top" }}>推音频</th><th style={{ verticalAlign: "top" }}>拉音频</th><th style={{ verticalAlign: "top" }}>推视频</th><th style={{ verticalAlign: "top" }}>拉视频</th></tr>
  </thead>

  <tbody>
    <tr><td style={{ verticalAlign: "top" }}>Qwen-LiveTranslate-Realtime</td><td style={{ verticalAlign: "top" }}>语音输入时开启</td><td style={{ verticalAlign: "top" }}>需要语音译文时开启</td><td style={{ verticalAlign: "top" }}>按所选版本及场景配置</td><td style={{ verticalAlign: "top" }}>不支持开启</td></tr>
  </tbody>
</table>

### 配置媒体参数和轨道

音频上行和下行应分别配置：上行使用 `setAudioEncoderConfig`，下行使用 `setAudioDecoderConfig`。这些参数用于网络传输，网关会将音频转换为模型所需的格式。传输编码配置与模型事件中的音频格式参数应分别按 SDK 和目标模型的要求设置。

按方向启动 `startAudioCapture` 或 `startAudioPlayer`。自定义输入输出见下文高阶能力。

`publishTracks` 表示客户端发送的轨道，`subscribeTracks` 表示客户端接收的轨道：

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "26%" }} />

    <col style={{ width: "37%" }} />

    <col style={{ width: "37%" }} />
  </colgroup>

  <thead>
    <tr><th style={{ verticalAlign: "top" }}>场景</th><th style={{ verticalAlign: "top" }}><code>publishTracks</code></th><th style={{ verticalAlign: "top" }}><code>subscribeTracks</code></th></tr>
  </thead>

  <tbody>
    <tr><td style={{ verticalAlign: "top" }}>语音翻译</td><td style={{ verticalAlign: "top" }}>Audio、Data</td><td style={{ verticalAlign: "top" }}>Audio、Data</td></tr>
  </tbody>
</table>

在建连前关闭上行媒体发送，避免模型尚未就绪时收到输入：

```swift
engine.enableSendMediaStream(.audio, enable: false)
```

采集、发布轨道和允许发送是不同的操作。关闭发送不等于停止本地采集，也不影响 Data 轨事件收发。未添加的轨道不会因开启发送而自动创建。

## 4. 建立连接

将凭证与轨道配置填入 `AoqConnectConfig`，调用：

```swift
engine.connect(connectConfig)
```

等待 `onConnectionStatusChange` 返回 `.connected`，再进入模型初始化流程。`connect` 调用返回不等于连接成功。

## 5. 按模型协议交互并收发媒体

### 发送和解析模型事件

客户端通过 Data 轨发送事件。以下为 iOS Swift 代码片段，其他接口详见 [iOS SDK 参考](/api-reference/realtime-api/ios-sdk)：

```swift
// eventJSON 由目标模型的客户端事件协议构造。
let msg = AoqDataMsg()
msg.data = eventJSON.data(using: .utf8)!
engine.send(msg)
```

在 `onDataMsg` 中解析回复。本模型通过 `type` 字段标识事件类型。完整字段、参数及结束条件应遵循目标模型文档。

### 就绪后开启所需媒体

满足当前模型、当前会话或任务的就绪条件后，仅开启已配置的上行方向。例如，需要语音输入时调用：

```swift
engine.enableSendMediaStream(.audio, enable: true)
```

音频通过 Audio 轨传输；模型事件和文本通过 Data 轨传输。不要使用 `input_audio_buffer.append` 重复发送音频。下行音频由已配置的播放器或外部播放逻辑处理。

## 6. 结束交互并释放资源

以下结束顺序适用于 `qwen3.8-livetranslate-flash-realtime` 的 AOQ 语音翻译：

1. 停止采集并关闭音频上行，不再发送输入，通过 Data 轨发送一次 `session.finish`。
2. 保持 AOQ 连接、Data 订阅和音频播放，继续接收尾句原文、译文和译音，等待 `session.finished`。
3. 如需完整播放译音，完成本地音频播放收尾后，再断开连接并释放资源。

`session.finish` 和 `session.finished` 的说明分别参见[客户端事件](/api-reference/speech-translation/livetranslate-realtime/client-events)和[服务端事件](/api-reference/speech-translation/livetranslate-realtime/server-events)。完整代码参见[实时语音翻译实践](/developer-guides/tutorials/realtime/aoq-livetranslate)。

完成上述收尾后，由客户端业务层调用 AOQ SDK 的断开连接和释放资源接口：

```swift
engine.disconnect()
AoqClientEngine.destroy()
```

异常断开后清理业务层就绪状态，按[连接状态管理](/api-reference/realtime-api/connection-management)处理后续连接；重新建连后按模型协议重新初始化。

## Data 通道发送和接收事件

客户端通过 AOQ SDK 的 Data 轨发送和接收模型事件。连接时需要发布和订阅 Data 轨；发送时将模型事件序列化后放入 `AoqDataMsg`，并调用所用平台的 Data 发送接口；接收时在 `onDataMsg` 回调中解析消息。接口详见[各平台 SDK](/api-reference/realtime-api/aoq-sdk-intro)。

发送事件的名称、字段、参数和调用时机遵循目标模型的**客户端事件定义**；收到消息后的解析方式、状态变更、结果和错误处理遵循该模型的**服务端事件定义**。初始化事件根据模型要求按需发送，后续文本和控制事件按照业务需要发送。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "26%" }} />

    <col style={{ width: "37%" }} />

    <col style={{ width: "37%" }} />
  </colgroup>

  <thead>
    <tr><th style={{ verticalAlign: "top" }}>模型/应用</th><th style={{ verticalAlign: "top" }}>客户端事件定义（发送）</th><th style={{ verticalAlign: "top" }}>服务端事件定义（接收）</th></tr>
  </thead>

  <tbody>
    <tr><td style={{ verticalAlign: "top" }}>Qwen-LiveTranslate-Realtime</td><td style={{ verticalAlign: "top" }}><Link href="/zh/model-studio/live-translator-client-events">客户端事件</Link></td><td style={{ verticalAlign: "top" }}><Link href="/zh/model-studio/live-translator-server-events">服务端事件</Link></td></tr>
  </tbody>
</table>

模型事件的发送与接收还应遵循以下规则：

- 使用事件的 `type` 字段识别模型事件，关联标识按本模型事件参考处理。

- 模型要求的初始化确认、输入提交、响应取消和任务结束等操作，均在 Data 通道中按对应协议处理；它们属于模型交互语义，与断开传输连接是不同操作。

- 结束前按本模型事件说明完成输入提交和结果接收；需要完整播放时，处理完本地待播音频再释放连接。

- 媒体数据通过媒体轨道传输。引用模型事件文档时，媒体封装和可用交互模式仍遵循本文的接入方式，不直接套用 WebSocket 的媒体发送方式。

## 高阶能力

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "26%" }} />

    <col style={{ width: "37%" }} />

    <col style={{ width: "37%" }} />
  </colgroup>

  <thead>
    <tr><th style={{ verticalAlign: "top" }}>能力</th><th style={{ verticalAlign: "top" }}>使用场景</th><th style={{ verticalAlign: "top" }}>文档</th></tr>
  </thead>

  <tbody>
    <tr><td style={{ verticalAlign: "top" }}>控制音频发送</td><td style={{ verticalAlign: "top" }}>等待模型就绪、暂停音频上行</td><td style={{ verticalAlign: "top" }}><Link href="/zh/model-studio/aoq-media-stream-control">媒体流发送管理</Link></td></tr>
    <tr><td style={{ verticalAlign: "top" }}>音频设备与处理</td><td style={{ verticalAlign: "top" }}>编解码、扬声器、文件混音、音频帧回调</td><td style={{ verticalAlign: "top" }}><Link href="/zh/model-studio/aoq-audio-features">音频常用功能</Link></td></tr>
    <tr><td style={{ verticalAlign: "top" }}>外部音频输入</td><td style={{ verticalAlign: "top" }}>使用业务侧音频源</td><td style={{ verticalAlign: "top" }}><Link href="/zh/model-studio/aoq-custom-audio-capture">自定义音频采集</Link></td></tr>
    <tr><td style={{ verticalAlign: "top" }}>外部音频输出</td><td style={{ verticalAlign: "top" }}>由业务侧处理或播放输出音频</td><td style={{ verticalAlign: "top" }}><Link href="/zh/model-studio/aoq-custom-audio-playback">自定义音频播放</Link></td></tr>
  </tbody>
</table>

AOQ SDK 的通用视频接口参见[视频常用功能](/api-reference/realtime-api/video-features)和[自定义视频输入](/api-reference/realtime-api/custom-video-input)。

媒体发送控制只控制媒体传输。模型响应取消、轮次提交等行为仍需使用目标模型的事件协议。

## 会话配置示例

<Note>
  以下示例适用于 `qwen3.8-livetranslate-flash-realtime`。音频通过媒体轨道传输，不使用 WebSocket 的媒体发送事件。
</Note>

以下示例将语音翻译为英语，使用默认音色，不开启声音复刻。完整代码参见[实时语音翻译实践](/developer-guides/tutorials/realtime/aoq-livetranslate)。

```json expandable
{
  "type": "session.update",
  "session": {
    "output_modalities": [
      "text",
      "audio"
    ],
    "audio": {
      "input": {
        "turn_detection": {
          "type": "speaker_detection",
          "threshold": 0.5
        }
      }
    },
    "translation": {
      "language": "en"
    }
  }
}
```

## AOQ SDK 下载 <span id="sdkdl-h2-aoq" />

以下版本更新说明描述 AOQ SDK 的通用能力，本模型的媒体支持范围见上方[本模型的媒体方向](#conn-aoq-model-media-title)。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "8%" }} />

    <col style={{ width: "10%" }} />

    <col style={{ width: "40%" }} />

    <col style={{ width: "12%" }} />

    <col style={{ width: "30%" }} />
  </colgroup>

  <thead><tr><th style={{ verticalAlign: "top" }}><strong>版本</strong></th><th style={{ verticalAlign: "top" }}><strong>平台</strong></th><th style={{ verticalAlign: "top" }}><strong>下载</strong></th><th style={{ verticalAlign: "top" }}><strong>更新日期</strong></th><th style={{ verticalAlign: "top" }}><strong>更新说明</strong></th></tr></thead>

  <tbody>
    <tr>
      <td rowSpan={7} style={{ verticalAlign: "top" }}>
        v1.4.0
      </td>

      <td style={{ verticalAlign: "top" }}>
        Android
      </td>

      <td style={{ verticalAlign: "top" }}>
        [AoqClientSdk-release.aar](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f93a6.aar)

        [libPluginOpus.zip](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f939f.zip)
      </td>

      <td rowSpan={7} style={{ verticalAlign: "top" }}>
        2026-10-27
      </td>

      <td rowSpan={7} style={{ verticalAlign: "top" }}>
        1. 支持从外部输入 H.264 视频。
        2. 优化性能。
        3. 修复已知的稳定性问题。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        iOS
      </td>

      <td style={{ verticalAlign: "top" }}>
        [AoqClientSdk.framework.zip](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9398.zip)

        [AoqScreenShare.framework.zip](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f939e.zip)

        [PluginOpus.framework.zip](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f939d.zip)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        HarmonyOS
      </td>

      <td style={{ verticalAlign: "top" }}>
        [AoqClientSdk.har](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f939c.har)

        [libPluginOpus.zip](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9393.zip)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        Windows
      </td>

      <td style={{ verticalAlign: "top" }}>
        [AoqClientSdk-windows-x64.zip](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9392.zip)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        macOS
      </td>

      <td style={{ verticalAlign: "top" }}>
        [AoqClientSdk.framework.zip](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f93a1.zip)

        [PluginOpus.framework.zip](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9391.zip)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        Electron
      </td>

      <td style={{ verticalAlign: "top" }}>
        [aoq-electron-sdk-1.4.0-59463182.tgz](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9390.tgz)

        也可以通过 npm 安装：

        `npm install aoq-electron-sdk@1.4.0-59463182`
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        Linux
      </td>

      <td style={{ verticalAlign: "top" }}>
        `x86_64`: [AoqClientSdk.zip](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9397.zip)

        `arm64`: [AoqClientSdk.zip](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9396.zip)
      </td>
    </tr>

    <tr><td rowSpan={7} style={{ verticalAlign: "top" }}>v1.3.0</td><td style={{ verticalAlign: "top" }}>Android</td><td style={{ verticalAlign: "top" }}><div><Link href="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9dab.aar">AoqClientSdk-release.aar</Link></div><div><Link href="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9d8c.zip">libPluginOpus.zip</Link></div></td><td rowSpan={7} style={{ verticalAlign: "top" }}>2026-09-18</td><td rowSpan={7} style={{ verticalAlign: "top" }}><ol style={{ marginTop: 0 }}><li style={{ marginTop: 0 }}><p style={{ marginTop: 0 }}>新增屏幕共享能力。</p></li><li><p style={{ marginTop: 0 }}>废弃 bitcode。</p></li><li><p style={{ marginTop: 0 }}>支持远程加载 .so 库。</p></li><li><p style={{ marginTop: 0 }}>支持从外部设置编码帧最大值。</p></li><li><p style={{ marginTop: 0 }}>将默认编解码器调整为 Opus。</p></li><li><p style={{ marginTop: 0 }}>优化性能。</p></li><li><p style={{ marginTop: 0 }}>修复已知的稳定性问题。</p></li></ol></td></tr>
    <tr><td style={{ verticalAlign: "top" }}>iOS</td><td style={{ verticalAlign: "top" }}><div><Link href="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9d83.zip">AoqClientSdk.framework.zip</Link></div><div><Link href="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9d82.zip">AoqScreenShare.framework.zip</Link></div><div><Link href="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9d81.zip">PluginOpus.framework.zip</Link></div></td></tr>
    <tr><td style={{ verticalAlign: "top" }}>HarmonyOS</td><td style={{ verticalAlign: "top" }}><div><Link href="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9d80.har">AoqClientSdk.har</Link></div><div><Link href="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9d87.zip">libPluginOpus.zip</Link></div></td></tr>
    <tr><td style={{ verticalAlign: "top" }}>Windows</td><td style={{ verticalAlign: "top" }}><Link href="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9d86.zip">AoqClientSdk-windows-x64.zip</Link></td></tr>
    <tr><td style={{ verticalAlign: "top" }}>macOS</td><td style={{ verticalAlign: "top" }}><div><Link href="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9d85.zip">AoqClientSdk.framework.zip</Link></div><div><Link href="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9d84.zip">PluginOpus.framework.zip</Link></div></td></tr>
    <tr><td style={{ verticalAlign: "top" }}>Electron</td><td style={{ verticalAlign: "top" }}><div><Link href="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9d9b.tgz">aoq-electron-sdk-1.3.0-58586345.tgz</Link></div><div>也可以通过 npm 安装：<code>npm install aoq-electron-sdk\@1.3.0-58586345</code></div></td></tr>
    <tr><td style={{ verticalAlign: "top" }}>Linux</td><td style={{ verticalAlign: "top" }}><div>x86\_64: <Link href="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9d9a.zip">AoqClientSdk.zip</Link></div><div>arm64: <Link href="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9d99.zip">AoqClientSdk.zip</Link></div></td></tr>
    <tr><td style={{ verticalAlign: "top" }}>v1.2.2</td><td style={{ verticalAlign: "top" }}>iOS</td><td style={{ verticalAlign: "top" }}><Link href="https://g-adoc.alcasset.com/media/maas_docs/sfm/common/files/6a4b3c2d1e0f9e68.zip">AoqClientSdk.framework.zip</Link></td><td style={{ verticalAlign: "top" }}>2026-09-09</td><td style={{ verticalAlign: "top" }}><ol style={{ marginTop: 0 }}><li style={{ marginTop: 0 }}><p style={{ marginTop: 0 }}>修复 iOS 通话被系统或第三方语音通话打断后，在中断结束时无法恢复通话的问题。</p></li> <li><p style={{ marginTop: 0 }}>优化 iOS 通话起始阶段的回声抑制效果。</p></li></ol></td></tr><tr><td rowSpan={7} style={{ verticalAlign: "top" }}>v1.2.0</td><td style={{ verticalAlign: "top" }}>Android</td><td style={{ verticalAlign: "top" }}><div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260817/eiejsg/AoqClientSdk-release.aar">AoqClientSdk-release.aar</Link></div> <div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260817/kvogns/libPluginOpus.zip">libPluginOpus.zip</Link></div></td><td rowSpan={7} style={{ verticalAlign: "top" }}>2026-08-17</td><td rowSpan={7} style={{ verticalAlign: "top" }}><ol style={{ marginTop: 0 }}><li style={{ marginTop: 0 }}><p style={{ marginTop: 0 }}>新增macOS平台支持</p></li> <li><p style={{ marginTop: 0 }}>新增Windows平台支持</p></li> <li><p style={{ marginTop: 0 }}>新增Electron平台支持</p></li> <li><p style={{ marginTop: 0 }}>Linux平台同时支持Python和C++接口</p></li> <li><p style={{ marginTop: 0 }}>新增音量检测功能</p></li> <li><p style={{ marginTop: 0 }}>优化性能</p></li> <li><p style={{ marginTop: 0 }}>修复已知的稳定性问题</p></li></ol></td></tr><tr><td style={{ verticalAlign: "top" }}>iOS</td><td style={{ verticalAlign: "top" }}><div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260817/xojbbu/AoqClientSdk.framework.zip">AoqClientSdk.framework.zip</Link></div> <div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260817/hdcfjp/PluginOpus.framework.zip">PluginOpus.framework.zip</Link></div></td></tr><tr><td style={{ verticalAlign: "top" }}>HarmonyOS</td><td style={{ verticalAlign: "top" }}><div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260817/txwctz/AoqClientSdk.har">AoqClientSdk.har</Link></div> <div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260817/ogziwz/libPluginOpus.zip">libPluginOpus.zip</Link></div></td></tr><tr><td style={{ verticalAlign: "top" }}>Windows</td><td style={{ verticalAlign: "top" }}><div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260817/ryieyw/AoqClientSdk-windows-x64.zip">AoqClientSdk-windows-x64.zip</Link></div> <div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260817/jsooaa/PluginOpus.dll.zip">PluginOpus.dll.zip</Link></div></td></tr><tr><td style={{ verticalAlign: "top" }}>macOS</td><td style={{ verticalAlign: "top" }}><div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260817/xwgbgr/AoqClientSdk.framework.zip">AoqClientSdk.framework.zip</Link></div> <div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260817/cusppf/PluginOpus.framework.zip">PluginOpus.framework.zip</Link></div></td></tr><tr><td style={{ verticalAlign: "top" }}>Electron</td><td style={{ verticalAlign: "top" }}><div>安装包：<Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260817/kgxgow/aoq-electron-sdk-1.2.0-57407598.tgz">aoq-electron-sdk-1.2.0-57407598.tgz</Link></div> <div>也可以通过npm安装：<code>npm install aoq-electron-sdk\@1.2.0-57407598</code></div></td></tr><tr><td style={{ verticalAlign: "top" }}>Linux</td><td style={{ verticalAlign: "top" }}><div>x86\_64：<Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260817/duxbqa/AoqClientSdk.zip">AoqClientSdk.zip</Link></div> <div>arm64：<Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260817/nknxye/AoqClientSdk.zip">AoqClientSdk.zip</Link></div></td></tr><tr><td rowSpan={4} style={{ verticalAlign: "top" }}>v1.1.0</td><td style={{ verticalAlign: "top" }}>Android</td><td style={{ verticalAlign: "top" }}><div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260803/mzfhfm/AoqClientSdk-v1.1.0.aar">AoqClientSdk-v1.1.0.aar</Link></div> <div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260803/mnwwkr/libPluginOpus.zip">libPluginOpus.zip</Link></div></td><td rowSpan={4} style={{ verticalAlign: "top" }}>2026-07-31</td><td rowSpan={4} style={{ verticalAlign: "top" }}><ol style={{ marginTop: 0 }}><li style={{ marginTop: 0 }}><p style={{ marginTop: 0 }}>支持ASR模型</p></li> <li><p style={{ marginTop: 0 }}>支持TTS模型</p></li> <li><p style={{ marginTop: 0 }}>支持多模态交互套件</p></li> <li><p style={{ marginTop: 0 }}>新增支持Linux平台</p></li> <li><p style={{ marginTop: 0 }}>优化性能</p></li> <li><p style={{ marginTop: 0 }}>解决已知的稳定性问题</p></li></ol></td></tr><tr><td style={{ verticalAlign: "top" }}>iOS</td><td style={{ verticalAlign: "top" }}><div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260803/bhiqbu/AoqClientSdk-v1.1.0.zip">AoqClientSdk-v1.1.0.zip</Link></div> <div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260803/shapwe/PluginOpus.framework.zip">PluginOpus.framework.zip</Link></div></td></tr><tr><td style={{ verticalAlign: "top" }}>HarmonyOS</td><td style={{ verticalAlign: "top" }}><div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260803/qtyubq/AoqClientSdk-v1.1.0.har">AoqClientSdk-v1.1.0.har</Link></div> <div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260803/hugetl/libPluginOpus.zip">libPluginOpus.zip</Link></div></td></tr><tr><td style={{ verticalAlign: "top" }}>Linux</td><td style={{ verticalAlign: "top" }}><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260803/swaqde/AoqClientSdk.zip">AoqClientSdk.zip</Link></td></tr><tr><td rowSpan={3} style={{ verticalAlign: "top" }}>v1.0.1</td><td style={{ verticalAlign: "top" }}>Android</td><td style={{ verticalAlign: "top" }}><div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260715/sqsjum/AoqClientSdk-v1.0.1.aar">AoqClientSdk-v1.0.1.aar</Link></div> <div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260715/oxzenn/libPluginOpus.zip">libPluginOpus.zip</Link></div></td><td rowSpan={3} style={{ verticalAlign: "top" }}>2026-07-09</td><td rowSpan={3} style={{ verticalAlign: "top" }}><ol style={{ marginTop: 0 }}><li style={{ marginTop: 0 }}><p style={{ marginTop: 0 }}>支持AOQ协议接入模型/应用</p></li> <li><p style={{ marginTop: 0 }}>支持音视频编解码参数</p></li> <li><p style={{ marginTop: 0 }}>支持音视频设备采集及播放</p></li> <li><p style={{ marginTop: 0 }}>支持自定义外部输入音频采集</p></li> <li><p style={{ marginTop: 0 }}>支持自定义外部输入视频采集</p></li> <li><p style={{ marginTop: 0 }}>支持自定义外部输入视频编码</p></li> <li><p style={{ marginTop: 0 }}>支持控制媒体流的发送</p></li></ol></td></tr><tr><td style={{ verticalAlign: "top" }}>iOS</td><td style={{ verticalAlign: "top" }}><div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260715/vlyumo/AoqClientSdk-v1.0.1.zip">AoqClientSdk-v1.0.1.zip</Link></div> <div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260715/rbvmfq/PluginOpus.framework.zip">PluginOpus.framework.zip</Link></div></td></tr><tr><td style={{ verticalAlign: "top" }}>HarmonyOS</td><td style={{ verticalAlign: "top" }}><div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260715/zwlikp/AoqClientSdk-v1.0.1.har">AoqClientSdk-v1.0.1.har</Link></div> <div><Link href="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260715/wvtyrh/libPluginOpus.zip">libPluginOpus.zip</Link></div></td></tr>
  </tbody>
</table>

<Tip>
  AOQ使用音频插件的方式加载Opus编解码器，如果需要Opus编解码时需要下载Opus插件并加载到工程内。
</Tip>

## 事件参考

- [客户端事件](/api-reference/speech-translation/livetranslate-realtime/client-events)
- [服务端事件](/api-reference/speech-translation/livetranslate-realtime/server-events)

## 场景教程

- [使用 AOQ 接入 qwen3.8-livetranslate-flash-realtime 实现实时语音翻译](/developer-guides/tutorials/realtime/aoq-livetranslate)
