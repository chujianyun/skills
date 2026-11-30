> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen-plus

> Qwen3 系列 Plus 模型，融合思考模式和非思考模式，可在对话中切换模式。该模型版本功能等同于快照模型 qwen-plus-2025-12-01。

## 推理服务供应商 <span id="h-490b2834e6" />

`qwen-plus`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-672edebe26" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>支持</p></td><td><p>联网搜索</p></td><td><p>支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>支持</p></td><td><p>上下文缓存</p></td><td><p>支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-6f6c3d0fe7" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>997952</p></td><td><p>最大输出长度</p></td><td><p>32768</p></td></tr><tr><td><p>上下文长度</p></td><td><p>1000000</p></td><td><p>最大输入长度（思考模式下）</p></td><td><p>995904</p></td></tr><tr><td><p>最大输出长度（思考模式下）</p></td><td><p>32768</p></td><td><p>最大思维链长度</p></td><td><p>81920</p></td></tr></tbody></table>

## 模型价格 <span id="h-7911e96433" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<Accordion title="输入<=128k" defaultOpen>
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考）</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（思考）</p></td><td><p>8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>0.16</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考模式缓存命中）</p></td><td><p>0.16</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>思考模式输出（Batch File）</p></td><td><p>4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch File）</p></td><td><p>0.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch File）</p></td><td><p>1</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考模式 Batch File）</p></td><td><p>0.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>1</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.08</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建（思考）</p></td><td><p>1</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中（思考）</p></td><td><p>0.08</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch Chat)</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch Chat)</p></td><td><p>2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考模式 Batch Chat)</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（思考模式 Batch Chat)</p></td><td><p>8</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="128k<输入<=256k">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>2.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>20</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考）</p></td><td><p>2.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（思考）</p></td><td><p>24</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>0.48</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考模式缓存命中）</p></td><td><p>0.48</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>思考模式输出（Batch File）</p></td><td><p>12</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch File）</p></td><td><p>1.2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch File）</p></td><td><p>10</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考模式 Batch File）</p></td><td><p>1.2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>3</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.24</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建（思考）</p></td><td><p>3</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中（思考）</p></td><td><p>0.24</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch Chat)</p></td><td><p>2.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch Chat)</p></td><td><p>20</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考模式 Batch Chat)</p></td><td><p>2.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（思考模式 Batch Chat)</p></td><td><p>24</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="256k<输入<=1m">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>4.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>48</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考）</p></td><td><p>4.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（思考）</p></td><td><p>64</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>0.96</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考模式缓存命中）</p></td><td><p>0.96</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>思考模式输出（Batch File）</p></td><td><p>32</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch File）</p></td><td><p>2.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch File）</p></td><td><p>24</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考模式 Batch File）</p></td><td><p>2.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>6</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.48</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建（思考）</p></td><td><p>6</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中（思考）</p></td><td><p>0.48</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch Chat)</p></td><td><p>4.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch Chat)</p></td><td><p>48</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考模式 Batch Chat)</p></td><td><p>4.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（思考模式 Batch Chat)</p></td><td><p>64</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

## 限流 <span id="h-48dc2c4376" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>30000</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>5,000,000</p></td></tr></tbody></table>

## 动态更新 <span id="h-4feb2de58f" />

### qwen-plus-latest <span id="h-511a51709b" />

千问系列能力均衡的模型，推理效果和速度介于千问-Max和千问-Turbo之间，适合中等复杂任务。本模型是动态更新版本，模型更新不会提前通知。

#### 推理服务供应商 <span id="h-5bc1df8c0f" />

`qwen-plus-latest`模型的推理服务供应商为千问AI平台。

#### 模型能力 <span id="h-67f7dc63fa" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>支持</p></td><td><p>联网搜索</p></td><td><p>支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

#### 上下文限制 <span id="h-bb64c69c5a" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>995904</p></td><td><p>最大输出长度</p></td><td><p>32768</p></td></tr><tr><td><p>上下文长度</p></td><td><p>1000000</p></td><td /><td /></tr></tbody></table>

#### 模型价格 <span id="h-9d02d73de2" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<Accordion title="输入<=128k" defaultOpen>
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考）</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（思考）</p></td><td><p>8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>思考模式输出（Batch File）</p></td><td><p>4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch File）</p></td><td><p>0.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch File）</p></td><td><p>1</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考模式 Batch File）</p></td><td><p>0.4</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="128k<输入<=256k">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>2.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>20</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考）</p></td><td><p>2.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（思考）</p></td><td><p>24</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>思考模式输出（Batch File）</p></td><td><p>12</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch File）</p></td><td><p>1.2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch File）</p></td><td><p>10</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考模式 Batch File）</p></td><td><p>1.2</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="256k<输入<=1m">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>4.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>48</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考）</p></td><td><p>4.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（思考）</p></td><td><p>64</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>思考模式输出（Batch File）</p></td><td><p>32</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch File）</p></td><td><p>2.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch File）</p></td><td><p>24</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考模式 Batch File）</p></td><td><p>2.4</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

#### 限流 <span id="h-8e54bb1c11" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>15000</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>1,200,000</p></td></tr></tbody></table>

## 快照版本 <span id="h-0fdc1f6470" />

### qwen-plus-2025-12-01 <span id="h-54c7dc9318" />

本版本为2025年12月1日快照，相较7月28日快照在推理能力上有提升；智能体能力、多轮工具调用能力进一步增强；主观创作类任务表现更优。支持1M上下文长度，按照上下文长度进行阶梯计费。

#### 推理服务供应商 <span id="h-e0a174eec4" />

`qwen-plus-2025-12-01`模型的推理服务供应商为千问AI平台。

#### 模型能力 <span id="h-6e3778c1dc" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>支持</p></td><td><p>联网搜索</p></td><td><p>支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

#### 上下文限制 <span id="h-cccf47b5d0" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>997952</p></td><td><p>最大输出长度</p></td><td><p>32768</p></td></tr><tr><td><p>上下文长度</p></td><td><p>1000000</p></td><td><p>最大输入长度（思考模式下）</p></td><td><p>995904</p></td></tr><tr><td><p>最大输出长度（思考模式下）</p></td><td><p>32768</p></td><td /><td /></tr></tbody></table>

#### 模型价格 <span id="h-307eb910e7" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<Accordion title="输入<=128k" defaultOpen>
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考）</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（思考）</p></td><td><p>8</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="128k<输入<=256k">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>2.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>20</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考）</p></td><td><p>2.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（思考）</p></td><td><p>24</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

<Accordion title="256k<输入<=1m">
  <table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>4.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>48</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考）</p></td><td><p>4.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（思考）</p></td><td><p>64</p></td><td><p>每百万tokens</p></td></tr></tbody></table>
</Accordion>

#### 限流 <span id="h-287ae06f70" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>120</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>1,000,000</p></td></tr></tbody></table>

### qwen-plus-2025-07-14 <span id="h-dceb044e06" />

Qwen3系列Plus模型，实现思考模式和非思考模式的有效融合，可在对话中切换模式。此版本为2025年7月14日快照模型，相较上个版本在非thinking模式下中英文能力均有大幅提升，工具调用能力专项增强。

#### 推理服务供应商 <span id="h-412e8ed676" />

`qwen-plus-2025-07-14`模型的推理服务供应商为千问AI平台。

#### 模型能力 <span id="h-76893f70f8" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>支持</p></td><td><p>联网搜索</p></td><td><p>支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

#### 上下文限制 <span id="h-c0d08db90f" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>98304</p></td><td><p>最大输出长度</p></td><td><p>16384</p></td></tr><tr><td><p>上下文长度</p></td><td><p>131072</p></td><td /><td /></tr></tbody></table>

#### 模型价格 <span id="h-a1ed96bb21" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考）</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（思考）</p></td><td><p>8</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

#### 限流 <span id="h-580f178945" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>60</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>100,000</p></td></tr></tbody></table>

### qwen-plus-2025-04-28 <span id="h-e05601763f" />

Qwen3系列Plus模型，实现思考模式和非思考模式的有效融合，可在对话中切换模式。此版本为2025年4月28日快照模型。

#### 推理服务供应商 <span id="h-6d21aa1e31" />

`qwen-plus-2025-04-28`模型的推理服务供应商为千问AI平台。

#### 模型能力 <span id="h-0246a1cb44" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

#### 上下文限制 <span id="h-e241f101ff" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>98304</p></td><td><p>最大输出长度</p></td><td><p>16384</p></td></tr><tr><td><p>上下文长度</p></td><td><p>131072</p></td><td /><td /></tr></tbody></table>

#### 模型价格 <span id="h-77a1d2bf95" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（思考）</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（思考）</p></td><td><p>8</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

#### 限流 <span id="h-d2c14febd6" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>60</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>1,000,000</p></td></tr></tbody></table>

### qwen-plus-2025-01-25 <span id="h-444c3fbea3" />

千问系列能力均衡的模型，推理效果和速度介于千问-Max和千问-Turbo之间，适合中等复杂任务。相对于通义千问-Plus-2025-0112版本，整体中英文能力都有综合能力升级，中英文code能力、逻辑能力、多语言能力显著提升，回复风格面向人类偏好进行大幅调整，尤其是数学、逻辑推理、知识问答等客观类query，模型回复详实程度和格式清晰度明显改善，创作类专项、json格式遵循专项、角色扮演专项能力均定向提升，预计维护至下一个快照上线前一个月。

#### 推理服务供应商 <span id="h-37c396f88c" />

`qwen-plus-2025-01-25`模型的推理服务供应商为千问AI平台。

#### 模型能力 <span id="h-6c87878691" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

#### 上下文限制 <span id="h-002162061d" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>129024</p></td><td><p>最大输出长度</p></td><td><p>8192</p></td></tr><tr><td><p>上下文长度</p></td><td><p>131072</p></td><td /><td /></tr></tbody></table>

#### 模型价格 <span id="h-e8bf5c9c6a" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>2</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

#### 限流 <span id="h-229318581c" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>60</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>150,000</p></td></tr></tbody></table>
