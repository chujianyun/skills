> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 发布 Agent

> 将 beta 草稿发布为新版本

版本号自增，状态变为 `deployed`。

<Note>
  发布 Agent 需要知识库-修改权限。
</Note>

<Note>
  支持并发发布安全（底层通过 DB 唯一索引 + 冲突重试作为容错机制）。
</Note>

## OpenAPI

````yaml post /api/v1/indices/rag/app/deploy
openapi: 3.1.0
info:
  title: RAG Agent 管理 API — 发布 Agent
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/indices/rag/app/deploy:
    post:
      operationId: deployRagAgent
      summary: 发布 Agent
      description: 将指定 Agent 的 beta 版本发布为正式版本。发布后 Agent 状态变为 deployed，版本号递增为数字（如 1、2 等）。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/DeployRagAgentRequest"
            example:
              agent_id: aid-8f3a1b2c4d5e6f70
              agent_version_desc: 新增防泄漏功能，优化检索参数
      responses:
        "200":
          description: 操作成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DeployRagAgentResponse"
              example:
                request_id: c3d4e5f6-a7b8-9012-cdef-123456789012
                status_code: 200
                code: Success
                message: ""
                status: SUCCESS
                success: true
                data:
                  agent_id: aid-8f3a1b2c4d5e6f70
                  agent_version: "2"
                  agent_status: deployed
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
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/indices/rag/app/deploy" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "agent_id": "aid-8f3a1b2c4d5e6f70",
                "agent_version_desc": "新增防泄漏功能，优化检索参数"
            }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/indices/rag/app/deploy",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={
                    "agent_id": "aid-8f3a1b2c4d5e6f70",
                    "agent_version_desc": "新增防泄漏功能，优化检索参数"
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
    DeployRagAgentRequest:
      type: object
      required:
        - agent_id
      properties:
        agent_id:
          type: string
          description: Agent ID。
        agent_version_desc:
          type: string
          description: 本次发布的版本描述。
    DeployRagAgentResponse:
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
        agent_version:
          type: string
          description: 发布后的版本号，如 `1`、`2`。
        agent_status:
          type: string
          description: Agent 状态，发布后为 `deployed`。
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
