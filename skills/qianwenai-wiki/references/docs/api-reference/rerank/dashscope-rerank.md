> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# DashScope 重排序

> DashScope 重排序 API

使用 qwen3-rerank 模型根据语义相关性对文档进行重排序。采用嵌套请求结构，通过 `input` 和 `parameters` 组织请求参数。

<Note>
  开始之前：[获取 API Key](/api-reference/preparation/api-key)、[将其设置为环境变量](/api-reference/preparation/export-api-key-env)，如果使用 SDK，还需[安装 DashScope SDK](/api-reference/preparation/install-sdk)。
</Note>

## 接入点

- HTTP：`POST https://maas.qianwenaiapi.com/api/v1/services/rerank/text-rerank/text-rerank`
- SDK `base_http_api_url`：`https://maas.qianwenaiapi.com/api/v1`

## 模型概览

| 模型           | 最大文档数 | 单文档最大 Token 数 | 请求最大 Token 数 | 支持语言     | 适用场景       |
| ------------ | ----- | ------------- | ------------ | -------- | ---------- |
| qwen3-rerank | 500   | 4,000         | 120,000      | 100+ 种语言 | 文本语义搜索、RAG |

关于模型计费，请参见[模型市场](https://www.qianwenai.com/models)。

**参数说明**：

- **单文档最大 Token 数**：单条查询或文档允许的最大 Token 数量。单条查询或文档的输入超过该限制时，API 会返回 HTTP 400 错误，不会截断输入内容。
- **最大文档数**：单次请求允许的最大文档数量。
- **请求最大 Token 数**：计算公式为 `查询 Token 数 x 文档数量 + 所有文档 Token 总数`，不得超过此限制。

## OpenAPI

````yaml post /services/rerank/text-rerank/text-rerank
openapi: 3.1.0
info:
  title: 千问AI平台 Reranking API
  description: 对召回文档按语义相关度重新排序，提升 RAG 和检索系统的搜索精准度。
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com/compatible-api/v1
    description: 千问AI平台 API 端点
security:
  - BearerAuth: []
paths:
  /services/rerank/text-rerank/text-rerank:
    post:
      operationId: createDashScopeRerank
      summary: DashScope
      description: 使用 qwen3.7-text-rerank、qwen3-vl-rerank 或 gte-rerank-v2 对文档按语义相关度重新排序。采用嵌套请求结构，查询和文档封装在 `input` 对象中，配置参数封装在 `parameters` 对象中。
      servers:
        - url: https://maas.qianwenaiapi.com/api/v1
          description: 千问AI平台 API 端点
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/DashScopeRerankRequest"
      responses:
        "200":
          description: 重排序结果
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DashScopeRerankResponse"
        "400":
          description: 请求参数无效
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/ErrorResponse"
        "401":
          description: 鉴权失败 — API Key 无效或缺失
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/ErrorResponse"
        "429":
          description: 请求频率超出限制
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/ErrorResponse"
      x-codeSamples:
        - lang: bash
          label: qwen3.7-text-rerank
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/rerank/text-rerank/text-rerank' \
              --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
              --header 'Content-Type: application/json' \
              --data '{
              "model": "qwen3.7-text-rerank",
              "input": {
                "query": "什么是文本排序模型",
                "documents": [
                  "文本排序模型广泛用于搜索引擎和推荐系统中，它们根据文本相关性对候选文本进行排序",
                  "量子计算是计算科学的一个前沿领域",
                  "预训练语言模型的发展给文本排序模型带来了新的进展"
                ]
              },
              "parameters": {
                "top_n": 2,
                "instruct": "Given a web search query, retrieve relevant passages that answer the query."
              }
            }'
        - lang: bash
          label: qwen3-vl-rerank (text)
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/rerank/text-rerank/text-rerank' \
              --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
              --header 'Content-Type: application/json' \
              --data '{
              "model": "qwen3-vl-rerank",
              "input": {
                "query": {"text": "What is a rerank model?"},
                "documents": [
                  {"text": "Rerank models are widely used in search engines and recommendation systems."},
                  {"image": "https://img.alicdn.com/imgextra/i3/O1CN01rdstgY1uiZWt8gqSL_!!6000000006071-0-tps-1970-356.jpg"},
                  {"video": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250107/lbcemt/new+video.mp4"}
                ]
              },
              "parameters": {
                "return_documents": true,
                "top_n": 2,
                "fps": 1.0
              }
            }'
        - lang: bash
          label: qwen3-vl-rerank (image)
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/rerank/text-rerank/text-rerank' \
              --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
              --header 'Content-Type: application/json' \
              --data '{
              "model": "qwen3-vl-rerank",
              "input": {
                "query": {"image": "https://img.alicdn.com/imgextra/i3/O1CN01rdstgY1uiZWt8gqSL_!!6000000006071-0-tps-1970-356.jpg"},
                "documents": [
                  {"text": "Rerank models are widely used in search engines and recommendation systems."},
                  {"image": "https://img.alicdn.com/imgextra/i3/O1CN01rdstgY1uiZWt8gqSL_!!6000000006071-0-tps-1970-356.jpg"},
                  {"video": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250107/lbcemt/new+video.mp4"}
                ]
              },
              "parameters": {
                "return_documents": true,
                "top_n": 2,
                "fps": 1.0
              }
            }'
        - lang: bash
          label: gte-rerank-v2
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/rerank/text-rerank/text-rerank' \
              --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
              --header 'Content-Type: application/json' \
              --data '{
              "model": "gte-rerank-v2",
              "input": {
                "query": "What is a rerank model?",
                "documents": [
                  "Rerank models are widely used in search engines and recommendation systems.",
                  "Quantum computing is a cutting-edge field of computer science.",
                  "The development of pre-trained language models has brought new advancements to rerank models."
                ]
              },
              "parameters": {
                "return_documents": true,
                "top_n": 2
              }
            }'
        - lang: python
          label: qwen3-vl-rerank
          source: |-
            import os
            import json
            import dashscope

            client = dashscope.Client(
              api_key=os.getenv("DASHSCOPE_API_KEY"),
              base_url="https://maas.qianwenaiapi.com/api/v1",
            )

            def vl_rerank():
              resp = client.rerank.create(
                model="qwen3-vl-rerank",
                query={"image": "https://img.alicdn.com/imgextra/i3/O1CN01rdstgY1uiZWt8gqSL_!!6000000006071-0-tps-1970-356.jpg"},
                documents=[
                  {"text": "Rerank models are widely used in search engines."},
                  {"image": "https://img.alicdn.com/imgextra/i3/O1CN01rdstgY1uiZWt8gqSL_!!6000000006071-0-tps-1970-356.jpg"},
                  {"video": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250107/lbcemt/new+video.mp4"}
                ],
                top_n=2,
                return_documents=True
              )
              print(json.dumps(resp.model_dump(), ensure_ascii=False, indent=2))

            if __name__ == '__main__':
              vl_rerank()
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: 千问AI平台 API Key。详见[获取 API Key](/api-reference/preparation/api-key)。
  schemas:
    TextRerankRequest:
      type: object
      required:
        - model
        - query
        - documents
      properties:
        model:
          type: string
          enum:
            - qwen3-rerank
            - qwen3.7-text-rerank
          description: 模型名称。此接口支持 `qwen3-rerank` 和 `qwen3.7-text-rerank`。`gte-rerank-v2` 和 `qwen3-vl-rerank` 不支持此接口，调用时返回 `model_not_supported` 错误，请使用 DashScope 接口（`/api/v1/services/rerank/text-rerank/text-rerank`）。
          example: qwen3-rerank
        query:
          type: string
          description: 查询文本。最大 4,000 个 token。
          example: What is a reranking model
        documents:
          type: array
          items:
            type: string
          description: 待排序的文档列表，字符串数组。最多 500 篇文档。
          example:
            - Reranking models are widely used in search engines and recommendation systems to sort candidates by relevance
            - Quantum computing is a frontier field of computer science
            - The development of pre-trained language models has brought new advances to reranking
        top_n:
          type: integer
          minimum: 1
          description: 仅返回得分最高的前 N 个结果。默认返回全部文档。
          example: 2
        instruct:
          type: string
          description: 自定义排序任务指令，建议使用英文。默认行为为问答检索：`"Given a web search query, retrieve relevant passages that answer the query."`
          example: Given a web search query, retrieve relevant passages that answer the query.
    DashScopeRerankRequest:
      type: object
      required:
        - model
        - input
      properties:
        model:
          type: string
          enum:
            - qwen3.7-text-rerank
            - qwen3-rerank
            - qwen3-vl-rerank
            - gte-rerank-v2
          description: 模型名称。可选值：`qwen3.7-text-rerank`、`qwen3-rerank`、`qwen3-vl-rerank`、`gte-rerank-v2`（将于 2026-05-30 下线，推荐使用 qwen3-rerank）。
          example: qwen3-vl-rerank
        input:
          type: object
          required:
            - query
            - documents
          description: 输入数据，包含查询和待排序文档。
          properties:
            query:
              oneOf:
                - type: string
                  title: 文本字符串
                - type: object
                  title: 多模态查询
                  description: qwen3-vl-rerank支持的对象格式。具体输入要求请参见父字段说明。
                  properties:
                    text:
                      type: string
                      description: 文本内容。
                    image:
                      type: string
                      description: 图片的公网URL。
              description: '查询内容。最大 4,000 个 token。字符串格式或对象格式（`qwen3-vl-rerank` 支持 `{"text": "..."}` 或 `{"image": "URL"}`）。'
              example: What is a reranking model
            documents:
              type: array
              items:
                oneOf:
                  - type: string
                    title: 文本字符串
                  - type: object
                    title: 多模态文档
                    description: qwen3-vl-rerank支持的对象格式。具体输入要求请参见父字段说明。
                    properties:
                      text:
                        type: string
                        description: 文本内容。
                      image:
                        type: string
                        description: 图片的公网URL。
                      video:
                        type: string
                        description: 视频的公网URL；帧采样比例由parameters.fps控制。
              description: 待排序的文档列表。`gte-rerank-v2` 使用字符串数组；`qwen3-vl-rerank` 使用对象数组，支持 `text`、`image`、`video` 三种模态。最多 100 篇文档（`qwen3-vl-rerank`）或 500 篇文档（`gte-rerank-v2`）。
        parameters:
          type: object
          description: 重排序请求的配置参数，需封装在此 `parameters` 对象中。
          properties:
            top_n:
              type: integer
              minimum: 1
              description: 仅返回得分最高的前 N 个结果。默认返回全部文档。
              example: 2
            return_documents:
              type: boolean
              default: false
              description: 是否在结果中返回原始文档内容。默认值：`false`。支持的模型：`gte-rerank-v2`、`qwen3-vl-rerank`、`qwen3-rerank`。
              example: true
            instruct:
              type: string
              description: 自定义排序任务指令，建议使用英文。仅 `qwen3.7-text-rerank` 和 `qwen3-vl-rerank` 支持。默认行为为问答检索：`"Given a web search query, retrieve relevant passages that answer the query."`
              example: Given a web search query, retrieve relevant passages that answer the query.
            fps:
              type: number
              format: float
              description: 仅 `qwen3-vl-rerank` 模型支持此参数。控制每秒从视频中抽取的帧数，值越小，抽取的帧数越少。取值范围为 (0, 5]，默认值为 1.0。
              default: 1
              example: 1
    TextRerankResponse:
      type: object
      properties:
        id:
          type: string
          description: 请求的唯一标识符。
        object:
          type: string
          description: 对象类型。固定值为 `list`。
          example: list
        model:
          type: string
          description: 本次重排序使用的模型。
          example: qwen3-rerank
        results:
          type: array
          description: 排序结果，按 `relevance_score` 从高到低排列。
          items:
            $ref: "#/components/schemas/RerankResult"
        usage:
          type: object
          description: Token 用量统计。
          properties:
            total_tokens:
              type: integer
              description: 本次请求消耗的 token 总数。
    DashScopeRerankResponse:
      type: object
      properties:
        output:
          type: object
          description: 输出包装对象，包含排序结果。
          properties:
            results:
              type: array
              description: 排序结果，按 `relevance_score` 从高到低排列。
              items:
                $ref: "#/components/schemas/RerankResult"
        usage:
          type: object
          description: Token 用量统计。
          properties:
            prompt_tokens:
              type: integer
              description: 仅 `qwen3.7-text-rerank` 返回。表示本次请求输入内容的 Token 总数。
            total_tokens:
              type: integer
              description: 本次请求消耗的 Token 总数，用于计量计费和审计。
        request_id:
          type: string
          description: 请求的唯一标识符。
          example: 85ba5752-1900-47d2-8896-23f99b13f6e1
    RerankResult:
      type: object
      properties:
        document:
          type: object
          description: 原始文档内容。仅当 `return_documents` 为 `true` 时返回。
          properties:
            text:
              type: string
              description: 文档的文本内容。
        index:
          type: integer
          description: 该文档在输入 `documents` 列表中的原始位置索引。
          example: 0
        relevance_score:
          type: number
          format: double
          description: 相关度评分，范围 0.0 到 1.0，分值越高表示相关性越强。该分值为本次请求的相对分数，不可跨请求比较。
          example: 0.9334521178273196
    ErrorResponse:
      type: object
      properties:
        error:
          type: object
          properties:
            message:
              type: string
              description: 错误信息。
            type:
              type: string
              description: 错误类型。
            code:
              type: string
              description: 错误码。
            param:
              type: string
              nullable: true
              description: 导致错误的参数名。
````
