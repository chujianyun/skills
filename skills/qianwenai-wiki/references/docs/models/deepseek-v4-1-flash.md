> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# deepseek-v4.1-flash

> DeepSeek-V4.1-Flash 是 DeepSeek 新架构系列中的轻量模型，采用 552B 总参数 MoE 架构。它采用 Causal Encoder-Decoder 非对称架构，输入激活 8B、输出激活 16B，并具备原生多模态视觉理解能力。KV Cache 压缩至上一代 HBM 的 1/4、SSD 的 1/8，降低长上下文与 Agent 任务成本。支持 1M 上下文与 384K 最大输出。

## 推理服务供应商

`deepseek-v4.1-flash`模型的推理服务供应商为千问AI平台。

## 模型能力

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>能力项</th><th style={{ verticalAlign: "top" }}>支持情况</th><th style={{ verticalAlign: "top" }}>能力项</th><th style={{ verticalAlign: "top" }}>支持情况</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>输入模态</p></td><td style={{ verticalAlign: "top" }}><p><strong>Text、Image</strong></p></td><td style={{ verticalAlign: "top" }}><p>输出模态</p></td><td style={{ verticalAlign: "top" }}><p><strong>Text</strong></p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>模型体验</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td><td style={{ verticalAlign: "top" }}><p>Function Calling</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>结构化输出</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td><td style={{ verticalAlign: "top" }}><p>联网搜索</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>前缀续写</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td><td style={{ verticalAlign: "top" }}><p>上下文缓存</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>批量推理</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td><td style={{ verticalAlign: "top" }}><p>模型调优</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td></tr></tbody></table>

## 上下文限制

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /><col style={{ width: "25.0%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>最大输入长度</p></td><td style={{ verticalAlign: "top" }}><p>1000000</p></td><td style={{ verticalAlign: "top" }}><p>最大输出长度</p></td><td style={{ verticalAlign: "top" }}><p>393216</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>上下文长度</p></td><td style={{ verticalAlign: "top" }}><p>1000000</p></td><td style={{ verticalAlign: "top" }}><p>最大输入长度（思考模式下）</p></td><td style={{ verticalAlign: "top" }}><p>1000000</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>最大输出长度（思考模式下）</p></td><td style={{ verticalAlign: "top" }}><p>393216</p></td><td style={{ verticalAlign: "top" }}><p>最大思维链长度</p></td><td style={{ verticalAlign: "top" }}><p>393216</p></td></tr></tbody></table>

## 模型价格

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

错峰时段为东八区 22:00 至次日 8:00，其余时段为忙时。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "33.33%" }} /><col style={{ width: "33.33%" }} /><col style={{ width: "33.34%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>计费项</th><th style={{ verticalAlign: "top" }}>价格（元）</th><th style={{ verticalAlign: "top" }}>单位</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>输入（闲时）</p></td><td style={{ verticalAlign: "top" }}><p>1</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（忙时）</p></td><td style={{ verticalAlign: "top" }}><p>2</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出（闲时）</p></td><td style={{ verticalAlign: "top" }}><p>4</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出（忙时）</p></td><td style={{ verticalAlign: "top" }}><p>8</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（缓存命中，闲时）</p></td><td style={{ verticalAlign: "top" }}><p>0.02</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（缓存命中，忙时）</p></td><td style={{ verticalAlign: "top" }}><p>0.04</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr></tbody></table>

## 限流

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "50.0%" }} /><col style={{ width: "50.0%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>RPM（每分钟请求数）</p></td><td style={{ verticalAlign: "top" }}><p>15000</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>TPM（每分钟tokens）</p></td><td style={{ verticalAlign: "top" }}><p>1,200,000</p></td></tr></tbody></table>

## 快照版本 <span id="deepseek-snapshot-versions" />

### `deepseek-v4.1-flash-1017` <span id="deepseek-v41-flash-1017" />

DeepSeek-V4.1-Flash-1017 是 V4.1-Flash 的后续迭代版本，通过基于自反馈的强化学习（RL）训练，在 Terminal-Bench 4.0、DeepSWE v1.1、ProgramBench 等多项基准上较上版显著提升，同时缩短任务运行时间与输出长度，在多个 Harness 下达到新的性能–费用帕累托最优。模型从零构建完整项目的能力进一步增强，可支持游戏开发、3D 建模等“许愿式”编程任务，延续上一版的 552B 总参数 MoE、原生多模态视觉理解、1M 上下文与 384K 最大输出。

#### 推理服务供应商

`deepseek-v4.1-flash-1017` 模型的推理服务供应商为千问AI平台。

#### 模型能力

| 能力项              | 支持情况       |
| ---------------- | ---------- |
| 输入模态             | Text、Image |
| 输出模态             | Text       |
| 模型体验             | 支持         |
| 思考模式             | 支持         |
| Function Calling | 支持         |
| 结构化输出            | 支持         |
| 上下文缓存            | 支持隐式缓存     |
| 联网搜索             | 支持         |
| 前缀续写             | 不支持        |
| 批量推理             | 不支持        |
| 模型调优             | 不支持        |
| Chat Completions | 支持         |
| Responses API    | 支持         |
| Anthropic API    | 支持         |

- Responses API 支持 `web_search`、`web_extractor` 和 `code_interpreter` 工具。
- Anthropic API 支持 `web_search` 和 `web_fetch` 工具。
- OpenAI Chat Completions 的 `tool_choice` 支持 `auto`、`none`、`required` 和指定函数。

#### 上下文限制

以下长度的单位均为 tokens。

| 参数            | 值       |
| ------------- | ------- |
| 最大输入长度        | 1000000 |
| 最大输出长度        | 393216  |
| 上下文长度         | 1000000 |
| 最大输入长度（思考模式下） | 1000000 |
| 最大输出长度（思考模式下） | 393216  |
| 最大思维链长度       | 393216  |

#### 模型价格

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

错峰时段（闲时）为 UTC+8 22:00 至次日 08:00，其余时段为忙时。

| 计费项         | 价格（元） | 单位        |
| ----------- | ----- | --------- |
| 输入（闲时）      | 1     | 每百万tokens |
| 输入（忙时）      | 2     | 每百万tokens |
| 输出（闲时）      | 4     | 每百万tokens |
| 输出（忙时）      | 8     | 每百万tokens |
| 输入（缓存命中，闲时） | 0.02  | 每百万tokens |
| 输入（缓存命中，忙时） | 0.04  | 每百万tokens |

#### 限流

| 参数             | 值       |
| -------------- | ------- |
| RPM（每分钟请求数）    | 15000   |
| TPM（每分钟tokens） | 1200000 |

#### 调用方式

调用快照版本时，将 `model` 参数设置为 `deepseek-v4.1-flash-1017`。支持以下三种调用方式：

- [Chat Completions](/api-reference/chat/dashscope)
- [Responses API](/api-reference/chat/openai-responses)
- [Anthropic API](/api-reference/chat/anthropic)
