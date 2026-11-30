> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 非实时语音合成Qwen-Audio-TTS HTTP API参考

> 将文本合成为音频，获取完整音频文件链接或通过 SSE 接收音频块。

<a id="fe508c8badxjg" />

## 接口地址

`POST https://maas.qianwenaiapi.com/api/v1/services/audio/tts/SpeechSynthesizer`

<a id="f5b7af17168sz" />

## 请求头

| **参数**              | **类型**   | **是否必选** | **说明**                                                                        |
| ------------------- | -------- | -------- | ----------------------------------------------------------------------------- |
| **Authorization**   | `string` | 是        | 鉴权令牌，格式为`Bearer $DASHSCOPE_API_KEY`，使用时，将“`$DASHSCOPE_API_KEY`”替换为实际的API Key。 |
| **Content-Type**    | `string` | 是        | 请求体的媒体类型，固定为`application/json`。                                               |
| **X-DashScope-SSE** | `string` | 否        | 用于控制音频的接收方式。省略该请求头时，合成结束后一次性返回 JSON；设置为`enable`时，通过 SSE 流式返回合成结果。             |

<a id="2a1c410015otp" />

## 请求体

<CodeGroup>
  ```bash 非流式 expandable
  curl -X POST https://maas.qianwenaiapi.com/api/v1/services/audio/tts/SpeechSynthesizer \
  -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
      "model": "qwen-audio-3.1-tts-flash",
      "input": {
        "text": "欢迎使用千问AI平台语音合成。",
        "voice": "longanhuan_v3.1",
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
      "model": "qwen-audio-3.1-tts-flash",
      "input": {
        "text": "欢迎使用千问AI平台语音合成。",
        "voice": "longanhuan_v3.1",
        "format": "wav",
        "sample_rate": 24000
      }
  }'
  ```
</CodeGroup>

| **参数**                         | **类型**         | **说明**                                                                                                                                                                                                                                                                                                                                                                             |
| ------------------------------ | -------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| model                          | string         | **（必选）** 语音合成模型 ID。                                                                                                                                                                                                                                                                                                                                                                |
| input                          | object         | **（必选）** 输入参数对象。                                                                                                                                                                                                                                                                                                                                                                   |
| input.text                     | string         | **（必选）** 待合成文本。可直接传入纯文本。传入 SSML 文本时，需同时将 `enable_ssml` 设置为 `true`。朗读中文数学公式时，可用一对 `$` 将 LaTeX 公式嵌入文本，无需额外设置参数。例如，`$\frac{2}{7}$` 读作“七分之二”；在 JSON 字符串中，反斜杠需写成 `\\`。支持的 SSML 标签与 LaTeX 语法请参见[SSML 与 LaTeX](/developer-guides/speech/ssml)，分数和根式的写法见[LaTeX 公式转语音](/developer-guides/speech/ssml#latex-公式转语音)。                                                                          |
| input.voice                    | string         | **（必选）** 音色 ID。系统音色请从 [Qwen-Audio-TTS 音色列表](/developer-guides/speech/voice-list/qwen-audio-tts)中选择与 `model` 匹配的音色；自定义音色通过[声音复刻](/api-reference/speech-synthesis/voice-cloning/http-api)或[声音设计](/api-reference/speech-synthesis/voice-design/http-api)创建，合成时 `model` 需与创建音色时指定的目标模型一致。                                                                                              |
| input.format                   | string         | （可选） 音频编码格式。 默认值：mp3。 取值范围： <ul><li>mp3</li><li>pcm</li><li>wav</li><li>opus</li></ul>                                                                                                                                                                                                                                                                                             |
| input.sample\_rate             | integer        | （可选） 音频采样率（Hz）。 取值范围：8000、12000、16000、22050（默认）、24000、44100、48000。 **说明：** 当 `format` 为 `opus` 时，`sample_rate` 仅支持 8000、12000、16000、24000、48000。                                                                                                                                                                                                                                   |
| input.volume                   | integer        | （可选） 音量。 默认值：50。 取值范围：\[0, 100]。                                                                                                                                                                                                                                                                                                                                                   |
| input.rate                     | float          | （可选） 语速。 默认值：1.0。 取值范围：\[0.5, 2.0]。                                                                                                                                                                                                                                                                                                                                                |
| input.bit\_rate                | integer        | （可选） 音频码率（单位：kbps）。 默认值：32。 取值范围：\[6, 510]。 **提示：** 仅在`format`为`opus`时支持使用该参数。                                                                                                                                                                                                                                                                                                     |
| input.pitch                    | float          | （可选） 音调。 默认值：1.0。 取值范围：\[0.5, 2.0]。                                                                                                                                                                                                                                                                                                                                                |
| input.enable\_ssml             | boolean        | （可选） 是否开启SSML功能。SSML 的使用限制（支持的模型、音色和接口），请参见[使用限制](/developer-guides/speech/ssml#使用限制)。                                                                                                                                                                                                                                                                                             |
| input.word\_timestamp\_enabled | boolean        | （可选） 是否返回字级别时间戳。 默认值：false。 仅在流式输出模式下可用。设置为 `true` 时，可从 `output.sentence.words` 读取每个字的起止时间。支持复刻音色；支持的系统音色请参见[Qwen-Audio-TTS音色列表](/developer-guides/speech/voice-list/qwen-audio-tts)。                                                                                                                                                                                              |
| input.seed                     | integer        | （可选） 生成时使用的随机数种子，使合成的效果产生变化。在模型版本、文本、音色及其他参数均相同的前提下，使用相同的seed可复现相同的合成结果。 默认值0。 取值范围：\[0, 65535]。                                                                                                                                                                                                                                                                                   |
| input.language\_hints          | array\[string] | （可选） **提示：** 使用 qwen-audio-3.1-tts-flash 的多语种与方言音色时，可通过此参数指定语种或方言。具体用法请参见[多语种与方言音色的设置方法](/developer-guides/speech/voice-list/qwen-audio-tts#qwen-tts31-language-hints)。 此参数指定本次合成使用的目标语言，数组仅第一个元素生效。数字、缩写、符号的读法或小语种合成效果不符合预期时可设置，例如英文文本中的 `@` 需要读作“at”时可传入 `["en"]`。语言代码见下方“支持的语言代码”。此设置与复刻样本的源语言无关，复刻源语言请在[创建音色](/api-reference/speech-synthesis/voice-cloning/http-api#创建音色)时指定。 |
| input.instruction              | string         | （可选） 控制方言、情感或角色等合成效果的指令。适用模型、音色与写法请参见[指令控制](/developer-guides/speech/tts#nrt_instruct_h3)。                                                                                                                                                                                                                                                                                         |
| input.enable\_aigc\_tag        | boolean        | （可选） 是否在 WAV、MP3、Opus 音频中嵌入 AIGC 隐性标识。 默认值：false。                                                                                                                                                                                                                                                                                                                                  |
| input.aigc\_propagator         | string         | （可选） 设置AIGC隐性标识中的 `ContentPropagator` 字段，用于标识内容的传播者。仅在 `enable_aigc_tag` 为 `true` 时生效。 默认值：千问AI平台账号。                                                                                                                                                                                                                                                                               |
| input.aigc\_propagate\_id      | string         | （可选） 设置AIGC隐性标识中的 `PropagateID` 字段，用于唯一标识一次具体的传播行为。仅在 `enable_aigc_tag` 为 `true` 时生效。 默认值：本次语音合成请求Request ID。                                                                                                                                                                                                                                                                      |
| input.hot\_fix                 | object         | （可选） 文本热修复配置，用于自定义指定词语的发音或对待合成文本进行替换。 `pronunciation` 为指定词语标注拼音；`replace` 在合成前将指定词语替换为目标文本。                                                                                                                                                                                                                                                                                        |
| input.enable\_markdown\_filter | boolean        | （可选） 是否启用 Markdown 过滤。启用后，服务会在合成前将 Markdown 转换成适合朗读的文本。 默认值：false。设为 true 启用。                                                                                                                                                                                                                                                                                                      |

<Accordion title="支持的语言代码">
  - `zh`：中文
  - `en`：英语
  - `fr`：法语
  - `de`：德语
  - `ja`：日语
  - `ko`：韩语
  - `ru`：俄语
  - `pt`：葡萄牙语
  - `th`：泰语
  - `id`：印尼语
  - `vi`：越南语
  - `es`：西班牙语
  - `it`：意大利语
  - `ms`：马来西亚语
  - `fil`：菲律宾语
  - `ar`：阿拉伯语
  - `other`：其他语种（适用于 `qwen-audio-3.1-tts-flash`）

    保加利亚语、荷兰语、匈牙利语、罗马尼亚语、丹麦语、克罗地亚语、希腊语、捷克语、挪威语、瑞典语、印地语、斯洛伐克语、芬兰语、乌尔都语、塞尔维亚语、墨西哥西班牙语、立陶宛语、拉脱维亚语、土耳其语、波斯语、希伯来语、蒙古语、斯洛文尼亚语、阿塞拜疆语、波兰语、加泰罗尼亚语、高棉语、巴西葡萄牙语、老挝语、格鲁吉亚语、南非荷兰语、尼泊尔语、白俄罗斯语、马拉雅拉姆语、卢森堡语、阿尔巴尼亚语、泰米尔语、僧伽罗语、泰卢固语、爱沙尼亚语、宿务语、波斯尼亚语、缅甸语、亚美尼亚语、拉丁语、冰岛语、马耳他语、斯瓦希里语、哈萨克语、塞舌尔克里奥尔语、乌克兰语。
</Accordion>

文本热修复配置示例：

```json
{
  "hot_fix": {
    "pronunciation": [
      {
        "天气": "tian1 qi4"
      }
    ],
    "replace": [
      {
        "今天": "金天"
      }
    ]
  }
}
```

<a id="0e1c44902ea1e" />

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
                "url": "http://dashscope-result-bj.oss-cn-beijing.aliyuncs.com/pre/qwen-audio-3.0-tts-flash/20260304/xxxxxxxx/ee88b03d-0457-9286-8c67-xxxxxxxxxxxx.wav?xxxxxxx",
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

  <Tab title="流式（SSE）">
    ```plaintext expandable
    event:result
    data:{"output":{"type":"sentence-begin","original_text":"欢迎使用千问AI平台语音合成。","normalized_text":"欢迎使用千问AI平台语音合成。","audio":{"data":"","id":"audio_e0fa6dd4-0efc-98e1-9479-55bb28619f14","expires_at":1795794066},"finish_reason":"null","sentence":{"index":0,"words":[]}},"request_id":"e0fa6dd4-0efc-98e1-9479-55bb28619f14"}

    event:result
    data:{"output":{"type":"sentence-synthesis","audio":{"data":"<base64 audio chunk>","id":"audio_e0fa6dd4-0efc-98e1-9479-55bb28619f14","expires_at":1795794066},"finish_reason":"null","sentence":{"index":0,"words":[]}},"request_id":"e0fa6dd4-0efc-98e1-9479-55bb28619f14"}

    event:result
    data:{"output":{"type":"sentence-end","original_text":"欢迎使用千问AI平台语音合成。","normalized_text":"欢迎使用千问AI平台语音合成。","audio":{"data":"","id":"audio_e0fa6dd4-0efc-98e1-9479-55bb28619f14","expires_at":1795794066},"finish_reason":"null","sentence":{"index":0,"words":[]}},"usage":{"input_tokens":11,"output_tokens":30,"total_tokens":41,"characters":21},"request_id":"e0fa6dd4-0efc-98e1-9479-55bb28619f14"}

    event:result
    data:{"output":{"audio":{"data":"","id":"audio_e0fa6dd4-0efc-98e1-9479-55bb28619f14","expires_at":1795794066,"url":"https://example.com/output.wav"},"finish_reason":"stop"},"usage":{"input_tokens":11,"output_tokens":30,"total_tokens":41,"characters":21},"request_id":"e0fa6dd4-0efc-98e1-9479-55bb28619f14"}
    ```
  </Tab>
</Tabs>

| **参数**                             | **类型**  | **说明**                                                                                                                                                                                                                                                                                                                  |
| ---------------------------------- | ------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| request\_id                        | string  | 本次调用的唯一标识符。                                                                                                                                                                                                                                                                                                             |
| output                             | object  | 模型返回的数据。流式调用时，将每个 SSE 事件 `data:` 行中的内容解析为 JSON，再读取其中的 `output` 对象。                                                                                                                                                                                                                                                      |
| output.finish\_reason              | string  | 任务停止原因。 取值范围： <ul><li>`null`：语音合成中</li><li>`stop`：语音合成正常结束，流式调用收到该值后可停止读取事件</li></ul>                                                                                                                                                                                                                                   |
| output.type                        | string  | 子事件类型。仅流式合成时返回该值。 取值范围： <ul><li>`sentence-begin`：标识句子开始，返回待合成的句子文本内容</li><li>`sentence-synthesis`：标识音频数据块</li><li>`sentence-end`：标识句子结束，返回句子文本内容和截至此时的累计用量（`usage`）</li></ul> 一个句子的合成过程中会产生多个`sentence-synthesis`事件，每个对应一个音频数据块；客户端需要按顺序接收这些音频数据块并以追加模式写入同一文件。收到`sentence-end`后应继续接收事件，直到`output.finish_reason`为`stop`。 |
| output.original\_text              | string  | 对用户输入文本进行分句后的句内容。最后一个句子可能没有此字段。                                                                                                                                                                                                                                                                                         |
| output.sentence                    | object  | 句子信息。                                                                                                                                                                                                                                                                                                                   |
| output.sentence.index              | integer | 句子的编号，从0开始。                                                                                                                                                                                                                                                                                                             |
| output.sentence.words              | array   | 每句话对应的字的信息。                                                                                                                                                                                                                                                                                                             |
| output.sentence.words.text         | string  | 字。                                                                                                                                                                                                                                                                                                                      |
| output.sentence.words.begin\_index | integer | 字在句子中的开始位置索引，从 0 开始。                                                                                                                                                                                                                                                                                                    |
| output.sentence.words.end\_index   | integer | 字在句子中的结束位置索引，从 1 开始。                                                                                                                                                                                                                                                                                                    |
| output.sentence.words.begin\_time  | integer | 字对应音频的开始时间戳，单位为毫秒。                                                                                                                                                                                                                                                                                                      |
| output.sentence.words.end\_time    | integer | 字对应音频的结束时间戳，单位为毫秒。                                                                                                                                                                                                                                                                                                      |
| output.audio                       | object  | 合成的音频数据。                                                                                                                                                                                                                                                                                                                |
| output.audio.data                  | string  | 流式合成时，每个`sentence-synthesis`事件在此字段中返回一个Base64编码的音频块。逐块解码后，将得到的字节按接收顺序追加到同一个音频文件。非流式合成时为空，可通过`output.audio.url`下载完整音频。                                                                                                                                                                                                   |
| output.audio.url                   | string  | 模型输出的完整音频文件的URL，有效期24小时。                                                                                                                                                                                                                                                                                                |
| output.audio.id                    | string  | 模型输出的音频信息对应的ID。                                                                                                                                                                                                                                                                                                         |
| output.audio.expires\_at           | integer | `url` 过期时间戳。                                                                                                                                                                                                                                                                                                            |
| usage                              | object  | <a id="usage-fields" /> 计费用量。用量随合成进度累计，流式调用以最后一个事件的用量为准，不要将各事件的用量相加。 **说明：** `qwen-audio-3.1-tts-flash` 按输入和输出 Token 计费；`qwen-audio-3.1-tts-plus` 按字符计费（`characters`），同时返回 Token 统计字段；`qwen-audio-3.0-tts-plus` 和 `qwen-audio-3.0-tts-flash` 按字符计费。                                                                     |
| usage.input\_tokens                | integer | 本次请求的输入 Token 数。 **说明：** 适用于 `qwen-audio-3.1-tts-plus`、`qwen-audio-3.1-tts-flash`。                                                                                                                                                                                                                                      |
| usage.output\_tokens               | integer | 本次请求的输出 Token 数。 **说明：** 适用于 `qwen-audio-3.1-tts-plus`、`qwen-audio-3.1-tts-flash`。                                                                                                                                                                                                                                      |
| usage.total\_tokens                | integer | 输入和输出 Token 数之和。 **说明：** 适用于 `qwen-audio-3.1-tts-plus`、`qwen-audio-3.1-tts-flash`。                                                                                                                                                                                                                                      |
| usage.characters                   | integer | 累计计费字符数。 **说明：** 适用于 `qwen-audio-3.1-tts-plus`、`qwen-audio-3.0-tts-plus`、`qwen-audio-3.0-tts-flash`。                                                                                                                                                                                                                    |
