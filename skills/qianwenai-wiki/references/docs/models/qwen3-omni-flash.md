> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen3-omni-flash

> 千问3-Omni-Flash多模态大模型，基于Thinker–Talker混合专家（MoE）架构，支持文本、图像、音频、视频的高效理解与语音生成能力，可进行119种语言文本交互和20种语言语音交互，生成类人语音实现跨语言精准沟通。模型具备强大指令跟随与系统提示定制功能，灵活适配对话风格与角色设定，广泛应用于文本创作、语音助手、多媒体分析等场景，提供自然流畅的多模态交互体验。

## 推理服务供应商 <span id="h-490b2834e6" />

`qwen3-omni-flash`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-55c4216db8" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong> <strong>Image</strong> <strong>Video</strong> <strong>Audio</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong> <strong>Audio</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>不支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-4b8ebeae72" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>49152</p></td><td><p>最大输出长度</p></td><td><p>16384</p></td></tr><tr><td><p>上下文长度</p></td><td><p>65536</p></td><td><p>最大输入长度（思考模式下）</p></td><td><p>16384</p></td></tr><tr><td><p>最大输出长度（思考模式下）</p></td><td><p>16384</p></td><td><p>最大思维链长度</p></td><td><p>32768</p></td></tr></tbody></table>

## 模型价格 <span id="h-e4e0cecb91" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入：文本</p></td><td><p>1.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入：音频</p></td><td><p>15.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入：图片/视频</p></td><td><p>3.3</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出：文本（输入仅包含文本时）</p></td><td><p>6.9</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出：文本（输入包含图片/音频/视频时）</p></td><td><p>12.7</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出：文本+音频（输出的文本不计费）</p></td><td><p>62.6</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入：文本（思考）</p></td><td><p>1.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入：音频（思考）</p></td><td><p>15.8</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输入：图片/视频（思考）</p></td><td><p>3.3</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出：文本（思考模式下，输入仅包含文本时）</p></td><td><p>6.9</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出：文本（思考模式下，输入包含图片/音频/视频时）</p></td><td><p>12.7</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

## 限流 <span id="h-3800fa0a33" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>60</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>100,000</p></td></tr></tbody></table>

## 调用方式 <span id="invocation" />

- [接入指南](/developer-guides/speech/omni-models)
- [Chat Completions API 参考](/api-reference/chat/openai-chat)
