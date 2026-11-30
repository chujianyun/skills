> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# DashScope API 参考

> 原生 SDK 与 HTTP API

<Note>
  [获取 API Key](/api-reference/preparation/api-key) 并[将其设置为环境变量](/api-reference/preparation/export-api-key-env)。如需使用 SDK，请先[安装 SDK](/api-reference/preparation/install-sdk)。
</Note>

## 接口地址

- HTTP（纯文本模型，如 `qwen-plus`）：`POST https://maas.qianwenaiapi.com/api/v1/services/aigc/text-generation/generation`
- HTTP（多模态模型，如 `qwen3.7-plus`、`qwen3-vl-plus`）：`POST https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation`
- SDK `base_http_api_url`：`https://maas.qianwenaiapi.com/api/v1`

**Python SDK**：

```python
dashscope.base_http_api_url = 'https://maas.qianwenaiapi.com/api/v1'
```

**Java SDK**：

```java
// 方式一：实例化时指定
import com.alibaba.dashscope.protocol.Protocol;
Generation gen = new Generation(Protocol.HTTP.getValue(), "https://maas.qianwenaiapi.com/api/v1");

// 方式二：全局设置
import com.alibaba.dashscope.utils.Constants;
Constants.baseHttpApiUrl = "https://maas.qianwenaiapi.com/api/v1";
```

## OpenAPI

````yaml post /api/v1/services/aigc/text-generation/generation
openapi: 3.1.0
info:
  title: Qwen DashScope API
  description: 通过 DashScope 原生 HTTP API 调用 Qwen 模型。支持文本和多模态模型、流式输出、工具调用和结构化输出。
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
    description: 千问AI平台 API 端点
security:
  - ApiKeyAuth: []
paths:
  /api/v1/services/aigc/text-generation/generation:
    post:
      operationId: dashscopeTextGeneration
      summary: 文本生成
      description: |-
        向 Qwen 纯文本模型（如 `qwen-plus`、`qwen-max`）发送消息并获取生成的回复。支持多轮对话、流式输出、工具调用、结构化输出和思考模式。

        如需通过 HTTP 实现流式输出，请添加 `X-DashScope-SSE: enable` 请求头。

        如需使用多模态模型（图像、视频、音频），请使用 `/api/v1/services/aigc/multimodal-generation/generation` 端点。

        qwen4-max 需使用多模态端点 `/api/v1/services/aigc/multimodal-generation/generation`，即使只传入文本。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/DashScopeTextRequest"
            example:
              model: qwen-plus
              input:
                messages:
                  - role: system
                    content: You are a helpful assistant.
                  - role: user
                    content: Who are you?
              parameters:
                result_format: message
      responses:
        "200":
          description: 请求成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DashScopeResponse"
              example:
                status_code: 200
                request_id: 902fee3b-f7f0-9a8c-96a1-6b4ea25af114
                code: ""
                message: ""
                output:
                  text: null
                  finish_reason: null
                  choices:
                    - finish_reason: stop
                      message:
                        role: assistant
                        content: I am a large-scale language model developed by Alibaba Cloud. My name is Qwen.
                        tool_calls: null
                        reasoning_content: null
                usage:
                  input_tokens: 22
                  output_tokens: 17
                  total_tokens: 39
                  image_tokens: null
                  video_tokens: null
                  audio_tokens: null
        "400":
          description: 请求参数无效
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DashScopeError"
              example:
                status_code: 400
                request_id: a1b2c3d4-e5f6-7890-abcd-ef1234567890
                code: InvalidParameter
                message: The parameter 'model' is required.
        "401":
          description: 鉴权失败
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DashScopeError"
              example:
                status_code: 401
                request_id: a1b2c3d4-e5f6-7890-abcd-ef1234567890
                code: InvalidApiKey
                message: Invalid API key provided.
        "429":
          description: 请求超过限流
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DashScopeError"
              example:
                status_code: 429
                request_id: a1b2c3d4-e5f6-7890-abcd-ef1234567890
                code: Throttling
                message: Request was throttled.
      x-codeSamples:
        - lang: python
          label: 文本输入
          source: |-
            import os
            import dashscope

            client = dashscope.Client(
              api_key=os.getenv('DASHSCOPE_API_KEY'),
              base_url='https://maas.qianwenaiapi.com/api/v1',
            )
            messages = [
              {'role': 'system', 'content': 'You are a helpful assistant.'},
              {'role': 'user', 'content': 'Who are you?'}
            ]
            response = client.chat.completions.create(
              model='qwen-plus',
              messages=messages,
            )
            print(response)
        - lang: python
          label: 流式输出（文本）
          source: |-
            import os
            import dashscope

            client = dashscope.Client(
              api_key=os.getenv('DASHSCOPE_API_KEY'),
              base_url='https://maas.qianwenaiapi.com/api/v1',
            )
            messages = [
              {'role': 'system', 'content': 'You are a helpful assistant.'},
              {'role': 'user', 'content': 'Who are you?'}
            ]
            responses = client.chat.completions.create(
              model='qwen-plus',
              messages=messages,
              stream=True,
            )
            for response in responses:
              print(response.choices[0].delta.content or '', end='', flush=True)
            print()
        - lang: curl
          label: 文本输入
          source: |-
            curl --location "https://maas.qianwenaiapi.com/api/v1/services/aigc/text-generation/generation" \
            --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
            --header "Content-Type: application/json" \
            --data '{
              "model": "qwen-plus",
              "input": {
                "messages": [
                  {"role": "system", "content": "You are a helpful assistant."},
                  {"role": "user", "content": "Who are you?"}
                ]
              },
              "parameters": {"result_format": "message"}
            }'
        - lang: curl
          label: 流式输出（文本）
          source: |-
            curl --location "https://maas.qianwenaiapi.com/api/v1/services/aigc/text-generation/generation" \
            --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
            --header "Content-Type: application/json" \
            --header "X-DashScope-SSE: enable" \
            --data '{
              "model": "qwen-plus",
              "input": {
                "messages": [
                  {"role": "system", "content": "You are a helpful assistant."},
                  {"role": "user", "content": "Who are you?"}
                ]
              },
              "parameters": {"result_format": "message", "stream": true, "incremental_output": true}
            }'
        - lang: java
          label: 文本输入
          source: |-
            import java.util.Arrays;
            import com.alibaba.dashscope.aigc.generation.Generation;
            import com.alibaba.dashscope.aigc.generation.GenerationParam;
            import com.alibaba.dashscope.aigc.generation.GenerationResult;
            import com.alibaba.dashscope.common.Message;
            import com.alibaba.dashscope.common.Role;
            import com.alibaba.dashscope.exception.ApiException;
            import com.alibaba.dashscope.exception.InputRequiredException;
            import com.alibaba.dashscope.exception.NoApiKeyException;
            import com.alibaba.dashscope.protocol.Protocol;
            import com.alibaba.dashscope.utils.JsonUtils;

            public class Main {
              public static void main(String[] args) throws ApiException, NoApiKeyException, InputRequiredException {
                Generation gen = new Generation(Protocol.HTTP.getValue(), "https://maas.qianwenaiapi.com/api/v1");
                Message systemMsg = Message.builder().role(Role.SYSTEM.getValue()).content("You are a helpful assistant.").build();
                Message userMsg = Message.builder().role(Role.USER.getValue()).content("Who are you?").build();
                GenerationParam param = GenerationParam.builder()
                    .apiKey(System.getenv("DASHSCOPE_API_KEY"))
                    .model("qwen-plus")
                    .messages(Arrays.asList(systemMsg, userMsg))
                    .resultFormat(GenerationParam.ResultFormat.MESSAGE)
                    .build();
                GenerationResult result = gen.call(param);
                System.out.println(JsonUtils.toJson(result));
              }
            }
        - lang: java
          label: 流式输出（文本）
          source: |-
            import java.util.Arrays;
            import com.alibaba.dashscope.aigc.generation.Generation;
            import com.alibaba.dashscope.aigc.generation.GenerationParam;
            import com.alibaba.dashscope.aigc.generation.GenerationResult;
            import com.alibaba.dashscope.common.Message;
            import com.alibaba.dashscope.common.Role;
            import com.alibaba.dashscope.exception.ApiException;
            import com.alibaba.dashscope.exception.InputRequiredException;
            import com.alibaba.dashscope.exception.NoApiKeyException;
            import com.alibaba.dashscope.protocol.Protocol;
            import io.reactivex.Flowable;

            public class Main {
              public static void main(String[] args) throws ApiException, NoApiKeyException, InputRequiredException {
                Generation gen = new Generation(Protocol.HTTP.getValue(), "https://maas.qianwenaiapi.com/api/v1");
                Message systemMsg = Message.builder().role(Role.SYSTEM.getValue()).content("You are a helpful assistant.").build();
                Message userMsg = Message.builder().role(Role.USER.getValue()).content("Who are you?").build();
                GenerationParam param = GenerationParam.builder()
                    .apiKey(System.getenv("DASHSCOPE_API_KEY"))
                    .model("qwen-plus")
                    .messages(Arrays.asList(systemMsg, userMsg))
                    .resultFormat(GenerationParam.ResultFormat.MESSAGE)
                    .incrementalOutput(true)
                    .build();
                Flowable<GenerationResult> result = gen.streamCall(param);
                result.blockingForEach(r ->
                  System.out.print(r.getOutput().getChoices().get(0).getMessage().getContent())
                );
                System.out.println();
              }
            }
        - lang: php
          label: 文本输入
          source: |-
            <?php
            $url = "https://maas.qianwenaiapi.com/api/v1/services/aigc/text-generation/generation";
            $apiKey = getenv('DASHSCOPE_API_KEY');

            $data = [
              "model" => "qwen-plus",
              "input" => [
                "messages" => [
                  [
                    "role" => "system",
                    "content" => "You are a helpful assistant."
                  ],
                  [
                    "role" => "user",
                    "content" => "Who are you?"
                  ]
                ]
              ],
              "parameters" => [
                "result_format" => "message"
              ]
            ];

            $jsonData = json_encode($data);

            $ch = curl_init($url);
            curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
            curl_setopt($ch, CURLOPT_POST, true);
            curl_setopt($ch, CURLOPT_POSTFIELDS, $jsonData);
            curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
            curl_setopt($ch, CURLOPT_HTTPHEADER, [
              "Authorization: Bearer $apiKey",
              "Content-Type: application/json"
            ]);

            $response = curl_exec($ch);
            $httpCode = curl_getinfo($ch, CURLINFO_HTTP_CODE);

            if ($httpCode == 200) {
              echo "Response: " . $response;
            } else {
              echo "Error: " . $httpCode . " - " . $response;
            }

            curl_close($ch);
            ?>
        - lang: javascript
          label: 文本输入
          source: |-
            import fetch from 'node-fetch';
            const apiKey = process.env.DASHSCOPE_API_KEY;

            const data = {
              model: "qwen-plus",
              input: {
                messages: [
                  {
                    role: "system",
                    content: "You are a helpful assistant."
                  },
                  {
                    role: "user",
                    content: "Who are you?"
                  }
                ]
              },
              parameters: {
                result_format: "message"
              }
            };

            fetch('https://maas.qianwenaiapi.com/api/v1/services/aigc/text-generation/generation', {
              method: 'POST',
              headers: {
                'Authorization': `Bearer ${apiKey}`,
                'Content-Type': 'application/json'
              },
              body: JSON.stringify(data)
            })
            .then(response => response.json())
            .then(data => {
              console.log(JSON.stringify(data));
            })
            .catch(error => {
              console.error('Error:', error);
            });
        - lang: csharp
          label: 文本输入
          source: |-
            using System.Net.Http.Headers;
            using System.Text;

            class Program
            {
              private static readonly HttpClient httpClient = new HttpClient();

              static async Task Main(string[] args)
              {
                // 如果未设置环境变量，请将下面一行替换为 string? apiKey = "sk-xxx";
                string? apiKey = Environment.GetEnvironmentVariable("DASHSCOPE_API_KEY");

                if (string.IsNullOrEmpty(apiKey))
                {
                  Console.WriteLine("未设置 API Key。请确保已设置环境变量 'DASHSCOPE_API_KEY'。");
                  return;
                }

                // 设置请求 URL 和内容。
                string url = "https://maas.qianwenaiapi.com/api/v1/services/aigc/text-generation/generation";
                string jsonContent = @"{
                  ""model"": ""qwen-plus"",
                  ""input"": {
                    ""messages"": [
                      {
                        ""role"": ""system"",
                        ""content"": ""You are a helpful assistant.""
                      },
                      {
                        ""role"": ""user"",
                        ""content"": ""Who are you?""
                      }
                    ]
                  },
                  ""parameters"": {
                    ""result_format"": ""message""
                  }
                }";

                // 发送请求并获取响应。
                string result = await SendPostRequestAsync(url, jsonContent, apiKey);

                // 输出结果。
                Console.WriteLine(result);
              }

              private static async Task<string> SendPostRequestAsync(string url, string jsonContent, string apiKey)
              {
                using (var content = new StringContent(jsonContent, Encoding.UTF8, "application/json"))
                {
                  // 设置请求头。
                  httpClient.DefaultRequestHeaders.Authorization = new AuthenticationHeaderValue("Bearer", apiKey);
                  httpClient.DefaultRequestHeaders.Accept.Add(new MediaTypeWithQualityHeaderValue("application/json"));

                  // 发送请求并获取响应。
                  HttpResponseMessage response = await httpClient.PostAsync(url, content);

                  // 处理响应。
                  if (response.IsSuccessStatusCode)
                  {
                    return await response.Content.ReadAsStringAsync();
                  }
                  else
                  {
                    return $"请求失败：{response.StatusCode}";
                  }
                }
              }
            }
        - lang: go
          label: 文本输入
          source: |-
            package main

            import (
              "bytes"
              "encoding/json"
              "fmt"
              "io"
              "log"
              "net/http"
              "os"
            )

            type Message struct {
              Role    string `json:"role"`
              Content string `json:"content"`
            }

            type Input struct {
              Messages []Message `json:"messages"`
            }

            type Parameters struct {
              ResultFormat string `json:"result_format"`
            }

            type RequestBody struct {
              Model      string     `json:"model"`
              Input      Input      `json:"input"`
              Parameters Parameters `json:"parameters"`
            }

            func main() {
              // 创建 HTTP 客户端。
              client := &http.Client{}

              // 构建请求体。
              requestBody := RequestBody{
                Model: "qwen-plus",
                Input: Input{
                  Messages: []Message{
                    {
                      Role:    "system",
                      Content: "You are a helpful assistant.",
                    },
                    {
                      Role:    "user",
                      Content: "Who are you?",
                    },
                  },
                },
                Parameters: Parameters{
                  ResultFormat: "message",
                },
              }

              jsonData, err := json.Marshal(requestBody)
              if err != nil {
                log.Fatal(err)
              }

              // 创建 POST 请求。
              req, err := http.NewRequest("POST", "https://maas.qianwenaiapi.com/api/v1/services/aigc/text-generation/generation", bytes.NewBuffer(jsonData))
              if err != nil {
                log.Fatal(err)
              }

              // 设置请求头。
              // 如果未设置环境变量，请将下面一行替换为 apiKey := "sk-xxx"。
              apiKey := os.Getenv("DASHSCOPE_API_KEY")
              req.Header.Set("Authorization", "Bearer "+apiKey)
              req.Header.Set("Content-Type", "application/json")

              // 发送请求。
              resp, err := client.Do(req)
              if err != nil {
                log.Fatal(err)
              }
              defer resp.Body.Close()

              // 读取响应体。
              bodyText, err := io.ReadAll(resp.Body)
              if err != nil {
                log.Fatal(err)
              }

              // 输出响应。
              fmt.Printf("%s\n", bodyText)
            }
      parameters:
        - name: X-DashScope-DataInspection
          in: header
          required: false
          description: |-
            在平台内置内容安全能力的基础上，可通过 AI 安全护栏进一步识别输入输出内容中的违规信息。参数值为 JSON 字符串，`input` 和 `output` 分别对应输入和输出，取值为 `cip` 时使用 AI 安全护栏进一步识别该方向的违规信息，可分别设置：

            - `'{"input":"cip","output":"cip"}'`：输入和输出均使用 AI 安全护栏进一步识别
            - `'{"input":"cip"}'`：仅对输入使用 AI 安全护栏进一步识别
            - `'{"output":"cip"}'`：仅对输出使用 AI 安全护栏进一步识别
            - 不设置该参数：不启用 AI 安全护栏

            HTTP 调用时放入请求头：`-H "X-DashScope-DataInspection: {\"input\": \"cip\", \"output\": \"cip\"}"`；Python SDK 调用时通过 `headers` 配置：`headers={'X-DashScope-DataInspection': '{"input":"cip","output":"cip"}'}`。

            详见[安全](/developer-guides/run-and-scale/safety)。
          schema:
            type: string
          example: '{"input":"cip","output":"cip"}'
components:
  securitySchemes:
    ApiKeyAuth:
      type: http
      scheme: bearer
      description: 千问AI平台 API Key。详见[获取 API Key](/api-reference/preparation/api-key)。
  schemas:
    DashScopeTextRequest:
      type: object
      required:
        - model
        - input
      properties:
        model:
          type: string
          description: |-
            调用的模型名称。支持 Qwen 大语言模型（商业版和开源版）、Qwen-Coder、数学模型、DeepSeek（阿里云直供、硅基流动直供）、Kimi（阿里云直供）、GLM（阿里云直供）、MiniMax（阿里云直供、稀宇科技直供）。模型列表详见[文本生成 — Qwen](/developer-guides/getting-started/text-generation-models)。

            其中三方直供模型（如硅基流动直供的 DeepSeek）调用前需先在模型市场开通对应第三方服务商的服务。

            qwen4-max 需使用多模态端点 `/api/v1/services/aigc/multimodal-generation/generation`，即使只传入文本也不使用本接口。
          example: qwen-plus
        input:
          type: object
          required:
            - messages
          description: 模型的输入。
          properties:
            messages:
              type: array
              description: 对话上下文，以有序的消息列表形式提供。每条消息为 system、user、assistant 或 tool 消息对象。
              items:
                $ref: "#/components/schemas/Message"
        parameters:
          $ref: "#/components/schemas/TextParameters"
    DashScopeMultimodalRequest:
      type: object
      required:
        - model
        - input
      properties:
        model:
          type: string
          description: 调用的多模态模型名称，如 `qwen4-max`、`qwen3.7-plus` 或 `qwen3-vl-plus`。
          example: qwen3-vl-plus
        input:
          type: object
          required:
            - messages
          description: 模型的输入。
          properties:
            messages:
              type: array
              description: 对话上下文。对于多模态模型，用户消息的 `content` 字段为内容部分的数组（文本、图像、视频）。
              items:
                $ref: "#/components/schemas/MultimodalMessage"
        parameters:
          $ref: "#/components/schemas/MultimodalParameters"
    Message:
      oneOf:
        - title: 系统消息
          type: object
          required:
            - role
            - content
          description: 设置模型的角色、语气、任务目标或约束条件。通常放在 messages 数组的首位。QwQ 模型请勿设置此消息。QVQ 模型设置后不生效。
          properties:
            role:
              type: string
              enum:
                - system
              description: 固定为 `system`。
            content:
              type: string
              description: 为模型设定上下文的系统消息内容。
        - title: 用户消息
          type: object
          required:
            - role
            - content
          description: 向模型传递问题、指令或上下文信息。
          properties:
            role:
              type: string
              enum:
                - user
              description: 固定为 `user`。
            content:
              oneOf:
                - type: string
                  description: 纯文本输入。
                - type: array
                  description: 多模态输入（图像、视频、文件）或显式缓存的内容部分数组。
                  items:
                    type: object
                    properties:
                      text:
                        type: string
                        description: 输入文本。
                      image:
                        type: string
                        description: 图像，支持公开 URL、base64（data:image/<format>;base64,<data>）或本地文件路径。适用模型：Qwen-VL、QVQ。使用示例详见[视觉理解指南](/developer-guides/multimodal/vision)。
                      video:
                        oneOf:
                          - type: string
                          - type: array
                            items:
                              type: string
                        description: |-
                          Qwen4-Max、Qwen3.8、Qwen3.7、Qwen3.6、Qwen3.5 系列以公网 URL 图像列表传入视频时，支持 4–8000 张图片；以 Base64 图像列表传入时，最多 250 张图片。

                          视频，支持文件 URL（字符串）或图像 URL 列表（数组）。适用模型：Qwen-VL、QVQ。使用示例详见[视觉理解指南](/developer-guides/multimodal/vision)。
                      fps:
                        type: number
                        minimum: 0.1
                        maximum: 10
                        description: |-
                          视频抽帧的帧率。取值范围：[0.1, 10]。默认值：2.0。

                          `fps` 参数有两个作用：
                          - **抽帧频率**：传入视频文件时，控制抽帧的频率（每 1/fps 秒抽取一帧）。适用于 Qwen-VL 和 QVQ 模型。
                          - **时序理解**：告知模型相邻帧之间的时间间隔，帮助模型理解视频的时序动态。适用于视频文件和图像列表，适合事件时间定位或按片段进行内容总结。支持 Qwen3.5、Qwen3-VL、Qwen2.5-VL 和 QVQ 模型。

                          较大的 `fps` 值适合高速运动场景（体育、动作片）。较小的值适合长视频或静态内容。
                      max_frames:
                        type: integer
                        description: |-
                          视频最大抽帧数。如果计算得到的帧数超过此限制，系统会均匀采样以保持在限制范围内。

                          **各模型的默认值和最大值：**
                          - qwen3.7 系列、qwen3.6 系列、qwen3.5 系列：**8000**
                          - qwen3-vl-plus 系列：**2000**

                          使用 OpenAI 兼容 API 时不支持自定义 `max_frames`，API 会自动使用各模型的默认值。
                      min_pixels:
                        type: integer
                        description: |-
                          输入图像或视频帧的最小像素数。低于此阈值的图像会被放大。

                          **各模型默认值：**

                          **图像输入**：
                          - qwen4-max、Qwen3.7、Qwen3.6、Qwen3.5、Qwen3-VL：最小值和默认值 = **65536**
                          - Qwen2.5-VL 开源系列、QVQ 系列：最小值和默认值 = **3136**

                          **视频输入**（视频文件或图像列表）：
                          - `qwen4-max`、`qwen3-omni-flash`、`qwen3-vl-plus`、`qwen3.5-122b-a10b`、`qwen3.5-27b`、`qwen3.5-35b-a3b`、`qwen3.5-397b-a17b`、`qwen3.5-flash`、`qwen3.5-flash-2026-02-23`、`qwen3.5-omni-flash`、`qwen3.5-omni-flash-2026-03-15`、`qwen3.5-omni-plus`、`qwen3.5-omni-plus-2026-03-15`、`qwen3.5-plus`、`qwen3.5-plus-2026-02-15`、`qwen3.5-plus-2026-04-20`、`qwen3.6-27b`、`qwen3.6-35b-a3b`、`qwen3.6-flash`、`qwen3.6-flash-2026-04-16`、`qwen3.6-plus`、`qwen3.6-plus-2026-04-02`、`qwen3.7-flash`、`qwen3.7-flash-2026-07-15`、`qwen3.7-max-2026-06-08`、`qwen3.7-plus`、`qwen3.7-plus-2026-05-26`、`qwen3.8-27b`、`qwen3.8-flash`、`qwen3.8-max`、`qwen3.8-max-0902`、`qwen3.8-omni-flash`：默认值 = **65536**，最小值 = **4096**
                          - `kimi-k2.5`、`kimi-k2.6`、`kimi-k2.7-code`：最小值 = **3136**
                          - Qwen2.5-VL 开源系列、QVQ 系列：默认值 = **50176**，最小值 = **3136**
                      max_pixels:
                        type: integer
                        description: |-
                          输入图像或视频帧的最大像素数。像素数在 [min_pixels, max_pixels] 范围内的图像按原始分辨率处理。超过 max_pixels 的图像会被缩小。

                          **图像输入**（取决于 `vl_high_resolution_images`）：

                          当 `vl_high_resolution_images` 为 **false** 时：
                          - Qwen3.7、Qwen3.6、Qwen3.5、Qwen3-VL：默认值 = **2621440**，最大值 = **16777216**
                          - Qwen2.5-VL 开源系列、QVQ 系列：默认值 = **1003520**，最大值 = **12845056**

                          当 `vl_high_resolution_images` 为 **true** 时：
                          - Qwen3.7、Qwen3.6、Qwen3.5、Qwen3-VL：max_pixels **被忽略**，固定为 **16777216**
                          - Qwen2.5-VL 开源系列、QVQ 系列：max_pixels **被忽略**，固定为 **12845056**
                          - **qwen4-max**：未传 `max_pixels` 时按 `detail` 默认值处理，`high` 按原图分辨率处理、上限 16777216 像素，`low` 和 `auto` 上限 2621440 像素；显式传入的 `max_pixels` 优先，最大 16777216。

                          **视频输入**（视频文件或图像列表）：

                          同时设置 `min_pixels` 和 `max_pixels` 时，`max_pixels` 不得小于 `min_pixels`。

                          - `qwen4-max`、`qwen3-vl-plus`、`qwen3.5-122b-a10b`、`qwen3.5-27b`、`qwen3.5-35b-a3b`、`qwen3.5-397b-a17b`、`qwen3.5-flash`、`qwen3.5-flash-2026-02-23`、`qwen3.5-omni-flash`、`qwen3.5-omni-flash-2026-03-15`、`qwen3.5-omni-plus`、`qwen3.5-omni-plus-2026-03-15`、`qwen3.5-plus`、`qwen3.5-plus-2026-02-15`、`qwen3.5-plus-2026-04-20`、`qwen3.6-27b`、`qwen3.6-35b-a3b`、`qwen3.6-flash`、`qwen3.6-flash-2026-04-16`、`qwen3.6-plus`、`qwen3.6-plus-2026-04-02`、`qwen3.7-flash`、`qwen3.7-flash-2026-07-15`、`qwen3.7-max-2026-06-08`、`qwen3.7-plus`、`qwen3.7-plus-2026-05-26`、`qwen3.8-27b`、`qwen3.8-flash`、`qwen3.8-max`、`qwen3.8-max-0902`、`qwen3.8-omni-flash`：默认值 = **655360**，最大值 = **2048000**
                          - `qwen3-omni-flash`：默认值 = **655360**，最大值 = **786432**
                          - `kimi-k2.5`、`kimi-k2.6`、`kimi-k2.7-code`：最大值 = **1568000**
                          - 其他 Qwen3-VL 开源模型：默认值 = **655360**，最大值 = **786432**
                          - Qwen2.5-VL 开源系列、QVQ 系列：默认值 = **501760**，最大值 = **602112**
                      total_pixels:
                        type: integer
                        description: |-
                          视频抽帧后的总像素预算。

                          **最大值**：
                          - **`268435456`**：`qwen4-max`、`qwen3.8-max`、`qwen3.8-max-0902`（qwen4-max 上游未定义默认值）
                          - **`234881024`**：`qwen3.5-plus`、`qwen3.5-plus-2026-02-15`、`qwen3.5-plus-2026-04-20`、`qwen3.6-plus`、`qwen3.6-plus-2026-04-02`、`qwen3.7-max-2026-06-08`、`qwen3.7-plus`、`qwen3.7-plus-2026-05-26`
                          - **`819200000`**：`qwen3.5-122b-a10b`、`qwen3.5-27b`、`qwen3.5-35b-a3b`、`qwen3.5-397b-a17b`、`qwen3.5-flash`、`qwen3.5-flash-2026-02-23`、`qwen3.6-27b`、`qwen3.6-35b-a3b`、`qwen3.6-flash`、`qwen3.6-flash-2026-04-16`、`qwen3.7-flash`、`qwen3.7-flash-2026-07-15`、`qwen3.8-27b`、`qwen3.8-flash`
                          - **`184549376`**：`qwen3.5-omni-flash`、`qwen3.5-omni-flash-2026-03-15`、`qwen3.5-omni-plus`、`qwen3.5-omni-plus-2026-03-15`、`qwen3.8-omni-flash`
                          - **`16777216`**：`qwen3-omni-flash`
                          - **`102760448`**：`kimi-k2.5`、`kimi-k2.6`、`kimi-k2.7-code`
                          - **`134217728`**：`qwen3-vl-plus`
                      file:
                        type: string
                        description: 文档的公开 URL（PDF、DOCX 等）。适用模型：Qwen-VL。
                      cache_control:
                        type: object
                        description: 启用显式缓存。仅支持具有显式缓存功能的模型。
                        properties:
                          type:
                            type: string
                            enum:
                              - ephemeral
                      file_url:
                        type: string
                        description: PDF 的公网 URL。
                      file_data:
                        type: string
                        description: Base64 PDF Data URI（data:application/pdf;base64,...），使用时必须同时传 filename。
                      filename:
                        type: string
                      detail:
                        type: string
                        enum:
                          - high
                          - low
                          - auto
                        description: 图像处理精度，控制输入图像的分辨率和 Token 消耗；高分辨率 high 模式通常消耗更多输入 Token。自 Qwen4 起，Max、Plus 和 Flash 模型支持此参数，默认值为 high。未传 max_pixels 时：high 按原图分辨率处理，上限 16777216 像素；low 和 auto 上限 2621440。显式 max_pixels 优先，最大 16777216。Chat 的 detail 可在 image_url 内或与其同级；DashScope 与 image 同级。
              description: 消息内容。纯文本输入使用字符串；多模态输入（图像、视频、文件）或显式缓存使用数组。
        - title: 助手消息
          type: object
          required:
            - role
          description: 模型对用户消息的回复。
          properties:
            role:
              type: string
              enum:
                - assistant
              description: 固定为 `assistant`。
            content:
              type: string
              nullable: true
              description: 消息内容。存在 `tool_calls` 时非必填。
            tool_calls:
              type: array
              description: 模型请求的工具调用。包含前一次模型响应中的一个或多个工具调用对象。
              items:
                $ref: "#/components/schemas/ToolCall"
            partial:
              type: boolean
              description: 是否启用前缀续写。支持的模型详见[前缀续写](/developer-guides/text-generation/partial-mode)。
            encrypted_content:
              type: string
              description: qwen4-max 开启摘要后返回完整思维链密文。每轮开启摘要并原样回传所属消息的密文；不可截断、重新编码、修改或拼接多轮密文。摘要不能替代历史思维链。未产生思考或加密失败时可能缺失。 [CoT summary](/developer-guides/text-generation/cot-summary).
            reasoning_content:
              type: string
              description: 历史 assistant 消息的思维链。未启用摘要时，preserve_thinking=true 需完整回传此字段；摘要模式使用 encrypted_content。
        - title: 工具消息
          type: object
          required:
            - role
            - content
          description: 工具函数调用的输出结果。
          properties:
            role:
              type: string
              enum:
                - tool
              description: 固定为 `tool`。
            content:
              type: string
              description: 工具函数的输出结果。必须为字符串。
            tool_call_id:
              type: string
              description: 此消息对应的工具调用 ID。可从 `response.output.choices[0].message.tool_calls[$index].id` 获取。
    MultimodalMessage:
      oneOf:
        - title: 用户消息
          type: object
          required:
            - role
            - content
          description: 向模型传递包含多模态内容的问题、指令或上下文信息。
          properties:
            role:
              type: string
              enum:
                - user
              description: 固定为 `user`。
            content:
              type: array
              description: 内容部分的数组。每个部分可包含 text、image、video、file 或 cache_control 属性。
              items:
                type: object
                properties:
                  text:
                    type: string
                    description: 输入文本。
                  image:
                    type: string
                    description: 图像，支持公开 URL、base64（data:image/<format>;base64,<data>）或本地文件路径。适用模型：Qwen-VL、QVQ。使用示例详见[视觉理解指南](/developer-guides/multimodal/vision)。
                  video:
                    oneOf:
                      - type: string
                      - type: array
                        items:
                          type: string
                    description: |-
                      Qwen4-Max、Qwen3.8、Qwen3.7、Qwen3.6、Qwen3.5 系列以公网 URL 图像列表传入视频时，支持 4–8000 张图片；以 Base64 图像列表传入时，最多 250 张图片。

                      视频，支持文件 URL（字符串）或图像 URL 列表（数组）。适用模型：Qwen-VL、QVQ。使用示例详见[视觉理解指南](/developer-guides/multimodal/vision)。
                  fps:
                    type: number
                    minimum: 0.1
                    maximum: 10
                    description: |-
                      视频抽帧的帧率。取值范围：[0.1, 10]。默认值：2.0。

                      `fps` 参数有两个作用：
                      - **抽帧频率**：传入视频文件时，控制抽帧的频率（每 1/fps 秒抽取一帧）。适用于 Qwen-VL 和 QVQ 模型。
                      - **时序理解**：告知模型相邻帧之间的时间间隔，帮助模型理解视频的时序动态。适用于视频文件和图像列表，适合事件时间定位或按片段进行内容总结。支持 Qwen3.5、Qwen3-VL、Qwen2.5-VL 和 QVQ 模型。

                      较大的 `fps` 值适合高速运动场景（体育、动作片）。较小的值适合长视频或静态内容。
                  max_frames:
                    type: integer
                    description: |-
                      视频最大抽帧数。如果计算得到的帧数超过此限制，系统会均匀采样以保持在限制范围内。

                      **各模型的默认值和最大值：**
                      - qwen3.7 系列、qwen3.6 系列、qwen3.5 系列：**8000**
                      - qwen3-vl-plus 系列：**2000**

                      使用 OpenAI 兼容 API 时不支持自定义 `max_frames`，API 会自动使用各模型的默认值。
                  min_pixels:
                    type: integer
                    description: |-
                      输入图像或视频帧的最小像素数。低于此阈值的图像会被放大。

                      **各模型默认值：**

                      **图像输入**：
                      - qwen4-max、Qwen3.7、Qwen3.6、Qwen3.5、Qwen3-VL：最小值和默认值 = **65536**
                      - Qwen2.5-VL 开源系列、QVQ 系列：最小值和默认值 = **3136**

                      **视频输入**（视频文件或图像列表）：
                      - `qwen4-max`、`qwen3-omni-flash`、`qwen3-vl-plus`、`qwen3.5-122b-a10b`、`qwen3.5-27b`、`qwen3.5-35b-a3b`、`qwen3.5-397b-a17b`、`qwen3.5-flash`、`qwen3.5-flash-2026-02-23`、`qwen3.5-omni-flash`、`qwen3.5-omni-flash-2026-03-15`、`qwen3.5-omni-plus`、`qwen3.5-omni-plus-2026-03-15`、`qwen3.5-plus`、`qwen3.5-plus-2026-02-15`、`qwen3.5-plus-2026-04-20`、`qwen3.6-27b`、`qwen3.6-35b-a3b`、`qwen3.6-flash`、`qwen3.6-flash-2026-04-16`、`qwen3.6-plus`、`qwen3.6-plus-2026-04-02`、`qwen3.7-flash`、`qwen3.7-flash-2026-07-15`、`qwen3.7-max-2026-06-08`、`qwen3.7-plus`、`qwen3.7-plus-2026-05-26`、`qwen3.8-27b`、`qwen3.8-flash`、`qwen3.8-max`、`qwen3.8-max-0902`、`qwen3.8-omni-flash`：默认值 = **65536**，最小值 = **4096**
                      - `kimi-k2.5`、`kimi-k2.6`、`kimi-k2.7-code`：最小值 = **3136**
                      - Qwen2.5-VL 开源系列、QVQ 系列：默认值 = **50176**，最小值 = **3136**
                  max_pixels:
                    type: integer
                    description: |-
                      输入图像或视频帧的最大像素数。像素数在 [min_pixels, max_pixels] 范围内的图像按原始分辨率处理。超过 max_pixels 的图像会被缩小。

                      **图像输入**（取决于 `vl_high_resolution_images`）：

                      当 `vl_high_resolution_images` 为 **false** 时：
                      - Qwen3.7、Qwen3.6、Qwen3.5、Qwen3-VL：默认值 = **2621440**，最大值 = **16777216**
                      - Qwen2.5-VL 开源系列、QVQ 系列：默认值 = **1003520**，最大值 = **12845056**

                      当 `vl_high_resolution_images` 为 **true** 时：
                      - Qwen3.7、Qwen3.6、Qwen3.5、Qwen3-VL：max_pixels **被忽略**，固定为 **16777216**
                      - Qwen2.5-VL 开源系列、QVQ 系列：max_pixels **被忽略**，固定为 **12845056**
                      - **qwen4-max**：未传 `max_pixels` 时按 `detail` 默认值处理，`high` 按原图分辨率处理、上限 16777216 像素，`low` 和 `auto` 上限 2621440 像素；显式传入的 `max_pixels` 优先，最大 16777216。

                      **视频输入**（视频文件或图像列表）：

                      同时设置 `min_pixels` 和 `max_pixels` 时，`max_pixels` 不得小于 `min_pixels`。

                      - `qwen4-max`、`qwen3-vl-plus`、`qwen3.5-122b-a10b`、`qwen3.5-27b`、`qwen3.5-35b-a3b`、`qwen3.5-397b-a17b`、`qwen3.5-flash`、`qwen3.5-flash-2026-02-23`、`qwen3.5-omni-flash`、`qwen3.5-omni-flash-2026-03-15`、`qwen3.5-omni-plus`、`qwen3.5-omni-plus-2026-03-15`、`qwen3.5-plus`、`qwen3.5-plus-2026-02-15`、`qwen3.5-plus-2026-04-20`、`qwen3.6-27b`、`qwen3.6-35b-a3b`、`qwen3.6-flash`、`qwen3.6-flash-2026-04-16`、`qwen3.6-plus`、`qwen3.6-plus-2026-04-02`、`qwen3.7-flash`、`qwen3.7-flash-2026-07-15`、`qwen3.7-max-2026-06-08`、`qwen3.7-plus`、`qwen3.7-plus-2026-05-26`、`qwen3.8-27b`、`qwen3.8-flash`、`qwen3.8-max`、`qwen3.8-max-0902`、`qwen3.8-omni-flash`：默认值 = **655360**，最大值 = **2048000**
                      - `qwen3-omni-flash`：默认值 = **655360**，最大值 = **786432**
                      - `kimi-k2.5`、`kimi-k2.6`、`kimi-k2.7-code`：最大值 = **1568000**
                      - 其他 Qwen3-VL 开源模型：默认值 = **655360**，最大值 = **786432**
                      - Qwen2.5-VL 开源系列、QVQ 系列：默认值 = **501760**，最大值 = **602112**
                  total_pixels:
                    type: integer
                    description: |-
                      视频抽帧后的总像素预算。

                      **最大值**：
                      - **`268435456`**：`qwen4-max`、`qwen3.8-max`、`qwen3.8-max-0902`（qwen4-max 上游未定义默认值）
                      - **`234881024`**：`qwen3.5-plus`、`qwen3.5-plus-2026-02-15`、`qwen3.5-plus-2026-04-20`、`qwen3.6-plus`、`qwen3.6-plus-2026-04-02`、`qwen3.7-max-2026-06-08`、`qwen3.7-plus`、`qwen3.7-plus-2026-05-26`
                      - **`819200000`**：`qwen3.5-122b-a10b`、`qwen3.5-27b`、`qwen3.5-35b-a3b`、`qwen3.5-397b-a17b`、`qwen3.5-flash`、`qwen3.5-flash-2026-02-23`、`qwen3.6-27b`、`qwen3.6-35b-a3b`、`qwen3.6-flash`、`qwen3.6-flash-2026-04-16`、`qwen3.7-flash`、`qwen3.7-flash-2026-07-15`、`qwen3.8-27b`、`qwen3.8-flash`
                      - **`184549376`**：`qwen3.5-omni-flash`、`qwen3.5-omni-flash-2026-03-15`、`qwen3.5-omni-plus`、`qwen3.5-omni-plus-2026-03-15`、`qwen3.8-omni-flash`
                      - **`16777216`**：`qwen3-omni-flash`
                      - **`102760448`**：`kimi-k2.5`、`kimi-k2.6`、`kimi-k2.7-code`
                      - **`134217728`**：`qwen3-vl-plus`
                  file:
                    type: string
                    description: 文档的公开 URL（PDF、DOCX 等）。适用模型：Qwen-VL。
                  cache_control:
                    type: object
                    description: 启用显式缓存。仅支持具有显式缓存功能的模型。
                    properties:
                      type:
                        type: string
                        enum:
                          - ephemeral
                  file_url:
                    type: string
                    description: PDF 的公网 URL。
                  file_data:
                    type: string
                    description: Base64 PDF Data URI（data:application/pdf;base64,...），使用时必须同时传 filename。
                  filename:
                    type: string
                  detail:
                    type: string
                    enum:
                      - high
                      - low
                      - auto
                    description: 图像处理精度，控制输入图像的分辨率和 Token 消耗；高分辨率 high 模式通常消耗更多输入 Token。自 Qwen4 起，Max、Plus 和 Flash 模型支持此参数，默认值为 high。未传 max_pixels 时：high 按原图分辨率处理，上限 16777216 像素；low 和 auto 上限 2621440。显式 max_pixels 优先，最大 16777216。Chat 的 detail 可在 image_url 内或与其同级；DashScope 与 image 同级。
        - title: 助手消息
          type: object
          required:
            - role
          description: 模型对用户消息的回复。
          properties:
            role:
              type: string
              enum:
                - assistant
              description: 固定为 `assistant`。
            content:
              type: array
              description: 模型响应中的内容部分数组。
              items:
                oneOf:
                  - title: 文本
                    type: object
                    properties:
                      text:
                        type: string
                        description: 输入文本。
                  - title: 图像
                    type: object
                    properties:
                      image:
                        type: string
                        description: 图像，支持公开 URL、base64（data:image/<format>;base64,<data>）或本地文件路径。适用模型：Qwen-VL、QVQ。使用示例详见[视觉理解指南](/developer-guides/multimodal/vision)。
                      detail:
                        type: string
                        enum:
                          - high
                          - low
                          - auto
                        description: 图像处理精度，控制输入图像的分辨率和 Token 消耗；高分辨率 high 模式通常消耗更多输入 Token。自 Qwen4 起，Max、Plus 和 Flash 模型支持此参数，默认值为 high。未传 max_pixels 时：high 按原图分辨率处理，上限 16777216 像素；low 和 auto 上限 2621440。显式 max_pixels 优先，最大 16777216。Chat 的 detail 可在 image_url 内或与其同级；DashScope 与 image 同级。
                  - title: 视频
                    type: object
                    properties:
                      video:
                        oneOf:
                          - type: string
                          - type: array
                            items:
                              type: string
                        description: |-
                          Qwen4-Max、Qwen3.8、Qwen3.7、Qwen3.6、Qwen3.5 系列以公网 URL 图像列表传入视频时，支持 4–8000 张图片；以 Base64 图像列表传入时，最多 250 张图片。

                          视频，支持文件 URL（字符串）或图像 URL 列表（数组）。适用模型：Qwen-VL、QVQ。使用示例详见[视觉理解指南](/developer-guides/multimodal/vision)。
                      fps:
                        type: number
                        minimum: 0.1
                        maximum: 10
                        description: |-
                          视频抽帧的帧率。取值范围：[0.1, 10]。默认值：2.0。

                          `fps` 参数有两个作用：
                          - **抽帧频率**：传入视频文件时，控制抽帧的频率（每 1/fps 秒抽取一帧）。适用于 Qwen-VL 和 QVQ 模型。
                          - **时序理解**：告知模型相邻帧之间的时间间隔，帮助模型理解视频的时序动态。适用于视频文件和图像列表，适合事件时间定位或按片段进行内容总结。支持 Qwen3.5、Qwen3-VL、Qwen2.5-VL 和 QVQ 模型。

                          较大的 `fps` 值适合高速运动场景（体育、动作片）。较小的值适合长视频或静态内容。
                      max_frames:
                        type: integer
                        description: |-
                          视频最大抽帧数。如果计算得到的帧数超过此限制，系统会均匀采样以保持在限制范围内。

                          **各模型的默认值和最大值：**
                          - qwen3.7 系列、qwen3.6 系列、qwen3.5 系列：**8000**
                          - qwen3-vl-plus 系列：**2000**

                          使用 OpenAI 兼容 API 时不支持自定义 `max_frames`，API 会自动使用各模型的默认值。
                      min_pixels:
                        type: integer
                        description: |-
                          输入图像或视频帧的最小像素数。低于此阈值的图像会被放大。

                          **各模型默认值：**

                          **图像输入**：
                          - qwen4-max、Qwen3.7、Qwen3.6、Qwen3.5、Qwen3-VL：最小值和默认值 = **65536**
                          - Qwen2.5-VL 开源系列、QVQ 系列：最小值和默认值 = **3136**

                          **视频输入**（视频文件或图像列表）：
                          - `qwen4-max`、`qwen3-omni-flash`、`qwen3-vl-plus`、`qwen3.5-122b-a10b`、`qwen3.5-27b`、`qwen3.5-35b-a3b`、`qwen3.5-397b-a17b`、`qwen3.5-flash`、`qwen3.5-flash-2026-02-23`、`qwen3.5-omni-flash`、`qwen3.5-omni-flash-2026-03-15`、`qwen3.5-omni-plus`、`qwen3.5-omni-plus-2026-03-15`、`qwen3.5-plus`、`qwen3.5-plus-2026-02-15`、`qwen3.5-plus-2026-04-20`、`qwen3.6-27b`、`qwen3.6-35b-a3b`、`qwen3.6-flash`、`qwen3.6-flash-2026-04-16`、`qwen3.6-plus`、`qwen3.6-plus-2026-04-02`、`qwen3.7-flash`、`qwen3.7-flash-2026-07-15`、`qwen3.7-max-2026-06-08`、`qwen3.7-plus`、`qwen3.7-plus-2026-05-26`、`qwen3.8-27b`、`qwen3.8-flash`、`qwen3.8-max`、`qwen3.8-max-0902`、`qwen3.8-omni-flash`：默认值 = **65536**，最小值 = **4096**
                          - `kimi-k2.5`、`kimi-k2.6`、`kimi-k2.7-code`：最小值 = **3136**
                          - Qwen2.5-VL 开源系列、QVQ 系列：默认值 = **50176**，最小值 = **3136**
                      max_pixels:
                        type: integer
                        description: |-
                          输入图像或视频帧的最大像素数。像素数在 [min_pixels, max_pixels] 范围内的图像按原始分辨率处理。超过 max_pixels 的图像会被缩小。

                          **图像输入**（取决于 `vl_high_resolution_images`）：

                          当 `vl_high_resolution_images` 为 **false** 时：
                          - Qwen3.7、Qwen3.6、Qwen3.5、Qwen3-VL：默认值 = **2621440**，最大值 = **16777216**
                          - Qwen2.5-VL 开源系列、QVQ 系列：默认值 = **1003520**，最大值 = **12845056**

                          当 `vl_high_resolution_images` 为 **true** 时：
                          - Qwen3.7、Qwen3.6、Qwen3.5、Qwen3-VL：max_pixels **被忽略**，固定为 **16777216**
                          - Qwen2.5-VL 开源系列、QVQ 系列：max_pixels **被忽略**，固定为 **12845056**
                          - **qwen4-max**：未传 `max_pixels` 时按 `detail` 默认值处理，`high` 按原图分辨率处理、上限 16777216 像素，`low` 和 `auto` 上限 2621440 像素；显式传入的 `max_pixels` 优先，最大 16777216。

                          **视频输入**（视频文件或图像列表）：

                          同时设置 `min_pixels` 和 `max_pixels` 时，`max_pixels` 不得小于 `min_pixels`。

                          - `qwen4-max`、`qwen3-vl-plus`、`qwen3.5-122b-a10b`、`qwen3.5-27b`、`qwen3.5-35b-a3b`、`qwen3.5-397b-a17b`、`qwen3.5-flash`、`qwen3.5-flash-2026-02-23`、`qwen3.5-omni-flash`、`qwen3.5-omni-flash-2026-03-15`、`qwen3.5-omni-plus`、`qwen3.5-omni-plus-2026-03-15`、`qwen3.5-plus`、`qwen3.5-plus-2026-02-15`、`qwen3.5-plus-2026-04-20`、`qwen3.6-27b`、`qwen3.6-35b-a3b`、`qwen3.6-flash`、`qwen3.6-flash-2026-04-16`、`qwen3.6-plus`、`qwen3.6-plus-2026-04-02`、`qwen3.7-flash`、`qwen3.7-flash-2026-07-15`、`qwen3.7-max-2026-06-08`、`qwen3.7-plus`、`qwen3.7-plus-2026-05-26`、`qwen3.8-27b`、`qwen3.8-flash`、`qwen3.8-max`、`qwen3.8-max-0902`、`qwen3.8-omni-flash`：默认值 = **655360**，最大值 = **2048000**
                          - `qwen3-omni-flash`：默认值 = **655360**，最大值 = **786432**
                          - `kimi-k2.5`、`kimi-k2.6`、`kimi-k2.7-code`：最大值 = **1568000**
                          - 其他 Qwen3-VL 开源模型：默认值 = **655360**，最大值 = **786432**
                          - Qwen2.5-VL 开源系列、QVQ 系列：默认值 = **501760**，最大值 = **602112**
                      total_pixels:
                        type: integer
                        description: |-
                          视频抽帧后的总像素预算。

                          **最大值**：
                          - **`268435456`**：`qwen4-max`、`qwen3.8-max`、`qwen3.8-max-0902`（qwen4-max 上游未定义默认值）
                          - **`234881024`**：`qwen3.5-plus`、`qwen3.5-plus-2026-02-15`、`qwen3.5-plus-2026-04-20`、`qwen3.6-plus`、`qwen3.6-plus-2026-04-02`、`qwen3.7-max-2026-06-08`、`qwen3.7-plus`、`qwen3.7-plus-2026-05-26`
                          - **`819200000`**：`qwen3.5-122b-a10b`、`qwen3.5-27b`、`qwen3.5-35b-a3b`、`qwen3.5-397b-a17b`、`qwen3.5-flash`、`qwen3.5-flash-2026-02-23`、`qwen3.6-27b`、`qwen3.6-35b-a3b`、`qwen3.6-flash`、`qwen3.6-flash-2026-04-16`、`qwen3.7-flash`、`qwen3.7-flash-2026-07-15`、`qwen3.8-27b`、`qwen3.8-flash`
                          - **`184549376`**：`qwen3.5-omni-flash`、`qwen3.5-omni-flash-2026-03-15`、`qwen3.5-omni-plus`、`qwen3.5-omni-plus-2026-03-15`、`qwen3.8-omni-flash`
                          - **`16777216`**：`qwen3-omni-flash`
                          - **`102760448`**：`kimi-k2.5`、`kimi-k2.6`、`kimi-k2.7-code`
                          - **`134217728`**：`qwen3-vl-plus`
                  - title: 文件
                    type: object
                    properties:
                      file:
                        type: string
                        description: 文档的公开 URL（PDF、DOCX 等）。适用模型：Qwen-VL。
                      cache_control:
                        type: object
                        description: 启用显式缓存。仅支持具有显式缓存功能的模型。
                        properties:
                          type:
                            type: string
                            enum:
                              - ephemeral
            partial:
              type: boolean
              description: 是否启用前缀续写。支持的模型详见前缀续写。
            encrypted_content:
              type: string
              description: qwen4-max 开启摘要后返回完整思维链密文。每轮开启摘要并原样回传所属消息的密文；不可截断、重新编码、修改或拼接多轮密文。摘要不能替代历史思维链。未产生思考或加密失败时可能缺失。 [CoT summary](/developer-guides/text-generation/cot-summary).
            reasoning_content:
              type: string
              description: 历史 assistant 消息的思维链。未启用摘要时，preserve_thinking=true 需完整回传此字段；摘要模式使用 encrypted_content。
    ToolCall:
      type: object
      properties:
        id:
          type: string
          description: 工具调用的 ID。
        type:
          type: string
          enum:
            - function
          description: 工具类型。目前仅支持 `function`。
        function:
          type: object
          properties:
            name:
              type: string
              description: 工具函数的名称。
            arguments:
              type: string
              description: 工具的输入参数，为 JSON 字符串。
        index:
          type: integer
          description: 此工具调用在 tool_calls 数组中的索引。
    TextParameters:
      type: object
      description: 文本模型的可选生成参数。
      properties:
        result_format:
          type: string
          enum:
            - message
            - text
          default: text
          description: |-
            返回数据的格式。多轮对话时请设为 `message`。

            **默认值：**大多数模型默认为 `text`，但 Qwen3-VL、QwQ 和 Qwen3 开源模型默认为 `message`。

            使用 Qwen-VL/QVQ 模型时，设为 `text` 不生效。Qwen3-VL 和 Qwen3 模型在思考模式下只能设为 `message`。
        temperature:
          type: number
          minimum: 0
          exclusiveMaximum: 2
          description: |-
            采样温度。控制输出的多样性。较高的值使输出更多样化，较低的值使输出更确定。取值范围：[0, 2)。

            QVQ 模型请勿修改默认温度值。

            **默认 `temperature` 值：**
            - qwen4-max：思考模式文本、图像、视频均默认 1.0，非思考模式默认 0.7；qwen3.8-max 的视觉温度最低按 0.6 处理规则不适用于本模型
            - `qwen3.8-max`、`qwen3.8-flash`（思考模式）：视觉理解输入为 0.6，文本输入为 1.0；传入小于 0.6 的值会自动调整为 0.6
            - Qwen3.8（非思考模式）、Qwen3.7（非思考模式）、Qwen3.6（非思考模式）、Qwen3.5（非思考模式）、Qwen3（非思考模式）、Qwen3-Instruct 系列、Qwen3-Coder 系列、qwen-max 系列、qwen-plus 系列（非思考模式）、qwen-flash 系列（非思考模式）、qwen 开源系列、qwen-coder 系列、qwen-doc-turbo、Qwen3-VL（非思考模式）：0.7
            - QVQ 系列：0.5
            - qwen-audio-turbo 系列：0.00001
            - qwen-vl 系列：0.01
            - qwen-math 系列：0
            - Qwen3.7（思考模式）、Qwen3.6（思考模式）、Qwen3.5（思考模式）、Qwen3（思考模式）、Qwen3-Thinking、QwQ 系列：0.6
            - qwen-long 系列：1.0
            - qwen-plus-character：0.92
            - Qwen3-VL（思考模式）：0.8

            **第三方模型默认 `temperature` 值：**
            - DeepSeek 系列（阿里云直供）：deepseek-v4.1-flash、deepseek-v4.1-flash-1017、deepseek-v4-pro-0813、deepseek-v4-pro、deepseek-v4-flash-0731: 1.0
            - DeepSeek 系列（硅基流动直供）：siliconflow/deepseek-v3.2、siliconflow/deepseek-v3.1-terminus、siliconflow/deepseek-r1-0528、siliconflow/deepseek-v3-0324: 1.0
            - DeepSeek 系列（快手万擎直供）：vanchin/deepseek-v3.2-think（思考模式）: 0.6；vanchin/deepseek-v3.1-terminus: 0.7；vanchin/deepseek-v3.2-speciale、vanchin/deepseek-r1、vanchin/deepseek-v3、vanchin/deepseek-ocr: 1.0
            - Kimi 系列（阿里云直供）：kimi-k2.7-code、kimi-k2.6（思考模式）、kimi-k2.5（思考模式）: 1.0；kimi-k2.6（非思考模式）、kimi-k2.5（非思考模式）: 0.6
            - Kimi 系列（月之暗面直供）：kimi/kimi-k3、kimi/kimi-k3.1-pro、kimi/kimi-k3.1-pro-highspeed、kimi/kimi-k2.7-code-highspeed、kimi/kimi-k2.7-code、kimi/kimi-k2.6（思考模式）、kimi/kimi-k2.5（思考模式）: 1.0；kimi/kimi-k2.6（非思考模式）、kimi/kimi-k2.5（非思考模式）: 0.6
            - GLM 系列（阿里云直供）：glm-5.1、glm-5: 1.0
            - GLM 系列（智谱直供）：ZHIPU/GLM-5.1、ZHIPU/GLM-5: 0.6
            - MiniMax 系列（阿里云直供）：MiniMax-M2.5: 1.0
            - MiniMax 系列（稀宇科技直供）：MiniMax/MiniMax-M3、MiniMax/MiniMax-M2.7、MiniMax/MiniMax-M2.5、MiniMax/MiniMax-M2.1: 1.0
            - MiMo 系列（小米直供）：mimo-v2.5-pro: 1.0，范围 [0, 1.5]；xiaomi/mimo-v2.6-pro-ultraspeed: 1.0，不支持自定义，传入其他值时仍按 1.0 生效。
        top_p:
          type: number
          exclusiveMinimum: 0
          maximum: 1
          description: |-
            核采样阈值。较高的值使输出更多样化。取值范围：(0, 1.0]。

            **各模型默认值：**
            - qwen4-max：思考模式 **0.95**，非思考模式 **0.8**
            - Qwen3.7（思考模式）、Qwen3.6（非思考模式）、Qwen3.5（非思考模式）、Qwen3（非思考模式）、Qwen3-Instruct 系列、Qwen3-Coder 系列、qwen-max 系列、qwen-plus 系列（非思考模式）、qwen-flash 系列（非思考模式）、qwen 开源系列、qwen-coder 系列、qwen-long、qwq-32b-preview、qwen-doc-turbo、Qwen3-VL（非思考模式）：**0.8**
            - qwen2.5-vl-3b/7b/32b/72b-instruct：**0.001**
            - QVQ 系列：**0.5**
            - qwen-math 系列：**1.0**
            - Qwen3.7（思考模式）、Qwen3.6（思考模式）、Qwen3.5（思考模式）、Qwen3（思考模式）、Qwen3-VL（思考模式）、Qwen3-Thinking、QwQ 系列、qwen-plus-character：**0.95**
            - DeepSeek 系列（阿里云直供）：deepseek-v4.1-flash、deepseek-v4.1-flash-1017、deepseek-v4-pro-0813、deepseek-v4-pro、deepseek-v4-flash-0731: 0.95
            - DeepSeek 系列（硅基流动直供）：siliconflow/deepseek-v3.2、siliconflow/deepseek-v3.1-terminus、siliconflow/deepseek-r1-0528、siliconflow/deepseek-v3-0324: 1.0
            - DeepSeek 系列（快手万擎直供）：vanchin/deepseek-v3.2-think、vanchin/deepseek-v3.1-terminus: 0.95；vanchin/deepseep-v3.2-speciale: 0.9；vanchin/deepseek-r1: 0.8；vanchin/deepseek-v3、vanchin/deepseek-ocr: 1.0
            - Kimi 系列（阿里云直供）：kimi-k2.7-code、kimi-k2.6、kimi-k2.5: 0.95
            - Kimi 系列（月之暗面直供）：kimi/kimi-k3、kimi/kimi-k3.1-pro、kimi/kimi-k3.1-pro-highspeed、kimi/kimi-k2.7-code-highspeed、kimi/kimi-k2.7-code、kimi/kimi-k2.6、kimi/kimi-k2.5: 0.95
            - GLM 系列（阿里云直供）：0.95
            - GLM 系列（智谱直供）：ZHIPU/GLM-5.1、ZHIPU/GLM-5: 0.95
            - MiniMax 系列（阿里云直供）：MiniMax-M2.5: 0.95
            - MiniMax 系列（稀宇科技直供）：MiniMax/MiniMax-M2.7、MiniMax/MiniMax-M2.5、MiniMax/MiniMax-M2.1: 0.9
            - MiMo 系列（小米直供）：xiaomi/mimo-v2.5-pro: 0.95，范围 [0.01, 1.0]；xiaomi/mimo-v2.6-pro-ultraspeed: 0.95，不支持自定义，传入其他值时仍按 0.95 生效。

            QVQ 模型请勿修改默认 `top_p` 值。
        top_k:
          type: integer
          minimum: 0
          description: |-
            采样候选 token 集合的大小。较大的值增加随机性，较小的值增加确定性。如果为 `None` 或大于 100，则 top_k 不生效，仅 top_p 起作用。必须 >= 0。

            **各模型默认值：**
            - QVQ 系列：**10**
            - QwQ 系列：**40**
            - Qwen3-Omni-Flash 系列：**50**
            - GLM 系列（阿里云直供）：**20**
            - DeepSeek/Kimi/MiniMax 系列均不支持 top_k 参数
            - 所有其他模型：**20**

            QVQ 模型请勿修改默认 `top_k` 值。
        max_tokens:
          type: integer
          description: |-
            （即将废弃，新接入请使用 `max_completion_tokens`）生成的最大 token 数。达到限制时，生成停止且 `finish_reason` 为 `length`。不限制思考链长度。GLM 模型的默认值与最大值如下，其他模型的默认值与最大值均为模型的最大输出长度。qwen4-max 的 `max_tokens` 限制思考与最终回答的 Token 总数，思考模式最大 262144，非思考模式最大 131072；未传入时使用当前模式的最大值。
            - 阿里云直供（glm-5.3、glm-5.2、glm-5.2-fast-preview、glm-5.1、glm-5）：默认值 65536，最大值 131072
            - 智谱直供（ZHIPU/GLM-5.3、ZHIPU/GLM-5.3-Flash、ZHIPU/GLM-5.3-FlashX、ZHIPU/GLM-5.2、ZHIPU/GLM-5.1、ZHIPU/GLM-5）：默认值 65536，最大值 131072

            **注意：** 对于 GLM-5.2 及之后的 GLM 系列模型，`max_tokens` 的行为与 `max_completion_tokens` 一致——它限制包含思维链在内的总输出长度，而非仅限制最终回复。建议对 GLM-5.2 系列模型直接使用 `max_completion_tokens` 以获得更明确的语义控制。
          deprecated: true
        max_completion_tokens:
          type: integer
          description: |-
            限制模型本次响应中输出的最大 Token 数，包含思维链。达到限制时，生成停止且 `finish_reason` 为 `length`。GLM 模型的默认值与最大值见 `max_tokens` 参数中的说明，其他模型的默认值与最大值均为模型的最大输出长度。

            与 `max_tokens` 的区别：`max_completion_tokens` 始终限制模型完整输出（思维链 + 回答）；`max_tokens` 的具体限制范围随模型及 `thinking_budget` 设置而异，见上文说明。思考类模型推荐使用 `max_completion_tokens`。

            **支持以下模型：**
            - 千问 Max：Qwen3.7-Max 及之后的模型（qwen4-max 思考模式最大 262144，非思考模式最大 131072；未传入时使用当前模式的最大值）
            - 千问 Plus：Qwen3.5-Plus 及之后的模型
            - 千问 Flash：Qwen3.5-Flash 及之后的模型
            - Kimi：kimi-k2.5 及之后的模型
            - GLM：`max_tokens` 参数中列出的阿里云直供和智谱直供模型
            - MiniMax：MiniMax-M2.5 及之后的模型
            - DeepSeek：deepseek-v4-pro-0813、deepseek-v4-pro、deepseek-v4.1-flash 及之后的模型

            除 `max_tokens` 参数中列出的智谱直供 GLM 模型外，以上模型均不包含其他三方直供模型。实际输出 Token 数与设置值之间最多可能存在 10 个 Token 的误差。

            Java SDK 暂不支持该参数。通过 HTTP 调用时，请将 `max_completion_tokens` 放入 `parameters` 对象中。
        stream:
          type: boolean
          default: false
          description: "是否流式输出响应。HTTP 流式输出还需设置 `X-DashScope-SSE: enable` 请求头。Java SDK 流式输出请使用 `streamCall` 接口。"
        incremental_output:
          type: boolean
          default: false
          description: 流式输出时，是否仅返回新增的增量 token（true）还是返回到目前为止的完整累积文本（false）。
        enable_thinking:
          type: boolean
          description: 是否启用思考模式。适用于混合思考模型：Qwen3.7、Qwen3.6、Qwen3.5、Qwen3、Qwen3-VL 系列，以及 DeepSeek-V4-Pro/V4-Flash 系列（阿里云直供）、Kimi-K2.6/K2.5 系列（阿里云直供）、GLM 系列。qwen4-max、qwen3.8-max 默认开启思考模式。DeepSeek-V4 系列默认开启思考，可通过 `reasoning_effort` 参数调整推理力度。启用后，思考内容通过 `reasoning_content` 字段返回。Java SDK 为 enableThinking；通过 HTTP 调用时，请将 enable_thinking 放入 parameters 对象中。
        preserve_thinking:
          type: boolean
          default: false
          description: |-
            是否将对话历史中 assistant 消息的 reasoning_content 拼接至模型输入。适用于需要模型参考历史思考过程的场景。

            kimi/kimi-k3.1-pro 和 kimi/kimi-k3.1-pro-highspeed 支持此参数，默认关闭。

            目前支持 qwen4-max（默认开启，摘要模式需回传 encrypted_content）、qwen3.8-max（默认开启）、qwen3.8-max-0902（默认开启）、qwen3.7-max、qwen3.7-max-2026-05-20以及后续快照、qwen3.7-plus、qwen3.7-plus-2026-05-26、qwen3.6-plus、qwen3.6-plus-2026-04-02、qwen3.8-flash、qwen3.7-flash、qwen3.7-flash-2026-07-15、qwen3.6-flash、qwen3.6-flash-2026-04-16、kimi-k2.6（千问AI平台部署）、kimi-k2.7-code（千问AI平台部署，默认开启）、kimi/kimi-k2.7-code-highspeed（月之暗面直供，默认开启）、kimi/kimi-k2.7-code（月之暗面直供，默认开启）。

            - 若历史消息中不包含 reasoning_content，开启此参数不会报错，正常兼容。
            - 开启后，历史对话中的 reasoning_content 会计入输入 Token 数量并计费。

            通过 HTTP 调用时，请将 preserve_thinking 放入 parameters 对象中。暂不支持 Java SDK。

            **重要：** 使用 qwen4-max、qwen3.8-max 时，preserve_thinking 默认为 true，必须将历史对话中所有的 reasoning_content 完整回传。不支持将 reasoning_content 拼接到 content 字段中回传。
        thinking_budget:
          type: integer
          description: 思考链的最大长度。适用于 qwen4-max、Qwen3.7、Qwen3.6、Qwen3.5、Qwen3-VL、Qwen3、GLM（阿里云直供）和 Kimi（阿里云直供）系列模型，其中 kimi-k3 和 kimi-k3.1-pro 不支持该参数。默认为模型的最大思维链长度。qwen4-max 默认 131072，上限 262144；不支持同时设置 `reasoning_effort` 和 `thinking_budget`，`thinking_budget` 必须为正整数，不能设为 `0`。Java SDK 为 thinkingBudget。通过 HTTP 调用时，请将 thinking_budget 放入 parameters 对象中。
        reasoning_effort:
          type: string
          description: |-
            控制模型的推理力度。

            **qwen4-max：** 默认值 `high`。可选值映射：`minimal`/`low` → `low`，`medium`/`high` → `high`，`xhigh`/`max` → `xhigh`，`none` 关闭思考。仅设置档位时预算保持 131072；仅设置 `thinking_budget` 时，1–4096 → `low`，4097–131072 → `high`，131073–262144 → `xhigh`。不支持同时设置 `reasoning_effort` 和 `thinking_budget`。

            **kimi-k3.1-pro（千问AI平台部署）**：默认值为 `max`。可选值：`max`（深度推理）、`high`（增强推理）、`medium`（中度推理）、`low`（轻度推理）。`enable_thinking` 默认为 `true`，支持设为 `false` 关闭思考，但建议保持开启，关闭会显著影响模型输出效果。

            **Qwen3.8 系列：** 可选值：`low`、`medium`、`xhigh`。默认 `xhigh`。不支持与 thinking_budget 同时设置，同时设置会报错。两者支持互转：未设置 thinking_budget 时，reasoning_effort 自动映射 thinking_budget（`low`→4096，`medium`→16384，`xhigh`→262144）；未设置 reasoning_effort 时，thinking_budget 自动映射回 reasoning_effort（0-4096→`low`，4097-16384→`medium`，16385-262144→`xhigh`）；两者均未设置时，使用默认 thinking_budget（131072），默认 reasoning_effort（`xhigh`）。

            **DeepSeek-V4 与 GLM 系列：** 可选值：`high`（高力度推理）、`max`（最大力度推理）。low 和 medium 映射为 high，xhigh 映射为 max。适用于 glm-5.2、glm-5.1、glm-5、deepseek-v4-pro（阿里云直供）。

            **kimi/kimi-k3、kimi/kimi-k3.1-pro、kimi/kimi-k3.1-pro-highspeed（月之暗面直供）：** 默认值为 `max`，仅支持 `max`。

            **glm-5.3、ZHIPU/GLM-5.3、ZHIPU/GLM-5.3-Flash、ZHIPU/GLM-5.3-FlashX、kimi-k3（阿里云直供）：** 默认值：`max`。可选值：`max`（默认，深度推理）、`high`（增强推理）、`low`（轻度推理）。该模型始终开启思考，`enable_thinking` 仅支持 `true`，传入 `false` 会导致 API 请求失败。

            **deepseek-v4-flash-0731、deepseek-v4-pro-0813、deepseek-v4.1-flash、deepseek-v4.1-flash-1017：** 默认值：`high`。可选值：`max`（最大力度推理）、`high`（默认，高力度推理）、`low`（低力度推理）。出于兼容性考虑，`medium` 映射为 high，`xhigh` 映射为 high。

            通过 HTTP 调用时，请将 reasoning_effort 放入 parameters 对象中。
        clear_thinking:
          type: boolean
          default: false
          description: |-
            用于控制多轮对话中是否将历史轮次的 reasoning_content（思考过程）作为上下文输入给模型。仅 GLM 系列（glm-5.3、glm-5.2、glm-5.1、glm-5）模型支持。其中 glm-5.3 的默认值为 `true`，其余模型的默认值为 `false`。

            - `true`：开启。忽略历史轮次的 reasoning_content，仅使用可见文本、工具调用与结果等非推理内容作为上下文输入，可降低上下文长度与成本。
            - `false`（默认）：不开启。保留历史轮次的 reasoning_content 并随上下文一同提供给模型。若希望启用 Preserved Thinking，必须在 messages 中完整、未修改、按原顺序透传历史 reasoning_content，缺失、裁剪、改写或重排会导致效果下降或无法生效。

            通过 HTTP 调用时，请将 clear_thinking 放入 parameters 对象中。
        tool_stream:
          type: boolean
          default: false
          description: |-
            仅影响复杂工具参数的流式输出行为，仅在流式调用时生效。普通工具参数（所有参数类型均为 string）只要开启流式调用即可流式输出，`tool_stream` 对其无影响。复杂工具是指工具定义中某些参数类型为 array 或 object。当前仅 Qwen 和 GLM 系列支持。

            **Qwen 系列支持列表：**
            - qwen-max 系列：qwen3.8-max 系列、qwen3.7-max 系列的文本模态
            - qwen-plus 系列：qwen3.7-plus 系列、qwen3.6-plus 系列的文本模态，以及 qwen3.5-plus 系列的全模态
            - qwen-flash 系列：qwen3.8-flash 系列、qwen3.7-flash 系列、qwen3.6-flash 系列、qwen3.5-flash 的全模态

            **Qwen 系列使用参考：**
            - `tool_stream=false`：复杂工具参数会一次性输出，默认行为，复杂格式会更准确。
            - `tool_stream=true`：复杂工具参数会流式输出，复杂格式没有超时风险。

            **GLM 系列支持列表：** glm-5、glm-5.1（阿里云直供）。

            **GLM 系列使用参考：**
            - `tool_stream=false`：工具参数会一次性输出，默认行为，复杂格式会更准确。
            - `tool_stream=true`：工具参数会流式输出，复杂格式没有超时风险。

            通过 HTTP 调用时，请将 tool_stream 放入 parameters 对象中。
        enable_code_interpreter:
          type: boolean
          default: false
          description: 是否启用代码解释器功能。
        repetition_penalty:
          type: number
          description: |-
            token 重复惩罚系数。1.0 表示不惩罚，较高的值减少重复。必须为正数。qwen4-max 默认 1.0。

            **第三方模型默认值：**
            - GLM 系列（阿里云直供）：1.0

            QVQ 模型请勿修改默认 `repetition_penalty` 值。
        presence_penalty:
          type: number
          minimum: -2
          maximum: 2
          description: |-
            控制模型避免重复文本中已有内容的程度。取值范围：[-2.0, 2.0]。正值减少重复，负值增加重复。

            **各模型默认值：**
            - qwen4-max（非思考模式）、Qwen3.6（非思考模式）、Qwen3.5（非思考模式）、Qwen3（非思考模式）、Qwen3-Instruct 系列、qwen3-0.6b/1.7b/4b（思考模式）、QVQ 系列、qwen-max、qwen-max-latest、qwen2.5-vl 系列、Qwen3-VL（非思考模式）：**1.5**
            - qwen-plus/qwen-plus-latest/2025-04-28（思考模式）：**0.5**
            - 所有其他模型：**0.0**

            QVQ 模型请勿修改默认值。
        seed:
          type: integer
          minimum: 0
          description: 随机种子，用于结果复现。取值范围：[0, 2³¹−1]。使用相同的种子和参数时，模型会尽可能返回相同的结果。qwen4-max 默认 1234。
        stop:
          oneOf:
            - type: string
            - type: array
              items:
                oneOf:
                  - type: string
                  - type: integer
          description: 停止序列。当生成的文本包含指定的字符串或 token ID 时，生成立即停止。同一数组中不要混用字符串和 token ID。并非所有模型都支持，请查看模型文档。
        tools:
          type: array
          description: 用于函数调用的工具对象数组。使用工具时，必须将 `result_format` 设为 `message`。不支持 qwen-vl 系列模型。使用示例详见[函数调用指南](/developer-guides/tool-calling/function-calling)。
          items:
            type: object
            required:
              - type
              - function
            properties:
              type:
                type: string
                enum:
                  - function
                description: 工具类型。目前仅支持 `function`。
              function:
                type: object
                required:
                  - name
                  - description
                properties:
                  name:
                    type: string
                    description: 工具函数的名称。可包含字母、数字、下划线和连字符。最长 64 个字符。
                  description:
                    type: string
                    description: 工具函数的描述，帮助模型判断何时以及如何调用该函数。
                  parameters:
                    type: object
                    description: 描述函数参数的 JSON Schema 对象。默认为 `{}`。
        tool_choice:
          oneOf:
            - type: string
              enum:
                - auto
                - none
                - required
              description: "`auto`：模型自主选择工具策略。`none`：禁用此次请求的所有工具调用。`required`：强制调用至少一个工具，模型将始终返回工具调用信息。Qwen 系列模型暂不支持`required`：非思考模式下无法保证一定调用工具，思考模式下当前不支持`required`。"
              title: 工具选择策略
            - type: object
              description: '强制调用指定工具：`{"type": "function", "function": {"name": "the_function_to_call"}}`。'
              title: 指定函数
              required:
                - type
                - function
              properties:
                type:
                  type: string
                  enum:
                    - function
                  description: 工具类型，固定为function。
                function:
                  type: object
                  description: 指定要调用的函数。
                  required:
                    - name
                  properties:
                    name:
                      type: string
                      description: 函数名称，须与tools中定义的函数名称一致。
                      example: the_function_to_call
          default: auto
          description: 定义工具选择策略。思考模式的模型不支持强制指定工具。
        parallel_tool_calls:
          type: boolean
          default: false
          description: 是否启用并行工具调用。思考模式的模型在强制指定工具时不支持此功能。kimi/kimi-k3.1-pro 和 kimi/kimi-k3.1-pro-highspeed 不支持此参数。详见[并行工具调用](/developer-guides/tool-calling/function-calling)。
        response_format:
          type: object
          default:
            type: text
          description: 返回内容的格式。设为 `json_object` 时，必须在提示词中指示模型输出 JSON。
          properties:
            type:
              type: string
              enum:
                - text
                - json_object
                - json_schema
              description: 输出格式类型。`text`：纯文本。`json_object`：标准 JSON 字符串。`json_schema`：符合指定 schema 的 JSON。
            json_schema:
              type: object
              description: 当 `type` 为 `json_schema` 时必填。定义结构化输出的 JSON Schema。支持的模型详见[结构化输出](/developer-guides/text-generation/structured-output)。
              properties:
                name:
                  type: string
                  description: 唯一的 schema 名称（字母、数字、下划线、连字符；最长 64 个字符）。
                description:
                  type: string
                  description: schema 用途的描述。
                schema:
                  type: object
                  description: 定义输出数据结构的 JSON Schema 对象。
                strict:
                  type: boolean
                  default: false
                  description: 模型是否必须严格遵守所有 schema 约束。建议设为 `true`。
        logprobs:
          type: boolean
          default: false
          description: 是否返回输出 token 的对数概率。支持 qwen4-max、qwen-plus 系列的快照模型、qwen3-vl-plus 系列、Qwen3 开源模型。具体支持的模型请查看模型页面。
        top_logprobs:
          type: integer
          minimum: 0
          maximum: 5
          default: 0
          description: 每个生成步骤返回的最可能候选 token 数。有效值：0–5。仅在 `logprobs` 为 `true` 时生效。支持的模型与 `logprobs` 相同。
        n:
          type: integer
          minimum: 1
          maximum: 4
          default: 1
          description: 生成的响应数量。范围：1–4。支持 qwen4-max 和非思考模式的 Qwen3 模型。指定 `tools` 时固定为 1。会增加输出 token 消耗。kimi/kimi-k3.1-pro 和 kimi/kimi-k3.1-pro-highspeed 不支持此参数。
        vl_high_resolution_images:
          type: boolean
          default: false
          description: |-
            是否启用高分辨率图像处理。启用后使用固定分辨率策略，`max_pixels` 被忽略。默认值：false。以下固定分辨率及 `max_pixels` 规则适用于下方列出的模型（qwen4-max 除外）。

            **启用时（true）的像素限制：**
            - Qwen3.5 系列、Qwen3-VL 系列：固定为 **16777216** 像素（16384 个 token × 32×32 像素）
            - QVQ 系列和其他 Qwen2.5-VL 系列：固定为 **12845056** 像素（16384 个 token × 28×28 像素）

            为 `false` 时，像素限制由 `max_pixels` 决定。

            对 qwen4-max，即使 `vl_high_resolution_images=true`，显式传入的 `max_pixels` 仍生效。
        vl_enable_image_hw_output:
          type: boolean
          default: false
          description: 是否在响应中返回缩放后图像的尺寸（`image_hw` 字段）。流式输出时在最后一个数据块中返回。适用于 Qwen-VL 系列模型。
        enable_search:
          type: boolean
          default: false
          description: 模型在生成文本时是否使用互联网搜索结果进行参考。取值：true 启用互联网搜索，模型会将搜索结果作为文本生成过程中的参考信息，但模型会基于其内部逻辑判断是否使用互联网搜索结果；false 关闭互联网搜索。若开启后未联网搜索，可优化提示词，或设置 search_options 中的 forced_search 参数开启强制搜索。启用互联网搜索功能可能会增加 Token 的消耗。Java SDK 为 enableSearch；通过 HTTP 调用时，请将 enable_search 放入 parameters 对象中。详情参见[联网搜索](/developer-guides/tool-calling/web-search)。
        search_options:
          type: object
          description: 联网搜索的策略。仅当 enable_search 为 true 时生效。通过 HTTP 调用时，请将 search_options 放入 parameters 对象中。Java SDK 为 searchOptions。详情参见[联网搜索](/developer-guides/tool-calling/web-search)。
          properties:
            enable_source:
              type: boolean
              default: false
              description: 在返回结果中是否展示搜索到的信息。true 展示；false 不展示。
            enable_citation:
              type: boolean
              default: false
              description: 是否开启 [1] 或 [ref_1] 样式的角标标注功能。在 enable_source 为 true 时生效。true 开启；false 不开启。
            citation_format:
              type: string
              default: "[<number>]"
              enum:
                - "[<number>]"
                - "[ref_<number>]"
              description: 角标样式。在 enable_citation 为 true 时生效。[<number>] 角标形式为 [1]；[ref_<number>] 角标形式为 [ref_1]。
            forced_search:
              type: boolean
              default: false
              description: 是否强制开启搜索。true 强制开启；false 不强制开启。
            search_strategy:
              type: string
              default: turbo
              enum:
                - turbo
                - max
                - agent
              description: "搜索互联网信息的策略。turbo（默认）兼顾响应速度与搜索效果，适用于大多数场景；max 采用更全面的搜索策略，可调用多源搜索引擎，以获取更详尽的搜索结果，但响应时间可能更长；agent 可多次调用联网搜索工具与大模型，实现多轮信息检索与内容整合，该策略仅适用于 qwen3.7-max、qwen3.7-max-2026-05-20、qwen3.5-plus、qwen3.5-plus-2026-02-15、qwen3.5-flash、qwen3.5-flash-2026-02-23，启用时仅支持返回搜索来源（enable_source: true），其他联网搜索功能不可用。"
            enable_search_extension:
              type: boolean
              default: false
              description: 是否开启特定领域增强。true 开启；false 不开启。
            prepend_search_result:
              type: boolean
              default: false
              description: 在流式输出且 enable_source 为 true 时，配置第一个返回的数据包是否只包含搜索来源信息。true 只包含搜索来源信息；false 包含搜索来源信息与大模型回复信息。暂不支持 DashScope Java SDK。
        skill:
          type: array
          description: |-
            技能参数，用于启用特定生成技能（如 PPT 生成）。仅 `qwen-doc-turbo` 模型支持。详细用法请参见[生成 PPT](/developer-guides/text-generation/document-understanding#生成-ppt)。

            使用 `skill` 时，`stream` 必须设置为 `true`。

            通过 HTTP 调用时，请将 `skill` 放入 `parameters` 对象中。
          items:
            type: object
            required:
              - type
            properties:
              type:
                type: string
                enum:
                  - ppt
                description: |-
                  技能类型。当前支持：
                  - `ppt`：PPT 生成。
              mode:
                type: string
                enum:
                  - general
                  - creative
                default: general
                description: |-
                  PPT 生成模式。可选值：
                  - `general`（默认值）：模板模式，需配合 `template_id` 使用，生成 HTML 格式的 PPT。
                  - `creative`：创意模式，无需模板，生成图版 PPT（每页为图片）。
              template_id:
                type: string
                enum:
                  - news_01
                  - summary_01
                  - internet_01
                  - thesis_01
                description: |-
                  PPT 模板 ID。`mode` 为 `general` 或未设置 `mode` 时使用。可选值：
                  - `news_01`：新闻模板
                  - `summary_01`：总结模板
                  - `internet_01`：互联网模板
                  - `thesis_01`：论文模板
        thinking_display:
          type: string
          enum:
            - summarized
          description: 仅 qwen4-max，开启思维链摘要与加密。 [CoT summary](/developer-guides/text-generation/cot-summary).
        frequency_penalty:
          type: number
          description: 仅 qwen4-max。按 Token 已出现的次数施加惩罚，以调整重复内容生成。
    MultimodalParameters:
      type: object
      description: 多模态模型的可选生成参数。
      properties:
        result_format:
          type: string
          enum:
            - message
          default: message
          description: 返回数据的格式。多模态模型仅支持 `message`。
        temperature:
          type: number
          minimum: 0
          exclusiveMaximum: 2
          description: 采样温度。控制输出的多样性。取值范围：[0, 2)。qwen4-max：思考模式文本、图像、视频均默认 1.0，非思考模式默认 0.7；qwen3.8-max 的视觉温度最低按 0.6 处理规则不适用于本模型。QVQ 模型请勿修改默认温度值。
        top_p:
          type: number
          exclusiveMinimum: 0
          maximum: 1
          description: |-
            核采样阈值。取值范围：(0, 1.0]。

            **各模型默认值：**
            - qwen4-max：思考模式 **0.95**，非思考模式 **0.8**
            - Qwen3.5（非思考模式）、Qwen3-VL（非思考模式）：**0.8**
            - qwen2.5-vl-3b/7b/32b/72b-instruct：**0.001**
            - QVQ 系列：**0.5**
            - Qwen3.5（思考模式）、Qwen3-VL（思考模式）：**0.95**

            QVQ 模型请勿修改默认 `top_p` 值。
        top_k:
          type: integer
          minimum: 0
          description: |-
            采样候选 token 集合的大小。必须 >= 0。

            **各模型默认值：**
            - QVQ 系列：**10**
            - 所有其他模型：**20**

            QVQ 模型请勿修改默认 `top_k` 值。
        max_tokens:
          type: integer
          description: |-
            （即将废弃，新接入请使用 `max_completion_tokens`）生成的最大 token 数。

            qwen4-max 的 `max_tokens` 限制思考与最终回答的 Token 总数，思考模式最大 262144，非思考模式最大 131072；未传入时使用当前模式的最大值。以下旧版规则适用于其他模型。

            **注意：** 对于 GLM-5.2 及之后的 GLM 系列模型，`max_tokens` 的行为与 `max_completion_tokens` 一致——它限制包含思维链在内的总输出长度，而非仅限制最终回复。建议对 GLM-5.2 系列模型直接使用 `max_completion_tokens` 以获得更明确的语义控制。
          deprecated: true
        max_completion_tokens:
          type: integer
          description: |-
            限制模型本次响应中输出的最大 Token 数，包含思维链。达到限制时，生成停止且 `finish_reason` 为 `length`。GLM 模型的默认值与最大值见 `max_tokens` 参数中的说明，其他模型的默认值与最大值均为模型的最大输出长度。

            与 `max_tokens` 的区别：`max_completion_tokens` 始终限制模型完整输出（思维链 + 回答）；`max_tokens` 的具体限制范围随模型及 `thinking_budget` 设置而异，见上文说明。思考类模型推荐使用 `max_completion_tokens`。

            **支持以下模型：**
            - 千问 Max：Qwen3.7-Max 及之后的模型（qwen4-max 思考模式最大 262144，非思考模式最大 131072；未传入时使用当前模式的最大值）
            - 千问 Plus：Qwen3.5-Plus 及之后的模型
            - 千问 Flash：Qwen3.5-Flash 及之后的模型
            - Kimi：kimi-k2.5 及之后的模型
            - GLM：`max_tokens` 参数中列出的阿里云直供和智谱直供模型
            - MiniMax：MiniMax-M2.5 及之后的模型
            - DeepSeek：deepseek-v4-pro-0813、deepseek-v4-pro、deepseek-v4.1-flash 及之后的模型

            除 `max_tokens` 参数中列出的智谱直供 GLM 模型外，以上模型均不包含其他三方直供模型。实际输出 Token 数与设置值之间最多可能存在 10 个 Token 的误差。

            Java SDK 暂不支持该参数。通过 HTTP 调用时，请将 `max_completion_tokens` 放入 `parameters` 对象中。
        stream:
          type: boolean
          default: false
          description: "是否流式输出响应。HTTP 流式输出还需设置 `X-DashScope-SSE: enable` 请求头。"
        enable_thinking:
          type: boolean
          description: 是否为混合思考模型（Qwen3-VL）启用思考模式。思考内容通过 `reasoning_content` 返回。qwen4-max 默认开启思考模式（默认为 true）。
        thinking_budget:
          type: integer
          description: |-
            Qwen3-VL 模型思考链的最大长度。

            qwen4-max 默认 131072，上限 262144；不支持同时设置 `reasoning_effort` 和 `thinking_budget`，`thinking_budget` 必须为正整数，不能设为 `0`。
        repetition_penalty:
          type: number
          description: |-
            token 重复惩罚系数。必须为正数。1.0 表示不惩罚。qwen4-max 默认 1.0。

            QVQ 模型请勿修改默认 `repetition_penalty` 值。
        vl_high_resolution_images:
          type: boolean
          default: false
          description: |-
            是否启用高分辨率图像处理。启用后使用固定分辨率策略，`max_pixels` 被忽略。默认值：false。以下固定分辨率及 `max_pixels` 规则适用于下方列出的模型（qwen4-max 除外）。

            **启用时（true）的像素限制：**
            - Qwen3.5 系列、Qwen3-VL 系列：固定为 **16777216** 像素
            - QVQ 系列和其他 Qwen2.5-VL 系列：固定为 **12845056** 像素

            为 `false` 时，像素限制由 `max_pixels` 决定。

            对 qwen4-max，即使 `vl_high_resolution_images=true`，显式传入的 `max_pixels` 仍生效。
        vl_enable_image_hw_output:
          type: boolean
          default: false
          description: 是否在响应中返回图像高度和宽度信息（`image_hw` 字段）。适用于 Qwen-VL 系列模型。
        seed:
          type: integer
          minimum: 0
          description: 随机种子，用于结果复现。取值范围：[0, 2³¹−1]。qwen4-max 默认 1234。
        incremental_output:
          type: boolean
          default: false
          description: 流式输出时，是否仅返回新增的增量 token（true）还是返回到目前为止的完整累积文本（false）。
        stop:
          oneOf:
            - type: string
            - type: array
              items:
                oneOf:
                  - type: string
                  - type: integer
          description: 停止序列。当生成的文本包含指定的字符串或 token ID 时，生成立即停止。同一数组中不要混用字符串和 token ID。
        presence_penalty:
          type: number
          minimum: -2
          maximum: 2
          description: |-
            控制模型避免重复文本中已有内容的程度。取值范围：[-2.0, 2.0]。正值减少重复，负值增加重复。

            **各模型默认值：**
            - qwen4-max（非思考模式）、Qwen3.5（非思考模式）、QVQ 系列、Qwen3-VL（非思考模式）、qwen2.5-vl 系列：**1.5**
            - 所有其他模型：**0.0**

            QVQ 模型请勿修改默认值。
        logprobs:
          type: boolean
          default: false
          description: 是否返回输出 token 的对数概率。支持 qwen4-max、qwen3-vl-plus 系列（含稳定版本模型）以及 Qwen3 开源模型。
        top_logprobs:
          type: integer
          minimum: 0
          maximum: 5
          default: 0
          description: 每个生成步骤返回的最可能候选 token 数。有效值：0–5。仅在 `logprobs` 为 `true` 时生效。
        enable_search:
          type: boolean
          default: false
          description: 模型在生成文本时是否使用互联网搜索结果进行参考。取值：true 启用互联网搜索，模型会将搜索结果作为文本生成过程中的参考信息，但模型会基于其内部逻辑判断是否使用互联网搜索结果；false 关闭互联网搜索。若开启后未联网搜索，可优化提示词，或设置 search_options 中的 forced_search 参数开启强制搜索。启用互联网搜索功能可能会增加 Token 的消耗。Java SDK 为 enableSearch；通过 HTTP 调用时，请将 enable_search 放入 parameters 对象中。详情参见[联网搜索](/developer-guides/tool-calling/web-search)。
        search_options:
          type: object
          description: 联网搜索的策略。仅当 enable_search 为 true 时生效。通过 HTTP 调用时，请将 search_options 放入 parameters 对象中。Java SDK 为 searchOptions。详情参见[联网搜索](/developer-guides/tool-calling/web-search)。
          properties:
            enable_source:
              type: boolean
              default: false
              description: 在返回结果中是否展示搜索到的信息。true 展示；false 不展示。
            enable_citation:
              type: boolean
              default: false
              description: 是否开启 [1] 或 [ref_1] 样式的角标标注功能。在 enable_source 为 true 时生效。true 开启；false 不开启。
            citation_format:
              type: string
              default: "[<number>]"
              enum:
                - "[<number>]"
                - "[ref_<number>]"
              description: 角标样式。在 enable_citation 为 true 时生效。[<number>] 角标形式为 [1]；[ref_<number>] 角标形式为 [ref_1]。
            forced_search:
              type: boolean
              default: false
              description: 是否强制开启搜索。true 强制开启；false 不强制开启。
            search_strategy:
              type: string
              default: turbo
              enum:
                - turbo
                - max
                - agent
              description: "搜索互联网信息的策略。turbo（默认）兼顾响应速度与搜索效果，适用于大多数场景；max 采用更全面的搜索策略，可调用多源搜索引擎，以获取更详尽的搜索结果，但响应时间可能更长；agent 可多次调用联网搜索工具与大模型，实现多轮信息检索与内容整合，该策略仅适用于 qwen3.7-max、qwen3.7-max-2026-05-20、qwen3.5-plus、qwen3.5-plus-2026-02-15、qwen3.5-flash、qwen3.5-flash-2026-02-23，启用时仅支持返回搜索来源（enable_source: true），其他联网搜索功能不可用。"
            enable_search_extension:
              type: boolean
              default: false
              description: 是否开启特定领域增强。true 开启；false 不开启。
            prepend_search_result:
              type: boolean
              default: false
              description: 在流式输出且 enable_source 为 true 时，配置第一个返回的数据包是否只包含搜索来源信息。true 只包含搜索来源信息；false 包含搜索来源信息与大模型回复信息。暂不支持 DashScope Java SDK。
        preserve_thinking:
          type: boolean
          default: false
          description: |-
            是否将对话历史中 assistant 消息的 reasoning_content 拼接至模型输入。适用于需要模型参考历史思考过程的场景。

            kimi/kimi-k3.1-pro 和 kimi/kimi-k3.1-pro-highspeed 支持此参数，默认关闭。

            目前支持 qwen4-max（默认开启，摘要模式需回传 encrypted_content）、qwen3.8-max（默认开启）、qwen3.8-max-0902（默认开启）、qwen3.7-max、qwen3.7-max-2026-05-20以及后续快照、qwen3.7-plus、qwen3.7-plus-2026-05-26、qwen3.6-plus、qwen3.6-plus-2026-04-02、qwen3.8-flash、qwen3.7-flash、qwen3.7-flash-2026-07-15、qwen3.6-flash、qwen3.6-flash-2026-04-16、kimi-k2.6（千问AI平台部署）、kimi-k2.7-code（千问AI平台部署，默认开启）、kimi/kimi-k2.7-code-highspeed（月之暗面直供，默认开启）、kimi/kimi-k2.7-code（月之暗面直供，默认开启）。

            - 若历史消息中不包含 reasoning_content，开启此参数不会报错，正常兼容。
            - 开启后，历史对话中的 reasoning_content 会计入输入 Token 数量并计费。

            通过 HTTP 调用时，请将 preserve_thinking 放入 parameters 对象中。暂不支持 Java SDK。

            **重要：** 使用 qwen4-max、qwen3.8-max 时，preserve_thinking 默认为 true，必须将历史对话中所有的 reasoning_content 完整回传。不支持将 reasoning_content 拼接到 content 字段中回传。
        reasoning_effort:
          type: string
          description: |-
            控制模型的推理力度。

            **qwen4-max：** 默认值 `high`。可选值映射：`minimal`/`low` → `low`，`medium`/`high` → `high`，`xhigh`/`max` → `xhigh`，`none` 关闭思考。仅设置档位时预算保持 131072；仅设置 `thinking_budget` 时，1–4096 → `low`，4097–131072 → `high`，131073–262144 → `xhigh`。不支持同时设置 `reasoning_effort` 和 `thinking_budget`。

            **kimi-k3.1-pro（千问AI平台部署）**：默认值为 `max`。可选值：`max`（深度推理）、`high`（增强推理）、`medium`（中度推理）、`low`（轻度推理）。`enable_thinking` 默认为 `true`，支持设为 `false` 关闭思考，但建议保持开启，关闭会显著影响模型输出效果。

            **Qwen3.8 系列：** 可选值：`low`、`medium`、`xhigh`。默认 `xhigh`。不支持与 thinking_budget 同时设置，同时设置会报错。两者支持互转：未设置 thinking_budget 时，reasoning_effort 自动映射 thinking_budget（`low`→4096，`medium`→16384，`xhigh`→262144）；未设置 reasoning_effort 时，thinking_budget 自动映射回 reasoning_effort（0-4096→`low`，4097-16384→`medium`，16385-262144→`xhigh`）；两者均未设置时，使用默认 thinking_budget（131072），默认 reasoning_effort（`xhigh`）。

            **DeepSeek-V4 与 GLM 系列：** 可选值：`high`（高力度推理）、`max`（最大力度推理）。low 和 medium 映射为 high，xhigh 映射为 max。适用于 glm-5.2、glm-5.1、glm-5、deepseek-v4-pro（阿里云直供）。

            **kimi/kimi-k3、kimi/kimi-k3.1-pro、kimi/kimi-k3.1-pro-highspeed（月之暗面直供）：** 默认值为 `max`，仅支持 `max`。

            **glm-5.3、ZHIPU/GLM-5.3、ZHIPU/GLM-5.3-Flash、ZHIPU/GLM-5.3-FlashX、kimi-k3（阿里云直供）：** 默认值：`max`。可选值：`max`（默认，深度推理）、`high`（增强推理）、`low`（轻度推理）。该模型始终开启思考，`enable_thinking` 仅支持 `true`，传入 `false` 会导致 API 请求失败。

            **deepseek-v4-flash-0731、deepseek-v4-pro-0813、deepseek-v4.1-flash、deepseek-v4.1-flash-1017：** 默认值：`high`。可选值：`max`（最大力度推理）、`high`（默认，高力度推理）、`low`（低力度推理）。出于兼容性考虑，`medium` 映射为 high，`xhigh` 映射为 high。

            通过 HTTP 调用时，请将 reasoning_effort 放入 parameters 对象中。
        thinking_display:
          type: string
          enum:
            - summarized
          description: 仅 qwen4-max，开启思维链摘要与加密。 [CoT summary](/developer-guides/text-generation/cot-summary).
        frequency_penalty:
          type: number
          description: 仅 qwen4-max。按 Token 已出现的次数施加惩罚，以调整重复内容生成。
    DashScopeResponse:
      type: object
      properties:
        status_code:
          type: integer
          description: 请求的状态码。`200` 表示成功。Java SDK 不返回此字段；调用失败时会抛出包含 status_code 的异常。
        request_id:
          type: string
          description: 此请求的唯一标识符。在 Java SDK 中为 `requestId`。
        code:
          type: string
          description: 错误码。请求成功时为空字符串。仅 Python SDK 返回此字段。
        message:
          type: string
          description: 可读的错误信息。请求成功时为空字符串。
        output:
          type: object
          description: 模型的输出。
          properties:
            text:
              type: string
              nullable: true
              description: 生成的文本。当 `result_format` 为 `text` 时返回。
            finish_reason:
              type: string
              nullable: true
              description: 生成停止的原因。当 `result_format` 为 `text` 时返回。取值：`null`（仍在生成中）、`stop`（自然结束或触发停止条件）、`length`（达到最大 token 数）、`tool_calls`（触发工具调用）。
            choices:
              type: array
              description: 输出选项。当 `result_format` 为 `message` 时返回。
              items:
                type: object
                properties:
                  finish_reason:
                    type: string
                    nullable: true
                    description: 生成停止的原因。取值：`null`（生成中）、`stop`、`length`、`tool_calls`。
                  message:
                    type: object
                    description: 助手的输出消息。
                    properties:
                      role:
                        type: string
                        description: 固定为 `assistant`。
                      content:
                        oneOf:
                          - type: string
                            nullable: true
                          - type: array
                            items:
                              type: object
                              properties:
                                text:
                                  type: string
                                  description: Qwen-VL 或 Qwen-Audio 模型的输出文本内容。
                                image_hw:
                                  type: array
                                  items:
                                    type: integer
                                  description: 启用 `vl_enable_image_hw_output` 时返回。图像输入：[高度, 宽度]（像素）。视频输入：空数组。
                            description: Qwen-VL/Qwen-Audio 输出的数组项。每项可包含 `text`（字符串）和 `image_hw`（[高度, 宽度] 像素数组，启用 `vl_enable_image_hw_output` 时返回）。
                        description: 消息内容。文本模型为字符串；Qwen-VL/Qwen-Audio 模型为数组。存在 `tool_calls` 时为空。
                      reasoning_content:
                        type: string
                        nullable: true
                        description: 深度思考内容。启用思考模式时返回。
                      tool_calls:
                        type: array
                        nullable: true
                        description: 模型请求的工具调用。当模型触发函数调用时返回。
                        items:
                          $ref: "#/components/schemas/ToolCall"
                      encrypted_content:
                        type: string
                        description: qwen4-max 开启摘要后返回完整思维链密文。每轮开启摘要并原样回传所属消息的密文；不可截断、重新编码、修改或拼接多轮密文。摘要不能替代历史思维链。未产生思考或加密失败时可能缺失。 [CoT summary](/developer-guides/text-generation/cot-summary).
                  logprobs:
                    type: object
                    nullable: true
                    description: 此选项的对数概率信息。当 `logprobs` 为 `true` 时返回。
                    properties:
                      content:
                        type: array
                        description: 包含对数概率信息的 token 数组。
                        items:
                          type: object
                          properties:
                            token:
                              type: string
                            bytes:
                              type: array
                              items:
                                type: integer
                            logprob:
                              type: number
                              nullable: true
                            top_logprobs:
                              type: array
                              items:
                                type: object
                                properties:
                                  token:
                                    type: string
                                  bytes:
                                    type: array
                                    items:
                                      type: integer
                                  logprob:
                                    type: number
                                    nullable: true
        usage:
          type: object
          description: 此请求的 token 用量信息。
          properties:
            input_tokens:
              type: integer
              description: 用户输入的 token 数。
            output_tokens:
              type: integer
              description: 模型输出的 token 数。
            total_tokens:
              type: integer
              description: 总 token 数（输入 + 输出）。纯文本输入时返回。
            image_tokens:
              type: integer
              nullable: true
              description: 输入图像的 token 数。输入包含图像时返回。
            video_tokens:
              type: integer
              nullable: true
              description: 输入视频的 token 数。输入包含视频时返回。
            audio_tokens:
              type: integer
              nullable: true
              description: 输入音频的 token 数。输入包含音频时返回。
            input_tokens_details:
              type: object
              description: Qwen-VL 和 QVQ 模型的输入 token 明细。
              properties:
                text_tokens:
                  type: integer
                image_tokens:
                  type: integer
                video_tokens:
                  type: integer
            output_tokens_details:
              type: object
              description: 输出 token 明细。
              properties:
                text_tokens:
                  type: integer
                  description: 输出文本的 token 数。
                reasoning_tokens:
                  type: integer
                  description: 思考过程的 token 数。
            prompt_tokens_details:
              type: object
              description: 输入 token 的细粒度分类。
              properties:
                cached_tokens:
                  type: integer
                  description: 命中缓存的 token 数。详见[上下文缓存](/developer-guides/run-and-scale/context-cache)。
                cache_creation_input_tokens:
                  type: integer
                  description: 用于创建显式缓存的 token 数。
                cache_type:
                  type: string
                  description: 使用显式缓存时，值为 `ephemeral`。否则不返回。
                cache_creation:
                  type: object
                  description: 显式缓存创建的相关信息。
                  properties:
                    ephemeral_5m_input_tokens:
                      type: integer
                      description: 用于创建 5 分钟显式缓存的 token 数。
    DashScopeError:
      type: object
      properties:
        status_code:
          type: integer
          description: HTTP 状态码。
        request_id:
          type: string
          description: 用于问题排查的唯一请求标识符。
        code:
          type: string
          description: 机器可读的错误码。
        message:
          type: string
          description: 可读的错误信息。
````
