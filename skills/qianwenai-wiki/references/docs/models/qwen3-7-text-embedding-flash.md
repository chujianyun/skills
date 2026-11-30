> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen3.7-text-embedding-flash

> 基于Qwen3.7训练的轻量级多语言文本向量模型，面向成本和吞吐敏感场景。相较text-embedding-v4，在多语言覆盖（100→201种）、长文本处理（32K→128K）和Sparse Embedding等能力上大幅升级；在语义、跨语言及代码检索评测上整体效果基本持平，其中AIRBench-zh提升约3%。支持256、512、768、1024维用户自定义向量维度，默认1024维。

## 推理服务供应商 <span id="h-490b2834e6" />

`qwen3.7-text-embedding-flash`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-55c4216db8" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>不支持</p></td><td><p>Function Calling</p></td><td><p>不支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>不支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-b5329ad381" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>131072</p></td><td><p>最大输出长度</p></td><td><p>—</p></td></tr><tr><td><p>上下文长度</p></td><td><p>131072</p></td><td /><td /></tr></tbody></table>

## 模型价格 <span id="h-39c82d5b9c" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>文本输入</p></td><td><p>0.125</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

## 限流 <span id="h-f5b3234974" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>24000</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>1,000,000</p></td></tr></tbody></table>
