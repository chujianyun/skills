> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# MiniMax/MiniMax-H3

> MiniMax-H3 支持文生视频、图生视频（首帧/尾帧/首尾帧）和多模态参考生视频，支持 768P 和 2K 分辨率输出。

## 推理服务供应商 <span id="mm03h2prov" />

`MiniMax/MiniMax-H3`模型的推理服务供应商为 MiniMax。

## 模型能力 <span id="mm11h2abil" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /></colgroup><thead><tr><th><p>能力项</p></th><th><p>支持情况</p></th><th><p>能力项</p></th><th><p>支持情况</p></th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Image</strong> <strong>Text</strong> <strong>Video</strong> <strong>Audio</strong></p></td><td><p>输出模态</p></td><td><p><strong>Video</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>不支持</p></td><td><p>Function Calling</p></td><td><p>不支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>不支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="mm81h2ctx" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /></colgroup><thead><tr><th><p>参数</p></th><th><p>值</p></th><th><p>参数</p></th><th><p>值</p></th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>—</p></td><td><p>最大输出长度</p></td><td><p>—</p></td></tr><tr><td><p>上下文长度</p></td><td><p>—</p></td><td /><td /></tr></tbody></table>

## 模型价格 <span id="mmb1h2price" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

计费规则：输入按图像张数和视频秒数计费，输出按成功生成的视频秒数计费。

其中，`计费视频秒数=输入视频秒数+输出视频秒数`，价格由输出视频分辨率决定。

<strong>视频生成-输出价格</strong>

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /></colgroup><thead><tr><th><p>模型/接口</p></th><th><p>分辨率</p></th><th><p>计费规则</p></th><th><p>刊例价</p></th></tr></thead><tbody><tr><td><p>MiniMax-H3</p></td><td><p>2K</p></td><td><p>按秒计费</p></td><td><p>0.80 元/秒</p></td></tr><tr><td><p>MiniMax-H3</p></td><td><p>768P</p></td><td><p>按秒计费</p></td><td><p>0.50 元/秒</p></td></tr></tbody></table>

<strong>视频生成-输入素材价格</strong>

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "33.333333%" }} /><col style={{ width: "33.333333%" }} /><col style={{ width: "33.333333%" }} /></colgroup><thead><tr><th><p>模型/接口</p></th><th><p>素材类型</p></th><th><p>计费规则</p></th></tr></thead><tbody><tr><td><p>MiniMax-H3</p></td><td><p>音频</p></td><td><p>免费</p></td></tr><tr><td><p>MiniMax-H3</p></td><td><p>图片</p></td><td><p><strong>5张</strong>以内免费，超出部分 <strong>0.20 元/张</strong></p></td></tr><tr><td><p>MiniMax-H3</p></td><td><p>视频</p></td><td><p>按输入视频时长及生成视频分辨率计费：<strong>2K</strong> 0.80 元/秒，<strong>768P</strong> 0.50 元/秒</p></td></tr></tbody></table>

## 限流 <span id="mmi1h2limit" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "50%" }} /><col style={{ width: "50%" }} /></colgroup><thead><tr><th><p>参数</p></th><th><p>值</p></th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>300</p></td></tr></tbody></table>
