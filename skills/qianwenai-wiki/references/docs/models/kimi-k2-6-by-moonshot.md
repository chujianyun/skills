> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# kimi/kimi-k2.6

> Kimi K2.6 是 Kimi 模型，Kimi K2.6 的通用 Agent、代码、视觉理解等综合能力得到全面提升，其中在博士级难度的完整版人类最后的考试（Humanity’s Last Exam）、在考察模型真实软件工程能力的 SWE-Bench Pro、评估 Agent 深度检索能力的 DeepSearchQA 等基准测试中均取得成绩，同时支持文本、图片与视频输入，思考与非思考模式，对话与 Agent 任务。

## 推理服务供应商 <span id="h-490b2834e6" />

`kimi/kimi-k2.6`模型的推理服务供应商为月之暗面。

## 模型能力 <span id="h-77230e94b5" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong> <strong>Image</strong> <strong>Video</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>不支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>支持</p></td><td><p>上下文缓存</p></td><td><p>支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-cc185df703" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>262144</p></td><td><p>最大输出长度</p></td><td><p>262144</p></td></tr><tr><td><p>上下文长度</p></td><td><p>262144</p></td><td><p>最大输入长度（思考模式下）</p></td><td><p>262144</p></td></tr><tr><td><p>最大输出长度（思考模式下）</p></td><td><p>262144</p></td><td><p>最大思维链长度</p></td><td><p>262144</p></td></tr></tbody></table>

## 模型价格 <span id="h-7aec4423b2" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>6.5</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>27</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>1.1</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

## 限流 <span id="h-62b6a8fa5d" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>500</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>3,000,000</p></td></tr></tbody></table>
