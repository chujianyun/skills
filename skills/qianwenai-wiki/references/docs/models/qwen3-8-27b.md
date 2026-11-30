> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen3.8-27b

> Qwen3.8系列27B原生视觉语言Dense模型，模型效果相较3.6-27B重点提升了文本和视觉模态下的编程和办公场景能力，能更可靠地端到端完成复杂任务，输出值得信赖的成果。

## 推理服务供应商 <span id="h-3827b00010" /> <span id="sec-3827b0000f" />

`qwen3.8-27b`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-3827b00013" /> <span id="sec-3827b00012" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /></colgroup><thead><tr><th><p>能力项</p></th><th><p>支持情况</p></th><th><p>能力项</p></th><th><p>支持情况</p></th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Image</strong> <strong>Text</strong> <strong>Video</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>支持</p></td><td><p>联网搜索</p></td><td><p>支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>支持</p></td><td><p>上下文缓存</p></td><td><p>支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-3827b00051" /> <span id="sec-3827b00050" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /></colgroup><thead><tr><th><p>参数</p></th><th><p>值</p></th><th><p>参数</p></th><th><p>值</p></th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>991808</p></td><td><p>最大输出长度</p></td><td><p>131072</p></td></tr><tr><td><p>最大输入长度（思考模式下）</p></td><td><p>983616</p></td><td><p>最大输出长度（思考模式下）</p></td><td><p>131072</p></td></tr><tr><td><p>上下文长度</p></td><td><p>1000000</p></td><td><p>最大思维链长度</p></td><td><p>262144</p></td></tr></tbody></table>

> 在不同的API输入参数组合下，模型支持的长度可能会有变化。

## 模型价格 <span id="h-3827b00077" /> <span id="sec-3827b00076" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "33.333333%" }} /><col style={{ width: "33.333333%" }} /><col style={{ width: "33.333333%" }} /></colgroup><thead><tr><th><p>计费项</p></th><th><p>价格（元）</p></th><th><p>单位</p></th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>3</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>12</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>0.6</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>3.75</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.3</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

## 限流 <span id="h-3827b00133" /> <span id="sec-3827b00132" />

本模型采用动态限流机制，TPM 限流值按千问AI平台月消费额度分档，RPM 限额较高、正常使用不会触发限流。各档位数值请参见[动态限流](/developer-guides/administration/dynamic-rate-limits)。
