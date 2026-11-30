> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen-audio-3.0-realtime-flash

> 千问实时语音对话大模型3.0 是面向实时双工语音交互的大模型，兼顾模型能力与双工对话节奏，在保持流畅、自然的实时交互体验的同时提供语音推理能力；通过并行推理和全向流式等工程优化降低端到端响应时延。极速版侧重响应速度。

## 推理服务供应商 <span id="h-490b2834e6" />

`qwen-audio-3.0-realtime-flash`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-77230e94b5" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Audio</strong> <strong>Text</strong></p></td><td><p>输出模态</p></td><td><p><strong>Audio</strong> <strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>不支持</p></td><td><p>联网搜索</p></td><td><p>支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-cc185df703" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>57344</p></td><td><p>最大输出长度</p></td><td><p>8192</p></td></tr><tr><td><p>上下文长度</p></td><td><p>65535</p></td><td><p>最大输入长度（思考模式下）</p></td><td><p>16384</p></td></tr><tr><td><p>最大输出长度（思考模式下）</p></td><td><p>8192</p></td><td><p>最大思维链长度</p></td><td><p>1024</p></td></tr></tbody></table>

## 模型价格 <span id="h-148cd5886a" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入：音频</p></td><td><p>6</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入：文本</p></td><td><p>1.5</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出：文本</p></td><td><p>4.5</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出：文本+音频（输出的文本不计费）</p></td><td><p>12</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

## 限流 <span id="h-61cfd6863b" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>60</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>100,000</p></td></tr></tbody></table>

## 调用方式 <span id="invocation" />

- [接入指南](/developer-guides/speech/qwen-audio-realtime)
- [API 参考](/api-reference/qwen-audio-realtime/directory)
