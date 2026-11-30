> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 实时语音/音视频翻译-千问

> 本文介绍千问实时语音/音视频翻译模型的能力、支持的模型和接入方式。模型可结合音频与图像输入进行实时翻译，输出目标语种的文本或语音，适用于实时语音交流和视频翻译等场景。

> 在线体验参见[通过函数计算一键部署](/developer-guides/speech/realtime-translation#通过函数计算一键部署)。

## 功能特性

- **多语言支持**：支持 60 种语言互译，其中 29 种支持音频+文本输出、31 种仅支持文本输出，覆盖中文、英语、法语、德语、俄语、日语、韩语、西班牙语、葡萄牙语、阿拉伯语等主流语种。
- **视觉增强**：利用视觉内容提升翻译准确性。模型通过分析画面中的口型、动作和文字，改善在嘈杂环境下或一词多义场景中的翻译效果。
- **2.3 秒时延**：实现低至 2.3 秒的同传时延。
- **[实时说话人分离](#区分发言人)**：支持在多人交替发言时区分不同说话人及其发言内容，让听众清晰了解“谁说了什么”。
- **无损同传**：通过语义单元预测技术，解决跨语言语序问题。实时翻译质量接近离线翻译结果。
- **音色自然**：生成音色自然的拟人语音。模型能根据源语音内容，自适应调节语气和情感。
- **[配置热词](#配置热词)**：通过热词提升特定词汇的翻译准确性。
- **声音复刻**：支持复刻发言人音色用于翻译播报，让输出听起来像本人说外语。支持服务端实时复刻和使用预先复刻的固定音色。

## 如何使用

### 1. 配置连接

连接时通过 `model` 指定[支持的模型](#支持的模型)。使用 `qwen3.8-livetranslate-flash-realtime` 时，连接地址和完整示例参见[快速开始](#快速开始)。以下连接示例使用 `qwen3.8-livetranslate-flash-realtime`。

qwen3.8-livetranslate-flash-realtime 模型通过 WebSocket 协议接入，连接时需要以下配置项：

<Note>
  `qwen3.5-livetranslate-flash-realtime` 除 WebSocket 外，还支持通过 AOQ 和 WebRTC 协议接入；如果是客户端对接，且更看重稳定的延迟、弱网下的交互能力、实时双工的降噪与回声消除，可优先考虑 AOQ，协议对比与选型请参见[Realtime API 概述](/api-reference/realtime-api/overview#模型与协议支持)。
</Note>

| **配置项** | **说明**                                                                                                   |
| ------- | -------------------------------------------------------------------------------------------------------- |
| 调用地址    | wss\://maas.qianwenaiapi.com/api-ws/v1/realtime                                                          |
| 查询参数    | 查询参数为model，需指定为访问的模型名。示例：`?model=qwen3.8-livetranslate-flash-realtime`                                   |
| 消息头     | 使用 Bearer Token 鉴权：Authorization: Bearer DASHSCOPE\_API\_KEY > DASHSCOPE\_API\_KEY 是您在千问AI平台上申请的API-KEY。 |

可通过以下 Python 示例代码建立连接。

```python expandable
# pip install websocket-client
import json
import websocket
import os

API_KEY=os.getenv("DASHSCOPE_API_KEY")
API_URL = "wss://maas.qianwenaiapi.com/api-ws/v1/realtime?model=qwen3.8-livetranslate-flash-realtime"

headers = [
    "Authorization: Bearer " + API_KEY
]

def on_open(ws):
    print(f"Connected to server: {API_URL}")
def on_message(ws, message):
    data = json.loads(message)
    print("Received event:", json.dumps(data, indent=2))
def on_error(ws, error):
    print("Error:", error)

ws = websocket.WebSocketApp(
    API_URL,
    header=headers,
    on_open=on_open,
    on_message=on_message,
    on_error=on_error
)

ws.run_forever()
```

### 2. 配置语种、输出模态与音色

<Tabs>
  <Tab title="qwen3.8-livetranslate-flash-realtime">
    通过 [session.update](/api-reference/speech-translation/livetranslate-realtime/client-events#session-update) 配置会话：

    - **目标语种**：通过 `session.translation.language` 配置，例如 `en` 表示英语。
    - **输出模态**：通过 `session.output_modalities` 配置，`["text"]` 为仅文本，`["text", "audio"]` 为文本和音频。
    - **原文识别**：通过 `conversation.item.input_audio_transcription.delta` 接收识别增量，通过 `conversation.item.input_audio_transcription.completed` 接收完整结果。原文由同传模型直接输出，图片中的相关信息可以帮助模型消除歧义。
    - **音频与音色**：默认输入为 16000 Hz PCM，译音以 PCM 输出，采样率固定为 24000 Hz，音色为 `Tina`。也可输入 Opus 音频，需将 `session.audio.input.format.type` 设为 `opus`。完整会话结构参见[服务端事件](/api-reference/speech-translation/livetranslate-realtime/server-events#session-created)。
  </Tab>

  <Tab title="qwen3.5-livetranslate-flash-realtime">
    发送客户端事件[session.update](/api-reference/speech-translation/livetranslate-realtime/client-events#session-update)：

    - **语种**

      - \*\*源语种：\*\*通过`session.input_audio_transcription.language`参数配置。

        > 默认不填写，此时模型会自动识别源语种。
      - \*\*目标语种：\*\*通过`session.translation.language`参数配置。

        > 默认值为`en`（英语）。

      取值范围参见[支持的语种](/developer-guides/speech/realtime-translation#支持的语种)。
    - **输出源语言识别结果**

      通过`session.input_audio_transcription.model`参数配置。设置为`qwen3-asr-flash-realtime`后，服务端会在翻译的同时返回输入音频的语音识别结果（源语言原文）。原文由独立的 ASR 模型根据输入音频生成。

      启用后，服务端会返回以下事件：

      - `conversation.item.input_audio_transcription.text`：流式返回识别结果。
      - `conversation.item.input_audio_transcription.completed`：识别完成后返回最终结果。
      - `conversation.item.input_audio_transcription.failed`：识别失败时返回错误信息。
    - **输出模态**

      通过`session.modalities`参数配置。支持设置为`["text"]`（仅输出文本）或`["text","audio"]`（输出文本与音频）。
    - **语音活动检测（VAD）与 Manual 模式**

      通过`session.turn_detection`参数配置语音起止的检测方式：

      - **VAD 模式**（默认）：`turn_detection`设为配置对象。服务端自动检测语音起止并自动触发翻译，适合客户端持续发送音频流的场景。
      - **Manual 模式**：`turn_detection`设为`null`。由客户端判断语音起止，说完一段话后主动发送`input_audio_buffer.commit`事件提交音频，适合"按下说话、松开发送"的场景。

      两种模式下的完整交互步骤参见本文[3. 输入音频与图片](/developer-guides/speech/realtime-translation#3-输入音频与图片)。
    - **音频格式**

      通过`session.sample_rate`、`session.input_audio_format`和`session.output_audio_format`参数配置输入与输出音频的采样率和格式。
    - **音色**

      通过`session.voice`参数配置，默认音色为`Tina`。参见[支持的音色](/developer-guides/speech/realtime-translation#支持的音色)。
    - **热词**

      通过`session.translation.corpus.phrases`参数配置。热词用于提升特定词汇的翻译准确性，以 key-value 形式指定源语言词汇与目标语言翻译的映射关系。推荐配置 1000 个以内的热词。详见[配置热词](#配置热词)。

      示例：将`"人工智能"`指定翻译为`"Artificial Intelligence"`。
    - **声音复刻**

      通过 `session.enable_voice_clone`、`session.voice_clone_options.frequency` 与 `session.voice` 参数配置。支持三种模式：使用预先复刻的音色（`frequency` 为 `never`）、服务端复刻一次（`once`）或每次复刻（`always`）。详见 [声音复刻](/developer-guides/speech/realtime-translation#声音复刻)。
  </Tab>
</Tabs>

### 3. 输入音频与图片

客户端通过 [input\_audio\_buffer.append](/api-reference/speech-translation/livetranslate-realtime/client-events#input-audio-buffer-append) 和 [input\_image\_buffer.append](/api-reference/speech-translation/livetranslate-realtime/client-events#input-image-buffer-append) 事件发送 Base64 编码的音频和图片数据。音频输入是必需的；图片输入是可选的。

处理图片时，先在 [session.update](/api-reference/speech-translation/livetranslate-realtime/client-events#af43722339yva) 中将 `session.input_modalities` 设为 `["audio", "video"]`。省略此字段时，模型只处理音频。

> 图片可以来自本地文件，或从视频流中实时采集。

以下 VAD 与 Manual 模式配置适用于 `qwen3.5-livetranslate-flash-realtime`。`qwen3.8-livetranslate-flash-realtime` 的默认断句配置为 `audio.input.turn_detection.type = speaker_detection`，持续发送音频后由服务端生成响应，配置方法及说话人标识的处理见[区分发言人](#区分发言人)。

模型判断一段语音"说完了"的方式，取决于[turn\_detection](/api-reference/speech-translation/livetranslate-realtime/client-events)参数配置的 VAD 模式或 Manual 模式：

- **VAD 模式**（默认）：客户端持续发送[input\_audio\_buffer.append](/api-reference/speech-translation/livetranslate-realtime/client-events#input-audio-buffer-append)事件；服务端检测到语音开始/结束时，分别返回[input\_audio\_buffer.speech\_started](/api-reference/speech-translation/livetranslate-realtime/server-events#input-audio-buffer-speech-started)、[input\_audio\_buffer.speech\_stopped](/api-reference/speech-translation/livetranslate-realtime/server-events#input-audio-buffer-speech-stopped)事件，并自动提交音频缓冲区、触发翻译。翻译响应基于流式语音同步生成，通常在语音输入过程中就已开始，无需等待语音结束。
- **Manual 模式**：将`session.turn_detection`设为`null`。客户端发送完一段完整的语音后，主动发送[input\_audio\_buffer.commit](/api-reference/speech-translation/livetranslate-realtime/client-events#input-audio-buffer-commit)事件提交音频缓冲区；服务端返回[input\_audio\_buffer.committed](/api-reference/speech-translation/livetranslate-realtime/server-events#input-audio-buffer-committed)事件确认后，自动开始生成翻译响应，客户端无需再发送其他事件触发响应。提交前若需清空未提交的音频，可发送[input\_audio\_buffer.clear](/api-reference/speech-translation/livetranslate-realtime/client-events#input-audio-buffer-clear)事件。

### 4. 接收模型响应

<Tabs>
  <Tab title="qwen3.8-livetranslate-flash-realtime">
    根据输出模态接收响应：

    - **仅文本**：将 `response.text.delta` 的 `delta` 字段按顺序追加到字幕末尾，不覆盖已显示的文本。
    - **文本和音频**：累加 `response.audio_transcript.delta` 的 `delta` 字段获得译文，并对 `response.audio.delta` 的 `delta` 字段进行 Base64 解码，获取音频分片。

    收到 `response.done` 表示本次响应结束。事件字段参见[服务端事件](/api-reference/speech-translation/livetranslate-realtime/server-events#response-text-delta)。
  </Tab>

  <Tab title="qwen3.5-livetranslate-flash-realtime">
    翻译响应基于流式语音同步生成，通常无需等待语音结束（参见上一节 VAD/Manual 模式说明）。模型的响应格式取决于配置的输出模态。

    - **仅输出文本**

      服务端通过[response.text.text](/api-reference/speech-translation/livetranslate-realtime/server-events#response-text-text)事件流式返回增量翻译文本（含已确认文本和待确认的预测文本）；翻译完成后，通过[response.text.done](/api-reference/speech-translation/livetranslate-realtime/server-events#response-text-done)事件返回完整的翻译文本。

      `stash` 是临时译文，能让字幕更早显示，但后续可能被改写。可根据需要在客户端展示 `text` 与 `stash` 的拼接结果，或只显示已确认的 `text`。按 `item_id` 更新对应字幕，收到 `response.text.done` 后再显示完整译文。
    - **输出文本+音频**

      - **文本**

        通过[response.audio\_transcript.text](/api-reference/speech-translation/livetranslate-realtime/server-events#response-audio-transcript-text)事件流式返回增量翻译文本；翻译完成后，通过[response.audio\_transcript.done](/api-reference/speech-translation/livetranslate-realtime/server-events#response-audio-transcript-done)事件返回完整的翻译文本。
      - **音频**

        通过[response.audio.delta](/api-reference/speech-translation/livetranslate-realtime/server-events#response-audio-delta)事件返回 Base64 编码的增量音频数据。

    <Tip>
      `qwen3.5-livetranslate-flash-realtime` 使用 `response.text.text` 事件返回增量文本，与全双工语音对话（Omni）模型的 `response.text.delta` 事件不同，两者字段结构和语义有差异，请勿混用。
    </Tip>
  </Tab>
</Tabs>

### 5. 结束会话

音频发送完毕后，客户端必须发送 [session.finish](/api-reference/speech-translation/livetranslate-realtime/client-events#session-finish) 事件通知服务端，然后等待服务端返回 `session.finished` 事件后再关闭 WebSocket 连接。

<Tip>
  如果不发送 `session.finish`，服务端无法得知音频输入已完成，会导致最后一段语音的识别和翻译结果丢失，连接也可能长时间处于等待状态。请务必在关闭连接前发送该事件。
</Tip>

## 支持的模型 <span id="8f2355abeb4ei" />

### 推荐模型

<table style={{ display: "table", tableLayout: "fixed", width: "100%" }}>
  <colgroup>
    <col style={{ width: "45.546559%" }} />

    <col style={{ width: "12.348178%" }} />

    <col style={{ width: "15.384615%" }} />

    <col style={{ width: "13.360324%" }} />

    <col style={{ width: "13.360324%" }} />
  </colgroup>

  <thead>
    <tr>
      <th rowSpan={2}>
        **模型名称**
      </th>

      <th rowSpan={2}>
        **版本**
      </th>

      <th>
        **上下文长度**
      </th>

      <th>
        **最大输入**
      </th>

      <th>
        **最大输出**
      </th>
    </tr>

    <tr>
      <th colSpan={3}>
        **（Token数）**
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td>
        **<a href="/developer-guides/speech/realtime-translation#支持的模型">qwen3.8-livetranslate-flash-realtime</a>**
      </td>

      <td>
        稳定版
      </td>

      <td>
        53248
      </td>

      <td>
        49152
      </td>

      <td>
        4096
      </td>
    </tr>

    <tr>
      <td>
        **qwen3.5-livetranslate-flash-realtime**

        > 当前能力等同 qwen3.5-livetranslate-flash-realtime-2026-05-19
      </td>

      <td>
        稳定版
      </td>

      <td rowSpan={2}>
        53248
      </td>

      <td rowSpan={2}>
        49152
      </td>

      <td rowSpan={2}>
        4096
      </td>
    </tr>

    <tr>
      <td>
        qwen3.5-livetranslate-flash-realtime-2026-05-19
      </td>

      <td>
        快照版
      </td>
    </tr>
  </tbody>
</table>

<a id="a36e6dc44fucp" />

## 快速开始

<Tabs>
  <Tab title="qwen3.8-livetranslate-flash-realtime">
    ### 翻译本地音频

    安装 `websocket-client`（`pip install websocket-client`），并设置以下环境变量：

    - `DASHSCOPE_API_KEY`：API Key。
    - `INPUT_PCM_FILE`：待翻译音频的本地路径。此示例使用单声道、16 位、16000 Hz 的无文件头 PCM 音频。

    示例将音频翻译为英语，打印译文，并将 24000 Hz、单声道、16 位 PCM 输出保存为 `translation.pcm`。连接后配置会话，发送音频，最后通过 `session.finish` 请求结束，收到 `session.finished` 后关闭连接。

    ```python
    import base64
    import json
    import os
    import threading
    import time

    import websocket

    model = "qwen3.8-livetranslate-flash-realtime"
    api_key = os.environ["DASHSCOPE_API_KEY"]
    audio_file = os.environ["INPUT_PCM_FILE"]
    url = f"wss://maas.qianwenaiapi.com/api-ws/v1/realtime?model={model}"
    ws = websocket.create_connection(
        url, header={"Authorization": f"Bearer {api_key}"}, timeout=30
    )

    def receive():
        event = json.loads(ws.recv())
        if event.get("type") == "error" or event.get("code"):
            raise RuntimeError(event)
        return event

    send_errors = []

    def send_audio():
        try:
            with open(audio_file, "rb") as source:
                while chunk := source.read(3200):
                    ws.send(json.dumps({
                        "type": "input_audio_buffer.append",
                        "audio": base64.b64encode(chunk).decode("ascii"),
                    }))
                    time.sleep(0.1)
            ws.send(json.dumps({"type": "session.finish"}))
        except Exception as error:
            send_errors.append(error)

    try:
        receive()
        ws.send(json.dumps({
            "type": "session.update",
            "session": {
                "output_modalities": ["text", "audio"],
                "translation": {"language": "en"},
            },
        }))
        while receive().get("type") != "session.updated":
            pass
        sender = threading.Thread(target=send_audio, daemon=True)
        sender.start()
        with open("translation.pcm", "wb") as output:
            while True:
                event = receive()
                event_type = event.get("type")
                if event_type in ("response.text.delta", "response.audio_transcript.delta"):
                    print(event["delta"], end="", flush=True)
                elif event_type == "response.audio.delta":
                    output.write(base64.b64decode(event["delta"]))
                elif event_type == "session.finished":
                    break
        sender.join(timeout=5)
        if send_errors:
            raise send_errors[0]
        print()
    finally:
        ws.close()
    ```
  </Tab>

  <Tab title="qwen3.5-livetranslate-flash-realtime">
    1. **准备运行环境**

       您的 Python 版本需要不低于 3.10。

       首先安装 pyaudio。

    <CodeGroup dropdown>
      ```bash macOS
      brew install portaudio && pip install pyaudio
      ```

      ```bash Debian/Ubuntu
      sudo apt-get install python3-pyaudio

      或者

      pip install pyaudio
      ```

      ```bash CentOS
      sudo yum install -y portaudio portaudio-devel && pip install pyaudio
      ```

      ```powershell Windows
      pip install pyaudio
      ```
    </CodeGroup>

    安装完成后，通过 pip 安装 websocket 相关的依赖：

    ```bash
    pip install websocket-client==1.8.0 websockets
    ```

    2. **创建客户端**

       在本地新建一个 Python 文件，命名为`livetranslate_client.py`，并将以下代码复制进文件中：

    <Accordion title="客户端代码-livetranslate_client.py">
      ```python expandable
      import os
      import time
      import base64
      import asyncio
      import json
      import websockets
      import pyaudio
      import queue
      import threading
      import traceback

      class LiveTranslateClient:
          def __init__(self, api_key: str, target_language: str = "en", *, audio_enabled: bool = True):
              if not api_key:
                  raise ValueError("API key cannot be empty.")

              self.api_key = api_key
              self.target_language = target_language
              self.audio_enabled = audio_enabled
              self.ws = None
              self.api_url = "wss://maas.qianwenaiapi.com/api-ws/v1/realtime?model=qwen3.5-livetranslate-flash-realtime"

              # 音频输入配置 (来自麦克风)
              self.input_rate = 16000
              self.input_chunk = 1600
              self.input_format = pyaudio.paInt16
              self.input_channels = 1

              # 音频输出配置 (用于播放)
              self.output_rate = 24000
              self.output_chunk = 2400
              self.output_format = pyaudio.paInt16
              self.output_channels = 1

              # 状态管理
              self.is_connected = False
              self.audio_player_thread = None
              self.audio_playback_queue = queue.Queue()
              self.pyaudio_instance = pyaudio.PyAudio()
              self.session_finished_event = asyncio.Event()

          async def connect(self):
              """建立到翻译服务的 WebSocket 连接。"""
              headers = {"Authorization": f"Bearer {self.api_key}"}
              try:
                  self.ws = await websockets.connect(self.api_url, additional_headers=headers)
                  self.is_connected = True
                  print(f"成功连接到服务端: {self.api_url}")
                  await self.configure_session()
              except Exception as e:
                  print(f"连接失败: {e}")
                  self.is_connected = False
                  raise

          async def configure_session(self):
              """配置翻译会话，设置目标语言、声音等。"""
              config = {
                  "event_id": f"event_{int(time.time() * 1000)}",
                  "type": "session.update",
                  "session": {
                      # 'modalities' 控制输出类型。
                      # ["text", "audio"]: 同时返回翻译文本和合成音频（推荐）。
                      # ["text"]: 仅返回翻译文本。
                      "modalities": ["text", "audio"] if self.audio_enabled else ["text"],
                      "input_audio_format": "pcm",
                      "output_audio_format": "pcm",
                      # 'input_audio_transcription' 配置源语言识别。
                      # 设置 'model' 为 'qwen3-asr-flash-realtime' 可同时输出源语言识别结果。
                      # "input_audio_transcription": {
                      #     "model": "qwen3-asr-flash-realtime",
                      #     "language": "zh"  # 源语言，默认 'en'
                      # },
                      "translation": {
                          "language": self.target_language,
                          # 'corpus' 配置热词，用于提升特定词汇的翻译准确性。
                          # "corpus": {
                          #     "phrases": {
                          #         "人工智能": "Artificial Intelligence",
                          #         "机器学习": "Machine Learning"
                          #     }
                          # }
                      }
                  }
              }
              print(f"发送会话配置: {json.dumps(config, indent=2, ensure_ascii=False)}")
              await self.ws.send(json.dumps(config))

          async def send_audio_chunk(self, audio_data: bytes):
              """将音频数据块编码并发送到服务端。"""
              if not self.is_connected:
                  return

              event = {
                  "event_id": f"event_{int(time.time() * 1000)}",
                  "type": "input_audio_buffer.append",
                  "audio": base64.b64encode(audio_data).decode()
              }
              await self.ws.send(json.dumps(event))

          async def send_image_frame(self, image_bytes: bytes, *, event_id: str | None = None):
              #将图像数据发送到服务端
              if not self.is_connected:
                  return

              if not image_bytes:
                  raise ValueError("image_bytes 不能为空")

              # 编码为 Base64
              image_b64 = base64.b64encode(image_bytes).decode()

              event = {
                  "event_id": event_id or f"event_{int(time.time() * 1000)}",
                  "type": "input_image_buffer.append",
                  "image": image_b64,
              }

              await self.ws.send(json.dumps(event))

          def _audio_player_task(self):
              stream = self.pyaudio_instance.open(
                  format=self.output_format,
                  channels=self.output_channels,
                  rate=self.output_rate,
                  output=True,
                  frames_per_buffer=self.output_chunk,
              )
              try:
                  while self.is_connected or not self.audio_playback_queue.empty():
                      try:
                          audio_chunk = self.audio_playback_queue.get(timeout=0.1)
                          if audio_chunk is None: # 结束信号
                              break
                          stream.write(audio_chunk)
                          self.audio_playback_queue.task_done()
                      except queue.Empty:
                          continue
              finally:
                  stream.stop_stream()
                  stream.close()

          def start_audio_player(self):
              """启动音频播放线程（仅当启用音频输出时）。"""
              if not self.audio_enabled:
                  return
              if self.audio_player_thread is None or not self.audio_player_thread.is_alive():
                  self.audio_player_thread = threading.Thread(target=self._audio_player_task, daemon=True)
                  self.audio_player_thread.start()

          async def handle_server_messages(self, on_text_received):
              """循环处理来自服务端的消息。"""
              try:
                  async for message in self.ws:
                      event = json.loads(message)
                      event_type = event.get("type")
                      if event_type == "response.audio.delta" and self.audio_enabled:
                          audio_b64 = event.get("delta", "")
                          if audio_b64:
                              audio_data = base64.b64decode(audio_b64)
                              self.audio_playback_queue.put(audio_data)

                      elif event_type == "response.done":
                          print("\n[INFO] 一轮响应完成。")
                          usage = event.get("response", {}).get("usage", {})
                          if usage:
                              print(f"[INFO] Token 使用情况: {json.dumps(usage, indent=2, ensure_ascii=False)}")
                      elif event_type == "session.finished":
                          print("[INFO] 会话已结束。")
                          self.session_finished_event.set()
                      # 处理源语言识别结果（需启用 input_audio_transcription.model）
                      # elif event_type == "conversation.item.input_audio_transcription.text":
                      #     stash = event.get("stash", "")  # 待确认的识别文本
                      #     print(f"[识别中] {stash}")
                      # elif event_type == "conversation.item.input_audio_transcription.completed":
                      #     transcript = event.get("transcript", "")  # 完整识别结果
                      #     print(f"[源语言] {transcript}")
                      elif event_type == "response.text.text":
                          # 仅文本模态下的流式翻译文本
                          text = event.get("text", "")
                          stash = event.get("stash", "")
                          print(f"\r[翻译中] {text}{stash}", end="", flush=True)
                      elif event_type == "response.audio_transcript.done":
                          print("\n[INFO] 翻译文本完成。")
                          text = event.get("transcript", "")
                          if text:
                              print(f"[INFO] 翻译文本: {text}")
                      elif event_type == "response.text.done":
                          print("\n[INFO] 翻译文本完成。")
                          text = event.get("text", "")
                          if text:
                              print(f"[INFO] 翻译文本: {text}")

              except websockets.exceptions.ConnectionClosed as e:
                  print(f"[WARNING] 连接已关闭: {e}")
                  self.is_connected = False
              except Exception as e:
                  print(f"[ERROR] 消息处理时发生未知错误: {e}")
                  traceback.print_exc()
                  self.is_connected = False

          async def start_microphone_streaming(self):
              """从麦克风捕获音频并流式传输到服务端。"""
              stream = self.pyaudio_instance.open(
                  format=self.input_format,
                  channels=self.input_channels,
                  rate=self.input_rate,
                  input=True,
                  frames_per_buffer=self.input_chunk
              )
              print("麦克风已启动，请开始说话...")
              try:
                  while self.is_connected:
                      audio_chunk = await asyncio.get_event_loop().run_in_executor(
                          None, stream.read, self.input_chunk
                      )
                      await self.send_audio_chunk(audio_chunk)
              finally:
                  stream.stop_stream()
                  stream.close()

          async def close(self):
              """优雅地关闭连接和资源。"""
              # 发送 session.finish，确保服务端完成最后的语音翻译
              if self.is_connected and self.ws:
                  finish_event = {
                      "event_id": f"event_{int(time.time() * 1000)}",
                      "type": "session.finish",
                  }
                  await self.ws.send(json.dumps(finish_event))
                  print("已发送 session.finish，等待服务端完成处理...")
                  try:
                      await asyncio.wait_for(self.session_finished_event.wait(), timeout=15)
                      print("服务端已完成处理。")
                  except asyncio.TimeoutError:
                      print("等待 session.finished 超时。")

              self.is_connected = False
              if self.ws:
                  await self.ws.close()
                  print("WebSocket 连接已关闭。")

              if self.audio_player_thread:
                  self.audio_playback_queue.put(None) # 发送结束信号
                  self.audio_player_thread.join(timeout=1)
                  print("音频播放线程已停止。")

              self.pyaudio_instance.terminate()
              print("PyAudio 实例已释放。")
      ```
    </Accordion>

    3. **与模型互动**

       在`livetranslate_client.py`的同级目录下新建另一个 Python 文件，命名为`main.py`，并将以下代码复制进文件中：

    <Accordion title="main.py">
      ```python expandable
      import os
      import asyncio
      from livetranslate_client import LiveTranslateClient

      def print_banner():
          print("=" * 60)
          print("  基于千问 qwen3.5-livetranslate-flash-realtime")
          print("=" * 60 + "\n")

      def get_user_config():
          """获取用户配置"""
          print("请选择模式:")
          print("1. 语音+文本 [默认] | 2. 仅文本")
          mode_choice = input("请输入选项 (直接回车选择语音+文本): ").strip()
          audio_enabled = (mode_choice != "2")

          if audio_enabled:
              lang_map = {
                  "1": "en", "2": "zh", "3": "ru", "4": "fr", "5": "de", "6": "pt",
                  "7": "es", "8": "it", "9": "ko", "10": "ja"
              }
              print("请选择翻译目标语言 (音频+文本 模式):")
              print("1. 英语 | 2. 中文 | 3. 俄语 | 4. 法语 | 5. 德语 | 6. 葡萄牙语 | 7. 西班牙语 | 8. 意大利语 | 9. 韩语 | 10. 日语")
          else:
              lang_map = {
                  "1": "en", "2": "zh", "3": "ru", "4": "fr", "5": "de", "6": "pt", "7": "es", "8": "it",
                  "9": "id", "10": "ko", "11": "ja", "12": "vi", "13": "th", "14": "ar",
                  "15": "yue", "16": "hi", "17": "el", "18": "tr"
              }
              print("请选择翻译目标语言 (仅文本 模式):")
              print("1. 英语 | 2. 中文 | 3. 俄语 | 4. 法语 | 5. 德语 | 6. 葡萄牙语 | 7. 西班牙语 | 8. 意大利语 | 9. 印尼语 | 10. 韩语 | 11. 日语 | 12. 越南语 | 13. 泰语 | 14. 阿拉伯语 | 15. 粤语 | 16. 印地语 | 17. 希腊语 | 18. 土耳其语")

          choice = input("请输入选项 (默认取第一个): ").strip()
          target_language = lang_map.get(choice, next(iter(lang_map.values())))

          return target_language, audio_enabled

      async def main():
          """主程序入口"""
          print_banner()

          api_key = os.environ.get("DASHSCOPE_API_KEY")
          if not api_key:
              print("[ERROR] 请设置环境变量 DASHSCOPE_API_KEY")
              print("  例如: export DASHSCOPE_API_KEY='REDACTED'")
              return

          target_language, audio_enabled = get_user_config()
          print("\n配置完成:")
          print(f"  - 目标语言: {target_language}")
          if not audio_enabled:
              print("  - 输出模式: 仅文本")

          client = LiveTranslateClient(api_key=api_key, target_language=target_language, audio_enabled=audio_enabled)

          # 定义回调函数
          def on_translation_text(text):
              print(text, end="", flush=True)

          try:
              print("正在连接到翻译服务...")
              await client.connect()

              # 根据模式启动音频播放
              client.start_audio_player()

              print("\n" + "-" * 60)
              print("连接成功！请对着麦克风说话。")
              print("程序将实时翻译您的语音并播放结果。按 Ctrl+C 退出。")
              print("-" * 60 + "\n")

              # 并发运行消息处理和麦克风录音
              message_handler = asyncio.create_task(client.handle_server_messages(on_translation_text))
              tasks = [message_handler]
              # 无论是否启用音频输出，都需要从麦克风捕获音频进行翻译
              microphone_streamer = asyncio.create_task(client.start_microphone_streaming())
              tasks.append(microphone_streamer)

              await asyncio.gather(*tasks)

          except KeyboardInterrupt:
              print("\n\n用户中断，正在退出...")
          except Exception as e:
              print(f"\n发生严重错误: {e}")
          finally:
              print("\n正在清理资源...")
              await client.close()
              print("程序已退出。")

      if __name__ == "__main__":
          asyncio.run(main())
      ```
    </Accordion>

    运行`main.py`，通过麦克风说出要翻译的句子，模型会实时返回翻译完成的音频与文本。系统会检测您的音频起始位置并自动发送到服务端，无需手动发送。
  </Tab>
</Tabs>

## 声音复刻 <span id="8q75hr4eu55j0" />

模型支持发言人声音复刻功能，支持使用预先复刻的固定音色，也支持由服务端实时复刻，让翻译播报听起来像本人说外语。适用于跨语言演讲、个人主播、视频翻译等需要保留个人音色的场景。

在 [session.update](/api-reference/speech-translation/livetranslate-realtime/client-events#session-update) 中设置以下参数启用：

- `session.enable_voice_clone`：设置为 `true`，启用声音复刻。
- `session.voice_clone_options.frequency`：控制声音复刻时机，取值如下：

  - `never`：不在服务端复刻，使用用户预先复刻好的音色。此时 `session.voice` 需设置为用户自己的复刻音色 ID。
  - `once`：服务端在会话开始时基于输入音频复刻一次音色，后续翻译输出复用该音色。适合单人演讲场景。此时 `session.voice` 需设置为 `default`。
  - `always`：服务端在每次生成翻译音频前实时复刻，音色跟随输入动态变化。适合双人及以上对话场景。此时 `session.voice` 需设置为 `default`。
- `session.voice`：指定输出音色，取值取决于 `frequency` 的设置。

  - 设置为 `default`：搭配 `frequency` 为 `once` 或 `always` 使用，由服务端复刻输入音频的音色，复刻完成前使用默认音色过渡。
  - 设置为用户复刻的音色 ID（如 `qwen-translate-vc-xxx-yyy-zzz`）：搭配 `frequency` 为 `never` 使用。需提前通过[声音复刻API](/developer-guides/speech/omni-voice-cloning#计费说明)准备音色，`targetModel` 需指定为实际使用的翻译模型。

> 当 `frequency` 为 `once` 或 `always` 时，`voice` 必须设置为 `default`，不可设置为其他预设音色，否则服务端会返回错误。

### 声音复刻配置示例

**使用预先复刻的音色**（音质稳定，推荐需要固定音色的场景）：

```json
{
    "type": "session.update",
    "session": {
        "modalities": ["text","audio"],
        "voice": "qwen-translate-vc-xxx-yyy-zzz",
        "translation": {
            "language": "en"
        },
        "enable_voice_clone": true,
        "voice_clone_options": {
            "frequency": "never"
        }
    }
}
```

**服务端复刻一次**（适合单人演讲）：

```json
{
    "type": "session.update",
    "session": {
        "modalities": ["text","audio"],
        "voice": "default",
        "translation": {
            "language": "en"
        },
        "enable_voice_clone": true,
        "voice_clone_options": {
            "frequency": "once"
        }
    }
}
```

**服务端每次复刻**（适合多人对话）：

```json
{
    "type": "session.update",
    "session": {
        "modalities": ["text","audio"],
        "voice": "default",
        "translation": {
            "language": "en"
        },
        "enable_voice_clone": true,
        "voice_clone_options": {
            "frequency": "always"
        }
    }
}
```

## 配置热词

对于需要固定译法或区分同音词的翻译场景，添加热词可以提升翻译准确性。例如：

- **固定译法**：阿里云 slogan“计算，为了无法计算的价值。”约定的英文是“Computing, for the value beyond computation.”，需要保留措辞和语序。
- **同音品牌名**：[Qoder](https://docs.qoder.com/zh/desktop/overview) 与普通词 coder 发音相同。如果说的是产品 Qoder，译文需要保留品牌拼写。

下面是两组测试的输出对照，每组使用相同音频，仅改变热词配置。

| 输入音频内容                     | 未配置热词                                                              | 配置热词                                                        |
| -------------------------- | ------------------------------------------------------------------ | ----------------------------------------------------------- |
| 计算，为了无法计算的价值。              | Calculate. For values that cannot be calculated.                   | Computing, for the value beyond computation.                |
| Qoder 是面向真实工作的 Agentic 平台。 | Coder is an agentic system designed for real-world work. platform. | Qoder, is an agentic platform designed for real-world work. |

### 配置方法

热词通过 `session.translation.corpus.phrases` 配置，以 key-value 形式将源语言词语或短语映射为目标译法。推荐配置 1000 个以内的热词。

在[快速开始](#快速开始)的首次 `session.update` 请求中，将下列 `translation` 对象合入现有 `session`，保留会话已有的输出模态、音色等设置。

```json
{
  "event_id": "configure-hotwords",
  "type": "session.update",
  "session": {
    "translation": {
      "language": "en",
      "corpus": {
        "phrases": {
          "计算，为了无法计算的价值。": "Computing, for the value beyond computation.",
          "Qoder": "Qoder"
        }
      }
    }
  }
}
```

发送音频前完成配置，收到服务端的 `session.updated` 后，再开始发送 `input_audio_buffer.append`。

## 区分发言人

`qwen3.8-livetranslate-flash-realtime` 可识别不同发言人，通过 `speaker_id` 标识。根据该标识关联原文和译文后，可以按发言人展示字幕。

在 `session.update` 中保留默认 `speaker_detection`，或显式配置如下。`threshold` 用于区分静音和有效人声，低于阈值的声音会被过滤，不会输入模型。该阈值固定为 `0.5`。

```json
{
  "type": "session.update",
  "session": {
    "audio": {
      "input": {
        "turn_detection": {"type": "speaker_detection", "threshold": 0.5}
      }
    }
  }
}
```

收到事件后，按以下顺序关联：

1. 从 `input_audio_buffer.speech_started` 获取 `speaker_id` 和 `item_id`，记录原文消息项对应的说话人。
2. 从 `conversation.item.input_audio_transcription.delta` 获取同一 `item_id` 的原文。
3. 从译文的 `conversation.item.created` 获取 `item.id` 和事件顶层的 `previous_item_id`，把译文消息项关联到原文消息项。
4. 收到译文增量后，通过其 `item_id` 找到原文和说话人，再更新对应字幕。

将以下变量和函数放在[快速开始](#快速开始)的 `qwen3.8-livetranslate-flash-realtime` 示例中，位于 `try:` 之前。在接收循环内紧接 `event = receive()` 调用 `handle_speaker_event(event)`，并将原来的 `print(event["delta"], end="", flush=True)` 替换为 `pass`，由下面的片段统一输出字幕。每次原文或译文更新时，片段会打印发言人标识、原文和译文，便于按发言人展示字幕。保留原有音频处理和会话结束逻辑。

```python expandable
speaker_by_source = {}
source_by_translation = {}
source_text = {}
translation_text = {}

def show_subtitle(translation_id):
    source_id = source_by_translation.get(translation_id)
    if source_id not in speaker_by_source or translation_id not in translation_text:
        return
    print({
        "speaker_id": speaker_by_source[source_id],
        "source": source_text.get(source_id, ""),
        "translation": translation_text[translation_id],
    })

def handle_speaker_event(event):
    event_type = event.get("type")
    if event_type in ("response.text.delta", "response.audio_transcript.delta"):
        item_id = event["item_id"]
        translation_text[item_id] = translation_text.get(item_id, "") + event["delta"]
        show_subtitle(item_id)
        return
    if event_type == "conversation.item.created":
        item = event["item"]
        if any(part.get("type") == "input_audio" for part in item.get("content", [])):
            return
        source_id = event.get("previous_item_id")
        if item.get("role") == "assistant" and source_id is not None:
            source_by_translation[item["id"]] = source_id
            show_subtitle(item["id"])
        return
    if event_type == "input_audio_buffer.speech_started" and "speaker_id" in event:
        source_id = event["item_id"]
        speaker_by_source[source_id] = event["speaker_id"]
    elif event_type == "conversation.item.input_audio_transcription.delta":
        source_id = event["item_id"]
        source_text[source_id] = source_text.get(source_id, "") + event["delta"]
    elif event_type == "conversation.item.input_audio_transcription.completed":
        source_id = event["item_id"]
        source_text[source_id] = event["transcript"]
    else:
        return
    for translation_id, mapped_source in source_by_translation.items():
        if mapped_source == source_id:
            show_subtitle(translation_id)
```

字段定义见[说话人标识](/api-reference/speech-translation/livetranslate-realtime/server-events#input-audio-buffer-speech-started)和[原文、译文关联](/api-reference/speech-translation/livetranslate-realtime/server-events#conversation-item-created)。

## 利用图像提升翻译准确率

qwen3.5-livetranslate-flash-realtime 模型可以接收图像输入，辅助音频翻译，适用于同音异义、低频专有名词识别场景。建议每秒发送不超过2张图片。

将以下示例图片下载到本地：[口罩.png](https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250923/wbclir/%E5%8F%A3%E7%BD%A9.png)[面具.png](https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250923/ohelwv/%E9%9D%A2%E5%85%B7.png)

将以下代码下载到`livetranslate_client.py`同级目录并运行，向麦克风说`"What is mask?"`，在输入口罩图片时，模型会翻译为“什么是口罩？”；输入面具图片时，模型会翻译为“什么是面具？”

```python expandable
import os
import time
import json
import asyncio
import contextlib
import functools

from livetranslate_client import LiveTranslateClient

IMAGE_PATH = "口罩.png"
# IMAGE_PATH = "面具.png"

def print_banner():
    print("=" * 60)
    print("  基于千问 qwen3.5-livetranslate-flash-realtime —— 单轮交互示例 (mask)")
    print("=" * 60 + "\n")

async def stream_microphone_once(client: LiveTranslateClient, image_bytes: bytes):
    pa = client.pyaudio_instance
    stream = pa.open(
        format=client.input_format,
        channels=client.input_channels,
        rate=client.input_rate,
        input=True,
        frames_per_buffer=client.input_chunk,
    )
    print(f"[INFO] 开始录音，请讲话……")
    loop = asyncio.get_event_loop()
    last_img_time = 0.0
    frame_interval = 0.5  # 2 fps
    try:
        while client.is_connected:
            data = await loop.run_in_executor(None, stream.read, client.input_chunk)
            await client.send_audio_chunk(data)

            # 每 0.5 秒追加一帧图片
            now = time.time()
            if now - last_img_time >= frame_interval:
                await client.send_image_frame(image_bytes)
                last_img_time = now
    finally:
        stream.stop_stream()
        stream.close()

async def main():
    print_banner()
    api_key = os.environ.get("DASHSCOPE_API_KEY")
    if not api_key:
        print("[ERROR] 请先在环境变量 DASHSCOPE_API_KEY 中配置 API KEY")
        return

    client = LiveTranslateClient(api_key=api_key, target_language="zh", audio_enabled=True)

    def on_text(text: str):
        print(text, end="", flush=True)

    try:
        await client.connect()
        client.start_audio_player()
        message_task = asyncio.create_task(client.handle_server_messages(on_text))
        with open(IMAGE_PATH, "rb") as f:
            img_bytes = f.read()
        await stream_microphone_once(client, img_bytes)
        await asyncio.sleep(15)
    finally:
        await client.close()
        if not message_task.done():
            message_task.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await message_task

if __name__ == "__main__":
    asyncio.run(main())
```

## 通过函数计算一键部署

控制台暂不支持体验。可通过以下方式一键部署：

1. 打开我们写好的函数计算模板，填入 API Key 和业务空间 ID，单击**创建并部署默认环境**即可在线体验。

   获取方式参见[获取 API Key](/api-reference/preparation/api-key)和[获取业务空间 ID](/developer-guides/administration/workspace)。

2. 等待约一分钟，在 **环境详情 > 环境信息** 中获取访问域名，**将访问域名的**`http`**改成**`https`（例如[https://qwen-livetranslate-flash-realtime.fcv3.xxx.cn-hangzhou.fc.devsapp.net/），通过该链接与模型交互。](https://qwen-livetranslate-flash-realtime.fcv3.xxx.cn-hangzhou.fc.devsapp.net/），通过该链接与模型交互。)

   <Tip>
     此链接使用自签名证书，仅用于临时测试。首次访问时，浏览器会显示安全警告，这是预期行为，**请勿在生产环境使用**。如需继续，请按浏览器提示操作（如点击“高级” → “继续前往（不安全）”）。
   </Tip>

> 如需开通访问控制权限，请跟随页面指引操作。

> 通过**资源信息**-**函数资源**查看项目源代码。

> 函数计算与[千问AI平台](/resources/free-quota)均为新用户提供免费额度，可以覆盖简单调试所需成本，额度耗尽后按量计费。只有在访问的情况下会产生费用。

## 交互流程

<Tabs>
  <Tab title="qwen3.8-livetranslate-flash-realtime">
    默认通过服务端断句生成响应，以下列出主要交互环节。事件字段详见[服务端事件](/api-reference/speech-translation/livetranslate-realtime/server-events)。

| **阶段**  | **客户端操作**                   | **服务端事件**                                                                                                                            |
| ------- | --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| 创建和配置会话 | 建立连接，发送 `session.update`    | `session.created`、`session.updated`                                                                                                  |
| 输入音频    | `input_audio_buffer.append` | 原文通过 `conversation.item.input_audio_transcription.delta` 增量返回，完成后返回 `conversation.item.input_audio_transcription.completed`。         |
| 接收译文与音频 | 持续接收服务端事件                   | 译文通过 `response.text.delta`（仅文本）或 `response.audio_transcript.delta`（文本和音频）返回；音频通过 `response.audio.delta` 返回。`response.done` 表示一次响应完成。 |
| 结束会话    | `session.finish`            | 收到 `session.finished` 后关闭连接。                                                                                                         |
  </Tab>

  <Tab title="qwen3.5-livetranslate-flash-realtime">
    实时语音翻译的交互流程遵循标准的 WebSocket 事件驱动模型。语音起止的判断方式取决于 VAD 模式或 Manual 模式（参见[3. 输入音频与图片](/developer-guides/speech/realtime-translation#3-输入音频与图片)），下表以 VAD 模式（默认）为主线，并标注了 Manual 模式下不同的服务端事件。

| **生命周期** | **客户端事件**                                                                                                                        | **服务端事件**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| -------- | -------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 会话初始化    | session.update > 会话配置                                                                                                            | session.created > 会话已创建 session.updated > 会话配置已更新                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| 用户音频输入   | input\_audio\_buffer.append > 添加音频到缓冲区 input\_image\_buffer.append > 添加图片到缓冲区 input\_audio\_buffer.commit > （仅 Manual 模式）提交音频缓冲区 | **VAD 模式**： input\_audio\_buffer.speech\_started > 检测到语音开始 input\_audio\_buffer.speech\_stopped > 检测到语音结束，服务端自动提交音频缓冲区 **Manual 模式**： input\_audio\_buffer.committed > 客户端发送 input\_audio\_buffer.commit 后返回，确认音频缓冲区已提交                                                                                                                                                                                                                                                                                                                                          |
| 服务端音频输出  | 无                                                                                                                                | response.created > 服务端开始生成响应 response.output\_item.added > 响应时有新的输出内容 conversation.item.created > 对话中创建新的消息项 response.content\_part.added > 新的输出内容添加到assistant message response.text.text > 仅文本模态下增量生成的翻译文本 response.audio\_transcript.text > 音频+文本模态下增量生成的转录文字 response.audio.delta > 模型增量生成的音频 response.text.done > 仅文本模态下翻译文本完成 response.audio\_transcript.done > 音频+文本模态下文本转录完成 response.audio.done > 音频生成完成 response.content\_part.done > Assistant message 的文本或音频内容流式输出完成 response.output\_item.done > Assistant message 的整个输出项流式传输完成 response.done > 响应完成 |
| 会话结束     | session.finish > 通知服务端音频发送完毕                                                                                                     | session.finished > 服务端完成处理，会话结束                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
  </Tab>
</Tabs>

<Tip>
  音频发送结束后，必须发送 `session.finish` 事件并等待 `session.finished` 响应后再断开连接。如果直接关闭 WebSocket 而不发送 `session.finish`，服务端无法得知音频输入已结束，将导致最后一段语音的识别和翻译结果丢失。
</Tip>

## API 参考

通过 AOQ 接入的流程和示例，请参见[AOQ 接入](/api-reference/speech-translation/livetranslate-realtime/aoq-access)。支持的模型及版本请参见[模型与协议支持范围](/api-reference/realtime-api/overview#模型与协议支持)。

- [实时音视频翻译（Qwen-LiveTranslate-Realtime）](/api-reference/speech-translation/livetranslate-realtime/directory)。
- [WebRTC 接入](/api-reference/speech-translation/livetranslate-realtime/webrtc-access)

## 计费说明 <span id="e02a82e668y2c" />

- **Qwen3.8-LiveTranslate-Flash-Realtime、Qwen3.5-LiveTranslate-Flash-Realtime**

  - **音频**：输入每秒音频消耗 7 Token，输出每秒音频消耗 12.5 Token。
  - **图片**：每输入 32\*32 像素消耗 0.5 Token。
    各模型的 Token 单价请参见[模型调用计费](/developer-guides/getting-started/pricing)。

## 限流说明

模型的限流规则请参见[限流](/developer-guides/administration/rate-limits)。

## 支持的语种

下表中的语种代码可用于指定源语种与目标语种。

| **语种代码** | **语种**  | **支持的输出模态** |
| -------- | ------- | ----------- |
| zh       | 中文      | 音频+文本       |
| en       | 英语      | 音频+文本       |
| ar       | 阿拉伯语    | 音频+文本       |
| de       | 德语      | 音频+文本       |
| fr       | 法语      | 音频+文本       |
| es       | 西班牙语    | 音频+文本       |
| pt       | 葡萄牙语    | 音频+文本       |
| id       | 印度尼西亚语  | 音频+文本       |
| it       | 意大利语    | 音频+文本       |
| ko       | 韩语      | 音频+文本       |
| ru       | 俄语      | 音频+文本       |
| th       | 泰语      | 音频+文本       |
| vi       | 越南语     | 音频+文本       |
| ja       | 日语      | 音频+文本       |
| tr       | 土耳其语    | 音频+文本       |
| hi       | 印地语     | 音频+文本       |
| ms       | 马来语     | 音频+文本       |
| nl       | 荷兰语     | 音频+文本       |
| ur       | 乌尔都语    | 音频+文本       |
| nb       | 挪威语     | 音频+文本       |
| sv       | 瑞典语     | 音频+文本       |
| da       | 丹麦语     | 音频+文本       |
| he       | 希伯来语    | 音频+文本       |
| fi       | 芬兰语     | 音频+文本       |
| pl       | 波兰语     | 音频+文本       |
| is       | 冰岛语     | 音频+文本       |
| cs       | 捷克语     | 音频+文本       |
| fil      | 菲律宾语    | 音频+文本       |
| fa       | 波斯语     | 音频+文本       |
| yue      | 粤语      | 文本          |
| el       | 希腊语     | 文本          |
| af       | 南非荷兰语   | 文本          |
| ast      | 阿斯图里亚斯语 | 文本          |
| be       | 白俄罗斯语   | 文本          |
| bg       | 保加利亚语   | 文本          |
| bn       | 孟加拉语    | 文本          |
| bs       | 波斯尼亚语   | 文本          |
| ca       | 加泰罗尼亚语  | 文本          |
| ceb      | 宿务语     | 文本          |
| et       | 爱沙尼亚语   | 文本          |
| gl       | 加利西亚语   | 文本          |
| gu       | 古吉拉特语   | 文本          |
| hr       | 克罗地亚语   | 文本          |
| hu       | 匈牙利语    | 文本          |
| jv       | 爪哇语     | 文本          |
| kk       | 哈萨克语    | 文本          |
| kn       | 卡纳达语    | 文本          |
| ky       | 柯尔克孜语   | 文本          |
| lv       | 拉脱维亚语   | 文本          |
| mk       | 马其顿语    | 文本          |
| ml       | 马拉雅拉姆语  | 文本          |
| mr       | 马拉地语    | 文本          |
| pa       | 旁遮普语    | 文本          |
| ro       | 罗马尼亚语   | 文本          |
| sk       | 斯洛伐克语   | 文本          |
| sl       | 斯洛文尼亚语  | 文本          |
| sw       | 斯瓦希里语   | 文本          |
| tg       | 塔吉克语    | 文本          |
| az       | 阿塞拜疆语   | 文本          |
| uk       | 乌克兰语    | 文本          |

## 支持的音色

实时翻译支持的音色与`voice`参数取值参见[音色列表](/developer-guides/speech/omni-voice-list)。

## 常见问题 <span id="realtime-faq" />

### 连接着但不说话，也会计费吗？ <span id="faq-silence-billing" />

保持连接本身不计费。上传的静音是否计入音频输入用量，取决于所用模式：

- **服务端语音检测**：被服务端过滤的静音不会计入音频输入用量。
- **Manual 模式**：客户端手动提交的静音会计入音频输入用量。

音频输入 Token 数记录在 [response.done](/api-reference/speech-translation/livetranslate-realtime/server-events) 事件中，字段位置为 `response` → `usage` → `input_tokens_details` → `audio_tokens`。模型按输入、输出 Token 计费，单价和计量规则见[计费说明](#计费说明)。

### 如何迁移Gummy模型到Livetranslate？ <span id="faq-migrate-gummy" />

`gummy-realtime-v1` 和 `qwen3.8-livetranslate-flash-realtime` 使用不同的协议，只换模型名无法完成迁移。下面以 Python SDK 输出英文字幕为例。已有的 16 kHz 单声道、16 位 PCM 录音可以直接用。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "18%" }} />

    <col style={{ width: "35%" }} />

    <col style={{ width: "47%" }} />
  </colgroup>

  <thead><tr><th style={{ verticalAlign: "top" }}><p><strong>环节</strong></p></th><th style={{ verticalAlign: "top" }}><p><strong>Gummy</strong></p></th><th style={{ verticalAlign: "top" }}><p><strong>LiveTranslate</strong></p></th></tr></thead>

  <tbody>
    <tr><td style={{ verticalAlign: "top" }}><p>建连与配置</p></td><td style={{ verticalAlign: "top" }}><p><code>TranslationRecognizerRealtime(..., translation\_target\_languages=\["en"])</code></p><p><code>start()</code></p></td><td style={{ verticalAlign: "top" }}><p><code>client.audio.realtime.connect(model="qwen3.8-livetranslate-flash-realtime")</code></p><p><code>session.update\_session(output\_modalities=\["text"], translation\_params=\{"language": "en"})</code></p><p>收到 <code>session.updated</code> 后开始发音频。</p></td></tr>
    <tr><td style={{ verticalAlign: "top" }}><p>发送音频</p></td><td style={{ verticalAlign: "top" }}><p><code>send\_audio\_frame(data)</code></p></td><td style={{ verticalAlign: "top" }}><p><code>session.append\_audio(data)</code></p></td></tr>
    <tr><td style={{ verticalAlign: "top" }}><p>显示译文</p></td><td style={{ verticalAlign: "top" }}><p><code>on\_event(..., translation\_result, ...)</code></p><p><code>translation\_result.get\_translation("en").text</code></p></td><td style={{ verticalAlign: "top" }}><p><code>session.events()</code></p><p><code>response.text.delta</code></p><p>边发音频边读事件，把每段 <code>delta</code> 追加到字幕末尾。</p></td></tr>
    <tr><td style={{ verticalAlign: "top" }}><p>结束会话</p></td><td style={{ verticalAlign: "top" }}><p><code>stop()</code></p></td><td style={{ verticalAlign: "top" }}><p><code>session.end\_session()</code></p><p>收完最后一句字幕，等 <code>session.finished</code> 到达后关闭连接。</p></td></tr>
  </tbody>
</table>

<Accordion title="Python 示例：将录音翻译成英文字幕">
  用 API Key 设置 `DASHSCOPE_API_KEY`。把示例保存为 `subtitles.py`，把录音保存为 `input.wav`，然后运行：

  ```bash
  python -m pip install dashscope==2.0.2
  python subtitles.py input.wav
  ```

  ```python
  import os
  import sys
  import time
  import wave
  from concurrent.futures import ThreadPoolExecutor

  import dashscope

  def send_audio(session, recording):
      while chunk := recording.readframes(1600):
          session.append_audio(chunk)
          time.sleep(len(chunk) / 32000)
      session.end_session()

  def translate(path):
      client = dashscope.Client(api_key=os.environ["DASHSCOPE_API_KEY"],
                                base_url="https://maas.qianwenaiapi.com/api/v1")
      with wave.open(path, "rb") as recording:
          if (recording.getframerate(), recording.getnchannels(), recording.getsampwidth()) != (16000, 1, 2):
              raise ValueError("需要 16 kHz、单声道、16 位 PCM WAV 文件")
          with client.audio.realtime.connect(model="qwen3.8-livetranslate-flash-realtime", timeout=30) as session:
              events = session.events()
              for event in events:
                  if event["type"] == "session.created":
                      session.update_session(output_modalities=["text"], translation_params={"language": "en"})
                  elif event["type"] == "session.updated":
                      break
                  elif event["type"] == "error":
                      raise RuntimeError(event["error"])
              else:
                  raise RuntimeError("会话在配置完成前关闭")

              with ThreadPoolExecutor(max_workers=1) as pool:
                  sender = pool.submit(send_audio, session, recording)
                  try:
                      for event in events:
                          kind = event["type"]
                          if kind == "response.text.delta":
                              print(event["delta"], end="", flush=True)
                          elif kind == "response.text.done":
                              print(flush=True)
                          elif kind == "response.done" and event["response"]["status"] != "completed":
                              raise RuntimeError(event["response"].get("status_details"))
                          elif kind == "error":
                              raise RuntimeError(event["error"])
                          elif kind == "session.finished":
                              break
                      else:
                          raise RuntimeError("未收到 session.finished")
                  except BaseException:
                      session.close()
                      raise
                  sender.result()

  if __name__ == "__main__":
      translate(sys.argv[1])
  ```
</Accordion>

**直接使用 WebSocket**

1. **连接地址**　Gummy 使用 `/api-ws/v1/inference`。LiveTranslate 使用 `/api-ws/v1/realtime?model=qwen3.8-livetranslate-flash-realtime`。
2. **发送音频**　使用 Gummy 时，直接发送二进制帧。使用 LiveTranslate 时，把 PCM 编成 Base64，放进 `input_audio_buffer.append` 事件的 `audio` 字段。
3. **接收译文**　使用 Gummy 时，从 `result-generated` 读取译文。使用 LiveTranslate 时，从 `response.text.delta` 读取 `delta`，逐段追加到字幕末尾。

音频发完后发送 `session.finish`，收到 `session.finished` 后关闭连接。 [完整示例](#a36e6dc44fucp)

### RPM 限制什么？是否限制同时保持的连接总数？ <span id="faq-realtime-rate-limits" />

RPM 限制每分钟的 WebSocket 建连请求次数。同一连接内的多轮响应不重复计数；重连计为新请求。目前没有单独限制同时保持的连接总数。

建连时，若 WebSocket 以 `1007` 关闭，且原因为 `Requests rate limit exceeded, please try again later.`，说明触发了请求速率限流。降低建连频率，并采用指数退避重连。

### 翻译中断后如何恢复？ <span id="faq-livetranslate-reconnect" />

收到 `no semantic result after merged audio exceeded 60s` 并断开 WebSocket 连接时，需要新建会话后继续翻译：

1. 停止向旧连接发送音频。
2. 重新建立连接，发送 `session.update`，恢复目标语种、输出模态等配置。
3. 收到 `session.updated` 后，再继续发送音频。

参数错误且连接未断开时，修正请求后可继续使用原连接。使用 `dashscope.Client()` 时，还需[恢复事件接收](/api-reference/speech-translation/livetranslate-realtime/python-sdk#lt-sdk-error-receive)。
