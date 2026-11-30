> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen3.8-omni-flash

> 面向音视频理解和内容分析，支持文本、图片、音频、视频输入及文本输出。

## 推理服务供应商

`qwen3.8-omni-flash` 模型的推理服务供应商为千问AI平台。

## 模型能力

| 能力项              | 支持情况                                                                             | 能力项   | 支持情况                                                                                                                     |
| ---------------- | -------------------------------------------------------------------------------- | ----- | ------------------------------------------------------------------------------------------------------------------------ |
| 输入模态             | 文本、图片、音频、视频                                                                      | 输出模态  | 文本                                                                                                                       |
| Function Calling | 支持[自定义工具调用](/developer-guides/tool-calling/function-calling)                     | 深度思考  | 默认开启，支持调节思考强度，详见[深度思考](/developer-guides/text-generation/thinking)                                                       |
| 联网搜索             | 支持[联网搜索](/developer-guides/tool-calling/web-search)；Responses 内置工具为 `web_search` | 上下文缓存 | 支持自动生效的[隐式缓存](/developer-guides/run-and-scale/context-cache)及[Responses Session缓存](/api-reference/chat/openai-responses) |
| 音频输入语种           | 113 种语言和方言，与 Qwen3.5-Omni 一致，完整列表见[模型选型](/developer-guides/speech/omni-models)   | 多通道音频 | 支持空间音频输入；Chat Completions 通过 `use_multichannel` 开启                                                                       |

通过 Chat Completions 或 Responses 调用，示例见[非实时调用指南](/developer-guides/speech/omni-models)。

## 上下文限制

| 参数           | 值            | 参数            | 值            |
| ------------ | ------------ | ------------- | ------------ |
| 上下文长度        | 1M Token     | 最大输入长度（非思考模式） | 991808 Token |
| 最大输入长度（思考模式） | 983616 Token | 最大输出长度        | 131072 Token |

## 模型价格

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>2.7</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>0.1</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

## 限流

模型调用的限流说明请参见[限流](/developer-guides/administration/rate-limits)。

## 调用方式 <span id="invocation" />

- [接入指南](/developer-guides/speech/omni-models)
- [Chat Completions API 参考](/api-reference/chat/openai-chat)
- [Responses API 参考](/api-reference/chat/openai-responses)
