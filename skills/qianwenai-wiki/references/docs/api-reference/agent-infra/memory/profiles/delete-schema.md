> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 删除画像模板

> 删除指定的画像模板

删除后不可恢复。

<Warning>
  删除操作不可逆，已提取的画像数据将一并清除。
</Warning>

## 请求参数

| 参数                  | 类型     | 必填 | 说明            |
| ------------------- | ------ | -- | ------------- |
| `profile_schema_id` | string | 是  | 画像模板 ID（路径参数） |

## 代码示例

```bash cURL
curl -X DELETE "https://maas.qianwenaiapi.com/api/v2/apps/memory/profile_schemas/{profile_schema_id}" \
  --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
  --header "Content-Type: application/json"
```

<Tip>
  获取用户画像使用 [GetUserProfile](/api-reference/agent-infra/memory/profiles/get-user-profile)。
</Tip>

## OpenAPI

````yaml delete /profile_schemas/{profile_schema_id}
openapi: 3.1.0
info:
  title: 记忆库 API — 删除画像模板
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com/api/v2/apps/memory
security:
  - BearerAuth: []
paths:
  /profile_schemas/{profile_schema_id}:
    delete:
      operationId: deleteProfileSchema
      summary: 删除画像模板
      description: 删除指定的画像模板。删除后不可恢复。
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
