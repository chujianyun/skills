> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 批量更新文件标签

> 批量更新多个文件的标签，支持覆盖和追加两种模式

<Note>
  `updateMode` 的两种模式：`OVERWRITE` 会替换文件的全部现有标签；`APPEND` 在现有标签基础上追加。
</Note>

## OpenAPI

````yaml post /api/v1/connector/dash/batchUpdateFileTag
openapi: 3.1.0
info:
  title: Connector 数据导入 API — 批量更新文件标签
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/connector/dash/batchUpdateFileTag:
    post:
      operationId: batchUpdateFileTag
      summary: 批量更新文件标签
      description: 批量更新多个文件的标签，支持覆盖和追加两种模式。
      parameters: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/BatchUpdateFileTagRequest"
            example:
              fileInfos:
                - fileId: file_abc123
                  tags:
                    - 产品
                    - V2
                - fileId: file_def456
                  tags:
                    - FAQ
              updateMode: OVERWRITE
      responses:
        "200":
          description: 更新成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/BatchUpdateFileTagResponse"
              example:
                code: Success
                status_code: 200
                data: {}
                requestId: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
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
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/connector/dash/batchUpdateFileTag" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "fileInfos": [
                  {"fileId": "file_abc123", "tags": ["产品", "V2"]},
                  {"fileId": "file_def456", "tags": ["FAQ"]}
                ],
                "updateMode": "OVERWRITE"
              }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/connector/dash/batchUpdateFileTag",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={
                    "fileInfos": [
                        {"fileId": "file_abc123", "tags": ["产品", "V2"]},
                        {"fileId": "file_def456", "tags": ["FAQ"]},
                    ],
                    "updateMode": "OVERWRITE",
                },
            )
            print(resp.json())
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key，在控制台 [API Key 页面](https://platform.qianwenai.com/home/api-keys) 获取。
  schemas:
    BatchUpdateFileTagRequest:
      type: object
      required:
        - fileInfos
      properties:
        fileInfos:
          type: array
          description: 文件标签信息列表。
          minItems: 1
          maxItems: 20
          items:
            type: object
            required:
              - fileId
              - tags
            properties:
              fileId:
                type: string
                description: 文件 ID，通过 listFile 获取。
              tags:
                type: array
                items:
                  type: string
                  maxLength: 32
                minItems: 1
                maxItems: 100
                description: 文件关联的标签列表。最多传入 100 个标签，所有标签字符长度总和不超过 700，单个标签最多 32 个字符。
        updateMode:
          type: string
          description: 更新模式：`OVERWRITE`（覆盖现有标签）、`APPEND`（追加标签）。
          enum:
            - OVERWRITE
            - APPEND
    BatchUpdateFileTagResponse:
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
          description: 逐个文件的更新结果。
          properties:
            results:
              type: array
              description: 文件更新结果列表。
              items:
                type: object
                properties:
                  fileId:
                    type: string
                    description: 文件 ID。
                  success:
                    type: boolean
                    description: 该文件标签是否更新成功。
        status:
          type: integer
          description: 业务状态码。成功为 `200`，参数错误等失败场景为 `400`。注意失败时 HTTP 状态码仍为 200，需根据本字段与 `code` 判断结果。
````
