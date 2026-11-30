> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 更新画像模板

> 更新画像模板的名称、描述或策略版本

更新画像模板。修改 `plan_version` 后，新写入的记忆遵循新策略版本规则，已写入的记忆不受影响。

## 请求参数

| 参数                  | 类型     | 必填 | 说明                    |
| ------------------- | ------ | -- | --------------------- |
| `profile_schema_id` | string | 是  | 画像模板 ID（路径参数）         |
| `name`              | string | 否  | 更新后的模板名称              |
| `description`       | string | 否  | 更新后的模板描述              |
| `plan_version`      | string | 否  | 更新策略版本，`Pro` 或 `Lite` |

## 代码示例

```bash cURL
curl -X PATCH "https://maas.qianwenaiapi.com/api/v2/apps/memory/profile_schemas/{profile_schema_id}" \
  --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
  --header "Content-Type: application/json" \
  --data '{
    "name": "更新后的画像名称",
    "plan_version": "Lite"
  }'
```

<Tip>
  删除模板使用 [DeleteProfileSchema](/api-reference/agent-infra/memory/profiles/delete-schema)。
</Tip>

## OpenAPI

````yaml patch /profile_schemas/{profile_schema_id}
openapi: 3.1.0
info:
  title: 记忆库 API — 更新画像模板
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com/api/v2/apps/memory
security:
  - BearerAuth: []
paths:
  /profile_schemas/{profile_schema_id}:
    patch:
      operationId: updateProfileSchema
      summary: 更新画像模板
      description: 更新画像模板的名称、描述或策略版本。修改 plan_version 后，新写入的记忆遵循新策略版本规则。
      parameters:
        - name: profile_schema_id
          in: path
          required: true
          schema:
            type: string
          description: 画像模板 ID
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                name:
                  type: string
                  description: 更新后的模板名称
                description:
                  type: string
                  description: 更新后的模板描述
                plan_version:
                  type: string
                  enum:
                    - Pro
                    - Lite
                  description: 更新策略版本
      responses:
        "200":
          description: 成功
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
````
