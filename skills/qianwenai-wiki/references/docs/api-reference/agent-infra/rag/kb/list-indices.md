> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 查询知识库列表

> 分页查询当前业务空间下的所有知识库

<Note>
  调用前请确保已获取 API Key，详见[鉴权说明](/api-reference/agent-infra/rag/authentication)。
</Note>

## OpenAPI

````yaml get /api/v1/indices/rag/index/list
openapi: 3.1.0
info:
  title: RAG 知识库管理 API — 查询知识库列表
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/indices/rag/index/list:
    get:
      operationId: listIndices
      summary: 查询知识库列表
      description: 分页查询当前业务空间下的所有知识库，返回知识库基本信息、嵌入模型和重排序模型配置。分页与过滤参数通过 query string 传递。
      parameters:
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
          description: 每页返回的知识库数量。
        - name: pipeline_name
          in: query
          required: false
          schema:
            type: string
            minLength: 1
            maxLength: 20
          description: 按知识库名称模糊过滤，返回名称包含该值的知识库；不传时返回业务空间下所有知识库。长度 1~20 字符，支持 Unicode letter 分类字符（含英文、中文、数字等），可含半角冒号(:)、下划线(_)、半角句号(.)或短划线(-)。
      responses:
        "200":
          description: 查询成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/ListIndicesResponse"
              example:
                code: Success
                status_code: 200
                data:
                  page_number: 1
                  total_count: 1
                  rows:
                    - id: your_kb_id
                      name: my-knowledge-base
                      description: 示例知识库
                      dataType: unstructured
                      structureType: unstructured
                      knowledgeType: null
                      embeddingModelName: text-embedding-v4
                      embeddingDimension: null
                      multimodalEmbeddingModelName: null
                      rerankModelName: qwen3-rerank
                      rerankMinScore: 0.2
                      rerankTopN: null
                      rerankMode: null
                      rerankInstruct: null
                      chunkSize: 600
                      overlapSize: 100
                      separator: null
                      chunkMode: null
                      sourceType: DATA_CENTER_CATEGORY
                      docIds:
                        - cate_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_xxxxxx
                        - cate_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_xxxxxx
                      columns: null
                      enableRewrite: true
                      connectorId: null
                      sparseSimilarityTopK: null
                      denseSimilarityTopK: null
                  page_size: 20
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
            curl -G "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/list" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -d "page_number=1" \
              -d "page_size=20"
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.get(
                "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/list",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                },
                params={"page_number": 1, "page_size": 20},
            )
            print(resp.json())
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key，在控制台 [API Key 页面](https://platform.qianwenai.com/home/api-keys) 获取。
  schemas:
    ListIndicesResponse:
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
              description: 知识库总数。
            rows:
              type: array
              description: 知识库列表。
              items:
                $ref: "#/components/schemas/IndexInfo"
            page_size:
              type: integer
              description: 当前每页条数（与请求一致）。
        success:
          type: boolean
          description: 请求是否成功。
        message:
          type: string
          description: 提示信息，成功时为 `success`。
        status:
          type: string
          description: 请求状态：`SUCCESS` 或 `FAILED`。
    IndexInfo:
      type: object
      properties:
        id:
          type: string
          description: 知识库唯一标识。
        name:
          type: string
          description: 知识库名称。
        description:
          type: string
          description: 知识库描述信息。
        dataType:
          type: string
          description: 数据类型，如 `unstructured`。
        structureType:
          type: string
          description: 结构类型：`unstructured`（非结构化）或 `structured`（结构化）。
        knowledgeType:
          type: string
          description: 知识库类型。
        embeddingModelName:
          type: string
          description: 向量嵌入模型，如 `text-embedding-v4`。
        embeddingDimension:
          type: integer
          description: 向量维度。
        multimodalEmbeddingModelName:
          type: string
          description: 多模态嵌入模型名称（图片/音视频知识库）。
        chunkSize:
          type: integer
          description: 切片大小（字符数）。
        overlapSize:
          type: integer
          description: 切片重叠大小（字符数）。
        separator:
          type: string
          description: 切片分隔符。
        chunkMode:
          type: string
          description: 切片模式。
        rerankModelName:
          type: string
          description: 重排序模型，如 `qwen3-rerank`。为空表示未启用。
        rerankMinScore:
          type: number
          description: 重排序最低分数阈值。
        rerankTopN:
          type: integer
          description: 重排序返回数量。
        rerankMode:
          type: string
          description: 重排序模式。
        rerankInstruct:
          type: string
          description: 自定义重排序指令。
        sourceType:
          type: string
          description: 数据源类型，如 `DATA_CENTER_CATEGORY`。
        docIds:
          type: array
          items:
            type: string
          description: 关联的类目/文档 ID 列表。
        columns:
          type: array
          description: 列信息，结构化知识库时返回。
          items:
            type: object
            properties:
              IsSearch:
                type: boolean
                description: 是否参与知识库检索。为 `true` 时表示允许知识库在此列数据中进行搜索。
        structuredIndexConfig:
          type: object
          description: 数据查询或图片问答类知识库的索引配置信息。
        connectorId:
          type: string
          description: 关联的连接器 ID。
        enableRewrite:
          type: boolean
          description: 是否启用查询改写。
        sparseSimilarityTopK:
          type: integer
          description: 稀疏检索 TopK。
        denseSimilarityTopK:
          type: integer
          description: 稠密检索 TopK。
        knowledgeScene:
          type: string
          description: 知识库场景。
        workspaceId:
          type: string
          description: 所属业务空间 ID。
        enableHeaders:
          type: boolean
          description: 切片是否保留标题层级信息。
        enableVisualText:
          type: boolean
          description: 是否开启视觉文本解析。
        chunkOverlap:
          type: integer
          description: 切片重叠长度。
        categoryIds:
          type: array
          description: 关联的类目 ID 列表。
        tableIds:
          type: array
          description: 结构化知识库关联的表 ID 列表。
        dataSource:
          type: object
          description: 数据源配置。
        sinkType:
          type: string
          description: 向量存储类型，默认 `DEFAULT`。
        sinkInstanceId:
          type: string
          description: 自建向量存储实例 ID，使用默认存储时为空。
        sinkRegion:
          type: string
          description: 向量存储所在地域。
        metaExtractColumns:
          type: array
          description: 元数据抽取列配置。
        pipelineTag:
          type: string
          description: 知识库标签。
        createIndexType:
          type: string
          description: 知识库创建方式。
        dataSync:
          type: boolean
          description: 是否开启数据同步。
        datasourceCode:
          type: string
          description: 数据源编码，结构化知识库使用。
        table:
          type: string
          description: 关联的数据表名，结构化知识库使用。
        database:
          type: string
          description: 关联的数据库名，结构化知识库使用。
        channelType:
          type: string
          description: 渠道类型。
````
