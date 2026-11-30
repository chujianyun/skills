> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# CosyVoice HTTP API

> 将文本合成为音频，获取完整音频文件链接或通过 SSE 接收音频块。

## 接口地址

`POST https://maas.qianwenaiapi.com/api/v1/services/audio/tts/SpeechSynthesizer`

## 请求头

| **参数**              | **类型**   | **是否必选** | **说明**                                                                               |
| ------------------- | -------- | -------- | ------------------------------------------------------------------------------------ |
| **Authorization**   | `string` | 是        | 鉴权令牌，格式为`Bearer $DASHSCOPE_API_KEY`，使用时，将“`$DASHSCOPE_API_KEY`”替换为实际的API Key。        |
| **Content-Type**    | `string` | 是        | 请求体的媒体类型，固定为`application/json`。                                                      |
| **X-DashScope-SSE** | `string` | 否        | 选择接收音频的方式。<ul><li>省略此请求头：合成结束后一次返回 JSON。</li><li>`enable`：通过 SSE 流式返回合成结果。</li></ul> |

## 请求体

<CodeGroup>
  ```bash 非流式 expandable
  curl -X POST https://maas.qianwenaiapi.com/api/v1/services/audio/tts/SpeechSynthesizer \
  -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
      "model": "cosyvoice-v3-plus",
      "input": {
        "text": "我家的后面有一个很大的花园。",
        "voice": "longanyang",
        "format": "wav",
        "sample_rate": 24000
      }
  }'
  ```

  ```bash 流式 expandable
  curl -X POST https://maas.qianwenaiapi.com/api/v1/services/audio/tts/SpeechSynthesizer \
  -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
  -H "Content-Type: application/json" \
  -H "X-DashScope-SSE: enable" \
  -d '{
      "model": "cosyvoice-v3-plus",
      "input": {
        "text": "我家的后面有一个很大的花园。",
        "voice": "longanyang",
        "format": "wav",
        "sample_rate": 24000
      }
  }'
  ```
</CodeGroup>

| **参数**                         | **类型**         | **说明**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| ------------------------------ | -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| model                          | string         | **（必选）** 语音合成模型 ID。 取值范围： <ul><li>cosyvoice-v3.5-plus</li><li>cosyvoice-v3.5-flash</li><li>cosyvoice-v3-plus</li><li>cosyvoice-v3-flash</li><li>cosyvoice-v2</li></ul>                                                                                                                                                                                                                                                                                                                                       |
| input                          | object         | **（必选）** 输入参数对象\*\*。\*\*                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| input.text                     | string         | **（必选）** 待合成文本。可直接传入纯文本。传入 SSML 文本时，将 `enable_ssml` 设为 `true`。 朗读中文数学公式时，可用一对 `$` 将 LaTeX 公式嵌入文本，无需额外设置参数。例如，`$\frac{2}{7}$` 读作“七分之二”。在 JSON 字符串中，反斜杠需写成 `\\`。分数和根式的写法见[LaTeX 标签与符号](/developer-guides/speech/ssml#latex-公式转语音)。                                                                                                                                                                                                                                                                             |
| input.voice                    | string         | **（必选）** 指定 `model` 合成时使用的音色 ID。 <ul><li>系统音色：从[音色列表](/developer-guides/speech/voice-list/cosyvoice)中选择与 `model` 匹配的音色。</li><li>自定义音色：填入[音色复刻](/api-reference/speech-synthesis/voice-cloning/http-api)或[音色设计](/api-reference/speech-synthesis/voice-design/http-api)返回的音色 ID。`model` 必须与创建音色时指定的目标模型一致。</li><li>cosyvoice-v3.5-plus 和 cosyvoice-v3.5-flash 不支持系统音色。</li><li>cosyvoice-v2 不支持音色设计。创建自定义音色时，请使用音色复刻。</li></ul>                                                                                 |
| input.format                   | string         | （可选） 音频编码格式。可选 `mp3`、`pcm`、`wav`、`opus`。 默认值：`mp3`                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| input.sample\_rate             | integer        | （可选） 音频采样率（Hz）。可选 8000、12000、16000、22050、24000、44100、48000。 默认值：`22050` **说明：** 当 `format` 为 `opus` 时，采样率仅支持 8000、12000、16000、24000 和 48000 Hz。                                                                                                                                                                                                                                                                                                                                                              |
| input.volume                   | integer        | （可选） 音量，取值范围 \[0, 100]。 默认值：`50`                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| input.rate                     | float          | （可选） 语速，取值范围 \[0.5, 2.0]。 默认值：`1.0`                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| input.bit\_rate                | integer        | （可选） 仅在 `format` 为 `opus` 时生效。 音频码率（kbps），取值范围 \[6, 510]。 默认值：`32`                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| input.pitch                    | float          | （可选） 音调，取值范围 \[0.5, 2.0]。 默认值：`1.0`                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| input.enable\_ssml             | boolean        | （可选） 使用 SSML 时，将 `enable_ssml` 设为 `true`。支持的模型、音色与标签见[SSML](/developer-guides/speech/ssml#使用限制)。                                                                                                                                                                                                                                                                                                                                                                                                             |
| input.word\_timestamp\_enabled | boolean        | （可选） 仅适用于流式输出。 是否返回字级时间戳。设为 `true` 时，可从 `output.sentence.words` 读取每个字的起止时间。复刻音色支持此功能。使用系统音色时，请在[音色列表](/developer-guides/speech/voice-list/cosyvoice)中查看所选音色是否支持时间戳。 默认值：`false`                                                                                                                                                                                                                                                                                                                              |
| input.seed                     | integer        | （可选） 随机种子，取值范围 \[0, 65535]。模型版本、文本、音色和其他参数相同时，使用相同 seed 可复现相同合成结果。 默认值：`0`                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| input.language\_hints          | array\[string] | （可选） 指定本次合成使用的目标语言。当数字、缩写、符号的读法不符合预期，或小语种文本读得不自然时，可用此参数提示模型按哪种语言朗读。 例如，英文文本中的 `@` 需要读作“at”时，可传 `["en"]`。每次传入一个语言代码即可，数组中只有第一个值生效。 <ul><li>zh：中文</li><li>en：英语</li><li>fr：法语</li><li>de：德语</li><li>ja：日语</li><li>ko：韩语</li><li>ru：俄语</li><li>pt：葡萄牙语</li><li>th：泰语</li><li>id：印尼语</li><li>vi：越南语</li><li>es：西班牙语</li><li>it：意大利语</li><li>ms：马来西亚语</li><li>fil：菲律宾语</li><li>ar：阿拉伯语</li></ul> 使用复刻音色时，仍应按待合成文本选择目标语言。若需设置复刻样本音频的语言，请在[创建复刻音色](/api-reference/speech-synthesis/voice-cloning/http-api#创建音色)时指定。 |
| input.instruction              | string         | （可选） 控制方言、情感或角色等合成效果的指令。适用模型、音色与写法参见[指令控制](/developer-guides/speech/tts)。                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| input.enable\_aigc\_tag        | boolean        | （可选） 仅 cosyvoice-v3-flash、cosyvoice-v3-plus 和 cosyvoice-v2 支持。 是否在 WAV、MP3、Opus 音频中嵌入 AIGC 隐性标识。 默认值：`false`                                                                                                                                                                                                                                                                                                                                                                                                 |
| input.aigc\_propagator         | string         | （可选） 仅 cosyvoice-v3-flash、cosyvoice-v3-plus 和 cosyvoice-v2 支持，且仅在 `enable_aigc_tag` 为 `true` 时生效。 隐性标识的 `ContentPropagator` 字段，用于标识传播者。 默认值：千问AI平台账号                                                                                                                                                                                                                                                                                                                                                         |
| input.aigc\_propagate\_id      | string         | （可选） 仅 cosyvoice-v3-flash、cosyvoice-v3-plus 和 cosyvoice-v2 支持，且仅在 `enable_aigc_tag` 为 `true` 时生效。 隐性标识的 `PropagateID` 字段，用于标识本次传播行为。 默认值：本次请求的 Request ID                                                                                                                                                                                                                                                                                                                                                    |
| input.enable\_markdown\_filter | boolean        | （可选） **说明：** cosyvoice-v2 不支持此功能。 是否启用 Markdown 过滤。启用后，服务会在合成前将 Markdown 转换成适合朗读的文本。 默认值：`false` 取值范围： <ul><li>true：启用Markdown过滤</li><li>false：禁用Markdown过滤</li></ul>                                                                                                                                                                                                                                                                                                                                        |

## 返回体

<Tabs>
  <Tab title="非流式">
    ```json expandable
    {
        "request_id": "ee88b03d-0457-9286-8c67-xxxxxxxxxxxx",
        "output": {
            "finish_reason": "stop",
            "audio": {
                "data": "",
                "url": "http://dashscope-result-bj.oss-cn-beijing.aliyuncs.com/pre/cosyvoice-v3-flash/20260304/xxxxxxxx/ee88b03d-0457-9286-8c67-xxxxxxxxxxxx.wav?xxxxxxx",
                "id": "audio_ee88b03d-0457-9286-8c67-xxxxxxxxxxxx",
                "expires_at": 1772697707
            }
        },
        "usage": {
            "characters": 15
        }
    }
    ```
  </Tab>

  <Tab title="流式">
    中间结果：

    ```json expandable
    {
        "request_id": "8ac1cd04-06af-9a63-b031-xxxxxxxxxxxx",
        "output": {
            "finish_reason": "null",
            "type": "sentence-begin",
            "original_text": "我家的后面有一个很大的花园。",
            "sentence": {
                "index": 0,
                "words": []
            },
            "audio": {
                "data": "",
                "id": "audio_ee88b03d-0457-9286-8c67-xxxxxxxxxxxx",
                "expires_at": 1772697707
            }
        },
        "usage": {
            "characters": 15
        }
    }
    ```

    最终结果：

    ```json expandable
    {
        "request_id": "8ac1cd04-06af-9a63-b031-xxxxxxxxxxxx",
        "output": {
            "finish_reason": "stop",
            "audio": {
                "data": "",
                "url": "http://dashscope-result-bj.oss-cn-beijing.aliyuncs.com/pre/cosyvoice-v3-flash/20260304/xxxxxxxx/8ac1cd04-06af-9a63-b031-xxxxxxxxxxxx.wav?xxxxxxx",
                "id": "audio_8ac1cd04-06af-9a63-b031-xxxxxxxxxxxx",
                "expires_at": 1772698611
            }
        },
        "usage": {
            "characters": 15
        }
    }
    ```
  </Tab>
</Tabs>

| **参数**                             | **类型**  | **说明**                                                                                                                                                                                                                                                                                                                               |
| ---------------------------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| request\_id                        | string  | 本次请求的唯一标识。                                                                                                                                                                                                                                                                                                                           |
| output                             | object  | 合成结果。流式调用时，将每个 SSE 事件 `data:` 行中的内容解析为 JSON，再读取其中的 `output` 对象。                                                                                                                                                                                                                                                                      |
| output.finish\_reason              | string  | 合成任务的停止原因。 取值范围： <ul><li>`"null"`：合成进行中。</li><li>`"stop"`：合成任务正常结束。流式调用收到此值后即可停止读取事件。</li></ul>                                                                                                                                                                                                                                      |
| output.type                        | string  | 仅在流式响应的句子事件中返回。句子级合成事件的类型。根据取值处理当前句子的文本或音频。 取值范围： <ul><li>`sentence-begin`：开始合成当前句子，可从 `output.original_text` 读取待合成的句子文本。</li><li>`sentence-synthesis`：返回当前句子的一个音频块，数据位于本事件的 `output.audio.data` 中。同一句的音频可能分多次返回。</li><li>`sentence-end`：当前句子合成结束，返回句子文本和截至此时的累计用量 `usage`。此时应继续接收事件，直到 `output.finish_reason` 为 `"stop"`。</li></ul> |
| output.original\_text              | string  | 用户输入文本切分后的句子内容；最后一句可能没有此字段。                                                                                                                                                                                                                                                                                                          |
| output.sentence                    | object  | 句子信息。                                                                                                                                                                                                                                                                                                                                |
| output.sentence.index              | integer | 句子编号，从 0 开始。                                                                                                                                                                                                                                                                                                                         |
| output.sentence.words              | array   | 句子中的字及其时间戳信息。                                                                                                                                                                                                                                                                                                                        |
| output.sentence.words.text         | string  | 字。                                                                                                                                                                                                                                                                                                                                   |
| output.sentence.words.begin\_index | integer | 字在句子中的开始位置，从 0 开始。                                                                                                                                                                                                                                                                                                                   |
| output.sentence.words.end\_index   | integer | 字在句子中的结束位置，从 1 开始。                                                                                                                                                                                                                                                                                                                   |
| output.sentence.words.begin\_time  | integer | 字对应音频的开始时间戳（毫秒）。                                                                                                                                                                                                                                                                                                                     |
| output.sentence.words.end\_time    | integer | 字对应音频的结束时间戳（毫秒）。                                                                                                                                                                                                                                                                                                                     |
| output.audio                       | object  | 合成音频对象。                                                                                                                                                                                                                                                                                                                              |
| output.audio.data                  | string  | 流式合成时，每个 `sentence-synthesis` 事件在此字段中返回一个 Base64 编码的音频块。逐块解码后，将得到的字节按接收顺序追加到同一个音频文件。 非流式响应中此字段为空，可通过 `output.audio.url` 下载完整音频。                                                                                                                                                                                                      |
| output.audio.url                   | string  | 完整音频文件的 URL，有效期 24 小时。                                                                                                                                                                                                                                                                                                               |
| output.audio.id                    | string  | 合成音频的标识。                                                                                                                                                                                                                                                                                                                             |
| output.audio.expires\_at           | integer | `url` 的过期时间戳。                                                                                                                                                                                                                                                                                                                        |
| usage                              | object  | 用量随合成进度累计。流式调用以最后一个事件的用量为准，不要将各事件的用量相加。                                                                                                                                                                                                                                                                                              |
| usage.characters                   | integer | 累计计费字符数。                                                                                                                                                                                                                                                                                                                             |
