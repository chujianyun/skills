> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 查询会话资源

> 查询单个已挂载资源的详情

## OpenAPI

````yaml get /api/v1/agentstudio/sessions/{session_id}/resources/{resource_id}
openapi: 3.1.0
info:
  title: Managed Agent API — 查询会话资源详情
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sessions/{session_id}/resources/{resource_id}:
    get:
      operationId: getSessionResource
      summary: 查询会话资源详情
      description: 查询会话中单个已挂载资源的详情。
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
                    description: 资源 ID，格式 sesrsc_<ULID>
                  type:
                    type: string
                    description: 资源类型，固定为 file
                  file_id:
                    type: string
                    description: 内部副本的文件 ID
                  mount_path:
                    type: string
                    description: 加上 /mnt/session/uploads/ 前缀后的完整挂载路径
                  created_at:
                    type: string
                    description: 创建时间，ISO 8601
                  updated_at:
                    type: string
                    description: 最近更新时间，ISO 8601
                  request_id:
                    type: string
                    description: 本次请求的唯一标识
              example:
                id: sesrsc_xxx
                type: file
                file_id: file_xxx
                mount_path: /mnt/session/uploads/data.csv
                created_at: 2026-05-28T08:23:11Z
                updated_at: 2026-05-28T08:23:11Z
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
