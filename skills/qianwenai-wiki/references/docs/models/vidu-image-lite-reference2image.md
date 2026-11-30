> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# vidu/vidu-image-lite_reference2image

> 输入0-14张参考图片或文本描述，支持参考生图、文生图、图片编辑，对中英文字的精准渲染、UI/图表等设计细节的像素级还原，适合制作海报、信息图等。

## 推理服务供应商 <span id="h-04e1aa7623" />

`vidu/vidu-image-lite_reference2image`模型的推理服务供应商为Vidu。

## 模型能力 <span id="h-c4c128562a" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong> <strong>Image</strong></p></td><td><p>输出模态</p></td><td><p><strong>Image</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>不支持</p></td><td><p>Function Calling</p></td><td><p>不支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>不支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-d0be66fd35" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>—</p></td><td><p>最大输出长度</p></td><td><p>—</p></td></tr><tr><td><p>上下文长度</p></td><td><p>—</p></td><td /><td /></tr></tbody></table>

## 模型价格 <span id="h-1d3a2829e7" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>图片生成（1080P）</p></td><td><p>0.3125</p></td><td><p>每张</p></td></tr><tr><td><p>图片生成（2K）</p></td><td><p>0.34375</p></td><td><p>每张</p></td></tr><tr><td><p>图片生成（4K）</p></td><td><p>0.40625</p></td><td><p>每张</p></td></tr></tbody></table>

## 限流 <span id="h-cfbc79adfb" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>300</p></td></tr><tr><td><p>同时处理中任务数量（并发数）</p></td><td><p>5</p></td></tr></tbody></table>

同一个千问AI平台 API Key 下，Vidu 参考生图系列的以下模型共享 5 个并发数：`vidu/vidu-image-pro_reference2image`、`vidu/vidu-image-lite_reference2image`、`vidu/vidu-image_reference2image`、`vidu/viduq3-fast_reference2image`、`vidu/viduq2-pro_reference2image`、`vidu/viduq2-fast_reference2image`、`vidu/viduq3.1-fast_reference2image`。即这些模型处于运行状态的任务总数加起来不能超过 5 个。
