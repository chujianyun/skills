> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 新增类目

> 在当前业务空间下创建新的类目

## OpenAPI

````yaml post /api/v1/connector/dash/addCategory
openapi: 3.1.0
info:
  title: Connector 数据导入 API — 新增类目
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/connector/dash/addCategory:
    post:
      operationId: addCategory
      summary: 新增类目
      description: 在当前业务空间下创建新的类目，用于组织和管理数据文件。
      parameters: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/AddCategoryRequest"
            example:
              categoryName: 产品文档
              categoryType: UNSTRUCTURED
      responses:
        "200":
          description: 创建成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/AddCategoryResponse"
              example:
                code: Success
                message: ""
                messageUnmodified: false
                requestId: xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
                data:
                  categoryId: cate_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_xxxxxx
                  categoryName: _tmp_example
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
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/connector/dash/addCategory" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "categoryName": "产品文档",
                "categoryType": "UNSTRUCTURED"
              }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/connector/dash/addCategory",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={
                    "categoryName": "产品文档",
                    "categoryType": "UNSTRUCTURED",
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
    AddCategoryRequest:
      type: object
      required:
        - categoryName
        - categoryType
      properties:
        categoryName:
          type: string
          description: 类目名称。
          minLength: 1
          maxLength: 20
        categoryType:
          type: string
          description: 类目类型。
          enum:
            - UNSTRUCTURED
        parentCategoryId:
          type: string
          description: 父类目 ID，创建子类目时传入。
        connectorId:
          type: string
          description: 连接器 ID，将类目关联到指定连接器。
    AddCategoryResponse:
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
            categoryId:
              type: string
              description: 新创建的类目 ID。
            categoryName:
              type: string
              description: 类目名称。
        status:
          type: integer
          description: 业务状态码。成功为 `200`，参数错误等失败场景为 `400`。注意失败时 HTTP 状态码仍为 200，需根据本字段与 `code` 判断结果。
````
