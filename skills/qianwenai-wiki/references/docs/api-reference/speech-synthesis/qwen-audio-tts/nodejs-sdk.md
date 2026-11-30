> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-Audio-TTS Node.js SDK

> 通过语音 Node.js SDK 调用 Qwen-Audio-TTS，使用一次性或流式文本输入生成音频，并处理字级时间戳和用量事件。

## 安装 SDK

需要 Node.js 18 或以上版本。下载 [SDK 0.1.0 安装包](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f90c7.tgz)后，在项目目录运行：

```bash
npm install ./dashscope-sdk-nodejs-0.1.0.tgz
```

## 快速开始

在[控制台](https://platform.qianwenai.com/home/api-keys)获取 API Key，并配置为环境变量 `DASHSCOPE_API_KEY`。

将以下示例保存为 `example.mjs`，运行 `node example.mjs`。

```js expandable
import { writeFile } from 'node:fs/promises'
import { SpeechSynthesizer } from 'dashscope-sdk-nodejs/tts'

const synth = new SpeechSynthesizer({
  apiKey: process.env.DASHSCOPE_API_KEY,
  baseUrl: 'maas.qianwenaiapi.com',
  model: 'qwen-audio-3.1-tts-flash',
  voice: 'longanhuan_v3.1',
  format: 'mp3',
  sampleRate: 24000,
})
synth.on('error', err => console.error(err.code, err.message))

try {
  const audio = await synth.synthesize('Hello, welcome to Qwen Audio.')
  await writeFile('output.mp3', audio)
} finally {
  synth.close()
}
```

## 接口参考

### 构造参数

`SpeechSynthesizer` 的构造参数如下。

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
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        模型 ID。默认 `qwen-audio-3.1-tts-flash`。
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
        是
      </td>

      <td style={{ verticalAlign: "top" }}>
        音色 ID，使用与模型匹配的[音色](/developer-guides/speech/voice-list/qwen-audio-tts)。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `format`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `'pcm' | 'wav' | 'mp3' | 'opus'`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频编码格式。省略时使用服务端默认值。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `sampleRate`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `8000 | 16000 | 22050 | 24000 | 44100 | 48000`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频采样率（Hz），与编码格式匹配；省略时由服务端决定。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `volume`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        音量，范围 `[0,100]`，服务端默认 `50`。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `rate`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        语速，范围 `[0.5,2.0]`，服务端默认 `1.0`。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `pitch`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        音调，范围 `[0.5,2.0]`，服务端默认 `1.0`。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `wordTimestampEnabled`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `boolean`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        是否返回字级时间戳，默认 `false`。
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
        **提示：** 使用 qwen-audio-3.1-tts-flash 的多语种与方言音色时，可通过此参数指定语种或方言。具体用法请参见[多语种与方言音色的设置方法](/developer-guides/speech/voice-list/qwen-audio-tts#qwen-tts31-language-hints)。

        目标语言提示，当前仅第一个元素生效。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `instruction`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        方言、情感或角色等合成指令。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `parameters`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `TtsSynthesisParameters`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        其他合成参数，如 `enable_ssml`、`seed` 和 `hot_fix`。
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
        `parameters.enable_ssml`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `boolean`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        开启 SSML。一次任务只发送一次完整的非空 SSML 文本；[使用限制](/developer-guides/speech/ssml)。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `parameters.bit_rate`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        MP3/Opus 码率（kbps），参数范围 `[6,510]`，默认 `32`。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `parameters.seed`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        随机种子，范围 `[0,65535]`。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `parameters.hot_fix`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `Record<string, unknown>`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        热修复配置，通过 `parameters.hot_fix` 传入；结构见[客户端事件](/api-reference/speech-synthesis/qwen-audio-tts/client-events)。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `parameters.enable_markdown_filter`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `boolean`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        是否启用 Markdown 过滤。启用后，服务会在合成前将 Markdown 转换成适合朗读的文本。

        默认值：`false`。设为 `true` 启用。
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
        `synthesize(text: string)`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `Promise<Buffer>`
      </td>

      <td style={{ verticalAlign: "top" }}>
        合成完整文本并返回音频，文本最多 20000 字符。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `begin()`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `Promise<void>`
      </td>

      <td style={{ verticalAlign: "top" }}>
        启动流式合成任务，完成后可发送文本。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `sendText(text: string)`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        发送文本片段；每次最多 20000 字符，单任务累计最多 200000 字符。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `end()`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `Promise<Buffer>`
      </td>

      <td style={{ verticalAlign: "top" }}>
        结束文本输入，等待合成完成并返回完整音频。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `cancel()`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        发送取消合成的请求。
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

通过 `on(event, listener)` 注册回调；完整事件字段见[服务端事件](/api-reference/speech-synthesis/qwen-audio-tts/server-events)。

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
        `sentenceBegin`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `{ index: number; text: string }`
      </td>

      <td style={{ verticalAlign: "top" }}>
        开始合成一个句子。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `sentenceEnd`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `{ index: number; text: string; characters?: number; words?: TtsWord[]; usage?: TtsUsage }`
      </td>

      <td style={{ verticalAlign: "top" }}>
        句子合成完成；可获取字级时间戳及原始用量。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `finished`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `{ taskId: string; characters?: number; usage?: TtsUsage }`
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
