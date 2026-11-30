> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 卸载会话资源

> 从会话中卸载指定资源

## OpenAPI

````yaml delete /api/v1/agentstudio/sessions/{session_id}/resources/{resource_id}
openapi: 3.1.0
info:
  title: Managed Agent API — 卸载会话资源
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sessions/{session_id}/resources/{resource_id}:
    delete:
      operationId: deleteSessionResource
      summary: 卸载会话资源
      description: 从会话中卸载指定资源，同时清除其内部副本。此操作不可恢复。
      parameters:
        - name: session_id
          in: path
          required: true
          description: 会话 ID，格式 sesn_<ULID>
          schema:
            type: string
        - name: resource_id
          in: path
          required: true
          description: 资源 ID，格式 sesrsc_<ULID>
          schema:
            type: string
      responses:
        "200":
          description: 成功
          content:
            application/json:
              schema:
                type: object
                properties:
                  id:
                    type: string
                    description: 被卸载的资源 ID
                  type:
                    type: string
                    description: 固定为 session_resource_deleted，标识卸载成功
                  request_id:
                    type: string
                    description: 本次请求的唯一标识
              example:
                id: sesrsc_xxx
                type: session_resource_deleted
                request_id: xxx
        "400":
          description: 请求参数无效
          content:
            application/json:
              example:
                code: InvalidParameter
                status_code: 400
                message: Required parameter missing or invalid.
                request_id: req_xxx
        "401":
          description: 鉴权失败
          content:
            application/json:
              example:
                code: InvalidApiKey
                status_code: 401
                message: Invalid API-key provided.
                request_id: req_xxx
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
