> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen3.8-livetranslate-flash-realtime

> Qwen3.8-LiveTranslate-Flash-Realtime 是多语言实时音视频同传模型，支持音频和图像输入、文本和音频输出，可识别 60 种源语言，并支持 29 种语言的语音输出。

## 推理服务供应商

`qwen3.8-livetranslate-flash-realtime`模型的推理服务供应商为千问AI平台。

## 模型能力

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /></colgroup><thead><tr><th><strong>能力项</strong></th><th><strong>支持情况</strong></th><th><strong>能力项</strong></th><th><strong>支持情况</strong></th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Audio, Image</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text, Audio</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>不支持</p></td><td><p>Function Calling</p></td><td><p>不支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>不支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /></colgroup><thead><tr><th><strong>参数</strong></th><th><strong>值</strong></th><th><strong>参数</strong></th><th><strong>值</strong></th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>49152</p></td><td><p>最大输出长度</p></td><td><p>4096</p></td></tr><tr><td><p>上下文长度</p></td><td><p>53248</p></td><td><p /></td><td><p /></td></tr></tbody></table>

## 模型价格 <span id="pricing" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "40%" }} /><col style={{ width: "30%" }} /><col style={{ width: "30%" }} /></colgroup><thead><tr><th><strong>计费项</strong></th><th><strong>价格（元）</strong></th><th><strong>单位</strong></th></tr></thead><tbody><tr><td><p>音频输入</p></td><td><p>40</p></td><td><p>每百万 Token</p></td></tr><tr><td><p>图片输入</p></td><td><p>3.3</p></td><td><p>每百万 Token</p></td></tr><tr><td><p>文本输出</p></td><td><p>100</p></td><td><p>每百万 Token</p></td></tr><tr><td><p>音频输出</p></td><td><p>160</p></td><td><p>每百万 Token</p></td></tr></tbody></table>

## 限流

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "50%" }} /><col style={{ width: "50%" }} /></colgroup><thead><tr><th><strong>参数</strong></th><th><strong>值</strong></th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>10</p></td></tr><tr><td><p>TPM（每分钟 Token 数）</p></td><td><p>100,000</p></td></tr></tbody></table>

## 调用方式

通过 Realtime API 的 AOQ、WebRTC 或 WebSocket 协议调用，模型 ID 为 `qwen3.8-livetranslate-flash-realtime`。协议选型和接入方式参见 [实时音视频翻译 API 参考](/api-reference/speech-translation/livetranslate-realtime/directory)，WebSocket 连接地址和示例参见[实时翻译使用指南](/developer-guides/speech/realtime-translation)。

本模型使用 `session.output_modalities` 配置输出模态。流式译文使用 `response.text.delta` 或 `response.audio_transcript.delta` 事件返回。参数和事件与 `qwen3.5-livetranslate-flash-realtime` 存在差异，详见[客户端事件](/api-reference/speech-translation/livetranslate-realtime/client-events)和[服务端事件](/api-reference/speech-translation/livetranslate-realtime/server-events)。
