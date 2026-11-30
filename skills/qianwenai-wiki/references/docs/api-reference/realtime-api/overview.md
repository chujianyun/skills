> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Realtime API 概述

> 了解 Realtime API 支持的模型、接入方式、鉴权流程及现有教程和 Demo。

Realtime API 支持实时多模态交互、语音识别、语音合成、语音对话和音视频翻译。先查找所需模型支持的接入方式，再根据应用场景选择并进入对应的接入文档。

## 模型与协议支持 <span id="rtov-s02h2" />

<span id="选择模型" />

下表列出各模型和应用支持的协议。点击「支持」查看对应的接入文档。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "15%" }} />

    <col style={{ width: "25%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "20%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        <strong>模型/应用类型</strong>
      </th>

      <th style={{ verticalAlign: "top" }}>
        <strong>模型</strong>
      </th>

      <th style={{ verticalAlign: "top" }}>
        <strong>WebSocket</strong>
      </th>

      <th style={{ verticalAlign: "top" }}>
        <strong>WebRTC</strong>
      </th>

      <th style={{ verticalAlign: "top" }}>
        <strong>AOQ</strong>
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        [实时全模态](/api-reference/real-time-multimodal/directory)
      </td>

      <td style={{ verticalAlign: "top" }}>
        qwen3.8-omni-flash-realtime、qwen3.5-omni-plus-realtime、qwen3.5-omni-flash-realtime
      </td>

      <td style={{ verticalAlign: "top" }}>
        [支持](/api-reference/real-time-multimodal/websocket-access)
      </td>

      <td style={{ verticalAlign: "top" }}>
        [支持](/api-reference/realtime-api/webrtc-access)
      </td>

      <td style={{ verticalAlign: "top" }}>
        [支持](/api-reference/real-time-multimodal/aoq-access)
      </td>
    </tr>

    <tr>
      <td rowSpan={2} style={{ verticalAlign: "top" }}>
        实时语音合成
      </td>

      <td style={{ verticalAlign: "top" }}>
        qwen-audio-3.1-tts-plus、qwen-audio-3.1-tts-flash、qwen-audio-3.0-tts-flash、qwen-audio-3.0-tts-plus
      </td>

      <td style={{ verticalAlign: "top" }}>
        [支持](/api-reference/speech-synthesis/qwen-audio-tts/websocket-api)
      </td>

      <td style={{ verticalAlign: "top" }}>
        不支持
      </td>

      <td style={{ verticalAlign: "top" }}>
        [支持](/api-reference/speech-synthesis/qwen-audio-tts/aoq-access)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        CosyVoice系列模型
      </td>

      <td style={{ verticalAlign: "top" }}>
        [支持](/api-reference/speech-synthesis/cosyvoice/websocket-api)
      </td>

      <td style={{ verticalAlign: "top" }}>
        不支持
      </td>

      <td style={{ verticalAlign: "top" }}>
        [支持](/api-reference/speech-synthesis/cosyvoice/aoq-access)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        实时语音识别
      </td>

      <td style={{ verticalAlign: "top" }}>
        qwen-audio-3.1-asr-flash-message、qwen-audio-3.1-asr-flash-streaming、qwen-audio-3.0-asr-flash-streaming、Fun-ASR-Realtime系列模型
      </td>

      <td style={{ verticalAlign: "top" }}>
        [Qwen-Audio-ASR-Message](/api-reference/speech-recognition/qwen-asr-message/websocket-api)

        [Qwen-Audio-ASR-Streaming](/api-reference/speech-recognition/qwen-audio-asr-streaming/websocket-api)

        [Fun-ASR-Realtime](/api-reference/speech-recognition/fun-asr-realtime/websocket-api)
      </td>

      <td style={{ verticalAlign: "top" }}>
        不支持
      </td>

      <td style={{ verticalAlign: "top" }}>
        [Qwen-Audio-ASR-Message](/api-reference/speech-recognition/qwen-asr-message/aoq-access)

        [Qwen-Audio-ASR-Streaming](/api-reference/speech-recognition/qwen-audio-asr-streaming/aoq-access)

        [Fun-ASR-Realtime](/api-reference/speech-recognition/fun-asr-realtime/aoq-access)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [实时语音对话](/api-reference/qwen-audio-realtime/directory)
      </td>

      <td style={{ verticalAlign: "top" }}>
        qwen-audio-3.1-realtime-plus、qwen-audio-3.1-realtime-flash、qwen-audio-3.0-realtime-plus、qwen-audio-3.0-realtime-flash
      </td>

      <td style={{ verticalAlign: "top" }}>
        [支持](/api-reference/qwen-audio-realtime/websocket-access)
      </td>

      <td style={{ verticalAlign: "top" }}>
        [支持](/api-reference/qwen-audio-realtime/webrtc-access)
      </td>

      <td style={{ verticalAlign: "top" }}>
        [支持](/api-reference/qwen-audio-realtime/aoq-access)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [Qwen-Audio-Live](/api-reference/qwen-audio-live/overview)
      </td>

      <td style={{ verticalAlign: "top" }}>
        `qwen-audio-3.1-live`
      </td>

      <td style={{ verticalAlign: "top" }}>
        [支持](/api-reference/qwen-audio-live/websocket-access)
      </td>

      <td style={{ verticalAlign: "top" }}>
        [支持](/api-reference/qwen-audio-live/webrtc-access)
      </td>

      <td style={{ verticalAlign: "top" }}>
        [支持](/api-reference/qwen-audio-live/aoq-access)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [实时语音翻译](/api-reference/speech-translation/livetranslate-realtime/directory)
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen-Livetranslate-Realtime 系列模型
      </td>

      <td style={{ verticalAlign: "top" }}>
        [支持](/api-reference/speech-translation/livetranslate-realtime/websocket-access)
      </td>

      <td style={{ verticalAlign: "top" }}>
        [支持](/api-reference/speech-translation/livetranslate-realtime/webrtc-access)
      </td>

      <td style={{ verticalAlign: "top" }}>
        [支持](/api-reference/speech-translation/livetranslate-realtime/aoq-access)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        多模态开发套件
      </td>

      <td style={{ verticalAlign: "top" }}>
        multimodal-dialog
      </td>

      <td style={{ verticalAlign: "top" }}>
        支持
      </td>

      <td style={{ verticalAlign: "top" }}>
        支持
      </td>

      <td style={{ verticalAlign: "top" }}>
        支持
      </td>
    </tr>
  </tbody>
</table>

<Note>
  模型的名称、上下文、价格、快照版本等信息请参见[千问AI平台控制台](https://platform.qianwenai.com/)；并发限流条件请参考限流。
</Note>

## 接入方式选择 <span id="rtov-protocol-selection" /> <span id="协议选型" />

Realtime API 支持 WebSocket、WebRTC 和 AOQ（AI over QUIC）三种接入方式。可用方式及输入、输出能力以所选模型的接入文档为准。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "25%" }} />

    <col style={{ width: "25%" }} />

    <col style={{ width: "25%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        <strong>维度</strong>
      </th>

      <th style={{ verticalAlign: "top" }}>
        <strong>WebSocket</strong>
      </th>

      <th style={{ verticalAlign: "top" }}>
        <strong>WebRTC</strong>
      </th>

      <th style={{ verticalAlign: "top" }}>
        <strong>AOQ</strong>
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        适用场景
      </td>

      <td style={{ verticalAlign: "top" }}>
        实时语音和多模态交互、服务端集成、快速原型验证
      </td>

      <td style={{ verticalAlign: "top" }}>
        浏览器实时音视频交互、已有 WebRTC 基础设施的应用
      </td>

      <td style={{ verticalAlign: "top" }}>
        需要弱网优化及音视频、模型事件协同传输的原生应用
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        浏览器兼容性
      </td>

      <td style={{ verticalAlign: "top" }}>
        原生支持；需满足对应接口的鉴权要求
      </td>

      <td style={{ verticalAlign: "top" }}>
        原生支持
      </td>

      <td style={{ verticalAlign: "top" }}>
        当前 AOQ SDK 不提供浏览器接入
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        回声消除/降噪
      </td>

      <td style={{ verticalAlign: "top" }}>
        由客户端使用的音频采集与处理组件提供
      </td>

      <td style={{ verticalAlign: "top" }}>
        由浏览器或 WebRTC 客户端提供，依平台与配置而定
      </td>

      <td style={{ verticalAlign: "top" }}>
        以所用平台的 AOQ SDK 音频配置为准
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        端侧平台支持
      </td>

      <td style={{ verticalAlign: "top" }}>
        全平台（任何支持 WebSocket 的环境）
      </td>

      <td style={{ verticalAlign: "top" }}>
        浏览器、移动端
      </td>

      <td style={{ verticalAlign: "top" }}>
        移动端、桌面端和 Linux，详见 [AOQ SDK 下载](/api-reference/realtime-api/sdk-download#sdkdl-h2-aoq)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        Token Plan
      </td>

      <td style={{ verticalAlign: "top" }}>
        支持
      </td>

      <td style={{ verticalAlign: "top" }}>
        支持
      </td>

      <td style={{ verticalAlign: "top" }}>
        支持
      </td>
    </tr>
  </tbody>
</table>

- <strong>WebSocket</strong>：适用于实时语音和多模态交互、服务端集成及原型验证。通过 DashScope SDK 可快速实现实时语音对话。
- <strong>WebRTC</strong>：适用于需要浏览器原生支持或已有 WebRTC 基础设施的实时音视频交互。
- <strong>AOQ</strong>：AOQ 基于 QUIC，面向弱网下的实时交互进行优化，支持音视频与模型事件分轨传输，适用于需要集成媒体采集、编解码和播放能力的原生应用。

## 接入准备 <span id="conn-connection-options" />

<span id="conn-rtc-title" />

<span id="conn-rtc-data-channel" />

<span id="tkauth-get-apikey-title" />

<span id="步骤-1-开通千问AI平台服务" />

<span id="tkauth-get-apikey-step1-title" />

<span id="步骤-2-创建-api-key" />

<span id="tkauth-get-apikey-step2-title" />

<span id="获取-api-key" />

确认业务空间与接入域名，获取该业务空间对应的 [API Key](/api-reference/preparation/api-key)。

<Note>
  首次使用时，按控制台提示开通服务。创建后请立即复制并妥善保存 API Key，通过环境变量管理，勿嵌入客户端或提交到代码仓库。
</Note>

使用 AOQ 时，按客户端平台下载 [AOQ SDK](/api-reference/realtime-api/sdk-download#sdkdl-h2-aoq)。

### 鉴权方式 <span id="tkauth-authentication-methods" />

Realtime API 使用 API Key 进行身份认证。无论选择 AOQ、WebRTC 还是 WebSocket 协议接入，均通过 HTTP 请求头中的 `Authorization` 字段携带 Bearer Token 完成身份验证。

WebRTC 和 WebSocket 在建连时鉴权；AOQ 在 AppServer 请求连接凭证时使用 API Key 鉴权，客户端随后使用临时 Token 建连。连接建立后的数据传输无需重复鉴权。

### 建连鉴权详解 <span id="tkauth-auth-detail-title" />

<span id="aoq-协议鉴权" />

<span id="tkauth-aoq-title" />

<span id="webrtc-协议鉴权" />

<span id="tkauth-webrtc-title" />

<span id="websocket-协议鉴权" />

<span id="tkauth-websocket-title" />

<Tabs>
  <Tab title="WebSocket">
    WebSocket 在建立连接时通过 HTTP 请求头携带 API Key 进行鉴权，具体要求参见对应模型的接入文档。

    - [Qwen-Omni-Realtime](/api-reference/real-time-multimodal/websocket-access)
    - [Qwen-Audio-TTS](/api-reference/speech-synthesis/qwen-audio-tts/websocket-api)
    - [CosyVoice](/api-reference/speech-synthesis/cosyvoice/websocket-api)
    - [Qwen-Audio-ASR-Message](/api-reference/speech-recognition/qwen-asr-message/websocket-api)
    - [Qwen-Audio-ASR-Streaming](/api-reference/speech-recognition/qwen-audio-asr-streaming/websocket-api)
    - [Fun-ASR-Realtime](/api-reference/speech-recognition/fun-asr-realtime/websocket-api)
    - [Qwen-Audio-Realtime](/api-reference/qwen-audio-realtime/websocket-access)
    - [Qwen-LiveTranslate-Realtime](/api-reference/speech-translation/livetranslate-realtime/websocket-access)
    - 多模态开发套件
  </Tab>

  <Tab title="WebRTC">
    Qwen-Audio-Live 使用控制 WebSocket 提交 Offer SDP，在建立 WebSocket 连接时鉴权。见 [Qwen-Audio-Live WebRTC 接入](/api-reference/qwen-audio-live/webrtc-access)。

    以下模型通过 HTTP POST 交换 SDP，并在这一阶段鉴权。客户端发送 Offer SDP，服务端返回 Answer SDP。

    - [Qwen-Omni-Realtime](/api-reference/realtime-api/webrtc-access)
    - [Qwen-Audio-Realtime](/api-reference/qwen-audio-realtime/webrtc-access#authentication)
    - [Qwen-LiveTranslate-Realtime](/api-reference/speech-translation/livetranslate-realtime/webrtc-access)
  </Tab>

  <Tab title="AOQ">
    AOQ 采用**服务端代理鉴权**模式：API Key 仅在业务 AppServer 侧使用，客户端通过网关返回的临时 Token 建连，避免 API Key 暴露在客户端。

    <span id="参数说明" />

    <span id="响应示例" />

    <span id="响应参数说明" />

    <span id="aoq-client-sdk-连接示例" />

    #### 获取连接凭证 <span id="aoq-token-prefetch" />

    业务需要媒体连接时，由 AppServer 请求连接凭证并返回客户端，客户端随即调用 `connect(config)` 建连。

    如需提前获取凭证，AppServer 可在请求体中设置 `tokenExpiresInSecs`。客户端必须在指定的有效期内完成建连；过期后需重新获取凭证。未设置时，获取凭证后应立即建连。该参数不限制建连后的会话时长。

    <Image src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/zh/images/6a4b3c2d1e0f90b0.png" alt="AOQ 即时鉴权与媒体建连时序" width={600} />

    #### 请求路径 <span id="aoq-request-paths" />

    <table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
      <colgroup>
        <col style={{ width: "65%" }} />

        <col style={{ width: "35%" }} />
      </colgroup>

      <thead><tr><th style={{ verticalAlign: "top" }}>模型系列</th><th style={{ verticalAlign: "top" }}>建连请求路径</th></tr></thead>

      <tbody>
        <tr><td style={{ verticalAlign: "top" }}>Qwen-Omni-Realtime、Qwen-Audio-Realtime、Qwen-Livetranslate-Realtime</td><td style={{ verticalAlign: "top" }}><code>/api/v1/webrtc/realtime</code></td></tr>
        <tr><td style={{ verticalAlign: "top" }}>Qwen-Audio-TTS、CosyVoice、Qwen-Audio-ASR-Streaming、Qwen-Audio-ASR-Message、Fun-ASR-Realtime</td><td style={{ verticalAlign: "top" }}><code>/api/v1/webrtc/inference</code></td></tr>
      </tbody>
    </table>

    #### 请求说明 <span id="tkauth-aoq-request-fields-title" />

    <table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
      <colgroup>
        <col style={{ width: "25%" }} />

        <col style={{ width: "21%" }} />

        <col style={{ width: "54%" }} />
      </colgroup>

      <thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>位置与类型</th><th style={{ verticalAlign: "top" }}>说明</th></tr></thead>

      <tbody>
        <tr>
          <td style={{ verticalAlign: "top" }}>
            `{endpoint}`
          </td>

          <td style={{ verticalAlign: "top" }}>
            URL · `string`
          </td>

          <td style={{ verticalAlign: "top" }}>
            必填。使用业务空间对应的接入域名。使用 Token Plan 时，域名中的 `WorkspaceId` 固定为 `token-plan`。
          </td>
        </tr>

        <tr>
          <td style={{ verticalAlign: "top" }}>
            `model`
          </td>

          <td style={{ verticalAlign: "top" }}>
            查询参数 · `string`
          </td>

          <td style={{ verticalAlign: "top" }}>
            必填。待调用的模型 ID，建连路径按上表中的模型系列选择。
          </td>
        </tr>

        <tr>
          <td style={{ verticalAlign: "top" }}>
            `Authorization`
          </td>

          <td style={{ verticalAlign: "top" }}>
            请求头 · `string`
          </td>

          <td style={{ verticalAlign: "top" }}>
            必填。格式为 `Bearer $DASHSCOPE_API_KEY`，使用与接入域名对应的 API Key。
          </td>
        </tr>

        <tr>
          <td style={{ verticalAlign: "top" }}>
            `Content-Type`
          </td>

          <td style={{ verticalAlign: "top" }}>
            请求头 · `string`
          </td>

          <td style={{ verticalAlign: "top" }}>
            必填。固定为 `application/json`。
          </td>
        </tr>

        <tr>
          <td style={{ verticalAlign: "top" }}>
            `x-dashscope-rtc-transport`
          </td>

          <td style={{ verticalAlign: "top" }}>
            请求头 · `string`
          </td>

          <td style={{ verticalAlign: "top" }}>
            必填。原生 AOQ SDK 使用 `moq`；通过浏览器 WebTransport 接入的 Web SDK 使用 `webtransport`。
          </td>
        </tr>

        <tr>
          <td style={{ verticalAlign: "top" }}>
            `clientIp`
          </td>

          <td style={{ verticalAlign: "top" }}>
            请求体 · `string`
          </td>

          <td style={{ verticalAlign: "top" }}>
            选填。客户端真实公网 IP，用于选择 Relay 接入点；不传时使用请求来源 IP。
          </td>
        </tr>

        <tr>
          <td style={{ verticalAlign: "top" }}>
            `tokenExpiresInSecs`
          </td>

          <td style={{ verticalAlign: "top" }}>
            请求体 · `integer`
          </td>

          <td style={{ verticalAlign: "top" }}>
            选填。建连 Token 的有效期，单位为秒，取值为 1 至 1800 的整数。仅在需要提前获取凭证时设置。类型错误或超出范围会导致请求失败。
          </td>
        </tr>
      </tbody>
    </table>

    在 AppServer 上使用对应的 `{endpoint}` 和环境变量 `DASHSCOPE_API_KEY` 发起请求。以下以 qwen3.8-omni-flash-realtime 为例；调用 Inference 路径的模型时，将路径改为 `/api/v1/webrtc/inference`，并设置对应的 `model`。

    <CodeGroup>
      ```bash 建连时获取凭证（原生SDK）
      curl -X POST \
        "https://{endpoint}/api/v1/webrtc/realtime?model=qwen3.8-omni-flash-realtime" \
        -H "Authorization: Bearer ${DASHSCOPE_API_KEY}" \
        -H "Content-Type: application/json" \
        -H "x-dashscope-rtc-transport: moq" \
        -d '{}'
      ```

      ```bash 提前获取凭证（原生SDK）
      curl -X POST \
        "https://{endpoint}/api/v1/webrtc/realtime?model=qwen3.8-omni-flash-realtime" \
        -H "Authorization: Bearer ${DASHSCOPE_API_KEY}" \
        -H "Content-Type: application/json" \
        -H "x-dashscope-rtc-transport: moq" \
        -d '{"tokenExpiresInSecs": 600}'
      ```

      ```bash 建连时获取凭证（Web SDK）
      curl -X POST \
        "https://{endpoint}/api/v1/webrtc/realtime?model=qwen3.8-omni-flash-realtime" \
        -H "Authorization: Bearer ${DASHSCOPE_API_KEY}" \
        -H "Content-Type: application/json" \
        -H "x-dashscope-rtc-transport: webtransport" \
        -d '{}'
      ```

      ```bash 提前获取凭证（Web SDK）
      curl -X POST \
        "https://{endpoint}/api/v1/webrtc/realtime?model=qwen3.8-omni-flash-realtime" \
        -H "Authorization: Bearer ${DASHSCOPE_API_KEY}" \
        -H "Content-Type: application/json" \
        -H "x-dashscope-rtc-transport: webtransport" \
        -d '{"tokenExpiresInSecs": 600}'
      ```
    </CodeGroup>

    #### 返回说明 <span id="tkauth-aoq-response-fields-title" />

    <table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
      <colgroup>
        <col style={{ width: "29%" }} />

        <col style={{ width: "13%" }} />

        <col style={{ width: "58%" }} />
      </colgroup>

      <thead><tr><th style={{ verticalAlign: "top" }}>字段</th><th style={{ verticalAlign: "top" }}>类型</th><th style={{ verticalAlign: "top" }}>说明与 SDK 映射</th></tr></thead>

      <tbody>
        <tr>
          <td style={{ verticalAlign: "top" }}>
            `sid`
          </td>

          <td style={{ verticalAlign: "top" }}>
            `string`
          </td>

          <td style={{ verticalAlign: "top" }}>
            会话唯一标识。原生 SDK 填入 `AoqConnectConfig.sid`；Web SDK 使用该标识配置连接。
          </td>
        </tr>

        <tr>
          <td style={{ verticalAlign: "top" }}>
            `aoqTokenForClient`
          </td>

          <td style={{ verticalAlign: "top" }}>
            `string`
          </td>

          <td style={{ verticalAlign: "top" }}>
            客户端建连使用的临时 Token。原生 SDK 填入 `AoqConnectConfig.token`；Web SDK 使用该 Token 建连。
          </td>
        </tr>

        <tr>
          <td style={{ verticalAlign: "top" }}>
            `clientRelayEndpoints`
          </td>

          <td style={{ verticalAlign: "top" }}>
            `array`
          </td>

          <td style={{ verticalAlign: "top" }}>
            Relay 接入点数组，每项包含 `endpoint`、`port` 和 `route_index`。原生 SDK 将接入点填入 `relayEndpoints`，把 `route_index` 映射为 `routeIndex`；未返回 `route_index` 时使用数组下标。Web SDK 的每个接入点还包含 `certHashes`。
          </td>
        </tr>

        <tr>
          <td style={{ verticalAlign: "top" }}>
            `clientRelayEndpoints[].certHashes`
          </td>

          <td style={{ verticalAlign: "top" }}>
            `array<string>`
          </td>

          <td style={{ verticalAlign: "top" }}>
            仅 Web SDK 请求返回。该接入点的 WebTransport 服务端证书 SHA-256 指纹列表，每个指纹为 64 位小写十六进制字符串。
          </td>
        </tr>

        <tr>
          <td style={{ verticalAlign: "top" }}>
            `clientRelayCertFingerprint`
          </td>

          <td style={{ verticalAlign: "top" }}>
            `string`
          </td>

          <td style={{ verticalAlign: "top" }}>
            仅原生 SDK 请求返回。将 Relay TLS 证书指纹填入 `AoqConnectConfig.certFingerprint`。Web SDK 使用各接入点中的 `certHashes`。
          </td>
        </tr>

        <tr>
          <td style={{ verticalAlign: "top" }}>
            `sidExpiresInSecs`
          </td>

          <td style={{ verticalAlign: "top" }}>
            `integer`
          </td>

          <td style={{ verticalAlign: "top" }}>
            临时建连 Token 的有效期（秒）。仅当请求设置 `tokenExpiresInSecs` 时返回，值与请求一致；未设置时不返回。
          </td>
        </tr>

        <tr>
          <td style={{ verticalAlign: "top" }}>
            `extraInfo.workspaceIdHash`
          </td>

          <td style={{ verticalAlign: "top" }}>
            `string`
          </td>

          <td style={{ verticalAlign: "top" }}>
            业务空间 ID 的哈希值。原生 SDK 填入 `AoqConnectConfig.workspaceIdHash`；Web SDK 按其接入说明使用。
          </td>
        </tr>
      </tbody>
    </table>

    <span id="tkauth-aoq-response-title" />

    以下响应中的接入点、端口和证书指纹均为示例值，请使用接口实际返回的值。

    <CodeGroup>
      ```json 建连时获取凭证（原生SDK）
      {
        "sid": "<session_id>",
        "aoqTokenForClient": "<token>",
        "clientRelayEndpoints": [
          {"endpoint": "192.0.2.1", "port": 8443, "route_index": 0}
        ],
        "clientRelayCertFingerprint": "sha256/<fingerprint>",
        "extraInfo": {"workspaceIdHash": "<workspace_id_hash>"}
      }
      ```

      ```json 提前获取凭证（原生SDK）
      {
        "sid": "<session_id>",
        "aoqTokenForClient": "<token>",
        "clientRelayEndpoints": [
          {"endpoint": "192.0.2.1", "port": 8443, "route_index": 0}
        ],
        "clientRelayCertFingerprint": "sha256/<fingerprint>",
        "sidExpiresInSecs": 600,
        "extraInfo": {"workspaceIdHash": "<workspace_id_hash>"}
      }
      ```

      ```json 提前获取凭证（Web SDK）
      {
        "sid": "<session_id>",
        "aoqTokenForClient": "<token>",
        "clientRelayEndpoints": [
          {
            "endpoint": "192.0.2.1",
            "port": 4443,
            "route_index": 0,
            "certHashes": [
              "7f83b1657ff1fc53b92dc18148a1d65dfc2d4b1fa3d677284addd200126d9069"
            ]
          }
        ],
        "sidExpiresInSecs": 600,
        "extraInfo": {
          "workspaceIdHash": "<workspace_id_hash>"
        }
      }
      ```
    </CodeGroup>

    Web SDK 请求未设置 `tokenExpiresInSecs` 时，也不返回 `sidExpiresInSecs`，其余字段结构不变。

    <span id="tkauth-aoq-sdk-title" />
  </Tab>
</Tabs>

## 开发资源 <span id="0a7555f0aasb3" /> <span id="最佳实践" /> <span id="教程与体验" />

### WebRTC 教程 <span id="conn-rtc-best-practices" />

- [通过WebRTC使用qwen3.8-omni-flash-realtime实现实时通话](/developer-guides/tutorials/realtime/webrtc-omni-realtime)
- 通过WebRTC使用多模态交互套件实现实时通话

### AOQ 教程与 Demo <span id="conn-aoq-best-practices" /> <span id="aoq-教程与-android-demo" />

- [通过AOQ使用qwen3.8-omni-flash-realtime实现实时通话](/developer-guides/tutorials/realtime/aoq-omni-realtime)
- [使用 AOQ 接入 qwen3.8-omni-flash-realtime 实现按键语音对话](/developer-guides/tutorials/realtime/aoq-omni-ptt)
- [使用 AOQ 接入 qwen-audio-3.1-asr-flash-streaming 实现语音输入法](/developer-guides/tutorials/realtime/aoq-asr-streaming)
- [使用 AOQ 接入 qwen3.8-livetranslate-flash-realtime 实现实时语音翻译](/developer-guides/tutorials/realtime/aoq-livetranslate)
- [使用 AOQ 接入 qwen-audio-3.1-tts-flash 实现语音合成](/developer-guides/tutorials/realtime/aoq-tts-realtime)
- [使用 AOQ 接入 fun-asr-realtime 实现实时语音识别](/developer-guides/tutorials/realtime/aoq-fun-asr-realtime)
- [使用 AOQ 接入 qwen-audio-3.1-realtime-plus 实现实时语音对话](/developer-guides/tutorials/realtime/aoq-audio-realtime)

<span id="conn-demo-title" />

<span id="体验-demo" />

使用 Android Demo 验证 AOQ 接入效果。扫描二维码下载 APK，安装后配置 API Key 和 `workspaceId`，即可体验 Demo 支持的部分模型。

<Image src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/images/6a4b3c2d1e0f92cd.png" alt="AOQ Android Demo 下载二维码" width={100} height={100} />
