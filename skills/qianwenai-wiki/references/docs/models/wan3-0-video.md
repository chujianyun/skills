> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# wan3.0-video

> Wan3.0-Video是全能参考视频生成模型（All-in-One），支持文本、图像、视频、音频等多模态输入，统一实现文生视频、图生视频（首帧/首尾帧）和参考生视频等能力。支持480P、720P和1080P分辨率输出，最长可生成30秒视频。

## 推理服务供应商 <span id="h-01a1b2c3d5" />

`wan3.0-video`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-02a1b2c3d5" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /></colgroup><thead><tr><th><p>能力项</p></th><th><p>支持情况</p></th><th><p>能力项</p></th><th><p>支持情况</p></th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong> <strong>Image</strong> <strong>Video</strong> <strong>Audio</strong> <strong>File</strong> <strong>Link</strong></p></td><td><p>输出模态</p></td><td><p><strong>Video</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>不支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>不支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-03a1b2c3d5" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /><col style={{ width: "25%" }} /></colgroup><thead><tr><th><p>参数</p></th><th><p>值</p></th><th><p>参数</p></th><th><p>值</p></th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>—</p></td><td><p>最大输出长度</p></td><td><p>—</p></td></tr><tr><td><p>上下文长度</p></td><td><p>—</p></td><td /><td /></tr></tbody></table>

## 模型价格 <span id="h-04a1b2c3d5" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

计费规则：输入视频和输出视频均按<strong>秒数</strong>计费，价格由输出视频的分辨率决定。计费时长 = 输入视频时长 + 输出视频时长。

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "33.333333%" }} /><col style={{ width: "33.333333%" }} /><col style={{ width: "33.333333%" }} /></colgroup><thead><tr><th><p>计费项</p></th><th><p>输入和输出价格（元）</p></th><th><p>单位</p></th></tr></thead><tbody><tr><td><p>视频生成（480P）</p></td><td><p>0.3</p></td><td><p>每秒</p></td></tr><tr><td><p>视频生成（720P）</p></td><td><p>0.6</p></td><td><p>每秒</p></td></tr><tr><td><p>视频生成（1080P）</p></td><td><p>1.2</p></td><td><p>每秒</p></td></tr></tbody></table>

## 限流 <span id="h-06a1b2c3d5" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "50%" }} /><col style={{ width: "50%" }} /></colgroup><thead><tr><th><p>参数</p></th><th><p>值</p></th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>300</p></td></tr></tbody></table>
