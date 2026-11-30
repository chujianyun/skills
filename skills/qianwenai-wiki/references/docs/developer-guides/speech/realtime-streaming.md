> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 实时语音合成

> 了解实时语音合成的模型特性、流式调用方法和合成效果优化方式。

<a id="a5e9de808eli8" />

## 功能介绍

实时语音合成支持分段输入文本、逐段返回音频，适合将大模型生成的文本实时转换为语音。

- **多语言与方言**：根据目标语言选择模型和音色，也可通过指令指定方言。参见[方言](/developer-guides/speech/realtime-streaming#方言)。
- **表现力控制**：通过自然语言指令调整语速、情感等表达，或在文本中插入情感与富语言标签。参见[指令控制](/developer-guides/speech/realtime-streaming#指令控制)和[情感与富语言标签](/developer-guides/speech/realtime-streaming#情感与富语言标签)。
- **自定义音色**：通过[音色复刻](/developer-guides/speech/voice-cloning)从音频样本创建音色，或通过[音色设计](/developer-guides/speech/voice-design)使用文字描述创建音色。
- **精细控制与公式朗读**：使用 [SSML 与 LaTeX](/developer-guides/speech/ssml)控制停顿、发音等效果，或将公式转换为语音。
- **Markdown 过滤**：将包含表格等结构的 Markdown 文本转换成适合朗读的内容。参见[Markdown 过滤](/developer-guides/speech/realtime-streaming#tts_markdown_filter)。
- **音频控制**：可调节语速、语调、音量和码率，输出 PCM、WAV、MP3、Opus 等主流音频格式，最高支持 48 kHz 采样率。具体取值与支持范围以对应 API 参数说明为准。

<Note>
  各模型及音色支持的能力有所不同，使用前请核对对应功能的支持范围。

  需要通过 HTTP 一次提交完整文本时，请参见[非实时语音合成](/developer-guides/speech/tts)。
</Note>

<a id="db13aea91dlej" />

## 开始使用

<a id="nrt00_prereq_h2" />

- [获取 API Key](/api-reference/preparation/api-key)并[配置到环境变量](/api-reference/preparation/export-api-key-env) `DASHSCOPE_API_KEY`。
- 示例使用接入地址 `wss://maas.qianwenaiapi.com/api-ws/v1/inference`。
- [安装 DashScope SDK](/api-reference/preparation/install-sdk)，选择 Python 或 Java 示例。

<Tabs>
  <Tab title="Qwen-Audio-TTS（推荐）">
    以下使用 `qwen-audio-3.1-tts-flash` 和系统音色 `longanhuan_v3.1`，分段发送文本并将返回音频保存为 `output.mp3`。

    <CodeGroup dropdown>
      ```python title="Python" expandable
      import os
      import dashscope

      # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：api_key="sk-xxx"
      client = dashscope.Client(
          api_key=os.environ["DASHSCOPE_API_KEY"],
          base_url="https://maas.qianwenaiapi.com/api/v1",
      )

      with open("output.mp3", "wb") as audio:
        # 分段发送文本，逐段接收音频
        with client.audio.tts.connect(
            model="qwen-audio-3.1-tts-flash",
            voice="longanhuan_v3.1",
            format="mp3",
            sample_rate=24000,
        ) as session:
          for text in ["你好，欢迎使用千问AI平台。", "文本可以分段发送，音频会逐段返回。"]:
            session.send_text(text)
          session.flush()  # 触发已缓冲文本的合成（不结束输入）
          session.stop()   # 结束输入，等待剩余音频返回
          for chunk in session.audio_chunks():
            audio.write(chunk)
      ```

      ```java title="Java" expandable height="500"
      import com.alibaba.dashscope.audio.tts.SpeechSynthesisResult;
      import com.alibaba.dashscope.audio.ttsv2.SpeechSynthesisAudioFormat;
      import com.alibaba.dashscope.audio.ttsv2.SpeechSynthesisParam;
      import com.alibaba.dashscope.audio.ttsv2.SpeechSynthesizer;
      import com.alibaba.dashscope.common.ResultCallback;
      import com.alibaba.dashscope.utils.Constants;
      import java.io.FileOutputStream;
      import java.nio.ByteBuffer;

      public class Main {
          public static void main(String[] args) throws Exception {
              Constants.baseWebsocketApiUrl = "wss://maas.qianwenaiapi.com/api-ws/v1/inference";
              try (FileOutputStream audio = new FileOutputStream("output.mp3")) {
                  SpeechSynthesisParam param = SpeechSynthesisParam.builder()
                      .apiKey(System.getenv("DASHSCOPE_API_KEY"))
                      .model("qwen-audio-3.1-tts-flash")
                      .voice("longanhuan_v3.1")
                      .format(SpeechSynthesisAudioFormat.MP3_24000HZ_MONO_256KBPS)
                      .build();
                  ResultCallback<SpeechSynthesisResult> callback = new ResultCallback<>() {
                      @Override
                      public void onEvent(SpeechSynthesisResult result) {
                          ByteBuffer buffer = result.getAudioFrame();
                          if (buffer != null) {
                              byte[] bytes = new byte[buffer.remaining()];
                              buffer.get(bytes);
                              try { audio.write(bytes); }
                              catch (Exception e) { throw new RuntimeException(e); }
                          }
                      }
                      @Override
                      public void onComplete() {}
                      public void onError(Exception e) { e.printStackTrace(); }
                  };
                  SpeechSynthesizer synthesizer = new SpeechSynthesizer(param, callback);
                  try {
                      for (String text : new String[]{"你好，欢迎使用千问AI平台。", "文本可以分段发送，音频会逐段返回。"}) {
                          synthesizer.streamingCall(text);
                      }
                      synthesizer.streamingComplete(60000);
                  } finally {
                      synthesizer.getDuplexApi().close(1000, "done");
                  }
              }
          }
      }
      ```
    </CodeGroup>
  </Tab>

  <Tab title="CosyVoice">
    以下使用 `cosyvoice-v3-flash` 和系统音色 `longanyang`，分段发送文本并将返回音频保存为 `output.mp3`。

    <CodeGroup dropdown>
      ```python title="Python" expandable
      import os
      import dashscope

      # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：api_key="sk-xxx"
      client = dashscope.Client(
          api_key=os.environ["DASHSCOPE_API_KEY"],
          base_url="https://maas.qianwenaiapi.com/api/v1",
      )

      with open("output.mp3", "wb") as audio:
        # 分段发送文本，逐段接收音频
        with client.audio.tts.connect(
            model="cosyvoice-v3-flash",
            voice="longanyang",
            format="mp3",
            sample_rate=24000,
        ) as session:
          for text in ["你好，欢迎使用千问AI平台。", "文本可以分段发送，音频会逐段返回。"]:
            session.send_text(text)
          session.flush()  # 触发已缓冲文本的合成（不结束输入）
          session.stop()   # 结束输入，等待剩余音频返回
          for chunk in session.audio_chunks():
            audio.write(chunk)
      ```

      ```java title="Java" expandable height="500"
      import com.alibaba.dashscope.audio.tts.SpeechSynthesisResult;
      import com.alibaba.dashscope.audio.ttsv2.SpeechSynthesisAudioFormat;
      import com.alibaba.dashscope.audio.ttsv2.SpeechSynthesisParam;
      import com.alibaba.dashscope.audio.ttsv2.SpeechSynthesizer;
      import com.alibaba.dashscope.common.ResultCallback;
      import com.alibaba.dashscope.utils.Constants;
      import java.io.FileOutputStream;
      import java.nio.ByteBuffer;

      public class Main {
          public static void main(String[] args) throws Exception {
              Constants.baseWebsocketApiUrl = "wss://maas.qianwenaiapi.com/api-ws/v1/inference";
              try (FileOutputStream audio = new FileOutputStream("output.mp3")) {
                  SpeechSynthesisParam param = SpeechSynthesisParam.builder()
                      .apiKey(System.getenv("DASHSCOPE_API_KEY"))
                      .model("cosyvoice-v3-flash")
                      .voice("longanyang")
                      .format(SpeechSynthesisAudioFormat.MP3_24000HZ_MONO_256KBPS)
                      .build();
                  ResultCallback<SpeechSynthesisResult> callback = new ResultCallback<>() {
                      @Override
                      public void onEvent(SpeechSynthesisResult result) {
                          ByteBuffer buffer = result.getAudioFrame();
                          if (buffer != null) {
                              byte[] bytes = new byte[buffer.remaining()];
                              buffer.get(bytes);
                              try { audio.write(bytes); }
                              catch (Exception e) { throw new RuntimeException(e); }
                          }
                      }
                      @Override
                      public void onComplete() {}
                      public void onError(Exception e) { e.printStackTrace(); }
                  };
                  SpeechSynthesizer synthesizer = new SpeechSynthesizer(param, callback);
                  try {
                      for (String text : new String[]{"你好，欢迎使用千问AI平台。", "文本可以分段发送，音频会逐段返回。"}) {
                          synthesizer.streamingCall(text);
                      }
                      synthesizer.streamingComplete(60000);
                  } finally {
                      synthesizer.getDuplexApi().close(1000, "done");
                  }
              }
          }
      }
      ```
    </CodeGroup>
  </Tab>
</Tabs>

<a id="rt_advanced_h2" />

<a id="title-as9-d89-fco" />

## 合成效果优化

### 语言与发音

根据需要控制的内容，选择对应方式：

| **需求**           | **使用方式**                                                    |
| ---------------- | ----------------------------------------------------------- |
| 指定合成语音的目标语言      | 使用 `language_hints` 指定整体合成语言，帮助模型按目标语言朗读数字、缩写和符号，改善小语种合成效果。 |
| 修正特定词语的发音或替换文本   | Qwen-Audio-TTS 支持通过 `hot_fix` 为指定词语标注拼音，或在合成前替换词语。          |
| 精细控制停顿、数字读法或字词发音 | 使用 SSML 标签标记需要控制的文本，按标签设置停顿、读法和发音等效果。                       |
| 朗读数学公式           | 使用 CosyVoice 的 LaTeX 公式朗读功能，将支持的数学公式转换为中文语音。                |

参数适用模型和配置方法请参见 [Qwen-Audio-TTS API](/api-reference/speech-synthesis/qwen-audio-tts/client-events)或 [CosyVoice API](/api-reference/speech-synthesis/cosyvoice/client-events)；SSML 与 LaTeX 的适用模型、音色、接口及用法请参见 [SSML 与 LaTeX](/developer-guides/speech/ssml)。

<Note>
  使用 SSML 时，需要一次提交完整的 SSML 文本，再逐段接收音频，不支持分段输入。
</Note>

### Markdown 过滤 <span id="tts_markdown_filter" />

合成包含表格、链接等 Markdown 格式的内容时，可将 `enable_markdown_filter` 设为 `true`，让服务先将 Markdown 转换成适合朗读的文本。Qwen-Audio-TTS 和 CosyVoice 支持此功能，cosyvoice-v2 除外。配置方法参见 [Qwen-Audio-TTS API](/api-reference/speech-synthesis/qwen-audio-tts/client-events) 和 [CosyVoice API](/api-reference/speech-synthesis/cosyvoice/client-events)。

<a id="12884a10929p9" />

### 指令控制

通过 `instruction` 参数，用自然语言说明要合成的语种，描述语速、情感或说话方式，控制合成语音的表现。

<Note>
  如需创建具有特定性别、年龄或音色特质的新音色，或参考声音描述的编写建议与示例，请参见[音色设计](/developer-guides/speech/voice-design)。
</Note>

<Tabs>
  <Tab title="Qwen-Audio-TTS">
    `qwen-audio-3.1-tts-plus`、`qwen-audio-3.1-tts-flash`、`qwen-audio-3.0-tts-plus`、`qwen-audio-3.0-tts-flash` 的系统音色、复刻音色和设计音色均支持在合成请求中通过 `instruction` 设置自然语言指令。

    建议在 `instruction` 中说明合成语种和所需效果，以提升合成质量。指令中指定的语种须与待合成文本的语种一致。例如，合成荷兰语文本时，可设置：

    ```text
    请用荷兰话说，每个字都慢慢说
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

<a id="tts_rt_dialect_h3" />

### 方言

通过方言功能，可将文本合成为河南话、四川话等中文方言语音。方言的选择方式取决于模型和音色类型。

<Tabs>
  <Tab title="Qwen-Audio-TTS">
    - **系统音色**：从 [Qwen-Audio-TTS 音色列表](/developer-guides/speech/voice-list/qwen-audio-tts)中选择支持目标方言的音色。直接支持该方言的音色无需额外设置；支持方言指令的音色使用 `instruction` 指定。

      <Note>
        使用 qwen-audio-3.1-tts-flash 的多语种与方言音色时，也可通过 `language_hints` 指定方言，参见[多语种与方言音色的设置方法](/developer-guides/speech/voice-list/qwen-audio-tts#qwen-tts31-language-hints)。
      </Note>

    - **复刻音色**：通过 `instruction` 指定方言，例如 `请用河南话表达。`。

    对于支持方言指令的音色，在初始化 `SpeechSynthesizer` 时传入 `instruction="请讲上海话。"`，可将中文文本合成为上海话。
  </Tab>

  <Tab title="CosyVoice">
    - **系统音色**：选择直接支持目标方言的音色，例如 `longshange_v3`；或选择支持方言指令的音色，例如 `longanhuan_v3`，按[音色列表](/developer-guides/speech/voice-list/cosyvoice)的格式填写指令。
    - **复刻音色**：使用支持指令控制的模型，通过 `instruction` 指定方言。
    - **设计音色**：暂不支持方言。

    使用 CosyVoice 的 Python 开始使用示例时，将初始化与文本发送部分替换为以下内容，可使用 `longanhuan_v3` 输出河南话：

    ```python
    with client.audio.tts.connect(
        model="cosyvoice-v3-flash",
        voice="longanhuan_v3",
        parameters={"instruction": "请用河南话表达。"},  # 指令控制
        format="mp3",
        sample_rate=24000,
    ) as session:
      session.send_text("叫你去买盐，你买回来一袋面，这不是弄啥嘞吗！")
      session.flush()
    ```
  </Tab>
</Tabs>

使用 Qwen3-TTS 时，请从 [Qwen3-TTS 音色列表](/developer-guides/speech/voice-list/qwen-tts#qwen3-tts实时语音合成音色列表)中选择支持目标方言的音色。

<a id="rt_emtag_h3" />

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

<a id="rt_production_h2" />

## 应用于生产环境

文本发送、音频播放、连接复用、并发管理和性能排查，请参见[语音合成最佳实践](/developer-guides/speech/tts-high-concurrency-best-practices)。请求频率和并发数应遵循对应模型的[限流](/developer-guides/administration/rate-limits)。

<a id="ug_ws_reuse_h3" />

<a id="websocket-连接复用" />

<a id="连接复用-websocket" />

<a id="rt_ratelimit_h3" />

<a id="模型限流" />

<a id="ug_hc_h3" />

<a id="高并发最佳实践" />

<a id="rt_cancel_h3" />

### 取消任务

使用 Qwen-Audio-TTS 或 CosyVoice 模型时，如需中断当前轮次合成，可发送取消指令。服务端会结束当前任务并返回 `task-finished`。

| **调用方式**       | **版本要求**      | **使用方法**                                                      |
| -------------- | ------------- | ------------------------------------------------------------- |
| Python SDK     | 2.0.1 及以上版本   | 调用会话对象的 `session.cancel()`（`client.audio.tts.connect` 返回的会话）。 |
| Java SDK       | 2.22.26 及以上版本 | 调用 `SpeechSynthesizer.streamingCancel()`。                     |
| WebSocket 原始协议 | 无需 SDK        | 发送 `finish-task` 事件，并在 `input` 中设置 `directive=cancel`。        |

<a id="4a43cc1bb7kxg" />

## 支持模型

- **Qwen-Audio-TTS**：qwen-audio-3.1-tts-plus、qwen-audio-3.1-tts-flash、qwen-audio-3.0-tts-plus、qwen-audio-3.0-tts-flash
- **CosyVoice**：cosyvoice-v3.5-plus、cosyvoice-v3.5-flash、cosyvoice-v3-plus、cosyvoice-v3-flash、cosyvoice-v2
- **Qwen3-TTS**：qwen3-tts-flash-realtime
- **Sambert**：sambert-zhinan-v1、sambert-zhiqi-v1、sambert-zhichu-v1、sambert-zhide-v1、sambert-zhijia-v1、sambert-zhiru-v1、sambert-zhiqian-v1、sambert-zhixiang-v1、sambert-zhiwei-v1、sambert-zhihao-v1、sambert-zhijing-v1、sambert-zhiming-v1、sambert-zhimo-v1、sambert-zhina-v1、sambert-zhishu-v1、sambert-zhistella-v1、sambert-zhiting-v1、sambert-zhixiao-v1、sambert-zhiya-v1、sambert-zhiye-v1、sambert-zhiying-v1、sambert-zhiyuan-v1、sambert-zhiyue-v1、sambert-zhigui-v1、sambert-zhishuo-v1、sambert-zhimiao-emo-v1、sambert-zhimao-v1、sambert-zhilun-v1、sambert-zhifei-v1、sambert-zhida-v1、sambert-camila-v1、sambert-perla-v1、sambert-indah-v1、sambert-clara-v1、sambert-hanna-v1、sambert-beth-v1、sambert-betty-v1、sambert-cally-v1、sambert-cindy-v1、sambert-eva-v1、sambert-donna-v1、sambert-brian-v1、sambert-waan-v1，请参见[Sambert模型列表](/api-reference/speech-synthesis/sambert/java-sdk#模型列表)

<a id="bac280ddf5a1u" />

<a id="支持的音色" />

系统音色与试听分别参见 [Qwen-Audio-TTS](/developer-guides/speech/voice-list/qwen-audio-tts)、[CosyVoice](/developer-guides/speech/voice-list/cosyvoice)、[Qwen3-TTS](/developer-guides/speech/voice-list/qwen-tts#qwen3-tts实时语音合成音色列表) 和 [Sambert](/api-reference/speech-synthesis/sambert/java-sdk#模型列表) 音色列表。使用复刻或设计音色时，合成模型须与创建音色时指定的目标模型一致。

<a id="e52d8b91d3qsk" />

## API 参考

通过 AOQ 接入的流程和示例，请参见[AOQ 接入](/api-reference/speech-synthesis/qwen-audio-tts/aoq-access)。支持的模型及版本请参见[模型与协议支持范围](/api-reference/realtime-api/overview#模型与协议支持)。

- [实时语音合成-Qwen-Audio-TTS API参考](/api-reference/speech-synthesis/qwen-audio-tts/websocket-api)
- [CosyVoice API 参考](/api-reference/speech-synthesis/cosyvoice/client-events)
- [Qwen-TTS-Realtime API 参考](/api-reference/speech-synthesis/qwen-tts-realtime/client-events)
- [Sambert API 参考](/api-reference/speech-synthesis/sambert/client-events)

<a id="ug_ws_direct_h3" />

<a id="58d835e2e4og5" />

## 常见问题

<AccordionGroup>
  <a id="使用复刻音色生成的音频无声音如何排查" />

  <a id="eda5a6a3e527n" />

  <a id="ba62afce0c4y0" />

  <Accordion title="使用复刻音色生成的音频无声音如何排查？">
    确认 `voice` 为创建成功的音色 ID，创建音色时的 `target_model` 与合成时的 `model` 一致。音色状态、源音频要求及质量建议请参见[音色复刻](/developer-guides/speech/voice-cloning)。
  </Accordion>

  <a id="为什么语音合成的实际时长与-wav-文件显示的时长不一致" />

  <a id="ug_faq_wav_time" />

  <Accordion title="为什么语音合成的实际时长与 WAV 文件显示的时长不一致？">
    流式返回 WAV 时，文件头可能无法反映最终音频长度。如需准确的时长信息，可将 `format` 设为 `pcm`，接收完整音频后添加包含实际长度的 WAV 文件头。
  </Accordion>

  <a id="为什么音频无法播放" />

  <a id="ug_faq_no_play" />

  <Accordion title="为什么音频无法播放？">
    请按以下场景逐一排查：

    1. 音频保存为完整文件（如 xx.mp3）的情况

       1. 音频格式一致性：请求参数中的音频格式须与文件后缀一致（如参数为 wav 则文件须为 .wav）。
       2. 播放器兼容性：确认播放器支持该音频的格式和采样率。
    2. 流式播放音频的情况

       1. 将音频流保存为完整文件，尝试用播放器播放。如果文件无法播放，请参考场景 1 的排查方法。
       2. 如果文件可正常播放，则问题在流式播放实现。请确认播放器支持流式播放（如 ffmpeg、pyaudio、AudioFormat、MediaSource 等）。
  </Accordion>

  <a id="为什么音频播放卡顿" />

  <a id="ug_faq_stutter" />

  <Accordion title="为什么音频播放卡顿？">
    请按以下步骤逐一排查：

    1. 检查文本发送速度：确保发送间隔合理，避免上段音频播完后下段文本尚未到达。
    2. 检查回调函数性能：

       - 确认回调函数中无阻塞性业务逻辑。
       - 回调运行在 WebSocket 线程，阻塞会影响数据接收。建议将音频数据写入独立缓冲区，在其他线程中处理。
    3. 检查网络稳定性：网络波动可能导致音频传输中断或延迟。
  </Accordion>

  <a id="语音合成耗时较长是什么原因" />

  <a id="ug_faq_slow" />

  <Accordion title="语音合成耗时较长是什么原因？">
    分段输入时，过长的文本发送间隔会增加合成总时长；首次调用还包含 WebSocket 建连开销。高并发场景下的预热与耗时统计，请参见[语音合成最佳实践](/developer-guides/speech/tts-high-concurrency-best-practices#warm-up)。
  </Accordion>

  <a id="如何限制-api-key-仅用于语音合成服务-权限隔离" />

  <a id="ug_faq_apikey" />

  <Accordion title="如何限制 API Key 仅用于语音合成服务（权限隔离）？">
    通过新建业务空间并仅授权特定模型，可限制 API Key 的使用范围。请参见[业务空间管理](/developer-guides/administration/workspace)。
  </Accordion>

  <a id="子业务空间的-api-key-能否调用-qwen-audio-tts-cosyvoice-模型" />

  <a id="ug_faq_sub_biz" />

  <Accordion title="子业务空间的 API Key 能否调用 Qwen-Audio-TTS/CosyVoice 模型？">
    默认业务空间下，所有模型均可调用。

    子业务空间下，需要为 API Key 对应的子业务空间进行模型授权。请参见[业务空间](/developer-guides/administration/workspace)。
  </Accordion>
</AccordionGroup>
