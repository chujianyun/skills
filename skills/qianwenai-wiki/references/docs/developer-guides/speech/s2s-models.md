> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 语音到语音模型

> 为'语音输入 → 语音输出'场景（语音对话、语音翻译、同声传译等）选择模型。

<Note>
  本文档面向"语音 → 语音"场景。视觉理解、音视频分析和内容审核等能力见[全模态模型](/developer-guides/speech/omni-models)；其中视频分析、内容标注等需要推理并输出文本的场景，可参考 [Qwen3.8-Omni-Flash](/developer-guides/speech/multimodal-speech)。
</Note>

## 从闭源模型迁移到千问AI平台？

如果你正在使用 OpenAI 或 Gemini 的实时语音模型，可参考下表选择千问AI平台对位模型。

|              | 闭源模型代表                              | 千问AI平台推荐                               |
| ------------ | ----------------------------------- | -------------------------------------- |
| 工具运行期间继续语音对话 | OpenAI GPT-Live 1、Gemini 3.8 Live   | `qwen-audio-3.1-live`                  |
| 成本敏感对话       | OpenAI GPT-Realtime-2.1 Mini        | `qwen-audio-3.1-realtime-flash`        |
| 实时翻译 / 同传    | Gemini 3.5 Live Translate (Preview) | `qwen3.8-livetranslate-flash-realtime` |

## S2S 与 Pipeline 对比

构建语音应用有两种方式：

|      | S2S                   | Pipeline（ASR + LLM + TTS） |
| ---- | --------------------- | ------------------------- |
| 延迟   | 低 — 单模型，流式输出          | 较高 — 需经过 3 个串行环节          |
| 音频理解 | 端到端 — 能感知语气、情感并做出相应回应 | 先转文字再处理 — 音频细节丢失          |

- **选择 S2S**：适用于交互式对话、低延迟、需要感知音频情绪的场景。请继续阅读本页。
- **选择 Pipeline**：适用于希望为每个环节分别选择最佳 ASR、LLM 和 TTS 的场景。

本文档继续介绍 S2S 单模型路线（Omni、Qwen-Audio Realtime、Livetranslate）。如选择 Pipeline 路线，分别在以下文档中挑选三个组件：

- **ASR（语音识别）**：[语音识别](/developer-guides/speech/speech-to-text-models)
- **LLM（大语言模型）**：[文本生成](/developer-guides/getting-started/text-generation-models)
- **TTS（语音合成）**：[语音合成](/developer-guides/speech/tts-models)

## 实时还是文件？

- **实时**— 适用于实时语音交互场景：语音助手、呼叫中心、同声传译。音频流式输入，语音流式输出。

<Note>
  Realtime API 提供 WebSocket、WebRTC 和 AOQ 三种接入方式，各型号支持范围和协议选型见 [Realtime API 概述](/developer-guides/speech/realtime-multimodal-speech)。
</Note>

- **文件（HTTP）**— 适用于可以牺牲延迟换取更好效果的场景：视频配音、播客翻译、离线内容处理。文件模式下还支持 Function Calling、联网搜索、思考模式、视频上下文等附带能力（详见下方"S2S 单模型的附带能力"）。

## 按场景选模型（S2S 单模型路线）

以下场景均针对 S2S 单模型路线。Pipeline 路线请按上述链接分别在 ASR / LLM / TTS 文档中选型。

| 场景                                      | 推荐模型                                   | API              |
| --------------------------------------- | -------------------------------------- | ---------------- |
| 实时音视频对话                                 | `qwen3.8-omni-flash-realtime`          | Realtime API     |
| 语音助手 / 客服对话                             | `qwen-audio-3.1-realtime-plus`         | Realtime API     |
| 实时语音对话与任务委派                             | `qwen-audio-3.1-live`                  | Realtime API     |
| 成本敏感的对话                                 | `qwen-audio-3.1-realtime-flash`        | Realtime API     |
| 同声传译 / 直播翻译                             | `qwen3.8-livetranslate-flash-realtime` | Realtime API     |
| 视频配音 / 播客翻译                             | `qwen3-livetranslate-flash`            | Chat Completions |
| 语义 VAD 语音助手 / 智能客服（支持 Function Calling） | `qwen-audio-3.1-realtime-plus`         | Realtime API     |

## S2S 单模型的附带能力

以下介绍语音交互中的工具调用、联网搜索及文本推理能力。

### Function calling

根据音视频内容查询知识库、查询日程或触发工作流，可使用 Qwen3.8-Omni-Flash-Realtime、Qwen-Audio Realtime。Qwen-Audio-Live 可在语音对话中[调用函数](/developer-guides/speech/qwen-audio-live#live-function-calling)。

### 联网搜索

需要检索实时信息并生成语音回复时，实时对话可使用 Qwen3.8-Omni-Flash-Realtime 或 Qwen3.5-Omni-Realtime；文件调用可使用 Qwen3.5-Omni（HTTP，Plus 和 Flash 系列）。模型自主决定是否搜索。Qwen-Audio Realtime 3.1 Plus/Flash 和 3.0 Plus/Flash 也支持联网搜索，通过 `enable_search` 开启。这四个 Qwen-Audio Realtime 型号均可在同一会话中启用联网搜索和 Function Calling。

<Note>
  Qwen3-Omni-Flash 和 Livetranslate 模型不支持此功能。
</Note>

### 思考模式

当回答质量比延迟更重要时，使用 Qwen3.8-Omni-Flash（思考模式默认开启）或 Qwen3.5-Omni、Qwen3-Omni-Flash（HTTP 模式）。模型在回复前会逐步推理，适用于视频分析、批量打标等场景。Qwen-Audio Realtime 不支持此功能。

<Note>
  思考模式下不支持生成语音。
</Note>

## 翻译

以下模型系列均支持语音翻译：

- **Qwen3.8-Livetranslate** — 支持 60 种源语言和 29 种语言的语音输出，支持音频与图像输入。详见[模型信息](/developer-guides/speech/realtime-translation)。
- **Qwen3.5-Livetranslate** — 支持 60 种语言互译，其中 29 种支持音频+文本输出、31 种仅支持文本输出，覆盖中文、英语、法语、德语、俄语、日语、韩语、西班牙语、葡萄牙语、阿拉伯语等主流语种。
- **Qwen3-Livetranslate** — 支持 18 种语言 + 5 种中文方言，约 3 秒延迟，开箱即用。文件模式支持输入视频以获得上下文感知的翻译精度。其中 7 种语言仅输出文本（不输出语音）。
- **Qwen3.8-Omni-Flash-Realtime** — 支持实时语音翻译，语音生成语种与 Qwen3.5-Omni-Realtime 一致，支持 36 种语种和方言，各音色支持范围见[音色列表](/developer-guides/speech/omni-voice-list)。
- **Qwen3.5-Omni** — 支持 29 种输出语言 + 7 种中文方言。音视频理解能力更强，支持联网搜索。可通过 system prompt 注入术语和领域上下文。支持实时和文件两种模式。
- **Qwen3-Omni-Flash** — 支持 11 种输出语言 + 8 种中文方言。可通过 system prompt 注入术语和领域上下文，适用于专业领域翻译。支持实时和文件两种模式。成本更低。

<Tip>
  快速上手选 `qwen3.8-livetranslate-flash-realtime`（60 种语言，同传时延低至 2.3 秒）；追求最佳质量和最广语言覆盖选 Qwen3.5-Omni；控制成本选 Qwen3-Omni-Flash。
</Tip>

<Accordion title="支持的语言">
| 语言      | Qwen3.8 / 3.5-Livetranslate | Qwen3-Livetranslate | Qwen3.5-Omni | Qwen3-Omni-Flash |
| ------- | --------------------------- | ------------------- | ------------ | ---------------- |
| 英语      | ✓                           | ✓                   | ✓            | ✓                |
| 中文（普通话） | ✓                           | ✓                   | ✓            | ✓                |
| + 粤语    | 仅文本                         | ✓                   | ✓            | ✓                |
| + 四川话   | ✓                           | ✓                   | ✓            | ✓                |
| + 上海话   | ✓                           | ✓                   | —            | ✓                |
| + 北京话   | ✓                           | ✓                   | ✓            | ✓                |
| + 天津话   | ✓                           | ✓                   | ✓            | ✓                |
| + 南京话   | —                           | —                   | ✓            | ✓                |
| + 陕西话   | —                           | —                   | ✓            | ✓                |
| + 闽南语   | —                           | —                   | ✓            | ✓                |
| 法语      | ✓                           | ✓                   | ✓            | ✓                |
| 德语      | ✓                           | ✓                   | ✓            | ✓                |
| 俄语      | ✓                           | ✓                   | ✓            | ✓                |
| 意大利语    | ✓                           | ✓                   | ✓            | ✓                |
| 西班牙语    | ✓                           | ✓                   | ✓            | ✓                |
| 葡萄牙语    | ✓                           | ✓                   | ✓            | ✓                |
| 日语      | ✓                           | ✓                   | ✓            | ✓                |
| 韩语      | ✓                           | ✓                   | ✓            | ✓                |
| 阿拉伯语    | ✓                           | 仅文本                 | ✓            | —                |
| 泰语      | ✓                           | 仅文本                 | ✓            | ✓                |
| 越南语     | ✓                           | 仅文本                 | ✓            | —                |
| 印尼语     | ✓                           | 仅文本                 | ✓            | —                |
| 土耳其语    | ✓                           | 仅文本                 | ✓            | —                |
| 印地语     | ✓                           | 仅文本                 | ✓            | —                |
| 马来语     | ✓                           | —                   | ✓            | —                |
| 荷兰语     | ✓                           | —                   | ✓            | —                |
| 乌尔都语    | ✓                           | —                   | ✓            | —                |
| 挪威语     | ✓                           | —                   | ✓            | —                |
| 瑞典语     | ✓                           | —                   | ✓            | —                |
| 丹麦语     | ✓                           | —                   | ✓            | —                |
| 希伯来语    | ✓                           | —                   | ✓            | —                |
| 芬兰语     | ✓                           | —                   | ✓            | —                |
| 波兰语     | ✓                           | —                   | ✓            | —                |
| 冰岛语     | ✓                           | —                   | ✓            | —                |
| 捷克语     | ✓                           | —                   | ✓            | —                |
| 菲律宾语    | ✓                           | —                   | ✓            | —                |
| 波斯语     | ✓                           | —                   | ✓            | —                |
| 希腊语     | 仅文本                         | 仅文本                 | —            | —                |
| 南非荷兰语   | 仅文本                         | —                   | —            | —                |
| 阿斯图里亚斯语 | 仅文本                         | —                   | —            | —                |
| 白俄罗斯语   | 仅文本                         | —                   | —            | —                |
| 保加利亚语   | 仅文本                         | —                   | —            | —                |
| 孟加拉语    | 仅文本                         | —                   | —            | —                |
| 波斯尼亚语   | 仅文本                         | —                   | —            | —                |
| 加泰罗尼亚语  | 仅文本                         | —                   | —            | —                |
| 宿务语     | 仅文本                         | —                   | —            | —                |
| 爱沙尼亚语   | 仅文本                         | —                   | —            | —                |
| 加利西亚语   | 仅文本                         | —                   | —            | —                |
| 古吉拉特语   | 仅文本                         | —                   | —            | —                |
| 克罗地亚语   | 仅文本                         | —                   | —            | —                |
| 匈牙利语    | 仅文本                         | —                   | —            | —                |
| 爪哇语     | 仅文本                         | —                   | —            | —                |
| 哈萨克语    | 仅文本                         | —                   | —            | —                |
| 卡纳达语    | 仅文本                         | —                   | —            | —                |
| 柯尔克孜语   | 仅文本                         | —                   | —            | —                |
| 拉脱维亚语   | 仅文本                         | —                   | —            | —                |
| 马其顿语    | 仅文本                         | —                   | —            | —                |
| 马拉雅拉姆语  | 仅文本                         | —                   | —            | —                |
| 马拉地语    | 仅文本                         | —                   | —            | —                |
| 旁遮普语    | 仅文本                         | —                   | —            | —                |
| 罗马尼亚语   | 仅文本                         | —                   | —            | —                |
| 斯洛伐克语   | 仅文本                         | —                   | —            | —                |
| 斯洛文尼亚语  | 仅文本                         | —                   | —            | —                |
| 斯瓦希里语   | 仅文本                         | —                   | —            | —                |
| 塔吉克语    | 仅文本                         | —                   | —            | —                |
| 阿塞拜疆语   | 仅文本                         | —                   | —            | —                |
| 乌克兰语    | 仅文本                         | —                   | —            | —                |

  ✓ = 音频 + 文本输出。"仅文本" = 该语言不支持音频输出。Qwen3.8 / 3.5-Livetranslate 共支持 60 种语言（29 种音频+文本，31 种仅文本）。

  Qwen3.8-Omni-Flash、Qwen3.8-Omni-Flash-Realtime 和 Qwen3.5-Omni 均支持 113 种输入语言/方言。详见[完整列表](/developer-guides/speech/multimodal-speech#supported-languages)。
</Accordion>

## 推荐模型

下表列出每个系列的常用入口模型。如需锁定特定日期版本（用于版本回归或稳定性需求），请见下方"所有模型"。

| 模型                                     | API          | 输入          | Function calling | 联网搜索 | 思考模式 | 翻译  |
| -------------------------------------- | ------------ | ----------- | ---------------- | ---- | ---- | --- |
| `qwen3.8-omni-flash`                   | HTTP         | 文本、音频、图像、视频 | ✓                | ✓    | ✓    | 29种 |
| `qwen3.8-omni-flash-realtime`          | Realtime API | 文本、音频、图像、视频 | ✓                | ✓    | —    | 29种 |
| `qwen3.5-omni-plus`                    | HTTP         | 文本、音频、图像、视频 | ✓（仅文本输出）         | ✓    | —    | 29种 |
| `qwen3.5-omni-flash`                   | HTTP         | 文本、音频、图像、视频 | ✓（仅文本输出）         | ✓    | —    | 29种 |
| `qwen3-omni-flash`                     | HTTP         | 文本、音频、图像、视频 | ✓                | —    | ✓    | 11种 |
| `qwen-audio-3.1-live`                  | Realtime API | 音频、文本       | ✓                | —    | —    | —   |
| `qwen-audio-3.1-realtime-plus`         | Realtime API | 音频、文本       | ✓                | ✓    | —    | —   |
| `qwen-audio-3.1-realtime-flash`        | Realtime API | 音频、文本       | ✓                | ✓    | —    | —   |
| `qwen3.8-livetranslate-flash-realtime` | Realtime API | 音频          | —                | —    | —    | 60种 |
| `qwen3.5-livetranslate-flash`          | HTTP         | 音频、视频       | —                | —    | —    | 60种 |

## 所有模型

<AccordionGroup>
  <Accordion title="Qwen-Audio">
| 模型                              | API          | 输入    | Function calling | 联网搜索 | 思考模式 | 翻译 |
| ------------------------------- | ------------ | ----- | ---------------- | ---- | ---- | -- |
| `qwen-audio-3.1-live`           | Realtime API | 音频、文本 | 支持               | —    | —    | —  |
| `qwen-audio-3.1-realtime-plus`  | Realtime API | 音频、文本 | 支持               | 支持   | —    | —  |
| `qwen-audio-3.1-realtime-flash` | Realtime API | 音频、文本 | 支持               | 支持   | 不支持  | —  |
| `qwen-audio-3.0-realtime-plus`  | Realtime API | 音频、文本 | 支持               | 支持   | —    | —  |
| `qwen-audio-3.0-realtime-flash` | Realtime API | 音频、文本 | 支持               | 支持   | —    | —  |
  </Accordion>

  <Accordion title="Qwen3.8-Omni">
| 模型                            | API          | 输入          | Function calling | 联网搜索 | 思考模式 |
| ----------------------------- | ------------ | ----------- | ---------------- | ---- | ---- |
| `qwen3.8-omni-flash`          | HTTP         | 文本、音频、图像、视频 | ✓                | ✓    | ✓    |
| `qwen3.8-omni-flash-realtime` | Realtime API | 文本、音频、图像、视频 | ✓                | ✓    | —    |

    `qwen3.8-omni-flash` 输出文本，思考模式默认开启，适用于音视频理解与内容分析；`qwen3.8-omni-flash-realtime` 输出文本与音频，支持多通道音频和 MCP。两者的调用方式分别见[音视频文件理解](/developer-guides/speech/multimodal-speech)和[实时多模态语音](/developer-guides/speech/realtime-multimodal-speech)。
  </Accordion>

  <Accordion title="Qwen3.5-Omni">
| 模型                                       | API          | 输入          | Function calling | 联网搜索 | 思考模式 | 批量 |
| ---------------------------------------- | ------------ | ----------- | ---------------- | ---- | ---- | -- |
| `qwen3.5-omni-plus-realtime`             | Realtime API | 文本、音频、图像、视频 | ✓                | ✓    | —    | —  |
| `qwen3.5-omni-plus-realtime-2026-03-15`  | Realtime API | 文本、音频、图像、视频 | ✓                | ✓    | —    | —  |
| `qwen3.5-omni-flash-realtime`            | Realtime API | 文本、音频、图像、视频 | ✓                | ✓    | —    | —  |
| `qwen3.5-omni-flash-realtime-2026-03-15` | Realtime API | 文本、音频、图像、视频 | ✓                | ✓    | —    | —  |
| `qwen3.5-omni-plus`                      | HTTP         | 文本、音频、图像、视频 | ✓（仅文本输出）         | ✓    | —    | —  |
| `qwen3.5-omni-plus-2026-03-15`           | HTTP         | 文本、音频、图像、视频 | ✓（仅文本输出）         | ✓    | —    | —  |
| `qwen3.5-omni-flash`                     | HTTP         | 文本、音频、图像、视频 | ✓（仅文本输出）         | ✓    | —    | —  |
| `qwen3.5-omni-flash-2026-03-15`          | HTTP         | 文本、音频、图像、视频 | ✓（仅文本输出）         | ✓    | —    | —  |
  </Accordion>

  <Accordion title="Qwen3-Omni-Flash">
| 模型                                     | API       | 输入          | Function calling | 联网搜索 | 思考模式 | 批量 |
| -------------------------------------- | --------- | ----------- | ---------------- | ---- | ---- | -- |
| `qwen3-omni-flash-realtime-2025-09-15` | WebSocket | 文本、音频、图像、视频 | —                | —    | —    | —  |
| `qwen3-omni-flash`                     | HTTP      | 文本、音频、图像、视频 | ✓                | —    | ✓    | —  |
  </Accordion>

  <Accordion title="Qwen3.8-Livetranslate">
| 模型                                     | API          | 输入    | 语言数 |
| -------------------------------------- | ------------ | ----- | --- |
| `qwen3.8-livetranslate-flash-realtime` | Realtime API | 音频、图片 | 60  |
  </Accordion>

  <Accordion title="Qwen3.5-Livetranslate">
| 模型                                                | API          | 输入    | 语言数 |
| ------------------------------------------------- | ------------ | ----- | --- |
| `qwen3.5-livetranslate-flash-realtime`            | Realtime API | 音频    | 60  |
| `qwen3.5-livetranslate-flash-realtime-2026-05-19` | Realtime API | 音频    | 60  |
| `qwen3.5-livetranslate-flash`                     | HTTP         | 音频、视频 | 60  |
  </Accordion>

  <Accordion title="Qwen3-Livetranslate">
| 模型                                     | API  | 输入    | 语言数 |
| -------------------------------------- | ---- | ----- | --- |
| `qwen3-livetranslate-flash`            | HTTP | 音频、视频 | 18  |
| `qwen3-livetranslate-flash-2025-12-01` | HTTP | 音频、视频 | 18  |
  </Accordion>
</AccordionGroup>

## 下一步

选定模型后，参考对应的调用文档：

- Qwen-Audio-Live（实时双工对话，可委派后台任务）→ [Qwen-Audio-Live](/developer-guides/speech/qwen-audio-live)
- Qwen-Audio Realtime（实时语音对话）→ [Qwen-Audio-Realtime](/developer-guides/speech/qwen-audio-realtime)
- Qwen3.8-Omni-Flash-Realtime（实时）→ [实时多模态语音](/developer-guides/speech/realtime-multimodal-speech)
- Qwen3.5-Omni / Qwen3-Omni（文件）→ [多模态语音](/developer-guides/speech/multimodal-speech)
- Qwen3.8-Livetranslate / Qwen3.5-Livetranslate（实时）→ [实时翻译](/developer-guides/speech/realtime-translation)
- Qwen3-Livetranslate（文件）→ [文件翻译](/developer-guides/speech/file-translation)

## 了解更多

<CardGroup cols={2}>
  <Card title="实时对话" icon="MicrophoneOutlined" href="/developer-guides/speech/realtime-multimodal-speech">
    构建实时多模态语音助手。
  </Card>

  <Card title="文件对话" icon="FileCodeOutlined" href="/developer-guides/speech/multimodal-speech">
    处理音频和视频文件并生成语音输出。
  </Card>

  <Card title="实时翻译" icon="TranslationOutlined" href="/developer-guides/speech/realtime-translation">
    实时跨语言语音翻译。
  </Card>

  <Card title="文件翻译" icon="TransformOutlined" href="/developer-guides/speech/file-translation">
    翻译音频和视频文件。
  </Card>
</CardGroup>
