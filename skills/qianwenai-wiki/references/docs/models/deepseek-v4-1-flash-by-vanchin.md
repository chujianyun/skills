> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# vanchin/deepseek-v4.1-flash

> DeepSeek-V4.1-Flash 是 DeepSeek 全新模型结构系列中尺寸最小的模型，具备原生多模态视觉理解能力。全新模型结构的设计初衷是：能力上限更高、推理速度更快、吞吐更大，并可扩展到更大参数模型。

## 推理服务供应商

`vanchin/deepseek-v4.1-flash`模型的推理服务供应商为快手万擎。

## 模型能力

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /></colgroup><thead><tr><th><p>能力项</p></th><th><p>支持情况</p></th><th><p>能力项</p></th><th><p>支持情况</p></th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text、Image</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>不支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /></colgroup><thead><tr><th><p>参数</p></th><th><p>值</p></th><th><p>参数</p></th><th><p>值</p></th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>1048576</p></td><td><p>最大输出长度</p></td><td><p>393216</p></td></tr><tr><td><p>上下文长度</p></td><td><p>1048576</p></td><td><p>最大输入长度（思考模式下）</p></td><td><p>1048576</p></td></tr><tr><td><p>最大输出长度（思考模式下）</p></td><td><p>393216</p></td><td /><td /></tr></tbody></table>

## 模型价格

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "33.333333%" }} /><col style={{ width: "33.333333%" }} /><col style={{ width: "33.333333%" }} /></colgroup><thead><tr><th><p>计费项</p></th><th><p>价格（元）</p></th><th><p>单位</p></th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>0.04</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

## 限流

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "50%" }} /><col style={{ width: "50%" }} /></colgroup><thead><tr><th><p>参数</p></th><th><p>值</p></th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>30</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>600,000</p></td></tr></tbody></table>

## 快照版本

### `vanchin/deepseek-v4.1-flash-1017`

DeepSeek-V4.1-Flash-1017 是 vanchin/deepseek-v4.1-flash 的日期快照版本，具备原生多模态视觉理解能力，支持 1M 上下文与 384K 最大输出。

#### 推理服务供应商

`vanchin/deepseek-v4.1-flash-1017` 模型的推理服务供应商为快手万擎。

#### 模型能力

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "25.00%" }} /><col style={{ width: "25.00%" }} /><col style={{ width: "25.00%" }} /><col style={{ width: "25.00%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>能力项</th><th style={{ verticalAlign: "top" }}>支持情况</th><th style={{ verticalAlign: "top" }}>能力项</th><th style={{ verticalAlign: "top" }}>支持情况</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>输入模态</p></td><td style={{ verticalAlign: "top" }}><p><strong>Text</strong> <strong>Image</strong></p></td><td style={{ verticalAlign: "top" }}><p>输出模态</p></td><td style={{ verticalAlign: "top" }}><p><strong>Text</strong></p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>模型体验</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td><td style={{ verticalAlign: "top" }}><p>Function Calling</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>结构化输出</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td><td style={{ verticalAlign: "top" }}><p>联网搜索</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>前缀续写</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td><td style={{ verticalAlign: "top" }}><p>上下文缓存</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>批量推理</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td><td style={{ verticalAlign: "top" }}><p>模型调优</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td></tr></tbody></table>

#### 上下文限制

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "25.00%" }} /><col style={{ width: "25.00%" }} /><col style={{ width: "25.00%" }} /><col style={{ width: "25.00%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>最大输入长度</p></td><td style={{ verticalAlign: "top" }}><p>1048576</p></td><td style={{ verticalAlign: "top" }}><p>最大输出长度</p></td><td style={{ verticalAlign: "top" }}><p>393216</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>上下文长度</p></td><td style={{ verticalAlign: "top" }}><p>1048576</p></td><td style={{ verticalAlign: "top" }}><p>最大输入长度（思考模式下）</p></td><td style={{ verticalAlign: "top" }}><p>1048576</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>最大输出长度（思考模式下）</p></td><td style={{ verticalAlign: "top" }}><p>393216</p></td><td style={{ verticalAlign: "top" }}><p /></td><td style={{ verticalAlign: "top" }}><p /></td></tr></tbody></table>

#### 模型价格

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "48.00%" }} /><col style={{ width: "20.00%" }} /><col style={{ width: "32.00%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>计费项</th><th style={{ verticalAlign: "top" }}>价格（元）</th><th style={{ verticalAlign: "top" }}>单位</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>输入</p></td><td style={{ verticalAlign: "top" }}><p>2</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出</p></td><td style={{ verticalAlign: "top" }}><p>8</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（缓存命中）</p></td><td style={{ verticalAlign: "top" }}><p>0.04</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr></tbody></table>

#### 限流

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "60.00%" }} /><col style={{ width: "40.00%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>RPM（每分钟请求数）</p></td><td style={{ verticalAlign: "top" }}><p>60</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>TPM（每分钟tokens）</p></td><td style={{ verticalAlign: "top" }}><p>1,000,000</p></td></tr></tbody></table>
