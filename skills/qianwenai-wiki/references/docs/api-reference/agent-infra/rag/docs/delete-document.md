> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 删除文档

> 从知识库中删除文档及其所有关联切片

<Warning>
  此操作不可逆。此接口使用 snake\_case 参数名 `index_id`、`doc_ids`，与其他接口的 camelCase（`indexId`）不同。传 `IndexId` 或 `indexId` 都会返回 `Index.InvalidParameter`。

  参数缺失时服务端返回的 `Required parameter(IndexId) missing or invalid`，其中 `IndexId` 是服务端内部字段名，**不是**请求参数名，请仍按 `index_id` 传参。
</Warning>

## OpenAPI

````yaml post /api/v1/indices/rag/index/delete_file
openapi: 3.1.0
info:
  title: RAG 知识库管理 API — 删除文档
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/indices/rag/index/delete_file:
    post:
      operationId: deleteIndexDocument
      summary: 删除文档
      description: 从指定知识库中删除文档及其所有关联切片。此操作不可逆。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/DeleteDocumentRequest"
            example:
              index_id: your_index_id
              doc_ids:
                - file_xxx
      responses:
        "200":
          description: 删除成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DeleteDocumentResponse"
              example:
                code: Success
                status_code: 200
                data:
                  deleted: []
                success: true
                message: success
                request_id: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
                status: SUCCESS
        "400":
          description: 请求参数无效
          content:
            application/json:
              example:
                code: Index.InvalidParameter
                status_code: 400
                message: Required parameter missing or invalid.
                request_id: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
        "401":
          description: 鉴权失败 — API Key 无效或缺失
          content:
            application/json:
              example:
                code: InvalidApiKey
                status_code: 401
                message: Invalid API-key provided.
                request_id: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
      x-codeSamples:
        - lang: bash
          label: cURL
          source: |-
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/delete_file" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "index_id": "your_index_id",
                "doc_ids": ["file_xxx"]
              }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/delete_file",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={"index_id": "your_index_id", "doc_ids": ["file_xxx"]},
            )
            print(resp.json())
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key，在控制台 [API Key 页面](https://platform.qianwenai.com/home/api-keys) 获取。
  schemas:
    DeleteDocumentRequest:
      type: object
      required:
        - index_id
        - doc_ids
      properties:
        index_id:
          type: string
          description: 知识库 ID。
        doc_ids:
          type: array
          items:
            type: string
          description: 要删除的文档 ID 列表。
    DeleteDocumentResponse:
      type: object
      properties:
        code:
          type: string
          description: 响应码，成功时为 `Success`。
        status_code:
          type: integer
          description: HTTP 状态码。
        request_id:
          type: string
          description: 请求唯一标识，排查问题时请提供此 ID。
        data:
          type: object
          properties:
            deleted:
              type: array
              items:
                type: string
              description: 已删除的文档 ID 列表。
        success:
          type: boolean
          description: 操作是否成功。
        message:
          type: string
          description: 响应消息，成功时为 `success`。
        status:
          type: string
          description: 请求状态：`SUCCESS` 或 `FAILED`。
````
