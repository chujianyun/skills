> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-Audio-ASR-Filetrans HTTP API

> 异步提交录音文件转写任务，查询任务状态，并下载包含转写文本和时间戳的 JSON 结果文件。

## 提交任务

提交语音识别任务。该接口异步返回，业务侧需结合[查询任务](#查询任务)轮询任务状态。

提交任务接口：`POST https://maas.qianwenaiapi.com/api/v1/services/audio/asr/transcription`

### 请求头

| **参数**            | **类型** | **是否必选** | **说明**                                              |
| ----------------- | ------ | -------- | --------------------------------------------------- |
| Authorization     | string | 是        | 使用与请求地址对应的 API Key，格式为 `Bearer $DASHSCOPE_API_KEY`。 |
| Content-Type      | string | 是        | 请求参数的媒体类型，固定为`application/json`。                    |
| X-DashScope-Async | string | 是        | 异步任务标识。仅提交任务接口需要传入，固定为`enable`，请勿遗漏，否则无法提交任务。       |

<Note>
  调用独享部署时，如果返回 `current user api does not support asynchronous calls`，将 `X-DashScope-Async` 设为 `disable`，改用同步请求。
</Note>

### 请求参数

<Tabs>
  <Tab title="普通转写">
    ```bash
    curl "https://maas.qianwenaiapi.com/api/v1/services/audio/asr/transcription" \
      -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
      -H "Content-Type: application/json" \
      -H "X-DashScope-Async: enable" \
      --data '{
      "model": "qwen-audio-3.1-asr-flash-filetrans",
      "input": {
        "file_urls": [
          "{YOUR_AUDIO_URL}"
        ]
      },
      "parameters": {}
    }'
    ```
  </Tab>

  <Tab title="携带上下文">
    ```bash
    curl "https://maas.qianwenaiapi.com/api/v1/services/audio/asr/transcription" \
      -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
      -H "Content-Type: application/json" \
      -H "X-DashScope-Async: enable" \
      --data '{
      "model": "qwen-audio-3.1-asr-flash-filetrans",
      "input": {
        "file_urls": [
          "{YOUR_AUDIO_URL}"
        ],
        "context": [
          {
            "role": "user",
            "content": [
              {
                "type": "input_text",
                "text": "祺元项目、洛柯、璇枢系统。"
              }
            ]
          },
          {
            "role": "assistant",
            "content": [
              {
                "type": "text",
                "text": "已记录这些项目和人名。"
              }
            ]
          }
        ]
      },
      "parameters": {}
    }'
    ```
  </Tab>

  <Tab title="说话人分离">
    ```bash
    curl "https://maas.qianwenaiapi.com/api/v1/services/audio/asr/transcription" \
      -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
      -H "Content-Type: application/json" \
      -H "X-DashScope-Async: enable" \
      --data '{
      "model": "qwen-audio-3.1-asr-flash-filetrans",
      "input": {
        "file_urls": [
          "{YOUR_AUDIO_URL}"
        ]
      },
      "parameters": {
        "diarization_enabled": true
      }
    }'
    ```
  </Tab>
</Tabs>

| **参数**                           | **类型**          | **是否必选** | **说明**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| -------------------------------- | --------------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| model                            | string          | 是        | 模型名称。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| input                            | object          | 是        | 输入参数对象。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| input.file\_urls                 | array\[string]  | 是        | 音视频文件 URL 列表，每次提交一个 HTTP 或 HTTPS URL。支持的格式、大小和时长见[音频规格](/developer-guides/speech/speech-to-text-models#音频规格)。生产、高并发和压测场景建议使用阿里云 OSS 等稳定存储提供的文件 URL。**（不推荐使用）** 仅 HTTP API 支持文件上传接口生成的临时 `oss://` URL。使用时，将请求头 `X-DashScope-OssResourceResolve` 设为 `enable`。临时 URL 有效期为 48 小时，上传凭证接口限流为 100 QPS，不支持扩容。                                                                                                                                                                                                                                                                                                                                                        |
| input.context                    | array\[object]  | 否        | 可选的对话上下文。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| input.context.role               | string          | 是        | 上下文消息的角色。<ul><li>`user`：提供前一轮的用户文本。</li><li>`assistant`：提供对应的模型回复。</li></ul>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| input.context.content            | array\[object]  | 是        | 消息内容列表。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| input.context.content.type       | string          | 是        | 上下文内容类型。<ul><li>`input_text`：用于 `user` 消息，在 `text` 字段中传入用户文本。</li><li>`text`：用于 `assistant` 消息，在 `text` 字段中传入模型回复。</li></ul>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| input.context.content.text       | string          | 是        | 上下文文本可提高专有词汇的识别准确率，使用方法见[上下文增强](/developer-guides/speech/improve-recognition-accuracy#ctx_enhance_h2)。根据 `type` 填写以下内容：<ul><li>`input_text`：前几轮用户语音的识别结果，或与当前音频相关的领域词表。</li><li>`text`：前几轮对话中的模型回复。</li></ul>**约束**：<ul><li>消息数量：`input_text` 和 `text` 类型的上下文消息各最多 5 条，超出时保留最近的 5 条。</li><li>文本长度：每轮 `user` 和 `assistant` 的 `text` 字段总长度不超过 400 个字符，每个字符计为 1；超出部分从末尾截断。</li><li>消息顺序：按对话轮次排列，每轮中 `user`（`input_text` 类型）必须在对应的 `assistant`（`text` 类型）之前。</li></ul>                                                                                                                                                                                           |
| parameters                       | object          | 是        | 必须传入 `parameters`；无需设置参数时传入空对象 `{}`。省略该字段会导致已提交的任务识别失败。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| parameters.channel\_id           | array\[integer] | 否        | 指定要识别的音轨索引，从 `0` 开始。默认值为 `[0]`。例如，`[0, 1]` 表示识别前两个音轨，各音轨独立计费。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| parameters.diarization\_enabled  | boolean         | 否        | 是否启用说话人分离，默认为 `false`。设为 `true` 时，模型区分不同说话人，并在每句话的转写结果中通过 `speaker_id` 标记发言人。<br />**注意**：说话人分离仅支持单声道音频。建议音频时长不超过 2 小时，以降低识别失败或超时的风险。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| parameters.speaker\_count        | integer         | 否        | **仅在 `diarization_enabled` 为 `true` 时生效。** 预估的说话人数。可传入 `2` 至 `100` 的整数，省略时由模型自动判断。该值仅作参考，实际识别的人数可能与设定值不同。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| parameters.keep\_dialect         | boolean         | 否        | **仅适用于 `qwen-audio-3.1-asr-flash-filetrans`。** 是否保留方言表达。<ul><li>`false`：将方言转写为普通话文本（默认）。</li><li>`true`：保留方言表达。</li></ul>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| parameters.language\_hints       | array\[string]  | 否        | 设置待识别语言代码。如果无法提前确定语种，可不设置，模型会自动识别语种。最多支持设置 4 个值，超出时仅前 4 个生效。<ul><li>zh：中文</li><li>en：英文</li><li>ja：日语</li><li>ko：韩语</li><li>vi：越南语</li><li>th：泰语</li><li>id：印尼语</li><li>ms：马来语</li><li>tl：菲律宾语</li><li>hi：印地语</li><li>ar：阿拉伯语</li><li>fr：法语</li><li>de：德语</li><li>es：西班牙语</li><li>pt：葡萄牙语</li><li>ru：俄语</li><li>it：意大利语</li><li>nl：荷兰语</li><li>sv：瑞典语</li><li>da：丹麦语</li><li>fi：芬兰语</li><li>no：挪威语</li><li>el：希腊语</li><li>pl：波兰语</li><li>cs：捷克语</li><li>hu：匈牙利语</li><li>ro：罗马尼亚语</li><li>bg：保加利亚语</li><li>hr：克罗地亚语</li><li>sk：斯洛伐克语</li></ul>                                                                                                                |
| parameters.vocabulary\_id        | string          | 否        | 预编译热词列表 ID。需预先调用创建热词列表接口生成，识别时传入该 ID 即可使用列表中的热词。适用于词汇已知且相对稳定、需要跨请求复用同一词表的场景。使用方法请参见[预编译热词](/developer-guides/speech/improve-recognition-accuracy#hw_precompiled_h3)。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| parameters.vocabulary            | object          | 否        | 用[即时热词](/developer-guides/speech/improve-recognition-accuracy#hw_instant_h3)为当前请求指定词汇，无需预先创建词表。键为热词文本（`string`），值为权重（`integer`），例如 `{"祺元": 5, "洛柯": 5, "璇枢": 5}`。热词权重可取以下值：<ul><li>`1～5`：数值越大，模型越倾向于输出该词。</li><li>`50`：超级热词，可显著提高召回率，最多 50 个。</li></ul>**说明**：同时传入 `vocabulary_id` 和 `vocabulary` 时，系统会合并两类热词。合并后超过 2000 个时，随机选用 2000 个。                                                                                                                                                                                                                                                                                                                     |
| parameters.special\_word\_filter | string          | 否        | 配置需要替换或移除的词语。参数值为 JSON 字符串，包含以下字段：<ul><li>`filter_with_signed.word_list`：字符串数组，将匹配词替换为等长的 `*`。</li><li>`filter_with_empty.word_list`：字符串数组，将匹配词从结果中移除。</li><li>`system_reserved_filter`：布尔值，默认 `true`，控制是否同时使用系统预置词表；设为 `false` 时，自定义规则仍生效。</li></ul>未传入该参数时，使用系统内置的[敏感词表](https://dashscope.oss-cn-beijing.aliyuncs.com/samples/audio/paraformer/%E7%99%BE%E7%82%BC%E6%95%8F%E6%84%9F%E8%AF%8D%E5%88%97%E8%A1%A8_20230716.words.txt)，将匹配词替换为等长的 `*`。例如，以等长星号替换“测试”，并移除“开始”，参数值如下：<br />`{"special_word_filter": "{\"filter_with_signed\":{\"word_list\":[\"测试\"]},\"filter_with_empty\":{\"word_list\":[\"开始\",\"发生\"]},\"system_reserved_filter\":true}"}` |

### 响应参数

```json
{
  "output": {
    "task_id": "e5e1c28f-b60b-423f-a007-e73e92c4affe",
    "task_status": "PENDING"
  },
  "request_id": "d96ec3fc-d5e9-95d9-9be0-1f01ae5a8af6"
}
```

| **参数**              | **类型** | **说明**                      |
| ------------------- | ------ | --------------------------- |
| request\_id         | string | 本次调用的唯一标识符。                 |
| output              | object | 提交任务返回的数据。                  |
| output.task\_id     | string | 任务ID。该ID在查询任务中作为`string`传入。 |
| output.task\_status | string | 任务状态。提交成功时返回`PENDING`。      |

## 查询任务

高并发批量转写建议配置异步任务回调，收到完成通知后再用 `task_id` 查询结果。

查询任务接口：`GET https://maas.qianwenaiapi.com/api/v1/tasks/{task_id}`

<Note>
  - 主动轮询时，千问AI平台账号的总查询频率默认不超过 20 QPS。可从每个任务 2～5 秒的查询间隔开始，根据并行任务数调整。
  - 如需批量查询最近 24 小时内提交的任务，或取消 `PENDING` 状态的任务，请参见[管理异步任务](/api-reference/more/manage-asynchronous-tasks)。
</Note>

### 请求头

| **参数**        | **类型** | **是否必选** | **说明**                                              |
| ------------- | ------ | -------- | --------------------------------------------------- |
| Authorization | string | 是        | 使用与请求地址对应的 API Key，格式为 `Bearer $DASHSCOPE_API_KEY`。 |

### 请求参数

| **参数**   | **类型** | **是否必选** | **说明**                                                |
| -------- | ------ | -------- | ----------------------------------------------------- |
| task\_id | string | 是        | 提交任务时返回的 `output.task_id`，填入请求 URL 的 `{task_id}` 路径段。 |

### 响应参数

<Tabs>
  <Tab title="成功">
    ```bash
    curl "https://maas.qianwenaiapi.com/api/v1/tasks/e5e1c28f-b60b-423f-a007-e73e92c4affe" \
      -H "Authorization: Bearer $DASHSCOPE_API_KEY"
    ```

    ```json
    {
      "request_id": "b0f27e9b-5edf-985b-9d9c-b00261806e85",
      "output": {
        "task_id": "e5e1c28f-b60b-423f-a007-e73e92c4affe",
        "task_status": "SUCCEEDED",
        "submit_time": "2026-11-26 23:40:27.017",
        "scheduled_time": "2026-11-26 23:40:27.065",
        "end_time": "2026-11-26 23:40:27.788",
        "results": [
          {
            "file_url": "{YOUR_AUDIO_URL}",
            "subtask_status": "SUCCEEDED",
            "transcription_url": "https://example.com/result.json"
          }
        ]
      },
      "usage": {
        "duration": 6,
        "total_tokens": 94,
        "output_tokens": 16,
        "input_tokens": 78
      }
    }
    ```
  </Tab>

  <Tab title="失败">
    ```bash
    curl "https://maas.qianwenaiapi.com/api/v1/tasks/70c92287-64f1-4bb5-b2fb-5717ff0f5cc0" \
      -H "Authorization: Bearer $DASHSCOPE_API_KEY"
    ```

    ```json
    {
      "request_id": "a7ec39f3-becd-9927-9fac-cc0808100a00",
      "output": {
        "task_id": "70c92287-64f1-4bb5-b2fb-5717ff0f5cc0",
        "task_status": "FAILED",
        "submit_time": "2026-11-26 23:40:27.757",
        "scheduled_time": "2026-11-26 23:40:27.803",
        "end_time": "2026-11-26 23:40:28.418",
        "code": "FILE_403_FORBIDDEN",
        "message": "FILE_403_FORBIDDEN",
        "results": [
          {
            "file_url": "{YOUR_AUDIO_URL}",
            "subtask_status": "FAILED"
          }
        ]
      }
    }
    ```
  </Tab>
</Tabs>

| **参数**                            | **类型**         | **说明**                                                                                                                                                                                                                                                |
| --------------------------------- | -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| request\_id                       | string         | 本次调用的唯一标识符。                                                                                                                                                                                                                                           |
| output                            | object         | 查询任务返回的数据。                                                                                                                                                                                                                                            |
| output.task\_id                   | string         | 被查询任务的ID。                                                                                                                                                                                                                                             |
| output.task\_status               | string         | 任务状态。<ul><li>`PENDING`：排队中。</li><li>`RUNNING`：执行中。</li><li>`SUCCEEDED`：当任务包含多个子任务时，只要其中一个子任务成功，整个任务的状态就会标记为 `SUCCEEDED`。请查看 `results[].subtask_status` 判断各文件的转写状态。</li><li>`FAILED`：失败。查看 `code` 和 `message`。</li><li>`UNKNOWN`：任务不存在或状态未知。</li></ul> |
| output.submit\_time               | string         | 任务提交时间。                                                                                                                                                                                                                                               |
| output.scheduled\_time            | string         | 任务被调度执行的时间。                                                                                                                                                                                                                                           |
| output.end\_time                  | string         | 任务结束时间。                                                                                                                                                                                                                                               |
| output.results                    | array\[object] | 每个待识别音频文件对应的子任务结果列表。                                                                                                                                                                                                                                  |
| output.results.subtask\_status    | string         | 子任务状态。                                                                                                                                                                                                                                                |
| output.results.file\_url          | string         | 文件转写任务中所处理的文件URL。                                                                                                                                                                                                                                     |
| output.results.transcription\_url | string         | 成功子任务的 JSON 结果文件地址，有效期为 24 小时。下载方式和数据结构见[下载识别结果](#下载识别结果)。                                                                                                                                                                                            |
| output.results.code               | string         | 子任务失败的错误码。仅当子任务失败时返回。                                                                                                                                                                                                                                 |
| output.results.message            | string         | 子任务失败的错误信息。仅当子任务失败时返回。                                                                                                                                                                                                                                |
| output.task\_metrics              | object         | 任务整体执行情况统计。                                                                                                                                                                                                                                           |
| output.task\_metrics.TOTAL        | integer        | 子任务总数。                                                                                                                                                                                                                                                |
| output.task\_metrics.SUCCEEDED    | integer        | 成功的子任务数。                                                                                                                                                                                                                                              |
| output.task\_metrics.FAILED       | integer        | 失败的子任务数。                                                                                                                                                                                                                                              |
| output.code                       | string         | 任务失败时返回的错误码。                                                                                                                                                                                                                                          |
| output.message                    | string         | 任务失败时返回的错误信息。                                                                                                                                                                                                                                         |
| usage                             | object         | 用量信息。任务成功后返回。<ul><li>`qwen-audio-3.0-asr-flash-filetrans` 按识别的语音时长计费（`duration`）。</li><li>`qwen-audio-3.1-asr-flash-filetrans` 按输入和输出 Token 计费（`input_tokens`、`output_tokens`），总数见 `total_tokens`。</li></ul>                                          |
| usage.duration                    | integer        | 已处理的音频时长，单位为秒。`qwen-audio-3.0-asr-flash-filetrans` 仅对识别为语音的部分计费，静音等非语音片段不计费。                                                                                                                                                                          |
| usage.input\_tokens               | integer        | 本次调用消耗的输入 Token 数。                                                                                                                                                                                                                                    |
| usage.output\_tokens              | integer        | 本次调用消耗的输出 Token 数。                                                                                                                                                                                                                                    |
| usage.total\_tokens               | integer        | 本次调用消耗的总 Token 数，等于 `input_tokens` 与 `output_tokens` 之和。                                                                                                                                                                                              |

## 下载识别结果

将 `TRANSCRIPTION_URL` 设为成功子任务返回的 `transcription_url`。下载链接有效期为 24 小时。

```bash
curl --location --output transcription.json "$TRANSCRIPTION_URL"
```

### 响应参数

| **参数**                                          | **类型**          | **说明**                                                |
| ----------------------------------------------- | --------------- | ----------------------------------------------------- |
| file\_url                                       | string          | 输入音视频文件的 URL。                                         |
| properties                                      | object          | 源音频的属性。                                               |
| properties.audio\_format                        | string          | 源文件中音频的格式。                                            |
| properties.channels                             | array\[integer] | 源文件中音频的音轨索引信息，对单轨音频返回\[0]，对双轨音频返回\[0, 1]，以此类推。        |
| properties.original\_sampling\_rate             | integer         | 源文件中音频的采样率（Hz）。                                       |
| properties.original\_duration\_in\_milliseconds | integer         | 源文件中的原始音频时长（ms）。                                      |
| transcripts                                     | array\[object]  | 各音轨的转写结果。                                             |
| transcripts.channel\_id                         | integer         | 转写结果的音轨索引，以0为起始。                                      |
| transcripts.content\_duration\_in\_milliseconds | integer         | 音轨中识别为语音的时长，单位为毫秒。静音等非语音片段不计入该值，因此该值可能小于原始音频时长。       |
| transcripts.text                                | string          | 段落级别的语音转写结果。                                          |
| transcripts.sentences                           | array\[object]  | 句子级别的语音转写结果。                                          |
| transcripts.sentences.sentence\_id              | integer         | 句子编号，从1开始。                                            |
| transcripts.sentences.begin\_time               | integer         | 开始时间戳（ms）。                                            |
| transcripts.sentences.end\_time                 | integer         | 结束时间戳（ms）。                                            |
| transcripts.sentences.text                      | string          | 语音转写结果。                                               |
| transcripts.sentences.speaker\_id               | integer         | 当前说话人的索引，以0为起始，用于区分不同的说话人。仅在启用说话人分离功能时，该字段才会显示于识别结果中。 |
| transcripts.sentences.words                     | array\[object]  | 词级别的语音转写结果。                                           |
| transcripts.sentences.words.begin\_time         | integer         | 开始时间戳（ms）。                                            |
| transcripts.sentences.words.end\_time           | integer         | 结束时间戳（ms）。                                            |
| transcripts.sentences.words.text                | string          | 语音转写结果。                                               |
| transcripts.sentences.words.punctuation         | string          | 预测出的词之后的标点符号（如有）。                                     |

### 示例

<Tabs>
  <Tab title="普通转写">
    ```json
    {
      "file_url": "{YOUR_AUDIO_URL}",
      "properties": {
        "audio_format": "pcm_s16le",
        "channels": [
          0
        ],
        "original_sampling_rate": 16000,
        "original_duration_in_milliseconds": 6228
      },
      "transcripts": [
        {
          "channel_id": 0,
          "content_duration_in_milliseconds": 6050,
          "text": "请把漆远项目的报告发给罗科，下周我们要上线玄枢系统。",
          "sentences": [
            {
              "begin_time": 160,
              "end_time": 6210,
              "text": "请把漆远项目的报告发给罗科，下周我们要上线玄枢系统。",
              "sentence_id": 1,
              "words": [
                {
                  "begin_time": 160,
                  "end_time": 600,
                  "text": "请把",
                  "punctuation": ""
                },
                {
                  "begin_time": 600,
                  "end_time": 840,
                  "text": "漆",
                  "punctuation": ""
                },
                {
                  "begin_time": 840,
                  "end_time": 1160,
                  "text": "远",
                  "punctuation": ""
                },
                {
                  "begin_time": 1160,
                  "end_time": 1680,
                  "text": "项目的",
                  "punctuation": ""
                },
                {
                  "begin_time": 1680,
                  "end_time": 2160,
                  "text": "报告",
                  "punctuation": ""
                },
                {
                  "begin_time": 2160,
                  "end_time": 2600,
                  "text": "发给",
                  "punctuation": ""
                },
                {
                  "begin_time": 2600,
                  "end_time": 2840,
                  "text": "罗",
                  "punctuation": ""
                },
                {
                  "begin_time": 2840,
                  "end_time": 3480,
                  "text": "科",
                  "punctuation": "，"
                },
                {
                  "begin_time": 3480,
                  "end_time": 4000,
                  "text": "下周",
                  "punctuation": ""
                },
                {
                  "begin_time": 4000,
                  "end_time": 4520,
                  "text": "我们要",
                  "punctuation": ""
                },
                {
                  "begin_time": 4520,
                  "end_time": 5160,
                  "text": "上线",
                  "punctuation": ""
                },
                {
                  "begin_time": 5160,
                  "end_time": 5440,
                  "text": "玄",
                  "punctuation": ""
                },
                {
                  "begin_time": 5440,
                  "end_time": 5680,
                  "text": "枢",
                  "punctuation": ""
                },
                {
                  "begin_time": 5680,
                  "end_time": 6210,
                  "text": "系统",
                  "punctuation": "。"
                }
              ]
            }
          ]
        }
      ]
    }
    ```
  </Tab>

  <Tab title="说话人分离">
    ```json
    {
      "file_url": "{YOUR_AUDIO_URL}",
      "properties": {
        "audio_format": "pcm_s16le",
        "channels": [
          0
        ],
        "original_sampling_rate": 16000,
        "original_duration_in_milliseconds": 6228
      },
      "transcripts": [
        {
          "channel_id": 0,
          "content_duration_in_milliseconds": 6050,
          "text": "请把漆原项目的报告发给罗科，下周我们要上线玄枢系统。",
          "sentences": [
            {
              "begin_time": 160,
              "end_time": 6210,
              "text": "请把漆原项目的报告发给罗科，下周我们要上线玄枢系统。",
              "sentence_id": 1,
              "speaker_id": 0,
              "words": [
                {
                  "begin_time": 160,
                  "end_time": 600,
                  "text": "请把",
                  "punctuation": ""
                },
                {
                  "begin_time": 600,
                  "end_time": 840,
                  "text": "漆",
                  "punctuation": ""
                },
                {
                  "begin_time": 840,
                  "end_time": 1160,
                  "text": "原",
                  "punctuation": ""
                },
                {
                  "begin_time": 1160,
                  "end_time": 1680,
                  "text": "项目的",
                  "punctuation": ""
                },
                {
                  "begin_time": 1680,
                  "end_time": 2160,
                  "text": "报告",
                  "punctuation": ""
                },
                {
                  "begin_time": 2160,
                  "end_time": 2600,
                  "text": "发给",
                  "punctuation": ""
                },
                {
                  "begin_time": 2600,
                  "end_time": 2840,
                  "text": "罗",
                  "punctuation": ""
                },
                {
                  "begin_time": 2840,
                  "end_time": 3480,
                  "text": "科",
                  "punctuation": "，"
                },
                {
                  "begin_time": 3480,
                  "end_time": 4000,
                  "text": "下周",
                  "punctuation": ""
                },
                {
                  "begin_time": 4000,
                  "end_time": 4520,
                  "text": "我们要",
                  "punctuation": ""
                },
                {
                  "begin_time": 4520,
                  "end_time": 5160,
                  "text": "上线",
                  "punctuation": ""
                },
                {
                  "begin_time": 5160,
                  "end_time": 5440,
                  "text": "玄",
                  "punctuation": ""
                },
                {
                  "begin_time": 5440,
                  "end_time": 5680,
                  "text": "枢",
                  "punctuation": ""
                },
                {
                  "begin_time": 5680,
                  "end_time": 6210,
                  "text": "系统",
                  "punctuation": "。"
                }
              ]
            }
          ]
        }
      ]
    }
    ```
  </Tab>
</Tabs>
