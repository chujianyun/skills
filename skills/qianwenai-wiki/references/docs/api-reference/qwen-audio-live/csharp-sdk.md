> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-Audio-Live C# SDK

> 通过 WebSocket 建立全双工语音会话，接收回复字幕和音频。

## 前提条件

下载并解压 [Bailian.DashScope-1.2.0.zip](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9133.zip)，将解压后的 `packages/` 目录作为本地 NuGet 源添加 `Bailian.DashScope` 包。设置环境变量 `DASHSCOPE_API_KEY` 为[千问AI平台 API Key](/api-reference/preparation/api-key)。

准备 `input.pcm`，格式为 16 kHz、16 位小端、单声道裸 PCM。可用 FFmpeg 转换录音。

```bash
ffmpeg -i input.wav -ar 16000 -ac 1 -f s16le input.pcm
```

## 快速开始

创建 .NET 控制台项目，安装 SDK 后将以下代码保存为 `Program.cs`，执行 `dotnet run`。

```csharp expandable
using DashScope.Qwen;

var input = await File.ReadAllBytesAsync("input.pcm");
if (input.Length == 0 || input.Length % 2 != 0)
    throw new ArgumentException("input.pcm must contain 16-bit PCM samples.");

await using var output = File.Create("reply.pcm");
await using var live = new QwenLiveConversation(new QwenLiveConversationOptions
{
    Url = "wss://maas.qianwenaiapi.com/api-ws/v1/live",
    Model = "qwen-audio-3.1-live",
    FrontModel = "qwen-audio-4.0-realtime-preview",
    TurnDetectionMode = QwenLiveTurnMode.Duplex,
    Voice = "yunshu",
    Delegation = QwenLiveDelegationMode.Client
});
live.AssistantTextDelta += (_, e) => Console.Write(e.Text);
live.AssistantAudioChunk += (_, e) => output.Write(e.Pcm);
live.ErrorOccurred += (_, e) => Console.Error.WriteLine(e.ServerErrorMessage ?? e.ToString());

var configured = new TaskCompletionSource(TaskCreationOptions.RunContinuationsAsynchronously);
live.RawServerEvent += (_, e) =>
{
    if (e.Type == "session.updated")
        configured.TrySetResult();
};
await live.ConnectAsync();
await configured.Task.WaitAsync(TimeSpan.FromSeconds(10));
const int frameSize = 1280;
for (var offset = 0; offset < input.Length; offset += frameSize)
{
    await live.AppendAudioAsync(input.AsMemory(offset, Math.Min(frameSize, input.Length - offset)));
    await Task.Delay(40);
}

var silence = new byte[frameSize];
for (var i = 0; i < 25; i++)
{
    await live.AppendAudioAsync(silence);
    await Task.Delay(40);
}

await Task.Delay(TimeSpan.FromSeconds(30));
await live.FinishAsync();
Console.WriteLine($"\nSession duration: {live.Usage?.Seconds} s");
```

终端显示回复字幕，`reply.pcm` 保存 24 kHz、16 位小端、单声道语音。示例为回复预留 30 秒。实际应用应在接收完本轮回复后再关闭会话。

## 会话参数

| 参数                  | 说明                                                 |
| ------------------- | -------------------------------------------------- |
| `Model`             | 连接使用的模型 ID，填 `qwen-audio-3.1-live`。                |
| `FrontModel`        | 直接与用户对话的模型。示例使用 `qwen-audio-4.0-realtime-preview`。 |
| `TurnDetectionMode` | 示例使用 `duplex`，让模型在回复时继续接收用户语音。                     |
| `Voice`             | 选择前台模型支持的音色。示例使用 `yunshu`。                         |
| `Delegation`        | 示例使用 Client 模式。若选 Responses 模式，需要配置后台模型。           |

更多会话配置见 [Qwen-Audio-Live API 参考](/api-reference/qwen-audio-live/overview)。

## 方法与事件

| 方法                                                                   | 用途                                               |
| -------------------------------------------------------------------- | ------------------------------------------------ |
| `ConnectAsync`                                                       | 建立连接，等待 `session.created`，然后发送 `session.update`。 |
| `AppendAudioAsync`                                                   | 发送一帧音频。                                          |
| `MuteInputAsync` / `UnmuteInputAsync`                                | 暂停或恢复输入。                                         |
| `SendUserTextAsync` / `SendItemAsync`                                | 将文本或自定义消息写入会话。                                   |
| `SendFunctionCallOutputAsync`                                        | 将前台函数调用的结果回传到会话。                                 |
| `SendThinkingAsync` / `SendInstructionAsync` / `SendCommentaryAsync` | 向前台模型回传委派任务的进度、指令或说明。                            |
| `AppendBackendItemAsync` / `CreateBackendResponseAsync`              | 向后台追加消息或触发后台响应。                                  |
| `SendRawEventAsync`                                                  | 发送 Live 客户端事件。                                   |
| `FinishAsync`                                                        | 发送 `session.close`，等待 `session.closed` 后断开。      |
| `AbortAsync`                                                         | 立即断开，会话用量的最终值可能尚未返回。                             |

| 事件或回调                                        | 说明                                           |
| -------------------------------------------- | -------------------------------------------- |
| `SessionReady`                               | 收到会话 ID 时触发。发送音频前，先等服务端返回 `session.updated`。 |
| `UserTranscriptDelta` / `AssistantTextDelta` | 用户转写或回复字幕增量。                                 |
| `AssistantAudioChunk`                        | 回复音频分片。                                      |
| `DelegationCreated`                          | 任务委派摘要。                                      |
| `BackendEvent`                               | Responses 模式下的后台事件。                          |
| `FunctionCall`                               | 前台函数调用。                                      |
| `UsageUpdated` / `Closed`                    | 累计用量更新或会话结束。结束事件包含最终用量。                      |
| `RawServerEvent` / `ErrorOccurred`           | 其他服务端事件或错误。                                  |

- 委派摘要提供 `DelegationId`、`TaskId`、`Summary`、`OffsetMs` 和 `Context`。回传委派进度时使用委派 ID。
- `Usage` 返回最近一次用量，包括 `Seconds` 和可选的上下文窗口占用比例。正常关闭时，从 `session.closed` 获取最终用量。

音频通过 `session.input_audio.append` 发送。连接、关闭及事件字段见 [WebSocket 连接](/api-reference/qwen-audio-live/websocket-access)和[服务端事件](/api-reference/qwen-audio-live/server-events)。
