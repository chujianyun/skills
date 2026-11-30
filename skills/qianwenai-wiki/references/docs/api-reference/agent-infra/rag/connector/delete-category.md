> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 删除类目

> 删除指定的类目

<Warning>
  此操作不可逆。删除类目后，该类目下的文件将变为未归类状态，且无法恢复原有的类目关联关系。请在调用前确认目标类目已无业务依赖。
</Warning>

## OpenAPI

````yaml post /api/v1/connector/dash/deleteCategory
openapi: 3.1.0
info:
  title: Connector 数据导入 API — 删除类目
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/connector/dash/deleteCategory:
    post:
      operationId: deleteCategory
      summary: 删除类目
      description: 删除指定的类目。删除后该类目下的文件将变为未归类状态。
      parameters: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/DeleteCategoryRequest"
            example:
              categoryId: cate_abc123
      responses:
        "200":
          description: 删除成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DeleteCategoryResponse"
              example:
                code: Success
                message: ""
                messageUnmodified: false
                requestId: xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
                data:
                  categoryId: cate_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_xxxxxx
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
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/connector/dash/deleteCategory" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "categoryId": "cate_abc123"
              }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/connector/dash/deleteCategory",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={"categoryId": "cate_abc123"},
            )
            print(resp.json())
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key，在控制台 [API Key 页面](https://platform.qianwenai.com/home/api-keys) 获取。
  schemas:
    DeleteCategoryRequest:
      type: object
      required:
        - categoryId
      properties:
        categoryId:
          type: string
          description: 要删除的类目 ID，通过 listCategory 获取。
    DeleteCategoryResponse:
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
          description: 删除操作无返回数据。
          properties:
            categoryId:
              type: string
              description: 已删除的类目 ID。
        status:
          type: integer
          description: 业务状态码。成功为 `200`，参数错误等失败场景为 `400`。注意失败时 HTTP 状态码仍为 200，需根据本字段与 `code` 判断结果。
````
