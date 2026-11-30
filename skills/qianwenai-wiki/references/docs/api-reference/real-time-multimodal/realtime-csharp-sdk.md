> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-Omni-Realtime C# SDK

> 使用 C# SDK 通过 WebSocket 调用 Qwen-Omni-Realtime。本页示例以音频为输入，返回文本和音频。

## 安装 SDK

下载 [Bailian.DashScope-1.1.0.zip](https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/files/6a4b3c2d1e0f9000.zip) 并解压。在 C# 项目中使用时，从[本地 NuGet 源安装 SDK](/api-reference/qwen-audio-realtime/csharp-sdk#install-sdk)。

## 快速开始

1. [获取 API Key](/api-reference/preparation/api-key)，并设置环境变量 `DASHSCOPE_API_KEY`。
2. 创建 .NET 10 控制台项目，安装 SDK，将[完整 C# 示例](/api-reference/qwen-audio-realtime/csharp-sdk#csharp-example)复制到 `Program.cs`。
3. 将 `input.pcm` 放到项目目录。使用 16 kHz、单声道、16 bit 小端裸 PCM。若源文件为 WAV，先转为裸 PCM。

`qwen3.8-omni-flash-realtime` 使用以下接入地址，接入方式见 [WebSocket 接入](/api-reference/real-time-multimodal/websocket-access)。示例的输出音色为 `Tina`。

```bash
export DASHSCOPE_REALTIME_URL="wss://maas.qianwenaiapi.com/api-ws/v1/realtime"
dotnet run -- input.pcm qwen3.8-omni-flash-realtime Tina
```

终端显示应答文本，应答音频写入 `output.pcm`。

## 模型配置与会话收尾

选项、方法和事件见 [C# SDK API 参考](/api-reference/qwen-audio-realtime/csharp-sdk#realtime-conversation-api)。在最后一轮 `ResponseCompleted` 后调用 `FinishAsync`。SDK 为 Omni Realtime 选择 `CloseOnly`，关闭连接即结束会话。

如需发送图片帧，可用 `SendRawEventAsync` 发送完整事件。配置、输入格式及发送顺序见 [Omni Realtime WebSocket 接入](/api-reference/real-time-multimodal/websocket-access)。
