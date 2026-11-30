> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen3.5-livetranslate-flash-realtime

> Qwen3.5-LiveTranslate-Flash的实时版本，一款高精度、高响应、高鲁棒性的多语言实时音视频同传大模型。依托Qwen3.5-Omni强大的基座能力、海量多模态数据、跨语言跨模态对齐和视觉增强等技术，通义千问3.5-LiveTranslate-Flash 实现了离线和实时两种音视频翻译能力，能听懂60种语言，会说29种语言。

## 推理服务供应商 <span id="h-490b2834e6" />

`qwen3.5-livetranslate-flash-realtime`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-77230e94b5" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Audio</strong> <strong>Image</strong></p></td><td><p>输出模态</p></td><td><p><strong>Audio</strong> <strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>不支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>不支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-01b911f555" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>49152</p></td><td><p>最大输出长度</p></td><td><p>4096</p></td></tr><tr><td><p>上下文长度</p></td><td><p>53248</p></td><td /><td /></tr></tbody></table>

## 模型价格 <span id="h-20b9c8bd02" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入：音频</p></td><td><p>40</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入：图片</p></td><td><p>3.3</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出：文本</p></td><td><p>100</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出：音频</p></td><td><p>160</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

## 限流 <span id="h-63aef56c86" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>10</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>100,000</p></td></tr></tbody></table>

## 调用方式 <span id="invocation" />

- [接入指南](/developer-guides/speech/realtime-translation)
- [API 参考](/api-reference/speech-translation/livetranslate-realtime/directory)

## 快照版本 <span id="h-a922ee0994" />

### qwen3.5-livetranslate-flash-realtime-2026-05-19 <span id="h-eb332cced2" />

Qwen3.5-LiveTranslate-Flash的实时版本，一款高精度、高响应、高鲁棒性的多语言实时音视频同传大模型。依托Qwen3.5-Omni强大的基座能力、海量多模态数据、跨语言跨模态对齐和视觉增强等技术，通义千问3.5-LiveTranslate-Flash 实现了离线和实时两种音视频翻译能力，能听懂60种语言，会说29种语言。

#### 推理服务供应商 <span id="h-989d598469" />

`qwen3.5-livetranslate-flash-realtime-2026-05-19`模型的推理服务供应商为千问AI平台。

#### 模型能力 <span id="h-9c9d827d33" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Audio</strong> <strong>Image</strong></p></td><td><p>输出模态</p></td><td><p><strong>Audio</strong> <strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>不支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>不支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

#### 上下文限制 <span id="h-59325c8226" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>49152</p></td><td><p>最大输出长度</p></td><td><p>4096</p></td></tr><tr><td><p>上下文长度</p></td><td><p>53248</p></td><td /><td /></tr></tbody></table>

#### 模型价格 <span id="h-cba639b9ff" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入：音频</p></td><td><p>40</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入：图片</p></td><td><p>3.3</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出：文本</p></td><td><p>100</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出：音频</p></td><td><p>160</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

#### 限流 <span id="h-2022948a83" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>10</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>100,000</p></td></tr></tbody></table>
