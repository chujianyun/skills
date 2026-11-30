> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 搜索记忆

> 基于语义检索返回与查询最相关的历史记忆

返回与当前查询最相关的历史记忆。支持查询改写、结果重排和相似度过滤。

## 请求参数

| 参数                     | 类型      | 必填 | 说明                                     |
| ---------------------- | ------- | -- | -------------------------------------- |
| `user_id`              | string  | 是  | 记忆实体 ID                                |
| `query`                | string  | 是  | 检索查询语句                                 |
| `max_results`          | number  | 否  | 最大返回数量（1\~100）                         |
| `rewrite`              | boolean | 否  | 是否改写查询以提升准确率                           |
| `rerank`               | boolean | 否  | 是否对结果重排                                |
| `similarity_threshold` | number  | 否  | 相似度阈值（0.0~~1.0），建议 0.5~~0.7            |
| `plan_version`         | string  | 否  | `Pro` 或 `Lite`，不传默认 Pro。优先级高于 `rerank` |

<Note>
  Pro 版开启 Rerank，检索质量更高；Lite 版关闭 Rerank，成本更低。详见[计费说明](/agent-infra/memory/reference/billing)。
</Note>

## 代码示例

<CodeGroup>
  ```bash cURL
  curl -X POST https://maas.qianwenaiapi.com/api/v2/apps/memory/memory_nodes/search \
    --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
    --header "Content-Type: application/json" \
    --data '{
      "user_id": "user_001",
      "query": "我需要做什么？",
      "max_results": 10,
      "rewrite": true,
      "rerank": true,
      "similarity_threshold": 0.6
    }'

  # response
  {
    "memory_nodes": [
      {"content": "用户每天上午9点需要喝水提醒", "memory_node_id": "50b46e97..."},
      {"content": "用户明天10点需要整理会议纪要", "memory_node_id": "381cc694..."}
    ],
    "request_id": "a1b2c3d4-..."
  }
  ```

  ```python Python
  from agentscope_runtime.tools.modelstudio_memory import (
      SearchMemory, SearchMemoryInput, Message,
  )
  import asyncio

  async def main():
      search_memory = SearchMemory()
      try:
          result = await search_memory.arun(SearchMemoryInput(
              user_id="user_001",
              messages=[Message(role="user", content="我需要做什么？")],
              top_k=10,
              min_score=0.6
          ))
          for node in result.memory_nodes:
              print(f"记忆: {node.content}")
      finally:
          await search_memory.close()

  asyncio.run(main())
  ```
</CodeGroup>

<Tip>
  查看所有记忆使用 [ListMemory](/api-reference/agent-infra/memory/fragments/list-memory)。
</Tip>

## OpenAPI

````yaml post /memory_nodes/search
openapi: 3.1.0
info:
  title: 记忆库 API — 搜索记忆
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com/api/v2/apps/memory
security:
  - BearerAuth: []
paths:
  /memory_nodes/search:
    post:
      operationId: searchMemory
      summary: 搜索记忆
      description: 基于语义检索返回与当前查询最相关的历史记忆。支持查询改写、结果重排和相似度过滤。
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
                query:
                  type: string
                  description: 检索查询语句
                max_results:
                  type: integer
                  description: 最大返回数量（1~100）
                rewrite:
                  type: boolean
                  description: 是否改写查询
                rerank:
                  type: boolean
                  description: 是否对结果重排
                similarity_threshold:
                  type: number
                  description: 相似度阈值（0.0~1.0），建议 0.5~0.7
                plan_version:
                  type: string
                  enum:
                    - Pro
                    - Lite
                  description: 策略版本，不传默认 Pro
              required:
                - user_id
                - query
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
                  memory_nodes:
                    type: array
                    items:
                      type: object
                      properties:
                        memory_node_id:
                          type: string
                        content:
                          type: string
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
````
