> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 上传 File

> 上传文件到业务空间

`filename` 自动从表单部分获取，`mime_type` 由服务端检测。上传后进入安全审核，`available` 状态才可挂载或作为消息内容。

## 上传限制

| **维度**    | **限制**                      |
| --------- | --------------------------- |
| 单文件大小     | 50 MB                       |
| 业务空间文件总容量 | 100 GB                      |
| 保存时效      | 30 天，超期可能被自动清理，需长期保留请定期重新上传 |

## 作用域

普通上传返回的文件无 `scope` 字段（默认业务空间共享）。文件被挂载到会话沙箱时，服务端做内部拷贝并生成新的 `file_id`，该副本元数据带 `scope: {"type": "session", "id": "sesn_..."}`，仅对应会话可见。

## OpenAPI

````yaml post /api/v1/agentstudio/files
openapi: 3.1.0
info:
  title: Managed Agent API — 上传 File
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/files:
    post:
      operationId: uploadFile
      summary: 上传 File
      description: multipart/form-data 上传单个文件，最大 50 MB，上传后进入安全审核。配额、保存时效与作用域详见上传限制
      requestBody:
        required: true
        content:
          multipart/form-data:
            schema:
              type: object
              properties:
                file:
                  type: string
                  format: binary
                  description: 要上传的文件，最大 50 MB。filename 自动从表单部分获取，mime_type 由服务端检测
              required:
                - file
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
                    description: 文件 ID，格式 file_<24位字母数字>（如 file_maznwes8t9rsysg5r5enkvpr）
                  type:
                    type: string
                    description: 固定为 file
                  filename:
                    type: string
                    description: 文件名（自上传时表单部分解析得到）
                  downloadable:
                    type: boolean
                    description: 是否支持下载。当前接口直传与会话沙箱拷贝均为 false
                  mime_type:
                    type: string
                    description: 服务端检测的 MIME 类型
                  size_bytes:
                    type: integer
                    description: 文件大小，单位字节
                  status:
                    type: string
                    enum:
                      - checking
                      - available
                      - rejected
                      - type_rejected
                    description: 安全审核状态：available（通过，可挂载）/ checking（审核中）/ rejected（内容未通过）/ type_rejected（类型不支持）。新上传文件默认 checking
                  created_at:
                    type: string
                    description: 上传时间，ISO 8601
                  requestId:
                    type: string
                    description: 本次请求的唯一标识。Python SDK 中对应属性为 request_id
              example:
                id: file_xxx
                type: file
                filename: sales_2025.csv
                downloadable: false
                mime_type: text/csv
                size_bytes: 524288
                status: checking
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
