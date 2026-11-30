> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 实时语音识别（Fun-ASR-Realtime）客户端事件

> 本文介绍 Fun-ASR-Realtime 实时语音识别服务中客户端通过 WebSocket 发送给服务端的客户端事件，包括 run-task（启动任务）、finish-task（结束任务）等指令的数据结构与字段含义。

## run-task

启动语音识别任务，设置模型、音频格式、采样率等参数。

**发送时机**：建立 WebSocket 连接后立即发送。

**响应事件**：服务端返回 `task-started` 事件后才能发送音频。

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
          "model": "fun-asr-realtime",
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
          "model": "fun-asr-realtime",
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
</CodeGroup>

| **参数**                                             | **类型**         | **说明**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| -------------------------------------------------- | -------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| header                                             | object         | **（必选）**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| header.action                                      | string         | **（必选）** 指令类型，固定为 `run-task`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| header.task\_id                                    | string         | **（必选）** 客户端生成的任务 ID（UUID 格式），用于关联后续事件。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| header.streaming                                   | string         | **（必选）** 固定为 `duplex`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| payload                                            | object         | **（必选）**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| payload.task\_group                                | string         | **（必选）** 任务组，固定为 `audio`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| payload.task                                       | string         | **（必选）** 任务类型，固定为 `asr`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| payload.function                                   | string         | **（必选）** 功能类型。固定为`recognition`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| payload.model                                      | string         | **（必选）** 模型名称。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| payload.input                                      | object         | **（必选）** 输入对象。不携带上下文时传入`{}`。 **提示：** 仅 `fun-asr-realtime` 模型支持上下文。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| payload.input.context                              | array(object)  | （可选） 对话上下文，用于辅助识别、提升专有词汇的识别准确率。使用方法详见[上下文增强](/developer-guides/speech/improve-recognition-accuracy#ctx_enhance_h2)。 **提示：** 上下文消息（`input_text` 和 `text` 类型）各最多 5 条，超出时保留最近的 5 条。每轮上下文文本总长度（`user` 和 `assistant` 的 `text` 字段长度之和）不超过 400 个字符（按字符数计算，每个字符计为 1），超出部分从末尾截断。 **提示：** 携带上下文时，`context` 中的消息顺序有要求：上下文消息必须按对话轮次排列，每轮中 `user`（`input_text` 类型）必须在对应的 `assistant`（`text` 类型）之前。                                                                                                                                                                                                                                                                                                                                                                                       |
| payload.input.context.role                         | string         | **（必选）** 消息角色。取值范围： <ul><li>`user`：前几轮用户语音的识别结果或领域相关的词表。</li><li>`assistant`：前几轮大语言模型的回复内容。</li></ul>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| payload.input.context.content                      | array(object)  | **（必选）** 消息内容列表。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| payload.input.context.content.type                 | string         | **（必选）** 内容类型。取值范围： <ul><li>`input_text`：前几轮用户语音的识别结果或领域相关的词表（role 为 user 时使用），需同时传入 `text` 字段。</li><li>`text`：前几轮大语言模型的回复内容（role 为 assistant 时使用），需同时传入 `text` 字段。</li></ul>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| payload.input.context.content.text                 | string         | **（必选）** 文本内容。当 `type` 为 `input_text` 时，填入前几轮用户语音的识别结果或领域相关的词表；当 `type` 为 `text` 时，填入前几轮大语言模型的回复内容。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| payload.parameters                                 | object         | **（必选）** 语音识别参数。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| payload.parameters.format                          | string         | **（必选）** 音频格式。 取值范围： <ul><li>`pcm`</li><li>`wav`</li><li>`mp3`</li><li>`opus`</li><li>`speex`</li><li>`aac`</li><li>`amr`</li></ul> **提示：** opus/speex：必须使用Ogg封装； wav：必须为PCM编码； amr：仅支持AMR-NB类型。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| payload.parameters.sample\_rate                    | integer        | **（必选）** 采样率（Hz）。 取值范围：8k模型仅支持 8000 Hz，其他模型支持任意采样率。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| payload.parameters.vocabulary\_id                  | string         | （可选） 预编译热词列表 ID。 需预先调用创建热词列表接口生成，识别时传入该 ID 即可使用列表中的热词。 适用于词汇已知且相对稳定、需要跨请求复用同一词表的场景。 使用方法请参见[预编译热词](/developer-guides/speech/improve-recognition-accuracy#预编译热词)。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| payload.parameters.language\_hints                 | array\[string] | （可选） 待识别音频语种。无默认值，不设置时模型自动识别。 仅支持设置 1 个值，设置多个时仅第一个生效。 <ul><li>fun-asr-realtime：</li></ul> <ul><li>zh: 中文</li><li>en: 英文</li><li>ja: 日语</li><li>ko：韩语</li><li>vi：越南语</li><li>th：泰语</li><li>id：印尼语</li><li>ms：马来语</li><li>tl：菲律宾语</li><li>hi：印地语</li><li>ar：阿拉伯语</li><li>fr：法语</li><li>de：德语</li><li>es：西班牙语</li><li>pt：葡萄牙语</li><li>ru：俄语</li><li>it：意大利语</li><li>nl：荷兰语</li><li>sv：瑞典语</li><li>da：丹麦语</li><li>fi：芬兰语</li><li>no：挪威语</li><li>el：希腊语</li><li>pl：波兰语</li><li>cs：捷克语</li><li>hu：匈牙利语</li><li>ro：罗马尼亚语</li><li>bg：保加利亚语</li><li>hr：克罗地亚语</li><li>sk：斯洛伐克语</li><li>fun-asr-realtime-2026-02-28：</li></ul> <ul><li>zh: 中文</li><li>en: 英文</li><li>ja: 日语</li><li>fun-asr-flash-8k-realtime、fun-asr-flash-8k-realtime-2026-01-28：</li></ul> <ul><li>zh: 中文</li></ul> |
| payload.parameters.max\_sentence\_silence          | integer        | （可选） VAD 断句静音阈值（ms）。当一段语音后的静音时长超过该阈值时，系统会判定该句子已结束。 默认值：1300。 取值范围：\[200, 6000]。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| payload.parameters.multi\_threshold\_mode\_enabled | boolean        | （可选） 是否启用多阈值模式。启用后可防止 VAD 断句切割过长。 默认值：false。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| payload.parameters.heartbeat                       | boolean        | （可选） 是否启用心跳包。 默认值：false。 <ul><li>true：在持续发送静音音频的情况下，可保持与服务端的连接不中断。</li><li>false（默认）：即使持续发送静音音频，连接也将在一定时间后因超时而断开。</li></ul> 静音音频指的是在音频文件或数据流中没有声音信号的内容。静音音频可以通过多种方法生成，例如使用音频编辑软件如Audacity或Adobe Audition，或者通过命令行工具如FFmpeg。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| payload.parameters.speech\_noise\_threshold        | float          | （可选） 语音与噪音的判定阈值，用于调整语音活动检测（VAD）的灵敏度。 取值范围：\[-1.0, 1.0]。 取值说明： <ul><li>取值越接近 -1：降低噪音判定阈值，噪音被识别为语音的概率增大，可能导致更多噪音被转写</li><li>取值越接近 +1：提高噪音判定阈值，语音被误判为噪音的概率增大，可能导致部分语音被过滤</li></ul> 此参数为高级配置参数，调整可能显著影响识别效果，建议： <ul><li>调整前充分测试验证效果</li><li>根据实际音频环境小幅度调整（建议步长 0.1）</li></ul>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| payload.parameters.special\_word\_filter           | string         | （可选） 敏感词过滤规则，用于将识别结果中的指定词汇替换为等长的星号，或从结果中移除。值为规则对象序列化后的 JSON 字符串。最多可设置 32 个敏感词；未传入该参数时不进行过滤。 <ul><li>`filter_with_signed.word_list`：字符串数组。匹配的词替换为等长的星号。</li><li>`filter_with_empty.word_list`：字符串数组。匹配的词从结果中移除。</li><li>`system_reserved_filter`：布尔值，默认 `false`。控制是否使用系统预置词表；自定义的替换、移除规则分别由上述两个列表配置。</li></ul>                                                                                                                                                                                                                                                                                                                                                                                                                                                               |

以下示例将识别结果中的“项目”替换为等长星号，并将“报告”从结果中移除：

```json
{
  "special_word_filter": "{\"filter_with_signed\":{\"word_list\":[\"项目\"]},\"filter_with_empty\":{\"word_list\":[\"报告\"]},\"system_reserved_filter\":false}"
}
```

## finish-task

通知服务端音频发送完毕，请求结束任务。

**发送时机**：所有音频数据发送完毕后。

**响应事件**：服务端返回 `task-finished` 事件。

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

| **参数**           | **类型** | **说明**                                                        |
| ---------------- | ------ | ------------------------------------------------------------- |
| header           | object | **（必选）**                                                      |
| header.action    | string | **（必选）** 指令类型，固定为 `finish-task`。                              |
| header.task\_id  | string | **（必选）** 客户端生成的任务 ID（UUID 格式），需与`run-task`事件中的 task\_id 保持一致。 |
| header.streaming | string | **（必选）** 固定为 `duplex`。                                        |
| payload          | object | **（必选）**                                                      |
| payload.input    | object | **（必选）** 固定为`{}`。                                             |
