> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 提交导入任务

> 向已创建的知识库追加导入文档

## OpenAPI

````yaml post /api/v1/indices/rag/index/job/create
openapi: 3.1.0
info:
  title: RAG 知识库管理 API — 提交导入任务
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/indices/rag/index/job/create:
    post:
      operationId: submitIndexAddDocumentsJob
      summary: 提交导入任务
      description: 向已创建的知识库追加导入文档。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/SubmitJobRequest"
            example:
              indexId: your_kb_id
              categoryIds:
                - cate_abc123
      responses:
        "200":
          description: 提交成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/SubmitJobResponse"
              example:
                code: Success
                status_code: 200
                data:
                  updated_at: 1782191904527
                  created_at: 1782191904527
                  ingestionId: xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
                  pipelineId: your_kb_id
                  status: PENDING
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
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/job/create" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "indexId": "your_kb_id",
                "categoryIds": ["cate_abc123"]
              }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/job/create",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={
                    "indexId": "your_kb_id",
                    "categoryIds": ["cate_abc123"],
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
    SubmitJobRequest:
      type: object
      required:
        - indexId
      properties:
        indexId:
          type: string
          description: 知识库 ID。
        sourceType:
          type: string
          description: 数据来源类型（可选）。`DATA_CENTER_CATEGORY` 表示按类目导入（需指定 categoryIds），`DATA_CENTER_FILE` 表示按文件导入（需指定 docIds）。不传此参数时，默认导入整个数据中心的全部文件，请谨慎使用。
          enum:
            - DATA_CENTER_CATEGORY
            - DATA_CENTER_FILE
        categoryIds:
          type: array
          items:
            type: string
          description: 类目 ID 列表。当 sourceType 为 `DATA_CENTER_CATEGORY` 时必填。
        docIds:
          type: array
          items:
            type: string
          description: 文件 ID 列表。当 sourceType 为 `DATA_CENTER_FILE` 时必填。注意参数名为 `docIds`，不是 `documentIds` 或 `fileIds`；传错名称时服务端会忽略该参数并返回 `Index.InvalidParameter`（Required parameter(dataSource.fileIds) missing）。
        chunkMode:
          type: string
          enum:
            - h1
            - h2
            - h3
            - h4
            - h5
            - length
            - page
            - regex
          description: 切片模式，用于对本次导入的文件单独设定分段策略（与知识库创建时的全局配置独立）。`h1`~`h5` 按对应层级的标题切分（`h1` 为一级标题，依此类推，最深支持到 `h5` 五级标题），`length` 按固定长度切分，`page` 按页切分，`regex` 按自定义正则切分。
        chunkSize:
          type: integer
          minimum: 1
          maximum: 6000
          description: 切片大小（字符数），取值范围 1\~6000。chunkMode 为 `length` 时必填；chunkMode 为 `h1`\~`h5` 时若指定则一并考虑（未传入时使用默认值 500）。
        overlapSize:
          type: integer
          minimum: 0
          maximum: 1024
          description: 切片重叠大小（字符数），取值范围 0\~1024。仅 chunkMode 为 `length` 时生效，按标题切分（`h1`\~`h5`）时不生效。
        separator:
          type: string
          description: 切片分隔符，仅 chunkMode 为 `regex` 时生效；当 chunkMode 为 `regex` 时必填，否则返回 `Index.InvalidParameter`（Separator can't be null）。
        enableHeaders:
          type: boolean
          default: false
          description: 是否启用标题提取，默认 false。
    SubmitJobResponse:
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
            pipelineId:
              type: string
              description: 知识库 ID。
            ingestionId:
              type: string
              description: 导入任务 ID。
            status:
              type: string
              description: 任务状态，提交后为 `PENDING`。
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
