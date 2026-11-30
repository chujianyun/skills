> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 列出 File

> 分页列出文件

## OpenAPI

````yaml get /api/v1/agentstudio/files
openapi: 3.1.0
info:
  title: Managed Agent API — 列出 File
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/files:
    get:
      operationId: listFiles
      summary: 列出 File
      description: 分页列出业务空间下的文件，按 created_at 倒序返回。可通过 scope_id 仅列出某会话沙箱内的文件。
      parameters:
        - name: limit
          in: query
          required: false
          schema:
            type: integer
            default: 20
          description: 每页数量，最大 100
        - name: page
          in: query
          required: false
          schema:
            type: string
          description: 首次不传，后续传上一次响应的 next_page
        - name: scope_id
          in: query
          required: false
          schema:
            type: string
          description: 传入会话 ID，仅返回该会话沙箱内的文件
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
                    description: File 对象数组
                    items:
                      type: object
                      properties:
                        id:
                          type: string
                          description: 文件 ID，格式 file_<24 alphanumeric>（小写字母和数字，如 file_r4bznj1bnj73eaqpjljeu5el）
                        type:
                          type: string
                          description: 固定为 file
                        filename:
                          type: string
                          description: 文件名
                        downloadable:
                          type: boolean
                          description: 是否支持下载，当前接口直传与会话沙箱拷贝均为 false
                        mime_type:
                          type: string
                          description: 服务端检测的 MIME 类型
                        size_bytes:
                          type: integer
                          description: 文件大小，单位字节
                        status:
                          type: string
                          enum:
                            - available
                            - checking
                            - rejected
                            - type_rejected
                          description: 安全审核状态：available / checking / rejected / type_rejected
                        created_at:
                          type: string
                          description: 上传时间，ISO 8601
                  next_page:
                    type: string
                    description: 下一页游标，传入下次请求的 page 参数
                  requestId:
                    type: string
                    description: 本次请求的唯一标识
              example:
                data:
                  - id: file_xxx
                    type: file
                    filename: sales_2025.csv
                    downloadable: false
                    mime_type: text/csv
                    size_bytes: 524288
                    status: available
                    created_at: 2026-06-16T14:51:39+08:00
                  - id: file_xxx
                    type: file
                    filename: demo.png
                    downloadable: false
                    mime_type: image/png
                    size_bytes: 102400
                    status: checking
                    created_at: 2026-06-16T14:48:02+08:00
                next_page: xxx
                requestId: xxx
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
