> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# MiniMax同步语音合成API参考

> MiniMax 同步语音合成 HTTP API 参考，包含支持的模型、计费方式、请求参数、返回字段、调用示例，以及查询与删除音色的声音管理接口。

## 支持的模型

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "24.98%" }} /><col style={{ width: "24.98%" }} /><col style={{ width: "24.98%" }} /><col style={{ width: "25.06%" }} /></colgroup><thead><tr><th style={{ verticalAlign: "top" }}><p>**模型名称**</p></th><th style={{ verticalAlign: "top" }}><p>**语音合成单价（每万字符）**</p></th><th style={{ verticalAlign: "top" }}><p><a href="/api-reference/speech-synthesis/voice-cloning/http-api">复刻一个音色</a></p></th><th style={{ verticalAlign: "top" }}><p>**免费额度**<a href="/resources/free-quota#规则">（注）</a></p></th></tr></thead><tbody><tr><td style={{ verticalAlign: "top" }}><p>MiniMax/speech-2.8-hd</p></td><td style={{ verticalAlign: "top" }}><p>3.5元</p></td><td rowSpan={4} style={{ verticalAlign: "top" }}><p>9.9元</p> <p>（在首次使用复刻出来的音色进行语音合成的时候收取）</p></td><td rowSpan={4} style={{ verticalAlign: "top" }}><p>无</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>MiniMax/speech-02-hd</p></td><td style={{ verticalAlign: "top" }}><p>3.5元</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>MiniMax/speech-2.8-turbo</p></td><td style={{ verticalAlign: "top" }}><p>2元</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>MiniMax/speech-02-turbo</p></td><td style={{ verticalAlign: "top" }}><p>2元</p></td></tr></tbody></table>

## URL

HTTP请求地址：`POST https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation`

SDK调用配置的base\_url：`https://maas.qianwenaiapi.com/api/v1`

## Headers

| **参数**          | **类型** | **是否必选** | **说明**                                                                                         |
| --------------- | ------ | -------- | ---------------------------------------------------------------------------------------------- |
| Authorization   | string | 是        | 鉴权令牌，格式为`Bearer $DASHSCOPE_API_KEY`，使用时，将“`$DASHSCOPE_API_KEY`”替换为实际的API Key。                  |
| Content-Type    | string | 是        | 请求体的媒体类型，固定为`application/json`。                                                                |
| X-DashScope-SSE | string | 否        | 是否启用 SSE（Server-Sent Events）流式输出。设为 `enable` 时，服务端将以流式事件逐步返回结果，适用于实时性要求较高的场景。不设置时，使用默认的同步响应模式。 |

<table bordertype="no-border" style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "50%" }} />

    <col style={{ width: "50%" }} />
  </colgroup>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        ## 请求体

        **model**`string`**（必选）**

        模型名称。支持：

        <table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}><colgroup><col style={{ width: "100%" }} /></colgroup><tbody><tr><td style={{ verticalAlign: "top" }}><p>MiniMax/speech-2.8-hd</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>MiniMax/speech-02-hd</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>MiniMax/speech-2.8-turbo</p></td></tr><tr><td style={{ verticalAlign: "top" }}><p>MiniMax/speech-02-turbo</p></td></tr></tbody></table>

        **input**`object`**（必选）**

        <Accordion title="属性" defaultOpen>
          **text** `string`**（必选）**

          待合成语音的文本。

          长度限制小于 10000 字符，若文本长度大于 3000 字符，推荐使用流式输出。

          **stream\_options** `object`（可选）

          流式输出的配置项，仅在请求头 `X-DashScope-SSE: enable` 时生效。

          <Accordion title="属性">
            **exclude\_aggregated\_audio** `boolean`（可选） 默认值为`false`

            控制流式输出的合成结束帧中，`audio` 字段是否返回本次合成的完整音频（即此前所有合成中分块拼接后的整段 hex 数据）。

            取值范围：

            - `false`：合成结束帧的 `audio` 字段返回所有分块拼接后的完整音频，客户端可在流结束时直接取用整段音频，无需自行拼接前面的分块。
            - `true`：合成结束帧的 `audio` 字段为空字符串，整段音频需由客户端将此前所有合成中分块的 `audio` 按顺序自行拼接得到。可显著减少尾包体积与传输耗时，适用于客户端已经按 chunk 边接收边播放、或自行累积保存音频的场景。

            <Note>
              该参数仅在流式输出场景下生效；非流式输出场景下设置无效。
            </Note>
          </Accordion>

          **voice\_setting** `object`**（必选）**

          <Accordion title="属性">
            **voice\_id** `string`**（必选）**

            设置音色ID。

            若需要设置混合音色，请设置 `timbre_weights` 参数，本参数设置为空值。

            **speed** `float`（可选） 默认值为`1.0`

            设置语速。

            取值范围：`[0.5, 2.0]`。

            **vol** `float`（可选） 默认值为`1.0`

            设置音量。

            取值范围：`(0.0, 10.0]`。

            **pitch** `integer`（可选） 默认值为`0`

            设置音高。

            取值范围：`[-12, 12]`。

            **emotion** `string`（可选） 无默认值

            设置情感。模型会根据输入文本自动匹配合适的情感，一般无需手动指定。

            取值范围：

            - `happy`：高兴
            - `sad`：悲伤
            - `angry`：愤怒
            - `fearful`：害怕
            - `disgusted`：厌恶
            - `surprised`：惊讶
            - `calm`：中性
            - `whisper`：低语

            <Note>
              `speech-2.8-hd`, `speech-2.8-turbo` 模型不支持 `whisper`
            </Note>

            **text\_normalization** `boolean`（可选） 默认值为`false`

            是否启用中文、英语文本规范化，开启后可提升数字阅读场景的性能，但会略微增加延迟。

            取值范围：

            - `true`：开启
            - `false`：关闭

            **latex\_read** `boolean`（可选） 默认值为`false`

            是否启用朗读 LaTeX 公式的功能。

            取值范围：

            - `true`：开启
            - `false`：关闭

            示例：

            x = 2 a − b ± b 2 − 4 a c

            如上公式应表示为：`$$x = \\frac{-b \\pm \\sqrt{b^2 - 4ac}}{2a}$$`。

            <Note>
              - 仅支持中文，开启该功能后，`language_boost`参数会被设置为`Chinese`。
              - 请求中的公式需要在公式的首尾加上 `$$`。
              - 请求中公式若有 `"\"`，需转义成 `"\\"`。
            </Note>
          </Accordion>

          **audio\_setting** `object`（可选）

          <Accordion title="属性">
            **sample\_rate** `integer`（可选） 默认值为`32000`

            设置生成的音频的采样率（单位为Hz）。

            取值范围：

            - `8000`
            - `16000`
            - `22050`
            - `24000`
            - `32000`
            - `44100`

            **bitrate** `integer`（可选） 默认值为`128000`

            设置生成的音频的码率（单位kbps）。

            取值范围：

            - `32000`
            - `64000`
            - `128000`
            - `256000`

            <Note>
              该参数仅在`format`参数为`mp3`时生效。对于其他格式，该参数将被忽略。
            </Note>

            **format** `string`（可选） 默认值为`mp3`

            设置生成的音频的格式。

            取值范围：

            - `mp3`
            - `pcm`
            - `flac`
            - `wav`

            **channel** `integer`（可选） 默认值为`1`

            设置生成的音频的声道数。

            取值范围：

            - `1`：单声道
            - `2`：双声道

            **force\_cbr** `boolean`（可选） 默认值为`false`

            是否以恒定码率进行音频编码。

            取值范围：

            - `true`：是
            - `false`：否

            <Note>
              仅流式输出且音频格式为`mp3`时该参数生效。
            </Note>
          </Accordion>

          **pronunciation\_dict** `object`（可选）

          <Accordion title="属性">
            **tone** `string[]`（可选）

            定义需要特殊标注的文字或符号对应的注音或发音替换规则。

            > 使用 / 作为分隔符。

            在中文文本中，声调用数字表示：一声为 1，二声为 2，三声为 3，四声为 4，轻声为 5。

            示例：

            `["燕少飞/(yan4)(shao3)(fei1)", "omg/oh my god"]`
          </Accordion>

          **timbre\_weights** `object[]`（可选）

          若需要设置混合音色，请对该参数进行设置。最多支持 4 种音色混合。

          <Accordion title="属性">
            **voice\_id** `string`**（必选）**

            设置音色ID。

            **weight** `integer`**（必选）**

            设置音色所占权重，必须与 `voice_id` 同步填写。单一音色取值占比越高，合成音色与该音色相似度越高。

            取值范围：`[1, 100]`。
          </Accordion>

          **language\_boost** `string`（可选） 默认值为`null`

          是否增强对指定的小语种和方言的识别能力。可设置为 `auto` 让模型自主判断。

          <Accordion title="取值范围（点击查看）：">
            - `Chinese`
            - `Chinese,Yue`
            - `English`
            - `Arabic`
            - `Russian`
            - `Spanish`
            - `French`
            - `Portuguese`
            - `German`
            - `Turkish`
            - `Dutch`
            - `Ukrainian`
            - `Vietnamese`
            - `Indonesian`
            - `Japanese`
            - `Italian`
            - `Korean`
            - `Thai`
            - `Polish`
            - `Romanian`
            - `Greek`
            - `Czech`
            - `Finnish`
            - `Hindi`
            - `Bulgarian`
            - `Danish`
            - `Hebrew`
            - `Malay`
            - `Persian`
            - `Slovak`
            - `Swedish`
            - `Croatian`
            - `Filipino`
            - `Hungarian`
            - `Norwegian`
            - `Slovenian`
            - `Catalan`
            - `Nynorsk`
            - `Tamil`
            - `Afrikaans`
            - `auto`
          </Accordion>

          **voice\_modify** `object`（可选）

          设置声音效果，该参数支持的音频格式：

          - 非流式：`mp3`、`wav`、`flac`
          - 流式：`mp3`

          <Accordion title="属性">
            **pitch** `integer`（可选） 无默认值

            设置音高（低沉/明亮）。

            数值越低声音越低沉，数值越高声音越明亮。

            取值范围：`[-100, 100]`。

            **intensity** `integer`（可选） 无默认值

            设置强度（力量感/柔和）。

            数值越低声音越刚劲，数值越高声音越轻柔。

            取值范围：`[-100, 100]`。

            **timbre** `integer`（可选） 无默认值

            设置音色明暗程度（磁性/清脆）。

            数值越低声音越浑厚，数值越高声音越清脆。

            取值范围：`[-100, 100]`。

            **sound\_effects** `string`（可选） 无默认值

            设置音效。

            取值范围：

            - `spacious_echo`：空旷回音
            - `auditorium_echo`：礼堂广播
            - `lofi_telephone`：电话失真
            - `robotic`：电音
          </Accordion>

          **subtitle\_enable** `boolean`（可选） 默认值为`false`

          是否开启字幕。

          取值范围：

          - `true`：是
          - `false`：否

          <Note>
            该参数仅在非流式输出场景下有效，且仅对 `speech-2.8-hd`, `speech-2.8-turbo`, `speech-2.6-hd`, `speech-2.6-turbo`, `speech-02-hd`, `speech-02-turbo`, `speech-01-hd`, `speech-01-turbo` 模型有效。
          </Note>

          **output\_format** `string`（可选） 默认值为`hex`

          设置输出结果形式。

          取值范围：

          - `url`：语音合成结果以URL形式返回，有效期为24小时
          - `hex`：语音合成结果以二进制形式返回

          <Note>
            该参数仅在非流式场景中生效（流式场景只返回`hex`形式）。
          </Note>

          **aigc\_watermark** `boolean`（可选） 默认值为`false`

          是否在合成音频末尾添加 AIGC 隐性标识。

          取值范围：

          - `true`：是
          - `false`：否

          <Note>
            该参数仅在非流式输出场景下有效。
          </Note>
        </Accordion>
      </td>

      <td style={{ verticalAlign: "top" }}>
        <CodeGroup>
          ```bash 非流式 expandable
          curl -X POST "https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation" \
          -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
          -H "Content-Type: application/json" \
          -d '{
            "model": "MiniMax/speech-2.8-hd",
            "input": {
              "text": "今天是不是很开心呀(laughs)，当然了！",
              "voice_setting": {
                "voice_id": "male-qn-qingse",
                "speed": 1,
                "vol": 1,
                "pitch": 0,
                "emotion": "happy"
              },
              "audio_setting": {
                "sample_rate": 32000,
                "bitrate": 128000,
                "format": "mp3",
                "channel": 1
              },
              "pronunciation_dict": {
                "tone": [
                  "处理/(chu3)(li3)",
                  "危险/dangerous"
                ]
              },
              "subtitle_enable": false
            }
          }'
          ```

          ```bash 流式 expandable
          curl -X POST "https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation" \
          -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
          -H "Content-Type: application/json" \
          -H "X-DashScope-SSE: enable" \
          -d '{
            "model": "MiniMax/speech-2.8-hd",
            "input": {
              "text": "今天是不是很开心呀(laughs)，当然了！",
              "voice_setting": {
                "voice_id": "male-qn-qingse",
                "speed": 1,
                "vol": 1,
                "pitch": 0,
                "emotion": "happy"
              },
              "audio_setting": {
                "sample_rate": 32000,
                "bitrate": 128000,
                "format": "mp3",
                "channel": 1
              },
              "pronunciation_dict": {
                "tone": [
                  "处理/(chu3)(li3)",
                  "危险/dangerous"
                ]
              },
              "subtitle_enable": false
            }
          }'
          ```
        </CodeGroup>
      </td>
    </tr>
  </tbody>
</table>

## 返回体

<CodeGroup>
  ```json 非流式 expandable
  {
      "output": {
          "base_resp": {
              "status_code": 0,
              "status_msg": "success"
          },
          "data": {
              "audio": "<hex编码的audio>",
              "ced": "",
              "status": 2
          },
          "extra_info": {
              "audio_channel": 1,
              "audio_format": "mp3",
              "audio_length": 4536,
              "audio_sample_rate": 32000,
              "audio_size": 74292,
              "bitrate": 128000,
              "invisible_character_ratio": 0,
              "usage_characters": 34,
              "word_count": 22
          },
          "trace_id": "07251d0708c723e3a8f8dd979928e429"
      },
      "usage": {
          "characters": 34
      },
      "request_id": "35c7bb92-2898-9c4a-9be4-200bc7c5d61f"
  }
  ```

  ```json 流式 expandable
  {
      "output": {
          "base_resp": {
              "status_code": 0,
              "status_msg": "success"
          },
          "data": {
              "audio": "<hex编码的audio>",
              "ced": "",
              "status": 2
          },
          "extra_info": {
              "audio_channel": 1,
              "audio_format": "mp3",
              "audio_length": 4003,
              "audio_sample_rate": 32000,
              "audio_size": 66804,
              "bitrate": 128000,
              "invisible_character_ratio": 0,
              "usage_characters": 34,
              "word_count": 22
          },
          "trace_id": "07251d0bd210b373b1c718f87b8452f4"
      },
      "usage": {
          "characters": 34
      },
      "request_id": "eae023d1-5bbd-919f-8586-90e0ee99cd7e"
  }
  ```
</CodeGroup>

| **参数**                                         | **类型**  | **说明**                                                                                                                                                                                                                                                                                                                                |
| ---------------------------------------------- | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| request\_id                                    | string  | 本次调用的唯一标识符。                                                                                                                                                                                                                                                                                                                           |
| output                                         | object  | 模型返回的数据。                                                                                                                                                                                                                                                                                                                              |
| output.base\_resp                              | object  | 本次请求的状态码和详情。                                                                                                                                                                                                                                                                                                                          |
| output.base\_resp.status\_code                 | integer | 状态码。 您可在header中获取本次会话的trace\_id，用于在咨询/反馈时帮助定位问题 <ul><li>`0`: 请求结果正常</li><li>`1000`: 未知错误</li><li>`1001`: 超时</li><li>`1002`: 触发限流</li><li>`1004`: 鉴权失败</li><li>`1039`: 触发 TPM 限流</li><li>`1042`: 非法字符超过 10%</li><li>`2013`: 输入参数信息不正常</li></ul> 更多内容可查看 [**错误码查询列表**](https://platform.minimaxi.com/docs/api-reference/errorcode) 了解详情 |
| output.base\_resp.status\_msg                  | string  | 状态详情。                                                                                                                                                                                                                                                                                                                                 |
| output.data                                    | object  | 返回的合成数据对象，可能为 null，需进行非空判断。                                                                                                                                                                                                                                                                                                           |
| output.data.audio                              | string  | 合成后的音频数据，采用 hex 编码，格式与请求中（`output_format`参数）指定的输出格式一致。                                                                                                                                                                                                                                                                                |
| output.data.status                             | integer | 当前音频流状态：1 表示合成中，2 表示合成结束                                                                                                                                                                                                                                                                                                              |
| output.extra\_info                             | object  |                                                                                                                                                                                                                                                                                                                                       |
| output.extra\_info.audio\_length               | integer | 音频时长（毫秒）                                                                                                                                                                                                                                                                                                                              |
| output.extra\_info.audio\_sample\_rate         | integer | 音频采样率                                                                                                                                                                                                                                                                                                                                 |
| output.extra\_info.audio\_size                 | integer | 音频文件大小（字节）                                                                                                                                                                                                                                                                                                                            |
| output.extra\_info.bitrate                     | integer | 音频比特率                                                                                                                                                                                                                                                                                                                                 |
| output.extra\_info.audio\_format               | string  | 生成音频文件的格式。取值范围 `[mp3, pcm, flac]` 可用选项： `mp3`, `pcm`, `flac`。                                                                                                                                                                                                                                                                         |
| output.extra\_info.audio\_channel              | integer | 生成音频声道数,1：单声道，2：双声道                                                                                                                                                                                                                                                                                                                   |
| output.extra\_info.invisible\_character\_ratio | float   | 非法字符占比.非法字符不超过 10%（包含 10%），音频会正常生成,并返回非法字符占比数据；如超过 10% 将进行报错                                                                                                                                                                                                                                                                          |
| output.extra\_info.usage\_characters           | integer | 计费字符数                                                                                                                                                                                                                                                                                                                                 |
| output.extra\_info.word\_count                 | integer | 已发音的字数统计，包含汉字、数字、字母，不包含标点符号                                                                                                                                                                                                                                                                                                           |
| output.trace\_id                               | string  | 本次会话的 id，用于在咨询/反馈时帮助定位问题                                                                                                                                                                                                                                                                                                              |
| usage                                          | object  | 本次请求的计费用量。                                                                                                                                                                                                                                                                                                                            |
| usage.characters                               | integer | 输入文本的字符数。                                                                                                                                                                                                                                                                                                                             |
| usage.count                                    | integer | （可选）本次请求产生的复刻音色解锁计费次数。首次使用复刻音色合成语音会返回此字段，值为 `1`；后续使用同一音色时不返回此字段。音色解锁费仅收取一次。                                                                                                                                                                                                                                                           |

`usage` 字段示例：

<CodeGroup>
  ```json 首次使用复刻音色
  {
      "characters": 17,
      "count": 1
  }
  ```

  ```json 再次使用同一音色
  {
      "characters": 17
  }
  ```
</CodeGroup>

## 声音管理

通过同一 HTTP 接口，可查询可用的音色 ID，或删除已复刻的音色。URL 与 Headers 同上（无需设置 `X-DashScope-SSE`）。

### 查询可用音色 ID <span id="b447040127fbt" />

**请求体**

| **参数**            | **类型** | **是否必选** | **说明**                                                                                                                                                        |
| ----------------- | ------ | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| model             | string | 是        | 模型名称。固定填写 `MiniMax/speech-2.8-turbo`。                                                                                                                         |
| input             | object | 是        | 请求参数。                                                                                                                                                         |
| input.action      | string | 是        | 需要进行的操作，设置为 `get_voice`（获取音色）。                                                                                                                                |
| input.voice\_type | string | 是        | 希望查询的音色类型，取值：<ul><li>`system`：系统音色。</li><li>`voice_cloning`：复刻的音色，仅在成功用于语音合成后才可查询。</li><li>`voice_generation`：文生音色接口生成的音色，暂不支持。</li><li>`all`：以上全部。</li></ul> |

**请求示例**

```bash
curl -X POST 'https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation' \
-H "Authorization: Bearer $DASHSCOPE_API_KEY" \
-H 'Content-Type: application/json; charset=utf-8' \
-d '{
  "input": {
    "action": "get_voice",
    "voice_type": "all"
  },
  "model": "MiniMax/speech-2.8-turbo"
}'
```

**返回体**

| **参数**                              | **类型**    | **说明**                                                                                                                                            |
| ----------------------------------- | --------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| request\_id                         | string    | 本次调用的唯一标识符。                                                                                                                                       |
| output                              | object    | 模型返回的数据。                                                                                                                                          |
| output.system\_voice                | object    | 系统预定义的音色。                                                                                                                                         |
| output.system\_voice.voice\_id      | string    | 音色 ID。                                                                                                                                            |
| output.system\_voice.voice\_name    | string    | 音色名称，非调用的音色 ID。                                                                                                                                   |
| output.system\_voice.description    | string\[] | 音色描述。                                                                                                                                             |
| output.voice\_cloning               | object    | 音色快速复刻的音色数据。                                                                                                                                      |
| output.voice\_cloning.voice\_id     | string    | 音色 ID。                                                                                                                                            |
| output.voice\_cloning.voice\_name   | string    | 音色名称，非调用的音色 ID。                                                                                                                                   |
| output.voice\_cloning.description   | string\[] | 音色描述。                                                                                                                                             |
| output.voice\_cloning.created\_time | string    | 创建时间，格式 yyyy-mm-dd。                                                                                                                               |
| output.base\_resp                   | object    | 本次请求的状态码和详情。                                                                                                                                      |
| output.base\_resp.status\_code      | integer   | 状态码。<ul><li>`0`：请求结果正常</li><li>`2013`：输入参数信息不正常</li></ul> 更多内容可查看 [**错误码查询列表**](https://platform.minimaxi.com/docs/api-reference/errorcode) 了解详情。 |
| output.base\_resp.status\_msg       | string    | 状态详情。                                                                                                                                             |

**返回示例**

```json
{
    "output": {
        "base_resp": {
            "status_code": 0,
            "status_msg": "success"
        },
        "system_voice": [
            {
                "created_time": "1970-01-01",
                "description": [],
                "voice_id": "male-qn-qingse",
                "voice_name": "青涩青年音色"
            }
        ]
    },
    "request_id": "6cd17383-fc97-9445-adad-e4deb16716af"
}
```

### 删除音色 <span id="62828c090dkbi" />

**请求体**

| **参数**            | **类型** | **是否必选** | **说明**                                |
| ----------------- | ------ | -------- | ------------------------------------- |
| model             | string | 是        | 模型名称。固定填写 `MiniMax/speech-2.8-turbo`。 |
| input             | object | 是        | 请求参数。                                 |
| input.action      | string | 是        | 需要进行的操作，设置为 `delete_voice`（删除声音）。     |
| input.voice\_type | string | 是        | 设置为 `voice_cloning`。                  |
| input.voice\_id   | string | 是        | 需要删除的音色 ID。                           |

**请求示例**

```bash
curl -X POST 'https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation' \
-H "Authorization: Bearer $DASHSCOPE_API_KEY" \
-H 'Content-Type: application/json; charset=utf-8' \
-d '{
  "input": {
    "action": "delete_voice",
    "voice_type": "voice_cloning",
    "voice_id": "bailian-test-voice-22"
  },
  "model": "MiniMax/speech-2.8-turbo"
}'
```

**返回体**

| **参数**                         | **类型**  | **说明**                                                                                                                                            |
| ------------------------------ | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| request\_id                    | string  | 本次调用的唯一标识符。                                                                                                                                       |
| output                         | object  | 模型返回的数据。                                                                                                                                          |
| output.voice\_id               | string  | 被删除音色 ID。                                                                                                                                         |
| output.created\_time           | string  | 被删除音色的创建时间，格式 yyyy-mm-dd。                                                                                                                         |
| output.base\_resp              | object  | 本次请求的状态码和详情。                                                                                                                                      |
| output.base\_resp.status\_code | integer | 状态码。<ul><li>`0`：请求结果正常</li><li>`2013`：输入参数信息不正常</li></ul> 更多内容可查看 [**错误码查询列表**](https://platform.minimaxi.com/docs/api-reference/errorcode) 了解详情。 |
| output.base\_resp.status\_msg  | string  | 状态详情。                                                                                                                                             |

**返回示例**

```json
{
    "output": {
        "base_resp": {
            "status_code": 0,
            "status_msg": "success"
        },
        "created_time": "2026-03-20",
        "voice_id": "bailian-test-voice-21"
    },
    "request_id": "045a4858-c9c4-942d-9fab-57e97a6305c3"
}
```
