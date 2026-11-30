> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 创建画像模板

> 创建用户画像模板，定义画像字段

创建用户画像模板，定义画像包含的字段及描述。

## 请求参数

| 参数             | 类型     | 必填 | 说明                                |
| -------------- | ------ | -- | --------------------------------- |
| `name`         | string | 是  | 画像模板名称                            |
| `description`  | string | 否  | 模板描述，用于指导智能体调用                    |
| `attributes`   | array  | 是  | 画像字段列表，每项含 `name` 和 `description` |
| `plan_version` | string | 否  | `Pro` 或 `Lite`，不传默认 Pro           |

## 代码示例

<CodeGroup>
  ```bash cURL
  curl -X POST https://maas.qianwenaiapi.com/api/v2/apps/memory/profile_schemas \
    --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
    --header "Content-Type: application/json" \
    --data '{
      "name": "用户基础画像",
      "description": "包含年龄和兴趣的用户信息",
      "attributes": [
        {"name": "年龄", "description": "用户年龄"},
        {"name": "爱好", "description": "用户的兴趣爱好"},
        {"name": "职业", "description": "用户职业"}
      ]
    }'

  # response
  {
    "profile_schema_id": "schema_xxx",
    "request_id": "a1b2c3d4-..."
  }
  ```

  ```python Python
  from agentscope_runtime.tools.modelstudio_memory import (
      CreateProfileSchema, CreateProfileSchemaInput, ProfileAttribute,
  )
  import asyncio

  async def main():
      create_schema = CreateProfileSchema()
      try:
          result = await create_schema.arun(CreateProfileSchemaInput(
              name="用户基础画像",
              description="包含年龄和兴趣的用户信息",
              attributes=[
                  ProfileAttribute(name="年龄", description="用户年龄"),
                  ProfileAttribute(name="爱好", description="用户的兴趣爱好"),
                  ProfileAttribute(name="职业", description="用户职业"),
              ]
          ))
          print(f"Schema ID: {result.profile_schema_id}")
      finally:
          await create_schema.close()

  asyncio.run(main())
  ```
</CodeGroup>

<Tip>
  创建后，使用 [AddMemory](/api-reference/agent-infra/memory/fragments/add-memory) 传入 `profile_schema` 提取画像，再用 [GetUserProfile](/api-reference/agent-infra/memory/profiles/get-user-profile) 获取。
</Tip>

## OpenAPI

````yaml post /profile_schemas
openapi: 3.1.0
info:
  title: 记忆库 API — 创建画像模板
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com/api/v2/apps/memory
security:
  - BearerAuth: []
paths:
  /profile_schemas:
    post:
      operationId: createProfileSchema
      summary: 创建画像模板
      description: 创建用户画像模板，定义画像包含的字段及描述。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                name:
                  type: string
                  description: 画像模板名称
                description:
                  type: string
                  description: 模板描述
                attributes:
                  type: array
                  description: 画像字段列表
                  items:
                    type: object
                    properties:
                      name:
                        type: string
                      description:
                        type: string
                plan_version:
                  type: string
                  enum:
                    - Pro
                    - Lite
                  description: 策略版本，不传默认 Pro
              required:
                - name
                - attributes
      responses:
        "200":
          description: 成功
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
````
