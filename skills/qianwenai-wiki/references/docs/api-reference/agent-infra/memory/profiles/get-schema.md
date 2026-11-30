> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 获取画像模板

> 获取指定画像模板的详情

包含字段定义和配置信息。

## 请求参数

| 参数                  | 类型     | 必填 | 说明            |
| ------------------- | ------ | -- | ------------- |
| `profile_schema_id` | string | 是  | 画像模板 ID（路径参数） |

## 代码示例

```bash cURL
curl -X GET "https://maas.qianwenaiapi.com/api/v2/apps/memory/profile_schemas/{profile_schema_id}" \
  --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
  --header "Content-Type: application/json"
```

<Tip>
  更新模板使用 [UpdateProfileSchema](/api-reference/agent-infra/memory/profiles/update-schema)。
</Tip>

## OpenAPI

````yaml get /profile_schemas/{profile_schema_id}
openapi: 3.1.0
info:
  title: 记忆库 API — 获取画像模板
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com/api/v2/apps/memory
security:
  - BearerAuth: []
paths:
  /profile_schemas/{profile_schema_id}:
    get:
      operationId: getProfileSchema
      summary: 获取画像模板
      description: 获取指定画像模板的详情。
      parameters:
        - name: profile_schema_id
          in: path
          required: true
          schema:
            type: string
          description: 画像模板 ID
      responses:
        "200":
          description: 成功
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
````
