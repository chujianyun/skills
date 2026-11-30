> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen-vl-ocr

> 千问VL-OCR（qwen-vl-ocr），即基于Qwen-VL训练的OCR识别大模型。通过统一模型的方式聚合多种图文识别、解析、处理类任务，提供强大的图文识别能力。该模型版本功能等同于快照模型 qwen-vl-ocr-2025-11-20。

## 推理服务供应商 <span id="h-490b2834e6" />

`qwen-vl-ocr`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-672edebe26" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong> <strong>Image</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>不支持</p></td><td><p>Function Calling</p></td><td><p>不支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>不支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-e78a1dd045" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>30000</p></td><td><p>最大输出长度</p></td><td><p>8192</p></td></tr><tr><td><p>上下文长度</p></td><td><p>38192</p></td><td /><td /></tr></tbody></table>

## 模型价格 <span id="h-89fea0a550" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>0.3</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>0.5</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch File）</p></td><td><p>0.15</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch File）</p></td><td><p>0.25</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

## 限流 <span id="h-fe972d30e8" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>600</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>6,000,000</p></td></tr></tbody></table>

## 快照版本 <span id="h-76db2ec20d" />

### qwen-vl-ocr-2025-11-20 <span id="h-2daf660282" />

本模型为2025年11月20日的快照版本，基于Qwen-VL3架构全面升级，在文档解析，文字定位能力全面升级，端到端时延，幻觉大幅降低。

#### 推理服务供应商 <span id="h-33dfd9b6f2" />

`qwen-vl-ocr-2025-11-20`模型的推理服务供应商为千问AI平台。

#### 模型能力 <span id="h-7981d4f8c9" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong> <strong>Image</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>不支持</p></td><td><p>Function Calling</p></td><td><p>不支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>不支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

#### 上下文限制 <span id="h-396930f676" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>30000</p></td><td><p>最大输出长度</p></td><td><p>8192</p></td></tr><tr><td><p>上下文长度</p></td><td><p>38192</p></td><td /><td /></tr></tbody></table>

#### 模型价格 <span id="h-bf6fea249a" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>0.3</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>0.5</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

#### 限流 <span id="h-434279312f" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>6000</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>30,000,000</p></td></tr></tbody></table>
