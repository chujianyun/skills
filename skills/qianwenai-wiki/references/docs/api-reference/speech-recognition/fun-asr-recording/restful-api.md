> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Fun-ASR非实时语音识别HTTP API参考

> 本文介绍Fun-ASR非实时语音识别HTTP API的参数和接口细节。

关于支持的音频格式、文件大小限制、时长限制等输入要求，请参见[音频规格](/developer-guides/speech/speech-to-text-models#音频规格)。

## 流程说明

与DashScope同步调用（一次请求、立即返回结果）不同，异步调用专为处理长音频文件或耗时较长的任务设计，该模式采用“提交-轮询”的两步式流程，避免了因长时间等待而导致的请求超时：

1. 第一步：提交任务

   - 客户端发起一个异步处理请求。
   - 服务器验证请求后，不会立即执行任务，而是返回一个唯一的 `task_id`，表示任务已成功创建。
2. 第二步：获取结果

   - 客户端使用获取到的 `task_id`，通过轮询方式反复调用结果查询接口。
   - 当任务处理完成后，结果查询接口将返回最终的识别结果。

## 接口地址

提交任务接口：`POST https://maas.qianwenaiapi.com/api/v1/services/audio/asr/transcription`

查询任务接口：`GET https://maas.qianwenaiapi.com/api/v1/tasks/{task_id}`

<Tip>
  使用新版域名（`https://maas.qianwenaiapi.com`）提交任务时，请求参数中必须包含`parameters`对象。即使无需设置任何参数，也必须传入空对象`{}`，否则任务可正常提交，但识别将失败。
</Tip>

## 请求头

| **参数**            | **类型** | **是否必选** | **说明**                                                                                           |
| ----------------- | ------ | -------- | ------------------------------------------------------------------------------------------------ |
| Authorization     | string | 是        | 鉴权令牌，格式为`Bearer $DASHSCOPE_API_KEY`，使用时，将"`$DASHSCOPE_API_KEY`"替换为实际的API Key。提交任务接口和查询任务接口均需要传入。 |
| Content-Type      | string | 是        | 请求参数的媒体类型。仅提交任务接口需要传入，固定为`application/json`。                                                     |
| X-DashScope-Async | string | 是        | 异步任务标识。仅提交任务接口需要传入，固定为`enable`，请勿遗漏，否则无法提交任务。                                                    |

## 提交任务接口

提交语音识别任务。该接口异步返回，业务侧需结合[查询任务接口](/api-reference/speech-recognition/fun-asr-recording/restful-api#查询任务接口)轮询任务状态。

### 请求参数

<Tabs>
  <Tab title="普通调用">
    ```bash
    curl --location 'https://maas.qianwenaiapi.com/api/v1/services/audio/asr/transcription' \
         --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
         --header "Content-Type: application/json" \
         --header "X-DashScope-Async: enable" \
         --data '{
        "model": "fun-asr",
        "input": {
            "file_urls": [
                "{YOUR_AUDIO_URL}"
            ]
        },
        "parameters": {
            "channel_id": [0]
        }
    }'
    ```
  </Tab>

  <Tab title="即时热词">
    使用即时热词时格式如下：

    ```json
    {
        "model": "fun-asr",
        "input": {
            "file_urls": [
                "{YOUR_AUDIO_URL}"
            ]
        },
        "parameters": {
            "vocabulary": {"张三": 5, "李四": 5}
        }
    }
    ```
  </Tab>
</Tabs>

| **参数**                           | **类型**          | **说明**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| -------------------------------- | --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| model                            | string          | **（必选）** 指定模型名。支持Fun-ASR系列模型，详情请参见[支持的模型](/developer-guides/speech/speech-to-text-models)。                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| input                            | object          | **（必选）** 输入参数对象。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| input.file\_urls                 | array\[string]  | **（必选）** 音视频文件转写的URL列表，支持HTTP / HTTPS协议，单次请求仅支持1个URL。关于支持的音频格式、文件大小限制、时长限制等输入要求，请参见[音频规格](/developer-guides/speech/speech-to-text-models#音频规格)。 若录音文件存储在阿里云OSS，使用RESTful API方式支持使用以`oss://`为前缀的临时 URL，使用SDK方式不支持使用以 oss\://为前缀的临时 URL。 **提示：** - 临时 URL 有效期48小时，过期后无法使用，**请勿用于生产环境。** <ul><li>文件上传凭证接口限流为 100 QPS 且不支持扩容，**请勿用于生产环境、高并发及压测场景。**</li><li>生产环境建议使用阿里云OSS 等稳定存储，确保文件长期可用并规避限流问题。</li><li>录音文件URL设置成OSS临时公网访问不通该如何处理？请求头中将`X-DashScope-OssResourceResolve`设为`enable`（不推荐该方式）。</li></ul> SDK不支持对请求头进行配置。                                     |
| parameters                       | object          | （可选） 请求参数对象。 **提示：** 使用新版域名（`https://maas.qianwenaiapi.com`）时，`parameters`为必填项。即使无需设置任何参数，也必须传入空对象`{}`。若省略该字段，任务可正常提交，但查询任务结果时将返回识别失败。                                                                                                                                                                                                                                                                                                                                                                                                                  |
| parameters.vocabulary\_id        | string          | （可选） 预编译热词列表 ID。 需预先调用创建热词列表接口生成，识别时传入该 ID 即可使用列表中的热词。 适用于词汇已知且相对稳定、需要跨请求复用同一词表的场景。 使用方法请参见[预编译热词](/developer-guides/speech/improve-recognition-accuracy#预编译热词)。                                                                                                                                                                                                                                                                                                                                                                                        |
| parameters.vocabulary            | object          | （可选） 即时热词。 以键值对形式传入，键为热词文本（`string`），值为热词权重（`integer`），无需预先创建热词列表。权重取值范围为 \[1, 5] 或 50：取 \[1, 5] 时值越大模型越倾向输出该词；取 50 时为超级热词，召回率大幅提升，但超级热词数量最多不超过 50 个。 适用于临时性、会话级别的热词优化。 与预编译热词同时配置时，系统会合并两类热词；合并后超过 2000 个时，随机选择 2000 个使用。使用方法请参见[即时热词](/developer-guides/speech/improve-recognition-accuracy#即时热词)。                                                                                                                                                                                                                                                    |
| parameters.channel\_id           | array\[integer] | （可选） 指定在多音轨音频文件中需要识别的音轨索引，索引从 0 开始。例如，\[0] 表示识别第一个音轨，\[0, 1] 表示同时识别第一和第二个音轨。如果省略此参数，则默认处理第一个音轨。 **提示：** 指定的每一个音轨都将独立计费。例如，为单个文件请求 \[0, 1] 会产生两笔独立的费用。 默认值：\[0]。                                                                                                                                                                                                                                                                                                                                                                                         |
| parameters.special\_word\_filter | string          | （可选） 配置需要替换或移除的词语。参数值为 JSON 字符串，包含以下字段： <ul><li>`filter_with_signed.word_list`：字符串数组，将匹配词替换为等长的 `*`。</li><li>`filter_with_empty.word_list`：字符串数组，将匹配词从结果中移除。</li><li>`system_reserved_filter`：布尔值，默认 `true`，控制是否同时使用系统预置词表；设为 `false` 时，自定义规则仍生效。</li></ul> 未传入该参数时，使用系统内置的敏感词表，将匹配词替换为等长的 `*`。示例请参见[敏感词过滤](/developer-guides/speech/asr#敏感词过滤)。                                                                                                                                                                                                        |
| parameters.diarization\_enabled  | boolean         | （可选） 是否启用说话人分离，默认关闭。 仅适用于单声道音频，多声道音频不支持说话人分离。 启用该功能后，识别结果中将显示`speaker_id`字段，用于区分不同说话人。 **说明：** 如果启用说话人分离功能，建议音频时长不超过2小时，否则可能导致识别失败或超时。 有关`speaker_id`的示例，请参见[识别结果说明](/api-reference/speech-recognition/fun-asr-recording/restful-api#识别结果说明)。 默认值：false。                                                                                                                                                                                                                                                                                                |
| parameters.speaker\_count        | integer         | （可选） **提示：** 仅在开启说话人分离功能（`diarization_enabled`设置为`true`）时生效。 说话人数量参考值。取值范围为2至100的整数（包含2和100）。 默认自动判断说话人数量，如果配置此项，只能辅助算法尽量输出指定人数，无法保证一定会输出此人数。 无默认值。                                                                                                                                                                                                                                                                                                                                                                                                     |
| parameters.language\_hints       | array\[string]  | （可选） 设置待识别语言代码。如果无法提前确定语种，可不设置，模型会自动识别语种。 最多支持设置 1 个值，超出时仅前 1 个生效。 <ul><li>zh: 中文</li><li>en: 英文</li><li>ja: 日语</li><li>ko：韩语</li><li>vi：越南语</li><li>th：泰语</li><li>id：印尼语</li><li>ms：马来语</li><li>tl：菲律宾语</li><li>hi：印地语</li><li>ar：阿拉伯语</li><li>fr：法语</li><li>de：德语</li><li>es：西班牙语</li><li>pt：葡萄牙语</li><li>ru：俄语</li><li>it：意大利语</li><li>nl：荷兰语</li><li>sv：瑞典语</li><li>da：丹麦语</li><li>fi：芬兰语</li><li>no：挪威语</li><li>el：希腊语</li><li>pl：波兰语</li><li>cs：捷克语</li><li>hu：匈牙利语</li><li>ro：罗马尼亚语</li><li>bg：保加利亚语</li><li>hr：克罗地亚语</li><li>sk：斯洛伐克语</li></ul> |

### 响应参数

```json
{
  "output": {
    "task_status": "PENDING",
    "task_id": "c2e5d63b-96e1-4607-bb91-************"
  },
  "request_id": "77ae55ae-be17-97b8-9942--************"
}
```

| **参数**              | **类型** | **说明**                                                                                                |
| ------------------- | ------ | ----------------------------------------------------------------------------------------------------- |
| request\_id         | string | 本次调用的唯一标识符。                                                                                           |
| output              | object | 提交任务返回的数据。                                                                                            |
| output.task\_id     | string | 任务ID。该ID在[查询任务接口](/api-reference/speech-recognition/fun-asr-recording/restful-api#查询任务接口)中作为string传入。 |
| output.task\_status | string | 任务状态。提交成功时返回`PENDING`。                                                                                |

## 查询任务接口

查询语音识别任务的执行情况和结果。建议轮询调用直至任务终态。

### 请求参数

```bash
curl --location 'https://maas.qianwenaiapi.com/api/v1/tasks/{task_id}' \
     --header "Authorization: Bearer $DASHSCOPE_API_KEY"
```

| **参数**   | **类型** | **说明**                                                                                                                                               |
| -------- | ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| task\_id | string | **（必选）** **提示：** 该参数为URL路径参数，无请求参数。 查询任务需指定其ID，该ID为[提交任务接口](/api-reference/speech-recognition/fun-asr-recording/restful-api#提交任务接口)被调用后返回的`task_id`。 |

### 响应参数

<CodeGroup>
  ```json 正常示例
  {
    "request_id": "f9e1afad-94d3-997e-a83b-************",
    "output": {
      "task_id": "f86ec806-4d73-485f-a24f-************",
      "task_status": "SUCCEEDED",
      "submit_time": "2024-09-12 15:11:40.041",
      "scheduled_time": "2024-09-12 15:11:40.071",
      "end_time": "2024-09-12 15:11:40.903",
      "results": [
        {
          "file_url": "{YOUR_AUDIO_URL}",
          "transcription_url": "https://dashscope-result-bj.oss-cn-beijing.aliyuncs.com/pre/filetrans-16k/20240912/15%3A11/409a4b92-445b-4dd8-8c1d-f110954d82d8-1.json?Expires=1726211500&OSSAccessKeyId=YOUR_ACCESS_KEY_ID&Signature=YOUR_SIGNATURE",
          "subtask_status": "SUCCEEDED"
        }
      ],
      "task_metrics": {
        "TOTAL": 1,
        "SUCCEEDED": 1,
        "FAILED": 0
      }
    },
    "usage": {
      "duration": 9
    }
  }
  ```

  ```json 异常示例
  {
      "task_id": "7bac899c-06ec-4a79-8875-xxxxxxxxxxxx",
      "task_status": "SUCCEEDED",
      "submit_time": "2024-12-16 16:30:59.170",
      "scheduled_time": "2024-12-16 16:30:59.204",
      "end_time": "2024-12-16 16:31:02.375",
      "results": [
          {
              "file_url": "{YOUR_AUDIO_URL}",
              "code": "FILE_DOWNLOAD_FAILED",
              "message": "FILE_DOWNLOAD_FAILED",
              "subtask_status": "FAILED"
          }
      ],
      "task_metrics": {
          "TOTAL": 1,
          "SUCCEEDED": 0,
          "FAILED": 1
      }
  }
  ```
</CodeGroup>

| **参数**                            | **类型**         | **说明**                                                                                                                                                                                                 |
| --------------------------------- | -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| request\_id                       | string         | 本次调用的唯一标识符。                                                                                                                                                                                            |
| output                            | object         | 查询任务返回的数据。                                                                                                                                                                                             |
| output.task\_id                   | string         | 被查询任务的ID。                                                                                                                                                                                              |
| output.task\_status               | string         | 被查询任务的状态。 **说明：** 当任务包含多个子任务时，只要存在任一子任务成功，整个任务状态将标记为`SUCCEEDED`，需通过`subtask_status`字段判断具体子任务结果。                                                                                                        |
| output.submit\_time               | string         | 任务提交时间。                                                                                                                                                                                                |
| output.scheduled\_time            | string         | 任务被调度执行的时间。                                                                                                                                                                                            |
| output.end\_time                  | string         | 任务结束时间。                                                                                                                                                                                                |
| output.results                    | array\[object] | 每个待识别音频文件对应的子任务结果列表。                                                                                                                                                                                   |
| output.results.subtask\_status    | string         | 子任务状态。                                                                                                                                                                                                 |
| output.results.file\_url          | string         | 文件转写任务中所处理的文件URL。                                                                                                                                                                                      |
| output.results.transcription\_url | string         | 获取识别结果对应的链接。该链接有效期为24小时，超时后无法查询任务或通过先前查询结果中的URL下载结果。 识别结果保存为JSON文件，您可以通过上述链接下载该文件或直接通过HTTP请求读取该文件中的内容。JSON数据中各字段含义请参见[识别结果说明](/api-reference/speech-recognition/fun-asr-recording/restful-api#识别结果说明)。 |
| output.results.code               | string         | **提示：** 仅当子任务失败时返回。 子任务失败的错误码。                                                                                                                                                                         |
| output.results.message            | string         | **提示：** 仅当子任务失败时返回。 子任务失败的错误信息。                                                                                                                                                                        |
| output.task\_metrics              | object         | 任务整体执行情况统计。                                                                                                                                                                                            |
| output.task\_metrics.TOTAL        | integer        | 子任务总数。                                                                                                                                                                                                 |
| output.task\_metrics.SUCCEEDED    | integer        | 成功的子任务数。                                                                                                                                                                                               |
| output.task\_metrics.FAILED       | integer        | 失败的子任务数。                                                                                                                                                                                               |

## 其他接口：批量查询任务状态/取消任务

详情请参见[管理异步任务](/api-reference/more/manage-asynchronous-tasks)：支持批量查询24小时内提交的非实时语音识别任务，同时支持取消`PENDING`（排队）状态的任务。

## 识别结果说明

识别结果保存为JSON文件。

<Accordion title="点击查看识别结果示例">
  ```json expandable
  {
      "file_url":"{YOUR_AUDIO_URL}",
      "properties":{
          "audio_format":"pcm_s16le",
          "channels":[
              0
          ],
          "original_sampling_rate":16000,
          "original_duration_in_milliseconds":3834
      },
      "transcripts":[
          {
              "channel_id":0,
              "content_duration_in_milliseconds":3720,
              "text":"Hello world, 这里是阿里巴巴语音实验室。",
              "sentences":[
                  {
                      "begin_time":100,
                      "end_time":3820,
                      "text":"Hello world, 这里是阿里巴巴语音实验室。",
                      "sentence_id":1,
                      "speaker_id":0, //当开启自动说话人分离功能时才会显示该字段
                      "words":[
                          {
                              "begin_time":100,
                              "end_time":596,
                              "text":"Hello ",
                              "punctuation":""
                          },
                          {
                              "begin_time":596,
                              "end_time":844,
                              "text":"world",
                              "punctuation":", "
                          }
                          // 这里省略其它内容
                      ]
                  }
              ]
          }
      ]
  }
  ```
</Accordion>

需要关注的参数如下：

| **参数**                               | **类型**          | **说明**                                                                                                                                     |
| ------------------------------------ | --------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| audio\_format                        | string          | 源文件中音频的格式。                                                                                                                                 |
| channels                             | array\[integer] | 源文件中音频的音轨索引信息，对单轨音频返回\[0]，对双轨音频返回\[0, 1]，以此类推。                                                                                             |
| original\_sampling\_rate             | integer         | 源文件中音频的采样率（Hz）。                                                                                                                            |
| original\_duration\_in\_milliseconds | integer         | 源文件中的原始音频时长（ms）。                                                                                                                           |
| channel\_id                          | integer         | 转写结果的音轨索引，以0为起始。                                                                                                                           |
| content\_duration                    | integer         | 音轨中被判定为语音内容的时长（ms）。<br />语音识别模型服务仅对音轨中被判定为语音内容的时长进行语音转写，并据此进行计量计费，非语音内容不计量、不计费。通常情况下语音内容时长会短于原始音频时长。由于对是否存在语音内容的判定是由AI模型给出的，可能与实际情况存在一定误差。 |
| transcript                           | string          | 段落级别的语音转写结果。                                                                                                                               |
| sentences                            | array           | 句子级别的语音转写结果。                                                                                                                               |
| words                                | array           | 词级别的语音转写结果。                                                                                                                                |
| begin\_time                          | integer         | 开始时间戳（ms）。                                                                                                                                 |
| end\_time                            | integer         | 结束时间戳（ms）。                                                                                                                                 |
| text                                 | string          | 语音转写结果。                                                                                                                                    |
| speaker\_id                          | integer         | 当前说话人的索引，以0为起始，用于区分不同的说话人。<br />仅在启用说话人分离功能时，该字段才会显示于识别结果中。                                                                                |
| punctuation                          | string          | 预测出的词之后的标点符号（如有）。                                                                                                                          |

## 其他接口

- [查询任务结果](/api-reference/speech-recognition/fun-asr-recording/restful-api/query-result)
