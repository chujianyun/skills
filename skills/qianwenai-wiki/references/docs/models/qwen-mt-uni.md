> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen-mt-uni

> Qwen-MT-Uni 是一款面向图片、文本、音频及各类文档的全模态翻译模型，通过统一的格式识别、智能路由、内容抽取、跨模态翻译与原格式重构链路，实现多类型输入的一体化高保真翻译。

## 推理服务供应商 <span id="h-uni-provider" />

`qwen-mt-uni` 模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-uni-capability" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text / Document / Image / Audio</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text / Document / Image / Audio</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>不支持</p></td><td><p>Function Calling</p></td><td><p>不支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>不支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-uni-context" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>单文件大小上限</p></td><td><p>100 MB</p></td></tr><tr><td><p>文档页数上限</p></td><td><p>200 页</p></td></tr><tr><td><p>音频时长</p></td><td><p>3 秒 \~ 60 分钟</p></td></tr></tbody></table>

## 模型价格 <span id="h-uni-pricing" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>输入模态</th><th>输入单价（元/百万 Token）</th></tr></thead><tbody><tr><td><p>文本</p></td><td><p>65</p></td></tr><tr><td><p>文档</p></td><td><p>20</p></td></tr><tr><td><p>图片</p></td><td><p>32</p></td></tr><tr><td><p>音频</p></td><td><p>400</p></td></tr></tbody></table>

免费额度：100万 Token（自开通千问AI平台、模型发布或申请通过之日起 90 天内有效，以较晚者为准）。

## 限流 <span id="h-uni-rate-limit" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>162</p></td></tr><tr><td><p>TPM（每分钟消耗 Token 数）</p></td><td><p>2,592,000</p></td></tr><tr><td><p>异步并发数</p></td><td><p>3</p></td></tr><tr><td><p>异步排队数</p></td><td><p>500</p></td></tr></tbody></table>

## API 参考 <span id="h-uni-api" />

调用方式与请求响应参数请参见 [Qwen-MT-Uni API 参考](/api-reference/multimodal-translation/qwen-mt-uni/translate)。
