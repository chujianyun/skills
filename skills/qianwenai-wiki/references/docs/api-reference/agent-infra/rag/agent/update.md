> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 更新 Agent

> 更新 Agent 的名称、描述或草稿配置

<Note>
  更新 Agent 需要知识库-修改权限。
</Note>

<Warning>
  `agent_config` 仅允许修改 `beta` 草稿版本；已发布版本仅能修改 `agent_version_desc`。要修改已发布版本的配置，需先调用 update 更新 beta 草稿，再调用 deploy 发布新版本。
</Warning>

<Note>
  `agent_config` 结构与[创建 Agent](/api-reference/agent-infra/rag/agent/create)相同。
</Note>

## OpenAPI

````yaml post /api/v1/indices/rag/app/update
openapi: 3.1.0
info:
  title: RAG Agent 管理 API — 更新 Agent
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/indices/rag/app/update:
    post:
      operationId: updateRagAgent
      summary: 更新 Agent
      description: 更新指定 Agent 的名称、描述、版本描述或配置。仅 beta 版本允许修改 agent_config；传入已发布版本号时只能修改 agent_version_desc。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/UpdateRagAgentRequest"
            example:
              agent_id: aid-8f3a1b2c4d5e6f70
              agent_name: 客服知识问答助手 v2
              agent_config:
                agent_policy: agentic
                agent_model: qwen3.6-plus
                enable_session_file: "false"
                enable_refusal: "true"
                enable_anti_leak: "true"
                enable_rich_text: "false"
                enable_citation: "true"
                temperature: 0.7
                max_num_llm_calls: 10
                kb_search_configs:
                  - id: pipeline-xxxxxx
                    weight: 1
                    dense_similarity_top_k: 15
                    rerank_top_n: 5
                    rerank:
                      model_name: gte-rerank-hybrid
                      rerank_mode: custom
                      rerank_instruct: 根据用户问题的技术领域对文档进行相关性排序
      responses:
        "200":
          description: 操作成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/UpdateRagAgentResponse"
              example:
                request_id: b2c3d4e5-f6a7-8901-bcde-f12345678901
                status_code: 200
                code: Success
                message: ""
                status: SUCCESS
                success: true
                data:
                  agent_id: aid-8f3a1b2c4d5e6f70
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
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/indices/rag/app/update" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "agent_id": "aid-8f3a1b2c4d5e6f70",
                "agent_name": "客服知识问答助手 v2",
                "agent_config": {
                    "agent_policy": "agentic",
                    "agent_model": "qwen3.6-plus",
                    "enable_session_file": "false",
                    "enable_refusal": "true",
                    "enable_anti_leak": "true",
                    "enable_rich_text": "false",
                    "enable_citation": "true",
                    "temperature": 0.7,
                    "max_num_llm_calls": 10,
                    "kb_search_configs": [
                        {
                            "id": "pipeline-xxxxxx",
                            "weight": 1,
                            "dense_similarity_top_k": 15,
                            "rerank_top_n": 5,
                            "rerank": {
                                "model_name": "gte-rerank-hybrid",
                                "rerank_mode": "custom",
                                "rerank_instruct": "根据用户问题的技术领域对文档进行相关性排序"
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
                "https://maas.qianwenaiapi.com/api/v1/indices/rag/app/update",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={
                    "agent_id": "aid-8f3a1b2c4d5e6f70",
                    "agent_name": "客服知识问答助手 v2",
                    "agent_config": {
                        "agent_policy": "agentic",
                        "agent_model": "qwen3.6-plus",
                        "enable_session_file": "false",
                        "enable_refusal": "true",
                        "enable_anti_leak": "true",
                        "enable_rich_text": "false",
                        "enable_citation": "true",
                        "temperature": 0.7,
                        "max_num_llm_calls": 10,
                        "kb_search_configs": [
                            {
                                "id": "pipeline-xxxxxx",
                                "weight": 1,
                                "dense_similarity_top_k": 15,
                                "rerank_top_n": 5,
                                "rerank": {
                                    "model_name": "gte-rerank-hybrid",
                                    "rerank_mode": "custom",
                                    "rerank_instruct": "根据用户问题的技术领域对文档进行相关性排序"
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
    UpdateRagAgentRequest:
      type: object
      required:
        - agent_id
      properties:
        agent_id:
          type: string
          description: Agent ID。
        agent_name:
          type: string
          maxLength: 200
          description: 新的 Agent 名称，最长 200 字符。
        agent_desc:
          type: string
          maxLength: 1000
          description: 新的 Agent 描述，最长 1000 字符。
        agent_version:
          type: string
          description: Agent 版本号，默认 `beta`。传入已发布版本号时只能修改 `agent_version_desc`。
        agent_version_desc:
          type: string
          description: 版本描述。
        agent_config:
          $ref: "#/components/schemas/AgentConfig"
          description: 新的 Agent 配置（仅 beta 版本允许修改），结构同创建接口的 agent_config。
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
    UpdateRagAgentResponse:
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
              description: Agent ID。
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
