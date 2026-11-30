> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-Audio-Realtime Node.js SDK

> 通过语音 Node.js SDK 调用 Qwen-Audio-Realtime，配置会话、收发音频、处理转写和工具调用。

## 安装 SDK

需要 Node.js 18 或以上版本。下载 [SDK 0.1.0 安装包](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f90c7.tgz)后，在项目目录运行：

```bash
npm install ./dashscope-sdk-nodejs-0.1.0.tgz
```

## 快速开始

在[控制台](https://platform.qianwenai.com/home/api-keys)获取 API Key，并配置为环境变量 `DASHSCOPE_API_KEY`。

下载[示例音频](https://dashscope.oss-cn-beijing.aliyuncs.com/audios/welcome.mp3)，保存为 `input.mp3`，并转换为 16 kHz、16-bit、单声道 PCM：

```bash
ffmpeg -i input.mp3 -f s16le -ac 1 -ar 16000 input.pcm
```

将以下示例保存为 `example.mjs`，运行 `node example.mjs`。

```js expandable
import { readFileSync, writeFileSync } from 'node:fs'
import { setTimeout as sleep } from 'node:timers/promises'
import { RealtimeClient } from 'dashscope-sdk-nodejs/realtime'

const pcm = readFileSync('input.pcm')
const client = new RealtimeClient({
  apiKey: process.env.DASHSCOPE_API_KEY,
  baseUrl: 'maas.qianwenaiapi.com',
  model: 'qwen-audio-3.1-realtime-plus',
  voice: 'longanqian_v3.1',
  turnDetection: null,
  inputTranscription: { language: 'zh' },
})
const audio = []
function fail(err) {
  console.error(err.code, err.message)
  process.exitCode = 1
  client.close()
}
const timer = setTimeout(() => fail(new Error('Response timed out')), 60000)
client.on('close', () => clearTimeout(timer))
client.on('error', fail)
client.on('audio', chunk => audio.push(chunk))
client.on('inputTranscript', ({ transcript }) => console.log('User:', transcript))
client.on('outputTranscript', ({ transcript }) => console.log('Assistant:', transcript))
client.once('sessionUpdated', () => {
  ;(async () => {
    for (let offset = 0; offset < pcm.length; offset += 3200) {
      client.appendAudio(pcm.subarray(offset, offset + 3200))
      await sleep(100)
    }
    client.commit()
    client.createResponse()
  })().catch(fail)
})
client.once('responseDone', event => {
  if (event.response?.status !== 'completed') {
    fail(new Error('Response status: ' + event.response?.status))
    return
  }
  writeFileSync('output.pcm', Buffer.concat(audio))
  client.close()
})
try {
  await client.connect()
} catch (err) {
  fail(err)
}
```

## 接口参考

### 构造参数

`RealtimeClient` 的构造参数如下。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "22%" }} />

    <col style={{ width: "18%" }} />

    <col style={{ width: "8%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        必填
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `apiKey`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        API Key。默认读取 `DASHSCOPE_API_KEY`。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `baseUrl`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        服务域名，默认 `maas.qianwenaiapi.com`。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `model`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是
      </td>

      <td style={{ verticalAlign: "top" }}>
        模型 ID。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `voice`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        音色 ID。省略时使用服务端默认音色。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `instructions`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        系统指令，设置角色、风格等。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `turnDetection`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `TurnDetection | null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        默认 `{ type: "server_vad" }`；`null` 表示手动提交；可使用 `smart_turn` 或 `smart_turn_v2`。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `modalities`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `Array<'text' | 'audio'>`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        输出模态，默认 `["text", "audio"]`。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `maxHistoryTurns`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        历史轮数，范围 `[1,50]`，服务端默认 `20`。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `tools`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `ToolDefinition[]`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        工具定义；应用执行工具并校验参数。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `inputTranscription`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `{ model?: string; language?: string } | null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        输入音频转写配置，如 `{ model: "fun-asr", language: "zh" }`；`null` 关闭转写。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `sessionExtras`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `SessionConfig`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        扩展会话参数，如 `speech_rate`、`enable_search`；覆盖对应的顶层配置，字段见[客户端事件](/api-reference/qwen-audio-realtime/client-events)。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `connectTimeoutMs`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        建连超时（ms），默认 `10000`。
      </td>
    </tr>
  </tbody>
</table>

### 主要方法

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "40%" }} />

    <col style={{ width: "18%" }} />

    <col style={{ width: "42%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        方法
      </th>

      <th style={{ verticalAlign: "top" }}>
        返回值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `connect()`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `Promise<void>`
      </td>

      <td style={{ verticalAlign: "top" }}>
        建立连接并发送会话配置，通过 `sessionUpdated` 确认配置生效。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `updateSession(session: SessionConfig)`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        更新会话参数，通过 `sessionUpdated` 确认生效。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `appendAudio(pcm: Buffer | Uint8Array)`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        发送 16 kHz、16-bit、单声道 PCM 音频。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `commit()`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        手动模式下提交音频缓冲区。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `clearAudioBuffer()`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        清空尚未提交的音频缓冲区。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `createResponse(response?: Record<string, unknown>)`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        请求模型生成响应。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `cancelResponse()`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        取消当前响应，保留会话。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `createConversationItem(item: ConversationItem, previousItemId?: string)`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        添加对话历史或工具结果；`previousItemId` 指定插入位置。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `submitFunctionCallOutput(callId: string, output: string, autoCreateResponse?: boolean)`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        提交工具结果字符串；`autoCreateResponse` 默认 `true`，自动请求后续响应。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `deleteConversationItem(itemId: string)`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        删除指定对话项。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `retrieveConversationItem(itemId: string)`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        查询对话项，结果通过 `event` 回调返回。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `sendEvent(event: ClientEvent)`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        发送原始客户端事件。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `close(code?: number, reason?: string)`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        关闭会话和 WebSocket 连接。
      </td>
    </tr>
  </tbody>
</table>

### 回调事件

通过 `on(event, listener)` 注册回调；完整事件字段见[服务端事件](/api-reference/qwen-audio-realtime/server-events)。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "22%" }} />

    <col style={{ width: "34%" }} />

    <col style={{ width: "44%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        事件
      </th>

      <th style={{ verticalAlign: "top" }}>
        负载
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `open`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        连接已建立、初始配置已发送。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `sessionCreated / sessionUpdated`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `ServerEvent`
      </td>

      <td style={{ verticalAlign: "top" }}>
        会话创建或配置确认。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `audio`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `Buffer`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频二进制块，可多次触发。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `audioTranscriptDelta`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `{ delta: string }`
      </td>

      <td style={{ verticalAlign: "top" }}>
        输出音频转写的增量文本。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `outputTranscript`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `{ transcript: string }`
      </td>

      <td style={{ verticalAlign: "top" }}>
        输出音频的完整转写。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `textDelta / textDone`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `{ delta: string } / { text: string }`
      </td>

      <td style={{ verticalAlign: "top" }}>
        纯文本模态的增量或完整文本。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `inputTranscriptDelta`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `{ text: string; stash: string }`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `text` 是确定文本，`stash` 是暂存文本；以二者替换当前显示，而非累计拼接。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `inputTranscript`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `{ transcript: string }`
      </td>

      <td style={{ verticalAlign: "top" }}>
        输入音频的最终转写。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `speechStarted / speechStopped`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `ServerEvent`
      </td>

      <td style={{ verticalAlign: "top" }}>
        检测到用户语音开始或停止。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `responseCreated / responseDone`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `ServerEvent`
      </td>

      <td style={{ verticalAlign: "top" }}>
        响应开始或结束。检查 `responseDone.response.status` 是否为 `completed`，或为取消、失败状态。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `functionCall`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `{ callId: string; name: string; arguments: string }`
      </td>

      <td style={{ verticalAlign: "top" }}>
        完整工具调用参数；由应用解析并校验 `arguments` JSON 字符串。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `ambientTranscript / ambientTranscriptCompleted`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `{ text: string; stash: string } / { transcript: string }`
      </td>

      <td style={{ verticalAlign: "top" }}>
        环境音当前或最终转写，不写入会话上下文。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `event`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `ServerEvent`
      </td>

      <td style={{ verticalAlign: "top" }}>
        原始服务端 JSON 消息。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `error`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `DashScopeError`
      </td>

      <td style={{ verticalAlign: "top" }}>
        连接或服务端错误。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `close`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `{ code: number; reason: string }`
      </td>

      <td style={{ verticalAlign: "top" }}>
        底层连接关闭通知。
      </td>
    </tr>
  </tbody>
</table>
