> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 归档 Session

> 归档会话

## OpenAPI

````yaml post /api/v1/agentstudio/sessions/{session_id}/archive
openapi: 3.1.0
info:
  title: Managed Agent API — 归档 Session
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sessions/{session_id}/archive:
    post:
      operationId: archiveSession
      summary: 归档 Session
      description: 归档会话：status 置为 terminated 终态，archived_at 填入归档时间，事件历史仍可查询。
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
                    description: 会话 ID
                  type:
                    type: string
                    description: 固定为 session
                  status:
                    type: string
                    enum:
                      - idle
                      - running
                      - terminated
                    description: 归档后置为 terminated（终态）
                  agent:
                    type: object
                    description: 智能体配置快照
                    properties:
                      id:
                        type: string
                      type:
                        type: string
                      version:
                        type: integer
                      name:
                        type: string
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
                    description: 业务元数据
                    additionalProperties:
                      type: string
                  archived_at:
                    type: string
                    description: 归档时间，ISO 8601；归档接口返回的对象中该字段一定非空
                  created_at:
                    type: string
                    description: 创建时间，ISO 8601
                  updated_at:
                    type: string
                    description: 最近更新时间，ISO 8601
                  request_id:
                    type: string
                    description: 本次请求的唯一标识
              example:
                id: sesn_xxx
                type: session
                status: terminated
                agent:
                  id: agent_xxx
                  type: agent
                  version: 1
                  name: data-analyst
                  model:
                    id: qwen3.8-max
                  system: 你是数据分析专家，使用 pandas 处理 CSV 文件。
                  tools: []
                environment_id: env_xxx
                title: Q3 销售数据分析
                metadata:
                  biz_ticket_id: "1234"
                archived_at: 2026-05-28T11:00:00Z
                created_at: 2026-05-28T08:23:11Z
                updated_at: 2026-05-28T11:00:00Z
                request_id: xxx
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
