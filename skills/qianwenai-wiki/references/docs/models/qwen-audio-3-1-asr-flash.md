> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen-audio-3.1-asr-flash

> Qwen-Audio-3.1-ASR-Flash是一款支持短语音高效识别的大模型，面向高质量、多语种及文化内容转写场景。模型支持多语种与多地区中文方言识别，同时针对中文古诗词的韵律、节奏与文言表达进行优化。具备上下文增强、标点预测与文本规范化能力。同时该版本支持多种方言 ASR/AST 可控输出。原生转写润色能力及工业级多人对话分角色转写能力。

## 推理服务供应商 <span id="h-490b2834e6" />

`qwen-audio-3.1-asr-flash`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-77230e94b5" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "30%" }} /><col style={{ width: "20%" }} /><col style={{ width: "30%" }} /><col style={{ width: "20%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>能力项</th><th style={{ verticalAlign: "top" }}>支持情况</th><th style={{ verticalAlign: "top" }}>能力项</th><th style={{ verticalAlign: "top" }}>支持情况</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}>输入模态</td><td style={{ verticalAlign: "top" }}><strong>Audio</strong></td><td style={{ verticalAlign: "top" }}>输出模态</td><td style={{ verticalAlign: "top" }}><strong>Text</strong></td></tr><tr><td style={{ verticalAlign: "top" }}>模型体验</td><td style={{ verticalAlign: "top" }}>不支持</td><td style={{ verticalAlign: "top" }}>Function Calling</td><td style={{ verticalAlign: "top" }}>不支持</td></tr><tr><td style={{ verticalAlign: "top" }}>结构化输出</td><td style={{ verticalAlign: "top" }}>不支持</td><td style={{ verticalAlign: "top" }}>联网搜索</td><td style={{ verticalAlign: "top" }}>不支持</td></tr><tr><td style={{ verticalAlign: "top" }}>前缀续写</td><td style={{ verticalAlign: "top" }}>不支持</td><td style={{ verticalAlign: "top" }}>上下文缓存</td><td style={{ verticalAlign: "top" }}>不支持</td></tr><tr><td style={{ verticalAlign: "top" }}>批量推理</td><td style={{ verticalAlign: "top" }}>不支持</td><td style={{ verticalAlign: "top" }}>模型调优</td><td style={{ verticalAlign: "top" }}>不支持</td></tr></tbody></table>

## 上下文限制 <span id="h-01b911f555" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "30%" }} /><col style={{ width: "20%" }} /><col style={{ width: "30%" }} /><col style={{ width: "20%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}>最大输入长度</td><td style={{ verticalAlign: "top" }}>-</td><td style={{ verticalAlign: "top" }}>最大输出长度</td><td style={{ verticalAlign: "top" }}>-</td></tr><tr><td style={{ verticalAlign: "top" }}>上下文长度</td><td style={{ verticalAlign: "top" }}>-</td><td style={{ verticalAlign: "top" }} /><td style={{ verticalAlign: "top" }} /></tr></tbody></table>

## 模型价格 <span id="h-2d8300ccf8" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "45%" }} /><col style={{ width: "30%" }} /><col style={{ width: "25%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>计费项</th><th style={{ verticalAlign: "top" }}>价格（元）</th><th style={{ verticalAlign: "top" }}>单位</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}>输入</td><td style={{ verticalAlign: "top" }}>0.8</td><td style={{ verticalAlign: "top" }}>每百万 Token</td></tr><tr><td style={{ verticalAlign: "top" }}>输出</td><td style={{ verticalAlign: "top" }}>2.7</td><td style={{ verticalAlign: "top" }}>每百万 Token</td></tr></tbody></table>

## 限流 <span id="h-e5f4959165" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "65%" }} /><col style={{ width: "35%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}>RPM（每分钟请求数）</td><td style={{ verticalAlign: "top" }}>600</td></tr></tbody></table>

## 调用方式

- [HTTP API](/api-reference/speech-recognition/qwen-audio-asr/http-api)
