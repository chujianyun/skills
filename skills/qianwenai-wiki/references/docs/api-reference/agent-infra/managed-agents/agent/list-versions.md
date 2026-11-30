> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 列出 Agent 版本

> 分页列出 Agent 的所有历史版本

## OpenAPI

````yaml get /api/v1/agentstudio/agents/{agent_id}/versions
openapi: 3.1.0
info:
  title: Managed Agent API — 列出 Agent 版本
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/agents/{agent_id}/versions:
    get:
      operationId: listAgentVersions
      summary: 列出 Agent 版本
      description: 分页列出某智能体的全部历史版本，按版本号倒序返回。会话创建时锁定当时 version，会话详情中也会嵌入该版本的完整智能体快照。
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
                    description: Agent 对象数组，每项为一个历史版本快照，按版本号倒序排列
                    items:
                      type: object
                      properties:
                        id:
                          type: string
                          description: 智能体 ID（所有版本相同）
                        type:
                          type: string
                          description: 固定为 agent
                        version:
                          type: integer
                          description: 该版本号；按版本号倒序返回
                        name:
                          type: string
                          description: 该版本快照中的名称
                        description:
                          type: string
                          description: 该版本快照中的用途说明
                        model:
                          type: object
                          description: 该版本快照中的模型配置
                          properties:
                            id:
                              type: string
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
                          description: 该版本快照中的系统提示词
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
                          description: 该版本快照中的工具包列表
                        mcp_servers:
                          type: array
                          items:
                            type: object
                            properties:
                              type:
                                type: string
                                enum:
                                  - official
                                  - customer
                                description: MCP Server 类型
                              name:
                                type: string
                                description: MCP Server 名称
                          description: 该版本快照中的 MCP Server 引用列表
                        skills:
                          type: array
                          items:
                            type: object
                            properties:
                              type:
                                type: string
                                enum:
                                  - official
                                  - customer
                                description: 技能类型
                              skill_id:
                                type: string
                                description: 技能 ID
                              version:
                                type: string
                                description: 技能版本号
                          description: 该版本快照中的挂载技能列表
                        multiagent:
                          type: object
                          description: 多智能体协作配置。不传或为空表示单智能体
                          properties:
                            type:
                              type: string
                              enum:
                                - coordinator
                              description: 协作拓扑类型，当前仅支持 coordinator
                            agents:
                              type: array
                              description: 编队条目列表，1-20 个。传空数组表示清空编队
                              items:
                                type: object
                                properties:
                                  type:
                                    type: string
                                    enum:
                                      - agent
                                      - self
                                    description: 条目类型：agent（引用另一个 Agent）或 self（coordinator 自身，编队中最多一个）
                                  id:
                                    type: string
                                    description: 被引用的智能体 ID，type=agent 时必填（最长 64 字符）；type=self 时不可传
                                  version:
                                    type: integer
                                    description: 被引用的智能体版本号，type=agent 时可选（>=1，不传取最新）；type=self 时不可传
                        metadata:
                          type: object
                          description: 该版本快照中的业务元数据
                          additionalProperties:
                            type: string
                        archived_at:
                          type: string
                          nullable: true
                          description: 归档时间，未归档时为 null
                        created_at:
                          type: string
                          description: 该版本的创建时间，ISO 8601
                        updated_at:
                          type: string
                          description: 该版本的更新时间，ISO 8601
                        workspace_id:
                          type: string
                          description: 所属业务空间 ID
                  next_page:
                    type: string
                    nullable: true
                    description: 下一页游标，无更多数据时为 null
                  request_id:
                    type: string
                    description: 本次请求的唯一标识
              example:
                data:
                  - id: agent_xxx
                    type: agent
                    version: 2
                    name: data-analyst
                    description: 数据分析助手
                    model:
                      id: qwen3.8-max
                    system: 你是资深数据分析师，输出结论时附带置信度。
                    tools: []
                    mcp_servers: []
                    skills: []
                    multiagent:
                      type: coordinator
                      agents:
                        - type: self
                        - type: agent
                          id: agent_researcher
                          version: 3
                    metadata:
                      team: data
                    created_at: 2026-05-28T17:10:02.789+08:00
                    updated_at: 2026-05-28T17:10:02.789+08:00
                    archived_at: null
                    workspace_id: ws_xxx
                  - id: agent_xxx
                    type: agent
                    version: 1
                    name: data-analyst
                    description: 数据分析助手
                    model:
                      id: qwen3.8-max
                    system: 你是数据分析专家，使用 pandas 处理 CSV 文件。
                    tools: []
                    mcp_servers: []
                    skills: []
                    multiagent:
                      type: coordinator
                      agents:
                        - type: self
                    metadata:
                      team: data
                    created_at: 2026-05-28T16:23:11.456+08:00
                    updated_at: 2026-05-28T16:23:11.456+08:00
                    archived_at: null
                    workspace_id: ws_xxx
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
        - name: agent_id
          in: path
          required: true
          schema:
            type: string
        - name: limit
          in: query
          required: false
          schema:
            type: integer
          description: 单页条数，默认 20，最大 100
        - name: page
          in: query
          required: false
          schema:
            type: string
          description: 分页游标。首次不传，后续传上一次响应的 next_page 翻下一页
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
