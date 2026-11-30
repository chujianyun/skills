> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# deepseek-v4-flash-0731

> DeepSeek-V4-Flash-0731 是高效轻量化的 MoE 模型，总参数 284B、激活参数 13B，原生支持 1M 超长上下文。模型推理速度快、延迟低，适合日常对话、内容创作、基础 RAG 和批量文案处理等场景。

## 推理服务供应商

`deepseek-v4-flash-0731` 模型的推理服务供应商为千问AI平台。

## 模型能力

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "25.00%" }} /><col style={{ width: "25.00%" }} /><col style={{ width: "25.00%" }} /><col style={{ width: "25.00%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>能力项</th><th style={{ verticalAlign: "top" }}>支持情况</th><th style={{ verticalAlign: "top" }}>能力项</th><th style={{ verticalAlign: "top" }}>支持情况</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>输入模态</p></td><td style={{ verticalAlign: "top" }}><p><strong>Text</strong></p></td><td style={{ verticalAlign: "top" }}><p>输出模态</p></td><td style={{ verticalAlign: "top" }}><p><strong>Text</strong></p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>模型体验</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td><td style={{ verticalAlign: "top" }}><p>Function Calling</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>结构化输出</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td><td style={{ verticalAlign: "top" }}><p>联网搜索</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>前缀续写</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td><td style={{ verticalAlign: "top" }}><p>上下文缓存</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>批量推理</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td><td style={{ verticalAlign: "top" }}><p>模型调优</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td></tr></tbody></table>

## 上下文限制

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "25.00%" }} /><col style={{ width: "25.00%" }} /><col style={{ width: "25.00%" }} /><col style={{ width: "25.00%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>最大输入长度</p></td><td style={{ verticalAlign: "top" }}><p>1000000</p></td><td style={{ verticalAlign: "top" }}><p>最大输出长度</p></td><td style={{ verticalAlign: "top" }}><p>393216</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>上下文长度</p></td><td style={{ verticalAlign: "top" }}><p>1000000</p></td><td style={{ verticalAlign: "top" }}><p /></td><td style={{ verticalAlign: "top" }}><p /></td></tr></tbody></table>

## 模型价格

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

错峰时段为东八区 22:00 至次日 8:00，其余时段为忙时。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "48.00%" }} /><col style={{ width: "20.00%" }} /><col style={{ width: "32.00%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>计费项</th><th style={{ verticalAlign: "top" }}>价格（元）</th><th style={{ verticalAlign: "top" }}>单位</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>输入（闲时）</p></td><td style={{ verticalAlign: "top" }}><p>1.5</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（忙时）</p></td><td style={{ verticalAlign: "top" }}><p>3</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出（闲时）</p></td><td style={{ verticalAlign: "top" }}><p>4.5</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出（忙时）</p></td><td style={{ verticalAlign: "top" }}><p>9</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（缓存命中，闲时）</p></td><td style={{ verticalAlign: "top" }}><p>0.15</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（缓存命中，忙时）</p></td><td style={{ verticalAlign: "top" }}><p>0.3</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr></tbody></table>

## 限流

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "60.00%" }} /><col style={{ width: "40.00%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>RPM（每分钟请求数）</p></td><td style={{ verticalAlign: "top" }}><p>15,000</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>TPM（每分钟tokens）</p></td><td style={{ verticalAlign: "top" }}><p>1,200,000</p></td></tr></tbody></table>
