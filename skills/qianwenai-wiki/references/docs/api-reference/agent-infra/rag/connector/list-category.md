> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 查询类目列表

> 查询当前业务空间下的类目列表，支持按类型、名称过滤

## OpenAPI

````yaml post /api/v1/connector/dash/listCategory
openapi: 3.1.0
info:
  title: Connector 数据导入 API — 查询类目列表
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/connector/dash/listCategory:
    post:
      operationId: listCategory
      summary: 查询类目列表
      description: 查询当前业务空间下的类目列表，支持按类型、名称、父类目和连接器 ID 过滤。
      parameters: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/ListCategoryRequest"
            example:
              type: UNSTRUCTURED
      responses:
        "200":
          description: 查询成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/ListCategoryResponse"
              example:
                code: Success
                message: ""
                messageUnmodified: false
                requestId: xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
                data:
                  hasNext: false
                  maxResult: 20
                  totalCount: 2
                  maxId: 100602
                  categoryList:
                    - categoryId: cate_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_xxxxxx
                      categoryName: cscd
                      type: UNSTRUCTURED
                      isDefault: false
                status: 200
        "400":
          description: 请求参数无效
          content:
            application/json:
              example:
                code: InvalidParameter
                status_code: 400
                message: Required parameter missing or invalid.
                requestId: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
        "401":
          description: 鉴权失败 — API Key 无效或缺失
          content:
            application/json:
              example:
                code: InvalidApiKey
                status_code: 401
                message: Invalid API-key provided.
                requestId: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
      x-codeSamples:
        - lang: bash
          label: cURL
          source: |-
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/connector/dash/listCategory" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "type": "UNSTRUCTURED"
              }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/connector/dash/listCategory",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={"type": "UNSTRUCTURED"},
            )
            print(resp.json())
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key，在控制台 [API Key 页面](https://platform.qianwenai.com/home/api-keys) 获取。
  schemas:
    ListCategoryRequest:
      type: object
      required:
        - type
      properties:
        type:
          type: string
          description: 类目类型。当前仅支持 `UNSTRUCTURED`（非结构化数据类目）。
          enum:
            - UNSTRUCTURED
          example: UNSTRUCTURED
        parentId:
          type: string
          description: 父类目 ID，用于查询子类目。
        categoryName:
          type: string
          description: 类目名称，精确匹配。
        connectorId:
          type: string
          description: 连接器 ID，按连接器过滤类目。
        nextToken:
          type: string
          description: 分页游标，首次查询不传；翻页时传入上一页响应返回的 nextToken 值。
        maxResult:
          type: integer
          default: 20
          description: 每页返回的类目数量，默认 20。注意参数名为 maxResult（单数），传入 maxResults（复数）会被静默忽略。
    ListCategoryResponse:
      type: object
      properties:
        code:
          type: string
          description: 响应码，成功时为 `Success`。
        message:
          type: string
          description: 错误或提示信息，成功时为空字符串。
        requestId:
          type: string
          description: 请求唯一标识，排查问题时请提供此 ID。
        data:
          type: object
          properties:
            categoryList:
              type: array
              description: 类目列表。
              items:
                $ref: "#/components/schemas/CategoryInfo"
            hasNext:
              type: boolean
              description: 是否还有下一页。
            maxResult:
              type: integer
              description: 本次请求的每页条数。
            totalCount:
              type: integer
              description: 符合条件的总条数。
        status:
          type: integer
          description: 业务状态码。成功为 `200`，参数错误等失败场景为 `400`。注意失败时 HTTP 状态码仍为 200，需根据本字段与 `code` 判断结果。
    CategoryInfo:
      type: object
      properties:
        categoryId:
          type: string
          description: 类目 ID。
        categoryName:
          type: string
          description: 类目名称。
        type:
          type: string
          description: 类目类型。
          enum:
            - UNSTRUCTURED
        isDefault:
          type: boolean
          description: 是否为默认类目。
````
