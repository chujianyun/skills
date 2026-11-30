> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-Audio-ASR-Filetrans Ruby SDK

> 使用 Ruby SDK 调用 Qwen-Audio-ASR-Filetrans，将可访问的录音文件 URL 提交给异步转写接口。

## 前提条件

下载 [dashscope-1.2.0.gem](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9130.gem)，在同目录运行 `gem install --local ./dashscope-1.2.0.gem` 安装 SDK。设置环境变量 `DASHSCOPE_API_KEY` 为[千问AI平台 API Key](/api-reference/preparation/api-key)。

## 快速开始

将示例保存为 `example.rb`，运行 `ruby example.rb '<录音文件 URL>'`。

```ruby
require 'dashscope'

client = DashScope::Transcription::FileTranscriber.new(
  url: 'https://maas.qianwenaiapi.com/api/v1/services/audio/asr/transcription'
)
request = DashScope::Transcription::FileTranscriber::Request.new(
  model: 'qwen-audio-3.1-asr-flash-filetrans',
  file_urls: [ARGV.fetch(0)]
)
client.transcribe(request).each { |result| puts result.file.text }
```

## 接口说明

| 参数                                                    | 说明                         |
| ----------------------------------------------------- | -------------------------- |
| `url`                                                 | 异步录音文件转写的 HTTPS 地址。        |
| `model`, `file_urls`                                  | 请求中的模型 ID 和录音文件 URL 列表。    |
| `poll_interval`, `completion_timeout`, `http_timeout` | 轮询间隔、任务等待时限和 HTTP 超时，单位为秒。 |
| `diarization_enabled`, `speaker_count`                | 仅在模型支持时开启说话人分离或指定人数。       |

模型的参数取值和限制见[接口参考](/api-reference/speech-recognition/qwen-audio-asr-filetrans/http-api)。

`transcribe` 只需调用一次。它会提交任务、轮询状态并下载成功子任务的转写结果。若需保存任务 ID 或分别处理失败子任务，可用 `submit`、`wait_completion` 和 `download`。

`file_urls` 填写服务端可访问的 URL。通过 `poll_interval` 和 `completion_timeout` 设置轮询间隔及等待时限。结果地址有有效期，任务结束后及时下载。
