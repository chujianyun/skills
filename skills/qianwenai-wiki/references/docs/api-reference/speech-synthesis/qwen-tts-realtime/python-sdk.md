> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Python SDK

> 本文介绍通过 DashScope Python SDK 进行实时语音合成的关键接口、请求参数和示例代码。

本文介绍 DashScope Python SDK 调用 Qwen-TTS-Realtime 系列模型时的关键接口与请求参数。

## 前期准备

DashScope Python SDK 版本需要不低于2.0.1。

## 快速开始

<CodeGroup>
  ```python server commit模式 expandable
  import os
  import base64
  import time
  from concurrent.futures import ThreadPoolExecutor

  import dashscope

  text_to_synthesize = [
      '对吧~我就特别喜欢这种超市，',
      '尤其是过年的时候',
      '去逛超市',
      '就会觉得',
      '超级超级开心！',
      '想买好多好多的东西呢！'
  ]

  # 若没有将API Key配置到环境变量中，请将下行替换为自己的API Key：api_key="sk-xxx"
  client = dashscope.Client(api_key=os.getenv("DASHSCOPE_API_KEY"))

  # 接收线程：迭代服务端事件，音频增量写入文件
  def receive_events(session):
      with open('result_24k.pcm', 'wb') as f:
          for event in session.events():
              event_type = event.get('type')
              if event_type == 'session.created':
                  print('start session: {}'.format(event['session']['id']))
              elif event_type == 'response.audio.delta':
                  f.write(base64.b64decode(event['delta']))
              elif event_type == 'response.done':
                  print(f'response {session.last_response_id} done')
              elif event_type == 'session.finished':
                  print('session finished')

  if __name__  == '__main__':
      print('Initializing ...')

      # 创建实时语音合成会话：进入 with 上下文时自动建立连接
      with client.audio.realtime.connect(
              model='qwen3-tts-flash-realtime',
              ws_url='wss://maas.qianwenaiapi.com/api-ws/v1/realtime',
      ) as session:
          session.update_session(
              output_modalities=['audio'],
              voice='Cherry',
              response_format='pcm',
              sample_rate=24000,
              mode='server_commit'
          )
          with ThreadPoolExecutor(max_workers=1) as pool:
              receiver = pool.submit(receive_events, session)
              for text_chunk in text_to_synthesize:
                  print(f'send text: {text_chunk}')
                  session.send_event({'type': 'input_text_buffer.append', 'text': text_chunk})
                  time.sleep(0.1)
              # 通知服务端输入结束（server_commit 模式下服务端自动判断合成时机）
              session.end_session()
              receiver.result()
          print('[Metric] session: {}, first audio delay: {}'.format(
              session.session_id,
              session.last_first_audio_delay,
          ))
  ```

  ```python commit模式 expandable
  import os
  import base64
  import time
  from concurrent.futures import ThreadPoolExecutor

  import dashscope

  text_to_synthesize = [
      '这是第一句话。',
      '这是第二句话。',
      '这是第三句话。',
  ]

  # 若没有将API Key配置到环境变量中，请将下行替换为自己的API Key：api_key="sk-xxx"
  client = dashscope.Client(api_key=os.getenv("DASHSCOPE_API_KEY"))

  # 接收线程：迭代服务端事件，音频增量写入文件
  def receive_events(session):
      with open('result_24k.pcm', 'wb') as f:
          for event in session.events():
              event_type = event.get('type')
              if event_type == 'session.created':
                  print('start session: {}'.format(event['session']['id']))
              elif event_type == 'response.audio.delta':
                  f.write(base64.b64decode(event['delta']))
              elif event_type == 'response.done':
                  print(f'response {session.last_response_id} done')
              elif event_type == 'session.finished':
                  print('session finished')

  if __name__  == '__main__':
      print('Initializing ...')

      # 创建实时语音合成会话：进入 with 上下文时自动建立连接
      with client.audio.realtime.connect(
              model='qwen3-tts-flash-realtime',
              ws_url='wss://maas.qianwenaiapi.com/api-ws/v1/realtime',
      ) as session:
          session.update_session(
              output_modalities=['audio'],
              voice='Cherry',
              response_format='pcm',
              sample_rate=24000,
              mode='commit'
          )
          with ThreadPoolExecutor(max_workers=1) as pool:
              receiver = pool.submit(receive_events, session)
              for text in text_to_synthesize:
                  print(f'send text: {text}')
                  session.send_event({'type': 'input_text_buffer.append', 'text': text})
                  # commit 模式下由客户端主动触发合成
                  session.send_event({'type': 'input_text_buffer.commit'})
                  time.sleep(0.1)
              session.end_session()
              receiver.result()
          print('[Metric] session: {}, first audio delay: {}'.format(
              session.session_id,
              session.last_first_audio_delay,
          ))
  ```
</CodeGroup>

访问[github](https://github.com/aliyun/alibabacloud-bailian-speech-demo/tree/master/samples/conversation/omni)下载更多示例代码。

## 请求参数

下述请求参数可以通过`client.audio.realtime`的`connect`方法设置。

| **参数**  | **类型** | **是否必须** | **说明**                                                                   |
| ------- | ------ | -------- | ------------------------------------------------------------------------ |
| model   | str    | 是        | 模型名称。参见[支持的模型](/developer-guides/speech/tts-models)。                     |
| ws\_url | str    | 否        | 会话端点。不传时由 SDK 推导，服务端点为 `wss://maas.qianwenaiapi.com/api-ws/v1/realtime`。 |

下述请求参数可以通过会话的`update_session`方法配置（具名参数直接传入，其余参数透传至session.update事件的session对象）。

| **参数**           | **类型** | **是否必须** | **说明**                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| ---------------- | ------ | -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| voice            | str    | 是        | 语音合成所使用的音色。参见[支持的音色](/developer-guides/speech/realtime-streaming#支持的音色)。<br />支持系统音色：<br /><ul><li>**系统音色**：仅限千问3-TTS-Flash-Realtime和千问-TTS-Realtime系列模型。音色效果请参见：[支持的音色](/developer-guides/speech/realtime-streaming#支持的音色)。</li></ul>                                                                                                                                                                                                                               |
| language\_type   | str    | 否        | 指定合成音频的语种，默认为 `Auto`。<br /><ul><li>`Auto`：适用无法确定文本的语种或文本包含多种语言的场景，模型会自动为文本中的不同语言片段匹配各自的发音，但无法保证发音完全精准。<br /></li> <li>指定语种：适用于文本为单一语种的场景，此时指定为具体语种，能显著提升合成质量，效果通常优于 `Auto`。可选值包括：<br /><ul><li>`Chinese`<br /></li> <li>`English`<br /></li> <li>`German`<br /></li> <li>`Italian`<br /></li> <li>`Portuguese`<br /></li> <li>`Spanish`<br /></li> <li>`Japanese`<br /></li> <li>`Korean`<br /></li> <li>`French`<br /></li> <li>`Russian`<br /></li></ul></li></ul> |
| mode             | str    | 否        | 交互模式，可选值：<br /><ul><li>`server_commit`（默认）：服务端自动判断合成时机，平衡延迟与质量，推荐大多数场景使用<br /></li> <li>`commit`：客户端手动触发合成，延迟最低，但需自行管理句子完整性<br /></li></ul>                                                                                                                                                                                                                                                                                                                          |
| response\_format | str    | 否        | 模型输出音频的格式。<br />支持的格式：<br /><ul><li>`pcm`（默认）<br /></li> <li>`wav`<br /></li> <li>`mp3`<br /></li> <li>`opus`<br /></li></ul>                                                                                                                                                                                                                                                                                                                                        |
| sample\_rate     | int    | 否        | 模型输出音频的采样率（Hz）。<br />支持的采样率：<br /><ul><li>8000<br /></li> <li>16000<br /></li> <li>24000（默认）<br /></li> <li>48000<br /></li></ul>                                                                                                                                                                                                                                                                                                                                    |
| speech\_rate     | float  | 否        | 音频的语速。1.0为正常语速，小于1.0为慢速，大于1.0为快速。<br />默认值：1.0。<br />取值范围：\[0.5, 2.0]。                                                                                                                                                                                                                                                                                                                                                                                               |
| volume           | int    | 否        | 音频的音量。<br />取值范围：\[0, 100]。                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| pitch\_rate      | float  | 否        | 合成音频的语调。<br />默认值：1.0。<br />取值范围：\[0.5, 2.0]。                                                                                                                                                                                                                                                                                                                                                                                                                        |
| bit\_rate        | int    | 否        | 指定音频的[码率](https://opus-codec.org/)（kbps）。码率越大，音质越好，音频文件体积越大。仅在音频格式（`response_format`）为`opus`时可用。<br />默认值：128。<br />取值范围：\[6, 510]。                                                                                                                                                                                                                                                                                                                                  |

## 关键接口

### 会话（RealtimeSession）

实时语音合成会话通过`client.audio.realtime.connect(model=...)`创建，进入`with`上下文时自动建立连接（也可调用会话的`connect()`方法手动建立）。

| 方法签名          | 服务端响应事件（通过`events()`迭代下发）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | 说明                                                                                                                                                                                                                                                               |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 示例 1 请参见表格下方  | [session.created](/api-reference/speech-synthesis/qwen-tts-realtime/server-events#session-created) > 会话已创建 [session.updated](/api-reference/speech-synthesis/qwen-tts-realtime/server-events#session-updated) > 会话配置已更新                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 和服务端创建连接。进入`with`上下文时自动调用。                                                                                                                                                                                                                                       |
| 示例 2 请参见表格下方  | [session.updated](/api-reference/speech-synthesis/qwen-tts-realtime/server-events#session-updated) > 会话配置已更新                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 更新本次会话交互的默认配置。参数配置请参考《请求参数》章节。 在您建立链接，服务端会及时返回用于此会话的默认输出输入配置。如果您需要更新默认会话配置，我们也推荐您总是在建立链接后即刻调用此接口。 服务端在收到session.update事件后，会进行参数校验，如果参数不合法则返回错误，否则更新服务端侧的会话配置。                                                                                                    |
| 示例 3 请参见表格下方  | 无                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 发送原始事件。文本输入通过`input_text_buffer`系列事件完成：将文本片段追加到云端输入文本缓冲区（`{"type": "input_text_buffer.append", "text": ...}`）。缓冲区是你可以写入并稍后提交的临时存储。 <ul><li>"server\_commit"模式下，服务器决定何时提交并合成文本缓冲区中的文本。</li><li>"commit"模式下，客户端需要主动发送`input_text_buffer.commit`事件触发语音合成。</li></ul> |
| 示例 4 请参见表格下方  | [input\_text\_buffer.cleared](/api-reference/speech-synthesis/qwen-tts-realtime/server-events#input-text-buffer-cleared) > 清空服务端收到的文本                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | 发送`{"type": "input_text_buffer.clear"}`事件，删除当前云端缓冲区的文本。                                                                                                                                                                                                          |
| 示例 5 请参见表格下方  | [input\_text\_buffer.committed](/api-reference/speech-synthesis/qwen-tts-realtime/server-events#input-text-buffer-committed) > 提交文本并触发语音合成 [response.output\_item.added](/api-reference/speech-synthesis/qwen-tts-realtime/server-events#response-output-item-added) > 响应时有新的输出内容 [response.content\_part.added](/api-reference/speech-synthesis/qwen-tts-realtime/server-events#response-content-part-added) > 新的输出内容添加到assistant message 项 [response.audio.delta](/api-reference/speech-synthesis/qwen-tts-realtime/server-events#response-audio-delta) > 模型增量生成的音频 [response.audio.done](/api-reference/speech-synthesis/qwen-tts-realtime/server-events#response-audio-done) > 完成音频生成 [response.content\_part.done](/api-reference/speech-synthesis/qwen-tts-realtime/server-events#response-content-part-done) > Assistant message 的音频内容流式输出完成 [response.output\_item.done](/api-reference/speech-synthesis/qwen-tts-realtime/server-events#response-output-item-done) > Assistant message 的整个输出项流式传输完成 [response.done](/api-reference/speech-synthesis/qwen-tts-realtime/server-events#response-done) > 响应完成 | 发送`{"type": "input_text_buffer.commit"}`事件，提交之前通过append添加到云端缓冲区的文本，并立刻合成所有文本。如果输入的文本缓冲区为空将产生错误。 <ul><li>"server\_commit"模式下，客户端不需要发送此事件，服务器会自动提交文本缓冲区。</li><li>"commit"模式下，客户端必须通过commit触发语音合成。</li></ul>                                                        |
| 示例 6 请参见表格下方  | [session.finished](/api-reference/speech-synthesis/qwen-tts-realtime/server-events#session-finished) > 响应完成                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | 发送session.finish事件，终止任务。之后继续消费`events()`直到`session.finished`事件。                                                                                                                                                                                                  |
| 示例 7 请参见表格下方  | 无                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 关闭连接。退出`with`上下文时自动调用。                                                                                                                                                                                                                                           |
| 示例 8 请参见表格下方  | 无                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 获取当前任务的session\_id。                                                                                                                                                                                                                                              |
| 示例 9 请参见表格下方  | 无                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 获取最近一次response的response\_id。                                                                                                                                                                                                                                     |
| 示例 10 请参见表格下方 | 无                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 获取首包音频延迟。                                                                                                                                                                                                                                                        |

**示例 1（方法签名）**：

```python
def connect(self) -> "RealtimeSession"
```

**示例 2（方法签名）**：

```python
def update_session(self,
                   output_modalities: List[str],
                   *,
                   voice: str = None,
                   **kwargs) -> None
```

**示例 3（方法签名）**：

```python
def send_event(self,
               event: Dict[str, Any]) -> None
```

**示例 4（方法签名）**：

```python
def send_event(self,
               event: Dict[str, Any]) -> None
```

**示例 5（方法签名）**：

```python
def send_event(self,
               event: Dict[str, Any]) -> None
```

**示例 6（方法签名）**：

```python
def end_session(self) -> None
```

**示例 7（方法签名）**：

```python
def close(self, ) -> None
```

**示例 8（方法签名）**：

```python
session.session_id
```

**示例 9（方法签名）**：

```python
session.last_response_id
```

**示例 10（方法签名）**：

```python
session.last_first_audio_delay
```

### 事件迭代（`events()`）

服务端会通过事件的方式，将服务端响应事件和数据返回给客户端。在接收线程中迭代会话的`events()`处理服务端事件，`session.finished`事件后迭代结束；`error`事件会以`DashScopeError`异常抛出，可使用try/except捕获。

| 方法           | 参数                     | 返回值       | 描述                       |
| ------------ | ---------------------- | --------- | ------------------------ |
| 示例 1 请参见表格下方 | 无                      | 迭代器       | 迭代服务端事件。                 |
| 示例 2 请参见表格下方 | event：服务端响应事件（`dict`）。 | 事件或`None` | 读取一条服务端事件，正常关闭后返回`None`。 |

**示例 1（方法）**：

```python
def events(self) -> Iterator[Dict]
```

**示例 2（方法）**：

```python
def recv_event(self) -> Optional[Dict]
```
