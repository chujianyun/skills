> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 创建 Agent

> 创建一个新的知识库 Agent，初始状态为 draft

版本为 `beta`。

<Note>
  创建 Agent 需要知识库-创建权限。
</Note>

## agent\_config 结构

`agent_config` 的字段组成取决于 `agent_scene` 的取值：

- **chat 场景**：`agent_policy`、`agent_model`、`enable_session_file`、`enable_refusal`、`enable_anti_leak`、`enable_rich_text`、`enable_citation`、`temperature`、`max_num_llm_calls`、`max_completion_tokens`、`session_file_max_parse_length`、`kb_search_configs`
- **search 场景**：`agent_policy`、`enable_kb_router`、`kb_router_model`、`rerank_top_n`、`kb_search_configs`、`hybrid_rerank`

`kb_search_configs[]` 元素字段：`id`、`weight`、`credibility_level`、`dense_similarity_top_k`、`sparse_similarity_top_k`、`rerank_top_n`、`rerank_min_score`、`rerank`、`search_filters`

<Note>
  `name`、`desc`、`knowledge_type` 等字段由系统自动从知识库回填，传入将被忽略并覆盖。
</Note>

## OpenAPI

````yaml post /api/v1/indices/rag/app/create
openapi: 3.1.0
info:
  title: RAG Agent 管理 API — 创建 Agent
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/indices/rag/app/create:
    post:
      operationId: createRagAgent
      summary: 创建 Agent
      description: 创建一个新的 RAG Agent。Agent 是知识问答/检索能力的封装实体，包含模型配置、检索策略、安全策略等。创建后 Agent 处于草稿（draft）状态，版本号为 beta，可通过 update 接口修改配置，通过 deploy 接口发布。agent_name 在同租户同场景下唯一。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/CreateRagAgentRequest"
            example:
              agent_name: 客服知识问答助手
              agent_desc: 基于产品文档的智能客服问答 Agent
              agent_scene: chat
              agent_config:
                agent_policy: agentic
                agent_model: qwen3.7-plus
                enable_session_file: "false"
                enable_refusal: "true"
                enable_anti_leak: "false"
                enable_rich_text: "false"
                enable_citation: "true"
                temperature: 0.5
                kb_search_configs:
                  - id: pipeline-xxxxxx
                    weight: 1
                    credibility_level: high
                    dense_similarity_top_k: 10
                    rerank_top_n: 5
                    rerank_min_score: 0.3
                    rerank:
                      model_name: gte-rerank-hybrid
                      rerank_mode: qa
      responses:
        "200":
          description: 操作成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/CreateRagAgentResponse"
              example:
                request_id: a1b2c3d4-e5f6-7890-abcd-ef1234567890
                status_code: 200
                code: Success
                message: ""
                status: SUCCESS
                success: true
                data:
                  agent_id: aid-8f3a1b2c4d5e6f70
                  agent_name: 客服知识问答助手
                  agent_version: beta
                  agent_status: draft
        "400":
          description: 请求参数不合法
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/ErrorResponse"
              example:
                request_id: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
                status_code: 400
                code: Index.InvalidParameter
                message: 请求参数不合法，请检查参数是否完整且类型正确。
                status: FAILED
                success: false
      x-codeSamples:
        - lang: bash
          label: cURL
          source: |-
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/indices/rag/app/create" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "agent_name": "客服知识问答助手",
                "agent_desc": "基于产品文档的智能客服问答 Agent",
                "agent_scene": "chat",
                "agent_config": {
                    "agent_policy": "agentic",
                    "agent_model": "qwen3.7-plus",
                    "enable_session_file": "false",
                    "enable_refusal": "true",
                    "enable_anti_leak": "false",
                    "enable_rich_text": "false",
                    "enable_citation": "true",
                    "temperature": 0.5,
                    "kb_search_configs": [
                        {
                            "id": "pipeline-xxxxxx",
                            "weight": 1,
                            "credibility_level": "high",
                            "dense_similarity_top_k": 10,
                            "rerank_top_n": 5,
                            "rerank_min_score": 0.3,
                            "rerank": {
                                "model_name": "gte-rerank-hybrid",
                                "rerank_mode": "qa"
                            }
                        }
                    ]
                }
            }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/indices/rag/app/create",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={
                    "agent_name": "客服知识问答助手",
                    "agent_desc": "基于产品文档的智能客服问答 Agent",
                    "agent_scene": "chat",
                    "agent_config": {
                        "agent_policy": "agentic",
                        "agent_model": "qwen3.7-plus",
                        "enable_session_file": "false",
                        "enable_refusal": "true",
                        "enable_anti_leak": "false",
                        "enable_rich_text": "false",
                        "enable_citation": "true",
                        "temperature": 0.5,
                        "kb_search_configs": [
                            {
                                "id": "pipeline-xxxxxx",
                                "weight": 1,
                                "credibility_level": "high",
                                "dense_similarity_top_k": 10,
                                "rerank_top_n": 5,
                                "rerank_min_score": 0.3,
                                "rerank": {
                                    "model_name": "gte-rerank-hybrid",
                                    "rerank_mode": "qa"
                                }
                            }
                        ]
                    }
                },
            )
            print(resp.json())
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key，在控制台 [API Key 页面](https://platform.qianwenai.com/home/api-keys) 获取。
  schemas:
    CreateRagAgentRequest:
      type: object
      required:
        - agent_name
        - agent_scene
      properties:
        agent_name:
          type: string
          maxLength: 200
          description: Agent 名称，最长 200 字符，同租户同场景下唯一。
        agent_desc:
          type: string
          maxLength: 1000
          description: Agent 描述，最长 1000 字符。
        agent_scene:
          type: string
          enum:
            - chat
            - search
          description: Agent 场景：`chat`（知识问答）或 `search`（知识检索）。
        agent_config:
          $ref: "#/components/schemas/AgentConfig"
          description: Agent 配置，不传则使用默认配置。
    AgentConfig:
      type: object
      description: Agent 配置对象，不传则使用默认配置。
      properties:
        agent_model:
          type: string
          description: Agent 使用的模型名称，如 `qwen3.7-plus`、`qwen3.6-plus`。
        agent_policy:
          type: string
          description: Agent 策略：`turbo`（极速模式）或 `agentic`（智能体模式）。
          enum:
            - turbo
            - agentic
        enable_anti_leak:
          type: string
          description: 是否开启防泄漏功能，`true` 或 `false`。
          enum:
            - "true"
            - "false"
        enable_citation:
          type: string
          description: 是否开启引用标注，`true` 或 `false`。
          enum:
            - "true"
            - "false"
        enable_kb_router:
          type: string
          description: 是否启用知识库路由（search 场景），`true` 或 `false`。
          enum:
            - "true"
            - "false"
        enable_refusal:
          type: string
          description: 是否开启拒答功能，`true` 或 `false`。
          enum:
            - "true"
            - "false"
        enable_rich_text:
          type: string
          description: 是否开启富文本输出，`true` 或 `false`。
          enum:
            - "true"
            - "false"
        enable_session_file:
          type: string
          description: 是否开启会话文件功能，`true` 或 `false`。
          enum:
            - "true"
            - "false"
        hybrid_rerank:
          $ref: "#/components/schemas/HybridRerank"
          description: 全局混排配置（search 场景）。
        kb_router_model:
          type: string
          description: 路由模型名称，`enable_kb_router` 为 `true` 时必填，须在平台白名单内。
        kb_search_configs:
          type: array
          description: 知识库检索配置列表。
          items:
            $ref: "#/components/schemas/KbSearchConfig"
        max_completion_tokens:
          type: integer
          minimum: 1
          description: 最大生成 token 数，须大于等于 1。
        max_num_llm_calls:
          type: integer
          description: Agent 最大 LLM 调用次数，范围 [1, 30]。
          minimum: 1
          maximum: 30
        rerank_top_n:
          type: integer
          minimum: 1
          maximum: 20
          description: 混排 Top N（search 场景），范围 [1, 20]。
        session_file_max_parse_length:
          type: integer
          minimum: 1
          description: 会话文件最大解析长度，须小于模型的 max_context_length。
        temperature:
          type: number
          description: 模型采样温度，取值范围 [0, 2]。
          minimum: 0
          maximum: 2
        user_system_prompt:
          type: string
          description: 自定义系统提示词（chat 场景），放在 agent_config 顶层，透传不校验，长度/生效由下游运行时决定。注意字段名是 user_system_prompt 而非 system_prompt。
    KbSearchConfig:
      type: object
      description: 知识库检索配置。
      properties:
        credibility_level:
          type: string
          description: 知识库可信度等级：`low`、`medium`、`high`。不传时默认回填 `medium`。
          enum:
            - low
            - medium
            - high
        dense_similarity_top_k:
          type: integer
          description: 稠密检索返回的 Top-K 数量，范围 [1, 100]。
          minimum: 1
          maximum: 100
        id:
          type: string
          description: 关联的知识库 Pipeline ID。
        rerank:
          $ref: "#/components/schemas/RerankConfig"
          description: 重排序配置。
        rerank_min_score:
          type: number
          description: 重排序最低分数阈值，范围 [0, 1]，分数低于此值的切片会被过滤。
          minimum: 0
          maximum: 1
        rerank_top_n:
          type: integer
          description: 重排序后保留的 Top-N 数量，范围 [1, 20]。
          minimum: 1
          maximum: 20
        search_filters:
          type: array
          description: 检索过滤条件，按知识库 schema 校验。
        sparse_similarity_top_k:
          type: integer
          minimum: 0
          maximum: 100
          description: 稀疏检索 Top K，范围 [0, 100]。
        weight:
          type: number
          description: 知识库权重。
    RerankConfig:
      type: object
      description: 重排序配置。
      properties:
        model_name:
          type: string
          description: 重排序模型名称，如 `gte-rerank-hybrid`。
        rerank_instruct:
          type: string
          description: 自定义重排序指令，仅在 `rerank_mode` 为 `custom` 时生效，最长 500 字符。
          maxLength: 500
        rerank_mode:
          type: string
          description: 重排序模式：`qa`（问答匹配）、`similar`（相似度匹配）或 `custom`（自定义指令）。非 `custom` 模式下 `rerank_instruct` 会被自动清空。
          enum:
            - qa
            - similar
            - custom
    CreateRagAgentResponse:
      type: object
      properties:
        request_id:
          type: string
          description: 请求唯一标识，排查问题时请提供此 ID。
        status_code:
          type: integer
          description: HTTP 状态码。
        code:
          type: string
          description: 响应码，成功时为 `Success`。
        message:
          type: string
          description: 提示信息。
        status:
          type: string
          enum:
            - SUCCESS
            - FAILED
          description: 请求状态：`SUCCESS` 或 `FAILED`。
        success:
          type: boolean
          description: 请求是否成功。
        data:
          type: object
          properties:
            agent_id:
              type: string
              description: 创建的 Agent ID。
            agent_name:
              type: string
              description: Agent 名称。
            agent_version:
              type: string
              description: Agent 版本号，新建时为 `beta`。
            agent_status:
              type: string
              description: Agent 状态，新建时为 `draft`。
    ErrorResponse:
      type: object
      properties:
        request_id:
          type: string
          description: 请求唯一标识，排查问题时请提供此 ID。
        status_code:
          type: integer
          description: HTTP 状态码。
        code:
          type: string
          description: 错误码，如 `Index.InvalidParameter`。
        message:
          type: string
          description: 错误描述信息。
        status:
          type: string
          enum:
            - SUCCESS
            - FAILED
          description: 请求状态：`SUCCESS` 或 `FAILED`。
        success:
          type: boolean
          description: 请求是否成功。
    HybridRerank:
      type: object
      description: 全局混排配置（search 场景）。
      properties:
        model_name:
          type: string
          description: 混排模型代码。含 VL 知识库时仅限多模态模型；其他情况支持全部排序模型。
        rerank_mode:
          type: string
          description: 混排模式：`qa`、`similar` 或 `custom`。非 `custom` 模式下 `rerank_instruct` 会被自动清空。
          enum:
            - qa
            - similar
            - custom
        rerank_instruct:
          type: string
          maxLength: 500
          description: 自定义混排指令，仅在 `rerank_mode` 为 `custom` 时生效，最长 500 字符。
````
