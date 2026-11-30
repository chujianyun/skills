> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen-audio-3.1-tts-plus

> Qwen-Audio-3.1-TTS-Plus 是面向精品音色和内容创作的高质量、专业级语音合成大模型，支持多种语言和方言及流式语音合成。模型支持 free-style 指令遵循和细粒度标签控制，可灵活控制情绪、语气、角色、语速、音量等表达方式。在声音复刻场景中，模型对含噪声、混响的参考音频具有更强的鲁棒性，提升了音质、清晰度和整体表现力。Plus 版本侧重音质与高分辨率，适用于品牌标杆音色、有声内容创作、影视配音、角色演绎等对音质要求较高的专业场景。

## 推理服务供应商 <span id="h-490b2834e6" />

`qwen-audio-3.1-tts-plus`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-77230e94b5" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "30%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "30%" }} />

    <col style={{ width: "20%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        <strong>能力项</strong>
      </th>

      <th style={{ verticalAlign: "top" }}>
        <strong>支持情况</strong>
      </th>

      <th style={{ verticalAlign: "top" }}>
        <strong>能力项</strong>
      </th>

      <th style={{ verticalAlign: "top" }}>
        <strong>支持情况</strong>
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        输入模态
      </td>

      <td style={{ verticalAlign: "top" }}>
        **Text**
      </td>

      <td style={{ verticalAlign: "top" }}>
        输出模态
      </td>

      <td style={{ verticalAlign: "top" }}>
        **Audio**
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        模型体验
      </td>

      <td style={{ verticalAlign: "top" }}>
        不支持
      </td>

      <td style={{ verticalAlign: "top" }}>
        Function Calling
      </td>

      <td style={{ verticalAlign: "top" }}>
        不支持
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        结构化输出
      </td>

      <td style={{ verticalAlign: "top" }}>
        不支持
      </td>

      <td style={{ verticalAlign: "top" }}>
        联网搜索
      </td>

      <td style={{ verticalAlign: "top" }}>
        不支持
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        前缀续写
      </td>

      <td style={{ verticalAlign: "top" }}>
        不支持
      </td>

      <td style={{ verticalAlign: "top" }}>
        上下文缓存
      </td>

      <td style={{ verticalAlign: "top" }}>
        不支持
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        批量推理
      </td>

      <td style={{ verticalAlign: "top" }}>
        不支持
      </td>

      <td style={{ verticalAlign: "top" }}>
        模型调优
      </td>

      <td style={{ verticalAlign: "top" }}>
        不支持
      </td>
    </tr>
  </tbody>
</table>

## 上下文限制 <span id="h-01b911f555" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "35%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "35%" }} />

    <col style={{ width: "15%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        <strong>参数</strong>
      </th>

      <th style={{ verticalAlign: "top" }}>
        <strong>值</strong>
      </th>

      <th style={{ verticalAlign: "top" }}>
        <strong>参数</strong>
      </th>

      <th style={{ verticalAlign: "top" }}>
        <strong>值</strong>
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        最大输入长度
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        最大输出长度
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        上下文长度
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }} />

      <td style={{ verticalAlign: "top" }} />
    </tr>
  </tbody>
</table>

## 模型价格 <span id="h-2d8300ccf8" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "40%" }} />

    <col style={{ width: "25%" }} />

    <col style={{ width: "35%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        <strong>计费项</strong>
      </th>

      <th style={{ verticalAlign: "top" }}>
        <strong>价格（元）</strong>
      </th>

      <th style={{ verticalAlign: "top" }}>
        <strong>单位</strong>
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        语音合成
      </td>

      <td style={{ verticalAlign: "top" }}>
        1.4
      </td>

      <td style={{ verticalAlign: "top" }}>
        每万字符
      </td>
    </tr>
  </tbody>
</table>

## 限流 <span id="h-e5f4959165" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "65%" }} />

    <col style={{ width: "35%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        <strong>参数</strong>
      </th>

      <th style={{ verticalAlign: "top" }}>
        <strong>值</strong>
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        RPM（每分钟请求数）
      </td>

      <td style={{ verticalAlign: "top" }}>
        180
      </td>
    </tr>
  </tbody>
</table>

## 调用方式 <span id="invocation" />

- [客户端事件](/api-reference/speech-synthesis/qwen-audio-tts/client-events)
- [WebSocket 接入](/api-reference/speech-synthesis/qwen-audio-tts/websocket-api)
- [AOQ 接入](/api-reference/speech-synthesis/qwen-audio-tts/aoq-access)
- 非实时 HTTP API
- [Qwen-Audio-TTS音色列表](/developer-guides/speech/voice-list/qwen-audio-tts)
