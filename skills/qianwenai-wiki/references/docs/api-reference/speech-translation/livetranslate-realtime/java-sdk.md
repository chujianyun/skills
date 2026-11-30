> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-LiveTranslate-Realtime Java SDK

> 本文档介绍如何使用 DashScope Java SDK 调用实时音视频翻译（Qwen-LiveTranslate-Realtime）模型。

## 前提条件

1. [安装SDK](/api-reference/preparation/install-sdk)，确保DashScope SDK版本不低于2.22.5。
2. [获取与配置 API Key](/api-reference/preparation/api-key)。
3. 了解[实时语音/音视频翻译-千问](/developer-guides/speech/realtime-translation)。

## 请求参数

- 以下参数通过`OmniRealtimeParam`的链式方法设置。

<Accordion title="点击查看示例代码">
  ```java
  OmniRealtimeParam param = OmniRealtimeParam.builder()
          .model("qwen3.5-livetranslate-flash-realtime")
          .url("wss://maas.qianwenaiapi.com/api-ws/v1/realtime")
          // 若没有配置环境变量，请用千问AI平台API Key将下行替换为：.apikey("sk-xxx")
          .apikey(System.getenv("DASHSCOPE_API_KEY"))
          .build();
  ```
</Accordion>

| **参数**   | **类型**   | **是否必须** | **说明**                                                     |
| -------- | -------- | -------- | ---------------------------------------------------------- |
| `model`  | `String` | 是        | 指定要使用的模型名称，推荐使用`qwen3.5-livetranslate-flash-realtime`。     |
| `url`    | `String` | 是        | 服务地址，固定为 `wss://maas.qianwenaiapi.com/api-ws/v1/realtime`。 |
| `apikey` | `String` | 否        | 设置API Key。                                                 |

- 以下参数通过`OmniRealtimeConfig`的链式方法设置。

<Accordion title="点击查看示例代码">
  ```java
  // 设置翻译热词
  Map<String, Object> phrases = new HashMap<>();
  phrases.put("人工智能", "Artificial Intelligence");
  phrases.put("机器学习", "Machine Learning");

  OmniRealtimeConfig config = OmniRealtimeConfig.builder()
          .modalities(Arrays.asList(OmniRealtimeModality.AUDIO, OmniRealtimeModality.TEXT))
          .voice("Tina")
          .inputAudioFormat(OmniRealtimeAudioFormat.PCM_16000HZ_MONO_16BIT)
          .outputAudioFormat(OmniRealtimeAudioFormat.PCM_24000HZ_MONO_16BIT)
          .InputAudioTranscription("qwen3-asr-flash-realtime")
          .translationConfig(OmniRealtimeTranslationParam.builder()
                  .language("en")
                  .corpus(OmniRealtimeTranslationParam.Corpus.builder()
                          .phrases(phrases)
                          .build())
                  .build())
          .build();

  conversation.updateSession(config);
  ```
</Accordion>

| **参数**                    | **类型**                         | **是否必须** | **说明**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ------------------------- | ------------------------------ | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `modalities`              | `List<OmniRealtimeModality>`   | 否        | 模型输出模态。<br />默认值：`[OmniRealtimeModality.AUDIO, OmniRealtimeModality.TEXT]`。<br />取值范围：<br /><ul><li>`[OmniRealtimeModality.TEXT]`：仅输出文本<br /></li> <li>`[OmniRealtimeModality.AUDIO, OmniRealtimeModality.TEXT]`：输出文本和音频<br /></li></ul>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `voice`                   | `String`                       | 是        | 生成音频的音色。<br />默认值：`Tina`。可选值：参见[支持的音色](/developer-guides/speech/realtime-translation#支持的音色)。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `inputAudioFormat`        | `OmniRealtimeAudioFormat`      | 否        | 输入音频格式。<br />默认值：`OmniRealtimeAudioFormat.PCM_16000HZ_MONO_16BIT`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `outputAudioFormat`       | `OmniRealtimeAudioFormat`      | 否        | 输出音频格式。<br />默认值：`OmniRealtimeAudioFormat.PCM_24000HZ_MONO_16BIT`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `InputAudioTranscription` | `String`                       | 否        | 输入音频转录模型。如需输出原文转录，则必须设置此参数。<br />可选值：`qwen3-asr-flash-realtime`。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `translationConfig`       | `OmniRealtimeTranslationParam` | 否        | 翻译相关配置。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `enableTurnDetection`     | `boolean`                      | 否        | 是否启用 VAD（语音活动检测）。<br />默认值：`true`，即启用 VAD 模式，服务端自动检测语音起止并自动触发翻译。<br />设为`false`可切换为 Manual 模式，由客户端通过`commit()`方法手动提交音频。详细参数说明参见[turn\_detection object （可选） 语音活动检测（VAD，Voice Activity Detection）配置，用于控制语音起止的检测方式： 设为配置对象（默认值）：启用 VAD 模式。服务端自动检测语音起止，自动提交音频缓冲区并触发翻译响应，客户端无需发送input\_audio\_buffer.commit事件。 设为null：启用 Manual 模式。由客户端通过input\_audio\_buffer.commit事件手动提交音频缓冲区，服务端收到后自动开始生成翻译响应。 属性 type string （可选） VAD 类型，固定为server\_vad。 threshold float （可选） VAD 检测灵敏度。值越低，越容易将微弱声音（包括背景噪音）识别为语音；值越高，需要更清晰、音量更大的语音才能触发。 取值范围：\[-1.0, 1.0\]，默认值为 0.2。 silence\_duration\_ms integer （可选） 语音结束后需保持静音的最短时长（毫秒）。超过该时长后判定语音结束，服务端自动提交音频缓冲区并触发翻译响应。 取值范围：\[200, 6000\]，默认值为 1000。](/api-reference/speech-translation/livetranslate-realtime/client-events)。 |
| **扩展会话参数**                |                                |          |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |

部分会话参数没有对应的 SDK 配置方法，可以通过 `OmniRealtimeConfig.builder().parameters(Map)` 传入。Map 中的键会直接写入 `session`。例如，开启实时声音复刻时，先构造以下参数：

```java
Map<String, Object> options = new HashMap<>();
options.put("frequency", "once");

Map<String, Object> parameters = new HashMap<>();
parameters.put("enable_voice_clone", true);
parameters.put("voice_clone_options", options);
```

在已有配置构建链中，将音色设为 `.voice("default")`，并加入 `.parameters(parameters)`。保留原有语种和音频设置，构建后调用 `conversation.updateSession(config)`。复刻频率与音色的搭配见[声音复刻](/developer-guides/speech/realtime-translation#8q75hr4eu55j0)。

- 以下参数通过OmniRealtimeTranslationParam的链式方法设置。

<Accordion title="点击查看示例代码">
  ```java
  // 设置翻译热词
  Map<String, Object> phrases = new HashMap<>();
  phrases.put("人工智能", "Artificial Intelligence");  // 源语言词: 目标语言翻译
  phrases.put("机器学习", "Machine Learning");

  OmniRealtimeTranslationParam translationParam = OmniRealtimeTranslationParam.builder()
          .language("en")  // 翻译目标语言代码
          .corpus(OmniRealtimeTranslationParam.Corpus.builder()
                  .phrases(phrases)
                  .build())
          .build();
  ```
</Accordion>

| **参数**           | **类型**                                | **是否必须** | **说明**                                                                                            |
| ---------------- | ------------------------------------- | -------- | ------------------------------------------------------------------------------------------------- |
| `language`       | `String`                              | 否        | 翻译目标语言代码。<br />默认值：`en`。<br />可选值：参见[支持的语种](/developer-guides/speech/realtime-translation#支持的语种)。 |
| `corpus`         | `OmniRealtimeTranslationParam.Corpus` | 否        | 热词配置，用于提升特定词汇的翻译准确性。                                                                              |
| `corpus.phrases` | `Map<String, Object>`                 | 否        | 热词映射表。key 为源语言词汇，value 为目标语言对应翻译。<br />示例：`{"人工智能": "Artificial Intelligence"}`                   |

## 关键接口

### OmniRealtimeConversation类

OmniRealtimeConversation通过`import com.alibaba.dashscope.audio.omni.OmniRealtimeConversation;`方法引入。

| **方法签名**      | **服务端响应事件（通过回调下发）**                                                                                                                                                               | **说明**                                                                                |
| ------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| 示例 1 请参见表格下方  | 无                                                                                                                                                                                 | 构造方法。                                                                                 |
| 示例 2 请参见表格下方  | [服务端事件](/api-reference/speech-translation/livetranslate-realtime/server-events) > 会话已创建 [服务端事件](/api-reference/speech-translation/livetranslate-realtime/server-events) > 会话配置已更新 | 和服务端创建连接。                                                                             |
| 示例 3 请参见表格下方  | [服务端事件](/api-reference/speech-translation/livetranslate-realtime/server-events) > 会话配置已更新                                                                                         | 用于更新会话配置，建议在连接建立后首先调用该方法进行设置。若未调用该方法，系统将使用默认配置。只需关注`OmniRealtimeConfig`中涉及的参数。        |
| 示例 4 请参见表格下方  | 无                                                                                                                                                                                 | 将Base64编码后的音频数据片段追加到云端输入音频缓冲区。服务端会自动检测语音起止并触发翻译。                                      |
| 示例 5 请参见表格下方  | [input\_audio\_buffer.committed](/api-reference/speech-translation/livetranslate-realtime/server-events#input-audio-buffer-committed) > 输入音频缓冲区已提交                                | Manual 模式下，提交之前通过`appendAudio`方法追加到云端缓冲区的音频，服务端收到后自动开始生成翻译响应。VAD 模式下无需调用此方法，服务端会自动提交。 |
| 示例 6 请参见表格下方  | [input\_audio\_buffer.cleared](/api-reference/speech-translation/livetranslate-realtime/server-events#input-audio-buffer-cleared) > 输入音频缓冲区已清空                                    | 清空当前云端缓冲区中尚未提交的音频数据。                                                                  |
| 示例 7 请参见表格下方  | [session.finished](/api-reference/speech-translation/livetranslate-realtime/server-events#session-finished) > 服务端完成语音翻译，结束会话                                                      | 通知服务端结束会话，服务端收到会话结束通知后将完成最后的语音翻译。                                                     |
| 示例 8 请参见表格下方  | 无                                                                                                                                                                                 | 终止任务，并关闭连接。                                                                           |
| 示例 9 请参见表格下方  | 无                                                                                                                                                                                 | 获取当前任务的session\_id。                                                                   |
| 示例 10 请参见表格下方 | 无                                                                                                                                                                                 | 获取最近一次response的response\_id。                                                          |
| 示例 11 请参见表格下方 | 无                                                                                                                                                                                 | 获取最近一次响应的首个文本延迟（毫秒）。                                                                  |
| 示例 12 请参见表格下方 | 无                                                                                                                                                                                 | 获取最近一次响应的首个音频延迟（毫秒）。                                                                  |

**示例 1（方法签名）**：

```java
public OmniRealtimeConversation(OmniRealtimeParam param, OmniRealtimeCallback callback)
```

**示例 2（方法签名）**：

```java
public void connect() throws NoApiKeyException, InterruptedException
```

**示例 3（方法签名）**：

```java
public void updateSession(OmniRealtimeConfig config)
```

**示例 4（方法签名）**：

```java
public void appendAudio(String audioBase64)
```

**示例 5（方法签名）**：

```java
public void commit()
```

**示例 6（方法签名）**：

```java
public void clearAppendedAudio()
```

**示例 7（方法签名）**：

```java
public void endSession() throws InterruptedException
```

**示例 8（方法签名）**：

```java
public void close(int code, String reason)
```

**示例 9（方法签名）**：

```java
public String getSessionId()
```

**示例 10（方法签名）**：

```java
public String getResponseId()
```

**示例 11（方法签名）**：

```java
public long getFirstTextDelay()
```

**示例 12（方法签名）**：

```java
public long getFirstAudioDelay()
```

### 回调接口（OmniRealtimeCallback）

服务端会通过回调的方式，将服务端响应事件和数据返回给客户端。

继承此类并实现相应方法以处理服务端事件。

通过`import com.alibaba.dashscope.audio.omni.OmniRealtimeCallback;`引入。

| **方法签名**     | **参数**                                                                                  | **说明**              |
| ------------ | --------------------------------------------------------------------------------------- | ------------------- |
| 示例 1 请参见表格下方 | 无                                                                                       | WebSocket连接成功建立时触发。 |
| 示例 2 请参见表格下方 | message：[服务端事件](/api-reference/speech-translation/livetranslate-realtime/server-events) | 收到服务端事件时触发。         |
| 示例 3 请参见表格下方 | code：状态码 reason：WebSocket连接关闭时的日志信息                                                     | WebSocket连接关闭时触发。   |

**示例 1（方法签名）**：

```java
public void onOpen()
```

**示例 2（方法签名）**：

```java
public abstract void onEvent(JsonObject message)
```

**示例 3（方法签名）**：

```java
public abstract void onClose(int code, String reason)
```

## 完整示例

以下示例展示如何从麦克风实时录音并进行翻译。

<Accordion title="麦克风实时翻译示例代码">
  ```java expandable
  import com.alibaba.dashscope.audio.omni.*;
  import com.alibaba.dashscope.exception.NoApiKeyException;
  import com.google.gson.JsonObject;

  import javax.sound.sampled.*;
  import java.util.*;
  import java.util.concurrent.atomic.AtomicBoolean;
  import com.alibaba.dashscope.utils.Constants;

  /**
   * 实时音视频翻译模型麦克风示例
   */
  public class Main {
      static {Constants.baseHttpApiUrl="https://maas.qianwenaiapi.com/api/v1";}
      private static final int INPUT_CHUNK_SIZE = 3200;   // 100ms 的 16kHz 16bit 单声道音频
      private static final int OUTPUT_CHUNK_SIZE = 4800;  // 100ms 的 24kHz 16bit 单声道音频
      private static final AtomicBoolean running = new AtomicBoolean(true);
      private static SourceDataLine speaker;  // 扬声器

      public static void main(String[] args) throws InterruptedException {
          String apiKey = System.getenv("DASHSCOPE_API_KEY");
          if (apiKey == null || apiKey.isEmpty()) {
              System.err.println("请设置环境变量 DASHSCOPE_API_KEY");
              System.exit(1);
          }

          // 创建连接参数
          OmniRealtimeParam param = OmniRealtimeParam.builder()
                  .model("qwen3.5-livetranslate-flash-realtime")
                  .url("wss://maas.qianwenaiapi.com/api-ws/v1/realtime")
                  .apikey(apiKey)
                  .build();

          // 创建回调处理
          OmniRealtimeCallback callback = new OmniRealtimeCallback() {
              @Override
              public void onOpen() {
                  System.out.println("[连接已建立]");
              }

              @Override
              public void onEvent(JsonObject message) {
                  String type = message.get("type").getAsString();
                  switch (type) {
                      case "input_audio_buffer.speech_started":
                          System.out.println("====== 检测到语音输入 ======");
                          break;
                      case "input_audio_buffer.speech_stopped":
                          System.out.println("====== 语音输入结束 ======");
                          break;
                      case "conversation.item.input_audio_transcription.completed":
                          String originalText = message.get("transcript").getAsString();
                          System.out.println("[原文] " + originalText);
                          break;
                      case "response.audio_transcript.done":
                          String translatedText = message.get("transcript").getAsString();
                          System.out.println("[翻译结果] " + translatedText);
                          break;
                      case "response.audio.delta":
                          // 解码并播放翻译后的音频
                          String audioB64 = message.get("delta").getAsString();
                          byte[] audioBytes = Base64.getDecoder().decode(audioB64);
                          if (speaker != null) {
                              speaker.write(audioBytes, 0, audioBytes.length);
                          }
                          break;
                      case "error":
                          JsonObject error = message.get("error").getAsJsonObject();
                          System.err.println("[错误] " + error.get("message").getAsString());
                          break;
                  }
              }

              @Override
              public void onClose(int code, String reason) {
                  System.out.println("[连接已关闭] code: " + code + ", reason: " + reason);
              }
          };

          // 创建会话
          OmniRealtimeConversation conversation = new OmniRealtimeConversation(param, callback);

          try {
              // 初始化扬声器（用于播放翻译后的语音）
              AudioFormat speakerFormat = new AudioFormat(24000, 16, 1, true, false);
              DataLine.Info speakerInfo = new DataLine.Info(SourceDataLine.class, speakerFormat);
              speaker = (SourceDataLine) AudioSystem.getLine(speakerInfo);
              speaker.open(speakerFormat, OUTPUT_CHUNK_SIZE * 4);
              speaker.start();

              // 初始化麦克风（用于采集语音输入）
              AudioFormat micFormat = new AudioFormat(16000, 16, 1, true, false);
              DataLine.Info micInfo = new DataLine.Info(TargetDataLine.class, micFormat);
              if (!AudioSystem.isLineSupported(micInfo)) {
                  System.err.println("麦克风不可用");
                  System.exit(1);
              }
              TargetDataLine microphone = (TargetDataLine) AudioSystem.getLine(micInfo);
              microphone.open(micFormat);
              microphone.start();

              // 连接服务端
              conversation.connect();

              // 配置翻译参数
              Map<String, Object> phrases = new HashMap<>();
              phrases.put("人工智能", "Artificial Intelligence");
              phrases.put("机器学习", "Machine Learning");

              OmniRealtimeConfig config = OmniRealtimeConfig.builder()
                      .modalities(Arrays.asList(OmniRealtimeModality.AUDIO, OmniRealtimeModality.TEXT))
                      .voice("Tina")
                      .inputAudioFormat(OmniRealtimeAudioFormat.PCM_16000HZ_MONO_16BIT)
                      .outputAudioFormat(OmniRealtimeAudioFormat.PCM_24000HZ_MONO_16BIT)
                      .InputAudioTranscription("qwen3-asr-flash-realtime")
                      .translationConfig(OmniRealtimeTranslationParam.builder()
                              .language("en")
                              .corpus(OmniRealtimeTranslationParam.Corpus.builder()
                                      .phrases(phrases)
                                      .build())
                              .build())
                      .build();

              conversation.updateSession(config);

              // 注册退出信号处理
              Runtime.getRuntime().addShutdownHook(new Thread(() -> {
                  System.out.println("\n[正在退出...]");
                  running.set(false);
                  microphone.stop();
                  microphone.close();
                  speaker.stop();
                  speaker.close();
                  try {
                      conversation.endSession();
                  } catch (InterruptedException e) {
                      Thread.currentThread().interrupt();
                  }
                  conversation.close(1000, "用户停止");
              }));

              System.out.println("[开始实时翻译] 请对着麦克风说话，按 Ctrl+C 退出");

              // 持续采集麦克风音频并发送
              byte[] buffer = new byte[INPUT_CHUNK_SIZE];
              while (running.get()) {
                  int bytesRead = microphone.read(buffer, 0, buffer.length);
                  if (bytesRead > 0) {
                      conversation.appendAudio(Base64.getEncoder().encodeToString(buffer));
                  }
              }

          } catch (NoApiKeyException e) {
              System.err.println("API Key 错误: " + e.getMessage());
          } catch (Exception e) {
              System.err.println("发生异常: " + e.getMessage());
              e.printStackTrace();
          }
      }
  }
  ```
</Accordion>
