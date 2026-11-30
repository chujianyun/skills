> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 获取用户画像

> 获取指定用户的画像属性

需在调用 AddMemory 添加对话后等待约 3 秒，待画像提取完成。

<Note>
  若返回的属性值均为空，请确认调用 [AddMemory](/api-reference/agent-infra/memory/fragments/add-memory) 时已传入相同的 `profile_schema`。未传该参数时不会触发画像提取。
</Note>

## 请求参数

| 参数                  | 类型     | 必填 | 说明            |
| ------------------- | ------ | -- | ------------- |
| `profile_schema_id` | string | 是  | 画像模板 ID（路径参数） |
| `user_id`           | string | 是  | 记忆实体 ID       |

## 返回结果

| 字段                           | 类型     | 说明     |
| ---------------------------- | ------ | ------ |
| `request_id`                 | string | 请求 ID  |
| `profile.attributes`         | array  | 画像属性列表 |
| `profile.attributes[].name`  | string | 属性名称   |
| `profile.attributes[].value` | string | 属性值    |

## 代码示例

<CodeGroup>
  ```bash cURL
  curl -X GET "https://maas.qianwenaiapi.com/api/v2/apps/memory/profile_schemas/{profile_schema_id}/user_profile?user_id=user_001" \
    --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
    --header "Content-Type: application/json"

  # response
  {
    "profile": {
      "attributes": [
        {"name": "年龄", "value": "28"},
        {"name": "职业", "value": "软件工程师"},
        {"name": "爱好", "value": "踢足球"}
      ]
    },
    "request_id": "f9g0h1i2-..."
  }
  ```

  ```python Python
  from agentscope_runtime.tools.modelstudio_memory import (
      GetUserProfile, GetUserProfileInput,
  )
  import asyncio

  async def main():
      get_profile = GetUserProfile()
      try:
          profile = await get_profile.arun(GetUserProfileInput(
              schema_id="YOUR_SCHEMA_ID",
              user_id="user_001"
          ))
          for attr in profile.profile.attributes:
              print(f"{attr.name}: {attr.value or '未提取'}")
      finally:
          await get_profile.close()

  asyncio.run(main())
  ```
</CodeGroup>

<Tip>
  完整画像流程参见[使用用户画像](/agent-infra/memory/guide/user-profile)。
</Tip>

## OpenAPI

````yaml get /profile_schemas/{profile_schema_id}/user_profile
openapi: 3.1.0
info:
  title: 记忆库 API — 获取用户画像
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com/api/v2/apps/memory
security:
  - BearerAuth: []
paths:
  /profile_schemas/{profile_schema_id}/user_profile:
    get:
      operationId: getUserProfile
      summary: 获取用户画像
      description: 获取指定用户的画像属性。需在调用 AddMemory 后等待约 3 秒。
      parameters:
        - name: profile_schema_id
          in: path
          required: true
          schema:
            type: string
          description: 画像模板 ID
        - name: user_id
          in: query
          required: true
          schema:
            type: string
          description: 记忆实体 ID
      responses:
        "200":
          description: 成功
          content:
            application/json:
              schema:
                type: object
                properties:
                  request_id:
                    type: string
                  profile:
                    type: object
                    properties:
                      attributes:
                        type: array
                        items:
                          type: object
                          properties:
                            name:
                              type: string
                            value:
                              type: string
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
````
