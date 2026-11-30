> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-Audio-Realtime Ruby SDK

> 使用 Ruby SDK 调用 Qwen-Audio-Realtime，发送一段录音并保存语音回复。

## 前提条件

下载 [dashscope-1.2.0.gem](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9130.gem)，在同目录运行 `gem install --local ./dashscope-1.2.0.gem` 安装 SDK。设置环境变量 `DASHSCOPE_API_KEY` 为[千问AI平台 API Key](/api-reference/preparation/api-key)。

## 快速开始

将示例保存为 `example.rb`，运行 `ruby example.rb`。

```ruby
require 'dashscope'

def send_frame(client, frame, interval)
  deadline = Process.clock_gettime(Process::CLOCK_MONOTONIC) + interval
  client.append_audio(frame)
  while (remaining = deadline - Process.clock_gettime(Process::CLOCK_MONOTONIC)).positive?
    client.pump(remaining)
  end
end

client = DashScope::Qwen::Conversation.new(
  model: 'qwen-audio-3.1-realtime-plus',
  url: 'wss://maas.qianwenaiapi.com/api-ws/v1/realtime',
  voice: 'longanfengyue_v3.1'
)
done = false
client.on_response_completed = ->(_) { done = true }

File.open('output.pcm', 'wb') do |output|
  client.on_assistant_audio_chunk = ->(pcm) { output.write(pcm) }
  session_updated = false
  client.on_raw_event = ->(type, _) { session_updated = true if type == 'session.updated' }
  client.connect
  client.pump_until(10) { session_updated }
  unless session_updated
    client.abort
    raise 'Timed out waiting for session.updated.'
  end
  File.open('input.pcm', 'rb') do |input|
    while (frame = input.read(640))
    send_frame(client, frame, 0.02)
    end
  end
  10.times do
    send_frame(client, "\0" * 3200, 0.1)
  end
  client.pump_until(45) { done }
  client.finish
end
```

## 接口说明

| 参数                      | 说明                                                   |
| ----------------------- | ---------------------------------------------------- |
| `model`, `url`, `voice` | 模型 ID、实时 WebSocket 地址和模型支持的音色。                       |
| `turn_detection_mode`   | 轮次检测模式。默认 `:server_vad`。使用 `:push_to_talk` 时由应用触发应答。 |

模型的参数取值和限制见[接口参考](/api-reference/qwen-audio-realtime/websocket-access)。

调用 `connect` 建立连接后，用 `pump` 读取事件。收到 `session.updated` 后，再用 `append_audio` 发送音频。收到 `on_response_completed` 后调用 `finish`，结束会话。

输入文件使用 16 kHz、16 位、单声道裸 PCM。`voice` 按前台模型选择。服务端 VAD 可以用结尾静音判断一轮输入结束。
