> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 删除记忆

> 删除指定的事实记忆

删除后不可恢复。

<Warning>
  删除操作不可逆，请谨慎操作。
</Warning>

## 请求参数

| 参数               | 类型     | 必填 | 说明            |
| ---------------- | ------ | -- | ------------- |
| `memory_node_id` | string | 是  | 记忆节点 ID（路径参数） |

## 代码示例

<CodeGroup>
  ```bash cURL
  curl -X DELETE "https://maas.qianwenaiapi.com/api/v2/apps/memory/memory_nodes/{memory_node_id}" \
    --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
    --header "Content-Type: application/json"
  ```

  ```python Python
  from agentscope_runtime.tools.modelstudio_memory import (
      DeleteMemory, DeleteMemoryInput,
  )
  import asyncio

  async def main():
      delete_memory = DeleteMemory()
      try:
          await delete_memory.arun(DeleteMemoryInput(
              user_id="user_001",
              memory_node_id="MEMORY_NODE_ID"
          ))
          print("删除成功")
      finally:
          await delete_memory.close()

  asyncio.run(main())
  ```
</CodeGroup>

<Tip>
  用户画像 API 参见 [CreateProfileSchema](/api-reference/agent-infra/memory/profiles/create-schema)。
</Tip>

## OpenAPI

````yaml delete /memory_nodes/{memory_node_id}
openapi: 3.1.0
info:
  title: 记忆库 API — 删除记忆
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com/api/v2/apps/memory
security:
  - BearerAuth: []
paths:
  /memory_nodes/{memory_node_id}:
    delete:
      operationId: deleteMemory
      summary: 删除记忆
      description: 删除指定的记忆片段条目。删除后不可恢复。
      parameters:
        - name: memory_node_id
          in: path
          required: true
          schema:
            type: string
          description: 记忆节点 ID
      responses:
        "200":
          description: 成功
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
````
