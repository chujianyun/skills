> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-Audio-TTS Ruby SDK

> 使用 Ruby SDK 调用 Qwen-Audio-TTS，将文本合成为语音并保存为 WAV 文件。

## 前提条件

下载 [dashscope-1.2.0.gem](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9130.gem)，在同目录运行 `gem install --local ./dashscope-1.2.0.gem` 安装 SDK。设置环境变量 `DASHSCOPE_API_KEY` 为[千问AI平台 API Key](/api-reference/preparation/api-key)。

## 快速开始

将示例保存为 `example.rb`，运行 `ruby example.rb`。

```ruby
require 'dashscope'

client = DashScope::Speech::CosyVoiceSpeechSynthesizer.new(
  model: 'qwen-audio-3.1-tts-flash',
  url: 'wss://maas.qianwenaiapi.com/api-ws/v1/inference',
  voice: 'longanfengyue_v3.1',
  format: 'wav',
  sample_rate: 16_000
)
File.binwrite('output.wav', client.synthesize(['您好，欢迎使用千问AI平台。']))
```

## 接口说明

| 参数                      | 说明                          |
| ----------------------- | --------------------------- |
| `model`, `url`, `voice` | 模型 ID、WebSocket 地址和模型支持的音色。 |
| `format`, `sample_rate` | 返回音频的格式和采样率。                |

模型的参数取值和限制见[接口参考](/api-reference/speech-synthesis/qwen-audio-tts/websocket-api)。

`synthesize` 接收文本分段并返回完整音频。需要边发送边接收时，通过 `on_audio` 接收音频，依次调用 `start`、`send_text` 和 `stop`。

`voice` 必须适用所选模型。`format` 和 `sample_rate` 取值须符合模型要求。合成完成后可读取 `usage` 或 `usage_text`。
