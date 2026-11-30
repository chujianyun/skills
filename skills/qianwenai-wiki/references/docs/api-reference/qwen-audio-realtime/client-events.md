> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-Audio-Realtime 客户端事件

> Qwen-Audio-Realtime API 的客户端事件参考。

**用户指南**：实时语音对话（Qwen-Audio-Realtime）。如需了解事件交互时序，请参见[WebSocket 接入](/api-reference/qwen-audio-realtime/websocket-access)。

<Note>
  本页为 Qwen-Audio-Realtime 的事件参考，事件定义以 WebSocket 接入为基础。AOQ、WebRTC 通过各自的数据通道收发模型事件，媒体通过媒体轨道传输。请先阅读[WebSocket 接入](/api-reference/qwen-audio-realtime/websocket-access)、[WebRTC 接入](/api-reference/qwen-audio-realtime/webrtc-access)或[AOQ 接入](/api-reference/qwen-audio-realtime/aoq-access)。
</Note>

WebSocket SDK 用法参见 [Android SDK](/api-reference/qwen-audio-realtime/android-sdk)、[iOS SDK](/api-reference/qwen-audio-realtime/ios-sdk)和 [HarmonyOS SDK](/api-reference/qwen-audio-realtime/harmonyos-sdk)。型号与协议选择参见[概述](/developer-guides/speech/qwen-audio-realtime)。

## session.update

**说明**：建立连接后，发送此事件更新会话的默认配置。仅包含需要变更的字段，未传字段保持原值。服务端收到后校验参数，若参数不合法则返回错误，若参数合法则应用更改并返回完整配置。

<Note>
  `turn_detection` 仅在首次发送音频之前（IDLE 状态）允许修改。
</Note>

以下示例适用于 `qwen-audio-3.1-realtime-plus` 和 `qwen-audio-3.1-realtime-flash`，显式选择系统音色 `longanqian_v3.1`。

```json
{
    "type": "session.update",
    "session": {
        "modalities": [
            "text",
            "audio"
        ],
        "voice": "longanqian_v3.1",
        "speech_rate": 1.2,
        "turn_detection": {
            "type": "server_vad",
            "threshold": 0.5,
            "silence_duration_ms": 800
        }
    }
}
```

语言配置（qwen-audio-3.1-realtime-plus / qwen-audio-3.1-realtime-flash） 连接 `qwen-audio-3.1-realtime-plus` 或 `qwen-audio-3.1-realtime-flash` 后，可发送以下 `session.update` 事件，分别将输入音频源语种设置为中文、输出音频目标语种设置为英语。

```json
{
    "type": "session.update",
    "session": {
        "input_audio_transcription": {
            "language": "zh"
        },
        "output_audio": {
            "language": "en"
        }
    }
}
```

即时热词：

```json
{
    "type": "session.update",
    "session": {
        "input_audio_transcription": {
            "corpus": {
                "vocabulary": {
                    "祺元": 50
                }
            }
        }
    }
}
```

Function Calling：

```json height="500" expandable
{
    "type": "session.update",
    "session": {
        "modalities": [
            "text",
            "audio"
        ],
        "voice": "longanqian_v3.1",
        "tools": [
            {
                "type": "function",
                "function": {
                    "name": "get_weather",
                    "description": "查询指定城市天气",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "city": {
                                "type": "string",
                                "title": "城市"
                            }
                        },
                        "required": ["city"]
                    }
                }
            }
        ],
        "turn_detection": {
            "type": "server_vad",
            "threshold": 0.5,
            "silence_duration_ms": 800
        }
    }
}
```

声纹注册（voiceprint\_audio\_urls）：

```json
{
    "type": "session.update",
    "session": {
        "turn_detection": {
            "type": "smart_turn_v2",
            "voiceprint_audio_urls": [
                "https://example.com/speaker1.pcm",
                "https://example.com/speaker2.wav"
            ]
        }
    }
}
```

| **参数**                                                | **类型**       | **说明**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| ----------------------------------------------------- | ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| type                                                  | string       | **（必选）** 事件类型，固定为 `session.update`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| session                                               | object       | （可选） 会话配置。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| session.modalities                                    | array        | （可选） 模型输出模态设置，可选值： <ul><li>`["text"]`</li></ul> 仅输出文本。 <ul><li>`["audio", "text"]`（默认值）</li></ul> 同时输出文本和音频。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| session.voice                                         | string       | （可选） TTS 音色名称。3.1 Plus/Flash 的默认值为 `longanqian_v3.1`，3.0 Plus/Flash 的默认值为 `longanqian`。支持系统音色和声音复刻音色，仅可在第一次 `session.update` 中设置，后续传入将被忽略。 <ul><li><strong>3.1 Plus/Flash 系统音色</strong>：可选值包括 `longanqian_v3.1` 和 3.1 TTS Plus/Flash 音色列表中的全部音色，完整范围请参见[音色配置](/developer-guides/speech/qwen-audio-realtime#音色配置)。</li><li><strong>3.0 Plus/Flash 系统音色</strong>：可选值：`longanqian`、`longanlingxin`、`longanlingxi`、`longanxiaoxin`、`longanlufeng`。</li><li><strong>声音复刻音色</strong>：通过声音复刻 API 创建，将返回的 `voice_id` 填入此参数。详见[音色配置](/developer-guides/speech/qwen-audio-realtime#音色配置)。</li></ul> 连接 `qwen-audio-3.1-realtime-plus` 或 `qwen-audio-3.1-realtime-flash` 后，在首次 `session.update` 中设置音色，例如： |
| session.speech\_rate                                  | float        | （可选） 模型音频输出语速。取值范围：`[0.5, 2.0]`，默认值：`1.0`。值越小，语速越慢；值越大，语速越快。适用于 `qwen-audio-3.1-realtime-plus`、`qwen-audio-3.1-realtime-flash`、`qwen-audio-3.0-realtime-plus`、`qwen-audio-3.0-realtime-flash`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| session.enable\_speech\_emotion                       | boolean      | （可选） 是否开启情绪增强功能。开启后，回复音色的情绪变化更明显。默认值：`true`。可选值：`true`、`false`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| session.instructions                                  | string       | （可选） 系统指令，用于设定模型的角色身份、回答风格和行为偏好。对整个会话生效。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| session.input\_audio\_format                          | string       | （可选） 输入音频格式。当前仅支持 `pcm`（16kHz 16bit 单声道），为默认值。仅在首次发送音频之前（IDLE 状态）允许修改。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| session.output\_audio\_format                         | string       | （可选） 输出音频格式。当前仅支持 `pcm`（24kHz 16bit 单声道），为默认值。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| session.input\_audio\_transcription                   | object       | （可选） 输入音频转写配置。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| session.input\_audio\_transcription.language          | string       | （可选） 输入音频的源语种。适用于 `qwen-audio-3.1-realtime-plus` 和 `qwen-audio-3.1-realtime-flash`。省略此字段时，即时热词仍然生效。 可选值： <ul><li>`zh`：中文</li><li>`en`：英语</li><li>`ja`：日语</li><li>`ko`：韩语</li><li>`vi`：越南语</li><li>`th`：泰语</li><li>`id`：印尼语</li><li>`ar`：阿拉伯语</li><li>`fr`：法语</li><li>`de`：德语</li><li>`es`：西班牙语</li><li>`pt`：葡萄牙语</li><li>`ru`：俄语</li><li>`it`：意大利语</li></ul>                                                                                                                                                                                                                                                                                                                                   |
| session.input\_audio\_transcription.corpus            | object       | （可选） 输入音频转写的即时热词配置。适用于 `qwen-audio-3.0-realtime-plus`、`qwen-audio-3.0-realtime-flash`、`qwen-audio-3.1-realtime-plus` 和 `qwen-audio-3.1-realtime-flash`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| session.input\_audio\_transcription.corpus.vocabulary | object       | 以对象传入热词，键为词语，值为整数权重。普通热词权重为 1–5，值越大，转写时越倾向识别为该词。权重为 50 的词条为超级热词，最多配置 50 个。每次最多传入 2000 个热词。在同一会话中再次传入 `vocabulary` 时，新词表整体覆盖原词表。传入空对象 `{}` 可清空热词。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| session.output\_audio                                 | object       | （可选） 输出音频配置。适用于 `qwen-audio-3.1-realtime-plus` 和 `qwen-audio-3.1-realtime-flash`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| session.output\_audio.language                        | string       | （可选） 输出音频的目标语种。 该参数作用于语音合成（TTS）：会尽可能让语音输出使用目标语种，但不保证一定生效，也不会改变模型回复文本的语种。如需模型生成目标语种的文本，请在提示词中明确要求，例如通过 `instructions` 指定回答语言。 可选值： <ul><li>`zh`：中文</li><li>`en`：英语</li><li>`fr`：法语</li><li>`de`：德语</li><li>`ja`：日语</li><li>`ko`：韩语</li><li>`ru`：俄语</li><li>`pt`：葡萄牙语</li><li>`th`：泰语</li><li>`id`：印尼语</li><li>`vi`：越南语</li><li>`es`：西班牙语</li><li>`it`：意大利语</li><li>`ar`：阿拉伯语</li></ul>                                                                                                                                                                                                                                                                                                          |
| session.max\_history\_turns                           | integer      | （可选） 允许单次请求的最大历史 QA 轮数。取值范围为 1-50，默认值为 20。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| session.enable\_search                                | boolean      | （可选） **适用于 qwen-audio-3.1-realtime-plus、qwen-audio-3.1-realtime-flash、qwen-audio-3.0-realtime-plus 和 qwen-audio-3.0-realtime-flash 模型。** 是否开启联网搜索。默认值：`false`。开启后，模型可根据实时问题自主判断是否进行联网搜索。 可在同一会话中将 `enable_search` 设为 `true`，并通过 `tools` 配置 Function Calling 工具。                                                                                                                                                                                                                                                                                                                                                                                                                                |
| session.search\_options                               | object       | （可选） 联网搜索配置，仅在 `enable_search` 为 `true` 时生效。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| session.search\_options.enable\_source                | boolean      | （可选） 是否返回搜索结果来源。设置为 `true` 时返回。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| session.tools                                         | array        | （可选） Function Calling 工具定义列表。配置后模型可根据用户输入自主决定是否调用工具。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| session.tools.type                                    | string       | **（必选）** 固定为 `function`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| session.tools.function.name                           | string       | **（必选）** 工具函数名称。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| session.tools.function.description                    | string       | （可选） 对工具函数功能的描述，模型据此判断是否调用该工具。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| session.tools.function.parameters                     | object       | （可选） 对工具函数入参的描述，模型据此提取所需入参。若函数无需入参，可不指定。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| session.tools.function.parameters.type                | string       | **（必选）** 固定为 `object`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| session.tools.function.parameters.properties          | object       | （可选） 描述各入参的名称、数据类型与说明。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| session.tools.function.parameters.required            | array        | （可选） 指定哪些入参为必填项。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| session.turn\_detection                               | object\      | null                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | （可选） 以下轮次检测字段说明适用于 `qwen-audio-3.1-realtime-plus`、`qwen-audio-3.1-realtime-flash`、`qwen-audio-3.0-realtime-plus` 和 `qwen-audio-3.0-realtime-flash`。轮次检测配置。设为 `null` 可切换为 push-to-talk 模式（手动提交音频并触发推理）。若不提供此字段，系统将使用默认参数启用 VAD。 |
| session.turn\_detection.type                          | string       | （可选） VAD 类型，可选值： <ul><li>`server_vad`（默认值）：基于声学特征检测语音起止，自动触发推理。</li><li>`smart_turn`：融合声学感知与语义理解的智能轮次检测，通过声学与语义双重判断轮次边界。无语义的声音（如”嗯”、”啊”）不会触发对话轮或打断模型播报。</li><li>`smart_turn_v2`（推荐使用）：在 `smart_turn` 基础上增强对话上下文理解，更好地判断多人场景中的交互意图。减少旁人说话或无关插话造成的误回复、误打断。</li></ul>                                                                                                                                                                                                                                                                                                                                                                                                                             |
| session.turn\_detection.threshold                     | float        | （可选） VAD 灵敏度。适用于 `server_vad`、`smart_turn` 和 `smart_turn_v2`。值越低，越容易将微弱声音（包括背景噪音）识别为语音；值越高，越需要清晰、响亮的语音才能触发检测。 取值范围为\[-1.0, 1.0]，默认值为 0.5。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| session.turn\_detection.silence\_duration\_ms         | integer      | （可选） 语音结束后的最短静音时间（毫秒）。仅在 server\_vad 模式下生效（smart\_turn / smart\_turn\_v2 模式下无效）。静音达到该时长后，触发模型响应。值越低，响应越快，但短暂停顿也可能误触发。 取值范围为\[200, 6000]，默认值为 800。对话场景推荐 400-800。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| session.turn\_detection.voiceprint\_audio\_urls       | array        | （可选） **仅在 smart\_turn / smart\_turn\_v2 模式下生效。**目标用户预录音频的公网可访问 URL 列表，用于说话人增强。模型通过这些音频在双工对话中锁定目标说话人，忽略旁人声音和背景噪声。最多支持 5 个 URL。音频格式要求：16kHz PCM 或 WAV。 **提示：** 该参数仅在**第一次**发送 `session.update` 事件时可配置，后续传入该字段将被忽略。                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |

```json
{
    "type": "session.update",
    "session": {
        "voice": "longanqian_v3.1"
    }
}
```

## input\_audio\_buffer.append

**说明**：WebSocket 接入时，追加音频数据到输入缓冲区。应持续、高频发送（如每 20\~40 ms 一帧）。此事件无服务端确认回包。

```json
{
    "type": "input_audio_buffer.append",
    "audio": "<base64 编码的音频数据>"
}
```

| **参数** | **类型** | **说明**                                         |
| ------ | ------ | ---------------------------------------------- |
| type   | string | **（必选）** 事件类型，固定为 `input_audio_buffer.append`。 |
| audio  | string | **（必选）** Base64 编码的音频数据。                       |

## input\_audio\_buffer.commit

**说明**：\*\*仅 push-to-talk 模式。\*\*将缓冲区音频提交为一条用户消息。提交后不会自动触发推理，需要发送 `response.create` 手动触发。

server\_vad / smart\_turn / smart\_turn\_v2 模式下此事件被忽略。

```json
{
    "type": "input_audio_buffer.commit"
}
```

| **参数** | **类型** | **说明**                                         |
| ------ | ------ | ---------------------------------------------- |
| type   | string | **（必选）** 事件类型，固定为 `input_audio_buffer.commit`。 |

## input\_audio\_buffer.clear

**说明**：\*\*WebSocket 接入时仅在 push-to-talk 模式生效。\*\*清空缓冲区中尚未提交的音频。server\_vad / smart\_turn / smart\_turn\_v2 模式下此事件被忽略。服务端以 `input_audio_buffer.cleared` 事件响应。

```json
{
    "type": "input_audio_buffer.clear"
}
```

| **参数** | **类型** | **说明**                                        |
| ------ | ------ | --------------------------------------------- |
| type   | string | **（必选）** 事件类型，固定为 `input_audio_buffer.clear`。 |

## conversation.item.create

**说明**：手动向对话上下文插入一条对话项。可用于注入历史上下文、补充文本信息，或写回 Function Calling 的工具执行结果。

<Note>
  若 `item.id` 已存在于对话中，会返回错误并拒绝创建。
</Note>

注入用户文本消息：

```json
{
    "type": "conversation.item.create",
    "previous_item_id": "item_xxx",
    "item": {
        "id": "my_item_001",
        "type": "message",
        "role": "user",
        "content": [
            {
                "type": "input_text",
                "text": "请帮我总结一下上次的对话"
            }
        ]
    }
}
```

写回 Function Calling 结果：

```json
{
    "type": "conversation.item.create",
    "item": {
        "type": "function_call_output",
        "call_id": "call_xxx",
        "output": "{\"temperature\":18,\"condition\":\"晴\"}"
    }
}
```

| **参数**                 | **类型**       | **说明**                                                                                                                                                                                       |
| ---------------------- | ------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| type                   | string       | **（必选）** 事件类型，固定为 `conversation.item.create`。                                                                                                                                                |
| previous\_item\_id     | string       | （可选） 指定新项插入到哪条对话项之后。不传时追加到对话末尾。                                                                                                                                                              |
| item                   | object       | **（必选）** 要创建的对话项。                                                                                                                                                                            |
| item.id                | string       | （可选） 对话项的唯一标识符。不传时由服务端自动生成。若指定的 ID 已存在于对话中，会返回错误。                                                                                                                                            |
| item.type              | string       | **（必选）** 对话项类型，可选值： <ul><li>`message`：普通对话消息。</li><li>`function_call`：函数调用请求。通常由服务端生成，客户端也可用于补充历史上下文。</li><li>`function_call_output`：工具执行结果。客户端收到 `function_call` 后执行工具，并用该类型写回结果。</li></ul> |
| item.role              | string       | （`message` 类型必选） 消息角色，可选值：`system`、`user`、`assistant`。                                                                                                                                       |
| item.content           | array        | （`message` 类型必选） 消息内容列表。每个元素包含 `type` 和对应的数据字段。                                                                                                                                              |
| item.content.system    | input\_text  | ：系统消息，必填字段 `text`。 **user** <ul><li>`input_text`：用户文本输入，必填字段 `text`。</li><li>`input_audio`：用户音频输入，必填字段 `audio`（Base64 编码）。</li></ul>                                                         |
| item.content.assistant | output\_text | ：助手文本输出，必填字段 `text`。                                                                                                                                                                         |
| item.call\_id          | string       | （`function_call` / `function_call_output` 类型必选） 函数调用的唯一标识符，用于关联请求和结果。                                                                                                                        |
| item.name              | string       | （`function_call` 类型必选） 要调用的函数名称。                                                                                                                                                             |
| item.arguments         | string       | （`function_call` 类型必选） 函数调用参数，JSON 字符串格式。                                                                                                                                                    |
| item.output            | string       | （`function_call_output` 类型必选） 工具执行结果，JSON 字符串格式。                                                                                                                                             |

## conversation.item.retrieve

**说明**：查询服务端存储的某条对话项。返回的音频类型 content 仅包含转写文本（`transcript`），不包含原始音频数据。

```json
{
    "type": "conversation.item.retrieve",
    "item_id": "item_xxx"
}
```

| **参数**   | **类型** | **说明**                                                           |
| -------- | ------ | ---------------------------------------------------------------- |
| type     | string | **（必选）** 事件类型，固定为 `conversation.item.retrieve`。                  |
| item\_id | string | **（必选）** 要查询的对话项 ID。服务端以 `conversation.item.retrieved` 事件返回查询结果。 |

## conversation.item.delete

**说明**：从对话上下文中删除指定对话项。服务端以 `conversation.item.deleted` 事件确认。

```json
{
    "type": "conversation.item.delete",
    "item_id": "item_xxx"
}
```

| **参数**   | **类型** | **说明**                                        |
| -------- | ------ | --------------------------------------------- |
| type     | string | **（必选）** 事件类型，固定为 `conversation.item.delete`。 |
| item\_id | string | **（必选）** 要删除的对话项 ID。                          |

## response.create

**说明**：显式触发一次模型推理。各模式下的行为如下：

- **push-to-talk 模式**：必须手动调用，需先通过 `input_audio_buffer.commit` 提交缓冲区音频或写入 `function_call_output` 后触发。当前有响应正在生成时不允许重复触发。
- **server\_vad 模式**：通常由服务端自动触发。当前无响应正在生成时，客户端也允许手动调用；有响应正在生成时不允许重复触发。
- **smart\_turn / smart\_turn\_v2 模式**：等待用户下一轮输入时允许调用。当前处于一个 turn 内时（收到 `input_audio_buffer.speech_started` 到 `response.done` 期间）不允许重复触发。

`response` 字段可选，用于覆盖本轮推理的会话默认配置。Function Calling 场景下，客户端写入 `function_call_output` 后也通过该事件触发二轮推理。

<Note>
  server\_vad / smart\_turn / smart\_turn\_v2 模式下，手动触发的推理仍可能被新语音打断。
</Note>

```json
{
    "type": "response.create",
    "response": {
        "modalities": ["audio", "text"]
    }
}
```

| **参数**              | **类型** | **说明**                                                     |
| ------------------- | ------ | ---------------------------------------------------------- |
| type                | string | **（必选）** 事件类型，固定为 `response.create`。                       |
| response            | object | （可选） 用于覆盖本轮推理的会话默认配置。不传时使用当前会话配置。                          |
| response.modalities | array  | （可选） 覆盖本轮的输出模态设置。可选值与 `session.update` 中的 `modalities` 一致。 |
| response.voice      | string | （可选） 覆盖本轮的 TTS 音色。                                         |

## response.cancel

**说明**：取消当前正在进行的推理。已输出的部分文本会写入 item 链表，服务端返回 `status=cancelled` 的 `response.done`。

若当前无进行中的推理，返回错误。

```json
{
    "type": "response.cancel"
}
```

| **参数** | **类型** | **说明**                               |
| ------ | ------ | ------------------------------------ |
| type   | string | **（必选）** 事件类型，固定为 `response.cancel`。 |
