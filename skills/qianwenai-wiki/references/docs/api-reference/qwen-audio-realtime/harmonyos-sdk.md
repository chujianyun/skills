> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-Audio-3.0-Realtime实时语音对话HarmonyOS SDK

> 使用Qwen-Audio-3.0-Realtime实时语音对话HarmonyOS SDK，实现实时音频输入以及语音或文本输出。

\*\*用户指南：\*\*关于模型介绍和选型建议请参见[实时语音对话](/developer-guides/speech/qwen-audio-realtime)。

## 快速开始

1. [获取与配置 API Key](/api-reference/preparation/api-key)
2. **下载 SDK 并运行示例代码：**
   - [下载最新 SDK 整合包](/api-reference/realtime-api/sdk-download)。
   - 解压 `.tar.gz` 格式的 SDK 整合包。在 `entry/libs` 目录中获取 HAR 格式 SDK，并添加到项目依赖。需要 C++ 接入时，使用整合包内的 `native/libs` 与 `native/include` 获取动态库和头文件。
   - 用 DevEco Studio 打开工程。示例代码位于`DashQwenAudioChatPage.ets`，替换 API Key 后体验功能。

### 调用步骤

1. 初始化 SDK
2. 按业务需求设置参数：通过[initialize](#initialize)接口的`parameters`参数设置[连接与控制参数](#连接与控制参数)；通过[setParams](#setparams)接口设置[语音对话效果参数](#语音对话效果参数)。
3. 调用[startDialog](#startdialog)启动对话流程。
4. 在[onNuiAudioStateChanged](#onnuiaudiostatechanged-监听音频状态)回调中，根据音频状态开启录音设备。
5. 在[onNuiNeedAudioData](#onnuineedaudiodata-填充待处理音频数据)回调中持续提供录音数据，或者通过[updateAudio](#updateaudio)持续推送录音数据。
6. 在[onNuiAssistEventCallback](#onnuiassisteventcallback-辅助数据和信息结果)回调中持续获得 AI 返回的语音数据。
7. 在[onNuiEventCallback](#onnuieventcallback-监听事件信息)回调中监听事件并获取事件信息。
8. 调用[stopDialog](#stopdialog)停止对话，并通过监听EVENT\_TRANSCRIBER\_COMPLETE事件确认对话已结束。
9. 当对话功能不再使用时，调用[release](#release)接口释放 SDK 资源。

## 音频设备管理

与 Android 使用 `AudioRecord` / `AudioTrack` 不同，HarmonyOS 通过 `@kit.AudioKit` 提供音频采集与播放能力，分别使用 `AudioCapturer`（录音）和 `AudioRenderer`（播放）。本产品样例已封装为 `AudioRecorder.ets` 与 `AudioPlayer.ets` 两个工具类，可直接复用。

### 录音（AudioCapturer）

- **创建**：通过 `audio.createAudioCapturer(capturerOptions)` 异步创建，采样率固定 16kHz、16bit、单声道（`SAMPLE_RATE_16000`/`CHANNEL_1`/`SAMPLE_FORMAT_S16LE`/`ENCODING_TYPE_RAW`）。
- **音源**（`audio.SourceType`）：
  - `SOURCE_TYPE_MIC`：麦克风原始音源，用于开启 SDK 内部 AEC 时使用（数据经 `updateAudio` 送至 SDK）。
  - `SOURCE_TYPE_VOICE_COMMUNICATION`：通话音源，系统采集时已做回声消除，用于关闭 SDK 内部 AEC 时使用（音频经 `onNuiNeedAudioData` 拉取）。
- **数据事件**：通过 `capturer.on('readData', (buffer: ArrayBuffer) => void)` 持续获得录音数据。
- **状态事件**：通过 `capturer.on('stateChange', (state: audio.AudioState) => void)` 监听，`STATE_RUNNING` 表示开始录音，`STATE_STOPPED` 表示停止。
- **控制**：`start()` 开始、`stop()` 停止、`release()` 释放。

```typescript
import { audio } from '@kit.AudioKit';

const audioStreamInfo: audio.AudioStreamInfo = {
  samplingRate: audio.AudioSamplingRate.SAMPLE_RATE_16000,
  channels: audio.AudioChannel.CHANNEL_1,
  sampleFormat: audio.AudioSampleFormat.SAMPLE_FORMAT_S16LE,
  encodingType: audio.AudioEncodingType.ENCODING_TYPE_RAW
};
const audioCapturerInfo: audio.AudioCapturerInfo = {
  source: audio.SourceType.SOURCE_TYPE_MIC,
  capturerFlags: 0
};
const options: audio.AudioCapturerOptions = { streamInfo: audioStreamInfo, capturerInfo: audioCapturerInfo };

audio.createAudioCapturer(options).then((capturer) => {
  capturer.on('readData', (buffer: ArrayBuffer) => {
    // 将录音数据送入SDK
    nuiInstance.updateAudio(buffer, false);
  });
  capturer.start();
});
```

> **注意**：HarmonyOS 的 `AudioCapturer` 为异步创建，创建完成后才能调用 `start()`。因此不要在 `STATE_OPEN` 时新建并立即启动录音器——应先创建完毕，再在 `STATE_OPEN` 回调中 `start()`（样例在 `doInit` 阶段创建，`onNuiAudioStateChanged` 阶段启动）。

### 播放（AudioRenderer）

- **创建**：通过 `audio.createAudioRenderer(rendererOptions)` 异步创建。
- **采样率**：DashScope realtime 合成的语音回答音频为 24kHz（`AudioPlayer` 构造时传入）。
- **数据事件**：通过 `renderer.on('writeData', (data: ArrayBuffer): audio.AudioDataCallbackResult => ...)` 拉取待播放音频，返回 `AudioDataCallbackResult.VALID` 表示已填充数据，`INVALID` 表示无数据。
- **状态事件**：通过 `renderer.on('stateChange', (state: audio.AudioState) => void)` 监听播放入口/结束。
- **控制**：`start()` 开始、`stop()` 停止、`pause()` 暂停（暂停会保留已缓冲数据）。

```typescript
import { audio } from '@kit.AudioKit';

const audioStreamInfo: audio.AudioStreamInfo = {
  samplingRate: audio.AudioSamplingRate.SAMPLE_RATE_24000,
  channels: audio.AudioChannel.CHANNEL_1,
  sampleFormat: audio.AudioSampleFormat.SAMPLE_FORMAT_S16LE,
  encodingType: audio.AudioEncodingType.ENCODING_TYPE_RAW
};
const audioRendererInfo: audio.AudioRendererInfo = {
  usage: audio.StreamUsage.STREAM_USAGE_VOICE_ASSISTANT,
  rendererFlags: 0
};
const options: audio.AudioRendererOptions = { streamInfo: audioStreamInfo, rendererInfo: audioRendererInfo };

audio.createAudioRenderer(options, (err, renderer) => {
  renderer.on('writeData', (data: ArrayBuffer): audio.AudioDataCallbackResult => {
    // 从队列取出AI返回的音频填入data, 返回VALID/INVALID
    return audio.AudioDataCallbackResult.VALID;
  });
  renderer.start();
});
```

> **AEC 参考信号**：开启 SDK 内部 AEC 时，播放器输出的音频需作为参考信号送入 SDK，调用 `nuiInstance.pushReferenceData(data, false)`（对应 Android `updateRefAudio`）。

### 权限声明

使用录音功能需在 `module.json5` 中声明麦克风权限：

```json
{
  "requestPermissions": [
    { "name": "ohos.permission.MICROPHONE" }
  ]
}
```

## 请求参数

### 连接与控制参数

通过在[initialize](/api-reference/qwen-audio-realtime/harmonyos-sdk#initialize)接口的`parameters`参数中传入一个 JSON 字符串来配置。

\*\*参数示例：\*\*以下为 JSON 字符串示例，参数未完整列出。请按实际需求在编码时补充：

```
{
示例使用 `qwen-audio-3.1-realtime-plus`。更换模型时，请同步修改 URL 中的 `model` 和[语音对话效果参数](#conversation-parameters)中的 `nls_config.model`。

    "url": "wss://maas.qianwenaiapi.com/api-ws/v1/realtime?model=qwen-audio-3.1-realtime-plus",
    "apikey": "st-****",
    "device_id": "my_device_id",
    "service_mode": "1"
}
```

**参数说明**

| **参数**                                  | **类型**    | **是否必须** | **说明**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| --------------------------------------- | --------- | -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `url`                                   | `String`  | 是        | 服务地址，固定为 `wss://maas.qianwenaiapi.com/api-ws/v1/realtime?model=`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `apikey`                                | `String`  | 是        | API Key。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `service_mode`                          | `String`  | 是        | 运行模式。实时语音对话固定为 `"1"`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `device_id`                             | `String`  | 是        | 用于标识终端用户的唯一字符串，可设为应用内用户 ID或客户端生成的设备唯一标识符。此 ID主要用于日志追踪和问题排查。                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| audio\_update\_manually                 | `String`  | 否        | 是否启用主动推送音频数据模式，默认值："false"。 <br />当设置为"true"启用主动推送音频数据模式时，且SDK版本支持端侧音频能力（如AEC、VAD），则默认开启端侧音频能力。                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| workspace                               | `String`  | 否        | 当参数audio\_update\_manually设置为"true"时，且启用端侧音频能力（如AEC、VAD）时，必须设置workspace，即端侧资源文件存储的路径。                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `debug_path`                            | `String`  | 否        | 日志文件的存储路径。 此参数仅在调用[initialize](/api-reference/qwen-audio-realtime/harmonyos-sdk#initialize)接口时将`save_log`设为true时生效。此时必须设置日志文件路径，否则将报错。 本地最多保留两个日志文件。                                                                                                                                                                                                                                                                                                                                                                                |
| `save_wav`                              | `String`  | 否        | 是否保存调试用的音频文件。音频文件保存于`debug_path`下。<br />默认值："false"。<br />取值范围：<ul><li>"true"：是</li><li>"false"：否</li></ul>此参数仅在调用[initialize](/api-reference/qwen-audio-realtime/harmonyos-sdk#initialize)接口时将`save_log`设为true时生效。同时，`debug_path`也必须被设置。                                                                                                                                                                                                                                                                                           |
| `max_log_file_size`                     | `int`     | 否        | 设定日志文件的最大字节数。<br />此参数仅在调用[initialize](/api-reference/qwen-audio-realtime/harmonyos-sdk#initialize)接口时将`save_log`设为true时生效。<br />默认值：104857600（100 × 1024 × 1024 字节, 即 100MiB）。                                                                                                                                                                                                                                                                                                                                                     |
| `log_track_level`                       | `int`     | 否        | 控制通过日志回调（`onNuiLogTrackCallback`）对外发送的日志内容的过滤级别。<br />默认值：2。<br />取值范围：<ul><li>0：`LOG_LEVEL_VERBOSE`</li><li>1：`LOG_LEVEL_DEBUG`</li><li>2：`LOG_LEVEL_INFO`</li><li>3：`LOG_LEVEL_WARNING`</li><li>4：`LOG_LEVEL_ERROR`</li><li>5：`LOG_LEVEL_NONE`（表示关闭此功能）</li></ul>注意：`log_track_level`与`level`（通过[initialize](/api-reference/qwen-audio-realtime/harmonyos-sdk#initialize)接口设置）共同决定最终回调的日志。一条日志的级别数值必须同时大于或等于`log_track_level`和`level`的值，才会被回调。例如，`log_track_level`设为2 (INFO)，`level`设为3 (WARNING)，则只有WARNING及以上级别（数值>=3）的日志才会被回调。 |
| aec\_params                             | `object`  | 否        | 端侧AEC能力高级参数配置对象。当参数audio\_update\_manually设置为"true"时才启用此配置对象。                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| aec\_params.enable\_aec                 | `boolean` | 否        | 是否开启端侧AEC回声消除能力。<br />当参数audio\_update\_manually设置为"true"时，且SDK版本支持端侧AEC音频能力，则默认开启。                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| aec\_params.save\_audio                 | `boolean` | 否        | 是否开启端侧AEC回声消除模块音频存储功能。 当`save_wav`为"true"，且设置了`debug_path`，则默认开启，将AEC运行音频数据存储到`debug_path`下。                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| aec\_params.enable\_aec\_data\_callback | `boolean` | 否        | 是否将AEC后的数据送给用户，默认false；开启后在onNuiAssistEventCallback的EVENT\_AEC\_DATA接收。                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| vad\_params                             | `object`  | 否        | 端侧VAD能力高级参数配置对象。<br />当参数audio\_update\_manually设置为"true"时才启用此配置对象。                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| vad\_params.enable\_vad                 | `boolean` | 否        | 是否开启端侧VAD人声检测能力。 <br />当参数audio\_update\_manually设置为"true"时，且SDK版本支持端侧VAD音频能力，则默认开启。                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| vad\_params.save\_audio                 | `boolean` | 否        | 是否开启端侧VAD人声检测模块音频存储功能。 <br />当`save_wav`为"true"，且设置了`debug_path`，则默认开启，将VAD运行音频数据存储到`debug_path`下。                                                                                                                                                                                                                                                                                                                                                                                                                                  |

### 语音对话效果参数 <span id="conversation-parameters" />

通过在[setParams](/api-reference/qwen-audio-realtime/harmonyos-sdk#setparams)接口的`params`参数中传入一个 JSON 字符串来配置。

\*\*参数示例：\*\*以下为 JSON 字符串示例，参数未完整列出。请按实际需求在编码时补充：

```
{
    "service_type": 4,
    "nls_config": {
        "model": "qwen-audio-3.1-realtime-plus",
        "sr_format": "pcm"
    }
}
```

**参数说明**

| **一级参数**                                            | **类型**    | **是否必须** | **说明**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| --------------------------------------------------- | --------- | -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `service_type`                                      | `int`     | 是        | 语音服务类型。实时语音对话固定为 `4`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `nls_config`                                        | `object`  | 是        | 语音对话核心配置对象，包含模型选择、对话效果控制等关键参数。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `nls_config.model`                                  | `string`  | 是        | 指定模型名。支持qwen-audio-3.1-realtime-plus、qwen-audio-3.1-realtime-flash、qwen-audio-3.0-realtime-plus和qwen-audio-3.0-realtime-flash系列模型。                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `nls_config.sr_format`                              | `string`  | 是        | 输入音频格式。当前仅支持 `pcm`（16kHz 16bit 单声道），为默认值。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `nls_config.modalities`                             | `string`  | 否        | array 格式的字符串，模型输出模态设置，可选值：<ul><li>`["text"]`：仅输出文本。</li><li>`["audio", "text"]`（默认值）：同时输出文本和音频。</li></ul>                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| nls\_config.voice                                   | `string`  | 否        | TTS 音色名称。3.1 Plus/Flash 的默认值为 `longanqian_v3.1`，3.0 Plus/Flash 的默认值为 `longanqian`。仅可在第一次 `session.update` 中设置，后续传入将被忽略。<ul><li><strong>3.1 Plus/Flash 系统音色</strong>：可选值包括 `longanqian_v3.1` 和 3.1 TTS Plus/Flash 音色列表中的全部音色，完整范围请参见[音色配置](/developer-guides/speech/qwen-audio-realtime#音色配置)。</li><li><strong>3.0 Plus/Flash 系统音色</strong>：`longanqian`、`longanlingxin`、`longanlingxi`、`longanxiaoxin`、`longanlufeng`。</li><li><strong>声音复刻音色</strong>：通过声音复刻 API 创建，将返回的 `voice_id` 填入此参数。详见[音色配置](/developer-guides/speech/qwen-audio-realtime#音色配置)。</li></ul> |
| nls\_config.enable\_speech\_emotion                 | `boolean` | 否        | 是否开启情绪增强功能。开启后，回复音色的情绪变化更明显。默认值：`true`。可选值：`true`、`false`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| nls\_config.instructions                            | `string`  | 否        | 系统指令，用于设定模型的角色身份、回答风格和行为偏好。对整个会话生效。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| nls\_config.max\_history\_turns                     | `int`     | 否        | 允许单次请求的最大历史 QA 轮数。取值范围为 1-50，默认值为 20。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| nls\_config.tools                                   | `string`  | 否        | array 格式的字符串。Function Calling 工具定义列表。配置后模型可根据用户输入自主决定是否调用工具。<br />内部参数说明：<br />**type**`string`**（必选）**<br />固定为 `function`。<br />**function.name**`string`**（必选）**<br />工具函数名称。<br />**function.description**`string`（可选）<br />对工具函数功能的描述，模型据此判断是否调用该工具。<br />**function.parameters**`object`（可选）<br />对工具函数入参的描述，模型据此提取所需入参。若函数无需入参，可不指定。<br />示例： 示例 1 请参见表格下方                                                                                                                                                                                                 |
| nls\_config.turn\_detection                         | `string`  | 否        | 以下轮次检测字段说明适用于 `qwen-audio-3.1-realtime-plus`、`qwen-audio-3.1-realtime-flash`、`qwen-audio-3.0-realtime-plus` 和 `qwen-audio-3.0-realtime-flash`。JSON 对象形式的字符串。轮次检测配置。不设置时则切换为 push-to-talk 模式（手动提交音频并触发推理）。否则启用双工对话模式。                                                                                                                                                                                                                                                                                                                                              |
| nls\_config.turn\_detection.type                    | `string`  | 否        | VAD 类型，可选值：<ul><li>`server_vad`（默认值）：基于声学特征检测语音起止，自动触发推理。</li><li>`smart_turn`：融合声学感知与语义理解的智能轮次检测，通过声学与语义双重判断轮次边界。无语义的声音（如”嗯”、”啊”）不会触发对话轮或打断模型播报。</li><li>`smart_turn_v2`（推荐使用）：在 `smart_turn` 基础上增强对话上下文理解，更好地判断多人场景中的交互意图。减少旁人说话或无关插话造成的误回复、误打断。</li></ul>                                                                                                                                                                                                                                                                                                      |
| nls\_config.turn\_detection.threshold               | float     | 否        | VAD 灵敏度。适用于 `server_vad`、`smart_turn` 和 `smart_turn_v2`。值越低，越容易将微弱声音（包括背景噪音）识别为语音；值越高，越需要清晰、响亮的语音才能触发检测。<br />取值范围为\[-1.0, 1.0]，默认值为 0.5。                                                                                                                                                                                                                                                                                                                                                                                                                         |
| nls\_config.turn\_detection.silence\_duration\_ms   | `int`     | 否        | 语音结束后的最短静音时间（毫秒）。**仅在 server\_vad 模式下生效（smart\_turn 和 smart\_turn\_v2 模式下无效）**。静音达到该时长后，触发模型响应。值越低，响应越快，但短暂停顿也可能误触发。<br />取值范围为\[200, 6000]，默认值为 800。对话场景推荐 400-800。                                                                                                                                                                                                                                                                                                                                                                                              |
| nls\_config.turn\_detection.voiceprint\_audio\_urls | `string`  | 否        | array形式的字符串。\*\*在 smart\_turn 和 smart\_turn\_v2 模式下生效。\*\*目标用户预录音频的公网可访问 URL 列表，用于说话人增强。模型通过这些音频在双工对话中锁定目标说话人，忽略旁人声音和背景噪声。最多支持 5 个 URL。音频格式要求：16kHz PCM 或 WAV。                                                                                                                                                                                                                                                                                                                                                                                                    |

**示例 1（说明）**：

```json
[
 {
 "type": "function",
 "function": {
 "name": "get_weather",
 "description": "查询指定城市的天气信息。",
 "parameters": {
 "type": "object",
 "properties": {
 "city": {
 "type": "string",
 "description": "城市"
 }
 },
 "required": [
 "city"
 ]
 }
 }
 }
]
```

## 关键接口

### NativeNui

#### initialize

初始化语音对话SDK 实例。SDK 为单例模式，在调用[release](#release)前禁止重复初始化。

此接口会引起阻塞，应在非UI 线程调用。

**方法签名**

```typescript
public initialize(callback: INativeNuiCallback,
                  parameters: string,
                  level: number,
                  save_log: boolean = false): number
```

**参数说明**

| **参数**       | **类型**               | **说明**                                                                                    |
| ------------ | -------------------- | ----------------------------------------------------------------------------------------- |
| `callback`   | `INativeNuiCallback` | 事件和数据回调接口的实现。                                                                             |
| `parameters` | `string`             | JSON 字符串，包含鉴权、连接和调试参数。参见[连接与控制参数](#连接与控制参数)。                                              |
| `level`      | `number`             | 控制SDK自身日志的打印级别。                                                                           |
| `save_log`   | `boolean`            | 是否保存本地日志。若为`true`，须在[连接与控制参数](#连接与控制参数)中通过`debug_path`指定路径，并可通过`max_log_file_size`设置文件大小。 |

#### setParams

以 JSON 格式设置[语音对话效果参数](#语音对话效果参数)。在[startDialog](#startdialog)之前调用。

**方法签名**

```typescript
public setParams(params: string): number
```

**参数说明**

| **参数**   | **类型**   | **说明**                 |
| -------- | -------- | ---------------------- |
| `params` | `string` | [语音对话效果参数](#语音对话效果参数)。 |

#### startDialog

开始对话。

**方法签名**

```typescript
public startDialog(vad_mode: Constants.VadMode, dialog_params: string): number
```

**参数说明**

| **参数**          | **类型**              | **说明**                                                                                                                                          |
| --------------- | ------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| `vad_mode`      | `Constants.VadMode` | VAD模式。固定为`Constants.VadMode.TYPE_P2T`。                                                                                                          |
| `dialog_params` | `string`            | 如果[连接与控制参数](#连接与控制参数)的`apikey`参数使用的是[临时API Key](/api-reference/more/generate-a-temporary-api-key)，当其过期时，可在此处进行更新。<br />内容为JSON 格式： 示例 1 请参见表格下方 |

**示例 1（说明）**：

```json
{
 "apikey": "st-****"
}
```

#### stopDialog

结束对话，调用该接口后，服务端将返回最终对话结果并结束任务。

**方法签名**

```typescript
public stopDialog(): number
```

#### cancelDialog

立即结束对话，调用该接口后，不等待服务端返回最终对话结果就立即结束任务。

**方法签名**

```typescript
public cancelDialog(): number
```

#### dialogAction

在交互过程中下发对话动作指令，用于更新对话上下文等运行时行为。

**方法签名**

```typescript
public dialogAction(params: string): number
```

**参数说明**

| **参数**                    | **类型**   | **说明**                                                                                                                                                                                                                      |
| ------------------------- | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `params`                  | `string` | JSON 形式的字符串，用于更新对话上下文等运行时行为。                                                                                                                                                                                                |
| `params.type`             | `String` | 固定"action"。                                                                                                                                                                                                                 |
| `params.command`          | `String` | 具体的运行指令，当前支持"function\_call"、"play\_start"、"play\_over"。<ul><li>`function_call`：更新函数调用请求的指令。</li><li>`play_start`：当使用端侧AEC时，通过此指令通知SDK内部AEC播放器开始播放音频。</li><li>`play_over`：当使用端侧AEC时，通过此指令通知SDK内部AEC播放器已经播放结束。</li></ul>     |
| `params.context`          | `String` | 当`command`为`"function_call"`时，更新函数调用请求。                                                                                                                                                                                     |
| `params.context.type`     | `String` | 事件类型，当`command`为`"function_call"`时必须设置。<ul><li>`conversation.item.create`：手动向对话上下文插入一条对话项。可用于注入历史上下文、补充文本信息，或写回 Function Calling 的工具执行结果。</li><li>`response.create`：在`conversation.item.create`指令发送后，通过此指令触发二轮推理。</li></ul> |
| `params.context.item`     | `object` | `params.context.type`为conversation.item.create时必须设置，表示要创建的对话项。详见如下。                                                                                                                                                         |
| `params.context.response` | `object` | `params.context.type`为response.create时可设置，表示用于覆盖本轮推理的会话默认配置。不传时使用当前会话配置。详见如下。                                                                                                                                               |

`context.item`参数：

| **参数**    | **类型**   | **说明**                                                                                                                                                                                                                                                                                                      |
| --------- | -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| id        | `String` | 可选。对话项的唯一标识符。不传时由服务端自动生成。若指定的 ID 已存在于对话中，会返回错误。                                                                                                                                                                                                                                                             |
| type      | `String` | 必选。对话项类型，可选值：<ul><li>`message`：普通对话消息。</li><li>`function_call`：函数调用请求。通常由服务端生成，客户端也可用于补充历史上下文。</li><li>`function_call_output`：工具执行结果。客户端收到 `function_call` 后执行工具，并用该类型写回结果。</li></ul>                                                                                                                       |
| role      | `String` | `message` 类型必选。消息角色，可选值：`system`、`user`、`assistant`。                                                                                                                                                                                                                                                        |
| content   | array    | `message` 类型必选。消息内容列表。每个元素包含 `type` 和对应的数据字段。<br />**各 role 支持的 content 类型**：<br />**system**<br />`input_text`：系统消息，必填字段 `text`。<br />**user**<ul><li>`input_text`：用户文本输入，必填字段 `text`。</li><li>`input_audio`：用户音频输入，必填字段 `audio`（Base64 编码）。</li></ul>**assistant**<br />`output_text`：助手文本输出，必填字段 `text`。 |
| call\_id  | `String` | （`function_call` / `function_call_output` 类型必选）<br />函数调用的唯一标识符，用于关联请求和结果。                                                                                                                                                                                                                                  |
| name      | `String` | （`function_call` 类型必选）<br />要调用的函数名称。                                                                                                                                                                                                                                                                       |
| arguments | `String` | `function_call` 类型必选）<br />函数调用参数，JSON 字符串格式。                                                                                                                                                                                                                                                               |
| output    | `String` | （`function_call_output` 类型必选）<br />工具执行结果，JSON 字符串格式。                                                                                                                                                                                                                                                       |

`context.response`参数：

| **参数**     | **类型**  | **说明**                                                                                                    |
| ---------- | ------- | --------------------------------------------------------------------------------------------------------- |
| modalities | `array` | array 格式的字符串，模型输出模态设置，可选值：<ul><li>`["text"]`：仅输出文本。</li><li>`["audio", "text"]`（默认值）：同时输出文本和音频。</li></ul> |
| voice      | string  | 覆盖本轮的 TTS 音色。                                                                                             |

示例：

```
{
  "type": "action",
  "command": "function_call",
  "context": {
    "item": {
      "call_id": "call_xxxx",
      "output": "{\"city\":\"杭州\",\"condition\":\"晴\",\"temperature\":18}",
      "type": "function_call_output"
    },
    "type": "conversation.item.create"
  }
}

{
  "type": "action",
  "command": "function_call",
  "context": {
    "response": {
      "modalities": [
        "text",
        "audio"
      ]
    },
    "type": "response.create"
  }
}
```

#### updateAudio

参数audio\_update\_manually设置为"true"时，录音数据不再是通过onNuiNeedAudioData填入，而是用此接口主动推送。

**方法签名**

```typescript
public updateAudio(data: ArrayBuffer, first_pack: boolean): number
```

**参数说明**

| **参数**       | **类型**        | **说明**                               |
| ------------ | ------------- | ------------------------------------ |
| `data`       | `ArrayBuffer` | 推送的音频数据（PCM）。                        |
| `first_pack` | `boolean`     | 是否为首包。SDK内部会按`data.byteLength`计算字节数。 |

#### pushReferenceData（对应Android updateRefAudio）

参数audio\_update\_manually设置为"true"时，且启用了端侧AEC回声消除能力，则需要用此接口推送播放器播放的音频数据作为参考信号。

**方法签名**

```typescript
public pushReferenceData(data: ArrayBuffer, first_pack: boolean): number
```

**参数说明**

| **参数**       | **类型**        | **说明**                               |
| ------------ | ------------- | ------------------------------------ |
| `data`       | `ArrayBuffer` | 推送的音频数据（PCM）。                        |
| `first_pack` | `boolean`     | 是否为首包。SDK内部会按`data.byteLength`计算字节数。 |

#### release

释放SDK所有内部资源。此方法调用后，SDK 实例将变为不可用状态，如需再次使用，必须重新调用[initialize](#initialize)进行初始化。

**方法签名**

```typescript
public release(): number
```

#### GetVersion

获得当前SDK版本信息。

**方法签名**

```typescript
public GetVersion(): string
```

**返回值说明**

当前SDK版本信息。

### INativeNuiCallback：监听回调

#### onNuiEventCallback：监听事件信息

**方法签名**

```typescript
onNuiEventCallback: (event: Constants.NuiEvent, resultCode: number, arg2: number,
                    kwsResult: KwsResult, asrResult: AsrResult) => void;
```

**参数说明**

| **参数**       | **类型**               | **说明**                        |
| ------------ | -------------------- | ----------------------------- |
| `event`      | `Constants.NuiEvent` | 回调事件。                         |
| `resultCode` | `number`             | 仅在出现 `EVENT_ASR_ERROR` 事件时有效。 |
| `arg2`       | `number`             | 保留参数。                         |
| `asrResult`  | `AsrResult`          | 语音识别结果。                       |
| `kwsResult`  | `KwsResult`          | 语音唤醒功能。无需关注该参数。               |

#### onNuiAudioStateChanged：监听音频状态

SDK 通过此回调通知何时应该开始或停止录音。

**方法签名**

```typescript
onNuiAudioStateChanged: (state: Constants.AudioState) => void
```

**AudioState状态说明**

| **状态**        | **说明**                |
| ------------- | --------------------- |
| `STATE_OPEN`  | 交互启动，可以打开录音设备进行录音。    |
| `STATE_PAUSE` | 交互停止，可以停止录音。          |
| `STATE_CLOSE` | SDK 实例已释放，可以彻底关闭录音设备。 |

#### onNuiAudioRMSChanged：监听录音音量

监听录音数据的音量，可用于UI显示。

**方法签名**

```typescript
onNuiAudioRMSChanged: (val: number) => number
```

**参数说明**

| **参数** | **类型**   | **说明**    |
| ------ | -------- | --------- |
| `val`  | `number` | 录音数据的音量值。 |

#### onNuiNeedAudioData：填充待处理音频数据

开始对话后，该回调被连续触发，需在其中提供待处理的音频数据。参数audio\_update\_manually设置为"true"时可不关注这个回调。

**方法签名**

```typescript
onNuiNeedAudioData: (buffer: ArrayBuffer) => number
```

**参数说明**

| **参数**   | **类型**        | **说明**                                      |
| -------- | ------------- | ------------------------------------------- |
| `buffer` | `ArrayBuffer` | 填充的音频数据。SDK会按`buffer.byteLength`获取期望读取的字节数。 |

**返回值说明**

实际填充的字节数。

#### onNuiAssistEventCallback：辅助数据和信息结果

此回调用于接收 SDK 内部的辅助事件和相关数据。

**方法签名**

```typescript
onNuiAssistEventCallback?: (event: Constants.NuiEvent, info: string, infoLen: number,
                            data: ArrayBuffer) => void;
```

**参数说明**

| **参数**    | **类型**               | **说明**                 |
| --------- | -------------------- | ---------------------- |
| `event`   | `Constants.NuiEvent` | `NuiEvent`事件。          |
| `info`    | `string`             | 附加信息，通常为JSON 字符串。      |
| `infoLen` | `number`             | 附加信息长度。                |
| `data`    | `ArrayBuffer`        | 附加的二进制数据，比如AI返回的TTS音频。 |

> **注意**：HarmonyOS中此回调为可选实现（`?`），不关注时可不实现。

#### onNuiLogTrackCallback：监听追踪日志

此回调用于接收 SDK 内部的详细日志，方便进行问题定位和调试。

```typescript
onNuiLogTrackCallback: (level: Constants.LogLevel, log: string) => void
```

### NuiEvent：事件类型

HarmonyOS SDK 中事件类型通过 `Constants.NuiEvent` 枚举定义，以下列出实时语音对话相关的事件：

| **事件**                                 | **说明**                            |
| -------------------------------------- | --------------------------------- |
| EVENT\_TRANSCRIBER\_STARTED            | 任务启动成功。                           |
| EVENT\_VAD\_START                      | 任务启动后即触发该事件。不代表检测到人声起点。           |
| EVENT\_VAD\_END                        | 检测到人声终点。                          |
| EVENT\_ASR\_PARTIAL\_RESULT            | 语音识别中间结果。                         |
| EVENT\_ASR\_RESULT                     | 完整的语音识别结果。                        |
| EVENT\_ASR\_ERROR                      | 语音对话过程中出现错误。                      |
| EVENT\_MIC\_ERROR                      | 因连续2秒未收到任何音频数据而触发。                |
| EVENT\_SENTENCE\_START                 | 检测到一句话开始。                         |
| EVENT\_SENTENCE\_END                   | 检测到一句话结束，此时会返回一句完整的识别结果。          |
| EVENT\_TRANSCRIBER\_COMPLETE           | 语音对话结束。                           |
| EVENT\_AUDIO\_TRANSCRIPTION            | 音频模式下的文字字幕增量事件，流式返回字幕片段。          |
| EVENT\_AUDIO\_TRANSCRIPTION\_COMPLETED | 音频模式下的字幕输出完成事件。                   |
| EVENT\_OTHER\_RESULT                   | 其他未归类事件信息，比如function\_call的返回结果等。 |
| EVENT\_ASR\_TTS\_START                 | AI开始返回TTS数据。                      |
| EVENT\_ASR\_TTS\_DATA                  | AI返回的TTS数据。                       |
| EVENT\_ASR\_TTS\_COMPLETE              | AI返回TTS数据结束。                      |
| EVENT\_RESULT\_TRANSLATED              | 翻译中间结果。                           |
| EVENT\_RESULT\_TRANSLATED\_END         | 翻译结果输出结束。                         |
| EVENT\_AEC\_DATA                       | AEC回声消除后的音频数据。                    |
