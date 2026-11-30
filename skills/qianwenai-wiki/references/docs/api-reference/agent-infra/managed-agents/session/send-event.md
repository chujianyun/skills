> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 发送 Event

> 向会话发送用户消息，content 支持文本、图片、视频、文件四类内容块

向会话写入事件，触发智能体处理。`input` 为事件数组（长度 1–50），每个事件按 `type` 取下表之一：

| **type**                 | **role** | **说明**                                                                             |
| ------------------------ | -------- | ---------------------------------------------------------------------------------- |
| `message`                | `user`   | 发送用户消息，触发智能体进入 running；`content` 支持文本、图片、视频、文件四类内容块，详见 [content 内容块](#content-内容块) |
| `interrupt`              | `user`   | 中断当前轮，会话回到 idle；可选 `session_thread_id` 定向中断子线程                                     |
| `tool_approval_response` | `user`   | 回应工具审批；规则见下文「工具审批」                                                                 |
| `function_call_output`   | `tool`   | 回填自托管函数执行结果                                                                        |
| `tool_call_output`       | `tool`   | 回填自托管平台内置工具的执行结果                                                                   |

`interrupt` 与普通 `message` 可在同请求混发（语义：先结束当前审批批次再开始聊天）。

## content 内容块

图片与视频进入模型多模态视觉通道；文件由平台物化到会话沙箱文件系统，模型通过工具按需读取。

| **type** | **载体字段**                | **说明**                                         |
| -------- | ----------------------- | ---------------------------------------------- |
| `text`   | `text`                  | 纯文本                                            |
| `image`  | `image_url`、`file_id`   | 图片，进入模型视觉通道；`file_id` 经平台解引用为临时 URL，仅本轮渲染，不持久化 |
| `video`  | `video_url` 或 `file_id` | 视频，进入模型视觉通道；`file_id` 同上                       |
| `file`   | `file_id` + `filename`  | 文件/文档，物化到沙箱，模型按需读取；`filename` 为文件名，用于沙箱路径与清单展示 |

## 各事件字段

### message

| 字段        | 类型     | 必填 | 说明                                                                    |
| --------- | ------ | -- | --------------------------------------------------------------------- |
| `role`    | string | 是  | `user`                                                                |
| `type`    | string | 是  | `message`                                                             |
| `content` | array  | 是  | 内容块数组，支持 `text`/`image`/`video`/`file`，详见 [content 内容块](#content-内容块) |

### interrupt

| 字段                  | 类型     | 必填 | 说明               |
| ------------------- | ------ | -- | ---------------- |
| `role`              | string | 是  | `user`           |
| `type`              | string | 是  | `interrupt`      |
| `session_thread_id` | string | 否  | 多 agent 时定向中断子线程 |

### tool\_approval\_response

| 字段        | 类型     | 必填 | 说明                                                                            |
| --------- | ------ | -- | ----------------------------------------------------------------------------- |
| `role`    | string | 是  | `user`                                                                        |
| `type`    | string | 是  | `tool_approval_response`                                                      |
| `content` | array  | 是  | 恰好一个 data 块，含 `batch_id`、`call_id`、`result`（`allow`/`deny`），可选 `deny_message` |

匹配、去重、混合输入等规则见下文「工具审批」。

### function\_call\_output / tool\_call\_output

| 字段                  | 类型      | 必填 | 说明                                          |
| ------------------- | ------- | -- | ------------------------------------------- |
| `role`              | string  | 是  | `tool`                                      |
| `type`              | string  | 是  | `function_call_output` 或 `tool_call_output` |
| `content`           | array   | 是  | 单个 data 块，含 `call_id`、`output`（字符串）         |
| `is_error`          | boolean | 否  | 执行失败/被中断时为 `true`                           |
| `session_thread_id` | string  | 否  | 路由到子 agent 线程                               |

## 工具审批 tool\_approval\_response

回应工具审批请求。`content` 为单个 data 块，data 字段如下：

| **字段**         | **必填** | **说明**                            |
| -------------- | ------ | --------------------------------- |
| `batch_id`     | 是      | 对应 `tool_approval_request` 的批次 ID |
| `call_id`      | 是      | 待裁决的工具调用 ID                       |
| `result`       | 是      | `allow` 或 `deny`                  |
| `deny_message` | 否      | 仅 `deny` 时作为工具输出回传给模型             |

**匹配与去重**

- `batch_id` + `call_id` 共同标识一次审批（复合身份），均非空
- 不能只按 `call_id` 匹配，也不得按 `call_id` 做会话级去重——不同批次可合法复用同一 `call_id`
- 同一请求内多条 `tool_approval_response` 必须属于同一 `batch_id`

**待审批期间的混合输入**

两条分支，本次裁决均不生效（当前批次保留、`pending_call_ids` 不变）：

| **输入组合**                                | **结果**                                         | **错误码**                 |
| --------------------------------------- | ---------------------------------------------- | ----------------------- |
| `tool_approval_response` + 普通 `message` | 后续以 `pending_tool_approval_unresolved` 事件/终态反馈 | —                       |
| `tool_approval_response` + `interrupt`  | 控制消息冲突被拒                                       | `invalid_tool_approval` |

两者都不是本次 POST 的同步 4xx，需经 SSE 事件流或 `GET /events` 观察。`interrupt` 与普通 `message` 可在同请求混发（语义：先结束当前审批批次再开始聊天）。

**范围**：工具审批仅支持主智能体，不支持子智能体。

**content 校验**

`content` 恰好一个 data 块。反例（均应被拒）：

| **示例**                                                        | **原因**            |
| ------------------------------------------------------------- | ----------------- |
| `content: []`                                                 | 空数组               |
| `content: [{}]`                                               | 缺 `type` 与 `data` |
| `content: [{"type":"data"}]`                                  | 缺 `data`          |
| `data: {"batch_id":"","call_id":"call_xxx","result":"allow"}` | 空 `batch_id`      |
| `data: {"batch_id":"b","call_id":"","result":"allow"}`        | 空 `call_id`       |

合法示例：`content: [{"type":"data","data":{"batch_id":"...","call_id":"...","result":"allow"}}]`，或 `result` 为 `deny` 且带 `deny_message`。

## OpenAPI

````yaml post /api/v1/agentstudio/sessions/{session_id}/events
openapi: 3.1.0
info:
  title: Managed Agent API — 发送 Event
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sessions/{session_id}/events:
    post:
      operationId: sendEvent
      summary: 发送 Event
      description: 向会话写入事件：用户消息、中断、工具审批、回填函数结果、声明本轮成功标准。请求体顶层只有 input，为事件数组（长度 1-50）。
      responses:
        "200":
          description: 事件已受理（异步），仅表示入队成功，不代表已处理或裁决生效。实际结果经 SSE 事件流或 GET /events 观察。待审批期间的混合输入错误处理见工具审批
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    description: 已受理事件的回显数组，与请求 input 顺序对齐；回显仅表示入队成功，不代表已被处理或裁决已生效
                    items:
                      type: object
                      properties:
                        object:
                          type: string
                          description: 对象类型，固定为 message
                        id:
                          type: string
                          description: 服务端分配的消息 ID，格式 msg_<ULID>
                        created_at:
                          type: string
                          description: 服务端写入时间，ISO 8601
                        role:
                          type: string
                          description: 事件角色，回显请求中的 user
                        type:
                          type: string
                          description: 事件类型，回显请求中所发事件的 type（如发送 message 则回显 message，发送 tool_approval_response 则回显 tool_approval_response），并非固定为 message
                        status:
                          type: string
                          description: 写入状态，固定为 completed
                        content:
                          type: array
                          description: ContentBlock 数组，结构同请求
                          items:
                            type: object
                            additionalProperties: true
                  request_id:
                    type: string
                    description: 本次请求的唯一标识
              example:
                data:
                  - object: message
                    id: msg_8f2a1c...
                    created_at: 2025-10-24T08:15:30.123Z
                    role: user
                    type: message
                    status: completed
                    content:
                      - type: text
                        text: ...
                request_id: req_01K8ZQX...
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
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required:
                - input
              properties:
                input:
                  type: array
                  description: 事件数组（长度 1-50）。每个事件至少含 role 与 type
                  minItems: 1
                  maxItems: 50
                  items:
                    type: object
                    description: 事件对象，按 type 判别；5 类变体（message/interrupt/tool_approval_response/function_call_output/tool_call_output）见正文事件类型表
            example:
              input:
                - role: user
                  type: message
                  content:
                    - type: text
                      text: 总结这份报告，并对比图中的趋势
                    - type: file
                      file_id: file_01HKDPQ3MNPQRSTVWXYZABCD
                      filename: report.pdf
                    - type: image
                      image_url: https://example.com/trend.jpg
      parameters:
        - name: session_id
          in: path
          required: true
          schema:
            type: string
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
  schemas:
    ContentBlock:
      description: ContentBlock：消息内容。每个块按 type 区分，必须严格选其中一种载体
      oneOf:
        - type: object
          title: text
          description: 纯文本
          required:
            - type
            - text
          properties:
            type:
              type: string
              enum:
                - text
            text:
              type: string
        - type: object
          title: image
          description: 图片：公网 URL 或已上传文件 ID，进入模型多模态视觉通道。image_url | file_id 二选一；file_id 经平台解引用为临时 URL 仅供本轮渲染，不持久化
          required:
            - type
          properties:
            type:
              type: string
              enum:
                - image
            image_url:
              type: string
              description: 公网图片 URL
            file_id:
              type: string
              description: 已上传文件 ID，经平台解引用为临时 URL 仅供本轮渲染
        - type: object
          title: video
          description: 视频：公网 URL 或已上传文件 ID，进入模型多模态视觉通道。video_url | file_id 二选一；file_id 经平台解引用为临时 URL 仅供本轮渲染，不持久化。不支持 base64 输入
          required:
            - type
          properties:
            type:
              type: string
              enum:
                - video
            video_url:
              type: string
              description: 公网视频 URL
            file_id:
              type: string
              description: 已上传文件 ID，经平台解引用为临时 URL 仅供本轮渲染
        - type: object
          title: file
          description: 文件/文档：需携带 file_id 与 filename。文件不直送模型，由平台物化到会话沙箱文件系统，system prompt 注入文件清单（filename/path/size/MIME），模型通过 read/bash/skill 按需读取。file_id 为持久化真相源。不支持 base64 输入
          required:
            - type
            - file_id
            - filename
          properties:
            type:
              type: string
              enum:
                - file
            file_id:
              type: string
              description: 已上传文件 ID，由平台直接物化到沙箱，为持久化真相源
            filename:
              type: string
              description: 文件名，用于沙箱路径与文件清单展示
        - type: object
          title: data
          description: 结构化数据（JSON）。服务端状态事件也用此承载
          required:
            - type
            - data
          properties:
            type:
              type: string
              enum:
                - data
            data:
              type: object
              additionalProperties: true
````
