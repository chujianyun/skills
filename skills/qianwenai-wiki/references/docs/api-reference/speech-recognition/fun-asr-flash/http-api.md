> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 非实时语音识别（Fun-ASR-Flash）HTTP API

> 本文介绍Fun-ASR-Flash非实时语音识别HTTP API的参数和接口细节。

关于支持的音频格式、文件大小限制、时长限制等输入要求，请参见[音频规格](/developer-guides/speech/speech-to-text-models#音频规格)。

## 接口地址

`POST https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation`

## 请求头

| **参数**          | **类型** | **是否必选** | **说明**                                                                                                     |
| --------------- | ------ | -------- | ---------------------------------------------------------------------------------------------------------- |
| Authorization   | string | 是        | 鉴权令牌，格式为`Bearer $DASHSCOPE_API_KEY`，使用时将"`$DASHSCOPE_API_KEY`"替换为实际的API Key。                               |
| Content-Type    | string | 是        | 请求参数的媒体类型，固定为`application/json`。                                                                           |
| X-DashScope-SSE | string | 否        | 用于控制是否以SSE流式方式返回结果。设置为`enable`时开启SSE流式返回模式。仅当音频时长不少于1分钟时，服务端才会分多次返回中间识别结果和最终结果；设置为`disable`或不传该参数则仅返回最终结果。 |

## 请求参数

<Tabs>
  <Tab title="非流式">
    ```bash expandable
    curl --location --request POST 'https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation' \
         --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
         --header "Content-Type: application/json" \
         --header "X-DashScope-SSE: disable" \
         --data '{
        "model": "fun-asr-flash-2026-06-15",
        "input": {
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
            ]
        },
        "parameters": {
            "format": "wav",
            "sample_rate": "16000"
        }
    }'
    ```
  </Tab>

  <Tab title="流式">
    ```bash expandable
    curl --location --request POST 'https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation' \
         --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
         --header "Content-Type: application/json" \
         --header "X-DashScope-SSE: enable" \
         --data '{
        "model": "fun-asr-flash-2026-06-15",
        "input": {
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
            ]
        },
        "parameters": {
            "format": "wav",
            "sample_rate": "16000"
        }
    }'
    ```
  </Tab>

  <Tab title="携带上下文-非流式">
    ```bash expandable
    curl --location --request POST 'https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation' \
         --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
         --header "Content-Type: application/json" \
         --header "X-DashScope-SSE: disable" \
         --data '{
        "model": "fun-asr-flash-2026-06-15",
        "input": {
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "input_text",
                            "text": "你好啊"
                        }
                    ]
                },
                {
                    "role": "assistant",
                    "content": [
                        {
                            "type": "text",
                            "text": "你好啊，我是通义千问，有什么可以帮助你的？"
                        }
                    ]
                },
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
            ]
        },
        "parameters": {
            "format": "wav",
            "sample_rate": "16000"
        }
    }'
    ```
  </Tab>

  <Tab title="携带上下文-流式">
    ```bash expandable
    curl --location --request POST 'https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation' \
         --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
         --header "Content-Type: application/json" \
         --header "X-DashScope-SSE: enable" \
         --data '{
        "model": "fun-asr-flash-2026-06-15",
        "input": {
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "input_text",
                            "text": "你好啊"
                        }
                    ]
                },
                {
                    "role": "assistant",
                    "content": [
                        {
                            "type": "text",
                            "text": "你好啊，我是通义千问，有什么可以帮助你的？"
                        }
                    ]
                },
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
            ]
        },
        "parameters": {
            "format": "wav",
            "sample_rate": "16000"
        }
    }'
    ```
  </Tab>

  <Tab title="Base64">
    可输入Base64编码数据（[Data URL](https://www.rfc-editor.org/rfc/rfc2397)），格式为：`data:<mediatype>;base64,<data>`。 <ul><li>`<mediatype>`：MIME类型</li></ul> 因音频格式而异，例如： <ul><li>WAV：`audio/wav`</li><li>MP3：`audio/mpeg`</li><li>`<data>`：音频转成的Base64编码的字符串</li></ul> Base64 编码会增大数据体积，音频文件的大小和时长限制请参见[音频规格](/developer-guides/speech/speech-to-text-models#音频规格)。 <ul><li>示例：`data:audio/wav;base64,SUQzBAAAAAAAI1RTU0UAAAAPAAADTGF2ZjU4LjI5LjEwMAAAAAAAAAAAAAAA//PAxABQ/BXRbMPe4IQAhl9`</li></ul>

    <CodeGroup dropdown>
      ```python
      import base64, pathlib

      # 请替换为自己的音频文件路径，确保其符合音频要求
      file_path = pathlib.Path("{YOUR_AUDIO_FILE}")
      base64_str = base64.b64encode(file_path.read_bytes()).decode()
      data_uri = f"data:audio/mpeg;base64,{base64_str}"
      ```

      ```java
      import java.nio.file.*;
      import java.util.Base64;

      public class Main {
          /**
           * 请替换为自己的音频文件路径，确保其符合音频要求
           */
          public static String toDataUrl(String filePath) throws Exception {
              byte[] bytes = Files.readAllBytes(Paths.get(filePath));
              String encoded = Base64.getEncoder().encodeToString(bytes);
              return "data:audio/mpeg;base64," + encoded;
          }

          public static void main(String[] args) throws Exception {
              System.out.println(toDataUrl("{YOUR_AUDIO_FILE}"));
          }
      }
      ```
    </CodeGroup>

    ```python expandable
    import base64, pathlib
    import os
    import requests

    # 请替换为自己的音频文件路径，确保其符合音频要求
    file_path = pathlib.Path("{YOUR_AUDIO_FILE}")
    base64_str = base64.b64encode(file_path.read_bytes()).decode()
    data_uri = f"data:audio/wav;base64,{base64_str}"

    url = "https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation"

    headers = {
        "Authorization": f"Bearer {os.environ['DASHSCOPE_API_KEY']}",
        "Content-Type": "application/json",
        "X-DashScope-SSE": "disable",
    }

    payload = {
        "model": "fun-asr-flash-2026-06-15",
        "input": {
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "input_audio",
                            "input_audio": {
                                "data": data_uri,
                            },
                        }
                    ],
                }
            ]
        },
        "parameters": {
            "format": "wav",
            "sample_rate": "16000",
        },
    }

    response = requests.post(url, headers=headers, json=payload)
    print(response.status_code)
    print(response.json())
    ```
  </Tab>
</Tabs>

| **参数**                                   | **类型**         | **说明**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| ---------------------------------------- | -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| model                                    | string         | **（必选）** 模型名称。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| input                                    | object         | **（必选）** 输入信息。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| input.messages                           | array(object)  | **（必选）** 消息列表。包含当前待识别的音频，以及可选的对话上下文（用于提升识别效果）。 **提示：** 上下文功能用于提升专有词汇的识别准确率，使用方法详见[上下文增强](/developer-guides/speech/improve-recognition-accuracy#ctx_enhance_h2)。 **约束**：上下文消息（`input_text` 和 `text` 类型）各最多 5 条，超出时保留最近的 5 条。每轮上下文文本总长度（`user` 和 `assistant` 的 `text` 字段长度之和）不超过 400 个字符（按字符数计算，每个字符计为 1），超出部分从末尾截断。 **提示：** 携带上下文时，`messages` 中的消息顺序有要求：上下文消息必须按对话轮次排列，每轮中 `user`（`input_text` 类型）必须在对应的 `assistant`（`text` 类型）之前；包含 `input_audio` 的 `user` 消息必须放在 `messages` 数组的最后。                                                                     |
| input.messages.role                      | string         | **（必选）** 消息角色。取值范围： <ul><li>`user`（必选）：用户消息。type为`input_audio`时表示当前待识别的音频；type为`input_text`时表示前几轮的识别结果或领域相关的词表（可选，上下文）。</li><li>`assistant`（可选，上下文）：前几轮大语言模型的回复内容。</li></ul>                                                                                                                                                                                                                                                                                                                                                                            |
| input.messages.content                   | array(object)  | **（必选）** 消息内容列表。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| input.messages.content.type              | string         | **（必选）** 内容类型。每个请求至少需要一条`input_audio`类型的消息。取值范围： <ul><li>`input_audio`（必选）：当前待识别的音频输入（role为user），需同时传入`input_audio`对象。</li><li>`input_text`（可选，上下文）：前几轮用户语音的识别结果或领域相关的词表（role为user），需同时传入`text`字段。</li><li>`text`（可选，上下文）：前几轮大语言模型的回复内容（role为assistant），需同时传入`text`字段。</li></ul>                                                                                                                                                                                                                                                                        |
| input.messages.content.input\_audio      | object         | **（条件必选）** 当`type`为`input_audio`时必填。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| input.messages.content.input\_audio.data | string         | **（必选）** 待识别音频数据。关于支持的音频格式、文件大小限制、时长限制等输入要求，请参见[音频规格](/developer-guides/speech/speech-to-text-models#音频规格)。支持以下两种方式： <ul><li>**音频文件URL**：直接传入可公开访问的音频文件地址。</li><li>**Base64 Data URI**：采用Data URI格式传入Base64编码的音频数据，值由`data:{MIME_TYPE};base64,`前缀与Base64编码的音频数据拼接而成。支持的MIME类型包括`audio/wav`、`audio/mp3`等。</li></ul> 示例（URL方式）：`https://example.com/audio/sample.wav` 示例（Base64方式）：`data:audio/wav;base64,{BASE64_ENCODED_DATA}`                                                                                                                          |
| input.messages.content.text              | string         | **（条件必选）** 当`type`为`input_text`时，填入前几轮用户语音的识别结果或领域相关的词表；当`type`为`text`时，填入前几轮大语言模型的回复内容。文本按字符数计算，每个字符计为 1。每轮上下文中所有消息的 `text` 字段长度之和不超过 400 个字符，超出部分从末尾截断。                                                                                                                                                                                                                                                                                                                                                                                               |
| parameters                               | object         | **（必选）** 模型参数。 **说明：** 润色顺滑功能默认关闭，**暂未开放。** 润色顺滑：模型在识别语音的同时，自动清理无意义语气词和口吃重复，处理说话过程中的自我纠正，理顺口语表达，并规范标点与文本格式。输出结果更加简洁、流畅、易读，同时尽可能保留用户的最终意图和关键信息。                                                                                                                                                                                                                                                                                                                                                                                                          |
| parameters.format                        | string         | **（必选）** 音频格式。根据实际音频格式填写，支持`wav`、`mp3`、`opus`等。详情请参见[音频规格](/developer-guides/speech/speech-to-text-models#音频规格)。                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| parameters.sample\_rate                  | string         | （可选） 音频采样率，单位Hz。例如`16000`表示16kHz采样率。详情请参见[音频规格](/developer-guides/speech/speech-to-text-models#音频规格)。                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| parameters.vocabulary\_id                | string         | （可选） 预编译热词列表 ID。 需预先调用创建热词列表接口生成，识别时传入该 ID 即可使用列表中的热词。 适用于词汇已知且相对稳定、需要跨请求复用同一词表的场景。 使用方法请参见[预编译热词](/developer-guides/speech/improve-recognition-accuracy#预编译热词)。                                                                                                                                                                                                                                                                                                                                                                                        |
| parameters.language\_hints               | array\[string] | （可选） 设置待识别语言代码。如果无法提前确定语种，可不设置，模型会自动识别语种。 最多支持设置 1 个值，超出时仅前 1 个生效。 <ul><li>zh: 中文</li><li>en: 英文</li><li>ja: 日语</li><li>ko：韩语</li><li>vi：越南语</li><li>th：泰语</li><li>id：印尼语</li><li>ms：马来语</li><li>tl：菲律宾语</li><li>hi：印地语</li><li>ar：阿拉伯语</li><li>fr：法语</li><li>de：德语</li><li>es：西班牙语</li><li>pt：葡萄牙语</li><li>ru：俄语</li><li>it：意大利语</li><li>nl：荷兰语</li><li>sv：瑞典语</li><li>da：丹麦语</li><li>fi：芬兰语</li><li>no：挪威语</li><li>el：希腊语</li><li>pl：波兰语</li><li>cs：捷克语</li><li>hu：匈牙利语</li><li>ro：罗马尼亚语</li><li>bg：保加利亚语</li><li>hr：克罗地亚语</li><li>sk：斯洛伐克语</li></ul> |

## 响应参数

<Tabs>
  <Tab title="非流式">
    ```json
    {
        "output": {
            "sentence": {
                "begin_time": 760,
                "channel_id": 0,
                "end_time": 3800,
                "sentence_end": true,
                "sentence_id": 1,
                "text": "Hello World，这里是阿里巴巴语音实验室。",
                "words": [
                    {"begin_time": 760, "end_time": 1040, "fixed": true, "punctuation": "", "text": "Hello"},
                    {"begin_time": 1040, "end_time": 1240, "fixed": true, "punctuation": "，", "text": " World"},
                    {"begin_time": 1360, "end_time": 1880, "fixed": true, "punctuation": "", "text": "这里是"},
                    {"begin_time": 1880, "end_time": 2520, "fixed": true, "punctuation": "", "text": "阿里巴巴"},
                    {"begin_time": 2520, "end_time": 2840, "fixed": true, "punctuation": "", "text": "语音"},
                    {"begin_time": 2840, "end_time": 3800, "fixed": true, "punctuation": "。", "text": "实验室"}
                ]
            },
            "text": "Hello World，这里是阿里巴巴语音实验室。"
        },
        "usage": {
            "duration": 4
        },
        "request_id": "40e0734d-096f-9ae3-86c1-a8c013287561"
    }
    ```
  </Tab>

  <Tab title="流式">
    SSE 流式响应的事件格式如下：

    ```plaintext
    id:{序列号}
    event:result
    :HTTP_STATUS/200
    data:{JSON数据}
    ```

    返回示例：

    ```plaintext
    id:1
    event:result
    :HTTP_STATUS/200
    data:{"output":{"sentence":{"sentence_id":1,"sentence_end":true,"end_time":3800,"words":[{"end_time":1040,"punctuation":"","begin_time":760,"fixed":true,"text":"Hello"},{"end_time":1240,"punctuation":"，","begin_time":1040,"fixed":true,"text":" World"},{"end_time":1880,"punctuation":"","begin_time":1360,"fixed":true,"text":"这里是"},{"end_time":2520,"punctuation":"","begin_time":1880,"fixed":true,"text":"阿里巴巴"},{"end_time":2840,"punctuation":"","begin_time":2520,"fixed":true,"text":"语音"},{"end_time":3800,"punctuation":"。","begin_time":2840,"fixed":true,"text":"实验室"}],"begin_time":760,"text":"Hello World，这里是阿里巴巴语音实验室。","channel_id":0},"text":"Hello World，这里是阿里巴巴语音实验室。"},"usage":{"duration":4},"request_id":"fc1582e4-935c-9fc2-a482-a98bf43daa69"}
    ```
  </Tab>
</Tabs>

| **参数**                            | **类型**  | **说明**                                  |
| --------------------------------- | ------- | --------------------------------------- |
| request\_id                       | string  | 本次请求的唯一标识。                              |
| output                            | object  | 输出结果。                                   |
| output.text                       | string  | 当前累积的完整识别文本。                            |
| output.sentence                   | object  | 当前句子的详细信息。                              |
| output.sentence.sentence\_id      | integer | 句子编号，从1开始。                              |
| output.sentence.sentence\_end     | boolean | 是否为该句的最终结果。为`true`时表示该句识别完成。            |
| output.sentence.begin\_time       | integer | 句子开始时间，单位毫秒。                            |
| output.sentence.end\_time         | integer | 句子结束时间，单位毫秒。仅在`sentence_end`为`true`时返回。 |
| output.sentence.text              | string  | 当前句子的识别文本。                              |
| output.sentence.channel\_id       | integer | 声道编号，从0开始。                              |
| output.sentence.words             | array   | 词级别时间戳列表。                               |
| output.sentence.words.text        | string  | 词文本。                                    |
| output.sentence.words.begin\_time | integer | 词开始时间，单位毫秒。                             |
| output.sentence.words.end\_time   | integer | 词结束时间，单位毫秒。                             |
| output.sentence.words.punctuation | string  | 词后的标点符号。无标点时为空字符串。                      |
| output.sentence.words.fixed       | boolean | 词是否已稳定。`false`表示后续事件中该词的时间戳可能调整。        |
| usage                             | object  | 用量信息。仅在`sentence_end`为`true`时返回。        |
| usage.duration                    | integer | 已处理的音频时长，单位秒。                           |

## SSE 流式结果处理逻辑

在流式模式下，客户端需关注以下处理要点：

1. 每收到一个SSE事件，解析`data`字段中的JSON。
2. 通过 `output.sentence.sentence_end` 判断当前句子是否结束：当该值为`true`时，该句识别完成，词级时间戳已稳定，可作为最终结果使用；当该值为`false`时，识别仍在进行中，文本和时间戳可能在后续事件中更新。
3. `usage` 信息仅在句子结束事件中返回，包含音频处理时长。
