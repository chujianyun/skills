> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# glm-5.2

> GLM-5.2是智谱AI推出的面向长程任务（Long Horizon Task）设计的旗舰模型，支持1M超长上下文。拥有强大逻辑推理、长文本理解与代码生成能力、兼顾性能与推理效率；在多任务基准中表现优异，适用于智能交互、企业应用、开发辅助等场景。

## 推理服务供应商 <span id="h-490b2834e6" />

`glm-5.2`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-72cc8550d6" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-471cbd4e12" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>1048576</p></td><td><p>最大输出长度</p></td><td><p>131072</p></td></tr><tr><td><p>上下文长度</p></td><td><p>1048576</p></td><td><p>最大输入长度（思考模式下）</p></td><td><p>1048576</p></td></tr><tr><td><p>最大输出长度（思考模式下）</p></td><td><p>131072</p></td><td><p>最大思维链长度</p></td><td><p>131072</p></td></tr></tbody></table>

## 模型价格 <span id="h-afc5fe9462" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>28</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>2</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

## 限流 <span id="h-058ddd3a0d" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>500</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>2,000,000</p></td></tr></tbody></table>
