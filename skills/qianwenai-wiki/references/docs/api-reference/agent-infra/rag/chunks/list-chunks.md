> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 查询切片列表

> 分页查询知识库中的切片

## OpenAPI

````yaml post /api/v1/indices/rag/index/chunklist
openapi: 3.1.0
info:
  title: RAG 切片管理 API — 查询切片列表
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/indices/rag/index/chunklist:
    post:
      operationId: listChunks
      summary: 查询切片列表
      description: 分页查询指定知识库中的切片列表。响应中 `data.nodes` 为切片数组，`data.total` 为切片总数。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/ListChunksRequest"
            example:
              indexId: your_index_id
              pageNum: 1
              pageSize: 10
      responses:
        "200":
          description: 查询成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/ListChunksResponse"
              example:
                code: Success
                status_code: 200
                data:
                  total: 106
                  nodes:
                    - score: 0
                      text: 这是切片的文本内容示例...
                      metadata:
                        _id: llm-xxxxxxxxxxxx_your_kb_id_file_xxxxxxxx_0_0
                        doc_id: file_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_xxxxxx
                        doc_name: sample_document
                        title: 产品概述
                        content: 这是切片的文本内容示例...
                        hier_title: 产品概述|功能介绍
                        doc_url: https://oss-example.aliyuncs.com/...
                        file_path: https://oss-example.aliyuncs.com/.../docJson/sample.json
                        image_url: []
                        _chunk_id: 0
                        _block_id: 0
                        pipeline_id: your_kb_id
                        workspace_id: llm-xxxxxxxxxxxx
                        _chunk_status: 0
                        _chunk_status_message: 成功
                        is_displayed_chunk_content: true
                  isDowngrade: false
                success: true
                message: success
                request_id: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
                status: SUCCESS
      x-codeSamples:
        - lang: bash
          label: cURL
          source: |-
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/chunklist" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "indexId": "your_index_id",
                "pageNum": 1,
                "pageSize": 10
              }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/chunklist",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={
                    "indexId": "your_index_id",
                    "pageNum": 1,
                    "pageSize": 10,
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
    ListChunksRequest:
      type: object
      required:
        - indexId
      properties:
        indexId:
          type: string
          description: 知识库 ID，即 [createIndex](/api/search/create-index-v2) 接口返回的 `data.id`。
        pageNum:
          type: integer
          description: 页码，从 1 开始，默认为 1。
        pageSize:
          type: integer
          description: 每页返回的切片数量，默认为 20，最大 100。
        docId:
          type: string
          description: 按文档 ID 过滤，仅返回该文档下的切片。文档 ID 可通过查询文档列表接口获取。
    ListChunksResponse:
      type: object
      properties:
        code:
          type: string
          description: 响应码，成功时为 `Success`。
        status_code:
          type: integer
          description: HTTP 状态码。
        data:
          type: object
          description: 业务数据。
          properties:
            total:
              type: integer
              description: 切片总数。
            nodes:
              type: array
              description: 切片节点列表。
              items:
                type: object
                properties:
                  score:
                    type: number
                    description: 相关性分数（列表查询时通常为 0）。
                  text:
                    type: string
                    description: 切片文本内容。
                  metadata:
                    type: object
                    description: 切片元数据。
                    properties:
                      _id:
                        type: string
                        description: 切片全局唯一标识。
                      doc_id:
                        type: string
                        description: 所属文档 ID。
                      doc_name:
                        type: string
                        description: 所属文档名称。
                      title:
                        type: string
                        description: 切片标题。
                      hier_title:
                        type: string
                        description: 层级标题（按 | 分隔的标题路径）。
                      content:
                        type: string
                        description: 切片内容。
                      doc_url:
                        type: string
                        description: 文档原始访问地址。
                      file_path:
                        type: string
                        description: 切片解析产物的 OSS 路径。
                      image_url:
                        type: array
                        items:
                          type: string
                        description: 切片关联的图片地址。
                      _chunk_id:
                        type: integer
                        description: 文档内切片序号。
                      _block_id:
                        type: integer
                        description: 块序号。
                      pipeline_id:
                        type: string
                        description: 所属知识库 ID。
                      workspace_id:
                        type: string
                        description: 所属业务空间 ID。
                      _chunk_status:
                        type: integer
                        description: 切片处理状态码（0 表示成功）。
                      _chunk_status_message:
                        type: string
                        description: 切片处理状态描述。
                      is_displayed_chunk_content:
                        type: boolean
                        description: 是否参与知识库检索。
                      nid:
                        type: string
                        description: 切片在知识库中的唯一编号。
                      source:
                        type: integer
                        description: 切片来源类型。
            isDowngrade:
              type: boolean
              description: 是否发生检索降级。
        success:
          type: boolean
          description: 请求是否成功。
        message:
          type: string
          description: 响应消息。
        request_id:
          type: string
          description: 请求唯一标识，排查问题时请提供此 ID。
        status:
          type: string
          description: 请求状态，成功时为 `SUCCESS`。
````
