> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 列出会话资源

> 分页列出会话当前已挂载的资源

## OpenAPI

````yaml get /api/v1/agentstudio/sessions/{session_id}/resources
openapi: 3.1.0
info:
  title: Managed Agent API — 列出会话资源
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sessions/{session_id}/resources:
    get:
      operationId: listSessionResources
      summary: 列出会话资源
      description: 分页列出会话当前已挂载的资源。
      parameters:
        - name: session_id
          in: path
          required: true
          description: 会话 ID，格式 sesn_<ULID>
          schema:
            type: string
        - name: limit
          in: query
          required: false
          description: 每页数量，最大 100
          schema:
            type: integer
            default: 20
        - name: page
          in: query
          required: false
          description: 分页游标（opaque token）。首次不传，后续传上一次响应返回的游标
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
                  data:
                    type: array
                    description: 资源对象数组
                    items:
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
                  next_page:
                    type: string
                    description: 下一页游标，原样传入 page 参数续翻；无更多数据时为 null
                  request_id:
                    type: string
                    description: 本次请求的唯一标识
              example:
                data:
                  - id: sesrsc_xxx
                    type: file
                    file_id: file_xxx
                    mount_path: /mnt/session/uploads/data.csv
                    created_at: 2026-05-28T08:23:11.456000Z
                    updated_at: 2026-05-28T08:23:11.456000Z
                  - id: sesrsc_yyy
                    type: file
                    file_id: file_yyy
                    mount_path: /mnt/session/uploads/late.csv
                    created_at: 2026-05-28T08:25:00.000000Z
                    updated_at: 2026-05-28T08:25:00.000000Z
                next_page: page_xxxxxxxxxxxxx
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
