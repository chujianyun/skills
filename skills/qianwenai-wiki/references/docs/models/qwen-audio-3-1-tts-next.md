> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen-audio-3.1-tts-next

> qwen-audio-3.1-tts-next 是一款面向统一音频生成的 Audiogen 模型，不再局限于传统 TTS 的单一语音合成，而是能够围绕文本、时间戳和参考音频等输入，一次生成完整的音频内容，包括人声、音效、环境音等。模型支持多语种 TTS、单人说话、多人对话、Podcast 播客、影视剧声景、环境音与音效等任务。其核心亮点在于更自然的人声表达、稳定的音色保持、灵活的时间控制，以及高质量综合声景生成能力，适用于内容创作、短视频、播客、影视和游戏音频制作等场景。

## 推理服务供应商

本模型的推理服务由千问AI平台提供。

## 模型能力

<table autofit="true" tablewidth="100%" style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "18%" }} />

    <col style={{ width: "32%" }} />

    <col style={{ width: "18%" }} />

    <col style={{ width: "32%" }} />
  </colgroup>

  <thead><tr><th style={{ verticalAlign: "top" }}>能力项</th><th style={{ verticalAlign: "top" }}>支持情况</th><th style={{ verticalAlign: "top" }}>能力项</th><th style={{ verticalAlign: "top" }}>支持情况</th></tr></thead>

  <tbody>
    <tr><td style={{ verticalAlign: "top" }}>输入模态</td><td style={{ verticalAlign: "top" }}>文本、参考音频</td><td style={{ verticalAlign: "top" }}>输出模态</td><td style={{ verticalAlign: "top" }}>音频</td></tr>
    <tr><td style={{ verticalAlign: "top" }}>语种</td><td style={{ verticalAlign: "top" }}>中文、英文</td><td style={{ verticalAlign: "top" }}>输出方式</td><td style={{ verticalAlign: "top" }}>非流式</td></tr>
    <tr><td style={{ verticalAlign: "top" }}>输出格式</td><td style={{ verticalAlign: "top" }}>WAV、MP3、PCM</td><td style={{ verticalAlign: "top" }}>参考音频</td><td style={{ verticalAlign: "top" }}>URL 或 Base64</td></tr>
  </tbody>
</table>

## 上下文限制

<table autofit="true" tablewidth="100%" style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "30%" }} />

    <col style={{ width: "70%" }} />
  </colgroup>

  <thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead>

  <tbody>
    <tr><td style={{ verticalAlign: "top" }}>最大输入长度</td><td style={{ verticalAlign: "top" }}>-</td></tr>
    <tr><td style={{ verticalAlign: "top" }}>单次生成音频时长上限</td><td style={{ verticalAlign: "top" }}>播客：240 秒（4 分钟）；其他场景：120 秒</td></tr>
    <tr><td style={{ verticalAlign: "top" }}>参考音频数量</td><td style={{ verticalAlign: "top" }}>最多 3 条</td></tr>
    <tr><td style={{ verticalAlign: "top" }}>单条参考音频时长</td><td style={{ verticalAlign: "top" }}>最长 30 秒</td></tr>
    <tr><td style={{ verticalAlign: "top" }}>单条参考音频大小</td><td style={{ verticalAlign: "top" }}>不超过 10 MB</td></tr>
    <tr><td style={{ verticalAlign: "top" }}>参考音频格式</td><td style={{ verticalAlign: "top" }}>WAV、MP3、OGG Opus；不支持裸 PCM</td></tr>
  </tbody>
</table>

## 模型价格

本文仅展示模型调用原价，不包含限时优惠。活动信息请参见[千问AI平台控制台](https://www.qianwenai.com/models)。

| 计费项 | 单价（元/百万 Token） |
| --- | -------------- |
| 输入  | 6              |
| 输出  | 12             |

按输入和输出 Token 数分别计费。详情请参见模型调用计费。

## 限流

| 指标           | 数值  |
| ------------ | --- |
| 每分钟调用次数（RPM） | 180 |

## 调用方式

通过 HTTPS API 调用，返回完整音频文件。效果与提示词写法请参见[音频生成](/developer-guides/speech/audio-generation)，请求参数及示例请参见[音频生成 API参考](/api-reference/audio-generation)。
