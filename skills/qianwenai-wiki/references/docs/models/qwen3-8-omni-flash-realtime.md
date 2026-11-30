> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen3.8-omni-flash-realtime

> 面向实时音视频交互，支持文本与音频输出、多通道音频和工具调用。

## 推理服务供应商

`qwen3.8-omni-flash-realtime` 模型的推理服务供应商为千问AI平台。

## 模型能力

| 能力项              | 支持情况                                                               | 能力项  | 支持情况                                                                                              |
| ---------------- | ------------------------------------------------------------------ | ---- | ------------------------------------------------------------------------------------------------- |
| 输入模态             | 文本、流式音频、视频（连续图像帧）                                                  | 输出模态 | 文本、音频                                                                                             |
| Function Calling | 支持[自定义工具调用](/developer-guides/tool-calling/function-calling)       | MCP  | 支持远程 MCP 工具，详见[MCP 交互流程](/api-reference/real-time-multimodal/interaction-process#qwen38-mcp-flow) |
| 多通道音频            | WebSocket 接入支持 1、2、4 声道；多通道使用 16 kHz PCM                           | 视频聚合 | 通过 `session.video.input.representation_compact` 配置，默认为 `none`，可设为 `normal`                        |
| 音色               | 默认 `Tina`，音色参数与试听见[音色列表](/developer-guides/speech/omni-voice-list) |      |                                                                                                   |

支持 WebSocket、WebRTC 和 AOQ 接入，调用示例和 SDK 配置见[实时调用指南](/api-reference/realtime-api/overview)。

通过 WebSocket 接入时，必须使用绑定业务空间的 WebSocket 地址，配置方法见[建立连接](/api-reference/realtime-api/overview)。

## 上下文限制

| 参数              | 值                | 参数           | 值                 |
| --------------- | ---------------- | ------------ | ----------------- |
| 全部输入 Token 总数上限 | 196608           | 音频历史         | 最多 100 轮，累计 600 秒 |
| 视频历史            | 最多 50 轮，累计 240 秒 | 最大输出 Token 数 | 65536             |

超过历史轮次或媒体累计时长上限时，自动丢弃更早的历史信息。媒体累计时长不是整个会话的持续时间。

## 模型价格

输出语音时，`qwen3.8-omni-flash-realtime` 的音频及对应文本分别按音频输出和文本输出单价计费；Qwen3.5-Omni-Realtime 系列仅对音频计费，对应文本不计费。

免费额度：100 万 Token。有效期为自开通千问AI平台、模型发布或申请通过之日起 90 天内（以较晚者为准），详见[免费额度](/resources/free-quota)。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "48%" }} /><col style={{ width: "20%" }} /><col style={{ width: "32%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>计费项</th><th style={{ verticalAlign: "top" }}>价格（元）</th><th style={{ verticalAlign: "top" }}>单位</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>输入：音频</p></td><td style={{ verticalAlign: "top" }}><p>6</p></td><td style={{ verticalAlign: "top" }}><p>每百万 Token</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出：音频</p></td><td style={{ verticalAlign: "top" }}><p>12</p></td><td style={{ verticalAlign: "top" }}><p>每百万 Token</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入：文本/图片/视频</p></td><td style={{ verticalAlign: "top" }}><p>1.5</p></td><td style={{ verticalAlign: "top" }}><p>每百万 Token</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出：文本</p></td><td style={{ verticalAlign: "top" }}><p>4.5</p></td><td style={{ verticalAlign: "top" }}><p>每百万 Token</p></td></tr></tbody></table>

## 限流

限流为 60 RPM、2,000,000 TPM。模型调用的限流说明请参见[限流](/developer-guides/administration/rate-limits)。

## 调用方式 <span id="invocation" />

- [接入指南](/api-reference/realtime-api/overview)
- [API 参考](/api-reference/real-time-multimodal/directory)
