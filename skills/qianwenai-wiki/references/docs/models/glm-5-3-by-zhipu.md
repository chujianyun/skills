> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# ZHIPU/GLM-5.3

> 智谱原厂直供的开源模型 GLM-5.3，支持 1M 上下文，适用于长程任务。

## 推理服务供应商 <span id="h-490b2834e6" /> <span id="sec-35f7bba0a9" />

`ZHIPU/GLM-5.3`模型的推理服务供应商为智谱AI。

## 模型能力 <span id="h-77230e94b5" /> <span id="sec-2dde495cfe" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /></colgroup><thead><tr><th><p>能力项</p></th><th><p>支持情况</p></th><th><p>能力项</p></th><th><p>支持情况</p></th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>不支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>支持</p></td><td><p>上下文缓存</p></td><td><p>支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-cc185df703" /> <span id="sec-0a3e974525" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /></colgroup><thead><tr><th><p>参数</p></th><th><p>值</p></th><th><p>参数</p></th><th><p>值</p></th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>1048576</p></td><td><p>最大输出长度</p></td><td><p>131072</p></td></tr><tr><td><p>上下文长度</p></td><td><p>1048576</p></td><td><p>最大输入长度（思考模式下）</p></td><td><p>1048576</p></td></tr><tr><td><p>最大输出长度（思考模式下）</p></td><td><p>131072</p></td><td><p>最大思维链长度</p></td><td><p>131072</p></td></tr></tbody></table>

## 模型价格 <span id="h-7aec4423b2" /> <span id="sec-d9c7a08017" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "33.333333%" }} /><col style={{ width: "33.333333%" }} /><col style={{ width: "33.333333%" }} /></colgroup><thead><tr><th><p>计费项</p></th><th><p>价格（元）</p></th><th><p>单位</p></th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>28</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>2</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

## 限流 <span id="h-62b6a8fa5d" /> <span id="sec-2dced89fd0" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "50%" }} /><col style={{ width: "50%" }} /></colgroup><thead><tr><th><p>参数</p></th><th><p>值</p></th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>200</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>3,000,000</p></td></tr></tbody></table>
