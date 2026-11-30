> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 结构化输出

> 让模型稳定返回合法 JSON，并可通过 JSON Schema 精确约束输出结构

执行信息抽取或结构化数据生成任务时，模型可能返回多余文本（如 ` ```json ` 包裹符），导致下游解析失败。开启结构化输出可确保模型输出标准格式的 JSON 字符串；使用 JSON Schema 模式还能精确控制输出的结构和类型，无需额外校验或重试。

## 两种模式

| 特性                   | JSON Object 模式                    | JSON Schema 模式                                                  |
| -------------------- | --------------------------------- | --------------------------------------------------------------- |
| 输出合法 JSON            | 是                                 | 是                                                               |
| 严格遵循 Schema          | 否                                 | 是                                                               |
| 支持模型                 | 千问大部分模型、Kimi、GLM、DeepSeek、Stepfun | 仅支持部分模型                                                         |
| `response_format` 设置 | `{"type": "json_object"}`         | `{"type": "json_schema", "json_schema": {..., "strict": true}}` |
| 提示词要求                | 必须包含 "JSON"                       | 建议明确说明                                                          |
| 适用场景                 | 灵活的 JSON 输出                       | 精确的结构验证                                                         |

**JSON Object 模式**：确保输出为标准格式的 JSON 字符串，但不保证符合特定结构。使用方式：

1. 将请求体中的 `response_format` 参数设置为 `{"type": "json_object"}`。
2. System Message 或 User Message 中包含 "JSON" 关键词（不区分大小写），否则会报错：`'messages' must contain the word 'json' in some form, to use 'response_format' of type 'json_object'.`

**JSON Schema 模式**：确保输出内容为指定的结构。将 `response_format` 设置为 `{"type": "json_schema", "json_schema": {..., "strict": true}}`。

> 以上参数适用于 Chat Completions API。如果使用 Responses API，请改为设置 `text.format`，取值格式相同，示例见下文。JSON Object 模式下，Responses API 同样要求提示词包含 "JSON" 关键词，否则返回 400 错误。

<Note>
  JSON Schema 模式下，提示词无需包含 "JSON" 关键词。
</Note>

## 支持的模型 <span id="7a8e438e89xeq" />

### JSON Object

<Accordion title="展开查看完整模型列表">
  #### 千问

  **文本生成模型**

  - **千问 Max**：Qwen4-Max（`qwen4-max`）、Qwen3.8-Max 系列、Qwen3.7-Max 系列
  - **千问 Max**（非思考模式）：Qwen3.6-Max 系列、Qwen3-Max 系列、Qwen-Max 系列
  - **千问 Plus**：Qwen3.7-Plus 系列
  - **千问 Plus**（非思考模式）：Qwen3.6-Plus 系列、Qwen3.5-Plus 系列、Qwen-Plus 系列
  - **千问 Flash**：Qwen3.8-Flash 系列、Qwen3.7-Flash 系列
  - **千问 Flash**（非思考模式）：Qwen3.6-Flash 系列、Qwen3.5-Flash 系列、Qwen-Flash 系列
  - **千问 Coder**：Qwen3-Coder 系列
  - **千问 Long**：Qwen-Long 系列
  - **开源系列**：Qwen3.8 开源系列
  - **开源系列**（非思考模式）：Qwen3.6 开源系列、Qwen3.5 开源系列、Qwen3 开源系列
  - **开源系列**：Qwen3-Coder 开源系列、Qwen2.5 开源系列（不含 math 与 coder 模型）

  **多模态模型**（非思考模式）

  - **千问 VL**：Qwen3-VL-Plus 系列
  - **千问 Omni**：Qwen3.8-Omni-Flash、Qwen3.5-Omni-Plus 系列
  - **开源系列**：Qwen3-VL 开源系列

  #### Kimi

  **千问AI平台部署**

  - `kimi-k3.1-pro`
  - `kimi-k3`

  **月之暗面部署**

  - `kimi/kimi-k3.1-pro`、`kimi/kimi-k3.1-pro-highspeed`、`kimi/kimi-k3`、`kimi/kimi-k2.7-code-highspeed`、`kimi/kimi-k2.7-code`、`kimi/kimi-k2.6`、`kimi/kimi-k2.5`

  #### DeepSeek

  **千问AI平台部署**

  - `deepseek-v4.1-flash`、`deepseek-v4.1-flash-1017`、`deepseek-v4-pro-0813`、`deepseek-v4-pro`、`deepseek-v4-flash-0731`

  **快手万擎部署**

  - `vanchin/deepseek-v3.2-think`、`vanchin/deepseek-v3`、`vanchin/deepseek-ocr`

  #### GLM

  - `glm-5.1`、`glm-5.2`
  - 非思考模式：`glm-5`

  #### Stepfun

  - 仅思考模式：`stepfun/step-3.7-flash`、`stepfun/step-5-preview`

  #### Ling

  - `antdigital/Ling-3.1-flash`

  #### Xing

  - `Xing/Xing4.1-Preview`
</Accordion>

<Note>
  标注为"非思考模式"的模型，仅在非思考模式下支持结构化输出。
</Note>

### JSON Schema

Qwen3.7-Plus 系列、Qwen3.7-Flash 系列、Qwen3.7-Max 系列、Qwen4-Max（`qwen4-max`）、Qwen3.8-Max 系列、Qwen3.8-Flash 系列，以及 DeepSeek：`deepseek-v4.1-flash`、`deepseek-v4.1-flash-1017`、`deepseek-v4-pro`。

千问AI平台部署的 `deepseek-v4.1-flash`、`deepseek-v4.1-flash-1017`：OpenAI 兼容 Chat Completions API 支持 JSON Schema 模式，思考模式与非思考模式均支持。

## 快速开始

以从个人简介中抽取信息为例，演示 JSON Object 模式的基本用法。

> JSON Object 模式不保证键名与字段类型稳定，不同提示词或不同次调用的返回结果可能存在差异。如需固定结构，请使用 JSON Schema 模式。

<Info>
  调用前需先[获取 API Key](/api-reference/preparation/api-key) 并[配置到环境变量](/api-reference/preparation/export-api-key-env)。通过 OpenAI SDK 或 DashScope SDK 调用还需[安装 SDK](/api-reference/preparation/install-sdk)。
</Info>

<Tabs>
  <Tab title="OpenAI 兼容">
    <CodeGroup>
      ```python Python {16}
      from openai import OpenAI
      import os

      client = OpenAI(
        # 若没有配置环境变量，请将下行替换为：api_key="sk-xxx"
        api_key=os.getenv("DASHSCOPE_API_KEY"),
        base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
      )

      completion = client.chat.completions.create(
        model="qwen3.8-max",
        messages=[
          {"role": "system", "content": "请抽取用户的姓名与年龄信息，以JSON格式返回，键名使用 name 和 age"},
          {"role": "user", "content": "大家好，我叫刘五，今年34岁，邮箱是liuwu@example.com，平时喜欢打篮球和旅游"},
        ],
        response_format={"type": "json_object"},
      )
      json_string = completion.choices[0].message.content
      print(json_string)
      ```

      ```javascript Node.js {15}
      import OpenAI from "openai";

      const openai = new OpenAI({
        // 若没有配置环境变量，请将下行替换为：apiKey: "sk-xxx"
        apiKey: process.env.DASHSCOPE_API_KEY,
        baseURL: "https://maas.qianwenaiapi.com/compatible-mode/v1"
      });

      const completion = await openai.chat.completions.create({
        model: "qwen4-max",
        messages: [
          { role: "system", content: "请抽取用户的姓名与年龄信息，以JSON格式返回，键名使用 name 和 age" },
          { role: "user", content: "大家好，我叫刘五，今年34岁，邮箱是liuwu@example.com，平时喜欢打篮球和旅游" }
        ],
        response_format: { type: "json_object" }
      });
      const jsonString = completion.choices[0].message.content;
      console.log(jsonString);
      ```

      ```bash curl {10}
      curl -X POST https://maas.qianwenaiapi.com/compatible-mode/v1/chat/completions \
      -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
      -H "Content-Type: application/json" \
      -d '{
        "model": "qwen4-max",
        "messages": [
          {"role": "system", "content": "请抽取用户的姓名与年龄信息，以JSON格式返回，键名使用 name 和 age"},
          {"role": "user", "content": "大家好，我叫刘五，今年34岁，邮箱是liuwu@example.com，平时喜欢打篮球和旅游"}
        ],
        "response_format": {"type": "json_object"}
      }'
      ```
    </CodeGroup>

    SDK 返回结果：

    ```json
    {
      "name": "刘五",
      "age": 34
    }
    ```

    <Accordion title="curl 完整响应">
      以下为 `qwen3.8-max` 的历史返回示例，用于说明响应字段。

      ```json
      {
        "choices": [
          {
            "message": {
              "role": "assistant",
              "content": "{\"name\":\"刘五\",\"age\":34}"
            },
            "finish_reason": "stop",
            "index": 0,
            "logprobs": null
          }
        ],
        "object": "chat.completion",
        "usage": {
          "prompt_tokens": 207,
          "completion_tokens": 20,
          "total_tokens": 227,
          "prompt_tokens_details": {
            "cached_tokens": 0
          }
        },
        "created": 1756455080,
        "system_fingerprint": null,
        "model": "qwen3.8-max",
        "id": "chatcmpl-624b665b-fb93-99e7-9ebd-bb6d86d314d2"
      }
      ```
    </Accordion>
  </Tab>

  <Tab title="OpenAI 兼容 - Responses">
    <CodeGroup>
      ```python Python {13}
      from openai import OpenAI
      import os

      client = OpenAI(
        # 若没有配置环境变量，请将下行替换为：api_key="sk-xxx"
        api_key=os.getenv("DASHSCOPE_API_KEY"),
        base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
      )

      response = client.responses.create(
        model="qwen3.8-max",
        input="大家好，我叫刘五，今年34岁，邮箱是liuwu@example.com，平时喜欢打篮球和旅游。请抽取姓名与年龄信息，以JSON格式返回",
        text={"format": {"type": "json_object"}},
      )

      print(response.output_text)
      ```

      ```javascript Node.js {12}
      import OpenAI from "openai";

      const openai = new OpenAI({
        // 若没有配置环境变量，请将下行替换为：apiKey: "sk-xxx"
        apiKey: process.env.DASHSCOPE_API_KEY,
        baseURL: "https://maas.qianwenaiapi.com/compatible-mode/v1"
      });

      const response = await openai.responses.create({
        model: "qwen4-max",
        input: "大家好，我叫刘五，今年34岁，邮箱是liuwu@example.com，平时喜欢打篮球和旅游。请抽取姓名与年龄信息，以JSON格式返回",
        text: { format: { type: "json_object" } }
      });

      console.log(response.output_text);
      ```

      ```bash curl
      curl -X POST https://maas.qianwenaiapi.com/compatible-mode/v1/responses \
      -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
      -H "Content-Type: application/json" \
      -d '{
        "model": "qwen4-max",
        "input": "大家好，我叫刘五，今年34岁，邮箱是liuwu@example.com，平时喜欢打篮球和旅游。请抽取姓名与年龄信息，以JSON格式返回",
        "text": {
          "format": {
            "type": "json_object"
          }
        }
      }'
      ```
    </CodeGroup>

    SDK 返回结果：

    ```json
    {"姓名": "刘五", "年龄": 34}
    ```

    参数详情参见 [Responses API](/api-reference/chat/openai-responses)。
  </Tab>

  <Tab title="DashScope">
    <CodeGroup>
      ```python Python {18}
      import os
      import dashscope

      client = dashscope.Client(
        # 若没有配置环境变量，请将下行替换为：api_key="sk-xxx"
        api_key=os.getenv('DASHSCOPE_API_KEY'),
        base_url="https://maas.qianwenaiapi.com/api/v1",
      )

      messages = [
        {"role": "system", "content": [{"text": "请抽取用户的姓名与年龄信息，以JSON格式返回，键名使用 name 和 age"}]},
        {"role": "user", "content": [{"text": "大家好，我叫刘五，今年34岁，邮箱是liuwu@example.com，平时喜欢打篮球和旅游"}]},
      ]

      response = client.multimodal.chat.create(
        model="qwen3.8-max",
        messages=messages,
        response_format={'type': 'json_object'},
      )
      json_string = response.choices[0].message.content
      print(json_string)
      ```

      ```java Java {35}
      // DashScope Java SDK 版本需要不低于 2.21.4
      import java.util.Arrays;
      import java.util.Collections;
      import com.alibaba.dashscope.aigc.multimodalconversation.MultiModalConversation;
      import com.alibaba.dashscope.aigc.multimodalconversation.MultiModalConversationParam;
      import com.alibaba.dashscope.aigc.multimodalconversation.MultiModalConversationResult;
      import com.alibaba.dashscope.common.MultiModalMessage;
      import com.alibaba.dashscope.common.Role;
      import com.alibaba.dashscope.common.ResponseFormat;
      import com.alibaba.dashscope.exception.ApiException;
      import com.alibaba.dashscope.exception.NoApiKeyException;
      import com.alibaba.dashscope.exception.UploadFileException;
      import com.alibaba.dashscope.utils.Constants;

      public class Main {
        static {
          Constants.baseHttpApiUrl = "https://maas.qianwenaiapi.com/api/v1";
        }

        public static void simpleMultiModalConversationCall()
            throws ApiException, NoApiKeyException, UploadFileException {
          MultiModalConversation conv = new MultiModalConversation();
          MultiModalMessage systemMessage = MultiModalMessage.builder().role(Role.SYSTEM.getValue())
              .content(Arrays.asList(
                  Collections.singletonMap("text", "请抽取用户的姓名与年龄信息，以JSON格式返回，键名使用 name 和 age"))).build();
          MultiModalMessage userMessage = MultiModalMessage.builder().role(Role.USER.getValue())
              .content(Arrays.asList(
                  Collections.singletonMap("text", "大家好，我叫刘五，今年34岁，邮箱是liuwu@example.com，平时喜欢打篮球和旅游"))).build();
          ResponseFormat jsonMode = ResponseFormat.builder().type("json_object").build();
          MultiModalConversationParam param = MultiModalConversationParam.builder()
              // 若没有配置环境变量，请将下行替换为：.apiKey("sk-xxx")
              .apiKey(System.getenv("DASHSCOPE_API_KEY"))
              .model("qwen3.8-max")
              .messages(Arrays.asList(systemMessage, userMessage))
              .responseFormat(jsonMode)
              .build();
          MultiModalConversationResult result = conv.call(param);
          System.out.println(result.getOutput().getChoices().get(0).getMessage().getContent().get(0).get("text"));
        }

        public static void main(String[] args) {
          try {
            simpleMultiModalConversationCall();
          } catch (ApiException | NoApiKeyException | UploadFileException e) {
            System.out.println(e.getMessage());
          }
        }
      }
      ```

      ```bash curl {13}
      curl -X POST https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation \
      -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
      -H "Content-Type: application/json" \
      -d '{
        "model": "qwen4-max",
        "input": {
          "messages": [
            {"role": "system", "content": [{"text": "请抽取用户的姓名与年龄信息，以JSON格式返回，键名使用 name 和 age"}]},
            {"role": "user", "content": [{"text": "大家好，我叫刘五，今年34岁，邮箱是liuwu@example.com，平时喜欢打篮球和旅游"}]}
          ]
        },
        "parameters": {
          "response_format": {
            "type": "json_object"
          }
        }
      }'
      ```
    </CodeGroup>

    SDK 返回结果：

    ```json
    {
      "name": "刘五",
      "age": 34
    }
    ```

    <Accordion title="curl 完整响应">
      ```json
      {
        "output": {
          "choices": [
            {
              "finish_reason": "stop",
              "message": {
                "role": "assistant",
                "content": [
                  {
                    "text": "{\n  \"name\": \"刘五\",\n  \"age\": 34\n}"
                  }
                ]
              }
            }
          ]
        },
        "usage": {
          "total_tokens": 72,
          "output_tokens": 18,
          "input_tokens": 54,
          "cached_tokens": 0
        },
        "request_id": "xxx-xxx-xxx-xxx-xxx"
      }
      ```
    </Accordion>
  </Tab>
</Tabs>

> 思考模型（如 qwen4-max、qwen3.8-max）默认开启深度思考，使用结构化输出时无需额外设置 `enable_thinking`。如需在流式输出中区分思考过程与回复内容，请参见[思考模型的流式输出](/developer-guides/run-and-scale/streaming#思考模式下的流式输出)。

## 从图片和视频中提取结构化数据

多模态模型同样支持对图像和视频数据进行结构化输出。通过 JSON Object 模式，可以从视觉内容中提取结构化数据，例如票据字段、图像中的目标位置或视频中的事件信息。

<Note>
  图片、视频的文件限制请参见[图像与视频理解](/developer-guides/multimodal/vision)。
</Note>

<Tabs>
  <Tab title="OpenAI 兼容">
    <CodeGroup>
      ```python Python {29}
      import os
      from openai import OpenAI

      client = OpenAI(
        api_key=os.getenv("DASHSCOPE_API_KEY"),
        base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
      )

      completion = client.chat.completions.create(
        model="qwen3.8-max",
        messages=[
          {
            "role": "system",
            "content": [{"type": "text", "text": "You are a helpful assistant."}],
          },
          {
            "role": "user",
            "content": [
              {
                "type": "image_url",
                "image_url": {
                  "url": "http://duguang-labelling.oss-cn-shanghai.aliyuncs.com/demo_ocr/receipt_zh_demo.jpg"
                },
              },
              {"type": "text", "text": "提取图中ticket(数组类型，包括 travel_date、trains、seat_num、arrival_site、price)和 invoice 的信息（数组类型，包括 invoice_code 和 invoice_number ），请输出包含 ticket 和 invoice 数组的JSON"},
            ],
          },
        ],
        response_format={"type": "json_object"},
      )
      json_string = completion.choices[0].message.content
      print(json_string)
      ```

      ```javascript Node.js {30}
      import OpenAI from "openai";

      const openai = new OpenAI({
        apiKey: process.env.DASHSCOPE_API_KEY,
        baseURL: "https://maas.qianwenaiapi.com/compatible-mode/v1"
      });

      async function main() {
        const response = await openai.chat.completions.create({
          model: "qwen4-max",
          messages: [
            {
              role: "system",
              content: [{ type: "text", text: "You are a helpful assistant." }]
            },
            {
              role: "user",
              content: [
                {
                  type: "image_url",
                  image_url: { url: "http://duguang-labelling.oss-cn-shanghai.aliyuncs.com/demo_ocr/receipt_zh_demo.jpg" }
                },
                {
                  type: "text",
                  text: "提取图中ticket(数组类型，包括 travel_date、trains、seat_num、arrival_site、price)和 invoice 的信息（数组类型，包括 invoice_code 和 invoice_number ），请输出包含 ticket 和 invoice 数组的JSON"
                }
              ]
            }
          ],
          response_format: { type: "json_object" }
        });
        console.log(response.choices[0].message.content);
      }

      main()
      ```

      ```bash curl {16}
      curl --location 'https://maas.qianwenaiapi.com/compatible-mode/v1/chat/completions' \
      --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
      --header 'Content-Type: application/json' \
      --data '{
        "model": "qwen4-max",
        "messages": [
          {"role":"system","content":[{"type": "text", "text": "You are a helpful assistant."}]},
          {
            "role": "user",
            "content": [
              {"type": "image_url", "image_url": {"url": "http://duguang-labelling.oss-cn-shanghai.aliyuncs.com/demo_ocr/receipt_zh_demo.jpg"}},
              {"type": "text", "text": "提取图中ticket(数组类型，包括 travel_date、trains、seat_num、arrival_site、price)和 invoice 的信息（数组类型，包括 invoice_code 和 invoice_number ），请输出包含 ticket 和 invoice 数组的JSON"}
            ]
          }
        ],
        "response_format": {"type": "json_object"}
      }'
      ```
    </CodeGroup>
  </Tab>

  <Tab title="DashScope">
    <CodeGroup>
      ```python Python {24}
      import os
      import dashscope

      client = dashscope.Client(
        api_key=os.getenv('DASHSCOPE_API_KEY'),
        base_url="https://maas.qianwenaiapi.com/api/v1",
      )

      messages = [
        {
          "role": "system",
          "content": [{"text": "You are a helpful assistant."}]
        },
        {
          "role": "user",
          "content": [
            {"image": "http://duguang-labelling.oss-cn-shanghai.aliyuncs.com/demo_ocr/receipt_zh_demo.jpg"},
            {"text": "提取图中ticket(数组类型，包括 travel_date、trains、seat_num、arrival_site、price)和 invoice 的信息（数组类型，包括 invoice_code 和 invoice_number ），请输出包含 ticket 和 invoice 数组的JSON"}
          ]
        }
      ]

      response = client.multimodal.chat.create(
        model='qwen3.8-max',
        messages=messages,
        response_format={'type': 'json_object'},
      )
      json_string = response.choices[0].message.content
      print(json_string)
      ```

      ```java Java {35}
      // DashScope Java SDK 版本需要不低于 2.21.4
      import java.util.Arrays;
      import java.util.Collections;
      import com.alibaba.dashscope.aigc.multimodalconversation.MultiModalConversation;
      import com.alibaba.dashscope.aigc.multimodalconversation.MultiModalConversationParam;
      import com.alibaba.dashscope.aigc.multimodalconversation.MultiModalConversationResult;
      import com.alibaba.dashscope.common.MultiModalMessage;
      import com.alibaba.dashscope.common.Role;
      import com.alibaba.dashscope.common.ResponseFormat;
      import com.alibaba.dashscope.exception.ApiException;
      import com.alibaba.dashscope.exception.NoApiKeyException;
      import com.alibaba.dashscope.exception.UploadFileException;
      import com.alibaba.dashscope.utils.Constants;

      public class Main {
        static {
          Constants.baseHttpApiUrl = "https://maas.qianwenaiapi.com/api/v1";
        }

        public static void simpleMultiModalConversationCall()
            throws ApiException, NoApiKeyException, UploadFileException {
          MultiModalConversation conv = new MultiModalConversation();
          MultiModalMessage systemMessage = MultiModalMessage.builder().role(Role.SYSTEM.getValue())
              .content(Arrays.asList(
                  Collections.singletonMap("text", "You are a helpful assistant."))).build();
          MultiModalMessage userMessage = MultiModalMessage.builder().role(Role.USER.getValue())
              .content(Arrays.asList(
                  Collections.singletonMap("image", "http://duguang-labelling.oss-cn-shanghai.aliyuncs.com/demo_ocr/receipt_zh_demo.jpg"),
                  Collections.singletonMap("text", "提取图中ticket(数组类型，包括 travel_date、trains、seat_num、arrival_site、price)和 invoice 的信息（数组类型，包括 invoice_code 和 invoice_number ），请输出包含 ticket 和 invoice 数组的JSON"))).build();
          ResponseFormat jsonMode = ResponseFormat.builder().type("json_object").build();
          MultiModalConversationParam param = MultiModalConversationParam.builder()
              .apiKey(System.getenv("DASHSCOPE_API_KEY"))
              .model("qwen3.8-max")
              .messages(Arrays.asList(systemMessage, userMessage))
              .responseFormat(jsonMode)
              .build();
          MultiModalConversationResult result = conv.call(param);
          System.out.println(result.getOutput().getChoices().get(0).getMessage().getContent().get(0).get("text"));
        }

        public static void main(String[] args) {
          try {
            simpleMultiModalConversationCall();
          } catch (ApiException | NoApiKeyException | UploadFileException e) {
            System.out.println(e.getMessage());
          }
        }
      }
      ```

      ```bash curl {19}
      curl -X POST https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation \
      -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
      -H 'Content-Type: application/json' \
      -d '{
        "model": "qwen4-max",
        "input": {
          "messages": [
            {"role": "system", "content": [{"text": "You are a helpful assistant."}]},
            {
              "role": "user",
              "content": [
                {"image": "http://duguang-labelling.oss-cn-shanghai.aliyuncs.com/demo_ocr/receipt_zh_demo.jpg"},
                {"text": "提取图中ticket(数组类型，包括 travel_date、trains、seat_num、arrival_site、price)和 invoice 的信息（数组类型，包括 invoice_code 和 invoice_number ），请输出包含 ticket 和 invoice 数组的JSON"}
              ]
            }
          ]
        },
        "parameters": {
          "response_format": {"type": "json_object"}
        }
      }'
      ```
    </CodeGroup>
  </Tab>
</Tabs>

返回结果：

```json
{
  "ticket": [
    {
      "travel_date": "2013-06-29",
      "trains": "流水",
      "seat_num": "371",
      "arrival_site": "开发区",
      "price": "8.00"
    }
  ],
  "invoice": [
    {
      "invoice_code": "221021325353",
      "invoice_number": "10283819"
    }
  ]
}
```

## 优化提示词

模糊的提示词（如"返回用户信息"）会导致输出结构不可预期。为获得可靠的结果，建议在提示词中明确描述预期的结构：指定字段名称、类型、是否必填、格式要求（如日期格式），并提供示例。

以下 System Prompt 演示了这一写法：约束字段类型、区分必填与非必填字段，并用 4 个示例说明"未提及爱好时省略 `hobby` 字段"。

```text System Prompt
请从用户输入中提取个人信息并按照指定的JSON Schema格式输出：

【输出格式要求】
输出必须严格遵循以下JSON结构：
{
  "info": {
    "name": "字符串类型，必需字段，用户姓名",
    "age": "字符串类型，必需字段，格式为'数字+岁'，例如'25岁'",
    "email": "字符串类型，必需字段，标准邮箱格式，例如'user@example.com'"
  },
  "hobby": ["字符串数组类型，非必需字段，包含用户的所有爱好，如未提及则完全不输出此字段"]
}

【字段提取规则】
1. name: 从文本中识别用户姓名，必需提取
2. age: 识别年龄信息，转换为"数字+岁"格式，必需提取
3. email: 识别邮箱地址，保持原始格式，必需提取
4. hobby: 识别用户爱好，以字符串数组形式输出，如未提及爱好信息则完全省略hobby字段

【参考示例】
示例1（包含爱好）：
Q：我叫张三，今年25岁，邮箱是zhangsan@example.com，爱好是唱歌
A：{"info":{"name":"张三","age":"25岁","email":"zhangsan@example.com"},"hobby":["唱歌"]}
示例2（包含多个爱好）：
Q：我叫李四，今年30岁，邮箱是lisi@example.com，平时喜欢跳舞和游泳
A：{"info":{"name":"李四","age":"30岁","email":"lisi@example.com"},"hobby":["跳舞","游泳"]}
示例3（不包含爱好）：
Q：我叫赵六，今年28岁，我的邮箱是zhaoliu@example.com
A：{"info":{"name":"赵六","age":"28岁","email":"zhaoliu@example.com"}}
示例4（不包含爱好）：
Q：我是孙七，35岁，邮箱sunqi@example.com
A：{"info":{"name":"孙七","age":"35岁","email":"sunqi@example.com"}}

请严格按照上述格式和规则提取信息并输出JSON。如果用户未提及爱好，则不要在输出中包含hobby字段。
```

将上述内容作为 System Message 传入即可：

<Tabs>
  <Tab title="OpenAI 兼容">
    <CodeGroup>
      ```python Python {17}
      from openai import OpenAI
      import os

      client = OpenAI(
        api_key=os.getenv("DASHSCOPE_API_KEY"),
        base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
      )

      system_prompt = """..."""  # 替换为上文的 System Prompt

      completion = client.chat.completions.create(
        model="qwen3.8-max",
        messages=[
          {"role": "system", "content": system_prompt},
          {"role": "user", "content": "大家好，我叫刘五，今年34岁，邮箱是liuwu@example.com，平时喜欢打篮球和旅游"},
        ],
        response_format={"type": "json_object"},
      )
      print(completion.choices[0].message.content)
      ```

      ```javascript Node.js {16}
      import OpenAI from "openai";

      const openai = new OpenAI({
        apiKey: process.env.DASHSCOPE_API_KEY,
        baseURL: "https://maas.qianwenaiapi.com/compatible-mode/v1"
      });

      const systemPrompt = `...`;  // 替换为上文的 System Prompt

      const completion = await openai.chat.completions.create({
        model: "qwen4-max",
        messages: [
          { role: "system", content: systemPrompt },
          { role: "user", content: "大家好，我叫刘五，今年34岁，邮箱是liuwu@example.com，平时喜欢打篮球和旅游" }
        ],
        response_format: { type: "json_object" }
      });
      console.log(completion.choices[0].message.content);
      ```
    </CodeGroup>
  </Tab>

  <Tab title="DashScope">
    <CodeGroup>
      ```python Python {19}
      import os
      import dashscope

      client = dashscope.Client(
        api_key=os.getenv("DASHSCOPE_API_KEY"),
        base_url="https://maas.qianwenaiapi.com/api/v1",
      )

      system_prompt = """..."""  # 替换为上文的 System Prompt

      messages = [
        {"role": "system", "content": [{"text": system_prompt}]},
        {"role": "user", "content": [{"text": "大家好，我叫刘五，今年34岁，邮箱是liuwu@example.com，平时喜欢打篮球和旅游"}]},
      ]

      response = client.multimodal.chat.create(
        model="qwen3.8-max",
        messages=messages,
        response_format={"type": "json_object"},
      )
      print(response.choices[0].message.content)
      ```

      ```java Java {35}
      // DashScope Java SDK 版本需要不低于 2.21.4
      import java.util.Arrays;
      import java.util.Collections;
      import com.alibaba.dashscope.aigc.multimodalconversation.MultiModalConversation;
      import com.alibaba.dashscope.aigc.multimodalconversation.MultiModalConversationParam;
      import com.alibaba.dashscope.aigc.multimodalconversation.MultiModalConversationResult;
      import com.alibaba.dashscope.common.MultiModalMessage;
      import com.alibaba.dashscope.common.ResponseFormat;
      import com.alibaba.dashscope.common.Role;
      import com.alibaba.dashscope.exception.ApiException;
      import com.alibaba.dashscope.exception.NoApiKeyException;
      import com.alibaba.dashscope.exception.UploadFileException;
      import com.alibaba.dashscope.utils.Constants;

      public class Main {
        static {
          Constants.baseHttpApiUrl = "https://maas.qianwenaiapi.com/api/v1";
        }

        // 替换为上文的 System Prompt
        private static final String SYSTEM_PROMPT = "...";

        public static void main(String[] args) {
          try {
            MultiModalConversation conv = new MultiModalConversation();
            MultiModalMessage systemMessage = MultiModalMessage.builder().role(Role.SYSTEM.getValue())
                .content(Arrays.asList(Collections.singletonMap("text", SYSTEM_PROMPT))).build();
            MultiModalMessage userMessage = MultiModalMessage.builder().role(Role.USER.getValue())
                .content(Arrays.asList(Collections.singletonMap("text", "大家好，我叫刘五，今年34岁，邮箱是liuwu@example.com，平时喜欢打篮球和旅游"))).build();
            ResponseFormat jsonMode = ResponseFormat.builder().type("json_object").build();
            MultiModalConversationParam param = MultiModalConversationParam.builder()
                .apiKey(System.getenv("DASHSCOPE_API_KEY"))
                .model("qwen3.8-max")
                .messages(Arrays.asList(systemMessage, userMessage))
                .responseFormat(jsonMode)
                .build();
            MultiModalConversationResult result = conv.call(param);
            System.out.println(result.getOutput().getChoices().get(0).getMessage().getContent().get(0).get("text"));
          } catch (ApiException | NoApiKeyException | UploadFileException e) {
            System.out.println(e.getMessage());
          }
        }
      }
      ```
    </CodeGroup>
  </Tab>
</Tabs>

返回结果：

```json
{
  "info": {
    "name": "刘五",
    "age": "34岁",
    "email": "liuwu@example.com"
  },
  "hobby": ["打篮球", "旅游"]
}
```

## 使用 JSON Schema 精确约束输出

JSON Object 模式只保证输出是合法 JSON，字段名、类型、层级都可能与预期不符。对于自动化解析、API 互操作等需要严格类型约束的场景，将 `type` 设为 `json_schema`，模型会严格按照给定的 Schema 输出。

`response_format` 的结构如下：

<Note>
  多模态输入（图像、视频、音频等）不支持 `json_schema`，会自动降级为 `json_object`，schema 约束不生效。
</Note>

<CodeGroup>
  ```json 结构
  {
    "type": "json_schema",
    "json_schema": {
      "name": "schema_name",       // Schema 的名称
      "strict": true,              // 推荐设置为 true，严格遵守格式
      "schema": {
        "type": "object",
        "properties": {...},       // 定义字段结构
        "required": [...],         // 必填字段列表
        "additionalProperties": false  // 推荐设置为 false，只输出定义的字段
      }
    }
  }
  ```

  ```json 示例
  {
    "type": "json_schema",
    "json_schema": {
      "name": "user_info",
      "strict": true,
      "schema": {
        "type": "object",
        "properties": {
          "name": {
            "type": "string",
            "description": "用户姓名"
          },
          "age": {
            "type": "integer",
            "description": "用户年龄"
          },
          "email": {
            "type": "string",
            "description": "邮箱地址"
          }
        },
        "required": ["name", "age"],
        "additionalProperties": false
      }
    }
  }
  ```
</CodeGroup>

上述示例会强制模型输出包含 `name` 和 `age` 两个必填字段、以及可选的 `email` 字段的 JSON 对象。

### 使用方法

通过 OpenAI SDK 的 `parse` 方法，可直接传入 Python Pydantic 类或 Node.js Zod 对象，SDK 会自动转换为 JSON Schema，无需手动编写。DashScope SDK 需按上文格式手动构造 JSON Schema。

<Tabs>
  <Tab title="OpenAI 兼容">
    <CodeGroup>
      ```python Python {14,20}
      from pydantic import BaseModel, Field
      from openai import OpenAI
      import os

      client = OpenAI(
        api_key=os.getenv("DASHSCOPE_API_KEY"),
        base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
      )

      class UserInfo(BaseModel):
        name: str = Field(description="用户的姓名")
        age: int = Field(description="用户的年龄，单位为岁")

      completion = client.chat.completions.parse(
        model="qwen4-max",
        messages=[
          {"role": "system", "content": "提取姓名与年龄信息。"},
          {"role": "user", "content": "我叫刘五，今年25岁。"},
        ],
        response_format=UserInfo,          # ← 直接传入 Pydantic 类
      )
      result = completion.choices[0].message.parsed
      print(f"姓名：{result.name}，年龄：{result.age}")
      ```

      ```javascript Node.js {15,21}
      import OpenAI from "openai";
      import { zodResponseFormat } from "openai/helpers/zod";
      import { z } from "zod";

      const openai = new OpenAI({
        apiKey: process.env.DASHSCOPE_API_KEY,
        baseURL: "https://maas.qianwenaiapi.com/compatible-mode/v1"
      });

      const UserInfo = z.object({
        name: z.string().describe("用户的姓名"),
        age: z.number().int().describe("用户的年龄，单位为岁"),
      });

      const completion = await openai.chat.completions.parse({
        model: "qwen4-max",
        messages: [
          { role: "system", content: "提取姓名与年龄信息。" },
          { role: "user", content: "我叫刘五，今年25岁。" },
        ],
        response_format: zodResponseFormat(UserInfo, "user_info"),  // ← 直接传入 Zod 对象
      });
      const userInfo = completion.choices[0].message.parsed;
      console.log(`姓名：${userInfo.name}`);
      console.log(`年龄：${userInfo.age}`);
      ```
    </CodeGroup>
  </Tab>

  <Tab title="OpenAI 兼容 - Responses">
    Responses API 通过 `text.format` 参数配置结构化输出，支持 `json_schema` 与 `json_object` 两种类型。OpenAI SDK 的 `parse` 方法同样适用：将 Pydantic 类或 Zod 对象传入 `text_format`。

    ```python
    from pydantic import BaseModel, Field
    from openai import OpenAI
    import os

    client = OpenAI(
      api_key=os.getenv("DASHSCOPE_API_KEY"),
      base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
    )

    class UserInfo(BaseModel):
      name: str = Field(description="用户姓名")
      age: int = Field(description="用户年龄")

    response = client.responses.parse(
      model="qwen3.8-max",
      input="我叫刘五，今年25岁。",
      text_format=UserInfo,
    )

    result = response.output_parsed
    print(f"姓名：{result.name}，年龄：{result.age}")
    ```

    运行代码后输出：

    ```plaintext
    姓名：刘五，年龄：25
    ```

    参数详情参见 [Responses API](/api-reference/chat/openai-responses)。
  </Tab>

  <Tab title="DashScope">
    <Note>
      DashScope 的 JSON Schema 模式暂不支持 Java SDK。
    </Note>

    ```python Python {22}
    import os
    import json
    import dashscope

    client = dashscope.Client(
      api_key=os.getenv("DASHSCOPE_API_KEY"),
      base_url="https://maas.qianwenaiapi.com/api/v1",
    )

    messages = [
      {
        "role": "user",
        "content": [{"text": "我叫刘五，今年25岁。"}],
      },
    ]

    response = client.multimodal.chat.create(
      model="qwen3.8-max",
      messages=messages,
      response_format={
        "type": "json_schema",
        "json_schema": {
          "name": "user_info",
          "strict": True,
          "schema": {
            "type": "object",
            "title": "UserInfo",
            "properties": {
              "name": {"title": "Name", "type": "string"},
              "age": {"title": "Age", "type": "integer"},
            },
            "required": ["name", "age"],
          },
        },
      },
    )
    json_object = json.loads(response.choices[0].message.content)
    print(f"姓名：{json_object['name']}，年龄：{json_object['age']}")
    ```
  </Tab>
</Tabs>

返回结果：

```text
姓名：刘五，年龄：25
```

### 配置指南

<AccordionGroup>
  <Accordion title="必填字段声明">
    将必填字段列在 `required` 数组中，可选字段不列入：

    ```json
    {
      "properties": {
        "name": {"type": "string"},
        "age": {"type": "integer"},
        "email": {"type": "string"}
      },
      "required": ["name", "age"]
    }
    ```

    若输入未提供 email 信息，输出中将不包含此字段。
  </Accordion>

  <Accordion title="可选字段的实现方式">
    除了不列入 `required`，也可以通过允许 `null` 类型实现可选字段：

    ```json
    {
      "properties": {
        "name": {"type": "string"},
        "email": {"type": ["string", "null"]}  // 可以是字符串或 null
      },
      "required": ["name", "email"]  // 两个都在 required 中
    }
    ```

    此时输出将始终包含 `email` 字段，但其值可能为 `null`。
  </Accordion>

  <Accordion title="additionalProperties 配置">
    控制是否允许输出未在 Schema 中定义的额外字段：

    ```json
    {
      "properties": {"name": {"type": "string"}},
      "required": ["name"],
      "additionalProperties": true  // 允许额外字段
    }
    ```

    输入"我叫张三，25岁"时，输出为 `{"name": "张三", "age": 25}`，包含未定义的 `age` 字段。

| 值       | 行为       | 适用场景     |
| ------- | -------- | -------- |
| `false` | 只输出定义的字段 | 需要精确控制结构 |
| `true`  | 允许额外字段   | 需要捕获更多信息 |
  </Accordion>

  <Accordion title="支持的数据类型">
    `string`、`number`、`integer`、`boolean`、`object`、`array`、`enum`。
  </Accordion>

  <Accordion title="支持的 JSON Schema 关键字">
    以下列出 JSON Schema 模式（strict 模式）所支持的关键字。标记为"不支持"的关键字提交后会返回 400 错误。关键字的完整定义请参考 [JSON Schema 官方规范](https://json-schema.org/draft/2020-12)。

    **Schema 层面公共关键字**

| 关键字                                              | 说明                                                                                              |
| ------------------------------------------------ | ----------------------------------------------------------------------------------------------- |
| `type`                                           | 支持 `string`、`number`、`integer`、`boolean`、`null`、`array`、`object`；也支持联合类型，如 `["string", "null"]` |
| `enum` / `const`                                 | `enum` 限制取值范围，`const` 限制为固定值                                                                    |
| `$defs` + `$ref`                                 | 支持本地引用（如 `#/$defs/address`）；外部 URL 引用不报错但不生效                                                    |
| `anyOf` / `oneOf` / `allOf` / `not`              | 支持组合与条件约束。其中 `oneOf` 不严格保证 exactly-one 语义                                                       |
| `if` / `then` / `else`                           | 支持条件 Schema，可根据字段值动态切换校验规则                                                                      |
| `title` / `description` / `default` / `examples` | 可正常提交，作为模型生成的语义提示，不参与硬性校验                                                                       |
| `$schema` / `$id` / `$comment`                   | 元标识符，可正常提交，不影响校验行为                                                                              |
| `deprecated` / `readOnly` / `writeOnly`          | 注解关键字，可正常提交，不影响校验行为                                                                             |

    **各类型专属关键字**

| 类型                   | 支持的关键字                                                                                                                                        | 不支持的关键字（400 错误）                                                        |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| `string`             | `minLength`、`maxLength`、`pattern`、`format`（如 `email`、`date`）、`contentMediaType`、`contentEncoding`                                             | -                                                                      |
| `number` / `integer` | `minimum`、`maximum`、`exclusiveMinimum`、`exclusiveMaximum`                                                                                     | `multipleOf`                                                           |
| `array`              | `items`、`prefixItems`（元组模式）、`minItems`、`maxItems`、`unevaluatedItems`                                                                          | `uniqueItems`、`contains`、`minContains`、`maxContains`、`additionalItems` |
| `object`             | `properties`、`required`、`additionalProperties`、`minProperties`、`maxProperties`、`dependentRequired`、`dependentSchemas`、`unevaluatedProperties` | `patternProperties`、`propertyNames`                                    |
  </Accordion>
</AccordionGroup>

## 应用于生产环境

**有效性校验**

使用 JSON Object 模式时，输出只保证是合法 JSON，不保证符合业务约定的结构。传递给下游业务前，建议用 jsonschema（Python）、Ajv（JavaScript）、Everit（Java）等工具校验，避免因字段缺失、类型错误导致下游解析失败、数据丢失或业务逻辑中断。校验失败时可通过重试或让模型改写来修复。

**禁用 max\_tokens**

开启结构化输出时请勿设置 `max_tokens`。该参数限制输出 Token 数（默认为模型最大输出 Token 数），设置后可能导致 JSON 字符串在输出过程中被截断，产生无效 JSON。

**使用 SDK 辅助生成 Schema**

推荐用 SDK 自动生成 Schema，避免手写维护出错，同时获得自动校验与类型安全的解析结果。

<CodeGroup>
  ```python Python {16,22}
  from pydantic import BaseModel, Field
  from typing import Optional
  from openai import OpenAI
  import os

  client = OpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
  )

  class UserInfo(BaseModel):
    name: str = Field(description="用户姓名")
    age: int = Field(description="用户年龄")
    email: Optional[str] = None        # 可选字段

  completion = client.chat.completions.parse(
    model="qwen4-max",
    messages=[
      {"role": "system", "content": "提取姓名与年龄信息。"},
      {"role": "user", "content": "我叫刘五，今年25岁。"},
    ],
    response_format=UserInfo,          # 直接传入 Pydantic 模型
  )
  result = completion.choices[0].message.parsed   # 类型安全的解析结果
  print(f"姓名：{result.name}，年龄：{result.age}")
  ```

  ```javascript Node.js {16,22}
  import { z } from "zod";
  import { zodResponseFormat } from "openai/helpers/zod";
  import OpenAI from "openai";

  const client = new OpenAI({
    apiKey: process.env.DASHSCOPE_API_KEY,
    baseURL: "https://maas.qianwenaiapi.com/compatible-mode/v1"
  });

  const UserInfo = z.object({
    name: z.string().describe("用户姓名"),
    age: z.number().int().describe("用户年龄"),
    email: z.string().optional().nullable()   // 可选字段
  });

  const completion = await client.chat.completions.parse({
    model: "qwen4-max",
    messages: [
      { role: "system", content: "提取姓名与年龄信息。" },
      { role: "user", content: "我叫刘五，今年25岁。" },
    ],
    response_format: zodResponseFormat(UserInfo, "user_info")
  });
  console.log(completion.choices[0].message.parsed);
  ```
</CodeGroup>

## 错误码

如果模型调用失败并返回报错信息，请参见[错误码](/api-reference/preparation/error-messages)进行解决。
