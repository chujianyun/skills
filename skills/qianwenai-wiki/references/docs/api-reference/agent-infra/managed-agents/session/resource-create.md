> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 运行时挂载资源

> 在会话运行期间动态挂载文件

## OpenAPI

````yaml post /api/v1/agentstudio/sessions/{session_id}/resources
openapi: 3.1.0
info:
  title: Managed Agent API — 运行时挂载资源
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sessions/{session_id}/resources:
    post:
      operationId: createSessionResource
      summary: 运行时挂载资源
      description: 在会话运行期间动态挂载一个文件。服务端会将文件复制一份内部副本，并把挂载路径加上 /mnt/session/uploads/ 前缀。此操作不产生会话事件。
      parameters:
        - name: session_id
          in: path
          required: true
          description: 会话 ID，格式 sesn_<ULID>
          schema:
            type: string
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required:
                - type
                - file_id
                - mount_path
              properties:
                type:
                  type: string
                  enum:
                    - file
                  description: 资源类型，固定为 file
                file_id:
                  type: string
                  description: 已上传的文件 ID
                mount_path:
                  type: string
                  description: 挂载路径，以 /uploads 开头
            example:
              type: file
              file_id: file_xxx
              mount_path: /uploads/workspace/late.csv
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
                    description: 内部副本的文件 ID，与请求中的 file_id 不同
                  mount_path:
                    type: string
                    description: 会话内的完整挂载路径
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
                mount_path: /mnt/session/uploads/workspace/late.csv
                created_at: 2026-05-28T08:25:00Z
                updated_at: 2026-05-28T08:25:00Z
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
