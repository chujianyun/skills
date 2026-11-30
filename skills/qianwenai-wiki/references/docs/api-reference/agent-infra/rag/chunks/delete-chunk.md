> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 删除切片

> 批量删除切片，单次最多 10 个

<Warning>
  此操作不可逆，删除后切片无法恢复。单次最多删除 10 个切片。
</Warning>

## OpenAPI

````yaml post /api/v1/indices/rag/index/chunk/delete
openapi: 3.1.0
info:
  title: RAG 知识库管理 API — 删除切片
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/indices/rag/index/chunk/delete:
    post:
      operationId: deleteChunk
      summary: 删除切片
      description: 批量删除指定知识库中的切片，单次最多删除 10 个。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/DeleteChunkRequest"
            example:
              pipelineId: your_kb_id
              chunkIds:
                - chunk_abc123
                - chunk_def456
      responses:
        "200":
          description: 删除成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DeleteChunkResponse"
              example:
                code: Success
                status_code: 200
                request_id: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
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
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/chunk/delete" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "pipelineId": "your_index_id",
                "chunkIds": ["chunk_abc123", "chunk_def456"]
              }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/chunk/delete",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={
                    "pipelineId": "your_index_id",
                    "chunkIds": ["chunk_abc123", "chunk_def456"],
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
    DeleteChunkRequest:
      type: object
      required:
        - pipelineId
        - chunkIds
      properties:
        pipelineId:
          type: string
          description: 知识库 ID。
        chunkIds:
          type: array
          items:
            type: string
          maxItems: 10
          description: 要删除的切片 ID 列表，单次最多 10 个。
    DeleteChunkResponse:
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
          description: 操作成功时返回空对象。
          example: {}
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
