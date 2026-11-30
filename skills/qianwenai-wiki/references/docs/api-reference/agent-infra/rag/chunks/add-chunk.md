> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 新增切片

> 向指定知识库添加切片内容

<Note>
  支持文档搜索类（document）、数据查询类（table）、图片问答类（image）知识库；不支持音视频搜索类（multimedia）。数据查询和图片问答类知识库仅支持表格连接器（Excel）数据源。本接口具有幂等性，频繁调用会被限流，频率请勿超过 10 次/秒。
</Note>

## field 结构

切片内容以键值对传入，结构因知识库类型而异。

**文档搜索类（document）** 使用固定 key：

| key          | 类型     | 必填 | 说明             |
| ------------ | ------ | -- | -------------- |
| `content`    | String | 是  | 切片正文，最大 6000   |
| `title`      | String | 否  | 切片标题，最大 50     |
| `image_urls` | Array  | 否  | 切片图片链接，最多 10 张 |

**数据查询类（table）、图片问答类（image）** key 不固定，由知识库的数据源表格决定——key 为 Excel 列标题，value 为对应列的值；参与检索或回复的表头为必填。

各类型取值要求：

| 类型         | 要求                     |
| ---------- | ---------------------- |
| String     | 最大 6000                |
| 时间         | 13 位时间戳（毫秒）            |
| Long       | 整数，最大 2147483647       |
| Double     | 支持小数                   |
| image\_url | 最多 5 张，多张用英文逗号拼接为一个字符串 |

## OpenAPI

````yaml post /api/v1/indices/rag/index/chunk/create
openapi: 3.1.0
info:
  title: RAG 知识库管理 API — 新增切片
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/indices/rag/index/chunk/create:
    post:
      operationId: addChunk
      summary: 新增切片
      description: 向指定知识库添加切片内容。支持文档搜索类（document）、数据查询类（table）、图片问答类（image）知识库；不支持音视频搜索类（multimedia）。数据查询和图片问答类知识库仅支持表格连接器（Excel）数据源。本接口具有幂等性，频繁调用会被限流，频率请勿超过 10 次/秒。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/AddChunkRequest"
            example:
              pipelineId: exg5ghdkag
              dataId: file_2aaa9c62d6b243b5be26636fc65c279f_12326038
              field:
                content: 千问AI平台知识库支持多种文档格式的解析，包括 PDF、Word、PPT 等。
                title: 文档解析与切片
                image_urls:
                  - https://example.com/images/chunk-flow.png
                  - https://example.com/images/parsing-result.png
            examples:
              document:
                summary: 文档搜索类知识库
                description: 使用固定 key：content（必填）、title（选填）、image_urls（选填）
                value:
                  pipelineId: exg5ghdkag
                  dataId: file_2aaa9c62d6b243b5be26636fc65c279f_12326038
                  field:
                    content: 千问AI平台知识库支持多种文档格式的解析，包括 PDF、Word、PPT 等。
                    title: 文档解析与切片
                    image_urls:
                      - https://example.com/images/chunk-flow.png
              table:
                summary: 数据查询类知识库（Excel）
                description: key 由 Excel 列标题决定，参与检索或回复的表头为必填
                value:
                  pipelineId: exg5ghdkag
                  dataId: file_xxx
                  field:
                    Product Name: Wireless Bluetooth Headphones
                    Publish Time: 1752624000000
                    Stock Quantity: 1580
                    Unit Price: 299.99
                    image_url: https://example.com/images/headphones-front.jpg,https://example.com/images/headphones-side.jpg
      responses:
        "200":
          description: 新增成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/AddChunkResponse"
              example:
                code: Success
                status_code: 200
                success: true
                message: success
                request_id: 56b54481-d259-9ff9-93c1-712897e5d8eb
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
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/chunk/create" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "pipelineId": "your_index_id",
                "dataId": "file_xxx",
                "field": {
                  "content": "千问AI平台知识库支持多种文档格式的解析。",
                  "title": "文档解析与切片",
                  "image_urls": ["https://example.com/images/chunk-flow.png"]
                }
              }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/chunk/create",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={
                    "pipelineId": "your_index_id",
                    "dataId": "file_xxx",
                    "field": {
                        "content": "千问AI平台知识库支持多种文档格式的解析。",
                        "title": "文档解析与切片",
                        "image_urls": ["https://example.com/images/chunk-flow.png"],
                    },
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
    AddChunkRequest:
      type: object
      required:
        - pipelineId
        - field
      properties:
        pipelineId:
          type: string
          description: 知识库 ID，即 [createIndex](/api/search/create-index-v2) 接口返回的 `data.id`。
        dataId:
          type: string
          description: 文件 ID，即 [addFile](/api/connector/add-file) 接口返回的 `fileId`。文档搜索类知识库用于指定切片所属文档。
        field:
          type: object
          description: 切片内容信息（键值对），结构因知识库类型而异，详见 field 结构
          additionalProperties: true
          properties:
            content:
              type: string
              maxLength: 6000
              description: 切片正文内容（文档搜索类知识库必填），最大长度 6000。
            title:
              type: string
              maxLength: 50
              description: 切片标题（文档搜索类知识库选填），最大长度 50。
            image_urls:
              type: array
              maxItems: 10
              items:
                type: string
              description: 切片包含的图片链接（文档搜索类知识库选填），最多 10 张。
    AddChunkResponse:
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
          description: 接口调用是否成功。
        message:
          type: string
          description: 响应消息，成功时为 `success`。
        request_id:
          type: string
          description: 请求唯一标识，排查问题时请提供此 ID。
        status:
          type: string
          description: 接口返回的状态，成功时为 `SUCCESS`。
````
