> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 非实时语音合成

> 通过 HTTP 将完整文本转换为语音，了解模型特性、快速调用方法和合成效果优化方式。

<a id="a5e9de808eli8" />

## 功能介绍

非实时语音合成通过 HTTP 一次提交完整文本，支持非流式和 SSE 流式输出。非流式在合成完成后返回完整音频，流式逐段返回音频数据。

- **多语言与方言**：根据目标语言选择模型和音色，也可通过指令指定方言。参见[方言](/developer-guides/speech/tts#方言)。
- **表现力控制**：通过自然语言指令调整语速、情感等表达，或在文本中插入情感与富语言标签。参见[指令控制](/developer-guides/speech/tts#指令控制)和[情感与富语言标签](/developer-guides/speech/tts#情感与富语言标签)。
- **自定义音色**：通过[音色复刻](/developer-guides/speech/voice-cloning)从音频样本创建音色，或通过[音色设计](/developer-guides/speech/voice-design)使用文字描述创建音色。
- **精细控制与公式朗读**：使用 [SSML 与 LaTeX](/developer-guides/speech/ssml)控制停顿、发音等效果，或将公式转换为语音。
- **Markdown 过滤**：将包含表格等结构的 Markdown 文本转换成适合朗读的内容。参见[Markdown 过滤](/developer-guides/speech/tts#tts_markdown_filter)。

<Note>
  * 各模型及音色支持的能力有所不同，使用前请核对对应功能的支持范围。
  * 需要分批输入文本时，请使用[实时语音合成](/developer-guides/speech/realtime-streaming)。
</Note>

<a id="e79cb56cfdbbp" />

## 开始使用

<a id="nrt00_prereq_h2" />

- [获取 API Key](/api-reference/preparation/api-key)并[配置到环境变量](/api-reference/preparation/export-api-key-env) `DASHSCOPE_API_KEY`。
- 安装示例依赖：

```bash
pip install requests
```

<Tabs>
  <Tab title="Qwen-Audio-TTS（推荐）">
    以下使用 `qwen-audio-3.1-tts-flash` 和系统音色 `longanhuan_v3.1`，演示非流式和流式输出。

    <Tabs>
      <Tab title="非流式输出">
        ```python height="400" expandable
        import os
        import requests

        response = requests.post(
          'https://maas.qianwenaiapi.com/api/v1/services/audio/tts/SpeechSynthesizer',
          headers={"Authorization": f"Bearer {os.environ['DASHSCOPE_API_KEY']}"},
          json={
            "model": "qwen-audio-3.1-tts-flash",
            "input": {
              "text": "你好，欢迎使用千问AI平台。",
              "voice": "longanhuan_v3.1",
              "format": "wav",
              "sample_rate": 24000
            }
          },
          timeout=60,
        )
        response.raise_for_status()
        audio_url = response.json()["output"]["audio"]["url"]
        audio_response = requests.get(audio_url, timeout=60)
        audio_response.raise_for_status()
        with open("output.wav", "wb") as f:
          f.write(audio_response.content)
        ```

        运行后，音频保存在当前目录的 `output.wav` 文件中。
      </Tab>

      <Tab title="流式输出">
        以下示例逐行打印 SSE 返回事件。事件中的 `output.audio.data` 为 Base64 编码的音频片段。

        ```python height="400" expandable
        import os
        import requests

        response = requests.post(
          'https://maas.qianwenaiapi.com/api/v1/services/audio/tts/SpeechSynthesizer',
          headers={"Authorization": f"Bearer {os.environ['DASHSCOPE_API_KEY']}", "X-DashScope-SSE": "enable"},
          json={
            "model": "qwen-audio-3.1-tts-flash",
            "input": {
              "text": "你好，欢迎使用千问AI平台。",
              "voice": "longanhuan_v3.1",
              "format": "wav",
              "sample_rate": 24000
            }
          },
          stream=True,
          timeout=60,
        )
        response.raise_for_status()
        for line in response.iter_lines():
          print(line.decode("utf-8"))
        response.close()
        ```
      </Tab>
    </Tabs>
  </Tab>

  <Tab title="CosyVoice">
    以下使用 `cosyvoice-v3-flash` 和系统音色 `longanyang`，演示非流式和流式输出。

    <Tabs>
      <Tab title="非流式输出">
        ```python height="400" expandable
        import os
        import requests

        response = requests.post(
          'https://maas.qianwenaiapi.com/api/v1/services/audio/tts/SpeechSynthesizer',
          headers={"Authorization": f"Bearer {os.environ['DASHSCOPE_API_KEY']}"},
          json={
            "model": "cosyvoice-v3-flash",
            "input": {
              "text": "你好，欢迎使用千问AI平台。",
              "voice": "longanyang",
              "format": "wav",
              "sample_rate": 24000
            }
          },
          timeout=60,
        )
        response.raise_for_status()
        audio_url = response.json()["output"]["audio"]["url"]
        audio_response = requests.get(audio_url, timeout=60)
        audio_response.raise_for_status()
        with open("output.wav", "wb") as f:
          f.write(audio_response.content)
        ```

        运行后，音频保存在当前目录的 `output.wav` 文件中。
      </Tab>

      <Tab title="流式输出">
        以下示例逐行打印 SSE 返回事件。事件中的 `output.audio.data` 为 Base64 编码的音频片段。

        ```python height="400" expandable
        import os
        import requests

        response = requests.post(
          'https://maas.qianwenaiapi.com/api/v1/services/audio/tts/SpeechSynthesizer',
          headers={"Authorization": f"Bearer {os.environ['DASHSCOPE_API_KEY']}", "X-DashScope-SSE": "enable"},
          json={
            "model": "cosyvoice-v3-flash",
            "input": {
              "text": "你好，欢迎使用千问AI平台。",
              "voice": "longanyang",
              "format": "wav",
              "sample_rate": 24000
            }
          },
          stream=True,
          timeout=60,
        )
        response.raise_for_status()
        for line in response.iter_lines():
          print(line.decode("utf-8"))
        response.close()
        ```
      </Tab>
    </Tabs>
  </Tab>

  <Tab title="MiniMax">
    <Tabs>
      <Tab title="非流式输出">
        ```bash height="400" expandable
        curl -X POST "https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation" \
        -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
        -H "Content-Type: application/json" \
        -d '{
          "model": "MiniMax/speech-2.8-hd",
          "input": {
            "text": "今天天气真不错，适合出去走走。",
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
            }
          }
        }'
        ```
      </Tab>

      <Tab title="流式输出">
        ```bash height="400" expandable
        curl -X POST "https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation" \
        -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
        -H "Content-Type: application/json" \
        -H "X-DashScope-SSE: enable" \
        -d '{
          "model": "MiniMax/speech-2.8-hd",
          "input": {
            "text": "今天天气真不错，适合出去走走。",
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
            }
          }
        }'
        ```
      </Tab>
    </Tabs>
  </Tab>
</Tabs>

<a id="12884a10929p9" />

## 合成效果优化

### 语言与发音

数字、缩写或符号的读法不符合预期时，可通过 `language_hints` 指定合成目标语言。参数配置请参见 [Qwen-Audio-TTS API](/api-reference/speech-synthesis/qwen-audio-tts/http-api) 或 [CosyVoice API](/api-reference/speech-synthesis/cosyvoice-nrt/http-api)。使用 Qwen-Audio-TTS 时，还可通过 `hot_fix` 指定词语的发音，或在合成前替换词语。

需要控制停顿、数字读法或字词发音时，可使用 SSML。Qwen-Audio-TTS 和 CosyVoice 的适用模型、音色、接口与标签用法，请参见 [SSML 与 LaTeX](/developer-guides/speech/ssml)。

### Markdown 过滤 <span id="tts_markdown_filter" />

合成包含表格、链接等 Markdown 格式的内容时，可将 `enable_markdown_filter` 设为 `true`，让服务先将 Markdown 转换成适合朗读的文本。Qwen-Audio-TTS 和 CosyVoice 支持此功能，cosyvoice-v2 除外。配置方法参见 [Qwen-Audio-TTS API](/api-reference/speech-synthesis/qwen-audio-tts/http-api) 和 [CosyVoice API](/api-reference/speech-synthesis/cosyvoice-nrt/http-api)。

<a id="nrt_instruct_h3" />

### 指令控制

在请求的 `input` 中增加 `instruction`，用自然语言说明要合成的语种，描述语速、情感或说话方式，控制合成语音的表现。

<Note>
  如需创建具有特定性别、年龄或音色特质的新音色，或参考声音描述的编写建议与示例，请参见[音色设计](/developer-guides/speech/voice-design)。
</Note>

<Tabs>
  <Tab title="Qwen-Audio-TTS">
    `qwen-audio-3.1-tts-plus`、`qwen-audio-3.1-tts-flash`、`qwen-audio-3.0-tts-plus`、`qwen-audio-3.0-tts-flash` 的系统音色、复刻音色和设计音色均支持在合成请求中通过 `instruction` 设置自然语言指令。

    建议在 `instruction` 中说明合成语种和所需效果，以提升合成质量。指令中指定的语种须与待合成文本的语种一致。例如，合成荷兰语文本时，可设置：

    ```json
    {"instruction": "请用荷兰话说，每个字都慢慢说"}
    ```
  </Tab>

  <Tab title="CosyVoice">
    <Note>
      CosyVoice 的 `instruction` 长度不能超过 100 个字符。计数时，汉字（包括简体、繁体汉字、日文汉字和韩文汉字）按 2 个字符计算，其他字符（包括标点符号、字母、数字、假名和谚文）按 1 个字符计算。
    </Note>

| **模型**                                       | **可使用的音色**       | **指令要求**                                                                            | **指令文本语言**                                                     |
| -------------------------------------------- | ---------------- | ----------------------------------------------------------------------------------- | -------------------------------------------------------------- |
| `cosyvoice-v3.5-plus`、`cosyvoice-v3.5-flash` | 复刻音色、设计音色（无系统音色） | 自然语言指令。                                                                             | 中文、英文、法语、德语、日语、韩语、俄语、葡萄牙语、泰语、印尼语、越南语。                          |
| `cosyvoice-v3-plus`                          | 系统音色             | 按[音色列表](/developer-guides/speech/voice-list/cosyvoice)中的固定格式和内容填写。复刻音色、设计音色不支持指令控制。 | 按[音色列表](/developer-guides/speech/voice-list/cosyvoice)指定的语言填写。 |
| `cosyvoice-v3-flash`                         | 系统音色             | 按[音色列表](/developer-guides/speech/voice-list/cosyvoice)中的固定格式和内容填写。                  | 中文。                                                            |
| `cosyvoice-v3-flash`                         | 复刻音色、设计音色        | 自然语言指令。                                                                             | 中文、英文、法语、德语、日语、韩语、俄语。                                          |
  </Tab>
</Tabs>

MiniMax 通过 `input.voice_setting.speed`、`pitch` 和 `emotion` 设置语速、音调和情感，具体取值请参见 [API 参考](/api-reference/speech-synthesis/minimax-tts)。

<a id="8a7604d333kut" />

### 方言

通过方言功能，可将文本合成为河南话、四川话等中文方言语音。方言的选择方式取决于模型和音色类型。

<Tabs>
  <Tab title="Qwen-Audio-TTS">
    - **系统音色**：从 [Qwen-Audio-TTS 音色列表](/developer-guides/speech/voice-list/qwen-audio-tts)中选择支持目标方言的音色。直接支持该方言的音色无需额外设置；支持方言指令的音色使用 `instruction` 指定。

      <Note>
        使用 qwen-audio-3.1-tts-flash 的多语种与方言音色时，也可通过 `language_hints` 指定方言，参见[多语种与方言音色的设置方法](/developer-guides/speech/voice-list/qwen-audio-tts#qwen-tts31-language-hints)。
      </Note>

    - **复刻音色**：通过 `instruction` 指定方言，例如 `请用河南话表达。`。

    - **设计音色**：暂不支持方言。

    对于支持方言指令的音色，在请求的 `input` 中设置 `instruction="请讲上海话。"`，可将中文文本合成为上海话。
  </Tab>

  <Tab title="CosyVoice">
    - **系统音色**：选择直接支持目标方言的音色，例如 `longshange_v3`；或选择支持方言指令的音色，例如 `longanhuan_v3`，按[音色列表](/developer-guides/speech/voice-list/cosyvoice)的格式填写指令。
    - **复刻音色**：使用支持指令控制的模型，通过 `instruction` 指定方言。
    - **设计音色**：暂不支持方言。

    <Note>
      `cosyvoice-v3-plus` 的复刻音色不支持通过指令指定方言。
    </Note>

    使用 CosyVoice 的开始使用示例时，将 `input` 替换为以下内容，可使用 `longanhuan_v3` 输出河南话：

    ```json
    {
      "text": "叫你去买盐，你买回来一袋面，这不是弄啥嘞吗！",
      "voice": "longanhuan_v3",
      "format": "wav",
      "sample_rate": 24000,
      "instruction": "请用河南话表达。"
    }
    ```
  </Tab>
</Tabs>

Qwen3-TTS 使用支持目标方言的系统音色，参见 [Qwen3-TTS 音色列表](/developer-guides/speech/voice-list/qwen-tts#qwen3-tts非实时语音合成音色列表)。

<a id="nrt_emtag_h3" />

### 情感与富语言标签

<Note>
  适用于 `qwen-audio-3.1-tts-plus`、`qwen-audio-3.1-tts-flash`、`qwen-audio-3.0-tts-plus` 和 `qwen-audio-3.0-tts-flash`。
</Note>

情感与富语言标签可控制语音的情感和风格，并在指定位置加入笑声、叹息等拟声效果。将标签直接写入待合成文本 `text`，无需额外参数。

#### 使用示例

以下文本先使用兴奋语气，在指定位置插入笑声后继续合成正文：

```text
[excited]今天的天气真不错！[laughing]我们一起出去玩吧！
```

以下文本在第二句切换为兴奋语气：

```text
[serious]请注意安全事项。[excited]好了，现在让我们开始吧！
```

#### 支持标签

<Tabs>
  <Tab title="控制类标签">
    控制类标签设置后续文本的情感或风格，直到出现下一个控制类标签；长句被自动切分时，作用范围以切分后的文本为界。

| **标签**                     | **说明**  |
| -------------------------- | ------- |
| `[sad]`                    | 悲伤      |
| `[amazed]`                 | 惊叹      |
| `[deep and loud shouting]` | 深沉大声呐喊  |
| `[trembling]`              | 颤抖      |
| `[angry]`                  | 愤怒      |
| `[excited]`                | 兴奋      |
| `[sarcastic]`              | 讽刺      |
| `[curious]`                | 好奇      |
| `[like dracula]`           | 吸血鬼语气   |
| `[bored]`                  | 无聊      |
| `[tired]`                  | 疲倦      |
| `[scornful]`               | 轻蔑      |
| `[shouting]`               | 大喊      |
| `[asmr]`                   | ASMR 轻声 |
| `[panicked]`               | 惊慌      |
| `[mischievously]`          | 调皮      |
| `[empathetic]`             | 共情      |
| `[whispers]`               | 低声耳语    |
| `[reluctantly]`            | 不情愿     |
| `[crying]`                 | 哭泣      |
| `[serious]`                | 严肃      |
| `[very slowly]`            | 非常缓慢    |
| `[very fast]`              | 非常快速    |
  </Tab>

  <Tab title="富语言类标签">
    富语言类标签在当前位置插入拟声效果，不改变前后文本的情感风格。

| **标签**            | **说明** |
| ----------------- | ------ |
| `[gasp]`          | 倒吸气    |
| `[sighing]`       | 叹息     |
| `[clears throat]` | 清嗓     |
| `[giggles]`       | 咯咯笑    |
| `[laughing]`      | 大笑     |
| `[cough]`         | 咳嗽     |
| `[snorts]`        | 哼声、嗤笑  |
  </Tab>
</Tabs>

<a id="nrt_production_h2" />

## 应用于生产环境

音频下载与保存、格式与播放器适配、并发管理和问题排查，请参见[语音合成最佳实践](/developer-guides/speech/tts-high-concurrency-best-practices)。请求频率和并发数应遵循对应模型的[限流](/developer-guides/administration/rate-limits)。

<a id="4a43cc1bb7kxg" />

## 支持模型

- **Qwen-Audio-TTS**：`qwen-audio-3.1-tts-plus`、`qwen-audio-3.1-tts-flash`、`qwen-audio-3.0-tts-plus`、`qwen-audio-3.0-tts-flash`
- **CosyVoice**：`cosyvoice-v3.5-plus`、`cosyvoice-v3.5-flash`、`cosyvoice-v3-plus`、`cosyvoice-v3-flash`、`cosyvoice-v2`
- **Qwen3-TTS**：`qwen3-tts-flash`
- **MiniMax**：`MiniMax/speech-2.8-hd`、`MiniMax/speech-02-hd`、`MiniMax/speech-2.8-turbo`、`MiniMax/speech-02-turbo`

<a id="bac280ddf5a1u" />

系统音色与试听分别参见 [Qwen-Audio-TTS](/developer-guides/speech/voice-list/qwen-audio-tts)、[CosyVoice](/developer-guides/speech/voice-list/cosyvoice)和 [Qwen3-TTS](/developer-guides/speech/voice-list/qwen-tts#qwen3-tts非实时语音合成音色列表) 音色列表。使用复刻或设计音色时，合成模型须与创建音色时指定的目标模型一致。

<a id="bb4dbbdb74em4" />

## API 参考

- [Qwen-Audio-TTS HTTP API](/api-reference/speech-synthesis/qwen-audio-tts/http-api)
- [CosyVoice HTTP API](/api-reference/speech-synthesis/cosyvoice-nrt/http-api)
- [Qwen3-TTS API](/api-reference/speech-synthesis/qwen-tts)
- [MiniMax 同步语音合成 API](/api-reference/speech-synthesis/minimax-tts)
