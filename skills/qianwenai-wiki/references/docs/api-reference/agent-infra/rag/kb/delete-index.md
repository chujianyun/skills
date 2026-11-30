> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 删除知识库

> 永久删除指定的知识库及其所有文档和切片

<Warning>
  此操作不可逆。删除后，该知识库下的所有文档、切片和索引数据将被一并移除，且无法恢复。请在调用前确认目标知识库已无业务依赖。
</Warning>

## OpenAPI

````yaml post /api/v1/indices/rag/index/delete
openapi: 3.1.0
info:
  title: RAG 知识库管理 API — 删除知识库
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/indices/rag/index/delete:
    post:
      operationId: deleteIndex
      summary: 删除知识库
      description: 永久删除指定的知识库。删除后，该知识库下的所有文档、切片和索引数据将被一并移除，且无法恢复。请在调用前确认操作。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/DeleteIndexRequest"
            example:
              index_id: your_index_id
      responses:
        "200":
          description: 删除成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DeleteIndexResponse"
              example:
                code: Success
                status_code: 200
                success: true
                message: success
                request_id: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
                status: SUCCESS
      x-codeSamples:
        - lang: bash
          label: cURL
          source: |
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/delete" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{"index_id": "your_index_id"}'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/delete",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={"index_id": "your_index_id"},
            )
            print(resp.json())
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key，在控制台 [API Key 页面](https://platform.qianwenai.com/home/api-keys) 获取。
  schemas:
    DeleteIndexResponse:
      type: object
      properties:
        code:
          type: string
          description: 响应码，成功时为 `Success`。
        status_code:
          type: integer
          description: HTTP 状态码。
        success:
          type: boolean
          description: 操作是否成功。
        message:
          type: string
          description: 响应消息，成功时为 `success`。
        request_id:
          type: string
          description: 请求唯一标识，排查问题时请提供此 ID。
        status:
          type: string
          description: 请求状态，成功时为 `SUCCESS`。
    DeleteIndexRequest:
      type: object
      required:
        - index_id
      properties:
        index_id:
          type: string
          description: 要删除的知识库 ID，即 `create_v2` 接口返回的 `data.pipelineId`。
````
