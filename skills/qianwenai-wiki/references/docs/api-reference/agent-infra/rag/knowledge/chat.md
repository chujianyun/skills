> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 知识问答

> 基于知识库的 SSE 流式问答

基于知识库的智能问答接口。接口通过 SSE 流式输出，把回答过程拆成三个阶段依次返回：先规划（思考要查什么、查哪个库），再工具调用（执行检索），最后生成（输出回答）。调用前须先在控制台创建并发布问答服务。

<Note>
  响应以 SSE 流式事件返回，事件生命周期为：`plan_start → plan_end → tool_calling → tool_return → generation_start → generation_end`。`plan → tool_calling → tool_return` 整段可重复多次（多轮检索）。
</Note>

## 基本信息

| 项目           | 说明                                                              |
| ------------ | --------------------------------------------------------------- |
| 调用方式         | HTTP 接口调用，SSE 流式输出                                              |
| 请求地址         | `POST https://maas.qianwenaiapi.com/api/v2/apps/knowledge/chat` |
| Content-Type | `application/json`                                              |
| Accept       | 建议传 `text/event-stream`                                         |
| 鉴权           | `Authorization: Bearer <API-Key>`                               |
| 限流           | 默认用户维度 25 QPS                                                   |

## 执行阶段

| 执行阶段（`group`） | 说明                    |
| ------------- | --------------------- |
| `planning`    | 规划中，包含 start 和 end 事件 |
| `generating`  | 生成中，包含 start 和 end 事件 |

| 当前步骤（`step`）   | 说明                              |
| -------------- | ------------------------------- |
| `planning`     | 规划中                             |
| `tool_calling` | 工具调用中（此时 `group` 仍为 `planning`） |
| `generating`   | 生成中                             |

<Note>
  由于模型原因 `step_change` 值可能不存在，请优先使用持久化的 `step`。空包情况下 `step`、`step_change`、`group` 字段可能不存在。`tool_call` 由 `tool_calling`（抛出 tool\_calls）与 `tool_return`（工具返回）两个事件组成。
</Note>

## 步骤变化事件

| `step`         | `step_change`      | 事件   | 说明                                                                                 |
| -------------- | ------------------ | ---- | ---------------------------------------------------------------------------------- |
| `planning`     | `plan_start`       | 开始规划 | `step` 变为 `planning`，后续 `content` 为规划内容                                            |
| `planning`     | 空                  | 规划中  | `content` 为规划文本流                                                                   |
| `planning`     | `plan_end`         | 结束规划 | `step` 即将变化，事件发生时仍为 `planning`                                                     |
| `tool_calling` | `tool_calling`     | 工具调用 | 抛出完整 `tool_calls`（含工具名与参数），携带本轮 `usage`                                            |
| `tool_calling` | `tool_return`      | 工具返回 | `role` 为 `tool`，`content` 为返回摘要，`additional_kwargs.extra_json` 为结构化返回（检索类即 `docs`） |
| `generating`   | `generation_start` | 开始生成 | 后续 `content` 为最终回答文本流                                                              |
| `generating`   | 空                  | 生成中  | `content` 为回答文本流                                                                   |
| `generating`   | `generation_end`   | 结束生成 | `finish_reason` 为 `stop`，携带最终 `usage`                                              |

### 事件生命周期

```mermaid
graph TD
    PS[plan_start] --> P[planning 规划流式]
    P --> PE[plan_end]
    PE --> TC[tool_calling 抛出 tool_calls]
    TC --> TR[tool_return 返回 docs]
    TR --> RP{再次规划?}
    RP -->|是| PS
    RP -->|否| GS[generation_start]
    GS --> G[generating 回答流式]
    G --> GE[generation_end stop]
```

## 工具清单

模型在工具调用阶段会从以下工具里选用，工具名放在 `tool_calls[].function.name`。`arguments` 是一段 JSON 字符串，需要再解析一次才能拿到具体参数；工具的返回结果放在 `tool_return` 帧的 `additional_kwargs.extra_json.docs` 里。

| `function.name`   | 工具                | arguments                                                        | 返回 `docs[]`                                    |
| ----------------- | ----------------- | ---------------------------------------------------------------- | ---------------------------------------------- |
| `semantic_search` | 知识库搜索             | `{"query", "target_ids"}`                                        | 命中切片数组，含正文与多维得分                                |
| `obtain_file`     | 获取文件完整内容          | `{"file_id", "max_tokens"}`                                      | 文件级信息（含 Markdown 预签 URL），全文在 `message.content` |
| `execute_sql`     | 执行 SQL 查询（NL2SQL） | `{"sql", "knowledge_base_id"}`                                   | SQL 结果行，每行 = `_citation_index` + 查询列字段         |
| `section_browse`  | 章节检索              | `{"knowledge_base_id", "file_id", "section_path"}`               | 章节预览（前 300 字）                                  |
| `section_peruse`  | 章节精读              | `{"knowledge_base_id", "file_id", "section_path", "max_tokens"}` | 章节完整内容                                         |

<Note>
  - `max_tokens`（`obtain_file` / `section_peruse`）为字符串形式的数字，如 `"989482"`。
  - `target_ids` / `knowledge_base_id` 即知识库（pipeline）ID；`section_path` 形如 `开放接口文档>接口调用说明`（`>` 分隔层级）。
  - 一次请求中多个工具可串联调用（如 `semantic_search` 定位文件 → `obtain_file` 取全文）。
</Note>

## 临时文件（session\_files）

开启控制台**文件预解析**后，可在对话时临时传入文件。文件 ID 通过 [addFile（注册文件）](/api-reference/agent-infra/rag/connector/add-file) 接口获取，完整链路：

1. 调用 [applyFileUploadLease](/api-reference/agent-infra/rag/connector/upload-lease) 获取上传租约与 OSS 预签名 URL
2. 使用返回的 URL 通过 PUT 上传文件到 OSS
3. 调用 [addFile](/api-reference/agent-infra/rag/connector/add-file) 注册文件，获取 `fileId`
4. 将该 `fileId` 传入本接口的 `parameters.agent_options.session_files`（最多 10 个）

<Warning>
  未在控制台开启文件预解析时，`session_files` 参数不会被识别。
</Warning>

## 客户端拼接建议

| 目标   | 拼接方式                                                                               |
| ---- | ---------------------------------------------------------------------------------- |
| 规划全文 | 累加所有 `step == "planning"` 帧的 `message.content`                                     |
| 最终回答 | 累加所有 `step == "generating"` 帧的 `message.content`                                   |
| 引用来源 | 从 `tool_return` 帧的 `additional_kwargs.extra_json.docs` 取，按 `_citation_index` 与正文对应 |
| 用量统计 | 取 `generation_end` 帧顶层 `usage`（最终回答用量）；检索用量见对应 `tool_calling` 帧                    |

## 多轮对话

平台不保存对话状态，每次请求需传入完整 `messages` 历史。建议限制历史长度（最近 10 轮），避免超出模型上下文窗口。

## OpenAPI

````yaml post /api/v2/apps/knowledge/chat
openapi: 3.1.0
info:
  title: RAG 知识问答 API
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v2/apps/knowledge/chat:
    post:
      operationId: knowledgeChat
      summary: 知识问答
      description: 基于知识库的智能问答接口。通过 SSE 流式输出，依次返回规划、工具调用、生成三个阶段。调用前须先在控制台创建并发布问答服务，否则会报 Agent 未发布。多轮上下文靠传入的 input.messages 历史承载，响应不返回 session_id。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/KnowledgeChatRequest"
            example:
              input:
                messages:
                  - role: user
                    content:
                      - type: text
                        text: 什么是千问AI平台知识库？
              parameters:
                agent_options:
                  agent_id: aid-xxxxxxxxxxxxxxxx
              stream: true
      responses:
        "200":
          description: 流式响应，Content-Type 为 `text/event-stream`。每个事件以 `data:` 开头，内容为下述 JSON 结构。
          content:
            text/event-stream:
              schema:
                $ref: "#/components/schemas/KnowledgeChatResponse"
              example:
                output:
                  choices:
                    - message:
                        role: assistant
                        type: ai
                        content: 千问AI平台知识库是千问AI平台提供的知识管理服务，支持文档导入、自动切片、语义检索与问答。
                        extra:
                          step_change: generation_start
                          step: generating
                          group: generating
                        tool_calls: []
                      finish_reason: ""
                  request_id: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
                code: "200"
                message: Success
                request_id: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
        "401":
          description: 鉴权失败 — API Key 无效或缺失
          content:
            application/json:
              example:
                code: InvalidApiKey
                status_code: 401
                message: Invalid API-key provided.
                request_id: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
        "500":
          description: SSE error 帧 — Agent 不存在或未发布等服务端错误
          content:
            application/json:
              example:
                code: AgentApp.NotFound
                message: Agent application not found.
                request_id: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
      x-codeSamples:
        - lang: bash
          label: cURL
          source: |-
            curl -X POST "https://maas.qianwenaiapi.com/api/v2/apps/knowledge/chat" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -H "Accept: text/event-stream" \
              -d '{
                "input": {
                  "messages": [
                    {"role": "user", "content": [{"type": "text", "text": "什么是千问AI平台知识库？"}]}
                  ]
                },
                "parameters": {
                  "agent_options": {
                    "agent_id": "aid-xxxxxxxxxxxxxxxx"
                  }
                },
                "stream": true
              }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v2/apps/knowledge/chat",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                    "Accept": "text/event-stream",
                },
                json={
                    "input": {
                        "messages": [
                            {"role": "user", "content": [{"type": "text", "text": "什么是千问AI平台知识库？"}]}
                        ]
                    },
                    "parameters": {
                        "agent_options": {
                            "agent_id": "aid-xxxxxxxxxxxxxxxx"
                        }
                    },
                    "stream": True,
                },
                stream=True,
            )
            for line in resp.iter_lines():
                if line:
                    print(line.decode())
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key，在控制台 [API Key 页面](https://platform.qianwenai.com/home/api-keys) 获取。
  schemas:
    KnowledgeChatRequest:
      type: object
      required:
        - input
        - parameters
        - stream
      properties:
        input:
          type: object
          required:
            - messages
          description: 输入参数。
          properties:
            request_id:
              type: string
              description: 业务侧自定义请求 ID。
            messages:
              type: array
              description: 对话消息列表，DashScope 标准格式。
              items:
                $ref: "#/components/schemas/ChatMessage"
        parameters:
          type: object
          required:
            - agent_options
          description: 配置参数字段。
          properties:
            agent_options:
              $ref: "#/components/schemas/AgentOptions"
              description: 智能体专用参数，包含 agent_id 等。
        stream:
          type: boolean
          default: true
          description: 是否开启流式输出。必须填 `true`，当前版本仅支持流式响应；填 `false` 或不填请求将失败。
    ChatMessage:
      type: object
      required:
        - role
        - content
      properties:
        role:
          type: string
          enum:
            - user
            - assistant
          description: 消息角色：`user` 或 `assistant`。
        content:
          description: 消息内容，支持纯文本或多模态数组。纯文本传字符串；多模态传数组，元素为 ContentPart（如 `[{"type":"text","text":"..."},{"type":"image_url","image_url":{"url":"..."}}]`）。
          oneOf:
            - type: string
            - type: array
              items:
                $ref: "#/components/schemas/ContentPart"
    ContentPart:
      type: object
      required:
        - type
      properties:
        type:
          type: string
          enum:
            - text
            - image_url
          description: 多模态元素类型：`text` 或 `image_url`。
        text:
          type: string
          description: "`type=text` 时的文本内容。"
        image_url:
          type: object
          description: "`type=image_url` 时的图片信息。"
          properties:
            url:
              type: string
              description: 图片地址，支持公网 URL 或 base64：`data:<mime_type>;base64,<base64_image>`。
    AgentOptions:
      type: object
      required:
        - agent_id
      properties:
        agent_id:
          type: string
          description: 问答服务（agent）应用 ID，在控制台知识问答页面创建并发布后获取。
        session_files:
          type: array
          items:
            type: string
          maxItems: 10
          description: 会话文件 ID 列表，最多 10 个。须在控制台开启文件预解析后传入才生效；文件 ID 通过 [addFile（注册文件）](/api/connector/add-file) 接口获取。
    KnowledgeChatResponse:
      type: object
      description: SSE 流式响应。每一帧 `data:` 后面是一个 JSON，output.choices 是这一帧新增的内容。用 message.extra.step_change 判断当前在哪个阶段（规划/工具调用/生成），finish_reason 为 stop 表示流结束。
      properties:
        output:
          type: object
          properties:
            request_id:
              type: string
              description: 业务侧自定义请求 ID（与请求 input.request_id 对应）。
            choices:
              type: array
              description: 模型输出信息，长度恒为 1。
              items:
                $ref: "#/components/schemas/ChatChoice"
        code:
          type: string
          description: 状态码，成功为 `200`。
        message:
          type: string
          description: 状态信息，成功为 `Success`。
        request_id:
          type: string
          description: 请求 ID（DashScope 平台级，全流不变）。
        usage:
          $ref: "#/components/schemas/Usage"
          description: 用量统计。仅出现在 tool_calling 与 generation_end 等结算帧，普通流式片段不携带。
    ChatChoice:
      type: object
      properties:
        message:
          $ref: "#/components/schemas/ChatMessageOutput"
        finish_reason:
          type: string
          description: 生成结束原因，仅尾包输出 `stop`；流式片段为 `""`。
    ChatMessageOutput:
      type: object
      description: 一条消息，包含模型回复的内容、工具调用信息和当前所处阶段。
      properties:
        role:
          type: string
          enum:
            - user
            - assistant
            - tool
          description: 角色：`user`、`assistant`、`tool`。
        content:
          description: 生成内容/工具返回内容。planning 阶段（思考内容）为规划文本流，generating 阶段为回答文本流，边界帧可为空字符串。也可是多模态数组。
          oneOf:
            - type: string
            - type: array
              items:
                type: object
        id:
          type: string
          description: 本次 run 的唯一 ID（如 `run--xxxx`），同一轮内不变。
        type:
          type: string
          enum:
            - ai
            - tool
          description: 消息类型：`ai`（assistant 帧，含思考/planning/生成）、`tool`（工具返回帧）。
        tool_calls:
          type: array
          description: 工具调用信息，见[工具清单](/api/knowledge/chat#%E5%B7%A5%E5%85%B7%E6%B8%85%E5%8D%95)。仅 tool_calling 帧携带，其余为 `[]`。
          items:
            $ref: "#/components/schemas/ToolCall"
        tool_call_id:
          type: string
          description: 工具返回帧：对应 `tool_calls[].id`，用于关联触发帧与返回帧。
        additional_kwargs:
          type: object
          description: 附加参数。assistant 帧为 `{}`；tool 帧携带 `extra_json`，为工具返回的结构化结果（检索类工具为 `docs` 切片数组，含正文、文档信息、得分等字段）。
        extra:
          $ref: "#/components/schemas/MessageExtra"
        response_metadata:
          type: object
          description: 请求模型调用详细信息。边界帧携带 `agent_name`、`request_id`，有时含 `model_name`、`finish_reason`；普通片段为 `{}`。
    ToolCall:
      type: object
      properties:
        index:
          type: integer
          description: 调用序号，从 0 起。一次工具调用帧可并行触发多个工具，index 标识序号。
        id:
          type: string
          description: 调用 ID（如 `call_xxxx`），与后续 tool 帧的 `tool_call_id` 对应。
        type:
          type: string
          description: 固定 `function`。
        function:
          $ref: "#/components/schemas/ToolFunction"
    ToolFunction:
      type: object
      properties:
        name:
          type: string
          description: 工具调用名称，取值见[工具清单](/api/knowledge/chat#%E5%B7%A5%E5%85%B7%E6%B8%85%E5%8D%95)（`semantic_search` / `obtain_file` / `execute_sql` / `section_browse` / `section_peruse`）。
        arguments:
          type: string
          description: '工具调用参数，**JSON 字符串**（需二次解析），如 `{"query": "...", "target_ids": ["..."]}`。'
    MessageExtra:
      type: object
      description: 步骤状态信息。
      properties:
        group:
          type: string
          enum:
            - planning
            - generating
          description: 大阶段：`planning`（规划阶段，包含开始和结束事件）、`generating`（生成阶段，包含开始和结束事件）。工具调用时大阶段还是 planning，只是细分步骤变成 tool_calling。
        step:
          type: string
          enum:
            - planning
            - tool_calling
            - generating
          description: 当前步骤。`step_change` 有时可能不返回，建议以 `step` 为准。
        step_change:
          type: string
          description: 步骤变化事件：`plan_start` / `plan_end` / `tool_calling` / `tool_return` / `generation_start` / `generation_end`，或空（进行中）。空包时可能不存在。
    Usage:
      type: object
      properties:
        input_tokens:
          type: integer
          description: 输入 tokens。
        output_tokens:
          type: integer
          description: 输出 tokens。
        total_tokens:
          type: integer
          description: 总 tokens。
        cached_tokens:
          type: integer
          description: 命中缓存的 tokens。
````
