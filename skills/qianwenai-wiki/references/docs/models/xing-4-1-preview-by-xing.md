> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Xing/Xing4.1-Preview

> Xing/Xing4.1-Preview 是由星辰大模型提供推理服务的 Preview 档大模型，让大模型从“会回答”升级为“会做事”的任务执行者。总参数 285B，单次激活 17B，基于全国产昇腾算力生态训练，面向政企知识库、文档处理与数据分析等复杂任务场景深度优化。原生支持 1M 超长上下文，可高效处理长程 Agent 任务，支持多步骤规划、工具调用与复杂推理链路执行。仅支持文本输入。

## 推理服务供应商 <span id="xing-41-preview-provider" />

`Xing/Xing4.1-Preview` 模型的推理服务供应商为星辰大模型。

## 模型能力 <span id="xing-41-preview-capabilities" />

| 能力项   | 支持情况     | 能力项              | 支持情况     |
| ----- | -------- | ---------------- | -------- |
| 输入模态  | **Text** | 输出模态             | **Text** |
| 模型体验  | 不支持      | Function Calling | 支持       |
| 结构化输出 | 支持       | 联网搜索             | 不支持      |
| 前缀续写  | 不支持      | 上下文缓存            | 支持       |
| 批量推理  | 不支持      | 模型调优             | 不支持      |

## 上下文限制 <span id="xing-41-preview-context" />

| 参数            | 值       | 参数            | 值      |
| ------------- | ------: | ------------- | -----: |
| 最大输入长度        | 917504  | 最大输出长度        | 131072 |
| 上下文长度         | 1048576 | 最大输入长度（思考模式下） | 917504 |
| 最大输出长度（思考模式下） | 131072  | 最大思维链长度       | 131072 |

## 模型价格 <span id="xing-41-preview-pricing" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

| 计费项      | 价格（元） | 单位        |
| -------- | ----: | --------- |
| 输入       | 1.5   | 每百万 Token |
| 输出       | 6     | 每百万 Token |
| 输入（缓存命中） | 0.03  | 每百万 Token |

## 限流 <span id="xing-41-preview-rate-limits" />

| 参数             | 值         |
| -------------- | --------: |
| RPM（每分钟请求数）    | 300       |
| TPM（每分钟 Token） | 1,000,000 |

## 调用方式 <span id="xing-41-preview-call" />

使用 OpenAI 兼容接口调用模型，具体方法请参见Xing-星辰大模型。
