> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 查询文档列表

> 查询指定知识库中的文档列表

## OpenAPI

````yaml get /api/v1/indices/rag/index/files
openapi: 3.1.0
info:
  title: RAG 知识库管理 API — 查询文档列表
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/indices/rag/index/files:
    get:
      operationId: listIndexDocuments
      summary: 查询文档列表
      description: 查询指定知识库中的文档列表，支持分页。
      parameters:
        - name: index_id
          in: query
          required: true
          schema:
            type: string
            minLength: 1
          description: 知识库 ID，对应创建知识库时返回的 `pipelineId`。
        - name: page_number
          in: query
          required: false
          schema:
            type: integer
            minimum: 1
            default: 1
          description: 页码，从 1 开始。
        - name: page_size
          in: query
          required: false
          schema:
            type: integer
            minimum: 1
            maximum: 100
            default: 10
          description: 每页返回的文档数量，默认 10，最大 100。
      responses:
        "200":
          description: 查询成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/ListIndexDocumentsResponse"
              example:
                code: Success
                status_code: 200
                data:
                  page_number: 1
                  total_count: 1
                  rows:
                    - code: FINISH
                      connectorId: conn_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_xxxxxx
                      dataSync: false
                      doc_type: md
                      gmt_modified: 1782184640000
                      message: 索引构建成功
                      doc_id: file_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_xxxxxx
                      categoryName: 默认类目
                      tags: []
                      ingestion_id: xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
                      size: 21
                      doc_name: a
                      canDelete: true
                      source_id: cate_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_xxxxxx
                      meta_extract_info: []
                      categoryId: cate_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_xxxxxx
                      status: FINISH
                  page_size: 1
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
            curl -G "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/files" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -d "index_id=your_index_id" \
              -d "page_number=1" \
              -d "page_size=20"
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.get(
                "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/files",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                },
                params={"index_id": "your_index_id", "page_number": 1, "page_size": 20},
            )
            print(resp.json())
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key，在控制台 [API Key 页面](https://platform.qianwenai.com/home/api-keys) 获取。
  schemas:
    ListIndexDocumentsResponse:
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
            page_number:
              type: integer
              description: 当前页码。
            total_count:
              type: integer
              description: 文档总数。
            rows:
              type: array
              description: 文档列表。
              items:
                $ref: "#/components/schemas/DocumentInfo"
        success:
          type: boolean
          description: 请求是否成功。
        message:
          type: string
          description: 提示信息，成功时为 `success`。
        status:
          type: string
          description: 请求状态：`SUCCESS` 或 `FAILED`。
    DocumentInfo:
      type: object
      properties:
        doc_id:
          type: string
          description: 文档唯一标识。
        doc_name:
          type: string
          description: 文档名称。
        doc_type:
          type: string
          description: 文档类型，如 `pdf`、`docx`、`txt`。
        code:
          type: string
          description: 细粒度处理状态码，如 `FINISH`、`PARSE_FAILED`、`PIPELINE_JOB_RETRY_IMPORT_ERROR` 等。
        status:
          type: string
          description: 粗粒度处理状态，如 `FINISH`、`PARSE_FAILED`、`INSERT_ERROR` 等。与 `code` 多数情况下一致，`code` 提供更细的错误归类。
        message:
          type: string
          description: 处理状态描述，失败时为错误原因。
        size:
          type: integer
          description: 文件大小（字节）。
        gmt_modified:
          type: integer
          description: 最后修改时间（毫秒级 Unix 时间戳）。
        dataSync:
          type: boolean
          description: 是否为增量同步数据。
        categoryId:
          type: string
          description: 所属类目 ID。
        categoryName:
          type: string
          description: 所属类目名称。
        connectorId:
          type: string
          description: 所属连接器 ID。
        source_id:
          type: string
          description: 数据源 ID。
        ingestion_id:
          type: string
          description: 导入任务 ID。
        tags:
          type: array
          items:
            type: string
          description: 文档标签列表。
        meta_extract_info:
          type: array
          description: 元数据抽取信息。
        canDelete:
          type: boolean
          description: 是否可删除。
````
