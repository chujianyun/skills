> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-Audio-ASR Ruby SDK

> 使用 Ruby SDK 调用 Qwen-Audio-ASR，转写本地录音并获取识别文本。

## 前提条件

下载 [dashscope-1.2.0.gem](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9130.gem)，在同目录运行 `gem install --local ./dashscope-1.2.0.gem` 安装 SDK。设置环境变量 `DASHSCOPE_API_KEY` 为[千问AI平台 API Key](/api-reference/preparation/api-key)。

## 快速开始

将示例保存为 `example.rb`，运行 `ruby example.rb`。

```ruby
require 'dashscope'

client = DashScope::Transcription::FlashFileTranscriber.new(
  url: 'https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation'
)
request = DashScope::Transcription::FlashFileTranscriber::Request.new(
  model: 'qwen-audio-3.1-asr-flash',
  audio: 'input.wav',
  format: 'wav'
)
puts client.transcribe(request).text
```

## 接口说明

| 参数                      | 说明                          |
| ----------------------- | --------------------------- |
| `url`, `http_timeout`   | HTTPS 接口及 HTTP 超时，单位为秒。     |
| `model`, `audio`        | 请求中的模型 ID 和音频输入。            |
| `format`, `sample_rate` | 音频格式及采样率。裸 PCM 输入需要提供实际采样率。 |

模型的参数取值和限制见[接口参考](/api-reference/speech-recognition/qwen-audio-asr/http-api)。

`transcribe` 等待句终结果。需要接收中间结果时调用 `transcribe_streaming`，从每个 `Result` 读取 `text` 和 `sentence`。

`audio` 可填文件路径。示例使用 WAV。其他输入格式及限制见同目录的模型接口文档。
