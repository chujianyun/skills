> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 更新切片

> 更新指定切片的内容

<Note>
  切片内容长度需在 10-6000 字符之间。
</Note>

## OpenAPI

````yaml post /api/v1/indices/rag/index/chunk/update
openapi: 3.1.0
info:
  title: RAG 知识库管理 API — 更新切片
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/indices/rag/index/chunk/update:
    post:
      operationId: updateChunk
      summary: 更新切片
      description: 更新指定切片的内容。内容长度需在 10-6000 字符之间。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/UpdateChunkRequest"
            example:
              pipelineId: your_index_id
              chunkId: chunk_abc123
              dataId: data_xyz789
              content: 更新后的切片内容，长度需在 10-6000 字符之间。
              title: 更新后的标题
              isDisplayedChunkContent: true
      responses:
        "200":
          description: 更新成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/UpdateChunkResponse"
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
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/chunk/update" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "pipelineId": "your_index_id",
                "chunkId": "chunk_abc123",
                "dataId": "data_xyz789",
                "content": "更新后的切片内容"
              }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/chunk/update",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={
                    "pipelineId": "your_index_id",
                    "chunkId": "chunk_abc123",
                    "dataId": "data_xyz789",
                    "content": "更新后的切片内容",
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
    UpdateChunkRequest:
      type: object
      required:
        - pipelineId
        - chunkId
        - dataId
        - content
        - isDisplayedChunkContent
      properties:
        pipelineId:
          type: string
          description: 知识库 ID，即 [createIndex](/api/search/create-index-v2) 接口返回的 `data.id`。
        chunkId:
          type: string
          description: 待修改的切片 ID，可通过 [listChunks](/api/chunks/list-chunks) 接口获取，取返回结果中 `node.metadata._id` 字段。
        dataId:
          type: string
          description: 文件 ID，即 [addFile](/api/connector/add-file) 接口返回的 `fileId`，也可通过 [listChunks](/api/chunks/list-chunks) 的 `node.metadata.doc_id` 获取。
        content:
          type: string
          minLength: 10
          maxLength: 6000
          description: 切片内容，长度需在 10-6000 字符之间，且不能超过创建知识库时设定的最大分段长度。
        title:
          type: string
          minLength: 0
          maxLength: 50
          description: 切片标题，长度 0~50 字符。传入空字符串可清空标题；不传此参数则保持原标题不变。
        isDisplayedChunkContent:
          type: boolean
          description: 是否参与知识库检索。`true`：参与检索；`false`：不参与检索。
    UpdateChunkResponse:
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
