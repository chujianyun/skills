> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 查询任务状态

> 查询知识库导入任务的执行状态

<Note>
  当知识库没有进行中的导入任务时，该接口可能返回 `SystemError`。建议在提交导入任务后调用。
</Note>

## OpenAPI

````yaml get /api/v1/indices/rag/index_job/status
openapi: 3.1.0
info:
  title: RAG 知识库管理 API — 查询任务状态
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/indices/rag/index_job/status:
    get:
      operationId: getIndexJobStatus
      summary: 查询任务状态
      description: 查询指定导入任务的执行状态和文档处理详情。`index_id` 和 `job_id` 必须同时传入。
      parameters:
        - name: index_id
          in: query
          required: true
          schema:
            type: string
            minLength: 1
          description: 知识库 ID，对应创建知识库时返回的 `pipelineId`。
        - name: job_id
          in: query
          required: true
          schema:
            type: string
            minLength: 1
          description: 导入任务 ID。提交导入任务接口的返回字段 `ingestionId`，也可在文档列表的 `ingestion_id` 字段中找到。`index_id` 和 `job_id` 必须同时传入，仅传 `index_id` 会返回 SystemError。
        - name: page_number
          in: query
          required: false
          schema:
            type: integer
            minimum: 1
            default: 1
          description: 页码，从 1 开始，默认 1。任务含较多文档时可分页查询。
        - name: page_size
          in: query
          required: false
          schema:
            type: integer
            minimum: 1
            default: 10
          description: 每页返回的文档数量，默认 10。
      responses:
        "200":
          description: 查询成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/JobStatusResponse"
              example:
                code: Success
                status_code: 200
                data:
                  id: xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
                  ingestion_status: COMPLETED
                  ingestion_message: COMPLETED
                  total_count: 4
                  rows:
                    - code: FINISH
                      doc_id: file_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_xxxxxx
                      doc_name: sample_document
                      doc_type: pdf
                      size: 191166
                      status: FINISH
                      message: 索引构建成功
                      ingestion_id: xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
                      dataSync: false
                      canDelete: true
                      meta_extract_info: []
                      gmt_modified: 1782209511000
                  page_number: 1
                  page_size: 10
                  started_at: 1782209506000
                  ended_at: 1782209512000
                  created_at: 1782209506000
                  updated_at: 1782209512000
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
            curl -G "https://maas.qianwenaiapi.com/api/v1/indices/rag/index_job/status" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -d "index_id=your_index_id" \
              -d "job_id=your_job_id"
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.get(
                "https://maas.qianwenaiapi.com/api/v1/indices/rag/index_job/status",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                },
                params={
                    "index_id": "your_index_id",
                    "job_id": "your_job_id",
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
    JobStatusResponse:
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
              description: 导入任务 ID。
            ingestion_status:
              type: string
              description: 任务整体状态：`PENDING`（等待中）、`RUNNING`（进行中）、`COMPLETED`（已完成）。
            ingestion_message:
              type: string
              description: 任务状态描述，通常与 `ingestion_status` 一致。
            total_count:
              type: integer
              description: 任务涉及的文档总数。任务进行中时可能为 0。
            rows:
              type: array
              description: 每个文档的处理详情。结构与查询文档列表接口的 `rows` 一致。
              items:
                type: object
                properties:
                  doc_id:
                    type: string
                    description: 文档 ID。
                  doc_name:
                    type: string
                    description: 文档名称。
                  doc_type:
                    type: string
                    description: 文档类型。
                  code:
                    type: string
                    description: 细粒度处理状态码，如 `FINISH`、`PARSE_FAILED`。
                  status:
                    type: string
                    description: 粗粒度处理状态。
                  message:
                    type: string
                    description: 处理状态描述。
                  size:
                    type: integer
                    description: 文件大小（字节）。
                  ingestion_id:
                    type: string
                    description: 所属导入任务 ID。
                  connectorId:
                    type: string
                    description: 关联的连接器 ID，未使用连接器时为空字符串。
                  categoryId:
                    type: string
                    description: 文件所属类目 ID。
                  categoryName:
                    type: string
                    description: 文件所属类目名称。
                  tags:
                    type: string
                    description: 文件标签，多个标签以逗号分隔。
                  dataSync:
                    type: boolean
                    description: 该文件是否参与数据同步。
                  canDelete:
                    type: boolean
                    description: 该文件是否可删除。
                  source_id:
                    type: string
                    description: 文件来源标识。
                  gmt_modified:
                    type: integer
                    description: 最后修改时间，Unix 毫秒时间戳。
                  meta_extract_info:
                    type: array
                    description: 元数据抽取结果。
            page_number:
              type: integer
              description: 当前页码。
            page_size:
              type: integer
              description: 每页数量。
            started_at:
              type: integer
              description: 任务开始时间（毫秒级 Unix 时间戳）。
            ended_at:
              type: integer
              nullable: true
              description: 任务结束时间（毫秒级 Unix 时间戳）。进行中时为 `null`。
            created_at:
              type: integer
              description: 任务创建时间（毫秒级 Unix 时间戳）。
            updated_at:
              type: integer
              description: 任务最后更新时间（毫秒级 Unix 时间戳）。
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
