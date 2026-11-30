> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen3.7-flash

> Qwen3.7原生视觉语言系列Flash模型，相较3.6-Flash全面提升多模态理解与Agent执行能力。重点强化多模态基础能力、万物识别能力更强，真实世界感知与空间智能进一步提升，Search Agent、CI Agent等多模态Agent场景能力显著升级、端到端任务执行更稳定，多模态Coding能力优化、vibe coding 体验更加流畅。

## 推理服务供应商 <span id="h-490b2834e6" />

`qwen3.7-flash`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-72cc8550d6" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Image</strong> <strong>Text</strong> <strong>Video</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>支持</p></td><td><p>联网搜索</p></td><td><p>支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>支持</p></td><td><p>上下文缓存</p></td><td><p>支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-471cbd4e12" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>991808</p></td><td><p>最大输出长度</p></td><td><p>131072</p></td></tr><tr><td><p>上下文长度</p></td><td><p>1000000</p></td><td><p>最大输入长度（思考模式下）</p></td><td><p>983616</p></td></tr><tr><td><p>最大输出长度（思考模式下）</p></td><td><p>131072</p></td><td><p>最大思维链长度</p></td><td><p>131072</p></td></tr></tbody></table>

## 模型价格 <span id="h-d94250c33c" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<Accordion title="输入<=32k" defaultOpen>
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>0.2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>0.04</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch File）</p></td><td><p>0.1</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch File）</p></td><td><p>0.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>0.25</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.02</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch Chat)</p></td><td><p>0.2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch Chat)</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="32k<输入<=256k">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>0.6</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>2.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>0.12</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch File）</p></td><td><p>0.3</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch File）</p></td><td><p>1.2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>0.75</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.06</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch Chat)</p></td><td><p>0.6</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch Chat)</p></td><td><p>2.4</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="256k<输入<=1m">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>1.2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>4.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>0.24</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch File）</p></td><td><p>0.6</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch File）</p></td><td><p>2.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>1.5</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.12</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch Chat)</p></td><td><p>1.2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch Chat)</p></td><td><p>4.8</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

## 限流 <span id="h-18c919485a" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>30000</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>5,000,000</p></td></tr></tbody></table>

## 快照版本 <span id="h-20a2b3f87b" />

### qwen3.7-flash-2026-07-15 <span id="h-ee779b40f6" />

Qwen3.7原生视觉语言系列Flash模型，相较3.6-Flash全面提升多模态理解与Agent执行能力。重点强化多模态基础能力、万物识别能力更强，真实世界感知与空间智能进一步提升，Search Agent、CI Agent等多模态Agent场景能力显著升级、端到端任务执行更稳定，多模态Coding能力优化、vibe coding 体验更加流畅。该版本为2026年7月15日快照。

#### 推理服务供应商 <span id="h-2448577d17" />

`qwen3.7-flash-2026-07-15`模型的推理服务供应商为千问AI平台。

#### 模型能力 <span id="h-8c38c1cba8" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Image</strong> <strong>Text</strong> <strong>Video</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>支持</p></td><td><p>联网搜索</p></td><td><p>支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>支持</p></td><td><p>上下文缓存</p></td><td><p>支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

#### 上下文限制 <span id="h-45c6dfc830" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>991808</p></td><td><p>最大输出长度</p></td><td><p>131072</p></td></tr><tr><td><p>上下文长度</p></td><td><p>1000000</p></td><td><p>最大输入长度（思考模式下）</p></td><td><p>983616</p></td></tr><tr><td><p>最大输出长度（思考模式下）</p></td><td><p>131072</p></td><td><p>最大思维链长度</p></td><td><p>131072</p></td></tr></tbody></table>

#### 模型价格 <span id="h-c570663302" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<Accordion title="输入<=32k" defaultOpen>
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>0.2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>0.04</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>0.25</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.02</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="32k<输入<=256k">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>0.6</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>2.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>0.12</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>0.75</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.06</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="256k<输入<=1m">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>1.2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>4.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>0.24</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>1.5</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.12</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

#### 限流 <span id="h-0b72ff0715" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>30000</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>5,000,000</p></td></tr></tbody></table>
