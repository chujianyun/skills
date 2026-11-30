> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen3-livetranslate-flash

> Qwen3-LiveTranslate-Flash，一款高精度、高响应、高鲁棒性的多语言实时音视频同传大模型。依托Qwen3-Omni强大的基座能力、海量多模态数据、跨语言跨模态对齐和视觉增强等技术，Qwen3-LiveTranslate-Flash 实现了离线和实时两种音视频翻译能力，能听懂19种语言，会说10种语言以及8种中文方言。

## 推理服务供应商 <span id="h-490b2834e6" />

`qwen3-livetranslate-flash`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-77230e94b5" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Audio</strong> <strong>Video</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong> <strong>Audio</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>不支持</p></td><td><p>Function Calling</p></td><td><p>不支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>不支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-01b911f555" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>49152</p></td><td><p>最大输出长度</p></td><td><p>4096</p></td></tr><tr><td><p>上下文长度</p></td><td><p>53248</p></td><td /><td /></tr></tbody></table>

## 模型价格 <span id="h-737956cb9b" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入：音频</p></td><td><p>10</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入：图片</p></td><td><p>4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出：文本</p></td><td><p>10</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出：音频</p></td><td><p>40</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

## 限流 <span id="h-74ea396da8" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>100</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>100,000</p></td></tr></tbody></table>

## 调用方式 <span id="invocation" />

- [接入指南](/developer-guides/speech/file-translation)
- [HTTP API 参考](/api-reference/speech-translation/audio-video-translation-api)

## 快照版本 <span id="h-a3d6551982" />

### qwen3-livetranslate-flash-2025-12-01 <span id="h-861a902ef6" />

Qwen3-LiveTranslate-Flash，一款高精度、高响应、高鲁棒性的多语言实时音视频同传大模型。依托Qwen3-Omni强大的基座能力、海量多模态数据、跨语言跨模态对齐和视觉增强等技术，Qwen3-LiveTranslate-Flash 实现了离线和实时两种音视频翻译能力，能听懂19种语言，会说10种语言以及8种中文方言。此版本为2025年12月01日的快照版本。

#### 推理服务供应商 <span id="h-672edebe26" />

`qwen3-livetranslate-flash-2025-12-01`模型的推理服务供应商为千问AI平台。

#### 模型能力 <span id="h-10dc9f554d" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Audio</strong> <strong>Video</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong> <strong>Audio</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>不支持</p></td><td><p>Function Calling</p></td><td><p>不支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>不支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

#### 上下文限制 <span id="h-f493e4fcd6" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>49152</p></td><td><p>最大输出长度</p></td><td><p>4096</p></td></tr><tr><td><p>上下文长度</p></td><td><p>53248</p></td><td /><td /></tr></tbody></table>

#### 模型价格 <span id="h-e463e1b93b" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入：音频</p></td><td><p>10</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入：图片</p></td><td><p>4</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出：文本</p></td><td><p>10</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出：音频</p></td><td><p>40</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

#### 限流 <span id="h-a1582c2f34" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>100</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>100,000</p></td></tr></tbody></table>
