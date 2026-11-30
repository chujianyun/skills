> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 查询文件列表

> 查询当前业务空间下的文件列表，支持按类目、文件名和文件 ID 过滤

<Note>
  通过 `fileIds` 参数批量查询时，单次最多传入 20 个文件 ID。
</Note>

## OpenAPI

````yaml post /api/v1/connector/dash/listFile
openapi: 3.1.0
info:
  title: Connector 数据导入 API — 查询文件列表
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/connector/dash/listFile:
    post:
      operationId: listFile
      summary: 查询文件列表
      description: 查询当前业务空间下的文件列表，支持按类目、文件名和文件 ID 过滤。
      parameters: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/ListFileRequest"
            example:
              categoryId: cate_abc123
      responses:
        "200":
          description: 查询成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/ListFileResponse"
              example:
                code: Success
                message: ""
                messageUnmodified: false
                requestId: xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
                data:
                  hasNext: false
                  maxResult: 20
                  totalCount: 1
                  maxId: 338031
                  fileList:
                    - fileId: file_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_xxxxxx
                      status: PARSE_SUCCESS
                      fileName: a.md
                      fileType: md
                      parser: DASHSCOPE_DOCMIND
                      sizeBytes: 21
                      uploadTime: 2026-04-01 16:03:45
                      category: cate_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_xxxxxx
                      autoId: 338031
                      parseErrorMessage: ""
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
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/connector/dash/listFile" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "categoryId": "cate_abc123"
              }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/connector/dash/listFile",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={"categoryId": "cate_abc123"},
            )
            print(resp.json())
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key，在控制台 [API Key 页面](https://platform.qianwenai.com/home/api-keys) 获取。
  schemas:
    ListFileRequest:
      type: object
      required:
        - categoryId
      properties:
        categoryId:
          type: string
          description: 类目 ID，通过 listCategory 获取。
        fileName:
          type: string
          description: 文件名（不含后缀），按精确匹配过滤。传入时需去掉扩展名，如文件 `a.md` 应传 `a`。
        fileIds:
          type: array
          items:
            type: string
          maxItems: 20
          description: 文件 ID 列表，最多 20 个，用于批量查询指定文件。
        nextToken:
          type: string
          description: 分页游标，首次查询不传；翻页时传入上一页响应返回的 nextToken 值。
        maxResult:
          type: integer
          default: 20
          description: 每页返回的文件数量，默认 20。注意参数名为 maxResult（单数），传入 maxResults（复数）会被静默忽略。
    ListFileResponse:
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
            fileList:
              type: array
              description: 文件列表。
              items:
                $ref: "#/components/schemas/FileInfo"
            hasNext:
              type: boolean
              description: 是否还有下一页。
            maxResult:
              type: integer
              description: 本次请求的每页条数。
            totalCount:
              type: integer
              description: 符合条件的总条数。
            nextToken:
              type: string
              description: 下一页游标。将该值作为下次请求的 `nextToken` 即可翻页。
        status:
          type: integer
          description: 业务状态码。成功为 `200`，参数错误等失败场景为 `400`。注意失败时 HTTP 状态码仍为 200，需根据本字段与 `code` 判断结果。
    FileInfo:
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
          description: 文件状态，如 PARSE_SUCCESS、PARSING、FAIL。
        sizeBytes:
          type: integer
          description: 文件大小（字节）。
        parser:
          type: string
          description: 解析方式，如 DASHSCOPE_DOCMIND、DOCUMENT_PARSE_LLM。
        uploadTime:
          type: string
          description: 上传时间。
        parseErrorMessage:
          type: string
          description: 解析失败时的错误信息，成功时为空。
        autoId:
          type: integer
          description: 自增 ID。
````
