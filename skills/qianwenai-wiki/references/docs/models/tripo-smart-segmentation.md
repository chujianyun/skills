> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Tripo/Tripo-SmartSegmentation

> Tripo智能分割支持图片或者模型的输入，提供端到端的模型分割能力；适用于需要按照语义控制进行更精准分割的场景，例如指定拆分特定部件、控制分割范围或调整分割精度。推荐在需要更高可控性的工作流中使用。

## 推理服务供应商 <span id="h-490b2834e6" />

`Tripo/Tripo-SmartSegmentation`模型的推理服务供应商为Tripo。

## 模型能力 <span id="h-77230e94b5" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>能力项</th><th style={{ verticalAlign: "top" }}>支持情况</th><th style={{ verticalAlign: "top" }}>能力项</th><th style={{ verticalAlign: "top" }}>支持情况</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>输入模态</p></td><td style={{ verticalAlign: "top" }}><p><strong>Image, 3D Model</strong></p></td><td style={{ verticalAlign: "top" }}><p>输出模态</p></td><td style={{ verticalAlign: "top" }}><p><strong>Image, 3D-Generation</strong></p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>模型体验</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td><td style={{ verticalAlign: "top" }}><p>Function Calling</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>结构化输出</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td><td style={{ verticalAlign: "top" }}><p>联网搜索</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>前缀续写</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td><td style={{ verticalAlign: "top" }}><p>上下文缓存</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>批量推理</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td><td style={{ verticalAlign: "top" }}><p>模型调优</p></td><td style={{ verticalAlign: "top" }}><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-01b911f555" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>最大输入长度</p></td><td style={{ verticalAlign: "top" }}><p>—</p></td><td style={{ verticalAlign: "top" }}><p>最大输出长度</p></td><td style={{ verticalAlign: "top" }}><p>—</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>上下文长度</p></td><td style={{ verticalAlign: "top" }}><p>—</p></td><td style={{ verticalAlign: "top" }} /><td style={{ verticalAlign: "top" }} /></tr></tbody></table>

## 模型价格 <span id="h-6af6eab13e" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。价格以积分计，**1积分折合0.07元**。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "60%" }} /><col style={{ width: "20%" }} /><col style={{ width: "20%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>计费项</th><th style={{ verticalAlign: "top" }}>价格（积分）</th><th style={{ verticalAlign: "top" }}>单位</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>智能分割（图片输入）</p></td><td style={{ verticalAlign: "top" }}><p>85</p></td><td style={{ verticalAlign: "top" }}><p>每次</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>智能分割（模型输入）</p></td><td style={{ verticalAlign: "top" }}><p>55</p></td><td style={{ verticalAlign: "top" }}><p>每次</p></td></tr></tbody></table>

## 限流 <span id="h-c40c678050" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "50%" }} /><col style={{ width: "50%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}>参数</th><th style={{ verticalAlign: "top" }}>值</th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>RPM（每分钟请求数）</p></td><td style={{ verticalAlign: "top" }}><p>300</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>默认并发数</p></td><td style={{ verticalAlign: "top" }}><p>10（与分割、网格补全、重拓扑共享）</p></td></tr></tbody></table>

## 调用方式 <span id="h-5d3a9e71c4" />

- [Tripo-智能分割](/api-reference/3d-generation/smart-segmentation)
