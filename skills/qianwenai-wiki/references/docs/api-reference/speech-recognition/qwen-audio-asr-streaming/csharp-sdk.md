> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-Audio-ASR-Streaming C# SDK

> 通过 C# SDK 向 Qwen-Audio-ASR-Streaming 流式发送音频并接收识别结果。

## 快速开始 <span id="quick-start" />

<span id="installation" />按[安装 SDK](/api-reference/qwen-audio-realtime/csharp-sdk#install-sdk)安装 SDK 并配置 API Key。

将[示例音频](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/zh/audios/6a4b3c2d1e0f9093.wav)保存为 `asr_example.wav`。示例分块读取文件，模拟实时输入，无需麦克风。

<span id="model-qwen-audio-asr-streaming" />识别音频，在控制台打印中间结果和每句话的最终文本。

```csharp expandable
using DashScope.Speech;

await using var client = new FunAsrSpeechTranscriber(new FunAsrTranscriberOptions
{
    Model = "qwen-audio-3.1-asr-flash-streaming",
    Url = "wss://maas.qianwenaiapi.com/api-ws/v1/inference",
    Format = "wav",
    SampleRate = 16000,
});
client.PartialResult += (_, e) => Console.WriteLine($"中间结果: {e.Sentence.Text}");
client.SentenceEnd += (_, e) => Console.WriteLine($"定稿: {e.Sentence.Text}");

using var audio = File.OpenRead("asr_example.wav");
byte[] buffer = new byte[3200];
await client.StartAsync();
int count;
while ((count = await audio.ReadAsync(buffer)) > 0)
{
    await client.SendAudioAsync(buffer.AsMemory(0, count));
    await Task.Delay(100);
}
await client.StopAsync();
```

## 调用步骤 <span id="workflow" />

1. 创建 `FunAsrSpeechTranscriber` 实例并订阅事件（如 `SentenceEnd`；需要显示中间结果时再订阅 `PartialResult`）。
2. 调用 `StartAsync` 建立连接并发送 `run-task`，等待 `task-started`。
3. 在 `TranscriberStarted` 之后调用 `SendAudioAsync` 按音频播放节奏持续上行音频帧。
4. 在 `SentenceBegin`、`PartialResult`、`SentenceEnd` 中获取中间与最终结果（`PartialResult` 的文本可能变化，以 `SentenceEnd` 的最终文本为准）。
5. 音频送完后调用 `StopAsync`，等待 `task-finished`（即 `Completed`）。
6. 不再使用时调用 `DisposeAsync` 释放连接。

## 参数说明 <span id="options" />

<span id="api-reference" />创建 `FunAsrSpeechTranscriber` 时传入 `FunAsrTranscriberOptions`。可选字段为 `null` 时不发送给服务端。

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
        `qwen-audio-3.1-asr-flash-streaming`
      </td>

      <td style={{ verticalAlign: "top" }}>
        模型 ID；显式指定本系列模型。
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
        `16000`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频采样率，单位 Hz。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `MaxSentenceSilence`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `int?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        VAD 断句的静音阈值，单位毫秒。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `MultiThresholdModeEnabled`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `bool?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是否启用多阈值 VAD 断句。

        <Note>
          仅适用于 `Qwen-Audio-ASR-Streaming` 系列。
        </Note>
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `KeepDialect`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `bool?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是否保留方言表达。

        <Note>
          仅适用于 `qwen-audio-3.1-asr-flash-streaming`。
        </Note>
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `Heartbeat`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `bool?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        持续发送静音音频时是否保持连接。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `VocabularyId`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        预编译热词表 ID。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `Vocabulary`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `IDictionary<string, int>?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        即时热词及对应权重。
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
        语种提示。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `SpeechNoiseThreshold`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `float?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        语音与噪音的判定阈值。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `SpecialWordFilter`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        敏感词过滤规则，传入 JSON 字符串。

        <Note>
          仅适用于 `Qwen-Audio-ASR-Streaming` 系列。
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
  </tbody>
</table>
