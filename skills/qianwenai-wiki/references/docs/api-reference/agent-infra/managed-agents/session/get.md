> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 获取 Session

> 获取指定会话详情

## stop\_reason 取值

会话回到 idle 的原因，是一个判别联合。`stop_reason` 仅在 idle 时用于判断交互状态；`running` 时为 `null`；`terminated` 是终态，接口可能保留此前值，不应依赖或解释。

| **type**            | **说明**                      | **附加字段**                                   |
| ------------------- | --------------------------- | ------------------------------------------ |
| `null`              | running，或 idle 刚创建、尚未产生结束原因 | —                                          |
| `end_turn`          | 模型主动结束                      | —                                          |
| `retries_exhausted` | 重试耗尽                        | —                                          |
| `requires_action`   | 等待工具审批                      | `pending_batch_id`、`pending_call_ids`（均非空） |

`requires_action` 时用 `pending_batch_id` + `pending_call_ids` 定位当前待裁决调用，再经事件 API 拉取对应的 `tool_approval_request`。全部审批批次/调用 ID 均非空。

畸形对象校验失败，以下均非法：

| **示例**                                                                             | **原因**                                    |
| ---------------------------------------------------------------------------------- | ----------------------------------------- |
| `{}`                                                                               | 缺 `type`                                  |
| `{"type":"requires_action"}`                                                       | 缺 `pending_batch_id` / `pending_call_ids` |
| `{"type":"requires_action","pending_call_ids":[]}`                                 | `pending_call_ids` 为空                     |
| `{"type":"requires_action","pending_batch_id":"","pending_call_ids":["call_xxx"]}` | 空批次 ID                                    |
| `{"type":"requires_action","pending_batch_id":"b","pending_call_ids":[""]}`        | `pending_call_ids` 含空 item                |
| `{"type":"end_turn","pending_batch_id":"b","pending_call_ids":["c"]}`              | 终态夹带 pending 字段                           |

`requires_action` 必须同时含非空 `pending_batch_id` 与非空 `pending_call_ids`；其余 type 不夹带 pending 字段。

## OpenAPI

````yaml get /api/v1/agentstudio/sessions/{session_id}
openapi: 3.1.0
info:
  title: Managed Agent API — 获取 Session
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sessions/{session_id}:
    get:
      operationId: getSession
      summary: 获取 Session
      description: 返回会话元数据、嵌入的智能体快照与资源列表。事件历史与消息内容通过事件 API 获取。
      responses:
        "200":
          description: 成功
          content:
            application/json:
              schema:
                type: object
                properties:
                  id:
                    type: string
                    description: 会话 ID，格式 sesn_<ULID>
                  type:
                    type: string
                    description: 固定为 session
                  status:
                    type: string
                    enum:
                      - idle
                      - running
                      - terminated
                    description: 会话状态：idle / running / terminated
                  stop_reason:
                    description: 会话回到 idle 的原因（判别联合）。详见 stop_reason 取值。仅 requires_action 携带 pending_batch_id 与非空 pending_call_ids
                    oneOf:
                      - type: "null"
                        title: "null"
                        description: 为 null 的情况：running，或 idle 且会话刚创建、尚未产生结束原因。注意：idle + end_turn / retries_exhausted 返回对应对象分支，不返回 null；terminated 是终态，接口可能保留此前值，客户端不应依赖或解释其 stop_reason
                      - type: object
                        title: end_turn / retries_exhausted
                        description: "非挂起终态：模型主动结束或重试耗尽。仅含 type 字段，明确排除 pending_batch_id 与 pending_call_ids（additionalProperties: false），终态夹带 pending 字段将校验失败"
                        required:
                          - type
                        additionalProperties: false
                        properties:
                          type:
                            type: string
                            enum:
                              - end_turn
                              - retries_exhausted
                            description: end_turn（模型主动结束）/ retries_exhausted（重试耗尽）
                      - type: object
                        title: requires_action
                        description: 等待工具审批：必须同时携带 type、pending_batch_id 与非空 pending_call_ids
                        required:
                          - type
                          - pending_batch_id
                          - pending_call_ids
                        properties:
                          type:
                            type: string
                            enum:
                              - requires_action
                            description: requires_action（等待工具审批）
                          pending_batch_id:
                            type: string
                            minLength: 1
                            description: "当前待裁决的审批批次 ID，非空（minLength: 1）"
                          pending_call_ids:
                            type: array
                            minItems: 1
                            items:
                              type: string
                              minLength: 1
                            description: "尚未裁决的工具调用 ID 列表，非空且每项非空（minLength: 1）"
                  agent:
                    type: object
                    description: 智能体配置完整快照，含 id/version/name/model/system/tools 等；会话级覆盖（若已设置）已并入快照
                    properties:
                      id:
                        type: string
                      type:
                        type: string
                      version:
                        type: integer
                      name:
                        type: string
                      description:
                        type:
                          - string
                          - "null"
                      model:
                        type: object
                        description: 模型配置
                        properties:
                          id:
                            type: string
                            description: 模型 ID，例如 qwen3.8-max；当前支持的全部模型参见[可选模型](/agent-infra/managed-agents/build-agent/define-agent#可选模型)
                          enable_thinking:
                            type: boolean
                            description: 是否启用思考模式
                          max_tokens:
                            type: integer
                            format: int32
                            description: 最大生成长度
                          temperature:
                            type: number
                            format: double
                            description: 温度参数，控制随机性
                          thinking_budget:
                            type: integer
                            format: int32
                            description: 思考预算长度
                      system:
                        type: string
                      tools:
                        type: array
                        items:
                          type: object
                          properties:
                            type:
                              type: string
                              enum:
                                - builtin_toolkit
                                - mcp_toolkit
                              description: 工具包类型
                            default_config:
                              type: object
                              description: 工具包默认配置，作为该工具包下所有工具的默认开关
                              properties:
                                enabled:
                                  type: boolean
                                  description: 是否默认启用该工具包下的工具
                                permission_policy:
                                  type:
                                    - object
                                    - "null"
                                  description: 审批策略：控制该工具被调用前是否需要人工确认。省略时默认 always_allow
                                  properties:
                                    type:
                                      type: string
                                      enum:
                                        - always_allow
                                        - always_ask
                                      description: always_allow（直接执行）| always_ask（每次调用前暂停等待人工确认）。工具审批仅支持主智能体，不支持在子智能体中使用
                                  required:
                                    - type
                            configs:
                              type: array
                              items:
                                type: object
                                properties:
                                  name:
                                    type: string
                                    description: 当前工具包内的工具名称（内置工具如 bash / read / write；MCP 工具使用其工具名称）
                                  enabled:
                                    type: boolean
                                    description: 是否启用该工具
                                  permission_policy:
                                    type:
                                      - object
                                      - "null"
                                    description: 审批策略：控制该工具被调用前是否需要人工确认。省略时默认 always_allow
                                    properties:
                                      type:
                                        type: string
                                        enum:
                                          - always_allow
                                          - always_ask
                                        description: always_allow（直接执行）| always_ask（每次调用前暂停等待人工确认）。工具审批仅支持主智能体，不支持在子智能体中使用
                                    required:
                                      - type
                              description: 当前工具包中单个工具的启用和审批策略配置；逐工具配置覆盖 default_config
                            mcp_server_name:
                              type: string
                              description: mcp_toolkit 类型对应的 MCP Server 名称
                  environment_id:
                    type: string
                    description: 绑定的运行环境 ID
                  title:
                    type: string
                    description: 会话标题
                  metadata:
                    type: object
                    description: 业务自定义元数据
                    additionalProperties:
                      type: string
                  archived_at:
                    type:
                      - string
                      - "null"
                    description: 归档时间，未归档时为 null
                  created_at:
                    type: string
                    description: 创建时间，ISO 8601
                  updated_at:
                    type: string
                    description: 最近更新时间，ISO 8601
                  request_id:
                    type: string
                    description: 本次请求的唯一标识
                  environment_variables:
                    type: object
                    description: 会话运行时注入的环境变量
                    additionalProperties:
                      type: string
                  vault_ids:
                    type: array
                    description: 绑定的 Vault ID 列表
                    items:
                      type: string
                  mcp_configs:
                    type: array
                    description: 会话级 MCP 请求头，未配置时为空数组
                    items:
                      type: object
                      properties:
                        mcp_server_name:
                          type: string
                          description: MCP Server 名称
                        headers:
                          type: object
                          description: 请求头键值对
                          additionalProperties:
                            type: string
              example:
                id: sesn_xxx
                type: session
                status: idle
                stop_reason:
                  type: requires_action
                  pending_batch_id: response_xxx:9f2c...
                  pending_call_ids:
                    - call_xxx
                agent:
                  id: agent_xxx
                  type: agent
                  version: 1
                  name: data-analyst
                  description: null
                  model:
                    id: qwen3.8-max
                  system: 你是数据分析专家，使用 pandas 处理 CSV 文件。
                  tools: []
                environment_id: env_xxx
                title: Q3 销售数据分析
                metadata:
                  biz_ticket_id: "1234"
                archived_at: null
                created_at: 2026-05-28T08:23:11Z
                updated_at: 2026-05-28T08:23:25Z
                request_id: xxx
                environment_variables:
                  API_BASE_URL: https://api.example.com
                  LOG_LEVEL: info
                vault_ids:
                  - vlt_xxx
                mcp_configs:
                  - mcp_server_name: weather
                    headers:
                      X-Tenant-Id: tenant-demo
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
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
