> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 删除 File

> 硬删除文件

## OpenAPI

````yaml delete /api/v1/agentstudio/files/{file_id}
openapi: 3.1.0
info:
  title: Managed Agent API — 删除 File
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/files/{file_id}:
    delete:
      operationId: deleteFile
      summary: 删除 File
      description: 硬删除文件元数据与原始内容，不可恢复。已挂载到会话沙箱的内部拷贝不受影响；新会话无法再挂载该 file_id。
      parameters:
        - name: file_id
          in: path
          required: true
          schema:
            type: string
          description: 文件 ID
      responses:
        "200":
          description: 成功
          content:
            application/json:
              schema:
                type: object
                properties:
                  request_id:
                    type: string
                    description: 本次请求的唯一标识
              example:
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
