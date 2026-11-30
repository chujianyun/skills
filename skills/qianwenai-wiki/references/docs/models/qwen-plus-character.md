> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen-plus-character

> 千问系列角色扮演模型，本模型是动态更新版本，模型更新会提前通知，适合拟人化的角色扮演，同时优化了限定人设指令遵循、话题推进、倾听共情等能力，支持个性化角色的深度还原。

## 推理服务供应商 <span id="h-490b2834e6" />

`qwen-plus-character`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-72cc8550d6" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>不支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>支持</p></td><td><p>联网搜索</p></td><td><p>支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-067eac693f" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>32768</p></td><td><p>最大输出长度</p></td><td><p>4096</p></td></tr><tr><td><p>上下文长度</p></td><td><p>32768</p></td><td /><td /></tr></tbody></table>

## 模型价格 <span id="h-1e4c6f3791" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>0.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入（缓存命中）</p></td><td><p>0.16</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存创建</p></td><td><p>1</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>显式缓存命中</p></td><td><p>0.08</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

## 限流 <span id="h-8ed0f4e053" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>120</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>500,000</p></td></tr></tbody></table>
