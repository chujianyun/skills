> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 更新知识库

> 修改指定知识库的描述信息

<Warning>
  参数名为 `id`，不是 `index_id` 或 `indexId`。请注意与其他接口的命名差异。
</Warning>

## OpenAPI

````yaml post /api/v1/indices/rag/index/update
openapi: 3.1.0
info:
  title: RAG 知识库管理 API — 更新知识库
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/indices/rag/index/update:
    post:
      operationId: updateIndex
      summary: 更新知识库
      description: 修改指定知识库的名称、描述、重排序最低分数等基本信息。DenseSimilarityTopK、SparseSimilarityTopK、PipelineCommercialType 等字段为 POP 专有，REST 接口不支持，请勿传入。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/UpdateIndexRequest"
            example:
              id: your_kb_id
              name: 企业帮助文档库
              description: 更新后的知识库描述
              rerankMinScore: 0.01
      responses:
        "200":
          description: 更新成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/UpdateIndexResponse"
              example:
                code: Success
                status_code: 200
                data:
                  updated_at: 1782191157000
                  created_at: 1782180218000
                  id: your_kb_id
                success: true
                message: success
                request_id: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
                status: SUCCESS
      x-codeSamples:
        - lang: bash
          label: cURL
          source: |-
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/update" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "id": "your_index_id",
                "name": "企业帮助文档库",
                "description": "更新后的知识库描述",
                "rerankMinScore": 0.01
              }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/update",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={
                    "id": "your_index_id",
                    "name": "企业帮助文档库",
                    "description": "更新后的知识库描述",
                    "rerankMinScore": 0.01,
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
    UpdateIndexRequest:
      type: object
      required:
        - id
      properties:
        id:
          type: string
          description: 知识库 ID。注意参数名为 `id`，不是 `index_id` 或 `indexId`。
        name:
          type: string
          minLength: 1
          maxLength: 20
          description: 知识库名称。长度 1~20 字符，支持 Unicode letter 分类字符（含英文、中文、数字等），可含半角冒号(:)、下划线(_)、半角句号(.)或短划线(-)。
        description:
          type: string
          description: 知识库描述信息。
        rerankMinScore:
          type: number
          minimum: 0
          maximum: 1
          description: 重排序最低分数阈值，取值范围 [0, 1]。分数低于该值的切片会被过滤。
    UpdateIndexResponse:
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
            id:
              type: string
              description: 知识库 ID。
            updated_at:
              type: integer
              description: 更新时间（毫秒级 Unix 时间戳）。
            created_at:
              type: integer
              description: 创建时间（毫秒级 Unix 时间戳）。
        success:
          type: boolean
          description: 请求是否成功。
        message:
          type: string
          description: 提示信息，成功时为 `success`。
        status:
          type: string
          description: 请求状态：`SUCCESS` 或 `FAILED`。
````
