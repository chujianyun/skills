> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 列出画像模板

> 分页查询所有画像模板

分页查询当前用户的所有画像模板。

## 请求参数

| 参数          | 类型     | 必填 | 说明        |
| ----------- | ------ | -- | --------- |
| `page_size` | number | 否  | 每页数量      |
| `page_num`  | number | 否  | 页码，从 1 开始 |

## 代码示例

```bash cURL
curl -X GET "https://maas.qianwenaiapi.com/api/v2/apps/memory/profile_schemas?page_size=10&page_num=1" \
  --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
  --header "Content-Type: application/json"
```

<Tip>
  查看单个模板详情使用 [GetProfileSchema](/api-reference/agent-infra/memory/profiles/get-schema)。
</Tip>

## OpenAPI

````yaml get /profile_schemas
openapi: 3.1.0
info:
  title: 记忆库 API — 列出画像模板
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com/api/v2/apps/memory
security:
  - BearerAuth: []
paths:
  /profile_schemas:
    get:
      operationId: listProfileSchemas
      summary: 列出画像模板
      description: 分页查询当前用户的所有画像模板。
      parameters:
        - name: page_size
          in: query
          required: false
          schema:
            type: integer
          description: 每页数量
        - name: page_num
          in: query
          required: false
          schema:
            type: integer
          description: 页码，从 1 开始
      responses:
        "200":
          description: 成功
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
````
