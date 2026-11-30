> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-Audio-TTS服务端事件

> 本文介绍 Qwen-Audio-TTS 实时语音合成服务通过 WebSocket 推送给客户端的服务端事件，包括 task-started、result-generated、task-finished、task-failed 四类事件的数据结构与字段含义。

## 事件交互流程

1. 发送 [run-task](/api-reference/speech-synthesis/qwen-audio-tts/client-events#run-task) 启动并配置任务，等待 [task-started](#task-started)。
2. 收到 `task-started` 后，通过 [continue-task](/api-reference/speech-synthesis/qwen-audio-tts/client-events#continue-task) 发送文本，同时接收 [result-generated](#result-generated) 和合成音频。
3. 文本全部发送完毕后，发送 [finish-task](/api-reference/speech-synthesis/qwen-audio-tts/client-events#finish-task)，继续接收剩余结果和音频，直到收到 [task-finished](#task-finished)；任务失败时返回 [task-failed](#task-failed)。

`result-generated` 返回句子元信息，音频数据通过独立通道传输：WebSocket 使用二进制帧，AOQ 使用 Audio Track。连接、鉴权和音频传输方式请参见 [WebSocket API](/api-reference/speech-synthesis/qwen-audio-tts/websocket-api) 或 [AOQ 接入](/api-reference/speech-synthesis/qwen-audio-tts/aoq-access)。

## task-started

任务启动成功，是客户端开始发送待合成文本的信号。

<Tip>
  **收到 `task-started` 后才能发送 `continue-task`。** `run-task` 只用于启动和配置任务，待合成文本通过 `continue-task` 发送。
</Tip>

<CodeGroup>
  ```json 请求：run-task expandable
  {
    "header": {
      "action": "run-task",
      "task_id": "a39861ca-2fd0-4d6e-a75c-79aa66a5c2d6",
      "streaming": "duplex"
    },
    "payload": {
      "input": {},
      "task_group": "audio",
      "task": "tts",
      "function": "SpeechSynthesizer",
      "model": "qwen-audio-3.1-tts-flash",
      "parameters": {
        "text_type": "PlainText",
        "voice": "longanhuan_v3.1",
        "format": "mp3",
        "sample_rate": 22050
      }
    }
  }
  ```

  ```json 返回：task-started expandable
  {
    "header": {
      "task_id": "a39861ca-2fd0-4d6e-a75c-79aa66a5c2d6",
      "task_uuid": "cc20c8fbbe9a4553be4e2efb2c37a913",
      "event": "task-started",
      "attributes": {}
    },
    "payload": {}
  }
  ```
</CodeGroup>

| **参数**          | **类型** | **说明**                   |
| --------------- | ------ | ------------------------ |
| header.task\_id | string | 客户端生成的任务 ID。             |
| header.event    | string | 事件类型，固定为 `task-started`。 |
| payload         | object | 无内容，为空对象。                |

## result-generated

返回句子元信息，包括句子开始、音频数据块标记和句子结束。

<Tip>
  **`sentence-end` 只表示当前句子合成结束，不表示整个任务结束。** 任务结束以 `task-finished` 为准。音频通过 WebSocket 二进制帧或 AOQ Audio Track 返回。
</Tip>

以下示例在启动任务时已设置 `word_timestamp_enabled=true`。

<CodeGroup>
  ```json 请求：continue-task expandable
  {
    "header": {
      "action": "continue-task",
      "task_id": "c67b3308-1737-4bfe-8292-6961cfa67bbe",
      "streaming": "duplex"
    },
    "payload": {
      "input": {
        "text": "你好，欢迎使用语音合成。"
      }
    }
  }
  ```

  ```json 返回：sentence-begin expandable
  {
    "header": {
      "task_id": "c67b3308-1737-4bfe-8292-6961cfa67bbe",
      "event": "result-generated",
      "attributes": {
        "x-dashscope-inner-response-type": "ws"
      }
    },
    "payload": {
      "output": {
        "sentence": {
          "index": 0,
          "words": [
            {
              "text": "你",
              "begin_index": 0,
              "end_index": 1,
              "begin_time": 80,
              "end_time": 240
            },
            {
              "text": "好",
              "begin_index": 1,
              "end_index": 2,
              "begin_time": 240,
              "end_time": 320
            },
            {
              "text": "，",
              "begin_index": 2,
              "end_index": 3,
              "begin_time": 320,
              "end_time": 640
            },
            {
              "text": "欢",
              "begin_index": 3,
              "end_index": 4,
              "begin_time": 720,
              "end_time": 960
            },
            {
              "text": "迎",
              "begin_index": 4,
              "end_index": 5,
              "begin_time": 960,
              "end_time": 1120
            },
            {
              "text": "使",
              "begin_index": 5,
              "end_index": 6,
              "begin_time": 1120,
              "end_time": 1200
            },
            {
              "text": "用",
              "begin_index": 6,
              "end_index": 7,
              "begin_time": 1200,
              "end_time": 1360
            },
            {
              "text": "语",
              "begin_index": 7,
              "end_index": 8,
              "begin_time": 1360,
              "end_time": 1520
            },
            {
              "text": "音",
              "begin_index": 8,
              "end_index": 9,
              "begin_time": 1520,
              "end_time": 1680
            }
          ]
        },
        "type": "sentence-begin",
        "original_text": "你好，欢迎使用语音合成。",
        "normalized_text": "你好，欢迎使用语音合成。"
      }
    }
  }
  ```

  ```json 返回：sentence-synthesis expandable
  {
    "header": {
      "task_id": "c67b3308-1737-4bfe-8292-6961cfa67bbe",
      "event": "result-generated",
      "attributes": {
        "x-dashscope-inner-response-type": "ws"
      }
    },
    "payload": {
      "output": {
        "sentence": {
          "index": 0,
          "words": [
            {
              "text": "你",
              "begin_index": 0,
              "end_index": 1,
              "begin_time": 80,
              "end_time": 240
            },
            {
              "text": "好",
              "begin_index": 1,
              "end_index": 2,
              "begin_time": 240,
              "end_time": 320
            },
            {
              "text": "，",
              "begin_index": 2,
              "end_index": 3,
              "begin_time": 320,
              "end_time": 640
            },
            {
              "text": "欢",
              "begin_index": 3,
              "end_index": 4,
              "begin_time": 720,
              "end_time": 960
            },
            {
              "text": "迎",
              "begin_index": 4,
              "end_index": 5,
              "begin_time": 960,
              "end_time": 1120
            },
            {
              "text": "使",
              "begin_index": 5,
              "end_index": 6,
              "begin_time": 1120,
              "end_time": 1200
            },
            {
              "text": "用",
              "begin_index": 6,
              "end_index": 7,
              "begin_time": 1200,
              "end_time": 1360
            },
            {
              "text": "语",
              "begin_index": 7,
              "end_index": 8,
              "begin_time": 1360,
              "end_time": 1520
            },
            {
              "text": "音",
              "begin_index": 8,
              "end_index": 9,
              "begin_time": 1520,
              "end_time": 1680
            }
          ]
        },
        "type": "sentence-synthesis"
      }
    }
  }
  ```

  ```json 返回：sentence-end expandable
  {
    "header": {
      "task_id": "c67b3308-1737-4bfe-8292-6961cfa67bbe",
      "event": "result-generated",
      "attributes": {
        "x-dashscope-inner-response-type": "ws"
      }
    },
    "payload": {
      "output": {
        "sentence": {
          "index": 0,
          "words": [
            {
              "text": "你",
              "begin_index": 0,
              "end_index": 1,
              "begin_time": 80,
              "end_time": 240
            },
            {
              "text": "好",
              "begin_index": 1,
              "end_index": 2,
              "begin_time": 240,
              "end_time": 320
            },
            {
              "text": "，",
              "begin_index": 2,
              "end_index": 3,
              "begin_time": 320,
              "end_time": 640
            },
            {
              "text": "欢",
              "begin_index": 3,
              "end_index": 4,
              "begin_time": 720,
              "end_time": 960
            },
            {
              "text": "迎",
              "begin_index": 4,
              "end_index": 5,
              "begin_time": 960,
              "end_time": 1120
            },
            {
              "text": "使",
              "begin_index": 5,
              "end_index": 6,
              "begin_time": 1120,
              "end_time": 1200
            },
            {
              "text": "用",
              "begin_index": 6,
              "end_index": 7,
              "begin_time": 1200,
              "end_time": 1360
            },
            {
              "text": "语",
              "begin_index": 7,
              "end_index": 8,
              "begin_time": 1360,
              "end_time": 1520
            },
            {
              "text": "音",
              "begin_index": 8,
              "end_index": 9,
              "begin_time": 1520,
              "end_time": 1680
            },
            {
              "text": "合",
              "begin_index": 9,
              "end_index": 10,
              "begin_time": 1680,
              "end_time": 1920
            },
            {
              "text": "成。",
              "begin_index": 10,
              "end_index": 11,
              "begin_time": 1920,
              "end_time": 2080
            }
          ]
        },
        "type": "sentence-end",
        "original_text": "你好，欢迎使用语音合成。",
        "normalized_text": "你好，欢迎使用语音合成。"
      },
      "usage": {
        "input_tokens": 12,
        "output_tokens": 29,
        "total_tokens": 41,
        "characters": 22
      }
    }
  }
  ```
</CodeGroup>

| **参数**                                     | **类型**  | **说明**                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ------------------------------------------ | ------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| header.task\_id                            | string  | 客户端生成的任务 ID。                                                                                                                                                                                                                                                                                                                                                                                                                             |
| header.event                               | string  | 事件类型，固定为 `result-generated`。                                                                                                                                                                                                                                                                                                                                                                                                             |
| payload.output                             | object  | 输出信息。                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| payload.output.type                        | string  | 子事件类型，取值： <ul><li>`sentence-begin`：句子开始，返回待合成的文本内容</li><li>`sentence-synthesis`：标识音频数据块，每个事件后立即通过 WebSocket binary 通道传输一个音频数据帧</li><li>`sentence-end`：句子结束，返回文本内容和用量信息（`usage`）</li></ul>                                                                                                                                                                                                                                                |
| payload.output.sentence.index              | integer | 句子编号，从 0 开始。                                                                                                                                                                                                                                                                                                                                                                                                                             |
| payload.output.sentence.words              | array   | 字级别时间戳信息数组。                                                                                                                                                                                                                                                                                                                                                                                                                              |
| payload.output.sentence.words.text         | string  | 字的文本内容。                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| payload.output.sentence.words.begin\_index | integer | 字在句子中的开始位置索引，从 0 开始。                                                                                                                                                                                                                                                                                                                                                                                                                     |
| payload.output.sentence.words.end\_index   | integer | 字在句子中的结束位置索引，从 1 开始。                                                                                                                                                                                                                                                                                                                                                                                                                     |
| payload.output.sentence.words.begin\_time  | integer | 字对应音频的开始时间戳，单位：毫秒。                                                                                                                                                                                                                                                                                                                                                                                                                       |
| payload.output.sentence.words.end\_time    | integer | 字对应音频的结束时间戳，单位：毫秒。                                                                                                                                                                                                                                                                                                                                                                                                                       |
| payload.output.original\_text              | string  | 分句后的句子文本内容。                                                                                                                                                                                                                                                                                                                                                                                                                              |
| payload.usage                              | object  | <a id="usage-fields" /> 计费用量，在 `sentence-end` 事件中返回。 **说明：** <ul><li>`usage` 表示当前任务的累计用量，**不要将各事件中的 `usage` 相加**。任务完成后，以 `task-finished` 中的最终累计用量为准。</li><li>`qwen-audio-3.1-tts-flash`：按输入和输出 Token 计费，用量分别对应 `input_tokens` 和 `output_tokens`，合计见 `total_tokens`。</li><li>`qwen-audio-3.1-tts-plus`：按字符计费（`characters`），同时返回上述 Token 统计字段。</li><li>`qwen-audio-3.0-tts-plus`、`qwen-audio-3.0-tts-flash`：按字符计费（`characters`）。</li></ul> |
| payload.usage.input\_tokens                | integer | 本次请求的输入 Token 数。                                                                                                                                                                                                                                                                                                                                                                                                                         |
| payload.usage.output\_tokens               | integer | 本次请求的输出 Token 数。                                                                                                                                                                                                                                                                                                                                                                                                                         |
| payload.usage.total\_tokens                | integer | 输入和输出 Token 数之和。                                                                                                                                                                                                                                                                                                                                                                                                                         |
| payload.usage.characters                   | integer | 累计计费字符数。                                                                                                                                                                                                                                                                                                                                                                                                                                 |

## task-finished

服务端返回 `task-finished` 事件，标志任务已结束。客户端可以关闭 WebSocket 连接或复用连接开启新任务。

<CodeGroup>
  ```json 请求：finish-task expandable
  {
    "header": {
      "action": "finish-task",
      "task_id": "a39861ca-2fd0-4d6e-a75c-79aa66a5c2d6",
      "streaming": "duplex"
    },
    "payload": {
      "input": {}
    }
  }
  ```

  ```json 返回：task-finished expandable
  {
    "header": {
      "task_id": "a39861ca-2fd0-4d6e-a75c-79aa66a5c2d6",
      "event": "task-finished",
      "attributes": {
        "x-dashscope-inner-response-type": "ws"
      }
    },
    "payload": {
      "output": {},
      "usage": {
        "input_tokens": 12,
        "output_tokens": 29,
        "total_tokens": 41,
        "characters": 22
      }
    }
  }
  ```
</CodeGroup>

| **参数**          | **类型** | **说明**                                                               |
| --------------- | ------ | -------------------------------------------------------------------- |
| header.task\_id | string | 客户端生成的任务 ID。                                                         |
| header.event    | string | 事件类型，固定为 `task-finished`。                                            |
| payload.usage   | object | 字段含义与 <Link href="#usage-fields">result-generated 的 usage</Link> 相同。 |

## task-failed

当任务失败时，服务端返回 `task-failed` 事件。客户端需要关闭 WebSocket 连接并处理错误。

以下示例使用不支持的音频格式；任务启动后发送文本，服务端随后返回错误。错误码和错误信息随失败原因而变化。

<CodeGroup>
  ```json 请求：run-task expandable
  {
    "header": {
      "action": "run-task",
      "task_id": "7b091c3c-4b35-4c54-9b22-250749ce1b74",
      "streaming": "duplex"
    },
    "payload": {
      "input": {},
      "task_group": "audio",
      "task": "tts",
      "function": "SpeechSynthesizer",
      "model": "qwen-audio-3.1-tts-flash",
      "parameters": {
        "text_type": "PlainText",
        "voice": "longanhuan_v3.1",
        "format": "invalid-format",
        "sample_rate": 22050
      }
    }
  }
  ```

  ```json 返回：task-failed expandable
  {
    "header": {
      "task_id": "7b091c3c-4b35-4c54-9b22-250749ce1b74",
      "event": "task-failed",
      "error_code": "InvalidParameter",
      "error_message": "Request format is invalid!"
    },
    "payload": {}
  }
  ```
</CodeGroup>

| **参数**                | **类型** | **说明**                  |
| --------------------- | ------ | ----------------------- |
| header.task\_id       | string | 客户端生成的任务 ID。            |
| header.event          | string | 事件类型，固定为 `task-failed`。 |
| header.error\_code    | string | 错误码。                    |
| header.error\_message | string | 具体错误信息。                 |
