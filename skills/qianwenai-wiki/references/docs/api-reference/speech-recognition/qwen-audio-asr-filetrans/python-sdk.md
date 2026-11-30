> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-Audio-ASR-Filetrans非实时语音识别Python SDK

> 本文介绍Qwen-Audio-ASR-Filetrans非实时语音识别Python SDK的参数和接口细节。

**用户指南：**[非实时语音识别](/developer-guides/speech/asr)。关于支持的音频格式、文件大小限制、时长限制等输入要求，请参见[音频规格](/developer-guides/speech/speech-to-text-models#音频规格)。

## 前提条件

- 已开通服务并[获取与配置 API Key](/api-reference/preparation/api-key)。请[配置API Key到环境变量](/api-reference/preparation/export-api-key-env)，而非硬编码在代码中，防范因代码泄露导致的安全风险。

  <Note>
    当您需要为第三方应用或用户提供临时访问权限，或者希望严格控制敏感数据访问、删除等高风险操作时，建议使用[临时鉴权Token](/api-reference/more/generate-a-temporary-api-key)。

    与长期有效的 API Key 相比，临时鉴权 Token 具备时效性短（60秒）、安全性高的特点，适用于临时调用场景，能有效降低API Key泄露的风险。

    使用方式：在代码中，将原本用于鉴权的 API Key 替换为获取到的临时鉴权 Token 即可。
  </Note>
- [安装最新版DashScope SDK](/api-reference/preparation/install-sdk)。

## 快速开始

以下示例使用 DashScope Python SDK 2.0。

[核心资源（`client.audio.asr`）](/api-reference/speech-recognition/qwen-audio-asr-filetrans/python-sdk#核心资源-client-audio-asr)提供了异步提交任务、同步等待任务结束和异步查询任务执行结果的接口（`transcribe`一步式 / `jobs.create`+`jobs.wait`+`jobs.fetch`分步）。可通过如下两种调用方式进行非实时语音识别：

- 异步提交任务+同步等待任务结束：提交任务后，阻塞当前线程直到任务结束并获取识别结果。
- 异步提交任务+异步查询任务执行结果：提交任务后，在需要的时候通过调用查询任务接口获取任务的执行结果。

### 异步提交任务+同步等待任务结束

<img src="https://help-static-aliyun-doc.aliyuncs.com/assets/img/zh-CN/7269765871/CAEQURiBgMCvo5zjpxkiIDQyNzUwZjVjMWM3MjQ5Nzg4ODBjNDRjNzE1ZGFiOGFj4709861_20241015153444.149.svg" alt="image" />

1. 调用[核心资源（`client.audio.asr`）](/api-reference/speech-recognition/qwen-audio-asr-filetrans/python-sdk#核心资源-client-audio-asr)（`jobs.create`/`transcribe`）并设置[请求参数](/api-reference/speech-recognition/qwen-audio-asr-filetrans/python-sdk#请求参数)。

   <Note>
     - 文件转写服务对通过API提交的任务采取尽力服务原则进行处理。任务提交后将进入排队（`PENDING`）状态，排队时间取决于队列长度和文件时长，无法明确给出，通常在数分钟内。任务开始处理后，语音识别将以数百倍加速完成。
     - 每一个任务完成后，识别结果和URL下载链接有效期为24小时，超时后无法查询任务或通过先前查询结果中的URL下载结果。
   </Note>
2. 调用[核心资源（`client.audio.asr`）](/api-reference/speech-recognition/qwen-audio-asr-filetrans/python-sdk#核心资源-client-audio-asr)（`jobs.wait`，或`transcribe`一步式）同步等待任务结束。

   任务的状态包括`PENDING`、`RUNNING`、`SUCCEEDED`和`FAILED`。当任务处于`PENDING`或`RUNNING`状态时，`jobs.wait`接口将被阻塞。当任务处于`SUCCEEDED`或`FAILED`状态时，`jobs.wait`接口不再阻塞并返回任务的执行结果。

   `jobs.wait`返回终态`Job`（结构参见[响应结果](/api-reference/speech-recognition/qwen-audio-asr-filetrans/python-sdk#job)）。

<Accordion title="点击查看完整示例">
  ```python
  import json
  import os

  import dashscope

  # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：api_key="sk-xxx"
  client = dashscope.Client(
      api_key=os.getenv("DASHSCOPE_API_KEY"),
      base_url="https://maas.qianwenaiapi.com/api/v1",
  )

  # 提交录音文件识别任务并同步等待任务完成
  job = client.audio.asr.transcribe(
      ['{YOUR_AUDIO_URL}'],
      model='qwen-audio-3.1-asr-flash-filetrans',
  )

  print(json.dumps(job.model_dump(), indent=4, ensure_ascii=False))
  print('transcription done!')
  ```
</Accordion>

### 异步提交任务+异步查询任务执行结果

<img src="https://help-static-aliyun-doc.aliyuncs.com/assets/img/zh-CN/7269765871/CAEQURiBgMCN3qzkpxkiIGE0YmU4YTdjMWNiNzRmYjJhMjFlMWZkZmFmOWQ1NmEx4709861_20241015153444.149.svg" alt="image" />

1. 调用[核心资源（`client.audio.asr`）](/api-reference/speech-recognition/qwen-audio-asr-filetrans/python-sdk#核心资源-client-audio-asr)（`jobs.create`/`transcribe`）并设置[请求参数](/api-reference/speech-recognition/qwen-audio-asr-filetrans/python-sdk#请求参数)。

   <Note>
     - 文件转写服务对通过API提交的任务采取尽力服务原则进行处理。任务提交后将进入排队（`PENDING`）状态，排队时间取决于队列长度和文件时长，无法明确给出，通常在数分钟内。任务开始处理后，语音识别将以数百倍加速完成。
     - 每一个任务完成后，识别结果和URL下载链接有效期为24小时，超时后无法查询任务或通过先前查询结果中的URL下载结果。
   </Note>
2. 循环调用[核心资源（`client.audio.asr`）](/api-reference/speech-recognition/qwen-audio-asr-filetrans/python-sdk#核心资源-client-audio-asr)（`jobs.fetch`）直到获取最终的任务结果。

   当任务状态为`SUCCEEDED`或`FAILED`时，停止轮询并处理结果。

   `jobs.fetch`返回`Job`（结构参见[响应结果](/api-reference/speech-recognition/qwen-audio-asr-filetrans/python-sdk#job)）。

<Accordion title="点击查看完整示例">
  ```python expandable
  import json
  import os

  import dashscope

  # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：api_key="sk-xxx"
  client = dashscope.Client(
      api_key=os.getenv("DASHSCOPE_API_KEY"),
      base_url="https://maas.qianwenaiapi.com/api/v1",
  )

  # 提交录音文件识别任务
  job = client.audio.asr.jobs.create(
      model='qwen-audio-3.1-asr-flash-filetrans',
      file_urls=['{YOUR_AUDIO_URL}'],
  )

  # 循环查询任务直到获取最终结果
  while True:
      if job.status == 'SUCCEEDED' or job.status == 'FAILED':
          break
      job = client.audio.asr.jobs.fetch(job.task_id)

  print(json.dumps(job.model_dump(), indent=4, ensure_ascii=False))
  print('transcription done!')
  ```
</Accordion>

## 接口地址

`https://maas.qianwenaiapi.com/api/v1`

## 请求参数

请求参数通过[核心资源（`client.audio.asr`）](/api-reference/speech-recognition/qwen-audio-asr-filetrans/python-sdk#核心资源-client-audio-asr)的`jobs.create`/`transcribe`方法进行设置：`model`、`file_urls`、`phrase_id`为具名参数，其余参数（如`vocabulary_id`、`vocabulary`、`language_hints`）通过`parameters`字典传入。

| **参数**                | **类型**     | **是否必须** | **说明**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| --------------------- | ---------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| model                 | str        | 是        | 指定模型名。支持Qwen-Audio-ASR-Filetrans系列模型，详情请参见[支持的模型](/developer-guides/speech/speech-to-text-models)。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| file\_urls            | list\[str] | 是        | 音视频文件转写的URL列表，支持HTTP / HTTPS协议，单次请求仅支持1个URL。关于支持的音频格式、文件大小限制、时长限制等输入要求，请参见[音频规格](/developer-guides/speech/speech-to-text-models#音频规格)。 若录音文件存储在阿里云OSS，使用RESTful API方式支持使用以`oss://`为前缀的临时 URL，使用SDK方式不支持使用以 oss\://为前缀的临时 URL。 **提示：** - 临时 URL 有效期48小时，过期后无法使用，**请勿用于生产环境。** <ul><li>文件上传凭证接口限流为 100 QPS 且不支持扩容，**请勿用于生产环境、高并发及压测场景。**</li><li>生产环境建议使用阿里云OSS 等稳定存储，确保文件长期可用并规避限流问题。</li><li>录音文件URL设置成OSS临时公网访问不通该如何处理？请求头中将`X-DashScope-OssResourceResolve`设为`enable`（不推荐该方式）。</li></ul> SDK不支持对请求头进行配置。                                                                                                                                  |
| keep\_dialect         | bool       | 否        | 仅 `qwen-audio-3.1-asr-flash-filetrans` 支持。默认 `false`，将方言转写为普通话；设为 `true` 时保留方言表达。调用时通过`parameters={'keep_dialect': True}`传入。完整参数说明请参见[API 参考](/api-reference/speech-recognition/qwen-audio-asr-filetrans/http-api)。                                                                                                                                                                                                                                                                                                                                                                                                                         |
| vocabulary\_id        | str        | 否        | 预编译热词列表 ID。 需预先调用创建热词列表接口生成，识别时传入该 ID 即可使用列表中的热词。 适用于词汇已知且相对稳定、需要跨请求复用同一词表的场景。 使用方法请参见[预编译热词](/developer-guides/speech/improve-recognition-accuracy#预编译热词)。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| vocabulary            | dict       | 否        | 即时热词。 以键值对形式传入，键为热词文本（`string`），值为热词权重（`integer`），无需预先创建热词列表。权重取值范围为 \[1, 5] 或 50：取 \[1, 5] 时值越大模型越倾向输出该词；取 50 时为超级热词，召回率大幅提升，但超级热词数量最多不超过 50 个。 适用于临时性、会话级别的热词优化。 与预编译热词同时配置时，系统会合并两类热词；合并后超过 2000 个时，随机选择 2000 个使用。使用方法请参见[即时热词](/developer-guides/speech/improve-recognition-accuracy#即时热词)。 **提示：** 仅`qwen-audio-3.1-asr-flash-filetrans`、`qwen-audio-3.0-asr-flash-filetrans`支持即时热词。 示例： 示例 1 请参见表格下方                                                                                                                                                                                                                                  |
| channel\_id           | list\[int] | 否        | 指定在多音轨音频文件中需要识别的音轨索引，索引从 0 开始。例如，\[0] 表示识别第一个音轨，\[0, 1] 表示同时识别第一和第二个音轨。如果省略此参数，则默认处理第一个音轨。 **提示：** 指定的每一个音轨都将独立计费。例如，为单个文件请求 \[0, 1] 会产生两笔独立的费用。 默认值：\[0]。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| special\_word\_filter | str        | 否        | 指定在语音识别过程中需要处理的敏感词，并支持对不同敏感词设置不同的处理方式。详情请参见[敏感词过滤](/developer-guides/speech/asr#敏感词过滤)。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| diarization\_enabled  | bool       | 否        | 是否启用说话人分离，默认关闭。 仅适用于单声道音频，多声道音频不支持说话人分离。 启用该功能后，识别结果中将显示`speaker_id`字段，用于区分不同说话人。 **说明：** 如果启用说话人分离功能，建议音频时长不超过2小时，否则可能导致识别失败或超时。 默认值：False。 有关`speaker_id`的示例，请参见[识别结果说明](/api-reference/speech-recognition/qwen-audio-asr-filetrans/python-sdk#识别结果说明)。                                                                                                                                                                                                                                                                                                                                                                                   |
| speaker\_count        | int        | 否        | **提示：** 仅在开启说话人分离功能（`diarization_enabled`设置为`True`）时生效。 说话人数量参考值。取值范围为2至100的整数（包含2和100）。 默认自动判断说话人数量，如果配置此项，只能辅助算法尽量输出指定人数，无法保证一定会输出此人数。 无默认值。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| language\_hints       | list\[str] | 否        | 设置待识别语言代码。如果无法提前确定语种，可不设置，模型会自动识别语种。 最多支持设置 4 个值，超出时仅前 4 个生效。 <ul><li>qwen-audio-3.1-asr-flash-filetrans、qwen-audio-3.0-asr-flash-filetrans：</li></ul> <ul><li>zh: 中文</li><li>en: 英文</li><li>ja: 日语</li><li>ko：韩语</li><li>vi：越南语</li><li>th：泰语</li><li>id：印尼语</li><li>ms：马来语</li><li>tl：菲律宾语</li><li>hi：印地语</li><li>ar：阿拉伯语</li><li>fr：法语</li><li>de：德语</li><li>es：西班牙语</li><li>pt：葡萄牙语</li><li>ru：俄语</li><li>it：意大利语</li><li>nl：荷兰语</li><li>sv：瑞典语</li><li>da：丹麦语</li><li>fi：芬兰语</li><li>no：挪威语</li><li>el：希腊语</li><li>pl：波兰语</li><li>cs：捷克语</li><li>hu：匈牙利语</li><li>ro：罗马尼亚语</li><li>bg：保加利亚语</li><li>hr：克罗地亚语</li><li>sk：斯洛伐克语</li></ul> |

**示例 1（说明）**：

```python
import os

import dashscope

client = dashscope.Client(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://maas.qianwenaiapi.com/api/v1",
)

# 即时热词通过parameters传入
vocab = {"张三": 5, "李四": 5}
job = client.audio.asr.transcribe(
    ['{YOUR_AUDIO_URL}'],
    model="qwen-audio-3.1-asr-flash-filetrans",
    parameters={"vocabulary": vocab},
)
```

## 响应结果

### `Job`

`Job` 封装任务信息、原始输出和用量信息。

<CodeGroup>
  ```json PENDING expandable
  {
      "task_id": "00000000-0000-0000-0000-000000000001",
      "status": "PENDING",
      "submitted_at": "2026-10-29 10:00:00.000",
      "scheduled_at": null,
      "finished_at": null,
      "output": {
          "task_id": "00000000-0000-0000-0000-000000000001",
          "task_status": "PENDING",
          "submit_time": "2026-10-29 10:00:00.000"
      },
      "usage": null
  }
  ```

  ```json RUNNING expandable
  {
      "task_id": "00000000-0000-0000-0000-000000000001",
      "status": "RUNNING",
      "submitted_at": "2026-10-29 10:00:00.000",
      "scheduled_at": "2026-10-29 10:00:00.100",
      "finished_at": null,
      "output": {
          "task_id": "00000000-0000-0000-0000-000000000001",
          "task_status": "RUNNING",
          "submit_time": "2026-10-29 10:00:00.000",
          "scheduled_time": "2026-10-29 10:00:00.100"
      },
      "usage": null
  }
  ```

  ```json SUCCEEDED expandable
  {
      "task_id": "00000000-0000-0000-0000-000000000001",
      "status": "SUCCEEDED",
      "submitted_at": "2026-10-29 10:00:00.000",
      "scheduled_at": "2026-10-29 10:00:00.100",
      "finished_at": "2026-10-29 10:00:01.000",
      "output": {
          "task_id": "00000000-0000-0000-0000-000000000001",
          "task_status": "SUCCEEDED",
          "submit_time": "2026-10-29 10:00:00.000",
          "scheduled_time": "2026-10-29 10:00:00.100",
          "end_time": "2026-10-29 10:00:01.000",
          "results": [
              {
                  "file_url": "{YOUR_AUDIO_URL}",
                  "transcription_url": "{TRANSCRIPTION_URL}",
                  "subtask_status": "SUCCEEDED"
              }
          ]
      },
      "usage": {
          "duration": 1,
          "total_tokens": 25,
          "output_tokens": 4,
          "input_tokens": 21
      }
  }
  ```

  ```json FAILED (raise_on_error=False) expandable
  {
      "task_id": "00000000-0000-0000-0000-000000000001",
      "status": "FAILED",
      "submitted_at": "2026-10-29 10:00:00.000",
      "scheduled_at": "2026-10-29 10:00:00.100",
      "finished_at": "2026-10-29 10:00:01.000",
      "output": {
          "task_id": "00000000-0000-0000-0000-000000000001",
          "task_status": "FAILED",
          "submit_time": "2026-10-29 10:00:00.000",
          "scheduled_time": "2026-10-29 10:00:00.100",
          "end_time": "2026-10-29 10:00:01.000",
          "code": "SERVER_ERROR",
          "file_url": "{YOUR_AUDIO_URL}",
          "subtask_status": "FAILED",
          "results": [
              {
                  "file_url": "{YOUR_AUDIO_URL}",
                  "subtask_status": "FAILED",
                  "results": []
              }
          ]
      },
      "usage": null
  }
  ```
</CodeGroup>

| **字段**         | **说明**                                                                                                                                                            |
| -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `task_id`      | 任务 ID。                                                                                                                                                            |
| `status`       | 任务状态：`PENDING`、`RUNNING`、`SUCCEEDED` 或 `FAILED`。                                                                                                                  |
| `submitted_at` | 提交时间，对应 `job.output["submit_time"]`。                                                                                                                              |
| `scheduled_at` | 开始处理时间，对应 `job.output["scheduled_time"]`。                                                                                                                         |
| `finished_at`  | 结束时间，对应 `job.output["end_time"]`。                                                                                                                                 |
| `output`       | 原始任务输出字典。                                                                                                                                                         |
| `results`      | 子任务结果列表，可通过 `job.results` 读取；下载 `transcription_url` 指向的 JSON 文件可获得识别文本。                                                                                           |
| `usage`        | 任务用量信息。 `qwen-audio-3.1-asr-flash-filetrans` 使用 `input_tokens`、`output_tokens` 和 `total_tokens` 统计 Token 用量；`qwen-audio-3.0-asr-flash-filetrans` 按 `duration` 计量。 |

<span id="job-执行结果" />

### `Job.output`

`job.output` 是服务端返回的原始任务输出字典。

<Tabs>
  <Tab title="PENDING">
    ```json
    {
        "task_id": "00000000-0000-0000-0000-000000000001",
        "task_status": "PENDING",
        "submit_time": "2026-10-29 10:00:00.000"
    }
    ```
  </Tab>

  <Tab title="RUNNING">
    ```json
    {
        "task_id": "00000000-0000-0000-0000-000000000001",
        "task_status": "RUNNING",
        "submit_time": "2026-10-29 10:00:00.000",
        "scheduled_time": "2026-10-29 10:00:00.100"
    }
    ```
  </Tab>

  <Tab title="SUCCEEDED">
    ```json expandable
    {
        "task_id": "00000000-0000-0000-0000-000000000001",
        "task_status": "SUCCEEDED",
        "submit_time": "2026-10-29 10:00:00.000",
        "scheduled_time": "2026-10-29 10:00:00.100",
        "end_time": "2026-10-29 10:00:01.000",
        "results": [
            {
                "file_url": "{YOUR_AUDIO_URL}",
                "transcription_url": "{TRANSCRIPTION_URL}",
                "subtask_status": "SUCCEEDED"
            }
        ]
    }
    ```
  </Tab>

  <Tab title="FAILED (raise_on_error=False)">
    ```json expandable
    {
        "task_id": "00000000-0000-0000-0000-000000000001",
        "task_status": "FAILED",
        "submit_time": "2026-10-29 10:00:00.000",
        "scheduled_time": "2026-10-29 10:00:00.100",
        "end_time": "2026-10-29 10:00:01.000",
        "code": "SERVER_ERROR",
        "file_url": "{YOUR_AUDIO_URL}",
        "subtask_status": "FAILED",
        "results": [
            {
                "file_url": "{YOUR_AUDIO_URL}",
                "subtask_status": "FAILED",
                "results": []
            }
        ]
    }
    ```
  </Tab>
</Tabs>

| <strong>参数</strong> | <strong>说明</strong>                                                                                                                                                                                    |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `code`              | 代表错误码。可以结合<code>message</code>字段，对照错误码排查问题。                                                                                                                                                            |
| `message`           | 代表错误信息。可以结合<code>code</code>字段，对照错误码排查问题。                                                                                                                                                              |
| `task_id`           | 任务ID。                                                                                                                                                                                                  |
| `task_status`       | 任务状态。 有<code>PENDING</code>、<code>RUNNING</code>、<code>SUCCEEDED</code>和<code>FAILED</code>这四种状态。 当任务包含多个子任务时，只要存在任一子任务成功，整个任务状态将标记为<code>SUCCEEDED</code>，需通过<code>subtask\_status</code>字段判断具体子任务结果。 |
| `results`           | 子任务识别结果。                                                                                                                                                                                               |
| `subtask_status`    | 子任务状态。 有<code>PENDING</code>、<code>RUNNING</code>、<code>SUCCEEDED</code>和<code>FAILED</code>这四种状态。                                                                                                     |
| `file_url`          | 被识别音频的URL。                                                                                                                                                                                             |
| `transcription_url` | 音频识别结果对应的URL。 识别结果以JSON格式保存在一个JSON文件中，您可以通过<code>transcription\_url</code>对应的链接下载文件或直接通过HTTP请求读取该文件中的内容。JSON文件的内容请参见识别结果说明。                                                                            |

### 识别结果说明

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

| **参数**                               | **类型**          | **说明**                                                                                                                                                                                                                                          |
| ------------------------------------ | --------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| audio\_format                        | string          | 源文件中音频的格式。                                                                                                                                                                                                                                      |
| channels                             | array\[integer] | 源文件中音频的音轨索引信息，对单轨音频返回\[0]，对双轨音频返回\[0, 1]，以此类推。                                                                                                                                                                                                  |
| original\_sampling\_rate             | integer         | 源文件中音频的采样率（Hz）。                                                                                                                                                                                                                                 |
| original\_duration\_in\_milliseconds | integer         | 源文件中的原始音频时长（ms）。                                                                                                                                                                                                                                |
| channel\_id                          | integer         | 转写结果的音轨索引，以0为起始。                                                                                                                                                                                                                                |
| content\_duration                    | integer         | 音轨中被判定为语音内容的时长（ms）。<br />以下计费说明适用于 `qwen-audio-3.0-asr-flash-filetrans`，`qwen-audio-3.1-asr-flash-filetrans` 按 Token 计费。<br />语音识别模型服务仅对音轨中被判定为语音内容的时长进行语音转写，并据此进行计量计费，非语音内容不计量、不计费。通常情况下语音内容时长会短于原始音频时长。由于对是否存在语音内容的判定是由AI模型给出的，可能与实际情况存在一定误差。 |
| transcript                           | string          | 段落级别的语音转写结果。                                                                                                                                                                                                                                    |
| sentences                            | array           | 句子级别的语音转写结果。                                                                                                                                                                                                                                    |
| words                                | array           | 词级别的语音转写结果。                                                                                                                                                                                                                                     |
| begin\_time                          | integer         | 开始时间戳（ms）。                                                                                                                                                                                                                                      |
| end\_time                            | integer         | 结束时间戳（ms）。                                                                                                                                                                                                                                      |
| text                                 | string          | 语音转写结果。                                                                                                                                                                                                                                         |
| speaker\_id                          | integer         | 当前说话人的索引，以0为起始，用于区分不同的说话人。<br />仅在启用说话人分离功能时，该字段才会显示于识别结果中。                                                                                                                                                                                     |
| punctuation                          | string          | 预测出的词之后的标点符号（如有）。                                                                                                                                                                                                                               |

## 关键接口

### 核心资源（`client.audio.asr`）

Qwen-Audio-ASR-Filetrans非实时语音识别能力挂载在`client.audio.asr`资源上，可通过`client.audio.asr.transcribe`一步完成提交与等待，或通过`client.audio.asr.jobs`分步控制。

| **成员方法**    | **方法签名**     | **说明**                                                                                                                                 |
| ----------- | ------------ | -------------------------------------------------------------------------------------------------------------------------------------- |
| transcribe  | 示例 1 请参见表格下方 | 提交录音文件识别任务并阻塞当前线程直到任务结束（任务状态为`SUCCEEDED`或`FAILED`）。 该方法返回`Job`，转写结果读`job.results`（每项含`transcription_url`）。                             |
| jobs.create | 示例 2 请参见表格下方 | 异步提交语音识别任务。 该方法返回`Job`（`job.task_id`/`job.status`）。                                                                                    |
| jobs.wait   | 示例 3 请参见表格下方 | 阻塞当前线程直到异步任务结束（指数退避轮询，默认总预算24小时）。 该方法返回终态`Job`（结构参见[响应结果](/api-reference/speech-recognition/qwen-audio-asr-filetrans/python-sdk#job)）。 |
| jobs.fetch  | 示例 4 请参见表格下方 | 异步查询当前任务执行结果。 该方法返回`Job`（结构参见[响应结果](/api-reference/speech-recognition/qwen-audio-asr-filetrans/python-sdk#job)）。                       |

**示例 1（方法签名）**：

```python
def transcribe(
  file_urls: List[str],
  *,
  model: str = "qwen-audio-3.1-asr-flash-filetrans",
  parameters: Optional[Dict[str, Any]] = None,
  phrase_id: Optional[str] = None,
  timeout: float = 86400.0,
  submit_timeout: Optional[float] = None,
  poll_interval: float = 1.0,
  max_interval: float = 8.0,
  api_key: Optional[str] = None,
  workspace: Optional[str] = None,
) -> Job
```

**示例 2（方法签名）**：

```python
def create(
  *,
  model: str,
  file_urls: List[str],
  parameters: Optional[Dict[str, Any]] = None,
  phrase_id: Optional[str] = None,
  timeout: Optional[float] = None,
  api_key: Optional[str] = None,
  workspace: Optional[str] = None,
) -> Job
```

**示例 3（方法签名）**：

```python
def wait(
  job: Union[Job, str],
  *,
  poll_interval: float = 1.0,
  max_interval: float = 8.0,
  timeout: float = 86400.0,
  api_key: Optional[str] = None,
  workspace: Optional[str] = None,
) -> Job
```

**示例 4（方法签名）**：

```python
def fetch(
  task_id: str,
  *,
  timeout: Optional[float] = None,
  api_key: Optional[str] = None,
  workspace: Optional[str] = None,
) -> Job
```

## 其他接口：批量查询任务状态/取消任务

详情请参见[管理异步任务](/api-reference/more/manage-asynchronous-tasks)：支持批量查询24小时内提交的非实时语音识别任务，同时支持取消`PENDING`（排队）状态的任务。

## 错误码

如遇报错问题，请参见[错误码](/api-reference/preparation/error-messages)进行排查。

当任务包含多个子任务时，只要存在任一子任务成功，整个任务状态将标记为`SUCCEEDED`，需通过`subtask_status`字段判断具体子任务结果。

错误返回示例：

```json
{
    "task_id": "7bac899c-06ec-4a79-8875-xxxxxxxxxxxx",
    "status": "SUCCEEDED",
    "results": [
        {
            "file_url": "{YOUR_AUDIO_URL}",
            "code": "FILE_DOWNLOAD_FAILED",
            "message": "The audio file cannot be downloaded.",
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

## 常见问题

### 功能特性

#### Q：是否支持Base64编码方式的音频？

不支持Base64编码方式的音频。仅支持可通过公网访问的 URL 所指向的音频的识别，不支持识别二进制流，也不支持直接识别本地文件。

#### Q：如何将音频文件以公网可访问的URL形式提供？

通常遵循以下几个步骤（这里为您提供一种思路，具体情况因不同存储产品而异，推荐将音频上传至阿里云OSS）：

<Accordion title="1、选择存储和托管方式">
  如以下这几种：

  - 对象存储服务（推荐）：

    - 使用云服务商的对象存储服务（如阿里云OSS），将音频文件上传到存储桶中，并设置为公开访问。
    - 优点：高可用性、支持 CDN 加速、易于管理。
  - Web 服务器：

    - 将音频文件放置在支持 HTTP/HTTPS 访问的 Web 服务器上（如 Nginx、Apache）。
    - 优点：适合小型项目或本地测试。
  - 内容分发网络（CDN）：

    - 将音频文件托管在 CDN 上，通过 CDN 提供的 URL 访问。
    - 优点：加速文件传输，适合高并发场景。
</Accordion>

<Accordion title="2、上传音频文件">
  根据选择的存储/托管方式，将音频上传，如：

  - 对象存储服务：

    - 登录云服务商的控制台，创建存储桶。
    - 上传音频文件，并设置文件权限为“公共读”或生成临时访问链接。
  - Web 服务器：

    - 将音频文件放置在服务器指定目录下（如 `/var/www/html/audio/`）。
    - 确保文件可以通过 HTTP/HTTPS 访问。
</Accordion>

<Accordion title="3、生成公网可访问的URL">
  例如：

  - 对象存储服务：

    - 文件上传后，系统会自动生成一个公网访问 URL（通常格式为 `https://<bucket-name>.<region>.aliyuncs.com/<file-name>`）。
    - 如果需要更友好的域名，可以绑定自定义域名并开启 HTTPS。
  - Web 服务器：

    - 文件的访问 URL 通常是服务器地址加上文件路径（如 `https://your-domain.com/audio/file.mp3`）。
  - CDN：

    - 配置 CDN 加速后，使用 CDN 提供的 URL（如 `https://cdn.your-domain.com/audio/file.mp3`）。
</Accordion>

<Accordion title="4、验证URL的可用性">
  公网环境下，确保生成的 URL 可以正常访问，例如：

  - 在浏览器中打开 URL，检查是否能播放音频文件。
  - 使用工具（如 `curl` 或 Postman）验证 URL 是否返回正确的 HTTP 响应（状态码 200）。
</Accordion>

使用SDK时，若录音文件存储在阿里云OSS，不支持使用以 `oss://`为前缀的临时 URL。

使用RESTful API时，若录音文件存储在阿里云OSS，支持使用以 `oss://`为前缀的临时 URL：

<Tip>
  - 临时 URL 有效期48小时，过期后无法使用，**请勿用于生产环境。**
  - 文件上传凭证接口限流为 100 QPS 且不支持扩容，**请勿用于生产环境、高并发及压测场景。**
  - 生产环境建议使用阿里云OSS 等稳定存储，确保文件长期可用并规避限流问题。
</Tip>

#### Q：多久能获取识别结果？

任务提交后将进入排队（PENDING）状态，排队时间取决于队列长度和文件时长，无法明确给出，通常在数分钟内，请耐心等待。并且音频时长越长，所需时间越久。

### 故障排查

如遇代码报错问题，请根据[错误码](/api-reference/speech-recognition/qwen-audio-asr-filetrans/python-sdk#错误码)中的信息进行排查。

#### Q：一直轮询不到结果？

可能是限流原因，请耐心等待。

#### Q：无法识别语音（无识别结果）是什么原因？

请检查音频格式和采样率是否正确且符合参数约束。

可以使用[ffprobe](https://ffmpeg.org/ffprobe.html)工具获取音频的容器、编码、采样率、声道等信息：

```bash
ffprobe -v error -show_entries format=format_name -show_entries stream=codec_name,sample_rate,channels -of default=noprint_wrappers=1 input.xxx
```
