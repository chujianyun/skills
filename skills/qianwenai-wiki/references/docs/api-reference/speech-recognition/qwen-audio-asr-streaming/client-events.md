> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-Audio-ASR-Streaming客户端事件

> Qwen-Audio-ASR-Streaming 客户端事件参考，介绍 run-task、finish-task 的字段、发送顺序及对应服务端事件。

## 事件交互流程

1. 发送 [run-task](/api-reference/speech-recognition/qwen-audio-asr-streaming/client-events#run-task)，收到 [task-started](/api-reference/speech-recognition/qwen-audio-asr-streaming/server-events#task-started) 后开始发送音频。
2. 持续发送音频，同时接收 [result-generated](/api-reference/speech-recognition/qwen-audio-asr-streaming/server-events#result-generated)。
3. 音频发送完毕后发送 [finish-task](/api-reference/speech-recognition/qwen-audio-asr-streaming/client-events#finish-task)，继续接收结果，直到收到 [task-finished](/api-reference/speech-recognition/qwen-audio-asr-streaming/server-events#task-finished)；任务失败时返回 [task-failed](/api-reference/speech-recognition/qwen-audio-asr-streaming/server-events#task-failed)。

音频数据不通过 `run-task` 发送：WebSocket 使用二进制帧，AOQ 使用 Audio Track。连接、鉴权和音频传输方式请参见 [WebSocket API](/api-reference/speech-recognition/qwen-audio-asr-streaming/websocket-api) 或 [AOQ 接入](/api-reference/speech-recognition/qwen-audio-asr-streaming/aoq-access)。

## run-task

建立连接后，客户端发送 `run-task` 事件，启动语音识别任务并设置模型、音频格式、采样率等参数。

<Tip>
  **收到 `task-started` 后才能发送音频。** `run-task` 仅用于启动和配置任务，不携带音频数据。
</Tip>

<CodeGroup>
  ```json 基本请求 expandable
  {
      "header": {
          "action": "run-task",
          "task_id": "2bf83b9a-baeb-4fda-8d9a-xxxxxxxxxxxx",
          "streaming": "duplex"
      },
      "payload": {
          "task_group": "audio",
          "task": "asr",
          "function": "recognition",
          "model": "qwen-audio-3.1-asr-flash-streaming",
          "parameters": {
              "format": "pcm",
              "sample_rate": 16000
          },
          "input": {}
      }
  }
  ```

  ```json 携带上下文 expandable
  {
      "header": {
          "action": "run-task",
          "task_id": "2bf83b9a-baeb-4fda-8d9a-xxxxxxxxxxxx",
          "streaming": "duplex"
      },
      "payload": {
          "task_group": "audio",
          "task": "asr",
          "function": "recognition",
          "model": "qwen-audio-3.1-asr-flash-streaming",
          "parameters": {
              "format": "pcm",
              "sample_rate": 16000
          },
          "input": {
              "context": [
                  {
                      "role": "user",
                      "content": [
                          {
                              "type": "input_text",
                              "text": "你好啊"
                          }
                      ]
                  },
                  {
                      "role": "assistant",
                      "content": [
                          {
                              "type": "text",
                              "text": "你好啊，我是通义千问，有什么可以帮助你的？"
                          }
                      ]
                  }
              ]
          }
      }
  }
  ```

  ```json 即时热词 expandable
  {
      "header": {
          "action": "run-task",
          "task_id": "2bf83b9a-baeb-4fda-8d9a-xxxxxxxxxxxx",
          "streaming": "duplex"
      },
      "payload": {
          "task_group": "audio",
          "task": "asr",
          "function": "recognition",
          "model": "qwen-audio-3.1-asr-flash-streaming",
          "parameters": {
              "format": "pcm",
              "sample_rate": 16000,
              "vocabulary": {"张三": 5, "李四": 5}
          },
          "input": {}
      }
  }
  ```
</CodeGroup>

服务端返回 `task-started` 事件，表示任务已启动，可以开始发送音频：

```json title="返回：task-started"
{
  "header": {
    "task_id": "3756efcf-8388-41c8-832a-9a70bf046f55",
    "task_uuid": "69dc7ec7af9a40118edc548ac3f3d2b4",
    "event": "task-started",
    "attributes": {}
  },
  "payload": {}
}
```

| **参数**                                             | **类型**         | **说明**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| -------------------------------------------------- | -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| header                                             | object         | **（必选）**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| header.action                                      | string         | **（必选）** 指令类型，固定为 `run-task`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| header.task\_id                                    | string         | **（必选）** 客户端生成的任务 ID（UUID 格式），用于关联后续事件。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| header.streaming                                   | string         | **（必选）** 固定为 `duplex`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| payload                                            | object         | **（必选）**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| payload.task\_group                                | string         | **（必选）** 任务组，固定为 `audio`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| payload.task                                       | string         | **（必选）** 任务类型，固定为 `asr`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| payload.function                                   | string         | **（必选）** 功能类型。固定为`recognition`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| payload.model                                      | string         | **（必选）** 模型名称。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| payload.input                                      | object         | **（必选）** 输入对象。不携带上下文时传入`{}`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| payload.input.context                              | array(object)  | （可选） 对话上下文，用于辅助识别、提升专有词汇的识别准确率。使用方法详见[上下文增强](/developer-guides/speech/improve-recognition-accuracy#ctx_enhance_h2)。 **提示：** 上下文消息（`input_text` 和 `text` 类型）各最多 5 条，超出时保留最近的 5 条。每轮上下文文本总长度（`user` 和 `assistant` 的 `text` 字段长度之和）不超过 400 个字符（按字符数计算，每个字符计为 1），超出部分从末尾截断。 **提示：** 携带上下文时，`context` 中的消息顺序有要求：上下文消息必须按对话轮次排列，每轮中 `user`（`input_text` 类型）必须在对应的 `assistant`（`text` 类型）之前。                                                                                                                                                       |
| payload.input.context.role                         | string         | **（必选）** 消息角色。取值范围： <ul><li>`user`：前几轮用户语音的识别结果或领域相关的词表。</li><li>`assistant`：前几轮大语言模型的回复内容。</li></ul>                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| payload.input.context.content                      | array(object)  | **（必选）** 消息内容列表。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| payload.input.context.content.type                 | string         | **（必选）** 内容类型。取值范围： <ul><li>`input_text`：前几轮用户语音的识别结果或领域相关的词表（role 为 user 时使用），需同时传入 `text` 字段。</li><li>`text`：前几轮大语言模型的回复内容（role 为 assistant 时使用），需同时传入 `text` 字段。</li></ul>                                                                                                                                                                                                                                                                                                                                                               |
| payload.input.context.content.text                 | string         | **（必选）** 文本内容。当 `type` 为 `input_text` 时，填入前几轮用户语音的识别结果或领域相关的词表；当 `type` 为 `text` 时，填入前几轮大语言模型的回复内容。                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| payload.parameters                                 | object         | **（必选）** 语音识别参数。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| payload.parameters.keep\_dialect                   | boolean        | （可选） **说明：** 仅适用于 `qwen-audio-3.1-asr-flash-streaming`。 是否保留方言表达，默认值为 `false`。`false`：将方言转写为普通话文本；`true`：保留方言表达。                                                                                                                                                                                                                                                                                                                                                                                                                            |
| payload.parameters.vad\_model                      | string         | （可选） **说明：** 仅适用于 `qwen-audio-3.1-asr-flash-streaming`。 VAD 模型，默认值为 `far_field_meeting_16k`。 <ul><li>`near_meeting_16k`：适用于说话人与麦克风距离较近的拾音场景，例如使用耳麦的客服通话、手持手机的 App 语音输入。</li><li>`far_field_meeting_16k`：适用于说话人与麦克风距离较远的拾音场景，例如智能音箱语音交互、会议室集中拾音和车载免提语音交互。</li></ul>                                                                                                                                                                                                                                                                          |
| payload.parameters.format                          | string         | **（必选）** 音频格式。 取值范围： <ul><li>`pcm`</li><li>`wav`</li><li>`mp3`</li><li>`opus`</li><li>`speex`</li><li>`aac`</li><li>`amr`</li></ul> **提示：** opus/speex：必须使用Ogg封装； wav：必须为PCM编码； amr：仅支持AMR-NB类型。                                                                                                                                                                                                                                                                                                                                            |
| payload.parameters.sample\_rate                    | integer        | **（必选）** 采样率（Hz），支持任意采样率。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| payload.parameters.vocabulary\_id                  | string         | （可选） 预编译热词列表 ID。 需预先调用创建热词列表接口生成，识别时传入该 ID 即可使用列表中的热词。 适用于词汇已知且相对稳定、需要跨请求复用同一词表的场景。 使用方法请参见[预编译热词](/developer-guides/speech/improve-recognition-accuracy#预编译热词)。                                                                                                                                                                                                                                                                                                                                                                            |
| payload.parameters.vocabulary                      | object         | （可选） 即时热词。 以键值对形式传入，键为热词文本（`string`），值为热词权重（`integer`），无需预先创建热词列表。权重取值范围为 \[1, 5] 或 50：取 \[1, 5] 时值越大模型越倾向输出该词；取 50 时为超级热词，召回率大幅提升，但超级热词数量最多不超过 50 个。 适用于临时性、会话级别的热词优化。 与预编译热词同时配置时，系统会合并两类热词；合并后超过 2000 个时，随机选择 2000 个使用。使用方法请参见[即时热词](/developer-guides/speech/improve-recognition-accuracy#即时热词)。                                                                                                                                                                                                                                        |
| payload.parameters.language\_hints                 | array\[string] | （可选） 待识别音频语种。无默认值，不设置时模型自动识别。 最多支持设置 4 个值，超出时仅前 4 个生效。 <ul><li>zh: 中文</li><li>en: 英文</li><li>ja: 日语</li><li>ko：韩语</li><li>vi：越南语</li><li>th：泰语</li><li>id：印尼语</li><li>ms：马来语</li><li>tl：菲律宾语</li><li>hi：印地语</li><li>ar：阿拉伯语</li><li>fr：法语</li><li>de：德语</li><li>es：西班牙语</li><li>pt：葡萄牙语</li><li>ru：俄语</li><li>it：意大利语</li><li>nl：荷兰语</li><li>sv：瑞典语</li><li>da：丹麦语</li><li>fi：芬兰语</li><li>no：挪威语</li><li>el：希腊语</li><li>pl：波兰语</li><li>cs：捷克语</li><li>hu：匈牙利语</li><li>ro：罗马尼亚语</li><li>bg：保加利亚语</li><li>hr：克罗地亚语</li><li>sk：斯洛伐克语</li></ul> |
| payload.parameters.max\_sentence\_silence          | integer        | （可选） VAD 断句静音阈值（ms）。当一段语音后的静音时长超过该阈值时，系统会判定该句子已结束。 默认值：800。 取值范围：\[200, 6000]。                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| payload.parameters.multi\_threshold\_mode\_enabled | boolean        | （可选） 是否启用多阈值模式。启用后可防止 VAD 断句切割过长。 默认值：false。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| payload.parameters.heartbeat                       | boolean        | （可选） 是否启用心跳包。 默认值：false。 <ul><li>true：在持续发送静音音频的情况下，可保持与服务端的连接不中断。</li><li>false（默认）：即使持续发送静音音频，连接也将在一定时间后因超时而断开。</li></ul> 静音音频指的是在音频文件或数据流中没有声音信号的内容。静音音频可以通过多种方法生成，例如使用音频编辑软件如Audacity或Adobe Audition，或者通过命令行工具如FFmpeg。                                                                                                                                                                                                                                                                                                                  |
| payload.parameters.speech\_noise\_threshold        | float          | （可选） 语音与噪音的判定阈值，用于调整语音活动检测（VAD）的灵敏度。 取值范围：\[-1.0, 1.0]。 取值说明： <ul><li>取值越接近 -1：降低噪音判定阈值，噪音被识别为语音的概率增大，可能导致更多噪音被转写</li><li>取值越接近 +1：提高噪音判定阈值，语音被误判为噪音的概率增大，可能导致部分语音被过滤</li></ul> 此参数为高级配置参数，调整可能显著影响识别效果，建议： <ul><li>调整前充分测试验证效果</li><li>根据实际音频环境小幅度调整（建议步长 0.1）</li></ul>                                                                                                                                                                                                                                                                   |
| payload.parameters.special\_word\_filter           | string         | （可选） 敏感词过滤规则，用于将识别结果中的指定词汇替换为等长的星号，或从结果中移除。值为规则对象序列化后的 JSON 字符串。最多可设置 32 个敏感词；未传入该参数时不进行过滤。 <ul><li>`filter_with_signed.word_list`：字符串数组。匹配的词替换为等长的星号。</li><li>`filter_with_empty.word_list`：字符串数组。匹配的词从结果中移除。</li><li>`system_reserved_filter`：布尔值，默认 `false`。控制是否使用系统预置词表；自定义的替换、移除规则分别由上述两个列表配置。</li></ul>                                                                                                                                                                                                                               |

以下示例将识别结果中的“项目”替换为等长星号，并将“报告”从结果中移除：

```json
{
  "special_word_filter": "{\"filter_with_signed\":{\"word_list\":[\"项目\"]},\"filter_with_empty\":{\"word_list\":[\"报告\"]},\"system_reserved_filter\":false}"
}
```

## finish-task

所有音频数据发送完毕后，客户端发送 `finish-task` 事件，通知服务端音频发送完毕并请求结束任务。

<Tip>
  **发送 `finish-task` 后，仍需接收剩余识别结果，直到收到 `task-finished`。** `task_id` 必须与 `run-task` 中的值一致。
</Tip>

```json expandable
{
    "header": {
        "action": "finish-task",
        "task_id": "2bf83b9a-baeb-4fda-8d9a-xxxxxxxxxxxx",
        "streaming": "duplex"
    },
    "payload": {
        "input": {}
    }
}
```

服务端返回 `task-finished` 事件，表示本次任务的识别结果已全部返回：

```json title="返回：task-finished"
{
  "header": {
    "task_id": "3756efcf-8388-41c8-832a-9a70bf046f55",
    "event": "task-finished",
    "attributes": {}
  },
  "payload": {
    "output": {},
    "usage": {
      "duration": 6,
      "input_tokens": 80,
      "output_tokens": 16,
      "total_tokens": 96
    }
  }
}
```

| **参数**           | **类型** | **说明**                                                        |
| ---------------- | ------ | ------------------------------------------------------------- |
| header           | object | **（必选）**                                                      |
| header.action    | string | **（必选）** 指令类型，固定为 `finish-task`。                              |
| header.task\_id  | string | **（必选）** 客户端生成的任务 ID（UUID 格式），需与`run-task`事件中的 task\_id 保持一致。 |
| header.streaming | string | **（必选）** 固定为 `duplex`。                                        |
| payload          | object | **（必选）**                                                      |
| payload.input    | object | **（必选）** 固定为`{}`。                                             |
