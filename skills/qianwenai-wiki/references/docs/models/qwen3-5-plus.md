> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen3.5-plus

> Qwen3.5原生视觉语言系列Plus模型，基于混合架构设计，融合了线性注意力机制与稀疏混合专家模型，实现了更高的推理效率。在多项任务评测中，3.5系列在纯文本与多模态方面相较3系列均实现显著提升。该模型版本功能等同于快照模型 qwen3.5-plus-2026-02-15。

## 推理服务供应商 <span id="h-490b2834e6" />

`qwen3.5-plus`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-672edebe26" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong> <strong>Image</strong> <strong>Video</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>支持</p></td><td><p>联网搜索</p></td><td><p>支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>支持</p></td><td><p>上下文缓存</p></td><td><p>支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-8351149de8" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>991808</p></td><td><p>最大输出长度</p></td><td><p>65536</p></td></tr><tr><td><p>上下文长度</p></td><td><p>1000000</p></td><td><p>最大输入长度（思考模式下）</p></td><td><p>983616</p></td></tr><tr><td><p>最大输出长度（思考模式下）</p></td><td><p>65536</p></td><td><p>最大思维链长度</p></td><td><p>81920</p></td></tr></tbody></table>

## 模型价格 <span id="h-0d94f68588" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<Accordion title="输入<=128k" defaultOpen>
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>4.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch File）</p></td><td><p>0.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch File）</p></td><td><p>2.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>1</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.08</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch Chat)</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch Chat)</p></td><td><p>4.8</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="128k<输入<=256k">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>12</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch File）</p></td><td><p>1</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch File）</p></td><td><p>6</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>2.5</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch Chat)</p></td><td><p>2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch Chat)</p></td><td><p>12</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="256k<输入<=1m">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>24</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch File）</p></td><td><p>2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch File）</p></td><td><p>12</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>5</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch Chat)</p></td><td><p>4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch Chat)</p></td><td><p>24</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

## 限流 <span id="h-362abd5718" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>30000</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>5,000,000</p></td></tr></tbody></table>

## 快照版本 <span id="h-b06ff99f64" />

### qwen3.5-plus-2026-04-20 <span id="h-d432938bdd" />

Qwen3.5原生视觉语言系列Plus模型，相较于2月15日快照，本模型在Agentic coding能力上大幅提升；推理速度显著提升；知识、推理与长上下文能力保持较高水准，满足复杂Agent任务的需求，适合应用于编码智能体、生产工作流和高吞吐场景。该版本为2026年4月20日快照。

#### 推理服务供应商 <span id="h-e33369a7dd" />

`qwen3.5-plus-2026-04-20`模型的推理服务供应商为千问AI平台。

#### 模型能力 <span id="h-e8dce298bb" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Image</strong> <strong>Text</strong> <strong>Video</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>支持</p></td><td><p>联网搜索</p></td><td><p>支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>支持</p></td><td><p>上下文缓存</p></td><td><p>支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

#### 上下文限制 <span id="h-586fcaf64a" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>991808</p></td><td><p>最大输出长度</p></td><td><p>65536</p></td></tr><tr><td><p>上下文长度</p></td><td><p>1000000</p></td><td><p>最大输入长度（思考模式下）</p></td><td><p>983616</p></td></tr><tr><td><p>最大输出长度（思考模式下）</p></td><td><p>65536</p></td><td /><td /></tr></tbody></table>

#### 模型价格 <span id="h-944817908b" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<Accordion title="输入<=128k" defaultOpen>
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>4.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>1</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.08</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="128k<输入<=256k">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>12</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>2.5</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.2</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="256k<输入<=1m">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>24</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>5</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.4</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

#### 限流 <span id="h-a66d1d0f10" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>600</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>1,000,000</p></td></tr></tbody></table>

### qwen3.5-plus-2026-02-15 <span id="h-33e71cb72b" />

Qwen3.5原生视觉语言系列Plus模型，基于混合架构设计，融合了线性注意力机制与稀疏混合专家模型，实现了更高的推理效率。在多项任务评测中，3.5系列在纯文本与多模态方面相较3系列均实现显著提升。该版本为2026年2月15日快照。

#### 推理服务供应商 <span id="h-9c87e0d17d" />

`qwen3.5-plus-2026-02-15`模型的推理服务供应商为千问AI平台。

#### 模型能力 <span id="h-df0d423871" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong> <strong>Image</strong> <strong>Video</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>支持</p></td><td><p>联网搜索</p></td><td><p>支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

#### 上下文限制 <span id="h-9a71cf97fb" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>991808</p></td><td><p>最大输出长度</p></td><td><p>65536</p></td></tr><tr><td><p>上下文长度</p></td><td><p>1000000</p></td><td><p>最大输入长度（思考模式下）</p></td><td><p>983616</p></td></tr><tr><td><p>最大输出长度（思考模式下）</p></td><td><p>65536</p></td><td><p>最大思维链长度</p></td><td><p>81920</p></td></tr></tbody></table>

#### 模型价格 <span id="h-7bc0e3bfc9" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<Accordion title="输入<=128k" defaultOpen>
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>4.8</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="128k<输入<=256k">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>12</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="256k<输入<=1m">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>24</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

#### 限流 <span id="h-d1efd77252" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>600</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>1,000,000</p></td></tr></tbody></table>
