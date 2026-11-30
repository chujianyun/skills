> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 非实时语音识别（Qwen-Audio-ASR）iOS SDK

> Qwen-Audio-ASR非实时语音识别iOS SDK可将语音转换为文本。

关于支持的音频格式、文件大小限制、时长限制等输入要求，请参见[音频规格](/developer-guides/speech/speech-to-text-models#音频规格)。

## 快速开始

1. **获取API Key：**[获取API Key](/api-reference/preparation/api-key)
2. **下载SDK并运行示例代码：**
   - [下载最新SDK整合包](/api-reference/realtime-api/sdk-download)。
   - 解压 ZIP 包，将其中的 nuisdk.framework 添加到工程。
   - 在 Build Phases → Link Binary With Libraries 中添加 nuisdk.xcframework。
   - 在 General → Frameworks, Libraries, and Embedded Content 中将 nuisdk.xcframework 设置为 Embed & Sign。
   - 用 Xcode 打开示例工程。示例代码位于`DashFunAsrFlashFileTranscriberViewController.m`，替换 API Key 后体验功能。

### 调用步骤

#### 同步模式

1. 初始化 SDK

2. 按业务需求配置相关参数

3. 调用`nui_file_trans_start`发送非实时语音识别请求。

4. 在`onFileTransEventCallback`接口中监听`EVENT_FILE_TRANS_RESULT` 事件，获取最终识别结果

5. 调用 `nui_release` 释放 SDK 资源

## 请求参数

### 连接与控制参数

通过在`nui_initialize`接口的`parameters`参数中传入一个JSON字符串来配置。

\*\*参数示例：\*\*以下为 JSON 字符串示例，参数未完整列出。请按实际需求在编码时补充：

```
{
    "url": "wss://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation",
    "apikey": "st-****",
    "device_id": "my_device_id",
    "service_mode": "1"
}
```

**参数说明**

| **参数**              | **类型**   | **是否必须** | **说明**                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| ------------------- | -------- | -------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `url`               | `String` | 是        | 服务地址，固定为 `wss://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation`。<br />                                                                                                                                                                                                                                                                                                                                                                               |
| `apikey`            | `String` | 是        | API Key。                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `service_mode`      | `String` | 是        | 运行模式。非实时语音识别固定为 `"1"`。                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `device_id`         | `String` | 是        | 用于标识终端用户的唯一字符串，可设为应用内用户ID或客户端生成的设备唯一标识符。此ID主要用于日志追踪和问题排查。                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `debug_path`        | `String` | 否        | 日志文件的存储路径。 此参数仅在调用[nui\_initialize](#nui-initialize)接口时将`save_log`设为`YES`时生效。此时必须设置日志文件路径，否则将报错。 本地最多保留两个日志文件。                                                                                                                                                                                                                                                                                                                                                                    |
| `max_log_file_size` | `int`    | 否        | 设定日志文件的最大字节数。 此参数仅在调用[nui\_initialize](#nui-initialize)接口时将`save_log`设为`YES`时生效。 默认值：104857600（100 \* 1024 \* 1024 字节, 即 100MiB）。                                                                                                                                                                                                                                                                                                                                                 |
| `log_track_level`   | `int`    | 否        | 控制通过日志回调（[onFileTransLogTrackCallback](#onfiletranslogtrackcallback-监听追踪日志)）对外发送的日志内容的过滤级别。 默认值：2。 取值范围： - 0：LOG\_LEVEL\_VERBOSE - 1：LOG\_LEVEL\_DEBUG - 2：LOG\_LEVEL\_INFO - 3：LOG\_LEVEL\_WARNING - 4：LOG\_LEVEL\_ERROR - 5：LOG\_LEVEL\_NONE（表示关闭此功能） 注意：`log_track_level`与`level`（通过[nui\_initialize](#nui-initialize)接口设置）共同决定最终回调的日志。一条日志的级别数值必须同时大于或等于`log_track_level`和`level`的值，才会被回调。例如，`log_track_level`设为2 (INFO)，`level`设为3 (WARNING)，则只有WARNING及以上级别（数值>=3）的日志才会被回调。 |

### 语音识别效果参数

通过`nui_file_trans_start`接口配置所有语音识别效果参数。

\*\*参数示例：\*\*以下为 JSON 字符串示例，参数未完整列出。请按实际需求在编码时补充：

```
{
  "apikey": "st-****",
  "messages": [
    {
      "content": [
        {
          "input_audio": {
            "data": "{YOUR_AUDIO_URL}"
          },
          "type": "input_audio"
        }
      ],
      "role": "user"
    }
  ],
  "nls_config": {
    "format": "mp3",
    "model": "qwen-audio-3.0-asr-flash"
  }
}
```

**参数说明**

| **参数**                          | **类型**          | **是否必须** | **说明**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| ------------------------------- | --------------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `apikey`                        | `string`        | 否        | 如果[连接与控制参数](#连接与控制参数)的`apikey`使用的是[临时API Key](/api-reference/more/generate-a-temporary-api-key)，可在此处进行更新，以免超时失效。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `nls_config`                    | `object`        | 是        | 语音识别核心配置对象，包含模型选择、识别效果控制等关键参数。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `nls_config.model`              | `string`        | 是        | 指定示例调用的模型。模型信息请参见[支持的模型](/developer-guides/speech/speech-to-text-models)。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `nls_config.format`             | `string`        | 是        | 音频格式。根据实际音频格式填写，支持`wav`、`mp3`、`opus`等。详情请参见[音频规格](/developer-guides/speech/speech-to-text-models#音频规格)。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `nls_config.sample_rate`        | `string`        | 否        | 音频采样率，单位Hz。例如`16000`表示16kHz采样率。详情请参见[音频规格](/developer-guides/speech/speech-to-text-models#音频规格)。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `nls_config.vocabulary_id`      | `string`        | 否        | 预编译热词列表 ID。 需预先调用创建热词列表接口生成，识别时传入该 ID 即可使用列表中的热词。 适用于词汇已知且相对稳定、需要跨请求复用同一词表的场景。 使用方法请参见[预编译热词](/developer-guides/speech/improve-recognition-accuracy#预编译热词)。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `nls_config.instant_vocabulary` | `object`        | 否        | 即时热词。<br />以键值对形式传入，键为热词文本（`string`），值为热词权重（`integer`），无需预先创建热词列表。权重取值范围为 \[1, 5] 或 50：取 \[1, 5] 时值越大模型越倾向输出该词；取 50 时为超级热词，召回率大幅提升，但超级热词数量最多不超过 50 个。<br />适用于临时性、会话级别的热词优化。<br />与预编译热词同时配置时，系统会合并两类热词；合并后超过 2000 个时，随机选择 2000 个使用。使用方法请参见[即时热词](/developer-guides/speech/improve-recognition-accuracy#即时热词)。<br /> **提示：** 即时热词的适用模型及限制请参见[即时热词](/developer-guides/speech/improve-recognition-accuracy#即时热词)。 <br /> 示例 1 请参见表格下方                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `nls_config.language_hints`     | `array[string]` | 否        | 设置待识别语言代码。如果无法提前确定语种，可不设置，模型会自动识别语种。<br />最多支持设置 4 个值，超出时仅前 4 个生效。<br /><ul><li>Qwen-Audio-3.x-ASR-Flash：</li><li>zh: 中文</li><li>en: 英文</li><li>ja: 日语</li><li>ko：韩语</li><li>vi：越南语</li><li>th：泰语</li><li>id：印尼语</li><li>ms：马来语</li><li>tl：菲律宾语</li><li>hi：印地语</li><li>ar：阿拉伯语</li><li>fr：法语</li><li>de：德语</li><li>es：西班牙语</li><li>pt：葡萄牙语</li><li>ru：俄语</li><li>it：意大利语</li><li>nl：荷兰语</li><li>sv：瑞典语</li><li>da：丹麦语</li><li>fi：芬兰语</li><li>no：挪威语</li><li>el：希腊语</li><li>pl：波兰语</li><li>cs：捷克语</li><li>hu：匈牙利语</li><li>ro：罗马尼亚语</li><li>bg：保加利亚语</li><li>hr：克罗地亚语</li><li>sk：斯洛伐克语</li></ul><br />指定语种代码可提升识别准确率。<br /><ul><li>qwen-audio-3.1-asr-flash 还支持以下语言代码：</li><li>tr: 土耳其语</li><li>fa: 波斯语</li><li>mr: 马拉地语</li><li>ml: 马拉雅拉姆语</li><li>ne: 尼泊尔语</li><li>ky: 吉尔吉斯语</li><li>az: 阿塞拜疆语</li><li>ka: 格鲁吉亚语</li><li>hy: 亚美尼亚语</li><li>sl: 斯洛文尼亚语</li><li>sq: 阿尔巴尼亚语</li><li>et: 爱沙尼亚语</li><li>lv: 拉脱维亚语</li><li>lt: 立陶宛语</li><li>ca: 加泰罗尼亚语</li><li>eu: 巴斯克语</li><li>gl: 加利西亚语</li><li>or: 奥里亚语</li><li>dv: 迪维希语</li><li>as: 阿萨姆语</li><li>kmr: 北库尔德语</li><li>tig: 提格雷语</li><li>fy: 西弗里西亚语</li><li>ba: 巴什基尔语</li><li>be: 白俄罗斯语</li><li>tt: 鞑靼语</li><li>ia: 国际语</li><li>mhr: 草原马里语</li><li>tok: 道本语</li></ul> |
| messages                        | `array[object]` | 是        | 消息列表。包含当前待识别的音频，以及可选的对话上下文（用于提升识别效果）。<br />**详见如下说明。**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |

**示例 1（说明）**：

```json
{
  "张三": 5,
  "李四": 5
}
```

**messages参数说明：**

<Tip>
  上下文功能用于提升专有词汇的识别准确率，使用方法详见[上下文增强](/developer-guides/speech/improve-recognition-accuracy#ctx_enhance_h2)。

  **约束**：上下文消息（`input_text`  和  `text`  类型）各最多 5 条，超出时保留最近的 5 条。每轮上下文文本总长度（`user`  和  `assistant`  的  `text`  字段长度之和）不超过 400 个字符（按字符数计算，每个字符计为 1），超出部分从末尾截断。
</Tip>

<Tip>
  携带上下文时，`messages`  中的消息顺序有要求：上下文消息必须按对话轮次排列，每轮中  `user`（`input_text`  类型）必须在对应的  `assistant`（`text`  类型）之前；包含  `input_audio`  的  `user`  消息必须放在  `messages`  数组的最后。
</Tip>

| **参数**  | **类型**          | **是否必须** | **说明**                                                                                                                                                                   |
| ------- | --------------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| role    | `string`        | 是        | 消息角色。取值范围：<br /><ul><li>`user`（必选）：用户消息。type为`input_audio`时表示当前待识别的音频；type为`input_text`时表示前几轮的识别结果或领域相关的词表（可选，上下文）。</li><li>`assistant`（可选，上下文）：前几轮大语言模型的回复内容。</li></ul> |
| content | `array[object]` | 是        | 消息内容列表。详细如下说明。                                                                                                                                                           |

**content参数说明：**

| **参数**            | **类型**   | **是否必须** | **说明**                                                                                                                                                                                                                                                                                                                                                                                                                               |
| ----------------- | -------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| type              | `string` | 是        | 内容类型。每个请求至少需要一条`input_audio`类型的消息。取值范围：<br /><ul><li>`input_audio`（必选）：当前待识别的音频输入（role为user），需同时传入`input_audio`对象。</li><li>`input_text`（可选，上下文）：前几轮用户语音的识别结果或领域相关的词表（role为user），需同时传入`text`字段。</li><li>`text`（可选，上下文）：前几轮大语言模型的回复内容（role为assistant），需同时传入`text`字段。</li></ul>                                                                                                                                                         |
| input\_audio      | `object` | 否        | 当`type`为`input_audio`时必填。                                                                                                                                                                                                                                                                                                                                                                                                            |
| input\_audio.data | string   | 是        | 待识别音频数据。关于支持的音频格式、文件大小限制、时长限制等输入要求，请参见[音频规格](/developer-guides/speech/speech-to-text-models#音频规格)。支持以下两种方式：<br /><ul><li>**音频文件URL**：直接传入可公开访问的音频文件地址。</li><li>**Base64 Data URI**：采用Data URI格式传入Base64编码的音频数据，值由`data:{MIME_TYPE};base64,`前缀与Base64编码的音频数据拼接而成。支持的MIME类型包括`audio/wav`、`audio/mp3`等。</li></ul><br />示例（URL方式）：`https://example.com/audio/sample.wav`<br />示例（Base64方式）：`data:audio/wav;base64,{BASE64_ENCODED_DATA}` |
| text              | `string` | 否        | 当`type`为`input_text`时，填入前几轮用户语音的识别结果或领域相关的词表；当`type`为`text`时，填入前几轮大语言模型的回复内容。文本按字符数计算，每个字符计为 1。每轮上下文中所有消息的 `text` 字段长度之和不超过 400 个字符，超出部分从末尾截断。                                                                                                                                                                                                                                                                                       |

## 关键接口

### NeoNui

#### nui\_initialize

初始化语音识别SDK实例。SDK为单例模式，在调用 `nui_release`  前禁止重复初始化。

**方法签名**

```
- (NuiResultCode) nui_initialize:(const char *)parameters
                       logLevel:(NuiSdkLogLevel)level
                        saveLog:(BOOL)save_log;
```

**参数说明**

| **参数**       | **类型**           | **说明**                                                                                  |
| ------------ | ---------------- | --------------------------------------------------------------------------------------- |
| `parameters` | `char*`          | JSON字符串，包含鉴权、连接和调试参数。参见[连接与控制参数](#连接与控制参数)。                                             |
| `level`      | `NuiSdkLogLevel` | 控制SDK自身日志的打印级别。                                                                         |
| `save_log`   | `BOOL`           | 是否保存本地日志。若为`YES`，须在[连接与控制参数](#连接与控制参数)通过`debug_path`指定路径，并可通过`max_log_file_size`设置文件大小。 |

#### nui\_set\_params

此接口用于独立设置或更新 `nls_config`  参数。如果所有参数都在`nui_file_trans_start`中一次性提供，则无需调用此方法。

**方法签名**

```
- (NuiResultCode) nui_set_params:(const char *)params;
```

**参数说明**

| **参数**   | **类型**  | **说明**                                                                        |
| -------- | ------- | ----------------------------------------------------------------------------- |
| `params` | `char*` | [语音识别效果参数](#语音识别效果参数)中的`nls_config`和messages参数。<br /> 示例： <br /> 示例 1 请参见表格下方 |

**示例 1（说明）**：

```json
{
  "messages": [
    {
      "content": [
        {
          "input_audio": {
            "data": "{YOUR_AUDIO_URL}"
          },
          "type": "input_audio"
        }
      ],
      "role": "user"
    }
  ],
  "nls_config": {
    "format": "mp3",
    "model": "qwen-audio-3.0-asr-flash"
  }
}
```

#### nui\_file\_trans\_start

开始识别。

**方法签名**

```
- (NuiResultCode) nui_file_trans_start:(const char *)params
                             taskId:(char *)task_id;
```

**参数说明**

| **参数**    | **类型**  | **说明**                                 |
| --------- | ------- | -------------------------------------- |
| `params`  | `char*` | [语音识别效果参数](#语音识别效果参数)。示例： 示例 1 请参见表格下方 |
| `task_id` | `char*` | 可不关注，可填null                            |

**示例 1（说明）**：

```json
{
  "messages": [
    {
      "role": "user",
      "content": [
        {
          "type": "input_audio",
          "input_audio": {
            "data": "{YOUR_AUDIO_URL}"
          }
        }
      ]
    }
  ],
  "nls_config": {
    "format": "mp3",
    "model": "qwen-audio-3.0-asr-flash"
  }
}
```

#### nui\_file\_trans\_query

此非实时语音识别功能仅支持同步请求，无需关注此接口。

**方法签名**

```
- (NuiResultCode) nui_file_trans_query:(const char *)task_id;
```

**参数说明**

| **参数**    | **类型**  | **说明**                                     |
| --------- | ------- | ------------------------------------------ |
| `task_id` | `char*` | 待查询的任务ID。通过EVENT\_FILE\_TRANS\_UPLOADED获取。 |

#### nui\_file\_trans\_cancel

立即取消当前任务。

**方法签名**

```
- (NuiResultCode) nui_file_trans_cancel:(const char *)task_id;
```

**参数说明**

| **参数**    | **类型**  | **说明**                                     |
| --------- | ------- | ------------------------------------------ |
| `task_id` | `char*` | 待取消的任务ID。通过EVENT\_FILE\_TRANS\_UPLOADED获取。 |

#### nui\_release

释放SDK所有内部资源，并强制终止所有正在进行的任务。此方法调用后，SDK实例将变为不可用状态，如需再次使用，必须重新调用 `nui_initialize`  进行初始化。

**方法签名**

```
- (NuiResultCode) nui_release;
```

#### nui\_get\_version

获得当前SDK版本信息。

**方法签名**

```
- (const char*) nui_get_version;
```

**返回值说明**

当前SDK版本信息。

### NeoNuiSdkDelegate：监听回调

#### onFileTransEventCallback：监听事件和语音识别结果

**方法签名**

```
- (void) onFileTransEventCallback:(NuiCallbackEvent)nuiEvent
                       asrResult:(const char *)asr_result
                          taskId:(const char *)task_id
                        ifFinish:(BOOL)finish
                         retCode:(int)code;
```

**参数说明**

| **参数**       | **类型**             | **说明**                        |
| ------------ | ------------------ | ----------------------------- |
| `nuiEvent`   | `NuiCallbackEvent` | 回调事件。                         |
| `asr_result` | `char*`            | 语音识别结果。                       |
| `task_id`    | `char*`            | 任务ID。                         |
| `finish`     | `BOOL`             | 本轮识别是否结束标志。                   |
| `code`       | `int`              | 仅在出现 `EVENT_ASR_ERROR` 事件时有效。 |

#### onFileTransLogTrackCallback：监听追踪日志

此回调用于接收 SDK 内部的详细日志，方便进行问题定位和调试。

```
- (void)onFileTransLogTrackCallback:(NuiSdkLogLevel)level
                        logMessage:(const char *)log;
```

### NuiCallbackEvent：事件类型

| **事件**                        | **说明**                          |
| ----------------------------- | ------------------------------- |
| EVENT\_FILE\_TRANS\_CONNECTED | 连接服务成功。                         |
| EVENT\_FILE\_TRANS\_UPLOADED  | 上传待识别音频文件成功，此时可获得当前任务的task\_id。 |
| EVENT\_FILE\_TRANS\_RESULT    | 识别最终结果。                         |
| EVENT\_ASR\_ERROR             | 语音识别过程中出现错误。                    |
