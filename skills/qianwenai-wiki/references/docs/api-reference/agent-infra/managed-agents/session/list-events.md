> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 列出 Event

> 列出会话的所有事件

## types 过滤

`types` 按事件类型过滤，可重复传入（如 `?types=message&types=tool_approval_request`），省略则返回全部。常用场景：

- 断线/刷新后恢复审批卡片：用 `types=tool_approval_request` 补拉当前批次的审批请求，再按 `(batch_id, call_id)` 关联
- 补拉运行期错误（如 `pending_tool_approval_unresolved`、`invalid_tool_approval`）：用 `types=error`，错误详情位于 Message 顶层的 `error` 对象（`error.code` / `error.message`），不在 `content[].data` 中

## OpenAPI

````yaml get /api/v1/agentstudio/sessions/{session_id}/events
openapi: 3.1.0
info:
  title: Managed Agent API — 列出 Event
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sessions/{session_id}/events:
    get:
      operationId: listEvents
      summary: 列出 Event
      description: 分页查询会话历史事件，返回结构同 SSE 帧的 data。支持时间窗口过滤与排序。
      responses:
        "200":
          description: 成功
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    description: 事件 Message 对象数组，按 order 排序
                    items:
                      description: 事件 Message 对象，结构同 SSE 帧的 data。type=error 为独立分支：错误详情位于 Message 顶层的 error 对象（error.code / error.message），不在 content[].data 中
                      oneOf:
                        - type: object
                          title: 普通事件
                          description: message / tool_call / tool_call_output / tool_approval_request / tool_approval_response / function_call / function_call_output / mcp_call / mcp_call_output / session_status 事件
                          properties:
                            object:
                              type: string
                              description: 恒为 message
                            id:
                              type: string
                              description: 事件 ID，前缀 msg_ 或 out_
                            created_at:
                              type: string
                              description: 事件时间戳，ISO 8601
                            status:
                              type: string
                              description: 恒为 completed
                            role:
                              type: string
                              enum:
                                - user
                                - assistant
                                - tool
                            type:
                              type: string
                              enum:
                                - message
                                - tool_call
                                - tool_call_output
                                - tool_approval_request
                                - tool_approval_response
                                - function_call
                                - function_call_output
                                - mcp_call
                                - mcp_call_output
                                - session_status
                              description: 事件类型，取值同 SSE 服务端推送事件（不含 error，error 见独立分支）
                            content:
                              type: array
                              description: ContentBlock 数组：含发送侧的 text/image/video/file/data；响应侧另可出现 audio（工具输出附件）与 refusal（模型拒绝）
                              items:
                                type: object
                                additionalProperties: true
                            is_error:
                              type: boolean
                              description: 仅工具输出事件（tool_call_output / mcp_call_output）出现，写在 Message 顶层（不在 content[].data 内）：true 表示该次工具执行失败或被中断/拒绝；此时 data 仍为 ToolCallOutput / McpCallOutput，至少含 call_id 与 output
                            metadata:
                              type: object
                              description: 事件附加信息（如 thread_id、call_id 等）
                              additionalProperties:
                                type: string
                        - type: object
                          title: error 事件
                          description: 运行期错误事件。错误详情位于 Message 顶层的 error 对象，通过 error.code 与 error.message 读取；不在 content[].data 中。用 types=error 补拉运行期错误（如 pending_tool_approval_unresolved、invalid_tool_approval）
                          required:
                            - type
                            - error
                          properties:
                            object:
                              type: string
                              description: 恒为 message
                            id:
                              type: string
                              description: 事件 ID，前缀 msg_
                            created_at:
                              type: string
                              description: 事件时间戳，ISO 8601
                            status:
                              type: string
                              description: 恒为 completed
                            role:
                              type: string
                              enum:
                                - user
                                - assistant
                                - tool
                            type:
                              type: string
                              enum:
                                - error
                              description: error（运行期错误）。如 pending_tool_approval_unresolved、invalid_tool_approval
                            error:
                              type: object
                              description: 错误详情，位于 Message 顶层（不在 content[].data 内），必填 code 与 message
                              required:
                                - code
                                - message
                              properties:
                                code:
                                  type: string
                                  description: 错误码，如 pending_tool_approval_unresolved、invalid_tool_approval
                                message:
                                  type: string
                                  description: 错误描述
                            metadata:
                              type: object
                              description: 事件附加信息
                              additionalProperties:
                                type: string
                  next_page:
                    type:
                      - string
                      - "null"
                    description: 下一页游标；无更多数据时不返回或为 null
                  request_id:
                    type: string
                    description: 本次请求的唯一标识
              example:
                data:
                  - object: message
                    id: msg_001
                    created_at: 2025-10-24T08:15:30.500Z
                    status: completed
                    role: assistant
                    type: message
                    content:
                      - type: text
                        text: 开始分析
                    metadata: {}
                next_page: null
                request_id: req_xxx
        "400":
          description: 请求参数无效
          content:
            application/json:
              example:
                code: InvalidParameter
                status_code: 400
                message: Required parameter missing or invalid.
                request_id: req_xxx
        "401":
          description: 鉴权失败
          content:
            application/json:
              example:
                code: InvalidApiKey
                status_code: 401
                message: Invalid API-key provided.
                request_id: req_xxx
      parameters:
        - name: session_id
          in: path
          required: true
          schema:
            type: string
        - name: types
          in: query
          required: false
          description: 按事件类型过滤，可重复传入。断线/刷新后可用 types=tool_approval_request 补拉审批、types=error 补拉运行期错误（错误详情在 Message 顶层 error 对象，不在 content[].data 中）
          schema:
            type: array
            items:
              type: string
              enum:
                - message
                - tool_call
                - tool_call_output
                - tool_approval_request
                - tool_approval_response
                - function_call
                - function_call_output
                - mcp_call
                - mcp_call_output
                - session_status
                - error
        - name: order
          in: query
          required: false
          description: 排序方向：asc（升序）| desc（降序）
          schema:
            type: string
            enum:
              - asc
              - desc
            default: asc
        - name: created_at[gt]
          in: query
          required: false
          description: 按时间窗口过滤（大于），ISO 8601；四个比较运算符可组合
          schema:
            type: string
        - name: created_at[gte]
          in: query
          required: false
          description: 按时间窗口过滤（大于等于），ISO 8601
          schema:
            type: string
        - name: created_at[lt]
          in: query
          required: false
          description: 按时间窗口过滤（小于），ISO 8601
          schema:
            type: string
        - name: created_at[lte]
          in: query
          required: false
          description: 按时间窗口过滤（小于等于），ISO 8601
          schema:
            type: string
        - name: limit
          in: query
          required: false
          description: 每页数量，最大 100
          schema:
            type: integer
            default: 20
        - name: page
          in: query
          required: false
          description: 首次不传，后续传上一次响应的 next_page
          schema:
            type: string
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
