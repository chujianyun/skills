> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen3.5-omni-plus

> Qwen3.5-Omni是Qwen全模态大模型，支持文本，图片，音频，音视频理解与交互。作为 Qwen3-Omni 的全面进化版本， 支持超过 10 小时的音频理解及超过 400 秒的 720P（1 FPS）音视频理解与对话，并进一步拓展语言范围，支持60+种语言音频输入，30+语言语音输出，并且具备强大的结构化音视频理解能力，广泛应用于文本创作、语音助手、多媒体分析等场景，提供自然流畅的多模态理解与交互体验。该模型版本功能等同于快照模型 qwen3.5-omni-plus-2026-03-15。

## 推理服务供应商 <span id="h-490b2834e6" />

`qwen3.5-omni-plus`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-55c4216db8" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "18%" }} /><col style={{ width: "32%" }} /><col style={{ width: "18%" }} /><col style={{ width: "32%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>能力项</th><th style={{ verticalAlign: "top" }}>支持情况</th><th style={{ verticalAlign: "top" }}>能力项</th><th style={{ verticalAlign: "top" }}>支持情况</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>输入模态</p></td><td style={{ verticalAlign: "top" }}><p><strong>Text</strong> <strong>Image</strong> <strong>Video</strong> <strong>Audio</strong></p></td><td style={{ verticalAlign: "top" }}><p>输出模态</p></td><td style={{ verticalAlign: "top" }}><p><strong>Text</strong> <strong>Audio</strong></p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>模型体验</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td><td style={{ verticalAlign: "top" }}><p>Function Calling</p></td><td style={{ verticalAlign: "top" }}><p>支持（Chat Completions，文本输出）</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>结构化输出</p></td><td style={{ verticalAlign: "top" }}><p>支持 JSON Object</p></td><td style={{ verticalAlign: "top" }}><p>联网搜索</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>前缀续写</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td><td style={{ verticalAlign: "top" }}><p>上下文缓存</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>批量推理</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td><td style={{ verticalAlign: "top" }}><p>模型调优</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-705e09ab60" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "30%" }} /><col style={{ width: "20%" }} /><col style={{ width: "30%" }} /><col style={{ width: "20%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>最大输入长度</p></td><td style={{ verticalAlign: "top" }}><p>196608</p></td><td style={{ verticalAlign: "top" }}><p>最大输出长度</p></td><td style={{ verticalAlign: "top" }}><p>65536</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>上下文长度</p></td><td style={{ verticalAlign: "top" }}><p>262144</p></td><td style={{ verticalAlign: "top" }} /><td style={{ verticalAlign: "top" }} /></tr></tbody></table>

## 模型价格 <span id="h-97a21b2060" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "48%" }} /><col style={{ width: "20%" }} /><col style={{ width: "32%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>计费项</th><th style={{ verticalAlign: "top" }}>价格（元）</th><th style={{ verticalAlign: "top" }}>单位</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>输入：音频</p></td><td style={{ verticalAlign: "top" }}><p>53</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出：文本+音频（输出的文本不计费）</p></td><td style={{ verticalAlign: "top" }}><p>213</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入：文本/图片/视频</p></td><td style={{ verticalAlign: "top" }}><p>7</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出：文本</p></td><td style={{ verticalAlign: "top" }}><p>40</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入：音频（Batch File）</p></td><td style={{ verticalAlign: "top" }}><p>26.5</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入：文本/图片/视频（Batch File）</p></td><td style={{ verticalAlign: "top" }}><p>3.5</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出：文本（Batch File）</p></td><td style={{ verticalAlign: "top" }}><p>20</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入：音频（Batch Chat）</p></td><td style={{ verticalAlign: "top" }}><p>53</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入：文本/图片/视频（Batch Chat）</p></td><td style={{ verticalAlign: "top" }}><p>7</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出：文本（Batch Chat）</p></td><td style={{ verticalAlign: "top" }}><p>40</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr></tbody></table>

## 限流 <span id="h-890880d1c0" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "65%" }} /><col style={{ width: "35%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>RPM（每分钟请求数）</p></td><td style={{ verticalAlign: "top" }}><p>60</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>TPM（每分钟tokens）</p></td><td style={{ verticalAlign: "top" }}><p>100,000</p></td></tr></tbody></table>

## 调用方式 <span id="invocation" />

- [接入指南](/developer-guides/speech/omni-models)
- [Chat Completions API 参考](/api-reference/chat/openai-chat)

## 快照版本 <span id="h-74f82ffb42" />

### qwen3.5-omni-plus-2026-03-15 <span id="h-cdbb07ee6a" />

Qwen3.5-Omni是Qwen全模态大模型，支持文本，图片，音频，音视频理解与交互。作为 Qwen3-Omni 的全面进化版本， 支持超过 10 小时的音频理解及超过 400 秒的 720P（1 FPS）音视频理解与对话，并进一步拓展语言范围，支持60+种语言音频输入，30+语言语音输出，并且具备强大的结构化音视频理解能力，广泛应用于文本创作、语音助手、多媒体分析等场景，提供自然流畅的多模态理解与交互体验。该版本为2026年3月15日快照。

#### 推理服务供应商 <span id="h-72ea67dd64" />

`qwen3.5-omni-plus-2026-03-15`模型的推理服务供应商为千问AI平台。

#### 模型能力 <span id="h-0c07d72ef9" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "18%" }} /><col style={{ width: "32%" }} /><col style={{ width: "18%" }} /><col style={{ width: "32%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>能力项</th><th style={{ verticalAlign: "top" }}>支持情况</th><th style={{ verticalAlign: "top" }}>能力项</th><th style={{ verticalAlign: "top" }}>支持情况</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>输入模态</p></td><td style={{ verticalAlign: "top" }}><p><strong>Text</strong> <strong>Image</strong> <strong>Video</strong> <strong>Audio</strong></p></td><td style={{ verticalAlign: "top" }}><p>输出模态</p></td><td style={{ verticalAlign: "top" }}><p><strong>Text</strong> <strong>Audio</strong></p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>模型体验</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td><td style={{ verticalAlign: "top" }}><p>Function Calling</p></td><td style={{ verticalAlign: "top" }}><p>支持（Chat Completions，文本输出）</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>结构化输出</p></td><td style={{ verticalAlign: "top" }}><p>支持 JSON Object</p></td><td style={{ verticalAlign: "top" }}><p>联网搜索</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>前缀续写</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td><td style={{ verticalAlign: "top" }}><p>上下文缓存</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>批量推理</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td><td style={{ verticalAlign: "top" }}><p>模型调优</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td></tr></tbody></table>

#### 上下文限制 <span id="h-89bc14ff64" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "30%" }} /><col style={{ width: "20%" }} /><col style={{ width: "30%" }} /><col style={{ width: "20%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>最大输入长度</p></td><td style={{ verticalAlign: "top" }}><p>196608</p></td><td style={{ verticalAlign: "top" }}><p>最大输出长度</p></td><td style={{ verticalAlign: "top" }}><p>65536</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>上下文长度</p></td><td style={{ verticalAlign: "top" }}><p>262144</p></td><td style={{ verticalAlign: "top" }} /><td style={{ verticalAlign: "top" }} /></tr></tbody></table>

#### 模型价格 <span id="h-62ce40f023" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "48%" }} /><col style={{ width: "20%" }} /><col style={{ width: "32%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>计费项</th><th style={{ verticalAlign: "top" }}>价格（元）</th><th style={{ verticalAlign: "top" }}>单位</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>输入：音频</p></td><td style={{ verticalAlign: "top" }}><p>53</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出：文本+音频（输出的文本不计费）</p></td><td style={{ verticalAlign: "top" }}><p>213</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入：文本/图片/视频</p></td><td style={{ verticalAlign: "top" }}><p>7</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出：文本</p></td><td style={{ verticalAlign: "top" }}><p>40</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr></tbody></table>

#### 限流 <span id="h-357bd2be4f" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "65%" }} /><col style={{ width: "35%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>RPM（每分钟请求数）</p></td><td style={{ verticalAlign: "top" }}><p>60</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>TPM（每分钟tokens）</p></td><td style={{ verticalAlign: "top" }}><p>100,000</p></td></tr></tbody></table>
