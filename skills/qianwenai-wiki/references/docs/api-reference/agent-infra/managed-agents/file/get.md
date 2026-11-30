> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 获取 File

> 获取文件元数据

返回 `filename`、`size_bytes`、`mime_type`、`created_at`、`status` 等元数据，不含内容，常用于确认上传后的安全审核 `status` 是否已转为 `available`。`scope` 字段仅会话沙箱内部拷贝返回。

## 文件状态

`status` 表示安全审核结果，仅 `available` 状态的文件可被挂载到会话或作为消息内容引用。

| **status**      | **说明**          |
| --------------- | --------------- |
| `available`     | 审核通过，可挂载或作为消息内容 |
| `checking`      | 审核中             |
| `rejected`      | 内容未通过审核         |
| `type_rejected` | 文件类型不支持         |

## OpenAPI

````yaml get /api/v1/agentstudio/files/{file_id}
openapi: 3.1.0
info:
  title: Managed Agent API — 查询 File
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/files/{file_id}:
    get:
      operationId: getFile
      summary: 查询 File
      description: 返回文件元数据（不含内容）。status 表示安全审核结果，仅 available 可挂载或作为消息内容；详见文件状态。scope 仅会话沙箱内部拷贝返回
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
                  id:
                    type: string
                    description: 文件 ID，格式如 file_kyu8k8lut4d4x47ii7qf92yk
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
                  scope:
                    type: object
                    description: '仅会话沙箱内部拷贝返回，结构 {"type": "session", "id": "sesn_..."}；普通上传文件不返回该字段'
                    properties:
                      type:
                        type: string
                      id:
                        type: string
                  created_at:
                    type: string
                    description: 上传时间，ISO 8601
                  requestId:
                    type: string
                    description: 本次请求的唯一标识
              example:
                id: file_xxx
                type: file
                filename: sales_2025.csv
                downloadable: false
                mime_type: text/csv
                size_bytes: 524288
                status: available
                created_at: 2026-06-16T14:51:39+08:00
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
