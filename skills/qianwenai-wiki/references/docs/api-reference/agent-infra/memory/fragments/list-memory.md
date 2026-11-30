> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 列出记忆

> 分页查看用户的所有事实记忆

分页查看指定用户的所有事实记忆。支持通过 `user_id` 筛选。

## 请求参数

| 参数          | 类型     | 必填 | 说明        |
| ----------- | ------ | -- | --------- |
| `user_id`   | string | 是  | 记忆实体 ID   |
| `page_size` | number | 否  | 每页数量      |
| `page_num`  | number | 否  | 页码，从 1 开始 |

## 代码示例

<CodeGroup>
  ```bash cURL
  curl -X GET "https://maas.qianwenaiapi.com/api/v2/apps/memory/memory_nodes?user_id=user_001&page_size=10&page_num=1" \
    --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
    --header "Content-Type: application/json"

  # response
  {
    "memory_nodes": [
      {"content": "用户每天上午9点需要喝水提醒", "memory_node_id": "50b46e97..."},
      {"content": "用户明天10点需要整理会议纪要", "memory_node_id": "381cc694..."}
    ],
    "request_id": "e5f6g7h8-..."
  }
  ```

  ```python Python
  from agentscope_runtime.tools.modelstudio_memory import (
      ListMemory, ListMemoryInput,
  )
  import asyncio

  async def main():
      list_memory = ListMemory()
      try:
          result = await list_memory.arun(ListMemoryInput(
              user_id="user_001",
              page_size=10,
              page_num=1
          ))
          for node in result.memory_nodes:
              print(f"记忆: {node.content}")
      finally:
          await list_memory.close()

  asyncio.run(main())
  ```
</CodeGroup>

<Tip>
  修改记忆使用 [UpdateMemory](/api-reference/agent-infra/memory/fragments/update-memory)。
</Tip>

## OpenAPI

````yaml get /memory_nodes
openapi: 3.1.0
info:
  title: 记忆库 API — 列出记忆
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com/api/v2/apps/memory
security:
  - BearerAuth: []
paths:
  /memory_nodes:
    get:
      operationId: listMemory
      summary: 列出记忆
      description: 分页查看指定用户的所有记忆片段。
      parameters:
        - name: user_id
          in: query
          required: true
          schema:
            type: string
          description: 记忆实体 ID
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
