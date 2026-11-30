> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 删除 Agent

> 软删除 Agent，标记状态为 deleted

软删除 Agent（标记状态为 `deleted`），接口幂等：重复删除不会返回错误。

<Note>
  删除 Agent 需要知识库-删除权限。
</Note>

<Warning>
  删除操作不可逆，删除后 Agent 无法恢复，关联的 agent\_id 将无法用于 [knowledge/search](/api-reference/agent-infra/rag/knowledge/search) 和 [knowledge/chat](/api-reference/agent-infra/rag/knowledge/chat) 调用。
</Warning>

## OpenAPI

````yaml post /api/v1/indices/rag/app/delete
openapi: 3.1.0
info:
  title: RAG Agent 管理 API — 删除 Agent
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/indices/rag/app/delete:
    post:
      operationId: deleteRagAgent
      summary: 删除 Agent
      description: 删除指定的 Agent。删除后 Agent 状态变为 deleted，无法再用于问答或检索。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/DeleteRagAgentRequest"
            example:
              agent_id: aid-8f3a1b2c4d5e6f70
      responses:
        "200":
          description: 操作成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DeleteRagAgentResponse"
              example:
                request_id: d4e5f6a7-b8c9-0123-defa-234567890123
                status_code: 200
                code: Success
                message: ""
                status: SUCCESS
                success: true
                data:
                  agent_id: aid-8f3a1b2c4d5e6f70
                  agent_status: deleted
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
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/indices/rag/app/delete" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "agent_id": "aid-8f3a1b2c4d5e6f70"
            }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/indices/rag/app/delete",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={
                    "agent_id": "aid-8f3a1b2c4d5e6f70"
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
    DeleteRagAgentRequest:
      type: object
      required:
        - agent_id
      properties:
        agent_id:
          type: string
          description: Agent ID。
    DeleteRagAgentResponse:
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
        agent_id:
          type: string
          description: Agent ID。
        agent_status:
          type: string
          description: Agent 状态，删除后为 `deleted`。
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
