> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Sambert Ruby SDK

> 使用 Ruby SDK 调用 Sambert，将文本合成为语音并保存为 MP3 文件。

## 前提条件

下载 [dashscope-1.2.0.gem](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9130.gem)，在同目录运行 `gem install --local ./dashscope-1.2.0.gem` 安装 SDK。设置环境变量 `DASHSCOPE_API_KEY` 为[千问AI平台 API Key](/api-reference/preparation/api-key)。

## 快速开始

将示例保存为 `example.rb`，运行 `ruby example.rb`。

```ruby
require 'dashscope'

client = DashScope::Speech::SambertSpeechSynthesizer.new(
  model: 'sambert-zhijia-v1',
  url: 'wss://maas.qianwenaiapi.com/api-ws/v1/inference',
  format: 'mp3',
  sample_rate: 48_000
)
File.binwrite('output.mp3', client.synthesize('您好，欢迎使用千问AI平台。'))
```

## 接口说明

| 参数                      | 说明                                    |
| ----------------------- | ------------------------------------- |
| `model`, `url`          | 模型 ID 和 WebSocket 接口地址。模型 ID 同时决定发音人。 |
| `format`, `sample_rate` | 所选模型支持的输出格式和采样率。                      |

模型的参数取值和限制见[接口参考](/api-reference/speech-synthesis/sambert/websocket)。

Sambert 在启动任务时一次发送完整文本。`synthesize` 等待音频返回。需要逐块接收时，注册 `on_audio` 后调用 `start(text)` 和 `wait_finished`。

通过 `model` 选择发音人。音频格式和采样率按模型规格设置。
