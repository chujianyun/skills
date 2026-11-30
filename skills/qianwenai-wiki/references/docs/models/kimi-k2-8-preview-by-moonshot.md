> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# kimi/kimi-k2.8-preview

> Kimi-K2.8-Preview 是 Kimi 的预览模型，综合性能接近 K3，思考效率更高，支持 thinking effort 档位调节和 1M 超长上下文。

## 推理服务供应商

`kimi/kimi-k2.8-preview` 模型的推理服务供应商为月之暗面。

## 模型能力

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "25.00%" }} /><col style={{ width: "25.00%" }} /><col style={{ width: "25.00%" }} /><col style={{ width: "25.00%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>能力项</th><th style={{ verticalAlign: "top" }}>支持情况</th><th style={{ verticalAlign: "top" }}>能力项</th><th style={{ verticalAlign: "top" }}>支持情况</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>输入模态</p></td><td style={{ verticalAlign: "top" }}><p><strong>Text</strong> <strong>Image</strong> <strong>Video</strong></p></td><td style={{ verticalAlign: "top" }}><p>输出模态</p></td><td style={{ verticalAlign: "top" }}><p><strong>Text</strong></p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>模型体验</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td><td style={{ verticalAlign: "top" }}><p>Function Calling</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>结构化输出</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td><td style={{ verticalAlign: "top" }}><p>联网搜索</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>前缀续写</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td><td style={{ verticalAlign: "top" }}><p>上下文缓存</p></td><td style={{ verticalAlign: "top" }}><p>支持</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>批量推理</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td><td style={{ verticalAlign: "top" }}><p>模型调优</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td></tr></tbody></table>

## 上下文限制

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "25.00%" }} /><col style={{ width: "25.00%" }} /><col style={{ width: "25.00%" }} /><col style={{ width: "25.00%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>最大输入长度</p></td><td style={{ verticalAlign: "top" }}><p>1048576</p></td><td style={{ verticalAlign: "top" }}><p>最大输出长度</p></td><td style={{ verticalAlign: "top" }}><p>1048576</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>上下文长度</p></td><td style={{ verticalAlign: "top" }}><p>1048576</p></td><td style={{ verticalAlign: "top" }}><p>最大输入长度（思考模式下）</p></td><td style={{ verticalAlign: "top" }}><p>1048576</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>最大输出长度（思考模式下）</p></td><td style={{ verticalAlign: "top" }}><p>1048576</p></td><td style={{ verticalAlign: "top" }}><p>最大思维链长度</p></td><td style={{ verticalAlign: "top" }}><p>1048576</p></td></tr></tbody></table>

## 模型价格

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "48.00%" }} /><col style={{ width: "20.00%" }} /><col style={{ width: "32.00%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>计费项</th><th style={{ verticalAlign: "top" }}>价格（元）</th><th style={{ verticalAlign: "top" }}>单位</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>输入</p></td><td style={{ verticalAlign: "top" }}><p>6.5</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输出</p></td><td style={{ verticalAlign: "top" }}><p>27</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>输入（缓存命中）</p></td><td style={{ verticalAlign: "top" }}><p>1.7</p></td><td style={{ verticalAlign: "top" }}><p>每百万tokens</p></td></tr></tbody></table>

## 限流

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "60.00%" }} /><col style={{ width: "40.00%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>RPM（每分钟请求数）</p></td><td style={{ verticalAlign: "top" }}><p>500</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>TPM（每分钟tokens）</p></td><td style={{ verticalAlign: "top" }}><p>3,000,000</p></td></tr></tbody></table>
