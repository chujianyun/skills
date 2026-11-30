> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 更新记忆

> 修改已有事实记忆的内容

通过 `memory_node_id` 指定要更新的记忆。

## 请求参数

| 参数               | 类型     | 必填 | 说明            |
| ---------------- | ------ | -- | ------------- |
| `memory_node_id` | string | 是  | 记忆节点 ID（路径参数） |
| `user_id`        | string | 是  | 记忆实体 ID       |
| `custom_content` | string | 否  | 更新后的记忆内容      |

## 代码示例

<CodeGroup>
  ```bash cURL
  curl -X PATCH "https://maas.qianwenaiapi.com/api/v2/apps/memory/memory_nodes/{memory_node_id}" \
    --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
    --header "Content-Type: application/json" \
    --data '{
      "user_id": "user_001",
      "custom_content": "还要提醒我上午10点吃药。"
    }'
  ```

  ```python Python
  from agentscope_runtime.tools.modelstudio_memory import UpdateMemory
  import asyncio

  async def main():
      update_memory = UpdateMemory()
      try:
          await update_memory.arun(
              memory_node_id="MEMORY_NODE_ID",
              user_id="user_001",
              custom_content="还要提醒我上午10点吃药。"
          )
          print("更新成功")
      finally:
          await update_memory.close()

  asyncio.run(main())
  ```
</CodeGroup>

<Tip>
  删除记忆使用 [DeleteMemory](/api-reference/agent-infra/memory/fragments/delete-memory)。
</Tip>

## OpenAPI

````yaml patch /memory_nodes/{memory_node_id}
openapi: 3.1.0
info:
  title: 记忆库 API — 更新记忆
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com/api/v2/apps/memory
security:
  - BearerAuth: []
paths:
  /memory_nodes/{memory_node_id}:
    patch:
      operationId: updateMemory
      summary: 更新记忆
      description: 修改已有记忆片段的内容。
      parameters:
        - name: memory_node_id
          in: path
          required: true
          schema:
            type: string
          description: 记忆节点 ID
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                user_id:
                  type: string
                  description: 记忆实体 ID
                custom_content:
                  type: string
                  description: 更新后的记忆内容
              required:
                - user_id
      responses:
        "200":
          description: 成功
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
````
