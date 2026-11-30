> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# glm-5

> GLM-5 是面向 Coding 与 Agent 场景的大模型，基于 744B 基座、异步强化学习与稀疏注意力构建，支持复杂系统工程与长程任务。

## 推理服务供应商 <span id="h-490b2834e6" />

`glm-5`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-77230e94b5" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>不支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-cc185df703" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>169984</p></td><td><p>最大输出长度</p></td><td><p>16384</p></td></tr><tr><td><p>上下文长度</p></td><td><p>202752</p></td><td><p>最大输入长度（思考模式下）</p></td><td><p>169984</p></td></tr><tr><td><p>最大输出长度（思考模式下）</p></td><td><p>16384</p></td><td><p>最大思维链长度</p></td><td><p>32768</p></td></tr></tbody></table>

## 模型价格 <span id="h-d98c750a4f" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<Accordion title="输入<=32k" defaultOpen>
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>18</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="32k<输入<=200k">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>6</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>22</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>1.2</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

## 限流 <span id="h-71631f7e08" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>500</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>1,000,000</p></td></tr></tbody></table>
