> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-Audio-ASR-Message Node.js SDK

> 通过语音 Node.js SDK 调用 Qwen-Audio-ASR-Message，发送音频、处理识别结果，并在任务中更新识别上下文。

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
import { readFile } from 'node:fs/promises'
import { setTimeout as sleep } from 'node:timers/promises'
import { RecognitionClient } from 'dashscope-sdk-nodejs/asr'

const pcm = await readFile('input.pcm')
const asr = new RecognitionClient({
  apiKey: process.env.DASHSCOPE_API_KEY,
  baseUrl: 'maas.qianwenaiapi.com',
  model: 'qwen-audio-3.1-asr-flash-message',
  format: 'pcm',
  sampleRate: 16000,
})
asr.on('sentenceEnd', sentence => console.log('Final sentence:', sentence.text))
asr.on('error', err => console.error(err.code, err.message))

try {
  await asr.start()
  for (let offset = 0; offset < pcm.length; offset += 3200) {
    asr.sendAudio(pcm.subarray(offset, offset + 3200))
    await sleep(100)
  }
  await asr.finish()
} finally {
  asr.close()
}
```

## 接口参考

### 构造参数

`RecognitionClient` 的构造参数如下。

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
        模型 ID，设置为 `qwen-audio-3.1-asr-flash-message`。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `format`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `'pcm' | 'wav' | 'mp3' | 'opus' | 'speex' | 'aac' | 'amr'`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频格式，默认 `pcm`；WAV 使用 PCM 编码，Opus/Speex 使用 Ogg 封装，AMR 使用 AMR-NB。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `sampleRate`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频采样率，使用 `16000` Hz。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `vocabularyId`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        预编译热词列表 ID。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `languageHints`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string[]`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        识别语言提示，最多使用前 4 个值；未设置时自动识别。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `disfluencyRemovalEnabled`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `boolean`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        过滤语气词并润色结果，默认 `false`。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `maxSentenceSilence`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        VAD 断句静音阈值（ms），范围 `[200,6000]`，默认 `800`。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `heartbeat`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `boolean`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        静音保活开关，默认 `false`；开启后需持续发送静音音频。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `context`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AsrContextMessage[]`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        识别上下文。消息格式为 `{ role, content: [{ type: "input_text", text }] }`，`role` 为 `user` 或 `assistant`；每种角色最多 5 条，文本共少于 400 字符，按对话轮次排列。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `parameters`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `Partial<RecognitionParameters>`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        其他识别参数，如 `vad_model`、`keep_dialect` 和 `vocabulary`。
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

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `taskTimeoutMs`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        任务启动或结束的等待超时（ms），默认 `60000`；`0` 表示不限制。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `parameters.vad_model`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `'near_meeting_16k' | 'far_field_meeting_16k'`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        近场或远场 VAD，默认 `far_field_meeting_16k`。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `parameters.keep_dialect`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `boolean`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        保留方言表达，默认 `false`。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `parameters.vocabulary`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `Record<string, number>`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        即时热词：键为词，值为权重 `[1,5]` 或 `50`。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `parameters.speech_noise_threshold`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        VAD 灵敏度阈值，范围 `[-1,1]`。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `parameters.intermediate_result_enabled`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `boolean`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        返回识别中间结果，默认 `false`。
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
        `start()`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `Promise<void>`
      </td>

      <td style={{ verticalAlign: "top" }}>
        启动识别任务，完成后可发送音频。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `sendAudio(audio: Buffer | Uint8Array)`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        按配置的格式和采样率发送音频帧。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `updateContext(context: AsrContextMessage[])`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        在任务启动后、结束输入前更新识别上下文。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `finish()`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `Promise<void>`
      </td>

      <td style={{ verticalAlign: "top" }}>
        结束音频输入并等待任务完成，文本通过回调返回。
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
        关闭连接并释放任务资源。
      </td>
    </tr>
  </tbody>
</table>

### 回调事件

通过 `on(event, listener)` 注册回调；完整事件字段见[服务端事件](/api-reference/speech-recognition/qwen-asr-message/server-events)。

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
        `started`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `{ taskId: string }`
      </td>

      <td style={{ verticalAlign: "top" }}>
        任务已启动，可发送输入。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `result`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `{ text: string; sentence_end: boolean; sentence_begin?: boolean; words?: RecognitionWord[] }`
      </td>

      <td style={{ verticalAlign: "top" }}>
        中间或最终句子，已过滤心跳结果。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `sentenceEnd`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `{ text: string; sentence_end: boolean; sentence_begin?: boolean; words?: RecognitionWord[] }`
      </td>

      <td style={{ verticalAlign: "top" }}>
        最终句子，`sentence_end === true`。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `finished`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `{ taskId: string; duration?: number; usage?: RecognitionUsage }`
      </td>

      <td style={{ verticalAlign: "top" }}>
        任务已结束，本地任务状态已清理。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `failed / error`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `DashScopeError`
      </td>

      <td style={{ verticalAlign: "top" }}>
        调用错误，包含 `code`、`message` 和请求标识。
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
  </tbody>
</table>
