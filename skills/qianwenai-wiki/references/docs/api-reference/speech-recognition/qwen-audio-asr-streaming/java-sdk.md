> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-Audio-ASR-Streaming实时语音识别Java SDK

> 本文介绍Qwen-Audio-ASR-Streaming实时语音识别Java SDK的参数和接口细节。

## 前提条件

- 已开通服务并[获取与配置 API Key](/api-reference/preparation/api-key)。请配置API Key到环境变量，而非硬编码在代码中，防范因代码泄露导致的安全风险。
- [安装最新版DashScope SDK](/api-reference/preparation/install-sdk)。

## 快速开始

[Recognition类](/api-reference/speech-recognition/qwen-audio-asr-streaming/java-sdk#recognition类)提供了非流式调用和双向流式调用等接口。请根据实际需求选择合适的调用方式：

- 非流式调用：针对本地文件进行识别，并一次性返回完整的处理结果。适合处理录制好的音频。
- 双向流式调用：可直接对音频流进行识别，并实时输出结果。音频流可以来自外部设备（如麦克风）或从本地文件读取。适合需要即时反馈的场景。

<a id="8341058094tc3" />

<a id="9d1e5f6852jr8" />

<a id="6734e006bc0gp" />

<Tabs>
  <Tab title="非流式调用">
    提交单个语音实时转写任务，通过传入本地文件的方式同步阻塞地拿到转写结果。

    实例化Recognition类，调用`call`方法绑定请求参数和待识别文件，进行识别并最终获取识别结果。

    ```java expandable
    import com.alibaba.dashscope.audio.asr.recognition.Recognition;
    import com.alibaba.dashscope.audio.asr.recognition.RecognitionParam;
    import com.alibaba.dashscope.utils.Constants;

    import java.io.File;

    public class Main {
        public static void main(String[] args) {
            Constants.baseWebsocketApiUrl = "wss://maas.qianwenaiapi.com/api-ws/v1/inference";
            // 创建Recognition实例
            Recognition recognizer = new Recognition();
            // 创建RecognitionParam
            RecognitionParam param =
                    RecognitionParam.builder()
                            .model("qwen-audio-3.1-asr-flash-streaming")
                            // 若没有配置环境变量，请用千问AI平台API Key将下行替换为：.apiKey("sk-xxx")
                            .apiKey(System.getenv("DASHSCOPE_API_KEY"))
                            .format("wav")
                            .sampleRate(16000)
                            //.parameter("language_hints", new String[]{"zh"})
                            .build();

            try {
                System.out.println("识别结果：" + recognizer.call(param, new File("{YOUR_AUDIO_FILE}")));
            } catch (Exception e) {
                e.printStackTrace();
            } finally {
                // 任务结束后关闭 WebSocket 连接
                recognizer.getDuplexApi().close(1000, "bye");
            }
            System.out.println(
                    "[Metric] requestId: "
                            + recognizer.getLastRequestId()
                            + ", first package delay ms: "
                            + recognizer.getFirstPackageDelay()
                            + ", last package delay ms: "
                            + recognizer.getLastPackageDelay());
            System.exit(0);
        }
    }
    ```
  </Tab>

  <Tab title="双向流式调用：基于回调">
    提交单个语音实时转写任务，通过实现回调接口的方式流式输出实时识别结果。

    1. 启动流式语音识别

       实例化Recognition类，调用`call`方法绑定请求参数和回调接口（ResultCallback）并启动流式语音识别。

    2. 流式传输

       循环调用Recognition类的`sendAudioFrame`方法，将从本地文件或设备（如麦克风）读取的二进制音频流分段发送至服务端。

       在发送音频数据的过程中，服务端会通过回调接口（ResultCallback）的`onEvent`方法，将识别结果实时返回给客户端。

       建议每次发送的音频时长约为100毫秒，数据大小保持在1KB至16KB之间。

    3. 结束处理

       调用Recognition类的`stop`方法结束语音识别。

       该方法会阻塞当前线程，直到回调接口（ResultCallback）的`onComplete`或者`onError`回调触发后才会释放线程阻塞。

    <CodeGroup>
      ```java 识别传入麦克风的语音 expandable
      import com.alibaba.dashscope.audio.asr.recognition.Recognition;
      import com.alibaba.dashscope.audio.asr.recognition.RecognitionParam;
      import com.alibaba.dashscope.audio.asr.recognition.RecognitionResult;
      import com.alibaba.dashscope.common.ResultCallback;
      import com.alibaba.dashscope.utils.Constants;

      import javax.sound.sampled.AudioFormat;
      import javax.sound.sampled.AudioSystem;
      import javax.sound.sampled.TargetDataLine;

      import java.nio.ByteBuffer;
      import java.util.concurrent.ExecutorService;
      import java.util.concurrent.Executors;
      import java.util.concurrent.TimeUnit;

      public class Main {
          public static void main(String[] args) throws InterruptedException {
              Constants.baseWebsocketApiUrl = "wss://maas.qianwenaiapi.com/api-ws/v1/inference";
              ExecutorService executorService = Executors.newSingleThreadExecutor();
              executorService.submit(new RealtimeRecognitionTask());
              executorService.shutdown();
              executorService.awaitTermination(1, TimeUnit.MINUTES);
              System.exit(0);
          }
      }

      class RealtimeRecognitionTask implements Runnable {
          @Override
          public void run() {
              RecognitionParam param = RecognitionParam.builder()
                      .model("qwen-audio-3.0-asr-flash-streaming")
                      // 若没有配置环境变量，请用千问AI平台API Key将下行替换为：.apiKey("sk-xxx")
                      .apiKey(System.getenv("DASHSCOPE_API_KEY"))
                      .format("pcm")
                      .sampleRate(16000)
                      .build();
              Recognition recognizer = new Recognition();

              ResultCallback<RecognitionResult> callback = new ResultCallback<RecognitionResult>() {
                  @Override
                  public void onEvent(RecognitionResult result) {
                      if (result.isSentenceEnd()) {
                          System.out.println("Final Result: " + result.getSentence().getText());
                      } else {
                          System.out.println("Intermediate Result: " + result.getSentence().getText());
                      }
                  }

                  @Override
                  public void onComplete() {
                      System.out.println("Recognition complete");
                  }

                  @Override
                  public void onError(Exception e) {
                      System.out.println("RecognitionCallback error: " + e.getMessage());
                  }
              };
              try {
                  recognizer.call(param, callback);
                  // 创建音频格式
                  AudioFormat audioFormat = new AudioFormat(16000, 16, 1, true, false);
                  // 根据格式匹配默认录音设备
                  TargetDataLine targetDataLine =
                          AudioSystem.getTargetDataLine(audioFormat);
                  targetDataLine.open(audioFormat);
                  // 开始录音
                  targetDataLine.start();
                  ByteBuffer buffer = ByteBuffer.allocate(1024);
                  long start = System.currentTimeMillis();
                  // 录音50s并进行实时转写
                  while (System.currentTimeMillis() - start < 50000) {
                      int read = targetDataLine.read(buffer.array(), 0, buffer.capacity());
                      if (read > 0) {
                          buffer.limit(read);
                          // 将录音音频数据发送给流式识别服务
                          recognizer.sendAudioFrame(buffer);
                          buffer = ByteBuffer.allocate(1024);
                          // 录音速率有限，防止cpu占用过高，休眠一小会儿
                          Thread.sleep(20);
                      }
                  }
                  recognizer.stop();
              } catch (Exception e) {
                  e.printStackTrace();
              } finally {
                  // 任务结束后关闭 Websocket 连接
                  recognizer.getDuplexApi().close(1000, "bye");
              }

              System.out.println(
                      "[Metric] requestId: "
                              + recognizer.getLastRequestId()
                              + ", first package delay ms: "
                              + recognizer.getFirstPackageDelay()
                              + ", last package delay ms: "
                              + recognizer.getLastPackageDelay());
          }
      }
      ```

      ```java 识别本地语音文件 expandable
      import com.alibaba.dashscope.api.GeneralApi;
      import com.alibaba.dashscope.audio.asr.recognition.Recognition;
      import com.alibaba.dashscope.audio.asr.recognition.RecognitionParam;
      import com.alibaba.dashscope.audio.asr.recognition.RecognitionResult;
      import com.alibaba.dashscope.base.HalfDuplexParamBase;
      import com.alibaba.dashscope.common.GeneralListParam;
      import com.alibaba.dashscope.common.ResultCallback;
      import com.alibaba.dashscope.protocol.GeneralServiceOption;
      import com.alibaba.dashscope.protocol.HttpMethod;
      import com.alibaba.dashscope.protocol.Protocol;
      import com.alibaba.dashscope.protocol.StreamingMode;
      import com.alibaba.dashscope.utils.Constants;

      import java.io.FileInputStream;
      import java.nio.ByteBuffer;
      import java.nio.file.Path;
      import java.nio.file.Paths;
      import java.time.LocalDateTime;
      import java.time.format.DateTimeFormatter;
      import java.util.concurrent.ExecutorService;
      import java.util.concurrent.Executors;
      import java.util.concurrent.TimeUnit;

      class TimeUtils {
          private static final DateTimeFormatter formatter =
                  DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm:ss.SSS");

          public static String getTimestamp() {
              return LocalDateTime.now().format(formatter);
          }
      }

      public class Main {
          public static void main(String[] args) throws InterruptedException {
              Constants.baseWebsocketApiUrl = "wss://maas.qianwenaiapi.com/api-ws/v1/inference";
              // 实际应用中，该方法仅在程序最开始执行一次即可，不必多次执行该方法。
              warmUp();

              ExecutorService executorService = Executors.newSingleThreadExecutor();
              executorService.submit(new RealtimeRecognitionTask(Paths.get(System.getProperty("user.dir"), "{YOUR_AUDIO_FILE}")));
              executorService.shutdown();

              // wait for all tasks to complete
              executorService.awaitTermination(1, TimeUnit.MINUTES);
              System.exit(0);
          }

          public static void warmUp() {
              try {
                  // Lightweight GET request to establish connection
                  GeneralServiceOption warmupOption = GeneralServiceOption.builder()
                          .protocol(Protocol.HTTP)
                          .httpMethod(HttpMethod.GET)
                          .streamingMode(StreamingMode.OUT)
                          .path("assistants")
                          .build();

                  warmupOption.setBaseHttpUrl(Constants.baseHttpApiUrl);
                  GeneralApi<HalfDuplexParamBase> api = new GeneralApi<>();
                  api.get(GeneralListParam.builder().limit(1L).build(), warmupOption);
              } catch (Exception e) {
                  // Reset flag to allow retry if pre-warming failed
              }
          }
      }

      class RealtimeRecognitionTask implements Runnable {
          private Path filepath;

          public RealtimeRecognitionTask(Path filepath) {
              this.filepath = filepath;
          }

          @Override
          public void run() {
              RecognitionParam param = RecognitionParam.builder()
                      .model("qwen-audio-3.1-asr-flash-streaming")
                      // 若没有配置环境变量，请用千问AI平台API Key将下行替换为：.apiKey("sk-xxx")
                      .apiKey(System.getenv("DASHSCOPE_API_KEY"))
                      .format("wav")
                      .sampleRate(16000)
                      .build();
              Recognition recognizer = new Recognition();

              String threadName = Thread.currentThread().getName();

              ResultCallback<RecognitionResult> callback = new ResultCallback<RecognitionResult>() {
                  @Override
                  public void onEvent(RecognitionResult message) {
                      if (message.isSentenceEnd()) {

                          System.out.println(TimeUtils.getTimestamp()+" "+
                                  "[process " + threadName + "] Final Result:" + message.getSentence().getText());
                      } else {
                          System.out.println(TimeUtils.getTimestamp()+" "+
                                  "[process " + threadName + "] Intermediate Result: " + message.getSentence().getText());
                      }
                  }

                  @Override
                  public void onComplete() {
                      System.out.println(TimeUtils.getTimestamp()+" "+"[" + threadName + "] Recognition complete");
                  }

                  @Override
                  public void onError(Exception e) {
                      System.out.println(TimeUtils.getTimestamp()+" "+
                              "[" + threadName + "] RecognitionCallback error: " + e.getMessage());
                  }
              };

              try {
                  recognizer.call(param, callback);
                  // Please replace the path with your audio file path
                  System.out.println(TimeUtils.getTimestamp()+" "+"[" + threadName + "] Input file_path is: " + this.filepath);
                  // Read file and send audio by chunks
                  FileInputStream fis = new FileInputStream(this.filepath.toFile());
                  byte[] allData = new byte[fis.available()];
                  int ret = fis.read(allData);
                  fis.close();

                  int sendFrameLength = 3200;
                  for (int i = 0; i * sendFrameLength < allData.length; i ++) {
                      int start = i * sendFrameLength;
                      int end = Math.min(start + sendFrameLength, allData.length);
                      ByteBuffer byteBuffer = ByteBuffer.wrap(allData, start, end - start);
                      recognizer.sendAudioFrame(byteBuffer);
                      Thread.sleep(100);
                  }

                  System.out.println(TimeUtils.getTimestamp()+" "+LocalDateTime.now());
                  recognizer.stop();
              } catch (Exception e) {
                  e.printStackTrace();
              } finally {
                  // 任务结束后关闭 Websocket 连接
                  recognizer.getDuplexApi().close(1000, "bye");
              }

              System.out.println(
                      "["
                              + threadName
                              + "][Metric] requestId: "
                              + recognizer.getLastRequestId()
                              + ", first package delay ms: "
                              + recognizer.getFirstPackageDelay()
                              + ", last package delay ms: "
                              + recognizer.getLastPackageDelay());
          }
      }
      ```
    </CodeGroup>
  </Tab>

  <Tab title="双向流式调用：基于Flowable">
    提交单个语音实时转写任务，通过实现工作流（Flowable）的方式流式输出实时识别结果。

    Flowable 是 RxJava 中用于处理响应式数据流的类。关于Flowable的使用，请参见[Flowable API详情](https://reactivex.io/RxJava/2.x/javadoc/io/reactivex/Flowable.html)。

    直接调用Recognition类的`streamCall`方法开始识别。

    `streamCall`方法返回一个`Flowable<RecognitionResult>`实例，您可以调用`Flowable`实例的`blockingForEach`、`subscribe`等方法处理识别结果。识别结果封装在`RecognitionResult`中。

    `streamCall`方法需要传入两个参数：

    - `RecognitionParam`实例（请求参数）：通过它可以设置语音识别所需的模型、采样率、音频格式等参数。
    - `Flowable<ByteBuffer>`实例：您需要创建一个`Flowable<ByteBuffer>`类型的实例，并在其中实现解析音频流的方法。

    ```java expandable
    import com.alibaba.dashscope.audio.asr.recognition.Recognition;
    import com.alibaba.dashscope.audio.asr.recognition.RecognitionParam;
    import com.alibaba.dashscope.exception.NoApiKeyException;
    import com.alibaba.dashscope.utils.Constants;
    import io.reactivex.BackpressureStrategy;
    import io.reactivex.Flowable;

    import javax.sound.sampled.AudioFormat;
    import javax.sound.sampled.AudioSystem;
    import javax.sound.sampled.TargetDataLine;
    import java.nio.ByteBuffer;

    public class Main {
        public static void main(String[] args) throws NoApiKeyException {
            Constants.baseWebsocketApiUrl = "wss://maas.qianwenaiapi.com/api-ws/v1/inference";
            // 创建一个Flowable<ByteBuffer>
            Flowable<ByteBuffer> audioSource =
                    Flowable.create(
                            emitter -> {
                                new Thread(
                                        () -> {
                                            try {
                                                // 创建音频格式
                                                AudioFormat audioFormat = new AudioFormat(16000, 16, 1, true, false);
                                                // 根据格式匹配默认录音设备
                                                TargetDataLine targetDataLine =
                                                        AudioSystem.getTargetDataLine(audioFormat);
                                                targetDataLine.open(audioFormat);
                                                // 开始录音
                                                targetDataLine.start();
                                                ByteBuffer buffer = ByteBuffer.allocate(1024);
                                                long start = System.currentTimeMillis();
                                                // 录音50s并进行实时转写
                                                while (System.currentTimeMillis() - start < 50000) {
                                                    int read = targetDataLine.read(buffer.array(), 0, buffer.capacity());
                                                    if (read > 0) {
                                                        buffer.limit(read);
                                                        // 将录音音频数据发送给流式识别服务
                                                        emitter.onNext(buffer);
                                                        buffer = ByteBuffer.allocate(1024);
                                                        // 录音速率有限，防止cpu占用过高，休眠一小会儿
                                                        Thread.sleep(20);
                                                    }
                                                }
                                                // 通知结束转写
                                                emitter.onComplete();
                                            } catch (Exception e) {
                                                emitter.onError(e);
                                            }
                                        })
                                        .start();
                            },
                            BackpressureStrategy.BUFFER);

            // 创建Recognizer
            Recognition recognizer = new Recognition();
            // 创建RecognitionParam，audioFrames参数中传入上面创建的Flowable<ByteBuffer>
            RecognitionParam param = RecognitionParam.builder()
                    .model("qwen-audio-3.0-asr-flash-streaming")
                    // 若没有配置环境变量，请用千问AI平台API Key将下行替换为：.apiKey("sk-xxx")
                    .apiKey(System.getenv("DASHSCOPE_API_KEY"))
                    .format("pcm")
                    .sampleRate(16000)
                    .build();

            // 流式调用接口
            recognizer
                    .streamCall(param, audioSource)
                    .blockingForEach(
                            result -> {
                                // Subscribe to the output result
                                if (result.isSentenceEnd()) {
                                    System.out.println("Final Result: " + result.getSentence().getText());
                                } else {
                                    System.out.println("Intermediate Result: " + result.getSentence().getText());
                                }
                            });
            // 任务结束后关闭 Websocket 连接
            recognizer.getDuplexApi().close(1000, "bye");
            System.out.println(
                    "[Metric] requestId: "
                            + recognizer.getLastRequestId()
                            + ", first package delay ms: "
                            + recognizer.getFirstPackageDelay()
                            + ", last package delay ms: "
                            + recognizer.getLastPackageDelay());
            System.exit(0);
        }
    }
    ```
  </Tab>
</Tabs>

### 高并发调用

在DashScope Java SDK中，采用了OkHttp3的连接池技术，以减少重复建立连接的开销。详情请参见[高并发最佳实践](/developer-guides/speech/best-practices#java)。

## 接口地址

SDK 的接口地址需在初始化前设置为下方地址。

`wss://maas.qianwenaiapi.com/api-ws/v1/inference`

## 请求参数

通过`RecognitionParam`的链式方法配置模型、采样率、音频格式等参数。配置完成的参数对象传入Recognition类的`call`/`streamCall`方法中使用。

```java
RecognitionParam param = RecognitionParam.builder()
  .model("qwen-audio-3.1-asr-flash-streaming")
  .format("pcm")
  .sampleRate(16000)
  //.parameter("language_hints", new String[]{"zh"})
  .build();
```

| **参数**                           | **类型**                 | **是否必须** | **说明**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| -------------------------------- | ---------------------- | -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `model`                          | `String`               | 是        | 模型名称。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `sampleRate`                     | `Integer`              | 是        | 采样率（Hz），支持任意采样率。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `format`                         | `String`               | 是        | 音频格式。 取值范围： <ul><li>`pcm`</li><li>`wav`</li><li>`mp3`</li><li>`opus`</li><li>`speex`</li><li>`aac`</li><li>`amr`</li></ul> **提示：** opus/speex：必须使用Ogg封装； wav：必须为PCM编码； amr：仅支持AMR-NB类型。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `keep_dialect`                   | `boolean`              | 否        | 仅 `qwen-audio-3.1-asr-flash-streaming` 支持。默认 `false`，将方言转写为普通话；设为 `true` 时保留方言表达。通过 `.parameter("keep_dialect", value)` 设置。完整参数说明请参见[客户端事件](/api-reference/speech-recognition/qwen-audio-asr-streaming/client-events)。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `vad_model`                      | `String`               | 否        | 仅 `qwen-audio-3.1-asr-flash-streaming` 支持。可选 `near_meeting_16k`（近场）或 `far_field_meeting_16k`（远场，默认值）。通过 `.parameter("vad_model", value)` 设置。完整参数说明请参见[客户端事件](/api-reference/speech-recognition/qwen-audio-asr-streaming/client-events)。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `vocabularyId`                   | `String`               | 否        | 预编译热词列表 ID。 需预先调用创建热词列表接口生成，识别时传入该 ID 即可使用列表中的热词。 适用于词汇已知且相对稳定、需要跨请求复用同一词表的场景。 使用方法请参见[预编译热词](/developer-guides/speech/improve-recognition-accuracy#预编译热词)。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `vocabulary`                     | `Map<String, Integer>` | 否        | 即时热词。 以键值对形式传入，键为热词文本（`string`），值为热词权重（`integer`），无需预先创建热词列表。权重取值范围为 \[1, 5] 或 50：取 \[1, 5] 时值越大模型越倾向输出该词；取 50 时为超级热词，召回率大幅提升，但超级热词数量最多不超过 50 个。 适用于临时性、会话级别的热词优化。 与预编译热词同时配置时，系统会合并两类热词；合并后超过 2000 个时，随机选择 2000 个使用。使用方法请参见[即时热词](/developer-guides/speech/improve-recognition-accuracy#即时热词)。 `vocabulary`需要通过 `RecognitionParam` 实例的 `parameter` 方法或者 `parameters` 方法进行设置： 示例 1 请参见表格下方 示例 2 请参见表格下方                                                                                                                                                                                                                                                                                                                                              |
| `max_sentence_silence`           | `Integer`              | 否        | VAD 断句静音阈值（ms）。当一段语音后的静音时长超过该阈值时，系统会判定该句子已结束。 默认值：800。 取值范围：\[200, 6000]。 `max_sentence_silence`需要通过`RecognitionParam`实例的`parameter`方法或者`parameters`方法进行设置： 示例 3 请参见表格下方 示例 4 请参见表格下方                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `multi_threshold_mode_enabled`   | `boolean`              | 否        | 是否启用多阈值模式。启用后可防止 VAD 断句切割过长。 默认值：false。 `multi_threshold_mode_enabled`需要通过`RecognitionParam`实例的`parameter`方法或者`parameters`方法进行设置： 示例 5 请参见表格下方 示例 6 请参见表格下方                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `punctuation_prediction_enabled` | `boolean`              | 否        | 设置是否在识别结果中自动添加标点： <ul><li>true（默认）：是，不支持修改。</li></ul> `punctuation_prediction_enabled`需要通过`RecognitionParam`实例的`parameter`方法或者`parameters`方法进行设置： 示例 7 请参见表格下方 示例 8 请参见表格下方                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `heartbeat`                      | `boolean`              | 否        | 是否启用心跳包。 默认值：false。 <ul><li>true：在持续发送静音音频的情况下，可保持与服务端的连接不中断。</li><li>false（默认）：即使持续发送静音音频，连接也将在一定时间后因超时而断开。</li></ul> 静音音频指的是在音频文件或数据流中没有声音信号的内容。静音音频可以通过多种方法生成，例如使用音频编辑软件如Audacity或Adobe Audition，或者通过命令行工具如FFmpeg。 **说明：** 使用该字段时，SDK版本不能低于2.19.1。 `heartbeat`需要通过`RecognitionParam`实例的`parameter`方法或者`parameters`方法进行设置： 示例 9 请参见表格下方 示例 10 请参见表格下方                                                                                                                                                                                                                                                                                                                                                                                              |
| `language_hints`                 | `String[]`             | 否        | 待识别音频语种。无默认值，不设置时模型自动识别。 最多支持设置 4 个值，超出时仅前 4 个生效。 <ul><li>zh: 中文</li><li>en: 英文</li><li>ja: 日语</li><li>ko：韩语</li><li>vi：越南语</li><li>th：泰语</li><li>id：印尼语</li><li>ms：马来语</li><li>tl：菲律宾语</li><li>hi：印地语</li><li>ar：阿拉伯语</li><li>fr：法语</li><li>de：德语</li><li>es：西班牙语</li><li>pt：葡萄牙语</li><li>ru：俄语</li><li>it：意大利语</li><li>nl：荷兰语</li><li>sv：瑞典语</li><li>da：丹麦语</li><li>fi：芬兰语</li><li>no：挪威语</li><li>el：希腊语</li><li>pl：波兰语</li><li>cs：捷克语</li><li>hu：匈牙利语</li><li>ro：罗马尼亚语</li><li>bg：保加利亚语</li><li>hr：克罗地亚语</li><li>sk：斯洛伐克语</li></ul> `language_hints`需要通过`RecognitionParam`实例的`parameter`方法或者`parameters`方法进行设置： 示例 11 请参见表格下方 示例 12 请参见表格下方                                                                                                       |
| `speech_noise_threshold`         | `float`                | 否        | 语音与噪音的判定阈值，用于调整语音活动检测（VAD）的灵敏度。 取值范围：\[-1.0, 1.0]。 取值说明： <ul><li>取值越接近 -1：降低噪音判定阈值，噪音被识别为语音的概率增大，可能导致更多噪音被转写</li><li>取值越接近 +1：提高噪音判定阈值，语音被误判为噪音的概率增大，可能导致部分语音被过滤</li></ul> 此参数为高级配置参数，调整可能显著影响识别效果，建议： <ul><li>调整前充分测试验证效果</li><li>根据实际音频环境小幅度调整（建议步长 0.1）</li></ul> `speech_noise_threshold`需要通过`RecognitionParam`实例的`parameter`方法或者`parameters`方法进行设置： 示例 13 请参见表格下方 示例 14 请参见表格下方                                                                                                                                                                                                                                                                                                                                                                 |
| `special_word_filter`            | `String`               | 否        | 指定在语音识别过程中需要处理的敏感词，并支持对不同敏感词设置不同的处理方式。详情请参见[敏感词过滤](/developer-guides/speech/asr-realtime#敏感词过滤)。 `special_word_filter`需要通过`RecognitionParam`实例的`parameter`方法或者`parameters`方法进行设置： 示例 15 请参见表格下方 示例 16 请参见表格下方                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `input`                          | `Map<String, Object>`  | 否        | 输入对象，用于传入对话上下文（context）。上下文用于辅助识别、提升专有词汇的识别准确率。使用方法详见[提升识别准确率](/developer-guides/speech/improve-recognition-accuracy)。 Map 中需包含 `context` 键，值为 `List<Map<String, Object>>` 类型的消息数组，每条消息包含以下字段： <ul><li>`role`（String，必选）：消息角色。`user` 表示前几轮用户语音的识别结果或领域相关的词表；`assistant` 表示前几轮大语言模型的回复内容。</li><li>`content`（List\<Map>，必选）：消息内容列表。每个元素包含 `type`（String，role 为 user 时填 `input_text`，role 为 assistant 时填 `text`）和 `text`（String，文本内容）。</li></ul> **提示：** 上下文消息（`input_text` 和 `text` 类型）各最多 5 条，超出时保留最近的 5 条。每轮上下文文本总长度不超过 400 个字符，超出部分从末尾截断。 **提示：** 携带上下文时，`context` 中的消息顺序有要求：上下文消息必须按对话轮次排列，每轮中 `user`（`input_text` 类型）必须在对应的 `assistant`（`text` 类型）之前。 **说明：** 使用该字段时，SDK版本不能低于2.22.23。 `input`通过`RecognitionParam`实例的`input`方法进行设置： 示例 17 请参见表格下方 |
| `apiKey`                         | `String`               | 否        | 用户API Key。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |

**示例 1（说明）**：

```java 通过parameter设置 expandable
Map<String, Integer> vocab = new HashMap<>();
vocab.put("张三", 5);
vocab.put("李四", 5);

RecognitionParam param = RecognitionParam.builder()
        .model("qwen-audio-3.1-asr-flash-streaming")
        .format("pcm")
        .sampleRate(16000)
        .parameter("vocabulary", vocab)
        .build();
```

**示例 2（说明）**：

```java 通过parameters设置 expandable
Map<String, Integer> vocab = new HashMap<>();
vocab.put("张三", 5);
vocab.put("李四", 5);

Map<String, Object> parameters = new HashMap<>();
parameters.put("vocabulary", vocab);

RecognitionParam param = RecognitionParam.builder()
        .model("qwen-audio-3.1-asr-flash-streaming")
        .format("pcm")
        .sampleRate(16000)
        .parameters(parameters)
        .build();
```

**示例 3（说明）**：

```java 通过parameter设置
RecognitionParam param = RecognitionParam.builder()
 .model("qwen-audio-3.1-asr-flash-streaming")
 .format("pcm")
 .sampleRate(16000)
 .parameter("max_sentence_silence", 800)
 .build();
```

**示例 4（说明）**：

```java 通过parameters设置
RecognitionParam param = RecognitionParam.builder()
 .model("qwen-audio-3.1-asr-flash-streaming")
 .format("pcm")
 .sampleRate(16000)
 .parameters(Collections.singletonMap("max_sentence_silence", 800))
 .build();
```

**示例 5（说明）**：

```java 通过parameter设置
RecognitionParam param = RecognitionParam.builder()
 .model("qwen-audio-3.1-asr-flash-streaming")
 .format("pcm")
 .sampleRate(16000)
 .parameter("multi_threshold_mode_enabled", true)
 .build();
```

**示例 6（说明）**：

```java 通过parameters设置
RecognitionParam param = RecognitionParam.builder()
 .model("qwen-audio-3.1-asr-flash-streaming")
 .format("pcm")
 .sampleRate(16000)
 .parameters(Collections.singletonMap("multi_threshold_mode_enabled", true))
 .build();
```

**示例 7（说明）**：

```java 通过parameter设置
RecognitionParam param = RecognitionParam.builder()
 .model("qwen-audio-3.1-asr-flash-streaming")
 .format("pcm")
 .sampleRate(16000)
 .parameter("punctuation_prediction_enabled", false)
 .build();
```

**示例 8（说明）**：

```java 通过parameters设置
RecognitionParam param = RecognitionParam.builder()
 .model("qwen-audio-3.1-asr-flash-streaming")
 .format("pcm")
 .sampleRate(16000)
 .parameters(Collections.singletonMap("punctuation_prediction_enabled", false))
 .build();
```

**示例 9（说明）**：

```java 通过parameter设置
RecognitionParam param = RecognitionParam.builder()
 .model("qwen-audio-3.1-asr-flash-streaming")
 .format("pcm")
 .sampleRate(16000)
 .parameter("heartbeat", true)
 .build();
```

**示例 10（说明）**：

```java 通过parameters设置
RecognitionParam param = RecognitionParam.builder()
 .model("qwen-audio-3.1-asr-flash-streaming")
 .format("pcm")
 .sampleRate(16000)
 .parameters(Collections.singletonMap("heartbeat", true))
 .build();
```

**示例 11（说明）**：

```java 通过parameter设置
RecognitionParam param = RecognitionParam.builder()
 .model("qwen-audio-3.1-asr-flash-streaming")
 .format("pcm")
 .sampleRate(16000)
 .parameter("language_hints", new String[]{"zh"})
 .build();
```

**示例 12（说明）**：

```java 通过parameters设置
RecognitionParam param = RecognitionParam.builder()
 .model("qwen-audio-3.1-asr-flash-streaming")
 .format("pcm")
 .sampleRate(16000)
 .parameters(Collections.singletonMap("language_hints", new String[]{"zh"}))
 .build();
```

**示例 13（说明）**：

```java 通过parameter设置
RecognitionParam param = RecognitionParam.builder()
 .model("qwen-audio-3.1-asr-flash-streaming")
 .format("pcm")
 .sampleRate(16000)
 .parameter("speech_noise_threshold", -0.5)
 .build();
```

**示例 14（说明）**：

```java 通过parameters设置
RecognitionParam param = RecognitionParam.builder()
 .model("qwen-audio-3.1-asr-flash-streaming")
 .format("pcm")
 .sampleRate(16000)
 .parameters(Collections.singletonMap("speech_noise_threshold", -0.5))
 .build();
```

**示例 15（说明）**：

```java 通过parameter设置 expandable
// 1. 构建最外层对象
JSONObject root = new JSONObject();
root.put("system_reserved_filter", true);

// 2. 构建“从结果中完全移除”的配置
JSONObject root1 = new JSONObject();
JSONArray array1 = new JSONArray();
array1.put("开始");
array1.put("进行");
root1.put("word_list", array1);

// 3. 构建“替换为等长 *”的配置
JSONObject root2 = new JSONObject();
JSONArray array2 = new JSONArray();
array2.put("测试");
root2.put("word_list", array2);

// 4. 组装
root.put("filter_with_empty", root1);
root.put("filter_with_signed", root2);

RecognitionParam param = RecognitionParam.builder()
 .model("qwen-audio-3.1-asr-flash-streaming")
 .format("pcm")
 .sampleRate(16000)
 .parameter("special_word_filter", root.toString())
 .build();
```

**示例 16（说明）**：

```java 通过parameters设置 expandable
// 1. 构建最外层对象
JSONObject root = new JSONObject();
root.put("system_reserved_filter", true);

// 2. 构建“从结果中完全移除”的配置
JSONObject root1 = new JSONObject();
JSONArray array1 = new JSONArray();
array1.put("开始");
array1.put("进行");
root1.put("word_list", array1);

// 3. 构建“替换为等长 *”的配置
JSONObject root2 = new JSONObject();
JSONArray array2 = new JSONArray();
array2.put("测试");
root2.put("word_list", array2);

// 4. 组装
root.put("filter_with_empty", root1);
root.put("filter_with_signed", root2);

RecognitionParam param = RecognitionParam.builder()
 .model("qwen-audio-3.1-asr-flash-streaming")
 .format("pcm")
 .sampleRate(16000)
 .parameters(Collections.singletonMap("special_word_filter", root.toString()))
 .build();
```

**示例 17（说明）**：

```java expandable
// 1. 构建 input 结构体
Map<String, Object> userContent = new HashMap<>();
userContent.put("type", "input_text");
userContent.put("text", "你好啊");

Map<String, Object> assistantContent = new HashMap<>();
assistantContent.put("type", "text");
assistantContent.put("text", "你好啊，我是通义千问，有什么可以帮助你的？");

Map<String, Object> userMessage = new HashMap<>();
userMessage.put("role", "user");
userMessage.put("content", Arrays.asList(userContent));

Map<String, Object> assistantMessage = new HashMap<>();
assistantMessage.put("role", "assistant");
assistantMessage.put("content", Arrays.asList(assistantContent));

Map<String, Object> input = new HashMap<>();
input.put("context", Arrays.asList(userMessage, assistantMessage));

// 2. 通过 input 方法传入
RecognitionParam param = RecognitionParam.builder()
 .model("qwen-audio-3.1-asr-flash-streaming")
 .format("pcm")
 .sampleRate(16000)
 .input(input)
 .build();
```

## 关键接口

### `Recognition`类

`Recognition`通过`import com.alibaba.dashscope.audio.asr.recognition.Recognition;`方式引入。它的关键接口如下：

| **接口/方法**    | **参数**                                                                                                                                         | **返回值**                       | **描述**                                                                                                           |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| 示例 1 请参见表格下方 | <ul> <li>`param`：请求参数</li> <li>`callback`：回调接口（ResultCallback）</li> </ul>                                                                      | 无                             | 基于回调形式的流式实时识别，该方法不会阻塞当前线程。                                                                                       |
| 示例 2 请参见表格下方 | <ul> <li>`param`：请求参数</li> <li>`file`：待识别音频文件</li> </ul>                                                                                       | 识别结果                          | 基于本地文件的非流式调用，该方法会阻塞当前线程直到全部音频读完，该方法要求所识别文件具有可读权限。                                                                |
| 示例 3 请参见表格下方 | <ul> <li>`param`：请求参数</li> <li>`audioFrame`：`Flowable<ByteBuffer>`实例</li> </ul>                                                                | `Flowable<RecognitionResult>` | 基于Flowable的流式实时识别。                                                                                               |
| 示例 4 请参见表格下方 | <ul> <li>`audioFrame`：二进制音频流，为`ByteBuffer`类型</li> </ul>                                                                                        | 无                             | 推送音频，每次推送的音频流不宜过大或过小，建议每包音频时长为100ms左右，大小在1KB\~16KB之间。 识别结果通过回调接口（ResultCallback）的onEvent方法获取。                    |
| 示例 5 请参见表格下方 | 无                                                                                                                                              | 无                             | 停止实时识别。 该方法会阻塞当前线程，直到回调实例`ResultCallback`的`onComplete`或者`onError`被调用之后才会解除对当前线程的阻塞。                              |
| 示例 6 请参见表格下方 | code: WebSocket关闭码（Close Code） reason：关闭原因 这两个参数可参考[The WebSocket Protocol](https://datatracker.ietf.org/doc/html/rfc6455#section-7.1.5)文档进行配置 | true                          | 在任务结束后，无论是否出现异常都需要关闭WebSocket连接，避免造成连接泄漏。关于如何复用连接提升效率请参考[高并发最佳实践](/developer-guides/speech/best-practices#java)。 |
| 示例 7 请参见表格下方 | 无                                                                                                                                              | requestId                     | 获取当前任务的requestId，在调用`call`、`streamingCall`开始新任务之后可以使用。 **说明：** 该方法自2.18.0版本及以后的SDK中才开始提供。                        |
| 示例 8 请参见表格下方 | 无                                                                                                                                              | 首包延迟                          | 获取首包延迟，从发送第一包音频到收到首包识别结果延迟，在任务完成后使用。 **说明：** 该方法自2.18.0版本及以后的SDK中才开始提供。                                          |
| 示例 9 请参见表格下方 | 无                                                                                                                                              | 尾包延迟                          | 获得尾包延迟，发送`stop`指令到最后一包识别结果下发耗时，在任务完成后使用。 **说明：** 该方法自2.18.0版本及以后的SDK中才开始提供。                                      |

**示例 1（接口/方法）**：

```java
public void call(RecognitionParam param, final ResultCallback<RecognitionResult> callback)
```

**示例 2（接口/方法）**：

```java
public String call(RecognitionParam param, File file)
```

**示例 3（接口/方法）**：

```java
public Flowable<RecognitionResult> streamCall(RecognitionParam param, Flowable<ByteBuffer> audioFrame)
```

**示例 4（接口/方法）**：

```java
public void sendAudioFrame(ByteBuffer audioFrame)
```

**示例 5（接口/方法）**：

```java
public void stop()
```

**示例 6（接口/方法）**：

```java
boolean getDuplexApi().close(int code, String reason)
```

**示例 7（接口/方法）**：

```java
public String getLastRequestId()
```

**示例 8（接口/方法）**：

```java
public long getFirstPackageDelay()
```

**示例 9（接口/方法）**：

```java
public long getLastPackageDelay()
```

### 回调接口（`ResultCallback`）

双向流式调用时，服务端会通过回调的方式，将关键流程信息和数据返回给客户端。您需要实现回调方法，处理服务端返回的信息或者数据。

回调方法的实现，通过继承抽象类`ResultCallback`完成，继承该抽象类时，您可以指定泛型为`RecognitionResult`。`RecognitionResult`封装了服务器返回的数据结构。

由于Java支持连接复用，因此没有`onClose`和`onOpen`。

```java expandable
ResultCallback<RecognitionResult> callback = new ResultCallback<RecognitionResult>() {
    @Override
    public void onEvent(RecognitionResult result) {
        System.out.println("RequestId为：" + result.getRequestId());
        // 在此实现处理语音识别结果的逻辑
    }

    @Override
    public void onComplete() {
        System.out.println("任务完成");
    }

    @Override
    public void onError(Exception e) {
        System.out.println("任务失败：" + e.getMessage());
    }
};
```

| **接口/方法**    | **参数**                                                                                                                             | **返回值** | **描述**       |
| ------------ | ---------------------------------------------------------------------------------------------------------------------------------- | ------- | ------------ |
| 示例 1 请参见表格下方 | `result`：[实时识别结果（RecognitionResult）](/api-reference/speech-recognition/qwen-audio-asr-streaming/java-sdk#实时识别结果-recognitionresult) | 无       | 当服务有回复时会被回调。 |
| 示例 2 请参见表格下方 | 无                                                                                                                                  | 无       | 任务完成后该接口被回调。 |
| 示例 3 请参见表格下方 | `e`：异常信息                                                                                                                           | 无       | 发生异常时该接口被回调。 |

**示例 1（接口/方法）**：

```java
public void onEvent(RecognitionResult result)
```

**示例 2（接口/方法）**：

```java
public void onComplete()
```

**示例 3（接口/方法）**：

```java
public void onError(Exception e)
```

## 响应结果

### 实时识别结果（`RecognitionResult`）

`RecognitionResult`代表一次实时识别的结果。

| **接口/方法**    | **参数** | **返回值**                                                                                             | **描述**              |
| ------------ | ------ | --------------------------------------------------------------------------------------------------- | ------------------- |
| 示例 1 请参见表格下方 | 无      | requestId                                                                                           | 获取requestId。        |
| 示例 2 请参见表格下方 | 无      | 是否是完整句子，即产生断句                                                                                       | 判断给定句子是否已经结束。       |
| 示例 3 请参见表格下方 | 无      | [单句信息（Sentence）](/api-reference/speech-recognition/qwen-audio-asr-streaming/java-sdk#单句信息-sentence) | 获取单句信息，包括时间戳和文本信息等。 |

**示例 1（接口/方法）**：

```java
public String getRequestId()
```

**示例 2（接口/方法）**：

```java
public boolean isSentenceEnd()
```

**示例 3（接口/方法）**：

```java
public Sentence getSentence()
```

### 单句信息（`Sentence`）

| **接口/方法**    | **参数** | **返回值**                                                                                                | **描述**    |
| ------------ | ------ | ------------------------------------------------------------------------------------------------------ | --------- |
| 示例 1 请参见表格下方 | 无      | 句子开始时间，单位为ms                                                                                           | 返回句子开始时间。 |
| 示例 2 请参见表格下方 | 无      | 句子结束时间，单位为ms                                                                                           | 返回句子结束时间。 |
| 示例 3 请参见表格下方 | 无      | 识别文本                                                                                                   | 返回识别文本。   |
| 示例 4 请参见表格下方 | 无      | [字时间戳信息（Word）](/api-reference/speech-recognition/qwen-audio-asr-streaming/java-sdk#字时间戳信息-word)的List集合 | 返回字时间戳信息。 |

**示例 1（接口/方法）**：

```java
public Long getBeginTime()
```

**示例 2（接口/方法）**：

```java
public Long getEndTime()
```

**示例 3（接口/方法）**：

```java
public String getText()
```

**示例 4（接口/方法）**：

```java
public List<Word> getWords()
```

### 字时间戳信息（`Word`）

| **接口/方法**    | **参数** | **返回值**     | **描述**   |
| ------------ | ------ | ----------- | -------- |
| 示例 1 请参见表格下方 | 无      | 字开始时间，单位为ms | 返回字开始时间。 |
| 示例 2 请参见表格下方 | 无      | 字结束时间，单位为ms | 返回字结束时间。 |
| 示例 3 请参见表格下方 | 无      | 字           | 返回识别的字。  |
| 示例 4 请参见表格下方 | 无      | 标点          | 返回标点。    |

**示例 1（接口/方法）**：

```java
public long getBeginTime()
```

**示例 2（接口/方法）**：

```java
public long getEndTime()
```

**示例 3（接口/方法）**：

```java
public String getText()
```

**示例 4（接口/方法）**：

```java
public String getPunctuation()
```

## 错误码

如遇报错问题，请参见[错误码](/api-reference/preparation/error-messages)进行排查。

若问题仍未解决，可加入[语音 SDK 示例仓库](https://github.com/aliyun/alibabacloud-bailian-speech-demo)中列出的开发者群反馈问题，并提供Request ID，以便进一步排查问题。

## 常见问题

### 功能特性

#### Q：在长时间静默的情况下，如何保持与服务端长连接？

将请求参数`heartbeat`设置为true，并持续向服务端发送静音音频。

静音音频指的是在音频文件或数据流中没有声音信号的内容。静音音频可以通过多种方法生成，例如使用音频编辑软件如Audacity或Adobe Audition，或者通过命令行工具如FFmpeg。

#### Q：如何将音频格式转换为满足要求的格式？

可使用[FFmpeg工具](https://ffmpeg.en.lo4d.com/download)，更多用法请参见FFmpeg官网。

```bash expandable
# 基础转换命令（万能模板）
# -i，作用：输入文件路径，常用值示例：audio.wav
# -c:a，作用：音频编码器，常用值示例：aac, libmp3lame, pcm_s16le
# -b:a，作用：比特率（音质控制），常用值示例：192k, 320k
# -ar，作用：采样率，常用值示例：44100 (CD), 48000, 16000
# -ac，作用：声道数，常用值示例：1(单声道), 2(立体声)
# -y，作用：覆盖已存在文件(无需值)
ffmpeg -i input_audio.ext -c:a 编码器名 -b:a 比特率 -ar 采样率 -ac 声道数 output.ext

# 例如：WAV → MP3（保持原始质量）
ffmpeg -i input.wav -c:a libmp3lame -q:a 0 output.mp3
# 例如：MP3 → WAV（16bit PCM标准格式）
ffmpeg -i input.mp3 -c:a pcm_s16le -ar 44100 -ac 2 output.wav
# 例如：M4A → AAC（提取/转换苹果音频）
ffmpeg -i input.m4a -c:a copy output.aac  # 直接提取不重编码
ffmpeg -i input.m4a -c:a aac -b:a 256k output.aac  # 重编码提高质量
# 例如：FLAC无损 → Opus（高压缩）
ffmpeg -i input.flac -c:a libopus -b:a 128k -vbr on output.opus
```

#### Q：如何识别本地文件（录音文件）？

识别本地文件有两种方式：

- 直接传入本地文件路径：此种方式在最终识别结束后获取完整识别结果，不适合即时反馈的场景。

  参见非流式调用，在Recognition类的`call`方法中传入文件路径对录音文件直接进行识别。

- 将本地文件转成二进制流进行识别：此种方式一边识别文件一边流式获取识别结果，适合即时反馈的场景。

  - 参见双向流式调用：基于回调，通过Recognition类的`sendAudioFrame`方法向服务端发送二进制流对其进行识别。
  - 参见双向流式调用：基于Flowable，通过Recognition类的`streamCall`方法向服务端发送二进制流对其进行识别。

### 故障排查

#### Q：无法识别语音（无识别结果）是什么原因？

1. 请检查请求参数中的音频格式（`format`）和采样率（`sampleRate`/`sample_rate`）设置是否正确且符合参数约束。以下为常见错误示例：

   - 音频文件扩展名为 .wav，但实际为 MP3 格式，而请求参数 `format` 设置为 mp3（参数设置错误）。
   - 音频采样率为 3600Hz，但请求参数 `sampleRate`/`sample_rate` 设置为 48000（参数设置错误）。

   可以使用[ffprobe](https://ffmpeg.org/ffprobe.html)工具获取音频的容器、编码、采样率、声道等信息：

```bash
ffprobe -v error -show_entries format=format_name -show_entries stream=codec_name,sample_rate,channels -of default=noprint_wrappers=1 input.xxx
```

2. 请检查`language_hints`设置的语言是否与音频实际语言一致。

   例如：音频实际为中文，但`language_hints`设置为`en`（英文）。

3. 若以上检查均无问题，可通过定制热词提升对特定词语的识别效果。
