> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 订阅 Event Stream

> 通过 SSE 实时订阅会话事件

## 事件类型

SSE 帧的 `type` 取值：

| **type**                 | **说明**                                                                                                                                                                                     |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `message`                | 助手输出消息，可流式分块                                                                                                                                                                               |
| `reasoning`              | 助手思考过程，开启 `event_deltas[]=reasoning` 后可流式分块                                                                                                                                                |
| `tool_call`              | 内置工具调用请求                                                                                                                                                                                   |
| `tool_call_output`       | 内置工具执行结果                                                                                                                                                                                   |
| `tool_approval_request`  | 工具审批请求；工具是否需要审批以本事件为准，`data` 携带 `batch_id`、`call_id`、`name`、`arguments`、`tool_type`                                                                                                        |
| `tool_approval_response` | 工具审批裁决，双向事件；`requires_action` 下发纯 `interrupt` 时，服务端为批次内每个尚未执行的调用（含已裁决但因批次未收齐而未执行的调用）补发 `result=deny` 并伴随对应 `*_call_output`（`is_error=true`），该配对仅用于展示与审计、尽力而为，待审批集合仍以 `pending_call_ids` 为准 |
| `function_call`          | 自托管函数调用请求，需客户端回填 `function_call_output`                                                                                                                                                    |
| `function_call_output`   | 服务端确认收到的函数结果回显                                                                                                                                                                             |
| `mcp_call`               | MCP 工具调用请求                                                                                                                                                                                 |
| `mcp_call_output`        | MCP 工具执行结果                                                                                                                                                                                 |
| `session_status`         | 会话状态变更，含 `stop_reason`                                                                                                                                                                     |

`type=error` 为独立分支：错误详情位于 Message 顶层的 `error` 对象（`error.code` / `error.message`），不在 `content[].data` 中。

## is\_error

仅 `tool_call_output` / `mcp_call_output` 出现，写在 Message 顶层（不在 `content[].data` 内）：`true` 表示执行失败/中断/拒绝。此时 `data` 仍为 `ToolCallOutput` / `McpCallOutput`，至少含 `call_id` 与 `output`。读顶层 `is_error` 判成败，读 `data.output` 取输出。

## Delta 增量流

默认情况下，每个事件仅在生成完成后下发一帧完整 Message（`status: "completed"`）。若希望文本类事件（如 `message`、`reasoning`）在生成过程中流式逐块推送，可在请求时用 `event_deltas[]` 查询参数为指定事件类型开启增量流。该参数可重复传入以声明多个类型；未声明的事件类型仍按单帧完整 Message 下发。

```bash
curl -N --no-buffer --get \
  'https://maas.qianwenaiapi.com/api/v1/agentstudio/sessions/'"$SESSION_ID"'/events/stream' \
  -H "Authorization: Bearer $API_KEY" \
  --data-urlencode 'event_deltas[]=message' \
  --data-urlencode 'event_deltas[]=reasoning'
```

开启后，被声明类型的事件按以下顺序推送三类帧，客户端按 `event_id` 归并到同一事件：

| 帧 `type`                | **说明**                                                                                                                                            |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| `event_start`           | 事件开始帧，`event.id` 即该事件最终完整 Message 的 `id`，`event.type` 为事件类型（`message` / `reasoning`）；该帧不含 `content`，`object` 为 `message`，`status` 为 `in_progress` |
| `event_delta`           | 增量帧，`event_id` 对应 `event_start` 的 `event.id`；`message` 的新增片段在 `delta.content`，`reasoning` 的新增思考文本在 `delta.reasoning`；`delta.index` 为内容块序号         |
| `message` / `reasoning` | 事件结束时下发的完整 Message（`object: "message"`、`status: "completed"`），`content` 为聚合后的完整内容，与未开启增量时一致                                                       |

`event_delta` 帧字段：

| **字段**            | **说明**                                                                     |
| ----------------- | -------------------------------------------------------------------------- |
| `type`            | 恒为 `event_delta`                                                           |
| `object`          | 恒为 `content`                                                               |
| `status`          | 恒为 `in_progress`                                                           |
| `event_id`        | 所属事件 ID，等于 `event_start` 的 `event.id`，也等于最终完整 Message 的 `id`；用于将增量帧归并到对应事件 |
| `delta.type`      | `message` 为 `content_delta`，`reasoning` 为 `reasoning_delta`                |
| `delta.index`     | 内容块在 `content` 数组中的序号                                                      |
| `delta.content`   | `message` 本次新增的 ContentBlock 片段，如 `{"type":"text","text":"…"}`             |
| `delta.reasoning` | `reasoning` 本次新增的思考文本片段                                                    |

示例流（`reasoning` 与 `message` 均开启增量）：

```bash
: connected

event: message
data: {"object":"message","status":"completed","id":"sevt_status_running_xxx","type":"session_status","content":[{"type":"data","data":{"session_status":"running"}}]}

event: message
data: {"type":"event_start","event":{"id":"msg_reasoning_xxx","type":"reasoning"},"object":"message","status":"in_progress"}

event: message
data: {"type":"event_delta","event_id":"msg_reasoning_xxx","delta":{"type":"reasoning_delta","index":0,"reasoning":"先拆分为两个子数组，"},"object":"content","status":"in_progress"}

event: message
data: {"type":"event_delta","event_id":"msg_reasoning_xxx","delta":{"type":"reasoning_delta","index":0,"reasoning":"再合并有序子数组。"},"object":"content","status":"in_progress"}

event: message
data: {"object":"message","status":"completed","id":"msg_reasoning_xxx","role":"assistant","type":"reasoning","content":[{"type":"text","text":"先拆分为两个子数组，再合并有序子数组。"}]}

event: message
data: {"type":"event_start","event":{"id":"msg_answer_xxx","type":"message"},"object":"message","status":"in_progress"}

event: message
data: {"type":"event_delta","event_id":"msg_answer_xxx","delta":{"type":"content_delta","index":0,"content":{"type":"text","text":"快速排序是一种分治算法："}},"object":"content","status":"in_progress"}

event: message
data: {"type":"event_delta","event_id":"msg_answer_xxx","delta":{"type":"content_delta","index":0,"content":{"type":"text","text":"先拆分，再合并。"}},"object":"content","status":"in_progress"}

event: message
data: {"object":"message","status":"completed","id":"msg_answer_xxx","role":"assistant","type":"message","content":[{"type":"text","text":"快速排序是一种分治算法：先拆分，再合并。"}]}

event: message
data: {"object":"message","status":"completed","id":"sevt_status_idle_xxx","type":"session_status","content":[{"type":"data","data":{"session_status":"idle","stop_reason":{"type":"end_turn"}}}]}
```

<Note>拼接文本时按 `event_id` + `delta.index` 顺序累加各 `event_delta` 的 `delta.content`（`message`）或 `delta.reasoning`（`reasoning`）；事件结束时下发的完整 Message 携带聚合后的完整内容，可用于校验。`reasoning` 事件可能不含 `event_delta`，此时以完整 Message 为准。</Note>

## OpenAPI

````yaml get /api/v1/agentstudio/sessions/{session_id}/events/stream
openapi: 3.1.0
info:
  title: Managed Agent API — 订阅事件流
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sessions/{session_id}/events/stream:
    get:
      operationId: streamEvents
      summary: 订阅 Event SSE 事件流
      description: "通过 SSE 实时订阅会话事件流：助手输出消息、工具调用、状态变更。请求需带 Accept: text/event-stream。连接建立后服务端立即下发 `: connected` 注释行，随后实时推送会话事件。每个事件的 data 字段是 Message 对象。"
      responses:
        "200":
          description: "SSE 事件流。Content-Type 为 text/event-stream。每帧形如 `event: message` 加一行 `data: {Message 对象}`；服务端会穿插 `: connected`、`:keepalive` 等注释行。下方 schema 描述 data 字段（Message 对象）的结构。"
          content:
            text/event-stream:
              schema:
                description: SSE 帧的 data 字段：Message 对象。type=error 为独立分支：错误详情位于 Message 顶层的 error 对象（error.code / error.message），不在 content[].data 中
                oneOf:
                  - type: object
                    title: 普通事件
                    description: message / reasoning / tool_call / tool_call_output / tool_approval_request / tool_approval_response / function_call / function_call_output / mcp_call / mcp_call_output / session_status 事件
                    properties:
                      object:
                        type: string
                        description: 恒为 message
                      id:
                        type: string
                        description: 事件 ID（前缀 msg_ 或 out_）。客户端用此 ID 在业务层去重
                      created_at:
                        type: string
                        description: ISO 8601 时间戳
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
                          - reasoning
                          - tool_call
                          - tool_call_output
                          - tool_approval_request
                          - tool_approval_response
                          - function_call
                          - function_call_output
                          - mcp_call
                          - mcp_call_output
                          - session_status
                        description: 服务端推送事件类型，详见事件类型表。type=error 见独立分支
                      status:
                        type: string
                      content:
                        type: array
                        description: ContentBlock 数组：含发送侧的 text/image/video/file/data；响应侧另可出现 audio（工具输出附件）与 refusal（模型拒绝）
                        items:
                          type: object
                          additionalProperties: true
                      is_error:
                        type: boolean
                        description: 仅 tool_call_output / mcp_call_output 出现，写在 Message 顶层（不在 content[].data 内）：true 表示执行失败/中断/拒绝。读顶层 is_error 判成败，读 data.output 取输出
                      metadata:
                        type: object
                        description: 事件附加信息（如 thread_id、call_id 等）
                        additionalProperties:
                          type: string
                  - type: object
                    title: error 事件
                    description: 运行期错误事件。错误详情位于 Message 顶层的 error 对象，通过 error.code 与 error.message 读取；不在 content[].data 中。此类错误不是 POST /sessions/{session_id}/events 的同步 4xx 响应，需通过本事件流或 GET /events?types=error 观察
                    required:
                      - type
                      - error
                    properties:
                      object:
                        type: string
                        description: 恒为 message
                      id:
                        type: string
                        description: 事件 ID（前缀 msg_）
                      created_at:
                        type: string
                        description: ISO 8601 时间戳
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
                        description: error（运行期错误）。如 pending_tool_approval_unresolved（待审批期间单独发送 message 或同批 message + tool_approval_response）、invalid_tool_approval（同批 interrupt + tool_approval_response 等控制消息冲突或批次组合非法）
                      status:
                        type: string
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
                  - type: object
                    title: 事件开始帧
                    description: Delta 增量流的事件开始帧，仅在通过 event_deltas[] 为该事件类型开启增量流时出现。event.id 即该事件最终完整 Message 的 id，event.type 为事件类型（message / reasoning）；该帧不含 content，object 为 message，status 为 in_progress
                    required:
                      - type
                      - event
                      - object
                      - status
                    properties:
                      type:
                        type: string
                        enum:
                          - event_start
                        description: 恒为 event_start
                      event:
                        type: object
                        required:
                          - id
                          - type
                        properties:
                          id:
                            type: string
                            description: 该事件最终完整 Message 的 id，用于将后续 event_delta 帧归并到对应事件
                          type:
                            type: string
                            description: 事件类型，如 message、reasoning
                      object:
                        type: string
                        description: 恒为 message
                      status:
                        type: string
                        description: 恒为 in_progress
                  - type: object
                    title: 增量帧
                    description: Delta 增量帧，仅在通过 event_deltas[] 为该事件类型开启增量流时出现。event_id 对应 event_start 的 event.id，也等于最终完整 Message 的 id；object 为 content，status 为 in_progress；message 的新增片段在 delta.content，reasoning 的新增思考文本在 delta.reasoning，delta.index 为内容块序号。拼接文本时按 event_id + delta.index 顺序累加 delta.content 或 delta.reasoning，事件结束时下发的完整 Message 携带聚合后的完整内容，可用于校验
                    required:
                      - type
                      - event_id
                      - delta
                      - object
                      - status
                    properties:
                      type:
                        type: string
                        enum:
                          - event_delta
                        description: 恒为 event_delta
                      event_id:
                        type: string
                        description: 所属事件 ID，等于 event_start 的 event.id，也等于最终完整 Message 的 id
                      delta:
                        type: object
                        required:
                          - type
                          - index
                        properties:
                          type:
                            type: string
                            enum:
                              - content_delta
                              - reasoning_delta
                            description: message 为 content_delta，reasoning 为 reasoning_delta
                          index:
                            type: integer
                            description: 内容块在 content 数组中的序号
                          content:
                            type: object
                            description: message 本次新增的 ContentBlock 片段，如 {"type":"text","text":"…"}
                          reasoning:
                            type: string
                            description: reasoning 本次新增的思考文本片段
                      object:
                        type: string
                        description: 恒为 content
                      status:
                        type: string
                        description: 恒为 in_progress
              examples:
                message:
                  summary: 助手输出消息帧
                  value:
                    object: message
                    id: msg_001
                    created_at: 2025-10-24T08:15:30.500Z
                    role: assistant
                    type: message
                    status: completed
                    content:
                      - type: text
                        text: 开始分析
                event_start:
                  summary: Delta 事件开始帧（仅在开启 event_deltas[] 时出现）。event.id 即该事件最终完整 Message 的 id
                  value:
                    type: event_start
                    event:
                      id: msg_answer_xxx
                      type: message
                    object: message
                    status: in_progress
                event_delta:
                  summary: Delta 增量帧（仅在开启 event_deltas[] 时出现）。event_id 对应 event_start 的 event.id；delta.content 为新增 ContentBlock 片段
                  value:
                    type: event_delta
                    event_id: msg_answer_xxx
                    delta:
                      type: content_delta
                      index: 0
                      content:
                        type: text
                        text: 快速
                    object: content
                    status: in_progress
                event_delta_reasoning:
                  summary: Delta 增量帧（reasoning）。delta.reasoning 为新增的思考文本片段
                  value:
                    type: event_delta
                    event_id: msg_reasoning_xxx
                    delta:
                      type: reasoning_delta
                      index: 0
                      reasoning: 先拆分为两个子数组，
                    object: content
                    status: in_progress
                tool_call:
                  summary: 内置工具调用请求帧
                  value:
                    object: message
                    id: out_8f2a
                    created_at: 2025-10-24T08:15:32.100Z
                    role: assistant
                    type: tool_call
                    status: completed
                    content:
                      - type: data
                        data:
                          name: bash
                          arguments:
                            command: head -5 /mnt/session/uploads/sales.csv
                          call_id: call_xxx
                tool_approval_response_downstream_interrupted:
                  summary: 服务端下行审批响应帧（用户中断的 golden 示例）。role=user、result=deny，data.deny_message 为固定文案，与配对工具输出的 output 一致
                  value:
                    object: message
                    id: msg_deny_xxx
                    created_at: 2025-10-24T08:15:34.050Z
                    role: user
                    type: tool_approval_response
                    status: completed
                    content:
                      - type: data
                        data:
                          batch_id: response_xxx:9f2c...
                          call_id: call_xxx
                          result: deny
                          deny_message: The tool call has been interrupted by the user.
                tool_call_output_interrupted:
                  summary: 内置工具输出帧（中断/拒绝的 golden 示例）。is_error 写在 Message 顶层；data 为 ToolCallOutput，含 call_id 与 output
                  value:
                    object: message
                    id: out_9a3b
                    created_at: 2025-10-24T08:15:34.100Z
                    role: tool
                    type: tool_call_output
                    status: completed
                    is_error: true
                    content:
                      - type: data
                        data:
                          call_id: call_xxx
                          output: The tool call has been interrupted by the user.
                mcp_call_output_interrupted:
                  summary: MCP 工具输出帧（中断/拒绝的 golden 示例）。结构同内置工具：is_error 写在 Message 顶层；data 为 McpCallOutput，含 call_id 与 output
                  value:
                    object: message
                    id: out_9a3c
                    created_at: 2025-10-24T08:15:34.200Z
                    role: tool
                    type: mcp_call_output
                    status: completed
                    is_error: true
                    content:
                      - type: data
                        data:
                          call_id: mcp_call_xxx
                          output: The tool call has been interrupted by the user.
                tool_approval_request:
                  summary: 工具审批请求帧。仅在工具需要审批时单独发送一次；data 携带 batch_id、call_id、name、arguments、tool_type（builtin 或 mcp，MCP 额外含 server_label）。是否需要审批以本事件为准
                  value:
                    object: message
                    id: msg_approval_xxx
                    created_at: 2025-10-24T08:15:33.200Z
                    role: assistant
                    type: tool_approval_request
                    status: completed
                    content:
                      - type: data
                        data:
                          batch_id: response_xxx:9f2c...
                          call_id: call_xxx
                          name: bash
                          arguments: '{"command": "head -5 /mnt/session/uploads/sales.csv"}'
                          tool_type: builtin
                session_status:
                  summary: 会话状态变更帧（携带 stop_reason）。session_status 取值 running | idle | terminated；stop_reason 仅在切到 idle 时出现，取值 {"type":"end_turn"} | {"type":"requires_action","pending_batch_id":"...","pending_call_ids":[...]} | {"type":"retries_exhausted"}
                  value:
                    object: message
                    id: msg_002
                    created_at: 2025-10-24T08:15:35.800Z
                    role: assistant
                    type: session_status
                    status: completed
                    content:
                      - type: data
                        data:
                          session_status: idle
                          stop_reason:
                            type: end_turn
                session_status_requires_action:
                  summary: 需要审批时的会话状态帧。stop_reason 为 requires_action，携带 pending_batch_id 与 pending_call_ids；当前待裁决项以 pending_call_ids 为准
                  value:
                    object: message
                    id: msg_003
                    created_at: 2025-10-24T08:15:33.400Z
                    role: assistant
                    type: session_status
                    status: completed
                    content:
                      - type: data
                        data:
                          session_status: idle
                          stop_reason:
                            type: requires_action
                            pending_batch_id: response_xxx:9f2c...
                            pending_call_ids:
                              - call_xxx
                error_pending_tool_approval_unresolved:
                  summary: 混合输入错误帧（契约用例一）：待审批期间单独发送普通 message，或同批发送 message + tool_approval_response。裁决不消费，pending_call_ids 保持不变。错误详情位于顶层 error 对象（error.code / error.message），不在 content[].data 中
                  value:
                    object: message
                    id: msg_err_001
                    created_at: 2025-10-24T08:15:36.100Z
                    role: assistant
                    type: error
                    status: completed
                    error:
                      code: pending_tool_approval_unresolved
                      message: pending approvals are not resolved; approval decisions were not consumed
                error_invalid_tool_approval:
                  summary: 混合输入错误帧（契约用例二）：同批发送 interrupt + tool_approval_response，因控制消息冲突被拒。本次裁决不生效；当前批次仍存在，pending_call_ids 保持不变。错误详情位于顶层 error 对象（error.code / error.message），不在 content[].data 中
                  value:
                    object: message
                    id: msg_err_002
                    created_at: 2025-10-24T08:15:36.200Z
                    role: assistant
                    type: error
                    status: completed
                    error:
                      code: invalid_tool_approval
                      message: "control message conflict: interrupt mixed with tool_approval_response; approval decisions were not consumed"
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
        - name: Accept
          in: header
          required: true
          description: 固定为 text/event-stream
          schema:
            type: string
            enum:
              - text/event-stream
        - name: event_deltas[]
          in: query
          required: false
          description: 为指定事件类型开启 Delta 增量流，文本内容将在生成过程中逐块推送。可重复传入以声明多个类型（如 message、reasoning）；未声明的类型仍以单帧完整 Message 下发。开启后该类型事件先下发 type=event_start 帧（event.id 即最终完整 Message 的 id），随后下发若干 type=event_delta 增量帧（message 的新增片段在 delta.content，reasoning 的新增思考文本在 delta.reasoning，delta.index 为内容块序号），最后下发聚合后的完整 Message；客户端按 event_id + delta.index 顺序累加 delta.content 或 delta.reasoning
          style: form
          explode: true
          schema:
            type: array
            items:
              type: string
              enum:
                - message
                - reasoning
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
