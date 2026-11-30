> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 查询文件详情

> 查询指定文件的详细信息，包括大小、MD5、标签和时间戳

## OpenAPI

````yaml post /api/v1/connector/dash/describeFile
openapi: 3.1.0
info:
  title: Connector 数据导入 API — 查询文件详情
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/connector/dash/describeFile:
    post:
      operationId: describeFile
      summary: 查询文件详情
      description: 查询指定文件的详细信息，包括文件大小、MD5、标签、创建和更新时间等。
      parameters: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/DescribeFileRequest"
            example:
              fileId: file_abc123
      responses:
        "200":
          description: 查询成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DescribeFileResponse"
              example:
                code: Success
                message: ""
                messageUnmodified: false
                requestId: xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
                data:
                  fileId: file_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_xxxxxx
                  status: PARSE_SUCCESS
                  fileName: a.md
                  fileType: md
                  parser: DOCMIND_DIGITAL
                  sizeBytes: 21
                  uploadTime: 2026-04-01 16:03:45
                  category: cate_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_xxxxxx
                status: 200
        "400":
          description: 请求参数无效
          content:
            application/json:
              example:
                code: InvalidParameter
                status_code: 400
                message: Required parameter missing or invalid.
                requestId: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
        "401":
          description: 鉴权失败 — API Key 无效或缺失
          content:
            application/json:
              example:
                code: InvalidApiKey
                status_code: 401
                message: Invalid API-key provided.
                requestId: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
      x-codeSamples:
        - lang: bash
          label: cURL
          source: |-
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/connector/dash/describeFile" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "fileId": "file_abc123"
              }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/connector/dash/describeFile",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={"fileId": "file_abc123"},
            )
            print(resp.json())
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key，在控制台 [API Key 页面](https://platform.qianwenai.com/home/api-keys) 获取。
  schemas:
    DescribeFileRequest:
      type: object
      required:
        - fileId
      properties:
        fileId:
          type: string
          description: 文件 ID，通过 listFile 获取。
    DescribeFileResponse:
      type: object
      properties:
        code:
          type: string
          description: 响应码，成功时为 `Success`。
        message:
          type: string
          description: 错误或提示信息，成功时为空字符串。
        requestId:
          type: string
          description: 请求唯一标识，排查问题时请提供此 ID。
        data:
          type: object
          properties:
            fileId:
              type: string
              description: 文件 ID。
            fileName:
              type: string
              description: 文件名。
            fileType:
              type: string
              description: 文件类型，如 pdf、md、docx。
            category:
              type: string
              description: 所属类目 ID。
            status:
              type: string
              description: 文件状态。
              enum:
                - INIT
                - PARSING
                - PARSE_SUCCESS
                - FAIL
            sizeBytes:
              type: integer
              description: 文件大小（字节）。
              minimum: 1
            parser:
              type: string
              description: 解析方式，如 DASHSCOPE_DOCMIND。
            uploadTime:
              type: string
              description: 上传时间。
        status:
          type: integer
          description: 业务状态码。成功为 `200`，参数错误等失败场景为 `400`。注意失败时 HTTP 状态码仍为 200，需根据本字段与 `code` 判断结果。
````
