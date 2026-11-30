> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 下载 File

> 下载文件内容

<Note>
  该接口直接返回文件的原始二进制流。使用 curl 调用时请加 `-o` 指定保存路径，否则二进制内容会直接打印到终端。
</Note>

### 请求示例

```bash
curl -X GET "$AGENTSTUDIO_URL/files/file_xxx/content" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
  -o output.md
```

## OpenAPI

````yaml get /api/v1/agentstudio/files/{file_id}/content
openapi: 3.1.0
info:
  title: Managed Agent API — 下载 File
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/files/{file_id}/content:
    get:
      operationId: downloadFile
      summary: 下载 File
      description: |-
        下载文件内容，直接返回文件的原始二进制流（不返回 JSON，也不返回预签名 URL）。响应带 Content-Type（随文件实际类型返回）与 Content-Length 头。

        仅 downloadable 为 true 的文件可下载；当前接口直传与会话沙箱拷贝的文件 downloadable 均为 false，调用会返回 400。
      parameters:
        - name: file_id
          in: path
          required: true
          schema:
            type: string
          description: 文件 ID
      responses:
        "200":
          description: 成功，返回文件原始二进制流
          content:
            application/octet-stream:
              schema:
                type: string
                format: binary
        "400":
          description: 文件不可下载（downloadable 为 false）
          content:
            application/json:
              example:
                code: invalid_request_error
                status_code: 400
                message: File '...' is not downloadable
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
        "404":
          description: 文件不存在
          content:
            application/json:
              example:
                code: not_found_error
                status_code: 404
                message: File not found.
                request_id: req_xxx
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
