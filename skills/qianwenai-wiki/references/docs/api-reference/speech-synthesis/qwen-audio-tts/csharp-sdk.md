> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-Audio-TTS C# SDK

> 通过 C# SDK 调用 Qwen-Audio-TTS 合成语音并接收音频分片。

## 快速开始 <span id="quick-start" />

<span id="installation" />按[安装 SDK](/api-reference/qwen-audio-realtime/csharp-sdk#install-sdk)安装 SDK 并配置 API Key。

<span id="model-qwen-audio-tts" />用 `longanfengyue_v3.1` 音色分段合成两句话，将收到的音频依次写入 `output.wav`。运行后即可播放该文件。

```csharp expandable
using DashScope.Speech;

await using var client = new CosyVoiceSpeechSynthesizer(new CosyVoiceSynthesizerOptions
{
    Model = "qwen-audio-3.1-tts-flash",
    Voice = "longanfengyue_v3.1",
    Url = "wss://maas.qianwenaiapi.com/api-ws/v1/inference",
    Format = "wav",
    SampleRate = 16000,
});

using var output = File.Create("output.wav");
await foreach (var chunk in client.StreamAudioAsync(["今天下午三点开会。", "请提前入场。"]))
{
    await output.WriteAsync(chunk);
}
```

## 调用步骤 <span id="workflow" />

1. 创建 `CosyVoiceSpeechSynthesizer` 实例，选择与模型匹配的音色和输出格式，并按需订阅 `AudioReceived`、`SentenceProgress` 等事件。
2. 使用 `SendTextAsync` 时，调用 `StartAsync` 建立连接并发送 `run-task`。
3. 调用 `SendTextAsync` 分段发送文本；若已有完整分段文本，也可直接调用 `StreamAudioAsync` 或 `SynthesizeAsync`，无需先调用 `StartAsync`。
4. 在 `AudioReceived` 中接收音频分片，在 `SentenceProgress` 中获取句级进度与时间戳（使用 `StreamAudioAsync` 时直接按顺序读取返回的音频分片）。
5. 使用 `SendTextAsync` 时，文本发送完毕后调用 `StopAsync`，等待 `task-finished`（即 `SynthesisCompleted`）。
6. 如需中断当前合成任务但保留连接，可调用 `CancelSynthesisKeepConnectionAsync`；不再使用时调用 `DisposeAsync` 释放连接。

## 参数说明 <span id="options" />

<span id="api-reference" />创建 `CosyVoiceSpeechSynthesizer` 时传入 `CosyVoiceSynthesizerOptions`。`EnableSsml`、`WordTimestampEnabled`、`EnableAigcTag` 和 `EnableMarkdownFilter` 为 `null` 时，SDK 仍会将其作为 `false` 发送。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "22%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "43%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>参数</th>
      <th style={{ verticalAlign: "top" }}>类型</th>
      <th style={{ verticalAlign: "top" }}>默认值</th>
      <th style={{ verticalAlign: "top" }}>说明</th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `Model`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `qwen-audio-3.1-tts-flash`
      </td>

      <td style={{ verticalAlign: "top" }}>
        模型 ID；显式指定本系列模型。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `Voice`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `longanfengyue_v3.1`
      </td>

      <td style={{ verticalAlign: "top" }}>
        与所选模型匹配的音色 ID，参见 [Qwen-Audio-TTS 可用音色](/developer-guides/speech/voice-list/qwen-audio-tts)或 [CosyVoice 可用音色](/developer-guides/speech/voice-list/cosyvoice)。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `Format`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `pcm`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频格式。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `SampleRate`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `int`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `22050`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频采样率，单位 Hz。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `Volume`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `int?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音量，取值 0 至 100。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `Rate`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `double?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        语速倍率。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `Pitch`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `double?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        语调倍率。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `BitRate`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `int?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        输出码率，取值 `6` 至 `510` kbps，仅在 `Format` 为 `opus` 或 `mp3` 时生效。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `Seed`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `int?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        随机种子。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `EnableSsml`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `bool?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是否开启 SSML 解析。

        <Note>
          通过一次 `continue-task` 发送完整的 SSML 文本；使用 `SynthesizeAsync` 时只传入一个文本分段。音频可流式接收。
        </Note>
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `WordTimestampEnabled`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `bool?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是否返回字词级时间戳。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `LanguageHints`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `IList<string>?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        在 `qwen-audio-3.1-tts-flash` 的多语种或方言音色上，设置方法见 [Qwen-Audio-TTS](/developer-guides/speech/voice-list/qwen-audio-tts)。CosyVoice 用此字段指定合成目标语言，只处理第一个值，取值见 [CosyVoice · 客户端事件](/api-reference/speech-synthesis/cosyvoice/client-events)。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `Instruction`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音色指令。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `EnableAigcTag`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `bool?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是否嵌入 AIGC 隐性标识（`wav`、`mp3`、`opus` 格式生效）。

        <Note>
          在 CosyVoice 系列中，仅 `cosyvoice-v3-flash`、`cosyvoice-v3-plus`、`cosyvoice-v2` 支持此参数。
        </Note>
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AigcPropagator`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        AIGC 内容传播者标识。

        <Note>
          仅在 `EnableAigcTag` 为 `true` 时下发；在 CosyVoice 系列中，仅 `cosyvoice-v3-flash`、`cosyvoice-v3-plus`、`cosyvoice-v2` 支持。
        </Note>
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AigcPropagateId`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        AIGC 内容传播行为标识。

        <Note>
          仅在 `EnableAigcTag` 为 `true` 时下发；在 CosyVoice 系列中，仅 `cosyvoice-v3-flash`、`cosyvoice-v3-plus`、`cosyvoice-v2` 支持。
        </Note>
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `HotFixJson`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        文本热修复配置，传入包含 `pronunciation` 和 `replace` 规则的 JSON 对象字符串。

        <Note>
          仅 Qwen-Audio-TTS 支持此参数。
        </Note>
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `ExtraParametersJson`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        JSON 对象字符串，合并到协议的 `parameters` 对象。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `EnableMarkdownFilter`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `bool?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是否过滤输入中的 Markdown 标记。

        <Note>
          `cosyvoice-v2` 不支持此参数。
        </Note>
      </td>
    </tr>
  </tbody>
</table>
