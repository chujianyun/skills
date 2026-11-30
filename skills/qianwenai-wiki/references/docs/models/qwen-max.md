> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen-max

> 千问2.5系列千亿级别超大规模语言模型，支持中文、英文等不同语言输入。随着模型的升级，qwen-max将滚动更新升级。如果希望使用固定版本，请使用历史快照版本。该模型版本功能等同于快照模型 qwen-max-2025-01-25。

## 推理服务供应商 <span id="h-490b2834e6" />

`qwen-max`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-55c4216db8" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>支持</p></td><td><p>联网搜索</p></td><td><p>支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>支持</p></td><td><p>上下文缓存</p></td><td><p>支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-705e09ab60" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>30720</p></td><td><p>最大输出长度</p></td><td><p>8192</p></td></tr><tr><td><p>上下文长度</p></td><td><p>32768</p></td><td /><td /></tr></tbody></table>

## 模型价格 <span id="h-7dbb48a77e" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>2.4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>9.6</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>0.48</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（Batch File）</p></td><td><p>1.2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出（Batch File）</p></td><td><p>4.8</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

## 限流 <span id="h-861a902ef6" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>1200</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>1,000,000</p></td></tr></tbody></table>
