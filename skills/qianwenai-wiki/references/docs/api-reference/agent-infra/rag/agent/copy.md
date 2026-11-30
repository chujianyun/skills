> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 复制 Agent

> 复制已有 Agent，生成新的草稿

复制一个已有 Agent，生成新的 Agent（名称自动加 `copy_` 前缀），状态为 `draft`、版本为 `beta`。

<Note>
  复制 Agent 需要知识库-创建权限。
</Note>

## OpenAPI

````yaml post /api/v1/indices/rag/app/copy
openapi: 3.1.0
info:
  title: RAG Agent 管理 API — 复制 Agent
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/indices/rag/app/copy:
    post:
      operationId: copyRagAgent
      summary: 复制 Agent
      description: 复制指定 Agent，创建一个新的草稿 Agent。新 Agent 名称自动添加 `copy_` 前缀，版本号为 beta，状态为 draft，配置继承自源 Agent。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/CopyRagAgentRequest"
            example:
              agent_id: aid-8f3a1b2c4d5e6f70
      responses:
        "200":
          description: 操作成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/CopyRagAgentResponse"
              example:
                request_id: a7b8c9d0-e1f2-3456-abcd-567890123456
                status_code: 200
                code: Success
                message: ""
                status: SUCCESS
                success: true
                data:
                  agent_id: aid-9a0b1c2d3e4f5678
                  agent_name: copy_客服知识问答助手 v2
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
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/indices/rag/app/copy" \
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
                "https://maas.qianwenaiapi.com/api/v1/indices/rag/app/copy",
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
    CopyRagAgentRequest:
      type: object
      required:
        - agent_id
      properties:
        agent_id:
          type: string
          description: 源 Agent ID。
    CopyRagAgentResponse:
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
              description: 新创建的 Agent ID。
            agent_name:
              type: string
              description: 新 Agent 名称，自动添加 `copy_` 前缀。
            agent_version:
              type: string
              description: Agent 版本号，复制后为 `beta`。
            agent_status:
              type: string
              description: Agent 状态，复制后为 `draft`。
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
