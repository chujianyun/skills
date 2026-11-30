> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen-audio-3.1-asr-flash-message

> Qwen-Audio-3.1-ASR-Flash-Message 是面向语音消息、输入法和企业业务场景优化的生成式语音识别模型，支持中文、英文及多语言识别，重点优化印尼语、日语、泰语、菲律宾语、越南语、韩语和马来语。模型支持流式上屏、P0/P1 热词、文本归一化、结合前文转写和业务上下文识别，以及可开关的原生润色，并增强了多人声、背景对话、远场及环境噪声下的识别稳定性。支持自动识别或指定目标语种，中文方言可输出方言原文或转换为普通话文本。

## 推理服务供应商 <span id="h-490b2834e6" />

`qwen-audio-3.1-asr-flash-message`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-77230e94b5" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "30%" }} /><col style={{ width: "20%" }} /><col style={{ width: "30%" }} /><col style={{ width: "20%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>能力项</th><th style={{ verticalAlign: "top" }}>支持情况</th><th style={{ verticalAlign: "top" }}>能力项</th><th style={{ verticalAlign: "top" }}>支持情况</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}>输入模态</td><td style={{ verticalAlign: "top" }}><strong>Audio</strong></td><td style={{ verticalAlign: "top" }}>输出模态</td><td style={{ verticalAlign: "top" }}><strong>Text</strong></td></tr><tr><td style={{ verticalAlign: "top" }}>模型体验</td><td style={{ verticalAlign: "top" }}>不支持</td><td style={{ verticalAlign: "top" }}>Function Calling</td><td style={{ verticalAlign: "top" }}>不支持</td></tr><tr><td style={{ verticalAlign: "top" }}>结构化输出</td><td style={{ verticalAlign: "top" }}>支持</td><td style={{ verticalAlign: "top" }}>联网搜索</td><td style={{ verticalAlign: "top" }}>不支持</td></tr><tr><td style={{ verticalAlign: "top" }}>前缀续写</td><td style={{ verticalAlign: "top" }}>不支持</td><td style={{ verticalAlign: "top" }}>上下文缓存</td><td style={{ verticalAlign: "top" }}>不支持</td></tr><tr><td style={{ verticalAlign: "top" }}>批量推理</td><td style={{ verticalAlign: "top" }}>不支持</td><td style={{ verticalAlign: "top" }}>模型调优</td><td style={{ verticalAlign: "top" }}>不支持</td></tr></tbody></table>

## 上下文限制 <span id="h-01b911f555" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "30%" }} /><col style={{ width: "20%" }} /><col style={{ width: "30%" }} /><col style={{ width: "20%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}>最大输入长度</td><td style={{ verticalAlign: "top" }}>-</td><td style={{ verticalAlign: "top" }}>最大输出长度</td><td style={{ verticalAlign: "top" }}>-</td></tr><tr><td style={{ verticalAlign: "top" }}>上下文长度</td><td style={{ verticalAlign: "top" }}>-</td><td style={{ verticalAlign: "top" }} /><td style={{ verticalAlign: "top" }} /></tr></tbody></table>

## 模型价格 <span id="h-2d8300ccf8" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "45%" }} /><col style={{ width: "30%" }} /><col style={{ width: "25%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>计费项</th><th style={{ verticalAlign: "top" }}>价格（元）</th><th style={{ verticalAlign: "top" }}>单位</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}>输入</td><td style={{ verticalAlign: "top" }}>6</td><td style={{ verticalAlign: "top" }}>每百万Token</td></tr><tr><td style={{ verticalAlign: "top" }}>输出</td><td style={{ verticalAlign: "top" }}>4.5</td><td style={{ verticalAlign: "top" }}>每百万Token</td></tr></tbody></table>

## 限流 <span id="h-e5f4959165" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "65%" }} /><col style={{ width: "35%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}>RPM（每分钟请求数）</td><td style={{ verticalAlign: "top" }}>1200</td></tr></tbody></table>

## 调用方式

- [客户端事件](/api-reference/speech-recognition/qwen-asr-message/client-events)
- [WebSocket 接入](/api-reference/speech-recognition/qwen-asr-message/websocket-api)
- [AOQ 接入](/api-reference/speech-recognition/qwen-asr-message/aoq-access)
