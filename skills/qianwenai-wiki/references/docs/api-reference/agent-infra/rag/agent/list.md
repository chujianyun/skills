> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 查询 Agent 列表

> 分页查询当前租户下的 Agent 列表

支持按场景、状态、名称、知识库 ID 过滤。

## OpenAPI

````yaml post /api/v1/indices/rag/app/list
openapi: 3.1.0
info:
  title: RAG Agent 管理 API — 查询 Agent 列表
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/indices/rag/app/list:
    post:
      operationId: listRagAgent
      summary: 查询 Agent 列表
      description: 分页查询指定场景下的 Agent 列表，支持按状态、名称、Agent ID、关联知识库 Pipeline ID 等条件过滤。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/ListRagAgentRequest"
            example:
              agent_scene: chat
              page_number: 1
              page_size: 20
      responses:
        "200":
          description: 操作成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/ListRagAgentResponse"
              example:
                request_id: e5f6a7b8-c9d0-1234-efab-345678901234
                status_code: 200
                code: Success
                message: ""
                status: SUCCESS
                success: true
                data:
                  page_number: 1
                  page_size: 20
                  total_count: 2
                  rows:
                    - agent_id: aid-8f3a1b2c4d5e6f70
                      agent_name: 客服知识问答助手
                      agent_scene: chat
                      agent_status: deployed
                      agent_version: "2"
                      create_time: 2026-07-10T14:30:00
                      modify_time: 2026-07-15T09:15:00
                      pipeline_list:
                        - pipeline_id: pipeline-xxxxxx
                          pipeline_name: 产品文档知识库
                    - agent_id: aid-1a2b3c4d5e6f7a8b
                      agent_name: 技术文档检索助手
                      agent_scene: chat
                      agent_status: draft
                      agent_version: beta
                      create_time: 2026-07-12T10:00:00
                      modify_time: 2026-07-12T10:00:00
                      pipeline_list:
                        - pipeline_id: pipeline-yyyyyy
                          pipeline_name: 技术文档知识库
                        - pipeline_id: pipeline-zzzzzz
                          pipeline_name: FAQ 知识库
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
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/indices/rag/app/list" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "agent_scene": "chat",
                "page_number": 1,
                "page_size": 20
            }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/indices/rag/app/list",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={
                    "agent_scene": "chat",
                    "page_number": 1,
                    "page_size": 20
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
    ListRagAgentRequest:
      type: object
      required:
        - agent_scene
      properties:
        agent_scene:
          type: string
          enum:
            - chat
            - search
          description: Agent 场景：`chat`（知识问答）或 `search`（知识检索）。
        agent_status:
          type: string
          description: 按状态过滤：`draft` / `deployed`（含 `edited`）/ `deleted`。
        agent_name:
          type: string
          description: 按名称模糊搜索。
        agent_id:
          type: string
          description: 精确匹配 Agent ID。
        pipeline_id:
          type: string
          description: 按关联知识库 Pipeline ID 过滤。
        page_number:
          type: integer
          default: 1
          description: 页码，默认 1。
        page_size:
          type: integer
          default: 10
          maximum: 100
          description: 每页条数，默认 10，上限 100。
    AgentListItem:
      type: object
      description: Agent 列表项。
      properties:
        agent_id:
          type: string
          description: Agent ID。
        agent_name:
          type: string
          description: Agent 名称。
        agent_scene:
          type: string
          description: Agent 场景：`chat` 或 `search`。
        agent_status:
          type: string
          description: Agent 状态：`draft`、`deployed`、`edited`、`deleted`。
        agent_version:
          type: string
          description: Agent 当前版本号。
        create_time:
          type: string
          description: 创建时间（ISO 8601 格式）。
        modify_time:
          type: string
          description: 修改时间（ISO 8601 格式）。
        pipeline_list:
          type: array
          description: 关联的知识库列表。
          items:
            type: object
            properties:
              pipeline_id:
                type: string
                description: 知识库 Pipeline ID。
              pipeline_name:
                type: string
                description: 知识库名称。
    ListRagAgentResponse:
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
            page_number:
              type: integer
              description: 当前页码。
            page_size:
              type: integer
              description: 每页条数。
            total_count:
              type: integer
              description: 总记录数。
            rows:
              type: array
              description: Agent 列表。
              items:
                $ref: "#/components/schemas/AgentListItem"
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
````
