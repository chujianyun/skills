> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 查询文件详情列表

> 查询文档的详细信息，包括切片数量和解析状态

<Note>
  该接口使用 camelCase 参数命名（如 `pageNumber`、`pageSize`），与其他使用 snake\_case 的接口不同。
</Note>

## OpenAPI

````yaml post /api/v1/indices/rag/list/index/file/details
openapi: 3.1.0
info:
  title: RAG 知识库管理 API — 查询文件详情列表
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/indices/rag/list/index/file/details:
    post:
      operationId: listIndexFileDetails
      summary: 查询文件详情列表
      description: 查询指定知识库中文档的详细信息，包括切片数量和解析状态。注意该接口使用 camelCase 参数命名。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/ListFileDetailsRequest"
            example:
              indexId: your_index_id
              pageNumber: 1
              pageSize: 10
      responses:
        "200":
          description: 查询成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/ListFileDetailsResponse"
              example:
                code: Success
                status_code: 200
                data:
                  page_number: 1
                  total_count: 1
                  rows:
                    - chunkSize: 600
                      connectorId: conn_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_xxxxxx
                      overlapSize: 100
                      doc_type: md
                      gmt_modified: 1782184640000
                      doc_id: file_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_xxxxxx
                      categoryName: 默认类目
                      separator: |2-
                         |,|，|。|？|！|
                        |\?|\!
                      tags: []
                      ingestion_id: xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
                      size: 21
                      doc_name: a
                      chunkMode: auto
                      canDelete: true
                      source_id: cate_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_xxxxxx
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
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/indices/rag/list/index/file/details" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "indexId": "your_index_id",
                "pageNumber": 1,
                "pageSize": 10
              }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/indices/rag/list/index/file/details",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={"indexId": "your_index_id", "pageNumber": 1, "pageSize": 10},
            )
            print(resp.json())
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key，在控制台 [API Key 页面](https://platform.qianwenai.com/home/api-keys) 获取。
  schemas:
    ListFileDetailsRequest:
      type: object
      required:
        - indexId
      properties:
        indexId:
          type: string
          description: 知识库 ID。
        pageNumber:
          type: integer
          minimum: 1
          default: 1
          description: 页码，从 1 开始。注意使用 camelCase 命名。
        pageSize:
          type: integer
          minimum: 1
          maximum: 10
          default: 10
          description: 每页返回的文档数量，默认 10，最大 10。
    ListFileDetailsResponse:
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
            page_size:
              type: integer
              description: 当前每页条数（与请求一致）。
            total_count:
              type: integer
              description: 文档总数。
            rows:
              type: array
              description: 文件详情列表。
              items:
                $ref: "#/components/schemas/FileDetailInfo"
        success:
          type: boolean
          description: 请求是否成功。
        message:
          type: string
          description: 提示信息，成功时为 `success`。
        status:
          type: string
          description: 请求状态：`SUCCESS` 或 `FAILED`。
    FileDetailInfo:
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
          description: 文档类型，如 pdf、docx、txt。
        status:
          type: string
          description: 文档处理状态：INIT（初始化）、PARSING（解析中）、PARSE_SUCCESS（解析成功）、FAIL（失败）。
        size:
          type: integer
          description: 文档大小（字节）。
        gmt_modified:
          type: integer
          description: 最后修改时间（毫秒级 Unix 时间戳）。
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
        canDelete:
          type: boolean
          description: 是否可删除。
        chunkSize:
          type: integer
          description: 切片大小。
        overlapSize:
          type: integer
          description: 切片重叠大小。
        separator:
          type: string
          description: 切片分隔符。
        chunkMode:
          type: string
          description: 切片模式。
        dataSync:
          type: boolean
          description: 该文件是否参与数据同步。
        meta_extract_info:
          type: array
          description: 元数据抽取结果。
````
