> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 创建响应

> 兼容 Responses API

<Warning>
  旧版 URL 路径 `/api/v2/apps/protocols/compatible-mode/v1/responses` 已经停止维护，将不再保证功能可用性，请尽快迁移至新版路径 `/compatible-mode/v1/responses`。
</Warning>

## 兼容性说明与限制

本 API 兼容 OpenAI，但在参数、功能和行为上存在差异。

请求仅处理本文档中列出的参数，未提及的 OpenAI 参数将被忽略。

主要差异：

- **不支持的参数**：部分参数不支持，例如 `background`（仅支持同步调用）。

- **思考强度控制**：通过 `reasoning.effort` 参数控制模型的思考强度，具体用法请参考下方参数说明。

- **扩展参数**：支持 OpenAI 规范之外的额外参数，例如 `enable_thinking`（已不推荐，请改用 `reasoning.effort`）。

- **上下文限制**：为预留内置工具调用与推理生成空间，Responses API 的最大输入上下文约为模型窗口大小的 80%（预留约 20% 缓冲区），超出部分将自动触发截断，不会报错中断。

## OpenAPI

````yaml post /compatible-mode/v1/responses
openapi: 3.1.0
info:
  title: Qwen OpenAI 兼容 Responses API
  description: 使用 OpenAI 兼容 Responses API 调用通义模型。支持内置工具、基于 `previous_response_id` 的多轮上下文管理，以及思考模式。
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
    description: 千问AI平台 API 端点
security:
  - BearerAuth: []
paths:
  /compatible-mode/v1/responses:
    post:
      operationId: openaiResponses
      summary: 创建响应
      description: 向通义模型发送输入内容，通过 OpenAI 兼容的 Responses API 获取生成的响应。支持内置工具（联网搜索、代码解释器、网页抓取、图片搜索、MCP、知识库检索）、通过 `previous_response_id` 进行多轮上下文管理，以及思考模式。
      parameters:
        - name: x-dashscope-session-cache
          in: header
          required: false
          schema:
            type: string
            enum:
              - enable
              - disable
            default: disable
          description: |-
            控制多轮对话中的[会话缓存](/developer-guides/run-and-scale/context-cache#session-cache)（需配合 `previous_response_id` 使用）。启用后，服务器将自动缓存对话上下文，从而降低延迟和费用。

            - `enable`：启用会话缓存。缓存创建按标准输入价格的 125% 计费；缓存命中按 10% 计费。缓存有效期为 5 分钟（命中后重置）。创建缓存至少需要 1024 个 Token。
            - `disable`（默认值）：禁用会话缓存。如模型支持，则回退到隐式缓存。

            支持的模型：`qwen3.8-max`、`qwen3.8-flash`、`qwen3.7-max`、`qwen3.7-max-2026-06-08`、`qwen3.7-max-2026-05-20`、`qwen3.7-plus`、`qwen3.7-plus-2026-05-26`、`qwen3.6-plus`、`qwen3.5-plus`、`qwen3.7-flash`、`qwen3.6-flash`、`qwen3.5-flash`、`qwen-plus`、`qwen-flash`、`qwen3-coder-flash`。

            **缓存命中规则：**

            Session 缓存按精确匹配命中，规则如下：
            - **不支持前缀匹配**：在原有 user prompt 之后追加内容不会命中缓存。
            - **不支持语义匹配**：只有内容完全相同才会命中缓存，语义相同但文字不同不会命中。
            - **最小可缓存 Token 数**：1024 Token。低于该阈值的输入不会触发缓存创建；多轮对话中累积上下文超过 1024 Token 后才会开始创建缓存。

            您可以通过 `usage.input_tokens_details.cached_tokens` 查看命中缓存的 Token 数，通过 `cache_creation_input_tokens` 查看本次请求新创建缓存的 Token 数。

            SDK 传参方式：Python 使用 `default_headers`，Node.js 使用 `defaultHeaders`。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/ResponsesRequest"
            example:
              model: qwen3.8-max
              input: What can you do?
      responses:
        "200":
          description: 请求成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/ResponseObject"
              example:
                created_at: 1771165900
                id: f75c28fb-4064-48ed-90da-4d2cc4362xxx
                model: qwen3.8-max
                object: response
                output:
                  - content:
                      - annotations: []
                        text: Hello! I am Qwen3.5, a large language model developed by Alibaba Cloud with knowledge up to 2026, designed to assist you with complex reasoning, creative tasks, and multilingual conversations.
                        type: output_text
                    id: msg_89ad23e6-f128-4d4c-b7a1-a786e7880xxx
                    role: assistant
                    status: completed
                    type: message
                parallel_tool_calls: false
                status: completed
                tool_choice: auto
                tools: []
                tool_usage: {}
                usage:
                  input_tokens: 57
                  input_tokens_details:
                    cached_tokens: 0
                  output_tokens: 44
                  output_tokens_details:
                    reasoning_tokens: 0
                  total_tokens: 101
                  x_details:
                    - input_tokens: 57
                      output_tokens: 44
                      total_tokens: 101
                      x_billing_type: response_api
            text/event-stream:
              schema:
                $ref: "#/components/schemas/ResponseChunk"
              examples:
                basic_call:
                  summary: 基础调用
                  value:
                    response:
                      id: 428c90e9-9cd6-90a6-9726-c02b08ebexxx
                      created_at: 1769082930
                      object: response
                      status: queued
                    sequence_number: 0
                    type: response.created
                web_scraping:
                  summary: 网页抓取
                  value:
                    sequence_number: 2
                    item:
                      summary: []
                      type: reasoning
                      id: msg_5bd0c6df-19b8-4a04-bc00-8042a224exxx
                    output_index: 0
                    type: response.output_item.added
                text_to_image_search:
                  summary: 文生图搜索
                  value:
                    sequence_number: 11
                    item:
                      name: web_search_image
                      arguments: '{"queries": ["cat picture", "cute cat"]}'
                      id: msg_xxx
                      type: web_search_image_call
                      status: in_progress
                    output_index: 1
                    type: response.output_item.added
                image_search:
                  summary: 图片搜索
                  value:
                    sequence_number: 29
                    item:
                      name: image_search
                      arguments: '{"img_idx": 0, "bbox": [0, 0, 1000, 1000]}'
                      id: msg_xxx
                      type: image_search_call
                      status: in_progress
                    output_index: 1
                    type: response.output_item.added
                mcp:
                  summary: MCP
                  value:
                    sequence_number: 28
                    item:
                      name: my-mcp-server-get_weather
                      server_label: my-mcp-server
                      arguments: '{"city": "Beijing"}'
                      id: msg_xxx
                      type: mcp_call
                      status: in_progress
                    output_index: 1
                    type: response.output_item.added
                knowledge_base_search:
                  summary: 知识库检索
                  value:
                    sequence_number: 18
                    item:
                      id: msg_xxx
                      type: file_search_call
                      queries:
                        - Bailian X1 phone
                        - Bailian X1
                      status: in_progress
                    output_index: 1
                    type: response.output_item.added
        "400":
          description: 请求参数无效
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/ErrorResponse"
              example:
                request_id: 0bf11b24-0c67-95da-bb15-f85dabcfdb7f
                code: InvalidParameter
                message: "[400] missing_required_parameter: Missing required parameter: 'model'."
        "401":
          description: 认证失败
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/ErrorResponse"
              example:
                request_id: 5dc15bba-5586-9f64-980f-c36b679d9a65
                code: InvalidApiKey
                message: Invalid API-key provided.
        "429":
          description: 请求频率超出限制。该接口的频率限制错误通过 HTTP 200 而非 429 状态码返回。响应体为 ResponseObject 格式，其中 `status` 为 `"failed"`，`error` 字段包含错误详情。请以响应体中的 `status` 字段为准，而非 HTTP 状态码。
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/ResponseObject"
              example:
                created_at: 1775189716
                error:
                  code: server_error
                  message: Operation model request rate limit exceeded, please try again later.
                id: resp_e158ca4e-a71c-9a8b-aebe-169a650508d0
                model: ""
                object: response
                output: []
                parallel_tool_calls: false
                status: failed
                tool_choice: auto
                tools: []
      x-codeSamples:
        - lang: python
          label: 基础调用
          source: |-
            import os
            from openai import OpenAI

            client = OpenAI(
              # 若未设置环境变量，请替换为：api_key="sk-xxx"
              api_key=os.getenv("DASHSCOPE_API_KEY"),
              base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
            )

            response = client.responses.create(
              model="qwen3.8-max",
              input="What can you do?"
            )

            # 获取模型回复
            print(response.output_text)
        - lang: javascript
          label: 基础调用
          source: |-
            import OpenAI from "openai";

            const openai = new OpenAI({
              // 若未设置环境变量，请替换为：apiKey: "sk-xxx"
              apiKey: process.env.DASHSCOPE_API_KEY,
              baseURL: "https://maas.qianwenaiapi.com/compatible-mode/v1"
            });

            async function main() {
              const response = await openai.responses.create({
                model: "qwen3.8-max",
                input: "What can you do?"
              });

              // 获取模型回复
              console.log(response.output_text);
            }

            main();
        - lang: curl
          label: 基础调用
          source: |-
            curl -X POST https://maas.qianwenaiapi.com/compatible-mode/v1/responses \
            -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "qwen3.8-max",
              "input": "What can you do?"
            }'
        - lang: python
          label: 流式输出
          source: |-
            import os
            from openai import OpenAI

            client = OpenAI(
              api_key=os.getenv("DASHSCOPE_API_KEY"),
              base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
            )

            stream = client.responses.create(
              model="qwen3.8-max",
              input="Please briefly introduce artificial intelligence.",
              stream=True
            )

            print("Receiving stream output:")
            for event in stream:
              if event.type == 'response.output_text.delta':
                print(event.delta, end='', flush=True)
              elif event.type == 'response.completed':
                print("\nStream completed")
                print(f"Total tokens: {event.response.usage.total_tokens}")
        - lang: javascript
          label: 流式输出
          source: |-
            import OpenAI from "openai";

            const openai = new OpenAI({
              apiKey: process.env.DASHSCOPE_API_KEY,
              baseURL: "https://maas.qianwenaiapi.com/compatible-mode/v1"
            });

            async function main() {
              const stream = await openai.responses.create({
                model: "qwen3.8-max",
                input: "Please briefly introduce artificial intelligence.",
                stream: true
              });

              console.log("Receiving stream output:");
              for await (const event of stream) {
                if (event.type === 'response.output_text.delta') {
                  process.stdout.write(event.delta);
                } else if (event.type === 'response.completed') {
                  console.log("\nStream completed");
                  console.log(`Total tokens: ${event.response.usage.total_tokens}`);
                }
              }
            }

            main();
        - lang: curl
          label: 流式输出
          source: |-
            curl -X POST https://maas.qianwenaiapi.com/compatible-mode/v1/responses \
            -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
            -H "Content-Type: application/json" \
            --no-buffer \
            -d '{
              "model": "qwen3.8-max",
              "input": "Please briefly introduce artificial intelligence.",
              "stream": true
            }'
        - lang: python
          label: 多轮对话
          source: |-
            import os
            from openai import OpenAI

            client = OpenAI(
              api_key=os.getenv("DASHSCOPE_API_KEY"),
              base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
            )

            # 第一轮对话
            response1 = client.responses.create(
              model="qwen3.8-max",
              input="我的名字是张三，请记住。"
            )
            print(f"第一轮回复: {response1.output_text}")

            # 第二轮对话 - 使用 previous_response_id 关联上下文
            response2 = client.responses.create(
              model="qwen3.8-max",
              input="你还记得我的名字吗？",
              previous_response_id=response1.id
            )
            print(f"第二轮回复: {response2.output_text}")
        - lang: javascript
          label: 多轮对话
          source: |-
            import OpenAI from "openai";

            const openai = new OpenAI({
              apiKey: process.env.DASHSCOPE_API_KEY,
              baseURL: "https://maas.qianwenaiapi.com/compatible-mode/v1"
            });

            async function main() {
              const response1 = await openai.responses.create({
                model: "qwen3.8-max",
                input: "我的名字是张三，请记住。"
              });
              console.log(`第一轮回复: ${response1.output_text}`);

              const response2 = await openai.responses.create({
                model: "qwen3.8-max",
                input: "你还记得我的名字吗？",
                previous_response_id: response1.id
              });
              console.log(`第二轮回复: ${response2.output_text}`);
            }

            main();
        - lang: curl
          label: 多轮对话
          source: |-
            # 第一轮对话
            curl -X POST https://maas.qianwenaiapi.com/compatible-mode/v1/responses \
            -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "qwen3.8-max",
              "input": "我的名字是张三，请记住。"
            }'

            # 第二轮对话 - 使用上一轮返回的 id 作为 previous_response_id
            curl -X POST https://maas.qianwenaiapi.com/compatible-mode/v1/responses \
            -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "qwen3.8-max",
              "input": "你还记得我的名字吗？",
              "previous_response_id": "上一轮返回的响应id"
            }'
        - lang: python
          label: 深度思考
          source: |-
            import os
            from openai import OpenAI

            client = OpenAI(
              api_key=os.getenv("DASHSCOPE_API_KEY"),
              base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
            )

            response = client.responses.create(
              model="qwen3.8-max",
              input="9.9和9.11谁大？",
              reasoning={"effort": "medium"}
            )

            for item in response.output:
              if item.type == "reasoning":
                print("=== 思考过程 ===")
                for summary in item.summary:
                  print(summary.text)
              elif item.type == "message":
                print("\n=== 最终答案 ===")
                print(item.content[0].text)

            print(f"\n思考 Token 数: {response.usage.output_tokens_details.reasoning_tokens}")
        - lang: javascript
          label: 深度思考
          source: |-
            import OpenAI from "openai";

            const openai = new OpenAI({
              apiKey: process.env.DASHSCOPE_API_KEY,
              baseURL: "https://maas.qianwenaiapi.com/compatible-mode/v1"
            });

            async function main() {
              const response = await openai.responses.create({
                model: "qwen3.8-max",
                input: "9.9和9.11谁大？",
                reasoning: { effort: "medium" }
              });

              for (const item of response.output) {
                if (item.type === "reasoning") {
                  console.log("=== 思考过程 ===");
                  for (const summary of item.summary) {
                    console.log(summary.text);
                  }
                } else if (item.type === "message") {
                  console.log("\n=== 最终答案 ===");
                  console.log(item.content[0].text);
                }
              }
              console.log(`\n思考 Token 数: ${response.usage.output_tokens_details.reasoning_tokens}`);
            }

            main();
        - lang: curl
          label: 深度思考
          source: |-
            curl -X POST https://maas.qianwenaiapi.com/compatible-mode/v1/responses \
            -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "qwen3.8-max",
              "input": "9.9和9.11谁大？",
              "reasoning": {"effort": "medium"}
            }'
        - lang: python
          label: 调用内置工具
          source: |-
            import os
            from openai import OpenAI

            client = OpenAI(
              api_key=os.getenv("DASHSCOPE_API_KEY"),
              base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
            )

            response = client.responses.create(
              model="qwen3.8-max",
              input="帮我搜索一下今天杭州的天气",
              tools=[
                {"type": "web_search"},
                {"type": "code_interpreter"},
                {"type": "web_extractor"}
              ],
              reasoning={"effort": "medium"}
            )

            print(response.output_text)
        - lang: javascript
          label: 调用内置工具
          source: |-
            import OpenAI from "openai";

            const openai = new OpenAI({
              apiKey: process.env.DASHSCOPE_API_KEY,
              baseURL: "https://maas.qianwenaiapi.com/compatible-mode/v1"
            });

            async function main() {
              const response = await openai.responses.create({
                model: "qwen3.8-max",
                input: "帮我搜索一下今天杭州的天气",
                tools: [
                  { type: "web_search" },
                  { type: "code_interpreter" },
                  { type: "web_extractor" }
                ],
                reasoning: { effort: "medium" }
              });

              for (const item of response.output) {
                if (item.type === "reasoning") {
                  console.log("模型正在思考...");
                } else if (item.type === "web_search_call") {
                  console.log(`搜索查询: ${item.action.query}`);
                } else if (item.type === "message") {
                  console.log(`回复: ${item.content[0].text}`);
                }
              }
            }

            main();
        - lang: curl
          label: 调用内置工具
          source: |-
            curl -X POST https://maas.qianwenaiapi.com/compatible-mode/v1/responses \
            -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "qwen3.8-max",
              "input": "帮我搜索一下今天杭州的天气",
              "tools": [
                {"type": "web_search"},
                {"type": "code_interpreter"},
                {"type": "web_extractor"}
              ],
              "reasoning": {"effort": "medium"}
            }'
        - lang: python
          label: Session 缓存
          source: |-
            import os
            from openai import OpenAI

            client = OpenAI(
              api_key=os.getenv("DASHSCOPE_API_KEY"),
              base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
              default_headers={"x-dashscope-session-cache": "enable"}
            )

            # 构造长文本触发缓存（需超过 1024 Token）
            long_context = "人工智能是计算机科学的一个重要分支。" * 50

            response1 = client.responses.create(
              model="qwen3.8-max",
              input=long_context + "\n\n请简短介绍随机森林算法。"
            )
            print(f"第一轮回复: {response1.output_text}")

            # 第二轮对话，缓存由服务端自动处理
            response2 = client.responses.create(
              model="qwen3.8-max",
              input="它和 GBDT 有什么主要区别？",
              previous_response_id=response1.id
            )
            print(f"第二轮回复: {response2.output_text}")
            print(f"缓存命中 Token: {response2.usage.input_tokens_details.cached_tokens}")
        - lang: javascript
          label: Session 缓存
          source: |-
            import OpenAI from "openai";

            const openai = new OpenAI({
              apiKey: process.env.DASHSCOPE_API_KEY,
              baseURL: "https://maas.qianwenaiapi.com/compatible-mode/v1",
              defaultHeaders: { "x-dashscope-session-cache": "enable" }
            });

            const longContext = "人工智能是计算机科学的一个重要分支。".repeat(50);

            async function main() {
              const response1 = await openai.responses.create({
                model: "qwen3.8-max",
                input: longContext + "\n\n请简短介绍随机森林算法。"
              });
              console.log(`第一轮回复: ${response1.output_text}`);

              const response2 = await openai.responses.create({
                model: "qwen3.8-max",
                input: "它和 GBDT 有什么主要区别？",
                previous_response_id: response1.id
              });
              console.log(`第二轮回复: ${response2.output_text}`);
              console.log(`缓存命中 Token: ${response2.usage.input_tokens_details.cached_tokens}`);
            }

            main();
        - lang: curl
          label: Session 缓存
          source: |-
            # 第一轮对话（input 需超过 1024 Token 以触发缓存）
            curl -X POST https://maas.qianwenaiapi.com/compatible-mode/v1/responses \
            -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
            -H "Content-Type: application/json" \
            -H "x-dashscope-session-cache: enable" \
            -d '{
              "model": "qwen3.8-max",
              "input": "人工智能是计算机科学的一个重要分支...（重复至超过1024 Token）\n\n请简短介绍随机森林算法。"
            }'

            # 第二轮对话 - 使用 previous_response_id 关联上下文
            curl -X POST https://maas.qianwenaiapi.com/compatible-mode/v1/responses \
            -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
            -H "Content-Type: application/json" \
            -H "x-dashscope-session-cache: enable" \
            -d '{
              "model": "qwen3.8-max",
              "input": "它和 GBDT 有什么主要区别？",
              "previous_response_id": "上一轮返回的响应id"
            }'
        - lang: python
          label: Function calling
          source: |-
            from openai import OpenAI
            import json
            import os
            import random

            client = OpenAI(
              api_key=os.getenv("DASHSCOPE_API_KEY"),
              base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
            )

            tools = [
              {
                "type": "function",
                "name": "get_current_weather",
                "description": "当你想查询指定城市的天气时非常有用。",
                "parameters": {
                  "type": "object",
                  "properties": {
                    "location": {
                      "type": "string",
                      "description": "城市或县区，比如北京市、杭州市、余杭区等。",
                    }
                  },
                  "required": ["location"],
                },
              }
            ]

            def get_current_weather(arguments):
              weather_conditions = ["晴天", "多云", "雨天"]
              random_weather = random.choice(weather_conditions)
              location = arguments["location"]
              return f"{location}今天是{random_weather}。"

            def get_response(input_data):
              response = client.responses.create(
                model="qwen3.8-max",
                input=input_data,
                tools=tools,
              )
              return response

            conversation = [{"role": "user", "content": "北京天气咋样"}]
            response = get_response(conversation)
            function_calls = [item for item in response.output if item.type == "function_call"]

            if not function_calls:
              print(f"助手最终回复：{response.output_text}")
            else:
              while function_calls:
                for fc in function_calls:
                  arguments = json.loads(fc.arguments)
                  print(f"正在调用工具 [{fc.name}]，参数：{arguments}")
                  tool_result = get_current_weather(arguments)
                  print(f"工具返回：{tool_result}")
                  conversation.append({
                    "type": "function_call",
                    "name": fc.name,
                    "arguments": fc.arguments,
                    "call_id": fc.call_id,
                  })
                  conversation.append({
                    "type": "function_call_output",
                    "call_id": fc.call_id,
                    "output": tool_result,
                  })
                response = get_response(conversation)
                function_calls = [item for item in response.output if item.type == "function_call"]
              print(f"助手最终回复：{response.output_text}")
        - lang: javascript
          label: Function calling
          source: |-
            import OpenAI from "openai";

            const openai = new OpenAI({
              apiKey: process.env.DASHSCOPE_API_KEY,
              baseURL: "https://maas.qianwenaiapi.com/compatible-mode/v1",
            });

            const tools = [
              {
                type: "function",
                name: "get_current_weather",
                description: "当你想查询指定城市的天气时非常有用。",
                parameters: {
                  type: "object",
                  properties: {
                    location: {
                      type: "string",
                      description: "城市或县区，比如北京市、杭州市、余杭区等。",
                    },
                  },
                  required: ["location"],
                },
              },
            ];

            const getCurrentWeather = (args) => {
              const weatherConditions = ["晴天", "多云", "雨天"];
              const randomWeather = weatherConditions[Math.floor(Math.random() * weatherConditions.length)];
              return `${args.location}今天是${randomWeather}。`;
            };

            const getResponse = async (inputData) => {
              return await openai.responses.create({
                model: "qwen3.8-max",
                input: inputData,
                tools: tools,
              });
            };

            async function main() {
              const conversation = [{ role: "user", content: "北京天气" }];
              let response = await getResponse(conversation);
              let functionCalls = response.output.filter(item => item.type === "function_call");

              if (functionCalls.length === 0) {
                console.log(`助手最终回复：${response.output_text}`);
              } else {
                while (functionCalls.length > 0) {
                  for (const fc of functionCalls) {
                    const args = JSON.parse(fc.arguments);
                    console.log(`正在调用工具 [${fc.name}]，参数：`, args);
                    const toolResult = getCurrentWeather(args);
                    console.log(`工具返回：${toolResult}`);
                    conversation.push({ type: "function_call", name: fc.name, arguments: fc.arguments, call_id: fc.call_id });
                    conversation.push({ type: "function_call_output", call_id: fc.call_id, output: toolResult });
                  }
                  response = await getResponse(conversation);
                  functionCalls = response.output.filter(item => item.type === "function_call");
                }
                console.log(`助手最终回复：${response.output_text}`);
              }
            }

            main().catch(console.error);
        - lang: curl
          label: Function calling
          source: |-
            # 第一步：提交用户问题与工具定义，模型返回 function_call
            curl -X POST https://maas.qianwenaiapi.com/compatible-mode/v1/responses \
            -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "qwen3.8-max",
              "input": [
                {
                  "role": "user",
                  "content": "北京天气咋样"
                }
              ],
              "tools": [
                {
                  "type": "function",
                  "name": "get_current_weather",
                  "description": "当你想查询指定城市的天气时非常有用。",
                  "parameters": {
                    "type": "object",
                    "properties": {
                      "location": {
                        "type": "string",
                        "description": "城市或县区，比如北京市、杭州市、余杭区等。"
                      }
                    },
                    "required": ["location"]
                  }
                }
              ]
            }'

            # 第二步：在本地执行函数后，将 function_call 与 function_call_output 成对追加到 input 中，获取最终回复
            # 请将 call_id 与 arguments 替换为第一步响应中实际返回的值
            curl -X POST https://maas.qianwenaiapi.com/compatible-mode/v1/responses \
            -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "qwen3.8-max",
              "input": [
                {
                  "role": "user",
                  "content": "北京天气咋样"
                },
                {
                  "type": "function_call",
                  "name": "get_current_weather",
                  "arguments": "{\"location\": \"北京市\"}",
                  "call_id": "call_xxx"
                },
                {
                  "type": "function_call_output",
                  "call_id": "call_xxx",
                  "output": "北京市今天是晴天。"
                }
              ],
              "tools": [
                {
                  "type": "function",
                  "name": "get_current_weather",
                  "description": "当你想查询指定城市的天气时非常有用。",
                  "parameters": {
                    "type": "object",
                    "properties": {
                      "location": {
                        "type": "string",
                        "description": "城市或县区，比如北京市、杭州市、余杭区等。"
                      }
                    },
                    "required": ["location"]
                  }
                }
              ]
            }'
        - lang: python
          label: 文档理解
          source: |-
            import os
            from openai import OpenAI

            client = OpenAI(
              api_key=os.getenv("DASHSCOPE_API_KEY"),
              base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
            )

            response = client.responses.create(
              model="qwen3.5-ocr",
              input=[
                {
                  "role": "user",
                  "content": [
                    {
                      "type": "input_file",
                      "file_url": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260616/qmycjl/1506.02640v5.pdf",
                    },
                    {
                      "type": "input_text",
                      "text": "Read all the text in the file.",
                    },
                  ],
                }
              ],
              extra_body={
                "ocr_options": {"task": "document_parsing"}
              },
            )
            print(response.output_text)
        - lang: javascript
          label: 文档理解
          source: |-
            import OpenAI from "openai";

            const client = new OpenAI({
              apiKey: process.env.DASHSCOPE_API_KEY,
              baseURL: "https://maas.qianwenaiapi.com/compatible-mode/v1",
            });

            async function main() {
              const response = await client.responses.create({
                model: "qwen3.5-ocr",
                input: [{
                  role: "user",
                  content: [{
                    type: "input_file",
                    file_url: "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260616/qmycjl/1506.02640v5.pdf"
                  }]
                }],
                ocr_options: { task: "document_parsing" }
              });
              console.log(response.output_text);
            }

            main();
        - lang: curl
          label: 文档理解
          source: |-
            curl -X POST https://maas.qianwenaiapi.com/compatible-mode/v1/responses \
            -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
            -H "Content-Type: application/json" \
            -d '{
              "model": "qwen3.5-ocr",
              "input": [
                {
                  "role": "user",
                  "content": [
                    {
                      "type": "input_file",
                      "file_url": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260616/qmycjl/1506.02640v5.pdf"
                    },
                    {
                      "type": "input_text",
                      "text": "Read all the text in the file."
                    }
                  ]
                }
              ],
              "ocr_options": {"task": "document_parsing"}
            }'
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: 千问AI平台 API Key。详见[获取 API Key](/api-reference/preparation/api-key)。
  schemas:
    ResponsesRequest:
      type: object
      required:
        - model
        - input
      properties:
        model:
          type: string
          description: |-
            模型名称。支持的模型包括 qwen4-max、qwen3.8-max、qwen3.8-max-0902、qwen3.8-flash、qwen3.8-2.4t-a95b、qwen3.8-27b、qwen3.8-omni-flash、qwen3.7-max、qwen3.7-max-2026-06-08、qwen3.7-max-2026-05-20、qwen3.7-max-preview、qwen3.7-max-2026-05-17、qwen3.7-plus、qwen3.7-plus-2026-05-26、qwen3.6-plus、qwen3.6-plus-2026-04-02、qwen3.5-plus、qwen3.5-plus-2026-04-20、qwen3.5-plus-2026-02-15、qwen3.7-flash、qwen3.7-flash-2026-07-15、qwen3.6-flash、qwen3.6-flash-2026-04-16、qwen3.5-flash、qwen3.5-flash-2026-02-23、qwen3.6-35b-a3b、qwen3.5-397b-a17b、qwen3.5-122b-a10b、qwen3.5-27b、qwen3.5-35b-a3b、deepseek-v4.1-flash、deepseek-v4.1-flash-1017、deepseek-v4-pro-0813、deepseek-v4-pro、deepseek-v4-flash-0731、glm-5.3、glm-5.2、kimi-k3.1-pro、kimi-k3。

            上述列表中的第三方模型（如 DeepSeek、GLM、Kimi）均为阿里直供模型，可直接通过本 API 调用。模型 ID 含 `/` 的为三方直供模型，需先在模型市场开通对应第三方服务商的服务，不在上述列表内。

            非列表中千问AI平台直供文本生成模型仅支持基础兼容能力，Agent 能力（内置工具等）受限。
        input:
          oneOf:
            - title: 纯文本
              type: string
              description: 纯文本输入，例如 "你好"。
            - title: 消息数组
              type: array
              description: 按对话顺序排列的消息数组。
              items:
                $ref: "#/components/schemas/InputMessage"
          description: |-
            模型的输入内容。支持纯文本字符串，或按对话顺序排列的消息数组。

            **条目限制**：开启存储时，单次请求主动传入的 `input` 最多支持 1000 个 item。任意角色的一条消息计 1 个 item，一问一答计 2 个 item；通过 `previous_response_id` 或 `conversation` 自动回溯的历史不计入。超出限制时，请求仍正常处理并返回结果，但本次响应不被存储，后续无法查询该响应或通过 `previous_response_id` 引用。建议适时开启新会话，或精简传入的 item 数量。
        instructions:
          type: string
          description: 插入到上下文开头的系统指令。使用 `previous_response_id` 时，上一轮中指定的 instructions 不会延续到当前上下文。
        previous_response_id:
          type: string
          description: |-
            上一轮响应的唯一 ID，有效期为 7 天。通过该参数可实现多轮对话，服务器会自动检索并将上一轮的输入和输出作为上下文传入。若同时提供了消息数组和 `previous_response_id`，input 中的新消息将追加到历史上下文之后。不能与 `conversation` 同时使用。使用示例请参考[多轮对话指南](/developer-guides/run-and-scale/multi-turn)。

            **请求间隔**：多轮连续对话中，建议每次请求之间保留约 300 毫秒的延迟，避免高峰期上下文存储未完成导致调用失败。
        conversation:
          type: string
          description: 当前响应所属的会话。会话中的历史记录将自动作为上下文传入当前请求，当前请求的输入和输出也会在响应完成后自动添加到会话中。不能与 `previous_response_id` 同时使用。
        stream:
          type: boolean
          default: false
          description: 是否启用流式输出。设置为 `true` 时，模型响应数据将实时以流的形式返回给客户端。
        store:
          type: boolean
          default: true
          description: |-
            是否储存本次会话生成的模型响应。

            - `true`：储存，当前模型响应可被 `previous_response_id` 和后续 API 使用。
            - `false`：不储存，对话内容不能被 `previous_response_id` 和后续 API 使用。
        tools:
          type: array
          description: |-
            模型可使用的工具列表。支持的工具类型：`web_search`、`code_interpreter`、`web_extractor`、`web_search_image`、`image_search`、`file_search`、`mcp`、`function`、`custom`、`namespace`。自定义 `function` 和 `custom` 工具可通过 `namespace` 将相关工具分组。

            `deepseek-v4.1-flash-1017` 支持 `web_search`、`web_extractor` 和 `code_interpreter` 三项内置工具。

            `kimi-k3.1-pro` 支持 `web_search`、`web_extractor` 和 `code_interpreter` 三项内置工具。

            `qwen3.8-omni-flash` 的内置工具仅支持 `web_search`，同时支持自定义 `function` 工具。

            **内置工具**使用 `{"type": "<tool_name>"}` 格式。例如：`{"type": "web_search"}`。

            **MCP 工具**使用以下格式：
            ```json
            {
                "type": "mcp",
                "server_protocol": "sse",
                "server_label": "fetch",
                "server_description": "Fetch MCP Server，提供网页抓取能力，可抓取指定 URL 的内容并以文本形式返回。",
                "server_url": "https://mcp.api-inference.modelscope.net/xxx/sse",
                "headers": {
                    "Authorization": "Bearer <MCP 服务平台提供的 token>"
                }
            }
            ```

            **Function 工具**使用以下格式：
            ```json
            [{
              "type": "function",
              "name": "get_weather",
              "description": "Get weather information for a specified city",
              "parameters": {
                "type": "object",
                "properties": {
                  "city": {
                    "type": "string",
                    "description": "The name of the city"
                  }
                },
                "required": ["city"]
              }
            }]
            ``` 使用示例请参考[函数调用指南](/developer-guides/tool-calling/function-calling)和[联网搜索指南](/developer-guides/tool-calling/web-search)。
          items:
            type: object
            required:
              - type
            properties:
              type:
                type: string
                enum:
                  - web_search
                  - code_interpreter
                  - web_extractor
                  - web_search_image
                  - image_search
                  - file_search
                  - mcp
                  - function
                  - custom
                  - namespace
                description: |-
                  工具类型。

                  注：codex 模式下，在 `tools` 中开启 `web_search` 会自动启用 `web_extractor`。
              vector_store_ids:
                type: array
                items:
                  type: string
                description: 要检索的知识库 ID。当 `type` 为 `file_search` 时必填。**当前仅支持传入一个知识库 ID**。
              server_protocol:
                type: string
                description: 与 MCP 服务的通信协议。目前仅支持 `"sse"`。当 `type` 为 `mcp` 时必填。
              server_label:
                type: string
                description: 服务标签，用于标识该 MCP 服务。当 `type` 为 `mcp` 时必填。
              server_description:
                type: string
                description: 服务描述，帮助模型理解其功能与适用场景。当 `type` 为 `mcp` 时可选。
              server_url:
                type: string
                description: MCP 服务端点的 URL，需填写 MCP 服务平台提供的 SSE 端点。当 `type` 为 `mcp` 时必填。
              headers:
                type: object
                description: 请求头，用于携带身份验证等信息。当 `type` 为 `mcp` 时可选。
                additionalProperties:
                  type: string
              name:
                type: string
                description: 工具名称。仅允许字母、数字、下划线和短划线，最长 64 个 Token。当 `type` 为 `function` 或 `custom` 时必填。
              description:
                type: string
                description: 工具描述信息，帮助模型判断何时以及如何调用该工具。当 `type` 为 `function` 时必填，`custom` 时可选。
              parameters:
                type: object
                description: 工具的参数描述，需要是一个合法的 JSON Schema。当 `type` 为 `function` 时可选。若为空表示该工具没有入参。
              format:
                type: object
                description: 工具输入的格式配置。当 `type` 为 `custom` 时可选。若工具依赖特定的文法结构（如 `apply_patch` 补丁文件格式），建议将 `format.type` 设置为 `grammar` 并提供文法规则，帮助模型按指定格式生成调用输入。
                properties:
                  type:
                    type: string
                    enum:
                      - text
                      - grammar
                    description: 取值为 `text`（无特定文法约束的自由文本）或 `grammar`（文法格式）。为 `grammar` 时需配对提供 `syntax` 和 `definition`；为 `text` 时 `syntax` 和 `definition` 均可选。
                  syntax:
                    type: string
                    enum:
                      - lark
                      - regex
                    description: 文法语法类型：`lark` 或 `regex`。
                  definition:
                    type: string
                    description: 文法规则定义。Lark 使用产生式，Regex 使用正则表达式。
              tools:
                type: array
                description: 命名空间内的工具列表。当 `type` 为 `namespace` 时必填。每个元素为 `function` 或 `custom` 工具对象，字段与对应工具定义相同。
                items:
                  type: object
        tool_choice:
          description: |-
            控制模型选择和调用工具的方式。支持字符串格式和对象格式。

            **字符串格式：**
            - `auto`：模型自动决定是否调用工具。
            - `none`：阻止模型调用任何工具。
            - `required`：强制模型调用工具。仅当 tools 列表中只有一个工具时可用。

            **对象格式：**指定模型可使用的工具范围，模型只能从预定义的工具列表中选择并调用。
          oneOf:
            - type: string
              enum:
                - auto
                - none
                - required
              default: auto
            - type: object
              properties:
                mode:
                  type: string
                  enum:
                    - auto
                    - required
                  description: "`auto`：模型自动决定是否调用工具。`required`：强制模型调用工具。"
                tools:
                  type: array
                  description: '允许模型调用的工具定义列表。示例：`[{"type": "function", "name": "get_weather"}]`'
                  items:
                    type: object
                    properties:
                      type:
                        type: string
                        description: 工具的类型。
                      name:
                        type: string
                        description: 工具的名称。
                type:
                  type: string
                  enum:
                    - allowed_tools
                  description: 允许的工具配置类型。值必须为 `allowed_tools`。
        parallel_tool_calls:
          type: boolean
          default: true
          description: 是否开启并行工具调用。kimi-k3 不支持通过此参数控制工具调用的并行性。设置为 `false` 也不能保证串行调用，模型仍可能在一次响应中返回多个 `function_call`。请按实际返回结果处理。
        temperature:
          type: number
          description: |-
            控制生成文本多样性的采样温度。温度越高，生成的文本越多样；温度越低，生成的文本越确定。取值范围：[0, 2)。`temperature` 和 `top_p` 都能控制生成文本的多样性，建议只设置其中一个。

            qwen4-max：思考模式文本、图像、视频均默认 1.0，非思考模式默认 0.7；qwen3.8-max 的视觉温度最低按 0.6 处理规则不适用于本模型。
        top_p:
          type: number
          description: |-
            控制生成文本多样性的核采样概率阈值。`top_p` 越高，生成文本越多样；`top_p` 越低，生成文本越确定。取值范围：(0, 1.0]。`temperature` 和 `top_p` 都能控制生成文本的多样性，建议只设置其中一个。

            qwen4-max：思考模式默认 0.95，非思考模式默认 0.8。
        enable_thinking:
          type: boolean
          description: |-
            是否启用思考模式。设置为 `true` 时，模型在回复前会先进行思考，思考内容通过 `reasoning` 类型的输出项返回。推理 Token 计入 `output_tokens_details.reasoning_tokens`，并按推理 Token 价格计费。启用思考模式时，建议同时启用内置工具，以在复杂任务上获得最佳模型性能。

            qwen4-max 默认开启思考模式（默认值为 true）。

            **该参数不是标准 OpenAI 参数。** Python SDK 需通过 `extra_body={"enable_thinking": True}` 传递；Node.js SDK 和 curl 可直接在顶层参数中使用 `enable_thinking: true`。建议使用 `reasoning.effort` 替代，`enable_thinking` 后续将不再支持。
        reasoning:
          type: object
          description: 思考模式相关配置。
          properties:
            effort:
              type: string
              enum:
                - none
                - minimal
                - low
                - medium
                - high
                - xhigh
                - max
              description: |-
                思考强度档位。kimi-k3.1-pro 的默认值为 `max`，支持 `max`（深度推理）、`high`（增强推理）、`medium`（中度推理）和 `low`（轻度推理），以下说明适用于其他模型。

                支持 `none`、`minimal`、`low`、`medium`、`high`、`xhigh`、`max` 共 7 个递增档位。降低该值可加快响应速度并减少推理 Token 的消耗。

                - **qwen4-max**：默认值 `high`，支持 `none`、`minimal`、`low`、`medium`、`high`、`xhigh`、`max`；`minimal`/`low` 映射为 `low`，`medium`/`high` 映射为 `high`，`xhigh`/`max` 映射为 `xhigh`，`none` 关闭思考。仅设置档位时思考长度上限默认为 131072；均未设置时为 `high` 和 131072。
                - **Qwen3.8 系列**：默认值 `xhigh`，支持 `none`、`low`、`medium`、`xhigh`；`minimal` 映射为 `low`，`high` 和 `max` 映射为 `xhigh`。
                - **`deepseek-v4-flash-0731`、`deepseek-v4-pro-0813`**：默认值 `high`，支持 `none`、`low`、`high`、`max`；`minimal` 映射为 `low`，`medium` 映射为 `high`，`xhigh` 映射为 `max`。
                - **`deepseek-v4.1-flash`、`deepseek-v4.1-flash-1017`**：默认值 `high`，支持 `none`、`low`、`high`、`max`；`minimal` 映射为 `low`，`medium` 和 `xhigh` 映射为 `high`，传入 `ultra` 会返回错误。
                - **`glm-5.3`**：默认值 `max`，支持 `low`、`high`、`max`；`minimal` 映射为 `low`，`medium` 映射为 `high`，`xhigh` 映射为 `max`。
                - **`glm-5.2`、`deepseek-v4-pro`、`deepseek-v4-flash-0731`**：默认值 `high`，支持 `none`、`high`、`max`；`minimal`、`low` 和 `medium` 映射为 `high`，`xhigh` 映射为 `max`。

                `glm-5.3` 推荐使用 `max` 档位。
            summary:
              type: string
              enum:
                - auto
              description: 仅 qwen4-max。auto 同时开启思维链摘要与加密。 [CoT summary](/developer-guides/text-generation/cot-summary).
        max_output_tokens:
          type: integer
          minimum: 16
          description: |-
            输出 Token 的最大数量，最小值为 16。

            - **qwen4-max、Qwen3.8 系列**：模型回复内容和思维链内容之和的最大 Token 数。qwen4-max 思考模式最大 262144，非思考模式最大 131072，未传入时使用当前模式的最大值。
            - **其余模型**：模型回复内容的最大 Token 数。

            模型输出超过此值时生成将提前停止，状态为 `incomplete`。
        text:
          type: object
          description: 文本输出配置，用于控制模型输出纯文本或结构化 JSON 数据。
          properties:
            format:
              description: '指定模型必须输出的格式。默认值为 `{"type": "text"}`。'
              oneOf:
                - title: ResponseFormatText
                  type: object
                  description: 默认值，输出文字。
                  properties:
                    type:
                      type: string
                      enum:
                        - text
                      description: 固定为 `text`。
                  required:
                    - type
                - title: ResponseFormatTextJSONSchemaConfig
                  type: object
                  description: 输出严格符合指定 JSON Schema 的 JSON 字符串，可精确控制输出结构与字段类型。适用于 qwen3.8 系列、deepseek-v4 系列、glm-5 系列等模型；deepseek-v4.1 系列即将支持。使用该类型时，提示词无需包含 JSON 关键词。
                  properties:
                    type:
                      type: string
                      enum:
                        - json_schema
                      description: 固定为 `json_schema`。
                    json_schema:
                      type: object
                      description: JSON Schema 配置。
                      properties:
                        name:
                          type: string
                          description: Schema 的名称。
                        schema:
                          type: object
                          description: 描述输出结构的 JSON Schema 对象。通过 `properties` 定义字段结构，通过 `required` 声明必填字段列表，通过 `additionalProperties` 控制是否允许输出未在 Schema 中定义的字段（推荐设置为 `false`，即只输出已定义的字段）。支持的数据类型：string、number、integer、boolean、object、array、enum。相关文档：[配置指南](/developer-guides/text-generation/structured-output#配置指南)。
                        strict:
                          type: boolean
                          description: 是否严格遵循 `schema` 定义的结构。推荐设置为 `true`。
                      required:
                        - name
                        - schema
                  required:
                    - type
                    - json_schema
                - title: ResponseFormatJSONObject
                  type: object
                  description: 输出标准格式的 JSON 字符串。适用于 qwen3.8 系列、deepseek-v4 系列、deepseek-v4.1 系列、glm-5 系列模型及 kimi-k3.1-pro（千问AI平台部署）。使用该类型时，需在提示词中明确指示模型输出 JSON，如：“请按照json格式输出”，否则会报错。
                  properties:
                    type:
                      type: string
                      enum:
                        - json_object
                      description: 固定为 `json_object`。
                  required:
                    - type
        ocr_options:
          type: object
          description: |-
            OCR 内置任务参数，仅适用于 `qwen3.5-ocr` 模型。通过此参数调用内置 OCR 任务（如信息抽取、文字定位等），内置任务结果通过响应中的 `ocr_result` 字段返回。

            解析 PDF 文件时，`task` 的取值决定支持的页数：设置为 `document_parsing` 时最大 50 页；未设置 `task` 或设置为其他任务时，最大 10 页。

            **该参数非 OpenAI 标准参数。** Python SDK 通过 `extra_body={"ocr_options": {...}}` 传递；Node.js SDK 和 curl 直接使用 `ocr_options` 作为顶层参数。
        prompt_cache_options:
          type: object
          properties:
            mode:
              type: string
              enum:
                - implicit
                - explicit
              default: implicit
              description: implicit 自动设置输入末尾断点；explicit 仅使用手动断点。
            ttl:
              type: string
              enum:
                - 5m
                - 1h
              default: 5m
              description: 缓存有效期。
          description: 仅 qwen4-max。传入空对象即开启自动显式缓存，默认 mode=implicit、ttl=5m。未设置顶层 ttl 时，使用最后一个 cache_control 标记的 ttl；该标记未设置或不存在时使用 5m。 [Prompt Cache](/developer-guides/run-and-scale/explicit-cache-qwen4). Python SDK 通过 extra_body 传入此非标准参数。
    InputMessage:
      oneOf:
        - $ref: "#/components/schemas/SystemMessage"
        - $ref: "#/components/schemas/DeveloperMessage"
        - $ref: "#/components/schemas/UserMessage"
        - $ref: "#/components/schemas/AssistantMessage"
        - $ref: "#/components/schemas/ResponseOutputMessage"
        - $ref: "#/components/schemas/FunctionCallInput"
        - $ref: "#/components/schemas/CustomToolCallInput"
        - $ref: "#/components/schemas/FunctionCallOutputInput"
        - $ref: "#/components/schemas/CustomToolCallOutputInput"
        - $ref: "#/components/schemas/ReasoningInput"
        - $ref: "#/components/schemas/WebSearchCallInput"
    SystemMessage:
      title: 系统消息
      type: object
      description: 系统消息，用于设置模型的行为和角色。
      required:
        - role
        - content
      properties:
        role:
          type: string
          enum:
            - system
          description: 消息角色。值必须为 `system`。
        content:
          oneOf:
            - type: string
              description: 纯文本内容。
            - type: array
              description: 内容块数组。
              items:
                type: object
                required:
                  - type
                properties:
                  type:
                    type: string
                    enum:
                      - input_text
                    description: 内容类型，固定为 `input_text`。
                  text:
                    type: string
                    description: 文本内容。
                  prompt_cache_breakpoint:
                    type: object
                    required:
                      - mode
                    properties:
                      mode:
                        type: string
                        enum:
                          - explicit
                    description: 仅 qwen4-max。手动缓存断点。
          description: 消息内容，支持字符串或内容块数组。
        type:
          type: string
          enum:
            - message
          description: 固定为 `message`。可选字段。
    DeveloperMessage:
      title: 开发者消息
      type: object
      description: 开发者消息，用于提供系统级指令。
      required:
        - role
        - content
      properties:
        role:
          type: string
          enum:
            - developer
          description: 消息角色。值必须为 `developer`。
        content:
          oneOf:
            - type: string
              description: 纯文本内容。
            - type: array
              description: 内容块数组。
              items:
                type: object
                required:
                  - type
                properties:
                  type:
                    type: string
                    enum:
                      - input_text
                    description: 内容类型，固定为 `input_text`。
                  text:
                    type: string
                    description: 文本内容。
                  prompt_cache_breakpoint:
                    type: object
                    required:
                      - mode
                    properties:
                      mode:
                        type: string
                        enum:
                          - explicit
                    description: 仅 qwen4-max。手动缓存断点。
          description: 消息内容，支持字符串或内容块数组。
        type:
          type: string
          enum:
            - message
          description: 固定为 `message`。可选字段。
    UserMessage:
      title: 用户消息
      type: object
      description: 向模型传递问题、指令或上下文的用户消息。
      required:
        - role
        - content
      properties:
        role:
          type: string
          enum:
            - user
          description: 消息角色。值必须为 `user`。
        content:
          oneOf:
            - type: string
              description: 纯文本内容。
            - type: array
              description: 用于多模态输入的内容块数组。`qwen3.8-omni-flash` 还支持 `input_audio` 和 `input_video`。
              items:
                type: object
                required:
                  - type
                properties:
                  type:
                    type: string
                    enum:
                      - input_text
                      - input_image
                      - input_file
                      - input_audio
                      - input_video
                    description: 内容类型。`input_text`（文本输入）、`input_image`（图片输入，仅 user 角色）、`input_file`（文件输入，仅 user 角色，支持 PDF 和图片）。`qwen3.8-omni-flash` 的 user 消息还支持 `input_audio` 和 `input_video`，字段说明见下文。
                  text:
                    type: string
                    description: 文本内容。当 type 为 `input_text` 时必填。
                  image_url:
                    type: string
                    description: 支持 URL 或 Base64 编码。当 type 为 `input_image` 时必填。Base64 请传入完整的 Data URI，例如：`data:image/png;base64,iVBORw0K...`。
                  file_url:
                    type: string
                    description: |-
                      文件的公网 URL。当 type 为 `input_file` 时必填。支持 PDF 文件（最大 100 MB）和图片文件（最大 20 MB）。目前 `qwen4-max`、`qwen3.8-flash`、`qwen3.8-max`、`qwen3.5-ocr` 支持此类型。

                      PDF 的页数上限取决于 `ocr_options` 中的 `task`：设置为 `document_parsing` 时最大 50 页；未设置 `task` 或设置为其他任务时，最大 10 页。
                  format:
                    type: string
                    description: 音频格式。当 type 为 `input_audio` 时必填，例如 `wav` 或 `mp3`。仅 `qwen3.8-omni-flash` 的 user 消息支持。
                  audio_url:
                    type: string
                    description: 音频 URL。当 type 为 `input_audio` 时与 `data` 二选一，不能同时传入。仅 `qwen3.8-omni-flash` 的 user 消息支持。
                  data:
                    type: string
                    description: 包含 MIME 类型前缀和 Base64 编码音频的完整 Data URI，例如 `data:audio/wav;base64,UklGR...`。当 type 为 `input_audio` 时与 `audio_url` 二选一，不能同时传入。仅 `qwen3.8-omni-flash` 的 user 消息支持。
                  video_url:
                    type: string
                    description: 视频 URL。当 type 为 `input_video` 时必填。仅 `qwen3.8-omni-flash` 的 user 消息支持。
                  fps:
                    type: number
                    description: 可选的抽帧参数，表示每秒抽取的帧数，例如 `2` 表示每秒抽取 2 帧，不要传字符串。仅 `qwen3.8-omni-flash` 的 user 消息 `input_video` 类型支持。
                  use_multichannel:
                    type: boolean
                    description: 可选，默认 `false`。设为 `true` 时，对双通道或四通道音频进行空间音频解析；设为 `false` 时，按单通道音频解析。在 `type="input_audio"` 的 content 数组元素中传入，与 `type`、`audio_url`、`format` 同级。仅 `qwen3.8-omni-flash` 的 user 消息支持。
                  prompt_cache_breakpoint:
                    type: object
                    required:
                      - mode
                    properties:
                      mode:
                        type: string
                        enum:
                          - explicit
                    description: 仅 qwen4-max。手动缓存断点。
          description: 消息内容。仅含文本时为字符串类型；包含图片、文件或启用显式缓存时为数组类型。`qwen3.8-omni-flash` 还支持 `input_audio` 和 `input_video`。
        type:
          type: string
          enum:
            - message
          description: 固定为 `message`。可选字段。
    AssistantMessage:
      title: 助手消息
      type: object
      description: 助手消息，用于传递模型之前的回复内容。
      required:
        - role
        - content
      properties:
        role:
          type: string
          enum:
            - assistant
          description: 消息角色。值必须为 `assistant`。
        content:
          oneOf:
            - type: string
              description: 纯文本内容。
            - type: array
              description: 内容块数组。
              items:
                type: object
                required:
                  - type
                properties:
                  type:
                    type: string
                    enum:
                      - output_text
                    description: 内容类型，固定为 `output_text`。
                  text:
                    type: string
                    description: 回复文本。
          description: 消息内容，支持字符串或内容块数组。
        type:
          type: string
          enum:
            - message
          description: 固定为 `message`。可选字段。
    WebSearchCallInput:
      title: 网页搜索调用
      type: object
      description: 搜索调用对象。可直接将上一轮响应的 output 中的 web_search_call 项传回 input，用于在多轮对话中传递搜索结果上下文。
      required:
        - type
        - id
        - status
        - action
      properties:
        type:
          type: string
          enum:
            - web_search_call
          description: 固定为 `web_search_call`。
        id:
          type: string
          description: 搜索调用的唯一标识，来自上一轮响应。
        status:
          type: string
          enum:
            - in_progress
            - searching
            - completed
            - failed
          description: 搜索状态。
        action:
          type: object
          description: 搜索信息。仅支持 `search` 类型。
          required:
            - type
          properties:
            type:
              type: string
              enum:
                - search
              description: 搜索类型，固定为 `search`。
            queries:
              type: array
              items:
                type: string
              description: 搜索查询词列表。
            sources:
              type: array
              description: 搜索结果来源列表。
              items:
                type: object
                required:
                  - type
                  - url
                properties:
                  type:
                    type: string
                    enum:
                      - url
                    description: 来源类型，固定为 `url`。
                  url:
                    type: string
                    description: 来源 URL。
    ResponseObject:
      type: object
      description: 响应对象（非流式输出）。
      properties:
        id:
          type: string
          description: 本次响应的唯一 ID，有效期为 7 天。可将此 ID 传入 `previous_response_id` 参数以实现多轮对话。
        created_at:
          type: number
          description: 本次请求的 Unix 时间戳（秒）。
        object:
          type: string
          enum:
            - response
          description: 对象类型。值为 `response`。
        status:
          type: string
          enum:
            - completed
            - failed
            - in_progress
            - cancelled
            - queued
            - incomplete
          description: 响应生成的状态。
        model:
          type: string
          description: 生成本次响应所使用的模型 ID。
        output:
          type: array
          description: 模型生成的输出项数组。数组中元素的类型和顺序取决于模型的响应。
          items:
            $ref: "#/components/schemas/OutputItem"
        parallel_tool_calls:
          type: boolean
          description: 是否启用了并行工具调用。
        tool_choice:
          type: string
          description: 请求中 `tool_choice` 参数的回显值。有效值为 `auto`、`none` 和 `required`。
        tools:
          type: array
          description: 请求中 tools 参数的完整内容回显。结构与请求体中的 tools 参数相同。
          items:
            type: object
        error:
          type: object
          nullable: true
          description: 模型生成响应失败时返回的错误对象。成功时此字段为 `null`。
          properties:
            code:
              type: string
              description: 错误码。
            message:
              type: string
              description: 可读的错误信息。
        tool_usage:
          type: object
          description: 本次请求的工具使用情况，与 `usage` 中的模型 Token 使用情况分开记录。没有工具调用时默认返回空对象 `{}`。
          properties:
            web_search:
              type: object
              description: 网页搜索工具的使用情况。
              properties:
                num_requests:
                  type: integer
                  description: 计费搜索次数。
            code_interpreter:
              type: object
              description: 代码解释器工具的使用情况。
              properties:
                num_requests:
                  type: integer
                  description: 代码解释器的执行次数。
            web_extractor:
              type: object
              description: 网页内容抓取工具的使用情况。
              properties:
                num_requests:
                  type: integer
                  description: 网页内容抓取次数。
            image_search:
              type: object
              description: 图搜图片工具的使用情况。
              properties:
                num_requests:
                  type: integer
                  description: 图搜图片的次数。
            web_search_image:
              type: object
              description: 文搜图片工具的使用情况。
              properties:
                num_requests:
                  type: integer
                  description: 文搜图片的次数。
            pdf_page_parser:
              type: object
              description: PDF 解析工具的使用情况。
              properties:
                num_requests:
                  type: integer
                  description: PDF 解析的页面数。
        usage:
          $ref: "#/components/schemas/Usage"
        prompt_cache_options:
          type: object
          properties:
            mode:
              type: string
              enum:
                - implicit
                - explicit
              default: implicit
              description: implicit 自动设置输入末尾断点；explicit 仅使用手动断点。
            ttl:
              type: string
              enum:
                - 5m
                - 1h
              default: 5m
              description: 缓存有效期。
          description: 仅 qwen4-max。传入空对象即开启自动显式缓存，默认 mode=implicit、ttl=5m。未设置顶层 ttl 时，使用最后一个 cache_control 标记的 ttl；该标记未设置或不存在时使用 5m。 [Prompt Cache](/developer-guides/run-and-scale/explicit-cache-qwen4).
    OutputItem:
      type: object
      description: 模型生成的输出项。
      properties:
        type:
          type: string
          enum:
            - message
            - reasoning
            - function_call
            - web_search_call
            - code_interpreter_call
            - web_extractor_call
            - web_search_image_call
            - image_search_call
            - mcp_call
            - file_search_call
            - custom_tool_call
          description: |-
            输出项的类型。
            - `message`：包含模型生成的最终回复内容。
            - `reasoning`：启用思考模式（`enable_thinking: true`）时返回。推理 Token 计入 `output_tokens_details.reasoning_tokens`，并按推理 Token 价格计费。
            - `function_call`：使用用户自定义 function 工具时返回，需要处理函数调用并返回结果。
            - `custom_tool_call`：使用 `custom` 工具时返回，工具输入位于 `input` 字段。
            - `web_search_call`：使用 `web_search` 工具时返回。
            - `code_interpreter_call`：使用 `code_interpreter` 工具时返回。
            - `web_extractor_call`：使用 `web_extractor` 工具时返回，必须配合 `web_search` 工具使用。
            - `web_search_image_call`：使用 `web_search_image` 工具时返回，包含搜索到的图片列表。
            - `image_search_call`：使用 `image_search` 工具时返回，包含相似图片列表。
            - `mcp_call`：使用 `mcp` 工具时返回，包含 MCP 服务调用的结果。
            - `file_search_call`：使用 `file_search` 工具时返回，包含搜索查询和知识库检索结果。
        id:
          type: string
          description: 输出项的唯一标识符，所有类型的输出项均包含此字段。
        role:
          type: string
          enum:
            - assistant
          description: 消息角色。值为 `assistant`。仅当 type 为 `message` 时存在此字段。
        status:
          type: string
          enum:
            - completed
            - in_progress
          description: 输出项的生成状态。当 type 为 `reasoning` 或 `custom_tool_call` 时不返回此字段。
        name:
          type: string
          description: 工具或函数名称。当 type 为 `function_call`、`custom_tool_call`、`web_search_image_call`、`image_search_call` 或 `mcp_call` 时存在此字段。对于 `web_search_image_call` 和 `image_search_call`，值固定为 `web_search_image` 和 `image_search`。对于 `mcp_call`，值为 MCP 服务中调用的具体函数名，格式为 `<server_label>-<工具名>`。
        namespace:
          type: string
          description: 工具所属的命名空间。调用命名空间内的 `function` 或 `custom` 工具时返回，回传调用项时保留该字段。
        input:
          type: string
          description: 自定义工具的自由文本输入，仅当 type 为 `custom_tool_call` 时存在此字段。
        arguments:
          type: string
          description: |-
            工具调用的参数，为 JSON 字符串格式。当 type 为 `function_call`、`web_search_image_call`、`image_search_call` 或 `mcp_call` 时存在此字段。使用前需通过 `JSON.parse()` 解析。

            **各工具类型的参数内容：**
            - `web_search_image_call`：`{"queries": ["search term 1", "search term 2"]}`，其中 queries 为模型自动生成的搜索词列表。
            - `image_search_call`：`{"img_idx": 0, "bbox": [0, 0, 1000, 1000]}`，其中 `img_idx` 为输入图片的索引（从 0 开始），`bbox` 为搜索区域的边界框坐标 `[x1, y1, x2, y2]`，范围为 0-1000。
            - `function_call`：根据用户自定义函数参数的 schema 生成的参数对象。
            - `mcp_call`：MCP 服务中调用的函数的参数对象。
        call_id:
          type: string
          description: 函数调用的唯一标识符。仅当 type 为 `function_call` 或 `custom_tool_call` 时存在此字段。返回函数调用结果时，必须使用此 ID 关联请求与响应。
        content:
          type: array
          description: 消息内容数组。仅当 type 为 `message` 时存在此字段。
          items:
            type: object
            properties:
              type:
                type: string
                enum:
                  - output_text
                description: 内容类型。值为 `output_text`。
              text:
                type: string
                description: 模型生成的文本内容。
              annotations:
                type: array
                description: 文本注释数组。通常为空数组。
                items:
                  type: object
        summary:
          type: array
          description: 推理摘要数组。仅当 type 为 `reasoning` 时存在此字段。每个元素包含 `type` 字段（值为 `summary_text`）和 `text` 字段（包含摘要文本）。
          items:
            type: object
            properties:
              type:
                type: string
                enum:
                  - summary_text
              text:
                type: string
        action:
          type: object
          description: 搜索动作信息。仅当 type 为 `web_search_call` 时存在此字段。
          properties:
            query:
              type: string
              description: 搜索查询关键词。
            type:
              type: string
              enum:
                - search
              description: 搜索类型。值为 `search`。
            sources:
              type: array
              description: 搜索来源列表。每个元素包含 `type` 字段和 `url` 字段。
              items:
                type: object
                properties:
                  type:
                    type: string
                  url:
                    type: string
        code:
          type: string
          description: 模型生成并执行的代码。仅当 type 为 `code_interpreter_call` 时存在此字段。
        outputs:
          type: array
          description: 代码执行输出数组。仅当 type 为 `code_interpreter_call` 时存在此字段。每个元素包含 `type` 字段（值为 `logs`）和 `logs` 字段（包含代码执行日志）。
          items:
            type: object
            properties:
              type:
                type: string
                enum:
                  - logs
              logs:
                type: string
        container_id:
          type: string
          description: 代码解释器容器的标识符。仅当 type 为 `code_interpreter_call` 时存在此字段。用于在同一会话中关联多次代码执行。
        goal:
          type: string
          description: 提取目标的描述，说明需要从网页中提取哪些信息。仅当 type 为 `web_extractor_call` 时存在此字段。
        output:
          type: string
          description: |-
            工具调用的输出结果，为字符串格式。
            - 当 type 为 `web_extractor_call` 时，为提取的网页内容摘要。
            - 当 type 为 `web_search_image_call` 或 `image_search_call` 时，为包含图片搜索结果数组的 JSON 字符串。每个元素包含 `title` 字段（图片标题）、`url` 字段（图片 URL）和 `index` 字段（序号）。
            - 当 type 为 `mcp_call` 时，为 MCP 服务返回的 JSON 字符串结果。
        urls:
          type: array
          description: 已抓取网页的 URL 列表。仅当 type 为 `web_extractor_call` 时存在此字段。
          items:
            type: string
        server_label:
          type: string
          description: MCP 服务标签。仅当 type 为 `mcp_call` 时存在此字段，用于标识本次调用使用的 MCP 服务。
        queries:
          type: array
          description: 用于知识库检索的查询列表。仅当 type 为 `file_search_call` 时存在此字段。数组元素为模型生成的搜索查询字符串。
          items:
            type: string
        results:
          type: array
          description: 知识库检索结果数组。仅当 type 为 `file_search_call` 时存在此字段。
          items:
            type: object
            properties:
              file_id:
                type: string
                description: 匹配文档的文件 ID。
              filename:
                type: string
                description: 匹配文档的文件名。
              score:
                type: number
                description: 匹配相关性分数，范围为 0 到 1。值越高表示相关性越强。
              text:
                type: string
                description: 匹配文档内容的片段。
        encrypted_content:
          type: string
          description: 仅 type=reasoning 的输出项在摘要模式下返回。 qwen4-max 开启摘要后返回完整思维链密文。每轮开启摘要并原样回传所属消息的密文；不可截断、重新编码、修改或拼接多轮密文。摘要不能替代历史思维链。未产生思考或加密失败时可能缺失。 [CoT summary](/developer-guides/text-generation/cot-summary).
    ResponseChunk:
      type: object
      description: 响应数据块对象（流式输出）。流式输出返回一系列 JSON 对象，每个对象包含用于标识事件类型的 `type` 字段和表示事件顺序的 `sequence_number` 字段。`response.completed` 事件标志流的结束。
      properties:
        type:
          type: string
          enum:
            - response.created
            - response.in_progress
            - response.output_item.added
            - response.content_part.added
            - response.output_text.delta
            - response.output_text.done
            - response.content_part.done
            - response.output_item.done
            - response.reasoning_text.delta
            - response.reasoning_text.done
            - response.web_search_call.in_progress
            - response.web_search_call.searching
            - response.web_search_call.completed
            - response.code_interpreter_call.in_progress
            - response.code_interpreter_call.interpreting
            - response.code_interpreter_call.completed
            - response.mcp_call.in_progress
            - response.mcp_call_arguments.delta
            - response.mcp_call_arguments.done
            - response.mcp_call.completed
            - response.custom_tool_call_input.delta
            - response.custom_tool_call_input.done
            - response.file_search_call.in_progress
            - response.file_search_call.searching
            - response.file_search_call.completed
            - response.completed
            - response.incomplete
          description: |-
            事件类型标识符。
            - `response.created`：响应创建时触发，状态为 `queued`。
            - `response.in_progress`：响应开始处理时触发，状态变为 `in_progress`。
            - `response.output_item.added`：向输出数组中新增输出项时触发。若 `item.type` 为 `web_extractor_call`，表示网页抓取工具调用已开始。
            - `response.content_part.added`：向输出项的 content 数组中新增内容块时触发。
            - `response.output_text.delta`：增量文本生成时触发，可触发多次，`delta` 字段包含新增的文本片段。
            - `response.output_text.done`：文本生成完成时触发，`text` 字段包含完整文本。
            - `response.content_part.done`：内容块生成完成时触发。
            - `response.output_item.done`：输出项生成完成时触发。若 `item.type` 为 `web_extractor_call`，表示网页抓取工具调用已完成。
            - `response.reasoning_text.delta`：（启用思考模式时）推理内容的增量文本。
            - `response.reasoning_text.done`：（启用思考模式时）推理内容生成完成。
            - `response.web_search_call.in_progress` / `searching` / `completed`：（使用 `web_search` 工具时）搜索状态变更事件。
            - `response.code_interpreter_call.in_progress` / `interpreting` / `completed`：（使用 `code_interpreter` 工具时）代码执行状态变更事件。
            - `response.mcp_call.in_progress`：（使用 `mcp` 工具时）MCP 服务调用开始。
            - `response.mcp_call_arguments.delta` / `response.mcp_call_arguments.done`：（使用 `mcp` 工具时）MCP 调用参数的增量和完成事件。
            - `response.mcp_call.completed`：（使用 `mcp` 工具时）MCP 服务调用完成。
            - `response.custom_tool_call_input.delta` / `response.custom_tool_call_input.done`：（使用自定义工具时）工具输入内容的增量文本和完成事件。
            - `response.file_search_call.in_progress` / `searching` / `completed`：（使用 `file_search` 工具时）知识库检索状态变更事件。
            - `response.completed`：响应生成完成时触发，响应对象包含完整响应（含用量信息），此事件标志流的结束。
            - `response.incomplete`：响应因达到 `max_output_tokens` 等限制而提前结束。

            **注意：** 使用 `web_extractor` 工具时，没有专用的事件类型标识符。网页抓取工具调用通过通用的 `response.output_item.added` 和 `response.output_item.done` 事件传达，通过 `item.type` 字段（值为 `web_extractor_call`）进行识别。

            **注意：** 使用 `web_search_image` 或 `image_search` 工具时，没有专用的中间状态事件。工具调用通过 `response.output_item.added`（调用开始）和 `response.output_item.done`（调用完成）事件传达。
        sequence_number:
          type: integer
          description: 事件序号，从 0 开始递增。可用于确保客户端按正确顺序处理事件。
        response:
          type: object
          description: 响应对象。出现在 `response.created`、`response.in_progress`、`response.completed` 和 `response.incomplete` 事件中。在 `response.completed` 和 `response.incomplete` 事件中，包含完整的响应数据（含输出和用量信息），结构与非流式响应的响应对象一致。
        item:
          type: object
          description: 输出项对象。出现在 `response.output_item.added` 和 `response.output_item.done` 事件中。在 added 事件中，为初始骨架，content 为空数组；在 done 事件中，为完整对象。
          properties:
            id:
              type: string
              description: 输出项的唯一标识符，例如 `msg_xxx`。
            type:
              type: string
              enum:
                - message
                - reasoning
                - web_search_call
                - web_search_image_call
                - image_search_call
                - mcp_call
                - file_search_call
              description: 输出项的类型。
            role:
              type: string
              enum:
                - assistant
              description: 消息角色。值为 `assistant`。仅当 type 为 `message` 时存在此字段。
            status:
              type: string
              enum:
                - in_progress
                - completed
              description: 生成状态。在 added 事件中，状态为 `in_progress`；在 done 事件中，状态为 `completed`。
            content:
              type: array
              description: 消息内容数组。在 added 事件中为空数组 `[]`；在 done 事件中包含完整的内容块对象，结构与 `part` 对象相同。
              items:
                type: object
        part:
          type: object
          description: 内容块对象。出现在 `response.content_part.added` 和 `response.content_part.done` 事件中。
          properties:
            type:
              type: string
              enum:
                - output_text
              description: 内容块类型。值为 `output_text`。
            text:
              type: string
              description: 文本内容。在 added 事件中为空字符串；在 done 事件中为完整文本。
            annotations:
              type: array
              description: 文本注释数组。通常为空数组。
              items:
                type: object
            logprobs:
              type: object
              nullable: true
              description: Token 的对数概率信息。目前为 `null`。
        delta:
          type: string
          description: 增量文本内容。出现在 `response.output_text.delta` 事件中，包含新增的文本片段。客户端应将所有 delta 片段拼接以获得完整文本。
        text:
          type: string
          description: 完整文本内容。出现在 `response.output_text.done` 事件中，包含内容块的完整文本，可用于验证拼接的 delta 结果。
        item_id:
          type: string
          description: 输出项的唯一标识符，用于关联同一输出项的相关事件。
        output_index:
          type: integer
          description: 输出项在 output 数组中的索引位置。
        content_index:
          type: integer
          description: 内容块在 content 数组中的索引位置。
    Usage:
      type: object
      description: Qwen4 系列、Kimi-K3.1 系列及后续新模型使用 input_tokens_details 缓存明细与 output_tokens_details.reasoning_tokens，不再返回 x_details 或 x_tools；旧模型仍可能返回旧结构。
      properties:
        input_tokens:
          type: integer
          description: 输入 Token 数量。
        output_tokens:
          type: integer
          description: 模型输出的 Token 数量。
        total_tokens:
          type: integer
          description: 消耗的 Token 总数，即 `input_tokens` 与 `output_tokens` 之和。
        input_tokens_details:
          type: object
          description: 输入 Token 的细分类别。
          properties:
            cached_tokens:
              type: integer
              description: 命中缓存的 Token 数量。
            cache_write_tokens:
              type: integer
              description: 缓存创建 Token 数。
            cache_write_tokens_details:
              type: object
              properties:
                ttl_5m_tokens:
                  type: integer
                ttl_1h_tokens:
                  type: integer
        output_tokens_details:
          type: object
          description: 输出 Token 的细分类别。
          properties:
            reasoning_tokens:
              type: integer
              description: 思考过程中消耗的 Token 数量。
        x_details:
          type: array
          description: |-
            仅旧模型返回；Qwen4、Kimi-K3.1 及后续新模型不返回。

            按计费类型细分的 Token 详情。
          items:
            type: object
            properties:
              input_tokens:
                type: integer
                description: 输入的 Token 数。
              output_tokens:
                type: integer
                description: 模型输出的 Token 数。
              total_tokens:
                type: integer
                description: 消耗的总 Token 数，为 input_tokens 与 output_tokens 的总和。
              x_billing_type:
                type: string
                description: 固定为 `response_api`。
              image_tokens:
                type: integer
                description: 图像输入的 Token 数。包含图像输入时返回，等同于 `input_tokens_details.image_tokens`。
              input_tokens_details:
                type: object
                description: 输入 Token 的细粒度分类与缓存详情。多模态输入或启用 Session 缓存时返回。
                properties:
                  text_tokens:
                    type: integer
                    description: 文本输入的 Token 数。
                  image_tokens:
                    type: integer
                    description: 图像输入的 Token 数。
                  cached_tokens:
                    type: integer
                    description: 命中缓存的 Token 数。
                  cache_creation_input_tokens:
                    type: integer
                    description: 本次请求新创建缓存的 Token 数。
                  cache_creation:
                    type: object
                    description: 缓存创建详情。
                    properties:
                      ephemeral_5m_input_tokens:
                        type: integer
                        description: 5 分钟临时缓存新创建的 Token 数。
                  cache_type:
                    type: string
                    description: 缓存类型，固定为 `ephemeral`。
              output_tokens_details:
                type: object
                description: 输出 Token 的细粒度分类。多模态输入时返回。
                properties:
                  reasoning_tokens:
                    type: integer
                    description: 思考过程 Token 数。
                  text_tokens:
                    type: integer
                    description: 文本输出的 Token 数。多模态输入时返回。
              plugins:
                type: object
                description: 内置工具调用统计。使用内置工具（如 `web_search`）时返回，与顶级 `x_tools` 字段内容相同。
                properties:
                  web_search:
                    type: object
                    description: 联网搜索调用统计。
                    properties:
                      count:
                        type: integer
                        description: 本次响应中联网搜索的调用次数。
        x_tools:
          type: object
          description: |-
            仅旧模型返回；Qwen4、Kimi-K3.1 及后续新模型不返回。

            工具使用的统计信息。如使用了内置工具，此字段包含每个工具的调用次数。示例：`{"web_search": {"count": 1}}`
    ErrorResponse:
      type: object
      properties:
        request_id:
          type: string
          description: 用于追踪和调试的唯一请求 ID。
        code:
          type: string
          description: 错误码。
        message:
          type: string
          description: 可读的错误信息。
    DeleteResponseResult:
      type: object
      properties:
        id:
          type: string
          description: 被删除的 Response ID。
        deleted:
          type: boolean
          description: 是否删除成功，成功为 `true`。
    InputItemsList:
      type: object
      properties:
        data:
          type: array
          description: 输入项列表。每个元素是一个消息对象。多轮对话（使用 `previous_response_id` 串联）中，会按发生顺序包含历史用户消息与历史模型回复。
          items:
            type: object
            properties:
              id:
                type: string
                description: 消息的唯一标识符。
              role:
                type: string
                enum:
                  - user
                  - assistant
                description: 消息角色，取值为 `user` 或 `assistant`。
              content:
                type: array
                description: 消息内容数组。元素的 `type` 取值为 `input_text`（用户输入）或 `output_text`（模型回复）。
                items:
                  type: object
                  properties:
                    type:
                      type: string
                      description: 内容类型：`input_text` 或 `output_text`。
                    text:
                      type: string
                      description: 文本内容。
              type:
                type: string
                description: 固定为 `message`。
              status:
                type: string
                description: 消息状态，固定为 `completed`。
        first_id:
          type: string
          description: 列表中第一个元素的 ID。
        last_id:
          type: string
          description: 列表中最后一个元素的 ID。
        has_more:
          type: boolean
          description: 是否还有未返回的数据。当为 `true` 时，把本次返回的 `last_id` 作为下一次请求的 `after` 参数，可继续获取后续数据。
        id:
          type: string
          description: 对应的 Response ID。
        model:
          type: string
          description: 生成该 Response 时使用的模型名称。
        created_at:
          type: integer
          description: Response 创建时间的 Unix 时间戳（毫秒）。注意：与创建响应/获取响应接口返回的 `created_at`（秒）单位不同。
        previous_response_id:
          type: string
          nullable: true
          description: 多轮对话时返回，值为上一轮的 Response ID。
    ResponseOutputMessage:
      title: 响应输出消息
      type: object
      description: 模型的输出消息对象。可直接将上一轮响应的 output 中的 message 项传回 input，用于多轮对话场景。
      required:
        - type
        - id
        - role
        - status
        - content
      properties:
        type:
          type: string
          enum:
            - message
          description: 固定为 `message`。
        id:
          type: string
          description: 输出消息的唯一标识，来自上一轮响应。
        role:
          type: string
          enum:
            - assistant
          description: 固定为 `assistant`。
        status:
          type: string
          enum:
            - in_progress
            - completed
            - incomplete
          description: 消息状态。
        content:
          type: array
          description: 内容数组，元素为 output_text 类型对象。
          items:
            type: object
            required:
              - type
              - text
            properties:
              type:
                type: string
                enum:
                  - output_text
                description: 固定为 `output_text`。
              text:
                type: string
                description: 回复文本。
              annotations:
                type: array
                description: 标注信息。
                items:
                  type: object
    FunctionCallInput:
      title: 函数调用
      type: object
      description: 模型决定调用外部工具时生成的结构化指令。可将上一轮响应的 output 中的 function_call 项传回 input。
      required:
        - type
        - name
        - arguments
        - call_id
      properties:
        type:
          type: string
          enum:
            - function_call
          description: 固定为 `function_call`。
        id:
          type: string
          description: Function Call 的唯一标识，来自上一轮响应。
        name:
          type: string
          description: 工具函数名称。
        arguments:
          type: string
          description: 工具调用参数，JSON 字符串格式。
        namespace:
          type: string
          description: 工具所属的命名空间。调用命名空间内的 `function` 或 `custom` 工具时返回，回传调用项时保留该字段。
        call_id:
          type: string
          description: 工具调用的标识符，需与模型返回的 `call_id` 一致。
        status:
          type: string
          enum:
            - in_progress
            - completed
            - incomplete
          description: 状态。
    CustomToolCallInput:
      title: 自定义工具调用
      type: object
      description: 模型返回的自定义工具调用。执行工具后，将调用项和对应的 `custom_tool_call_output` 追加到下一轮请求的 `input` 中。
      required:
        - type
        - name
        - input
        - call_id
      properties:
        type:
          type: string
          enum:
            - custom_tool_call
          description: 固定为 `custom_tool_call`。
        id:
          type: string
          description: 上一轮响应中的调用项 ID，原样回传。
        name:
          type: string
          description: 工具名称，例如 `emit_code`。
        input:
          type: string
          description: 自定义工具的自由文本输入，仅当 `type` 为 `custom_tool_call` 时存在。
        call_id:
          type: string
          description: 工具调用标识符，使用模型返回的 `call_id`。
        namespace:
          type: string
          description: 工具所属的命名空间。调用命名空间内的 `function` 或 `custom` 工具时返回，回传调用项时保留该字段。
    CustomToolCallOutputInput:
      title: 自定义工具调用输出
      type: object
      description: 自定义工具的执行结果，通过 `call_id` 关联对应的调用。
      required:
        - type
        - call_id
        - output
      properties:
        type:
          type: string
          enum:
            - custom_tool_call_output
          description: 固定为 `custom_tool_call_output`。
        call_id:
          type: string
          description: 工具调用标识符，使用模型返回的 `call_id`。
        output:
          type: string
          description: 自定义工具的执行结果，通过 `call_id` 关联对应的调用。
    FunctionCallOutputInput:
      title: 函数调用输出
      type: object
      description: 工具调用的输出结果。在消息列表中必须紧跟对应的 `function_call` 消息。
      required:
        - type
        - call_id
        - output
      properties:
        type:
          type: string
          enum:
            - function_call_output
          description: 固定为 `function_call_output`。
        id:
          type: string
          description: Function Call Output 的唯一标识。
        call_id:
          type: string
          description: 工具调用的标识符，需与模型返回的 `call_id` 一致。
        output:
          type:
            - string
            - array
          description: 工具函数的执行结果。纯文本结果传入 string；需要模型理解工具产出的图片时传入 array，一个 output 中可包含多张图片。图片 URL 作为 string 传入时按普通文本处理，不会被解析为图片。
          items:
            type: object
            properties:
              type:
                type: string
                enum:
                  - input_text
                  - input_image
                description: 内容类型。可选值：`input_text`（文本）、`input_image`（图片）。不支持 `input_file`、`output_text` 以及音频、视频类型。
              text:
                type: string
                description: 文本内容。当 type 为 `input_text` 时必填。
              image_url:
                type: string
                description: '支持 URL 或者 Base64 编码，当 type 为 `input_image` 时必填。此处为 string 类型，不支持 {"url": "..."} 嵌套对象形式。'
              prompt_cache_breakpoint:
                type: object
                required:
                  - mode
                properties:
                  mode:
                    type: string
                    enum:
                      - explicit
                description: 仅 qwen4-max。手动缓存断点。
        status:
          type: string
          enum:
            - in_progress
            - completed
            - incomplete
          description: 状态。
    ReasoningInput:
      title: 推理
      type: object
      description: 模型的思考内容。可直接将上一轮响应的 output 中的 reasoning 项传回 input，用于在多轮对话中传递思考内容。
      required:
        - type
        - id
        - summary
      properties:
        type:
          type: string
          enum:
            - reasoning
          description: 固定为 `reasoning`。
        id:
          type: string
          description: 思考内容的唯一标识，来自上一轮响应。
        summary:
          type: array
          description: 思考摘要内容。
          items:
            type: object
            required:
              - type
              - text
            properties:
              type:
                type: string
                enum:
                  - summary_text
                description: 固定为 `summary_text`。
              text:
                type: string
                description: 摘要文本。
        status:
          type: string
          enum:
            - in_progress
            - completed
            - incomplete
          description: 状态。
        encrypted_content:
          type: string
          description: qwen4-max 开启摘要后返回完整思维链密文。每轮开启摘要并原样回传所属消息的密文；不可截断、重新编码、修改或拼接多轮密文。摘要不能替代历史思维链。未产生思考或加密失败时可能缺失。 [CoT summary](/developer-guides/text-generation/cot-summary).
````
