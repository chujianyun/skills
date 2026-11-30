> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Sambert C# SDK

> 通过 C# SDK 调用 Sambert 合成语音并接收音频分片。

## 快速开始 <span id="quick-start" />

<span id="installation" />按[安装 SDK](/api-reference/qwen-audio-realtime/csharp-sdk#install-sdk)安装 SDK 并配置 API Key。

用 `sambert-zhichu-v1` 合成一句话，将音频保存为 `output.wav`。

```csharp expandable
using DashScope.Speech;

await using var client = new SambertSpeechSynthesizer(new SambertSynthesizerOptions
{
    Model = "sambert-zhichu-v1",
    Url = "wss://maas.qianwenaiapi.com/api-ws/v1/inference",
    Format = "wav",
    SampleRate = 16000,
});

var audio = await client.SynthesizeAsync("今天下午三点开会。");
await File.WriteAllBytesAsync("output.wav", audio);
```

## 调用步骤 <span id="workflow" />

1. 创建 `SambertSpeechSynthesizer` 实例（通过 `Model` 指定发音人，无需单独设置 `Voice`），并按需订阅 `SentenceTimestamps` 等事件。
2. 调用 `SynthesizeAsync` 一次提交完整文本并获取全部音频字节。
3. 如需边接收边播放，改用 `StreamAudioAsync` 逐条读取音频分片。
4. 如需字级时间戳，开启 `WordTimestampEnabled`；如需音素级时间戳，同时开启 `PhonemeTimestampEnabled`，并在 `SentenceTimestamps` 事件中接收。
5. 音频下发完成后由服务端触发 `SynthesisCompleted`；不再使用时调用 `DisposeAsync` 释放连接。

## 参数说明 <span id="options" />

<span id="api-reference" />创建 `SambertSpeechSynthesizer` 时传入 `SambertSynthesizerOptions`。`WordTimestampEnabled` 和 `PhonemeTimestampEnabled` 为 `null` 时，SDK 仍会将其作为 `false` 发送。 Sambert 每个实例一次提交完整文本，用 `Model` 选择发音人，没有独立的 `Voice` 参数。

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
        `sambert-zhichu-v1`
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
        `wav`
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
        `PhonemeTimestampEnabled`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `bool?`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是否返回音素时间戳；需同时设置 `WordTimestampEnabled=true`。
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
