> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen3.6-flash

> Qwen3.6原生视觉语言系列Flash模型，模型效果相较3.5-Flash显著提升。本模型重点提升agentic coding能力（在多项代码智能体基准上大幅超越前代）、数学推理和代码推理能力；视觉方面在空间智能能力上显著增强，物体定位与目标检测提升尤为突出。

## 推理服务供应商 <span id="h-490b2834e6" />

`qwen3.6-flash`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-72cc8550d6" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Image</strong> <strong>Text</strong> <strong>Video</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>支持</p></td><td><p>联网搜索</p></td><td><p>支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>支持</p></td><td><p>上下文缓存</p></td><td><p>支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-471cbd4e12" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>991808</p></td><td><p>最大输出长度</p></td><td><p>65536</p></td></tr><tr><td><p>上下文长度</p></td><td><p>1000000</p></td><td><p>最大输入长度（思考模式下）</p></td><td><p>983616</p></td></tr><tr><td><p>最大输出长度（思考模式下）</p></td><td><p>65536</p></td><td><p>最大思维链长度</p></td><td><p>131072</p></td></tr></tbody></table>

## 模型价格 <span id="h-0cbe673b8b" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<Accordion title="输入<=256k" defaultOpen>
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>1.2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>7.2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch File）</p></td><td><p>0.6</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch File）</p></td><td><p>3.6</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>1.5</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.12</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch Chat)</p></td><td><p>1.2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch Chat)</p></td><td><p>7.2</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="256k<输入<=1m">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>4.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>28.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch File）</p></td><td><p>2.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch File）</p></td><td><p>14.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>6</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.48</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch Chat)</p></td><td><p>4.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch Chat)</p></td><td><p>28.8</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

## 限流 <span id="h-c979892c83" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>30000</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>10,000,000</p></td></tr></tbody></table>

## 快照版本 <span id="h-a66829ad4e" />

### qwen3.6-flash-2026-04-16 <span id="h-e0eefdf8d0" />

Qwen3.6原生视觉语言系列Flash模型，模型效果相较3.5-Flash显著提升。本模型重点提升agentic coding能力（在多项代码智能体基准上大幅超越前代）、数学推理和代码推理能力；视觉方面在空间智能能力上显著增强，物体定位与目标检测提升尤为突出。该版本为2026年4月16日快照。

#### 推理服务供应商 <span id="h-980f7fe62f" />

`qwen3.6-flash-2026-04-16`模型的推理服务供应商为千问AI平台。

#### 模型能力 <span id="h-9b8c5ee865" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Image</strong> <strong>Text</strong> <strong>Video</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>支持</p></td><td><p>联网搜索</p></td><td><p>支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>支持</p></td></tr></tbody></table>

#### 上下文限制 <span id="h-f3f1650c78" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>991808</p></td><td><p>最大输出长度</p></td><td><p>65536</p></td></tr><tr><td><p>上下文长度</p></td><td><p>1000000</p></td><td><p>最大输入长度（思考模式下）</p></td><td><p>983616</p></td></tr><tr><td><p>最大输出长度（思考模式下）</p></td><td><p>65536</p></td><td><p>最大思维链长度</p></td><td><p>131072</p></td></tr></tbody></table>

#### 模型价格 <span id="h-4b65f28718" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<Accordion title="输入<=256k" defaultOpen>
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>1.2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>7.2</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="256k<输入<=1m">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>4.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>28.8</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

#### 限流 <span id="h-f29f99efe0" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>600</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>1,000,000</p></td></tr></tbody></table>
