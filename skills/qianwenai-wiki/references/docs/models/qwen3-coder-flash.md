> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen3-coder-flash

> 基于Qwen3的代码生成模型，继承Qwen3-Coder-Plus的coding agent能力，支持多轮工具交互，重点优化仓库级别理解能力并增加工具调用稳定性。该模型版本功能等同于快照模型 qwen3-coder-flash-2025-07-28。

## 推理服务供应商 <span id="h-490b2834e6" />

`qwen3-coder-flash`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-672edebe26" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>不支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-e78a1dd045" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>997952</p></td><td><p>最大输出长度</p></td><td><p>65536</p></td></tr><tr><td><p>上下文长度</p></td><td><p>1000000</p></td><td /><td /></tr></tbody></table>

## 模型价格 <span id="h-0b90f85baf" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<Accordion title="输入<=32k" defaultOpen>
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>1</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>0.2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>1.25</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.1</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="32k<输入<=128k">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>1.5</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>6</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>0.3</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>1.875</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.15</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="128k<输入<=256k">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>2.5</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>10</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>0.5</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>3.125</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.25</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="256k<输入<=1m">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>5</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>25</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>1</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>6.25</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.5</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

## 限流 <span id="h-02d3d64c86" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>5000</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>5,000,000</p></td></tr></tbody></table>

## 快照版本 <span id="h-9d1b200c77" />

### qwen3-coder-flash-2025-07-28 <span id="h-5fd2149c0a" />

基于Qwen3的代码生成模型，继承Qwen3-Coder-Plus的coding agent能力，支持多轮工具交互，重点优化仓库级别理解能力并增加工具调用稳定性。本版本为2025年7月28日快照。

#### 推理服务供应商 <span id="h-03a3346782" />

`qwen3-coder-flash-2025-07-28`模型的推理服务供应商为千问AI平台。

#### 模型能力 <span id="h-fc8614198e" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>不支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

#### 上下文限制 <span id="h-b2fa6f9337" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>997952</p></td><td><p>最大输出长度</p></td><td><p>65536</p></td></tr><tr><td><p>上下文长度</p></td><td><p>1000000</p></td><td /><td /></tr></tbody></table>

#### 模型价格 <span id="h-835b353431" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<Accordion title="输入<=32k" defaultOpen>
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>1</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>4</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="32k<输入<=128k">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>1.5</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>6</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="128k<输入<=256k">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>2.5</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>10</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="256k<输入<=1m">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>5</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>25</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

#### 限流 <span id="h-1e14548e07" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>60</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>1,000,000</p></td></tr></tbody></table>
