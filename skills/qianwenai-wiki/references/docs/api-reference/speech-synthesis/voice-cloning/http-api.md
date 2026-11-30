> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 音色复刻 HTTP API 参考

> 按目标模型查阅创建、查询、更新和删除音色的 HTTP 参数、响应与示例。

本文介绍音色复刻的 HTTP API。根据后续使用音色的目标模型，选择对应字段和示例。每个操作使用统一参数表，字段的类型、必选性和取值差异写在对应模型的说明中。

| 目标模型                                         | 本文提供的操作                      |
| -------------------------------------------- | ---------------------------- |
| Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice | 创建音色、查询音色列表、查询音色详情、更新音色、删除音色 |
| Qwen-Omni、Qwen-Omni-Realtime                 | 创建音色、查询音色列表、删除音色             |
| Qwen-LiveTranslate-Realtime                  | 创建预建音色、删除预建音色                |
| MiniMax                                      | 创建音色                         |

先[获取 API Key](/api-reference/preparation/api-key)并[配置环境变量](/api-reference/preparation/export-api-key-env)。请求示例读取 `DASHSCOPE_API_KEY`。使用不同 API 管理同一音色时，请使用同一账号。

## 接口地址 <span id="h2-url" />

### Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice、Qwen-Omni、Qwen-Omni-Realtime

`POST https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization`

### Qwen-LiveTranslate-Realtime

`POST https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization`

### MiniMax

HTTP 请求地址：`POST https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation`

SDK 调用配置的 `base_url`：`https://maas.qianwenaiapi.com/api/v1`。

<Note>
  第三方模型（MiniMax）目前仅支持通过 `maas.qianwenaiapi.com` 域名调用，暂不支持专属域名。
</Note>

## 请求头 <span id="h2-headers" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "24.99%" }} />

    <col style={{ width: "8.54%" }} />

    <col style={{ width: "10.32%" }} />

    <col style={{ width: "56.15%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}><strong>参数</strong></th>
      <th style={{ verticalAlign: "top" }}><strong>类型</strong></th>
      <th style={{ verticalAlign: "top" }}><strong>是否必选</strong></th>
      <th style={{ verticalAlign: "top" }}><strong>说明</strong></th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        Authorization
      </td>

      <td style={{ verticalAlign: "top" }}>
        string
      </td>

      <td style={{ verticalAlign: "top" }}>
        是
      </td>

      <td style={{ verticalAlign: "top" }}>
        鉴权令牌，格式为`Bearer <your_api_key>`，使用时，将"`<your_api_key>`"替换为实际的API Key。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        Content-Type
      </td>

      <td style={{ verticalAlign: "top" }}>
        string
      </td>

      <td style={{ verticalAlign: "top" }}>
        是
      </td>

      <td style={{ verticalAlign: "top" }}>
        请求体的媒体类型。按模型系列设置：

        - Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice、Qwen-Omni、Qwen-Omni-Realtime、Qwen-LiveTranslate-Realtime：`application/json`。
        - MiniMax：`application/json; charset=utf-8`。
      </td>
    </tr>
  </tbody>
</table>

## 创建音色 <span id="h2-create" /> <span id="h3-create-enrollment" />  <span id="1eaa57d82did9" />

### 音频要求与费用

**Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice：**

参考音频要求见[声音复刻用户指南](/developer-guides/speech/voice-cloning#vc02_audio_h2)。Qwen-Audio-Realtime 的复刻流程见[实时语音对话音色复刻](/developer-guides/speech/voice-cloning#qar_vc_h3)。Qwen-Audio-Realtime 创建音色免费，模型调用按目标模型计费，详情见[计费说明](/developer-guides/speech/voice-cloning#vc07_billing_h3)，数量限制见[配额说明](/developer-guides/speech/voice-cloning#vc07_quota_h2)。

**Qwen-Omni、Qwen-Omni-Realtime：**

输入音频支持 WAV（16bit）、MP3、M4A，推荐 10～20 秒，最长 60 秒，文件小于 10 MB，采样率不低于 24 kHz，且为单声道。音频必须包含至少 3 秒连续清晰朗读，停顿不超过 2 秒；整段音频应避免背景音乐、噪音或其他人声。请使用正常说话音频，不要上传歌曲或唱歌音频。支持的语种与方言见下方 `language` 参数；录制建议见[音频要求](/developer-guides/speech/omni-voice-cloning#fe3daa6c3f7jw)。

复刻步骤、完整示例与费用见[声音复刻用户指南](/developer-guides/speech/omni-voice-cloning)。

**Qwen-LiveTranslate-Realtime：**

支持 `qwen3.8-livetranslate-flash-realtime` 和 `qwen3.5-livetranslate-flash-realtime`。本节介绍提前创建音色；翻译过程中实时提取输入音色的方式见[音色配置](/api-reference/speech-translation/livetranslate-realtime/voice-cloning-api)。提前创建音色另行计费，模型调用仍按 Token 用量计费，见[计费说明](/developer-guides/speech/realtime-translation#e02a82e668y2c)。参考音频使用公网可访问的 URL。

**MiniMax：**

<Note>
  音色复刻请求会生成一段试听音频，试听音频按所选模型的同步语音合成单价额外计费。
</Note>

<table bordertype="no-border" style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "50%" }} />

    <col style={{ width: "50%" }} />
  </colgroup>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        ### 请求体 <span id="h3-cr-rq" />

        <strong>model</strong> `string`

        **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice（必选）：**

        固定为 `voice-enrollment`。

        **Qwen-Omni、Qwen-Omni-Realtime（必选）：**

        声音复刻模型，固定为`qwen-voice-enrollment`。

        **Qwen-LiveTranslate-Realtime：**

        声音复刻模型，使用 `qwen-voice-enrollment`。

        **MiniMax（必选）：**

        指定合成试听音频使用的语音模型。

        支持的模型：

        - MiniMax/speech-2.8-hd
        - MiniMax/speech-02-hd
        - MiniMax/speech-2.8-turbo
        - MiniMax/speech-02-turbo

        <strong>input</strong> `object`

        **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice（必选）：**

        输入参数对象。

        **Qwen-Omni、Qwen-Omni-Realtime（必选）：**

        输入参数对象。

        **Qwen-LiveTranslate-Realtime：**

        输入参数对象。

        **MiniMax（必选）：**

        输入参数对象。

        <Accordion title="属性">
          <strong>action</strong> `string`

          **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice（必选）：**

          固定为 `create_voice`。

          **Qwen-Omni、Qwen-Omni-Realtime（必选）：**

          操作类型，固定为`create`。

          **Qwen-LiveTranslate-Realtime：**

          创建音色时使用 `create`。

          **MiniMax（必选）：**

          需要进行的操作，支持设置为：`voice_clone`（声音克隆）

          <strong>target\_model</strong> `string`

          **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice（必选）：**

          驱动音色的目标模型。必须与后续使用该音色的模型一致，否则调用失败。

          **Qwen-Omni、Qwen-Omni-Realtime（必选）：**

          驱动音色的全模态模型：

          - qwen3.8-omni-flash-realtime
          - qwen3.5-omni-plus-realtime
          - qwen3.5-omni-flash-realtime
          - qwen3.5-omni-plus
          - qwen3.5-omni-flash

          必须与后续调用全模态接口时使用的模型一致，否则合成会失败。

          **Qwen-LiveTranslate-Realtime：**

          驱动音色的实时翻译模型，须与后续会话使用的模型一致。

          <strong>audio</strong> `string` / `object`

          **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice（必选），类型为 `string`：**

          用于复刻音色的参考音频，支持公网可访问的 URL 或 Base64 Data URI，例如 `data:audio/wav;base64,...`。

          <Note>
            兼容旧参数 `url`；使用 `url` 时可不传 `audio`。`url` 将逐步废弃，建议改用 `audio`。
          </Note>

          **Qwen-Omni、Qwen-Omni-Realtime（必选），类型为 `object`：**

          参考音频对象。

          **Qwen-LiveTranslate-Realtime，类型为 `object`：**

          参考音频对象。

          <Accordion title="属性">
            <strong>data</strong> `string`

            **Qwen-Omni、Qwen-Omni-Realtime（必选）：**

            用于复刻的音频（录制时需遵循[录音操作指南](/developer-guides/speech/omni-voice-cloning#8d342f3949vge)，音频需满足[音频要求](/developer-guides/speech/omni-voice-cloning#fe3daa6c3f7jw)）。

            可通过以下两种方式提交音频数据：

            1. [Data URL](https://www.rfc-editor.org/rfc/rfc2397)

               格式：`data:<mediatype>;base64,<data>`

               - `<mediatype>`：MIME类型

                 - WAV：`audio/wav`
                 - MP3：`audio/mpeg`
                 - M4A：`audio/mp4`
               - `<data>`：音频转成的Base64编码的字符串

                 Base64编码会增大体积，请控制原文件大小，确保编码后仍小于10MB
               - 示例：`data:audio/wav;base64,SUQzBAAAAAAAI1RTU0UAAAAPAAADTGF2ZjU4LjI5LjEwMAAAAAAAAAAAAAAA//PAxABQ/BXRbMPe4IQAhl9`

            2. 音频URL（推荐将音频[上传至OSS](https://help.aliyun.com/zh/oss/user-guide/simple-upload#a632b50f190j8)）

               - 文件大小不超过10MB
               - URL必须公网可访问且无需鉴权

            <Accordion title="Data URL 编码示例">
              <CodeGroup dropdown>
                ```python
                import base64, pathlib

                # input.mp3为用于声音复刻的本地音频文件，请替换为自己的音频文件路径，确保其符合音频要求
                file_path = pathlib.Path("input.mp3")
                base64_str = base64.b64encode(file_path.read_bytes()).decode()
                data_uri = f"data:audio/mpeg;base64,{base64_str}"
                ```

                ```java
                import java.nio.file.*;
                import java.util.Base64;

                public class Main {
                    /**
                     * filePath为用于声音复刻的本地音频文件，请替换为自己的音频文件路径，确保其符合音频要求
                     */
                    public static String toDataUrl(String filePath) throws Exception {
                        byte[] bytes = Files.readAllBytes(Paths.get(filePath));
                        String encoded = Base64.getEncoder().encodeToString(bytes);
                        return "data:audio/mpeg;base64," + encoded;
                    }

                    // 使用示例
                    public static void main(String[] args) throws Exception {
                        System.out.println(toDataUrl("input.mp3"));
                    }
                }
                ```
              </CodeGroup>
            </Accordion>

            **Qwen-LiveTranslate-Realtime：**

            参考音频的公网 URL。
          </Accordion>

          <strong>prefix</strong> `string`

          **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice（必选）：**

          音色名称前缀，仅允许数字和英文字母，不超过10个字符。生成的音色名格式：`{target_model}-{prefix}-{唯一标识}`。

          <strong>language\_hints</strong> `array[string]`

          **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice（可选）：**

          辅助模型识别样本音频的语种，从而更准确地提取音色特征，提升复刻效果。若设置的语种与实际音频语种不符（例如为中文音频设置 `en`），系统将忽略该设置并自动检测语种。

          此参数为数组，长度必须为 1。

          <Note>
            适用于 qwen-audio-3.1-tts-plus、qwen-audio-3.1-tts-flash、qwen-audio-3.0-tts-plus、qwen-audio-3.0-tts-flash、qwen-audio-3.1-realtime-plus、qwen-audio-3.1-realtime-flash、qwen-audio-3.0-realtime-plus、qwen-audio-3.0-realtime-flash、cosyvoice-v3.5-plus、cosyvoice-v3.5-flash、cosyvoice-v3-plus、cosyvoice-v3-flash。
          </Note>

          <Accordion title="点击查看各模型支持的语言">
            - qwen-audio-3.1-tts-plus、qwen-audio-3.1-tts-flash、qwen-audio-3.0-tts-plus、qwen-audio-3.0-tts-flash、qwen-audio-3.1-realtime-plus、qwen-audio-3.1-realtime-flash、qwen-audio-3.0-realtime-plus、qwen-audio-3.0-realtime-flash：

              - zh：中文
              - en：英语
              - fr：法语
              - de：德语
              - ja：日语
              - ko：韩语
              - ru：俄语
              - pt：葡萄牙语
              - th：泰语
              - id：印尼语
              - vi：越南语
              - it：意大利语
              - es：西班牙语
              - ms：马来西亚语
              - fil：菲律宾语
              - ar：阿拉伯语
            - cosyvoice-v3-plus：

              - zh：中文
              - en：英文
              - fr：法语
              - de：德语
              - ja：日语
              - ko：韩语
              - ru：俄语
            - cosyvoice-v3.5-plus、cosyvoice-v3.5-flash、cosyvoice-v3-flash：

              - zh：中文
              - en：英文
              - fr：法语
              - de：德语
              - ja：日语
              - ko：韩语
              - ru：俄语
              - pt：葡萄牙语
              - th：泰语
              - id：印尼语
              - vi：越南语
          </Accordion>

          默认值：\["zh"]。

          <strong>max\_prompt\_audio\_length</strong> `float`

          **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice（可选）：**

          音频预处理后用于声音复刻的参考音频最大时长（秒）。取值范围：\[3.0, 30.0]。

          默认值：10.0。

          <Note>
            适用于 qwen-audio-3.1-tts-plus、qwen-audio-3.1-tts-flash、qwen-audio-3.0-tts-plus、qwen-audio-3.0-tts-flash、qwen-audio-3.1-realtime-plus、qwen-audio-3.1-realtime-flash、qwen-audio-3.0-realtime-plus、qwen-audio-3.0-realtime-flash、cosyvoice-v3.5-plus、cosyvoice-v3.5-flash、cosyvoice-v3-flash。
          </Note>

          <strong>enable\_preprocess</strong> `boolean`

          **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice（可选）：**

          是否开启音频预处理（降噪、音频增强、音量规整）。有背景噪音时建议开启；安静环境建议关闭以最大程度还原音色。

          默认值：false。

          <Note>
            适用于 qwen-audio-3.1-tts-plus、qwen-audio-3.1-tts-flash、qwen-audio-3.0-tts-plus、qwen-audio-3.0-tts-flash、qwen-audio-3.1-realtime-plus、qwen-audio-3.1-realtime-flash、qwen-audio-3.0-realtime-plus、qwen-audio-3.0-realtime-flash、cosyvoice-v3.5-plus、cosyvoice-v3.5-flash、cosyvoice-v3-flash。
          </Note>

          <strong>enable\_volume\_normalization</strong> `string`

          **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice（可选）：**

          是否对用于声音复刻的样本音频进行音量归一化。取值：

          - `"true"`：开启音量归一化。
          - `"false"`：关闭音量归一化。

          开启后，使用所创建音色合成的音频，其音量可能与关闭该参数时创建的音色不同。

          默认值：`"false"`。

          <strong>preferred\_name</strong> `string`

          **Qwen-Omni、Qwen-Omni-Realtime（必选）：**

          为音色指定一个便于识别的名称（仅允许数字、大小写字母和下划线，不超过16个字符）。建议选用与角色、场景相关的标识。

          > 该关键字会在复刻的音色名中出现，例如关键字为“guanyu”，最终音色名为“qwen-omni-vc-guanyu-voice-20250812105009984-838b”

          **Qwen-LiveTranslate-Realtime：**

          音色名称中的标识。

          <strong>text</strong> `string`

          **Qwen-Omni、Qwen-Omni-Realtime（可选）：**

          与`audio` 对象中的 `data`音频内容相匹配的文本。

          传入该参数后，服务端会对比音频与该文本的差异，若差异过大，将返回Audio.PreprocessError。

          **MiniMax（必选）：**

          复刻声音期望试听的内容。限制 1000 字符以内。

          <Note>
            试听将根据字符数正常收取语音合成费用，收费标准参见MiniMax模型价格。
          </Note>

          - 语气词标签：仅当模型选择 `speech-2.8-hd` 或 `speech-2.8-turbo` 时，支持在文本中插入语气词标签。支持的语气词：`(laughs)`（笑声）、`(chuckle)`（轻笑）、`(coughs)`（咳嗽）、`(clear-throat)`（清嗓子）、`(groans)`（呻吟）、`(breath)`（正常换气）、`(pant)`（喘气）、`(inhale)`（吸气）、`(exhale)`（呼气）、`(gasps)`（倒吸气）、`(sniffs)`（吸鼻子）、`(sighs)`（叹气）、`(snorts)`（喷鼻息）、`(burps)`（打嗝）、`(lip-smacking)`（咂嘴）、`(humming)`（哼唱）、`(hissing)`（嘶嘶声）、`(emm)`（嗯）、`(whistles)`（口哨）、`(sneezes)`（喷嚏）、`(crying)`（抽泣）、`(applause)`（鼓掌）

          <strong>language</strong> `string`

          **Qwen-Omni、Qwen-Omni-Realtime（可选）：**

          `audio` 对象中的 `data`音频对应的语种。

          支持`zh`（中文）、`en`（英文）、`de`（德语）、`it`（意大利语）、`pt`（葡萄牙语）、`es`（西班牙语）、`ja`（日语）、`ko`（韩语）、`fr`（法语）、`ru`（俄语）、`th`（泰语）、`id`（印尼语）、`ar`（阿拉伯语）、`cs`（捷克语）、`da`（丹麦语）、`nl`（荷兰语）、`fi`（芬兰语）、`he`（希伯来语）、`hi`（印地语）、`is`（冰岛语）、`ms`（马来语）、`no`（挪威语）、`fa`（波斯语）、`pl`（波兰语）、`sv`（瑞典语）、`tl`（他加禄语）、`tr`（土耳其语）、`ur`（乌尔都语）、`vi`（越南语）。

          中文方言：`Dongbei`（东北话）、`Shannxi`（陕西话）、`Sichuan`（四川话）、`Henan`（河南话）、`Changsha`（长沙话）、`Tianjin`（天津话）、`Hangzhou`（杭州话）、`Liaoning`（辽宁话）、`Shenyang`（沈阳话）、`Anshan`（鞍山话）。

          若使用该参数，设置的语种要和实际用于复刻的音频的语种一致。

          <strong>audio\_url</strong> `string`

          **MiniMax（必选）：**

          需要复刻的音频文件 URL，音频需符合以下规范：

          - 音频格式需为：mp3、m4a、wav 格式
          - 音频的时长最少应不低于 10 秒，最长应不超过 5 分钟
          - 音频文件大小需不超过 20 MB

          <strong>clone\_prompt</strong> `object`

          **MiniMax（可选）：**

          音色复刻示例音频，提供本参数将有助于增强语音合成的音色相似度和稳定性。若使用本参数，需准备一小段示例音频。

          <Accordion title="属性">
            <strong>prompt\_audio</strong> `string`

            **MiniMax（可选）：**

            示例音频文件 URL，音频需符合以下规范：

            - 音频格式需为：mp3、m4a、wav 格式
            - 音频时长小于 8 秒
            - 音频文件大小需不超过 20 MB

            <strong>prompt\_text</strong> `string`

            **MiniMax（可选）：**

            示例音频的对应文本，需确保和音频内容一致，句末需有标点符号做结尾。
          </Accordion>

          <strong>voice\_id</strong> `string`

          **MiniMax（必选）：**

          克隆音色的 voice\_id，正确示例："MiniMax001"。用户进行自定义 voice\_id 时需注意：

          - 自定义的 voice\_id 长度范围\[8,256]
          - 首字符必须为英文字母
          - 允许数字、字母、-、\_
          - 末位字符不可为 -、\_
          - voice\_id 不可与已有 id 重复，否则会报错

          <Note>
            该参数全局唯一，建议使用时间戳等个性化信息命名。
          </Note>

          <strong>language\_boost</strong> `enum<string>`

          **MiniMax（可选）：**

          默认值：null。

          是否增强对指定的小语种和方言的识别能力。可设置为 `auto` 让模型自主判断。

          <Accordion title="可用选项">
            `Chinese`, `Chinese,Yue`, `English`, `Arabic`, `Russian`, `Spanish`, `French`, `Portuguese`, `German`, `Turkish`, `Dutch`, `Ukrainian`, `Vietnamese`, `Indonesian`, `Japanese`, `Italian`, `Korean`, `Thai`, `Polish`, `Romanian`, `Greek`, `Czech`, `Finnish`, `Hindi`, `Bulgarian`, `Danish`, `Hebrew`, `Malay`, `Persian`, `Slovak`, `Swedish`, `Croatian`, `Filipino`, `Hungarian`, `Norwegian`, `Slovenian`, `Catalan`, `Nynorsk`, `Tamil`, `Afrikaans`,`auto`
          </Accordion>

          <strong>need\_noise\_reduction</strong> `boolean`

          **MiniMax（可选）：**

          默认值：false。

          音频复刻参数，表示是否开启降噪，默认值为 false。

          <strong>need\_volume\_normalization</strong> `boolean`

          **MiniMax（可选）：**

          默认值：false。

          是否开启音量归一化。

          <strong>aigc\_watermark</strong> `boolean`

          **MiniMax（可选）：**

          默认值：false。

          是否在合成试听音频的末尾添加音频节奏标识。
        </Accordion>

        <strong>parameters</strong> `object`

        **Qwen-Omni、Qwen-Omni-Realtime：**

        配置参数对象。

        <Accordion title="属性">
          <strong>voice\_clone\_mode</strong> `string`

          **Qwen-Omni、Qwen-Omni-Realtime（条件必选）：**

          声音复刻模式。使用qwen3.8-omni系列模型时必传，不传时默认回退到qwen3.5-omni talker system instruct模式（兼容旧服务）。

          可选值：

          - `normal`：普通模式
          - `dialect`：方言模式
          - `crosslingual`：跨语言模式

          该参数需放在`parameters`中。

          <strong>skip\_audio\_process</strong> `boolean`

          **Qwen-Omni、Qwen-Omni-Realtime（可选）：**

          默认值：`false`。

          是否跳过音频预处理。默认为`false`。该参数需放在`parameters`中。
        </Accordion>
      </td>

      <td style={{ verticalAlign: "top" }}>
        ### 请求示例

        <Tabs>
          <Tab title="qwen-audio-3.1-tts-plus">
            <CodeGroup>
              ```bash 声音复刻 expandable
              curl -X POST https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                  "model": "voice-enrollment",
                  "input": {
                      "action": "create_voice",
                      "target_model": "qwen-audio-3.1-tts-plus",
                      "prefix": "myvoice",
                      "audio": "https://your-audio-url.wav",
                      "language_hints": ["zh"],
                      "enable_volume_normalization": "false"
                  }
              }'
              ```
            </CodeGroup>

            使用本地 WAV 音频时，可通过以下代码生成 Base64 Data URI，并将 `audio` 的值填入创建或更新请求的 `input` 对象中的 `audio` 字段。将 `sample.wav` 替换为本地音频路径。

            ```python
            import base64
            from pathlib import Path

            audio = "data:audio/wav;base64," + base64.b64encode(
                Path("sample.wav").read_bytes()
            ).decode("ascii")
            ```
          </Tab>

          <Tab title="qwen-audio-3.1-realtime-plus">
            <CodeGroup>
              ```bash 声音复刻 expandable
              curl -X POST https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                  "model": "voice-enrollment",
                  "input": {
                      "action": "create_voice",
                      "target_model": "qwen-audio-3.1-realtime-plus",
                      "prefix": "myvoice",
                      "audio": "https://your-audio-url.wav",
                      "language_hints": ["zh"],
                      "enable_volume_normalization": "false"
                  }
              }'
              ```
            </CodeGroup>

            使用本地 WAV 音频时，可通过以下代码生成 Base64 Data URI，并将 `audio` 的值填入创建或更新请求的 `input` 对象中的 `audio` 字段。将 `sample.wav` 替换为本地音频路径。

            ```python
            import base64
            from pathlib import Path

            audio = "data:audio/wav;base64," + base64.b64encode(
                Path("sample.wav").read_bytes()
            ).decode("ascii")
            ```
          </Tab>

          <Tab title="qwen3.8-omni-flash-realtime">
            cURL 示例使用音频 URL，请将 `https://xxx.wav` 替换为实际地址。Python 和 Java 示例读取本地音频，请将 `input.mp3` 替换为实际文件路径。

            <CodeGroup dropdown>
              ```bash cURL expandable
              # 未配置环境变量时，将下方 $DASHSCOPE_API_KEY 替换为实际 API Key。
              # ======= 重要提示 =======
              # === 执行时请删除该注释 ===

              curl -X POST https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                  "model": "qwen-voice-enrollment",
                  "input": {
                      "action": "create",
                      "target_model": "qwen3.8-omni-flash-realtime",
                      "preferred_name": "chinese",
                      "audio": {
                          "data": "https://xxx.wav"
                      }
                  },
                  "parameters": {
                      "skip_audio_process": false,
                      "voice_clone_mode": "normal"
                  }
              }'
              ```

              ```python Python expandable
              import os
              import requests
              import base64, pathlib

              target_model = "qwen3.8-omni-flash-realtime"
              preferred_name = "guanyu"
              audio_mime_type = "audio/mpeg"

              file_path = pathlib.Path("input.mp3")
              base64_str = base64.b64encode(file_path.read_bytes()).decode()
              data_uri = f"data:{audio_mime_type};base64,{base64_str}"

              # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：api_key = "sk-xxx"
              api_key = os.getenv("DASHSCOPE_API_KEY")
              url = "https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization"

              payload = {
                  "model": "qwen-voice-enrollment", # 不要修改这个值
                  "parameters": {"voice_clone_mode": "normal"},
                  "input": {
                      "action": "create",
                      "target_model": target_model,
                      "preferred_name": preferred_name,
                      "audio": {
                          "data": data_uri
                      }
                  }
              }

              headers = {
                  "Authorization": f"Bearer {api_key}",
                  "Content-Type": "application/json"
              }

              # 发送 POST 请求
              resp = requests.post(url, json=payload, headers=headers)

              if resp.status_code == 200:
                  data = resp.json()
                  voice = data["output"]["voice"]
                  print(f"生成的 voice 参数为: {voice}")
              else:
                  print("请求失败:", resp.status_code, resp.text)
              ```

              ```java Java expandable
              import com.google.gson.Gson;
              import com.google.gson.JsonObject;

              import java.io.*;
              import java.net.HttpURLConnection;
              import java.net.URL;
              import java.nio.file.*;
              import java.util.Base64;

              public class Main {
                  private static final String TARGET_MODEL = "qwen3.8-omni-flash-realtime";
                  private static final String PREFERRED_NAME = "guanyu";
                  private static final String AUDIO_FILE = "input.mp3";
                  private static final String AUDIO_MIME_TYPE = "audio/mpeg";

                  public static String toDataUrl(String filePath) throws Exception {
                      byte[] bytes = Files.readAllBytes(Paths.get(filePath));
                      String encoded = Base64.getEncoder().encodeToString(bytes);
                      return "data:" + AUDIO_MIME_TYPE + ";base64," + encoded;
                  }

                  public static void main(String[] args) {
                      // 若没有配置环境变量，请用千问AI平台API Key将下行替换为：String apiKey = "sk-xxx";
                      String apiKey = System.getenv("DASHSCOPE_API_KEY");
                      String apiUrl = "https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization";

                      try {
                          // 构造 JSON 请求体（注意内部的引号需转义）
                          String jsonPayload =
                                  "{"
                                          + "\"model\": \"qwen-voice-enrollment\"," // 不要修改该值
                                          + "\"parameters\": {\"voice_clone_mode\": \"normal\"},"
                                          + "\"input\": {"
                                          +     "\"action\": \"create\","
                                          +     "\"target_model\": \"" + TARGET_MODEL + "\","
                                          +     "\"preferred_name\": \"" + PREFERRED_NAME + "\","
                                          +     "\"audio\": {"
                                          +         "\"data\": \"" + toDataUrl(AUDIO_FILE) + "\""
                                          +     "}"
                                          + "}"
                                          + "}";

                          HttpURLConnection con = (HttpURLConnection) new URL(apiUrl).openConnection();
                          con.setRequestMethod("POST");
                          con.setRequestProperty("Authorization", "Bearer " + apiKey);
                          con.setRequestProperty("Content-Type", "application/json");
                          con.setDoOutput(true);

                          // 发送请求体
                          try (OutputStream os = con.getOutputStream()) {
                              os.write(jsonPayload.getBytes("UTF-8"));
                          }

                          int status = con.getResponseCode();
                          InputStream is = (status >= 200 && status < 300)
                                  ? con.getInputStream()
                                  : con.getErrorStream();

                          StringBuilder response = new StringBuilder();
                          try (BufferedReader br = new BufferedReader(new InputStreamReader(is, "UTF-8"))) {
                              String line;
                              while ((line = br.readLine()) != null) {
                                  response.append(line);
                              }
                          }

                          System.out.println("HTTP 状态码: " + status);
                          System.out.println("返回内容: " + response.toString());

                          if (status == 200) {
                              // 解析 JSON
                              Gson gson = new Gson();
                              JsonObject jsonObj = gson.fromJson(response.toString(), JsonObject.class);
                              String voice = jsonObj.getAsJsonObject("output").get("voice").getAsString();
                              System.out.println("生成的 voice 参数为: " + voice);
                          }

                      } catch (Exception e) {
                          e.printStackTrace();
                      }
                  }
              }
              ```
            </CodeGroup>
          </Tab>

          <Tab title="qwen3.8-livetranslate-flash-realtime">
            ```http
            POST https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization
            Authorization: Bearer $DASHSCOPE_API_KEY
            Content-Type: application/json
            ```

            ```bash expandable
            curl -X POST 'https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization' \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H 'Content-Type: application/json' \
              -d '{
                "model": "qwen-voice-enrollment",
                "input": {
                  "action": "create",
                  "target_model": "qwen3.8-livetranslate-flash-realtime",
                  "preferred_name": "tmtest381103",
                  "audio": {
                    "data": "https://dashscope.oss-cn-beijing.aliyuncs.com/samples/audio/cosyvoice/cosyvoice-zeroshot-sample.wav"
                  }
                }
              }'
            ```
          </Tab>

          <Tab title="MiniMax/speech-2.8-turbo">
            <Note>
              第三方模型（MiniMax）目前仅支持通过`maas.qianwenaiapi.com`域名调用，暂不支持专属域名
            </Note>

            ```bash expandable
            curl -X POST 'https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation' \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H 'Content-Type: application/json; charset=utf-8' \
              -d '{
                "input": {
                  "action": "voice_clone",
                  "voice_id": "bailian-test-voice-22",
                  "audio_url": "https://dashscope.oss-cn-beijing.aliyuncs.com/samples/audio/cosyvoice/cosyvoice-zeroshot-sample.wav",
                  "text": "今天天气怎么样？"
                },
                "model": "MiniMax/speech-2.8-turbo"
              }'
            ```
          </Tab>
        </Tabs>
      </td>
    </tr>
  </tbody>
</table>

<table bordertype="no-border" style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "50%" }} />

    <col style={{ width: "50%" }} />
  </colgroup>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        ### 返回体 <span id="h3-cr-rs" />

        <strong>request\_id</strong> `string`

        **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice：**

        本次调用的唯一标识符。

        **Qwen-Omni、Qwen-Omni-Realtime：**

        Request ID。

        **Qwen-LiveTranslate-Realtime：**

        请求 ID。

        **MiniMax：**

        本次调用的唯一标识符。

        <strong>output</strong> `object`

        **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice：**

        模型返回的数据。

        **Qwen-Omni、Qwen-Omni-Realtime：**

        输出参数对象。

        **Qwen-LiveTranslate-Realtime：**

        输出参数对象。

        **MiniMax：**

        输出参数对象。

        <Accordion title="属性">
          <strong>voice\_id</strong> `string`

          **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice：**

          音色 ID。Qwen-Audio-TTS、CosyVoice 将其设置为语音合成接口的 `voice` 参数。Qwen-Audio-Realtime 在 `session.update` 事件的 `session` 对象中设置 `voice`，见[音色配置](/api-reference/qwen-audio-realtime/voice-cloning-api#在实时对话中使用音色)。

          <strong>voice</strong> `string`

          **Qwen-Omni、Qwen-Omni-Realtime：**

          音色名称，可用于后续 Omni 接口的 `voice` 参数。

          **Qwen-LiveTranslate-Realtime：**

          创建的音色 ID，在后续翻译会话的 `voice` 中使用。

          <strong>target\_model</strong> `string`

          **Qwen-Omni、Qwen-Omni-Realtime：**

          驱动音色的全模态模型：

          - qwen3.8-omni-flash-realtime

          - qwen3.5-omni-plus-realtime

          - qwen3.5-omni-flash-realtime

          - qwen3.5-omni-plus

          - qwen3.5-omni-flash

          必须与后续调用全模态接口时使用的模型一致，否则合成会失败。

          **Qwen-LiveTranslate-Realtime：**

          创建音色时指定的目标模型。

          <strong>input\_sensitive</strong> `boolean`

          **MiniMax：**

          输入音频是否命中风控。

          <strong>input\_sensitive\_type</strong> `integer`

          **MiniMax：**

          输入音频命中风控的类型，取值为以下其一：

          - 0：正常
          - 1：严重违规
          - 2：色情
          - 3：广告
          - 4：违禁
          - 5：谩骂
          - 6：暴恐
          - 7：其他

          <strong>demo\_audio</strong> `string`

          **MiniMax：**

          链接形式的试听音频。

          <strong>base\_resp</strong> `object`

          **MiniMax：**

          <Accordion title="属性">
            <strong>status\_code</strong> `integer`

            **MiniMax：**

            状态码

            - 0: 请求结果正常
            - 1000：未知错误
            - 1001：超时
            - 1002：触发限流
            - 1004：鉴权失败
            - 1013：服务内部错误
            - 2013：输入格式信息不正常
            - 2038：无复刻权限，请检查账号认证状态

            <strong>status\_msg</strong> `string`

            **MiniMax：**

            状态详情
          </Accordion>
        </Accordion>

        <strong>usage</strong> `object`

        **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice：**

        本次请求用量信息。

        **Qwen-Omni、Qwen-Omni-Realtime：**

        用量信息。

        **MiniMax：**

        本次请求的字符用量。

        <Accordion title="属性">
          <strong>count</strong> `integer`

          **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice：**

          创建的音色数量，固定为1。

          **Qwen-Omni、Qwen-Omni-Realtime：**

          本次请求实际计入费用的“创建音色”次数，本次请求的费用为 count × 0.01<span>元</span>。

          创建音色时，count恒为1。

          <strong>characters</strong> `integer`

          **MiniMax：**

          输入文本的字符数。
        </Accordion>
      </td>

      <td style={{ verticalAlign: "top" }}>
        ### 响应示例

        <Tabs>
          <Tab title="qwen-audio-3.1-tts-plus">
            <CodeGroup>
              ```json 声音复刻
              {
                  "output": {
                      "voice_id": "qwen-audio-3.1-tts-plus-myvoice-xxxxxx"
                  },
                  "usage": {
                      "count": 1
                  },
                  "request_id": "xxxx-xxxx-xxxx"
              }
              ```
            </CodeGroup>
          </Tab>

          <Tab title="qwen-audio-3.1-realtime-plus">
            <CodeGroup>
              ```json 声音复刻
              {
                  "output": {
                      "voice_id": "qwen-audio-3.1-realtime-plus-myvoice-xxxxxx"
                  },
                  "usage": {
                      "count": 1
                  },
                  "request_id": "xxxx-xxxx-xxxx"
              }
              ```
            </CodeGroup>
          </Tab>

          <Tab title="qwen3.8-omni-flash-realtime">
            <Tabs>
              <Tab title="响应结构">
                ```json expandable
                {
                    "output": {
                        "voice": "yourVoice",
                        "target_model": "qwen3.8-omni-flash-realtime"
                    },
                    "usage": {
                        "count": 1
                    },
                    "request_id": "yourRequestId"
                }
                ```
              </Tab>

              <Tab title="返回示例">
                ```json
                {"output":{"target_model":"qwen3.8-omni-flash-realtime","voice":"qwen-omni-vc-chinese-voice-20260911161744020-3f9d"},"usage":{"count":1},"request_id":"7a36a3cb-be34-9be8-a127-df2449d51ab2"}
                ```
              </Tab>
            </Tabs>
          </Tab>

          <Tab title="qwen3.8-livetranslate-flash-realtime">
            以下响应示例为节选。

            ```json
            {
              "output": {
                "voice": "VOICE_ID",
                "target_model": "qwen3.8-livetranslate-flash-realtime"
              },
              "request_id": "REQUEST_ID"
            }
            ```
          </Tab>

          <Tab title="MiniMax/speech-2.8-turbo">
            ```json expandable
            {
                "output": {
                    "base_resp": {
                        "status_code": 0,
                        "status_msg": "success"
                    },
                    "demo_audio": "https://minimax-algeng-chat-tts.oss-cn-wulanchabu.aliyuncs.com/audio%2Feffect%2F05fdf023562aea84632d2a8c01c2366f_1773059375796_1311.mp3?Expires=1773232175&OSSAccessKeyId=YOUR_ACCESS_KEY_ID&Signature=YOUR_SIGNATURE",
                    "input_sensitive": false,
                    "input_sensitive_type": 0
                },
                "usage": {
                    "characters": 18
                },
                "request_id": "b1160386-ebf1-913f-9275-ef176c5e1c91"
            }
            ```
          </Tab>
        </Tabs>
      </td>
    </tr>
  </tbody>
</table>

## 查询音色列表 <span id="h2-list" /> <span id="401d33226330i" />

本节参数与示例对应以下模型：Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice；Qwen-Omni、Qwen-Omni-Realtime。

<Note>
  MiniMax 不支持通过本接口查询音色列表。MiniMax 的可用音色 ID（包括系统音色和复刻音色）请参见[声音管理](/api-reference/speech-synthesis/minimax-tts#b447040127fbt)。
</Note>

<table bordertype="no-border" style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "50%" }} />

    <col style={{ width: "50%" }} />
  </colgroup>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        ### 请求体 <span id="h3-ls-rq" />

        <strong>model</strong> `string`

        **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice（必选）：**

        固定为 `voice-enrollment`。

        **Qwen-Omni、Qwen-Omni-Realtime（必选）：**

        声音复刻模型，固定为`qwen-voice-enrollment`。

        <strong>input</strong> `object`

        **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice（必选）：**

        输入参数对象。

        **Qwen-Omni、Qwen-Omni-Realtime（必选）：**

        输入参数对象。

        <Accordion title="属性">
          <strong>action</strong> `string`

          **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice（必选）：**

          固定为 `list_voice`。

          **Qwen-Omni、Qwen-Omni-Realtime（必选）：**

          操作类型，固定为`list`。

          <strong>prefix</strong> `string`

          **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice（可选）：**

          按前缀筛选音色。

          <strong>page\_index</strong> `integer`

          **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice（可选）：**

          页码索引。

          **Qwen-Omni、Qwen-Omni-Realtime（可选）：**

          默认值：`0`。

          页码索引。取值范围：\[0, 1000000]。

          <strong>page\_size</strong> `integer`

          **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice（可选）：**

          每页包含数据条数。

          **Qwen-Omni、Qwen-Omni-Realtime（可选）：**

          默认值：`10`。

          每页包含数据条数。取值范围：\[0, 1000000]。

          <Tip>
            `model`：声音复刻模型，固定为`qwen-voice-enrollment`，请勿修改。
          </Tip>
        </Accordion>
      </td>

      <td style={{ verticalAlign: "top" }}>
        ### 请求示例

        <Tabs>
          <Tab title="voice-enrollment（语音合成示例）">
            <CodeGroup>
              ```bash 查询音色列表 expandable
              curl -X POST https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                  "model": "voice-enrollment",
                  "input": {
                      "action": "list_voice",
                      "prefix": "myvoice",
                      "page_size": 10,
                      "page_index": 0
                  }
              }'
              ```
            </CodeGroup>
          </Tab>

          <Tab title="voice-enrollment（实时对话示例）">
            <CodeGroup>
              ```bash 查询音色列表 expandable
              curl -X POST https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                  "model": "voice-enrollment",
                  "input": {
                      "action": "list_voice",
                      "prefix": "myvoice",
                      "page_size": 10,
                      "page_index": 0
                  }
              }'
              ```
            </CodeGroup>
          </Tab>

          <Tab title="qwen-voice-enrollment（全模态示例）">
            <CodeGroup dropdown>
              ```bash cURL expandable
              # 未配置环境变量时，将下方 $DASHSCOPE_API_KEY 替换为实际 API Key。
              # ======= 重要提示 =======
              # === 执行时请删除该注释 ===

              curl --location --request POST 'https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization' \
              --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
              --header 'Content-Type: application/json' \
              --data '{
                  "model": "qwen-voice-enrollment",
                  "input": {
                      "action": "list",
                      "page_size": 10,
                      "page_index": 0
                  }
              }'
              ```

              ```python Python expandable
              import os
              import requests

              # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：api_key = "sk-xxx"
              api_key = os.getenv("DASHSCOPE_API_KEY")
              url = "https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization"

              payload = {
                  "model": "qwen-voice-enrollment", # 不要修改该值
                  "input": {
                      "action": "list",
                      "page_size": 10,
                      "page_index": 0
                  }
              }

              headers = {
                  "Authorization": f"Bearer {api_key}",
                  "Content-Type": "application/json"
              }

              response = requests.post(url, json=payload, headers=headers)

              print("HTTP 状态码:", response.status_code)

              if response.status_code == 200:
                  data = response.json()
                  voice_list = data["output"]["voice_list"]

                  print("查询到的音色列表：")
                  for item in voice_list:
                      print(f"- 音色: {item['voice']}  创建时间: {item['gmt_create']}  模型: {item['target_model']}")
              else:
                  print("请求失败:", response.text)
              ```

              ```java Java expandable
              import com.google.gson.Gson;
              import com.google.gson.JsonArray;
              import com.google.gson.JsonObject;

              import java.io.BufferedReader;
              import java.io.InputStreamReader;
              import java.io.OutputStream;
              import java.net.HttpURLConnection;
              import java.net.URL;

              public class Main {
                  public static void main(String[] args) {
                      // 若没有配置环境变量，请用千问AI平台API Key将下行替换为：String apiKey = "sk-xxx";
                      String apiKey = System.getenv("DASHSCOPE_API_KEY");
                      String apiUrl = "https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization";

                      // JSON 请求体（旧版本 Java 无 """ 多行字符串）
                      String jsonPayload =
                              "{"
                                      + "\"model\": \"qwen-voice-enrollment\"," // 不要修改该值
                                      + "\"input\": {"
                                      +     "\"action\": \"list\","
                                      +     "\"page_size\": 10,"
                                      +     "\"page_index\": 0"
                                      + "}"
                                      + "}";

                      try {
                          HttpURLConnection con = (HttpURLConnection) new URL(apiUrl).openConnection();
                          con.setRequestMethod("POST");
                          con.setRequestProperty("Authorization", "Bearer " + apiKey);
                          con.setRequestProperty("Content-Type", "application/json");
                          con.setDoOutput(true);

                          try (OutputStream os = con.getOutputStream()) {
                              os.write(jsonPayload.getBytes("UTF-8"));
                          }

                          int status = con.getResponseCode();
                          BufferedReader br = new BufferedReader(new InputStreamReader(
                                  status >= 200 && status < 300 ? con.getInputStream() : con.getErrorStream(), "UTF-8"));

                          StringBuilder response = new StringBuilder();
                          String line;
                          while ((line = br.readLine()) != null) {
                              response.append(line);
                          }
                          br.close();

                          System.out.println("HTTP 状态码: " + status);
                          System.out.println("返回 JSON: " + response.toString());

                          if (status == 200) {
                              Gson gson = new Gson();
                              JsonObject jsonObj = gson.fromJson(response.toString(), JsonObject.class);
                              JsonArray voiceList = jsonObj.getAsJsonObject("output").getAsJsonArray("voice_list");

                              System.out.println("\n 查询到的音色列表：");
                              for (int i = 0; i < voiceList.size(); i++) {
                                  JsonObject voiceItem = voiceList.get(i).getAsJsonObject();
                                  String voice = voiceItem.get("voice").getAsString();
                                  String gmtCreate = voiceItem.get("gmt_create").getAsString();
                                  String targetModel = voiceItem.get("target_model").getAsString();

                                  System.out.printf("- 音色: %s  创建时间: %s  模型: %s\n",
                                          voice, gmtCreate, targetModel);
                              }
                          }

                      } catch (Exception e) {
                          e.printStackTrace();
                      }
                  }
              }
              ```
            </CodeGroup>
          </Tab>
        </Tabs>
      </td>
    </tr>
  </tbody>
</table>

<table bordertype="no-border" style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "50%" }} />

    <col style={{ width: "50%" }} />
  </colgroup>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        ### 返回体 <span id="h3-ls-rs" />

        <strong>request\_id</strong> `string`

        **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice：**

        本次调用的唯一标识符。

        **Qwen-Omni、Qwen-Omni-Realtime：**

        Request ID。

        <strong>output</strong> `object`

        **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice：**

        模型返回的数据。

        **Qwen-Omni、Qwen-Omni-Realtime：**

        输出参数对象。

        <Accordion title="属性">
          <strong>voice\_list</strong> `array[object]`

          **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice：**

          查询到的音色列表。

          **Qwen-Omni、Qwen-Omni-Realtime：**

          <Accordion title="属性">
            <strong>voice\_id</strong> `string`

            **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice：**

            音色 ID。Qwen-Audio-TTS、CosyVoice 将其设置为语音合成接口的 `voice` 参数。Qwen-Audio-Realtime 在 `session.update` 事件的 `session` 对象中设置 `voice`，见[音色配置](/api-reference/qwen-audio-realtime/voice-cloning-api#在实时对话中使用音色)。

            <strong>target\_model</strong> `string`

            **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice：**

            驱动音色的目标模型（语音合成或实时语音对话）。

            <strong>gmt\_create</strong> `string`

            **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice：**

            创建时间。

            **Qwen-Omni、Qwen-Omni-Realtime：**

            创建音色的时间。

            <strong>gmt\_modified</strong> `string`

            **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice：**

            修改时间。

            <strong>status</strong> `string`

            **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice：**

            音色状态，取值参见"音色状态说明"。

            <strong>voice</strong> `string`

            **Qwen-Omni、Qwen-Omni-Realtime：**

            音色名称，可用于后续 Omni 接口的 `voice` 参数。

            <strong>target\_model</strong> `string`

            **Qwen-Omni、Qwen-Omni-Realtime：**

            驱动音色的全模态模型：

            - qwen3.8-omni-flash-realtime

            - qwen3.5-omni-plus-realtime

            - qwen3.5-omni-flash-realtime

            - qwen3.5-omni-plus

            - qwen3.5-omni-flash

            必须与后续调用全模态接口时使用的模型一致，否则合成会失败。
          </Accordion>
        </Accordion>

        <strong>usage</strong> `object`

        **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice：**

        本次请求用量信息。

        **Qwen-Omni、Qwen-Omni-Realtime：**

        用量信息。

        <Accordion title="属性">
          <strong>count</strong> `integer`

          **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice：**

          固定为 1。

          **Qwen-Omni、Qwen-Omni-Realtime：**

          本次请求实际计入费用的“创建音色”次数，本次请求的费用为count × 0.01<span>元</span>。

          查询音色不计费，因此`count`恒为0。
        </Accordion>
      </td>

      <td style={{ verticalAlign: "top" }}>
        ### 响应示例

        <Tabs>
          <Tab title="voice-enrollment（语音合成示例）">
            <CodeGroup>
              ```json 查询音色列表 expandable
              {
                  "output": {
                      "voice_list": [
                          {
                              "voice_id": "qwen-audio-3.0-tts-flash-myvoice-xxxxxx",
                              "target_model": "qwen-audio-3.0-tts-flash",
                              "gmt_create": "2024-12-11 13:38:02",
                              "gmt_modified": "2024-12-11 13:38:02",
                              "status": "OK"
                          }
                      ]
                  },
                  "usage": {
                      "count": 1
                  },
                  "request_id": "xxxx-xxxx-xxxx"
              }
              ```
            </CodeGroup>
          </Tab>

          <Tab title="voice-enrollment（实时对话示例）">
            <CodeGroup>
              ```json 查询音色列表 expandable
              {
                  "output": {
                      "voice_list": [
                          {
                              "voice_id": "qwen-audio-3.1-realtime-plus-myvoice-xxxxxx",
                              "gmt_create": "2024-12-11 13:38:02",
                              "gmt_modified": "2024-12-11 13:38:02",
                              "status": "OK"
                          }
                      ]
                  },
                  "usage": {
                      "count": 1
                  },
                  "request_id": "xxxx-xxxx-xxxx"
              }
              ```
            </CodeGroup>
          </Tab>

          <Tab title="qwen-voice-enrollment（全模态示例）">
            ```json expandable
            {
                "output": {
                    "voice_list": [
                        {
                            "voice": "yourVoice1",
                            "gmt_create": "2025-08-11 17:59:32",
                            "target_model": "qwen3.5-omni-plus-realtime"
                        },
                        {
                            "voice": "yourVoice2",
                            "gmt_create": "2025-08-11 17:38:10",
                            "target_model": "qwen3.5-omni-plus-realtime"
                        }
                    ]
                },
                "usage": {
                    "count": 0
                },
                "request_id": "yourRequestId"
            }
            ```
          </Tab>
        </Tabs>
      </td>
    </tr>
  </tbody>
</table>

## 查询音色详情 <span id="h2-query" />

本节参数与示例对应以下模型：Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice。

<Note>
  MiniMax 不支持通过本接口查询音色详情。
</Note>

<table bordertype="no-border" style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "50%" }} />

    <col style={{ width: "50%" }} />
  </colgroup>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        ### 请求体 <span id="h3-qr-rq" />

        <strong>model</strong> `string`

        **（必选）：**

        固定为 `voice-enrollment`。

        <strong>input</strong> `object`

        **（必选）：**

        输入参数对象。

        <Accordion title="属性">
          <strong>action</strong> `string`

          **（必选）：**

          固定为`query_voice`。

          <strong>voice\_id</strong> `string`

          **（必选）：**

          要查询的音色ID。
        </Accordion>
      </td>

      <td style={{ verticalAlign: "top" }}>
        ### 请求示例

        <Tabs>
          <Tab title="voice-enrollment（语音合成示例）">
            <Tabs>
              <Tab title="查询音色详情">
                ```bash expandable
                curl -X POST https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H "Content-Type: application/json" \
                -d '{
                    "model": "voice-enrollment",
                    "input": {
                        "action": "query_voice",
                        "voice_id": "yourVoiceId"
                    }
                }'
                ```
              </Tab>
            </Tabs>
          </Tab>

          <Tab title="voice-enrollment（实时对话示例）">
            ```bash expandable
            curl -X POST https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization \
            -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
                "model": "voice-enrollment",
                "input": {
                    "action": "query_voice",
                    "voice_id": "yourVoiceId"
                }
            }'
            ```
          </Tab>
        </Tabs>
      </td>
    </tr>
  </tbody>
</table>

<table bordertype="no-border" style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "50%" }} />

    <col style={{ width: "50%" }} />
  </colgroup>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        ### 返回体 <span id="h3-qr-rs" />

        <strong>request\_id</strong> `string`

        本次调用的唯一标识符。

        <strong>output</strong> `object`

        模型返回的数据。

        <Accordion title="属性">
          <strong>resource\_link</strong> `string`

          音频文件的URL地址。

          <strong>gmt\_create</strong> `string`

          创建时间。

          <strong>gmt\_modified</strong> `string`

          修改时间。

          <strong>status</strong> `string`

          音色状态，取值参见"音色状态说明"。

          <strong>target\_model</strong> `string`

          驱动音色的目标模型（语音合成或实时语音对话）。
        </Accordion>

        <strong>usage</strong> `object`

        本次请求用量信息。

        <Accordion title="属性">
          <strong>count</strong> `integer`

          固定为1。
        </Accordion>
      </td>

      <td style={{ verticalAlign: "top" }}>
        ### 响应示例

        <Tabs>
          <Tab title="voice-enrollment（语音合成示例）">
            ```json expandable
            {
                "output": {
                    "gmt_create": "2024-12-11 13:38:02",
                    "resource_link": "https://yourAudioFileUrl",
                    "target_model": "qwen-audio-3.1-tts-plus",
                    "gmt_modified": "2024-12-11 13:38:02",
                    "status": "OK"
                },
                "usage": {
                    "count": 1
                },
                "request_id": "xxxx-xxxx-xxxx"
            }
            ```
          </Tab>

          <Tab title="voice-enrollment（实时对话示例）">
            ```json expandable
            {
                "output": {
                    "gmt_create": "2024-12-11 13:38:02",
                    "resource_link": "https://yourAudioFileUrl",
                    "target_model": "qwen-audio-3.1-realtime-plus",
                    "gmt_modified": "2024-12-11 13:38:02",
                    "status": "OK"
                },
                "usage": {
                    "count": 1
                },
                "request_id": "xxxx-xxxx-xxxx"
            }
            ```
          </Tab>
        </Tabs>
      </td>
    </tr>
  </tbody>
</table>

## 更新音色 <span id="h2-update" />

本节参数与示例对应以下模型：Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice。

<Note>
  MiniMax 不支持通过本接口更新音色。
</Note>

<table bordertype="no-border" style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "50%" }} />

    <col style={{ width: "50%" }} />
  </colgroup>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        ### 请求体 <span id="h3-up-rq" />

        <strong>model</strong> `string`

        **（必选）：**

        固定为 `voice-enrollment`。

        <strong>input</strong> `object`

        **（必选）：**

        输入参数对象。

        <Accordion title="属性">
          <strong>action</strong> `string`

          **（必选）：**

          固定为`update_voice`。

          <strong>voice\_id</strong> `string`

          **（必选）：**

          要更新的音色ID。

          <strong>audio</strong> `string`

          **（必选）：**

          新的参考音频，支持公网可访问的 URL 或 Base64 Data URI，例如 `data:audio/wav;base64,...`。

          <Note>
            兼容旧参数 `url`；使用 `url` 时可不传 `audio`。`url` 将逐步废弃，建议改用 `audio`。
          </Note>
        </Accordion>
      </td>

      <td style={{ verticalAlign: "top" }}>
        ### 请求示例

        <Tabs>
          <Tab title="voice-enrollment（语音合成示例）">
            ```bash expandable
            curl -X POST https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization \
            -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
                "model": "voice-enrollment",
                "input": {
                    "action": "update_voice",
                    "voice_id": "yourVoiceId",
                    "audio": "https://new-audio-url.wav"
                }
            }'
            ```
          </Tab>

          <Tab title="voice-enrollment（实时对话示例）">
            ```bash expandable
            curl -X POST https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization \
            -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
                "model": "voice-enrollment",
                "input": {
                    "action": "update_voice",
                    "voice_id": "yourVoiceId",
                    "audio": "https://new-audio-url.wav"
                }
            }'
            ```
          </Tab>
        </Tabs>
      </td>
    </tr>
  </tbody>
</table>

<table bordertype="no-border" style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "50%" }} />

    <col style={{ width: "50%" }} />
  </colgroup>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        ### 返回体 <span id="h3-up-rs" />

        <strong>request\_id</strong> `string`

        本次调用的唯一标识符。

        <strong>output</strong> `object`

        模型返回的数据，更新操作返回空对象。

        <strong>usage</strong> `object`

        本次请求用量信息。

        <Accordion title="属性">
          <strong>count</strong> `integer`

          固定为1。
        </Accordion>
      </td>

      <td style={{ verticalAlign: "top" }}>
        ### 响应示例

        <Tabs>
          <Tab title="voice-enrollment（语音合成示例）">
            ```json
            {
                "output": {},
                "usage": {
                    "count": 1
                },
                "request_id": "xxxx-xxxx-xxxx"
            }
            ```
          </Tab>

          <Tab title="voice-enrollment（实时对话示例）">
            ```json
            {
                "output": {},
                "usage": {
                    "count": 1
                },
                "request_id": "xxxx-xxxx-xxxx"
            }
            ```
          </Tab>
        </Tabs>
      </td>
    </tr>
  </tbody>
</table>

## 删除音色 <span id="h2-delete" />

本节参数与示例对应以下模型：Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice；Qwen-Omni、Qwen-Omni-Realtime；Qwen-LiveTranslate-Realtime。

Qwen-Omni、Qwen-Omni-Realtime 删除音色后会释放对应的音色额度。

<Note>
  MiniMax 不支持通过本接口删除音色。MiniMax 音色的删除请参见[声音管理](/api-reference/speech-synthesis/minimax-tts#62828c090dkbi)。
</Note>

<table bordertype="no-border" style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "50%" }} />

    <col style={{ width: "50%" }} />
  </colgroup>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        ### 请求体 <span id="h3-dl-rq" />

        <strong>model</strong> `string`

        **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice（必选）：**

        固定为 `voice-enrollment`。

        **Qwen-Omni、Qwen-Omni-Realtime（必选）：**

        声音复刻模型，固定为`qwen-voice-enrollment`。

        **Qwen-LiveTranslate-Realtime：**

        固定为 `qwen-voice-enrollment`。

        <strong>input</strong> `object`

        **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice（必选）：**

        输入参数对象。

        **Qwen-Omni、Qwen-Omni-Realtime（必选）：**

        输入参数对象。

        **Qwen-LiveTranslate-Realtime：**

        输入参数对象。

        <Accordion title="属性">
          <strong>action</strong> `string`

          **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice（必选）：**

          固定为 `delete_voice`。

          **Qwen-Omni、Qwen-Omni-Realtime（必选）：**

          操作类型，固定为`delete`。

          **Qwen-LiveTranslate-Realtime：**

          删除预建音色时使用 `delete`。

          <strong>voice\_id</strong> `string`

          **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice（必选）：**

          要删除的音色ID。

          <strong>voice</strong> `string`

          **Qwen-Omni、Qwen-Omni-Realtime（必选）：**

          待删除的音色。

          <Tip>
            `model`：声音复刻模型，固定为`qwen-voice-enrollment`，请勿修改。
          </Tip>

          **Qwen-LiveTranslate-Realtime：**

          待删除的预建音色 ID。
        </Accordion>
      </td>

      <td style={{ verticalAlign: "top" }}>
        ### 请求示例

        <Tabs>
          <Tab title="voice-enrollment（语音合成示例）">
            <CodeGroup>
              ```bash 删除音色 expandable
              curl -X POST https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                  "model": "voice-enrollment",
                  "input": {
                      "action": "delete_voice",
                      "voice_id": "yourVoiceId"
                  }
              }'
              ```
            </CodeGroup>
          </Tab>

          <Tab title="voice-enrollment（实时对话示例）">
            <CodeGroup>
              ```bash 删除音色 expandable
              curl -X POST https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                  "model": "voice-enrollment",
                  "input": {
                      "action": "delete_voice",
                      "voice_id": "yourVoiceId"
                  }
              }'
              ```
            </CodeGroup>
          </Tab>

          <Tab title="qwen-voice-enrollment（全模态示例）">
            将 `yourVoice` 替换为要删除的音色名称。

            <CodeGroup dropdown>
              ```bash cURL expandable
              # 未配置环境变量时，将下方 $DASHSCOPE_API_KEY 替换为实际 API Key。
              # ======= 重要提示 =======
              # === 执行时请删除该注释 ===

              curl --location --request POST 'https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization' \
              --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
              --header 'Content-Type: application/json' \
              --data '{
                  "model": "qwen-voice-enrollment",
                  "input": {
                      "action": "delete",
                      "voice": "yourVoice"
                  }
              }'
              ```

              ```python Python expandable
              import os
              import requests

              # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：api_key = "sk-xxx"
              api_key = os.getenv("DASHSCOPE_API_KEY")
              url = "https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization"

              voice_to_delete = "yourVoice"  # 要删除的音色（替换为真实值）

              payload = {
                  "model": "qwen-voice-enrollment", # 不要修改该值
                  "input": {
                      "action": "delete",
                      "voice": voice_to_delete
                  }
              }

              headers = {
                  "Authorization": f"Bearer {api_key}",
                  "Content-Type": "application/json"
              }

              response = requests.post(url, json=payload, headers=headers)

              print("HTTP 状态码:", response.status_code)

              if response.status_code == 200:
                  data = response.json()
                  request_id = data["request_id"]

                  print(f"删除成功")
                  print(f"Request ID: {request_id}")
              else:
                  print("请求失败:", response.text)
              ```

              ```java Java expandable
              import com.google.gson.Gson;
              import com.google.gson.JsonObject;

              import java.io.BufferedReader;
              import java.io.InputStreamReader;
              import java.io.OutputStream;
              import java.net.HttpURLConnection;
              import java.net.URL;

              public class Main {
                  public static void main(String[] args) {
                      // 若没有配置环境变量，请用千问AI平台API Key将下行替换为：String apiKey = "sk-xxx";
                      String apiKey = System.getenv("DASHSCOPE_API_KEY");
                      String apiUrl = "https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization";
                      String voiceToDelete = "yourVoice"; // 要删除的音色（替换为真实值）

                      // 构造 JSON 请求体（字符串拼接，兼容 Java 8）
                      String jsonPayload =
                              "{"
                                      + "\"model\": \"qwen-voice-enrollment\"," // 不要修改该值
                                      + "\"input\": {"
                                      +     "\"action\": \"delete\","
                                      +     "\"voice\": \"" + voiceToDelete + "\""
                                      + "}"
                                      + "}";

                      try {
                          // 建立 POST 连接
                          HttpURLConnection con = (HttpURLConnection) new URL(apiUrl).openConnection();
                          con.setRequestMethod("POST");
                          con.setRequestProperty("Authorization", "Bearer " + apiKey);
                          con.setRequestProperty("Content-Type", "application/json");
                          con.setDoOutput(true);

                          // 发送请求体
                          try (OutputStream os = con.getOutputStream()) {
                              os.write(jsonPayload.getBytes("UTF-8"));
                          }

                          int status = con.getResponseCode();
                          BufferedReader br = new BufferedReader(new InputStreamReader(
                                  status >= 200 && status < 300 ? con.getInputStream() : con.getErrorStream(), "UTF-8"));

                          StringBuilder response = new StringBuilder();
                          String line;
                          while ((line = br.readLine()) != null) {
                              response.append(line);
                          }
                          br.close();

                          System.out.println("HTTP 状态码: " + status);
                          System.out.println("返回 JSON: " + response.toString());

                          if (status == 200) {
                              Gson gson = new Gson();
                              JsonObject jsonObj = gson.fromJson(response.toString(), JsonObject.class);
                              String requestId = jsonObj.get("request_id").getAsString();

                              System.out.println("删除成功");
                              System.out.println("Request ID: " + requestId);
                          }

                      } catch (Exception e) {
                          e.printStackTrace();
                      }
                  }
              }
              ```
            </CodeGroup>
          </Tab>

          <Tab title="qwen-voice-enrollment（预建翻译音色）">
            ```bash
            curl -X POST 'https://maas.qianwenaiapi.com/api/v1/services/audio/tts/customization' \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H 'Content-Type: application/json' \
              -d '{
                "model": "qwen-voice-enrollment",
                "input": {"action": "delete", "voice": "VOICE_ID"}
              }'
            ```
          </Tab>
        </Tabs>
      </td>
    </tr>
  </tbody>
</table>

<table bordertype="no-border" style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "50%" }} />

    <col style={{ width: "50%" }} />
  </colgroup>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        ### 返回体 <span id="h3-dl-rs" />

        <strong>request\_id</strong> `string`

        **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice：**

        本次调用的唯一标识符。

        **Qwen-Omni、Qwen-Omni-Realtime：**

        Request ID。

        <strong>output</strong> `object`

        **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice：**

        模型返回的数据，为空对象。

        <strong>usage</strong> `object`

        **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice：**

        本次请求用量信息。

        **Qwen-Omni、Qwen-Omni-Realtime：**

        用量信息。

        <Accordion title="属性">
          <strong>count</strong> `integer`

          **Qwen-Audio-TTS、Qwen-Audio-Realtime、CosyVoice：**

          固定为1。

          **Qwen-Omni、Qwen-Omni-Realtime：**

          本次请求实际计入费用的“创建音色”次数，本次请求的费用为count × 0.01<span>元</span>。

          删除音色不计费，因此`count`恒为0。
        </Accordion>
      </td>

      <td style={{ verticalAlign: "top" }}>
        ### 响应示例

        <Tabs>
          <Tab title="voice-enrollment（语音合成示例）">
            <CodeGroup>
              ```json 删除音色
              {
                  "output": {},
                  "usage": {
                      "count": 1
                  },
                  "request_id": "xxxx-xxxx-xxxx"
              }
              ```
            </CodeGroup>
          </Tab>

          <Tab title="voice-enrollment（实时对话示例）">
            <CodeGroup>
              ```json 删除音色
              {
                  "output": {},
                  "usage": {
                      "count": 1
                  },
                  "request_id": "xxxx-xxxx-xxxx"
              }
              ```
            </CodeGroup>
          </Tab>

          <Tab title="qwen-voice-enrollment（全模态示例）">
            ```json
            {
                "usage": {
                    "count": 0
                },
                "request_id": "yourRequestId"
            }
            ```
          </Tab>
        </Tabs>
      </td>
    </tr>
  </tbody>
</table>

## 音色状态说明 <span id="h2-status" />

以下状态对应 Qwen-Audio-TTS、Qwen-Audio-Realtime 和 CosyVoice 的 `voice-enrollment` 接口。

音色创建后会经过审核流程。以下状态适用于 Qwen-Audio-TTS、Qwen-Audio-Realtime 和 CosyVoice。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "75%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}><strong>状态</strong></th>
      <th style={{ verticalAlign: "top" }}><strong>说明</strong></th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        DEPLOYING
      </td>

      <td style={{ verticalAlign: "top" }}>
        审核中/处理中。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        OK
      </td>

      <td style={{ verticalAlign: "top" }}>
        审核通过，可正常使用。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        UNDEPLOYED
      </td>

      <td style={{ verticalAlign: "top" }}>
        审核未通过，不可使用。
      </td>
    </tr>
  </tbody>
</table>

## 错误信息 <span id="72adf7921b3zg" />

如遇报错问题，请参见[错误码](/api-reference/preparation/error-messages)进行排查。

## 在模型调用中使用音色

- [Qwen-Audio-Realtime 音色配置](/api-reference/qwen-audio-realtime/voice-cloning-api#在实时对话中使用音色)。
- [Qwen-Omni、Qwen-Omni-Realtime 复刻流程与完整示例](/developer-guides/speech/omni-voice-cloning#bb60d81324wsu)。
- [Qwen-LiveTranslate-Realtime 音色配置](/api-reference/speech-translation/livetranslate-realtime/voice-cloning-api#livetranslate-voice-configuration)。

Qwen-Audio-TTS、Qwen-Audio-Realtime 和 CosyVoice 的 SDK 定义另见 [Java SDK](/api-reference/speech-synthesis/voice-cloning/java-sdk) 和 [Python SDK](/api-reference/speech-synthesis/voice-cloning/python-sdk)。
