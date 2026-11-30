> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 创建 Agent

> 创建一个新的智能体

## OpenAPI

````yaml post /api/v1/agentstudio/agents
openapi: 3.1.0
info:
  title: Managed Agent API — 创建 Agent
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/agents:
    post:
      operationId: createAgent
      summary: 创建 Agent
      description: 创建一个智能体。请求体包含模型、系统提示词、工具包与技能配置；响应返回完整的 Agent 对象，初始 version 为 1。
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
                    description: 智能体 ID，格式 agent_<ULID>
                  type:
                    type: string
                    description: 固定为 agent
                  version:
                    type: integer
                    description: 当前版本号，每次更新自动递增；会话创建时锁定该值
                  name:
                    type: string
                    description: 智能体名称
                  description:
                    type: string
                    description: 智能体用途说明
                  model:
                    type: object
                    description: 模型配置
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
                    description: 系统提示词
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
                          description: 工具包默认配置，作为该工具包下所有工具的默认开关与默认审批策略
                          properties:
                            enabled:
                              type: boolean
                              description: 是否默认启用该工具包下的工具
                            permission_policy:
                              type: object
                              description: 该工具包的默认审批策略。省略时等价于 always_allow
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
                                description: 当前工具包内的工具名称（内置工具如 bash / read / write / search_knowledgebases；MCP 工具使用其工具名称）
                              enabled:
                                type: boolean
                                description: 是否启用该工具
                              params:
                                type: object
                                description: 工具专属参数。启用 search_knowledgebases 时，必须提供非空的 knowledge_application_id；缺少或为空时创建 Agent 返回 400
                                properties:
                                  knowledge_application_id:
                                    type: string
                                    minLength: 1
                                    description: 知识检索服务 ID，形如 aid-...；不是单个知识库 ID
                              permission_policy:
                                type: object
                                description: 单个工具的审批策略，覆盖 default_config 中的同名配置。省略时沿用 default_config，二者都省略时等价于 always_allow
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
                          description: mcp_toolkit 类型对应的 MCP Server 名称。MCP 工具的审批策略同样配置在本工具项（tools[].type=mcp_toolkit）的 default_config / configs 中，不在 mcp_servers[] 中设置
                    description: 工具包列表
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
                    description: MCP Server 引用列表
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
                    description: 挂载技能列表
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
                    description: 业务自定义键值，不影响模型行为
                    additionalProperties:
                      type: string
                  archived_at:
                    type: string
                    nullable: true
                    description: 归档时间，未归档时为 null
                  created_at:
                    type: string
                    description: 创建时间，ISO 8601
                  updated_at:
                    type: string
                    description: 最近更新时间，ISO 8601
                  workspace_id:
                    type: string
                    description: 所属业务空间 ID
                  request_id:
                    type: string
                    description: 本次请求的唯一标识，排查问题时附带
              example:
                id: agent_xxx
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
                    - type: agent
                      id: agent_researcher
                      version: 3
                metadata:
                  team: data
                created_at: 2026-05-28T16:23:11.456+08:00
                updated_at: 2026-05-28T16:23:11.456+08:00
                archived_at: null
                workspace_id: ws_xxx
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
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required:
                - name
                - model
              properties:
                name:
                  type: string
                  description: 智能体名称，用于在控制台与列表中辨识
                description:
                  type: string
                  description: 智能体用途说明
                model:
                  type: object
                  required:
                    - id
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
                  description: 模型配置，id 必填，可选 enable_thinking、temperature、max_tokens、thinking_budget
                system:
                  type: string
                  description: 系统提示词，定义角色与行为约束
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
                        description: 工具包默认配置，作为该工具包下所有工具的默认开关与默认审批策略
                        properties:
                          enabled:
                            type: boolean
                            description: 是否默认启用该工具包下的工具
                          permission_policy:
                            type: object
                            description: 该工具包的默认审批策略。省略时等价于 always_allow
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
                              description: 当前工具包内的工具名称（内置工具如 bash / read / write / search_knowledgebases；MCP 工具使用其工具名称）
                            enabled:
                              type: boolean
                              description: 是否启用该工具
                            params:
                              type: object
                              description: 工具专属参数。启用 search_knowledgebases 时包含 knowledge_application_id
                              properties:
                                knowledge_application_id:
                                  type: string
                                  minLength: 1
                                  description: 知识检索服务 ID，形如 aid-...；不是单个知识库 ID
                            permission_policy:
                              type: object
                              description: 单个工具的审批策略，覆盖 default_config 中的同名配置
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
                        description: mcp_toolkit 类型必填，对应的 MCP Server 名称。MCP 工具的审批策略配置在本工具项的 default_config / configs 中，不在 mcp_servers[] 中设置
                  description: 工具包列表，按类型分组。每项含 type（builtin_toolkit | mcp_toolkit）、default_config、configs，MCP 类还需 mcp_server_name。builtin_toolkit 至多一项，mcp_toolkit 可多项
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
                        description: MCP Server 名称，在千问AI平台控制台「MCP 管理」菜单的服务卡片上查看（自定义服务在创建时指定）
                  description: MCP Server 引用列表，每项含 type（official | customer）与 name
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
                        description: 技能 ID，在千问AI平台控制台「技能管理」菜单的技能详情页查看
                      version:
                        type: string
                        description: 技能版本号，必须锁定到具体版本号
                  description: 挂载的技能列表，每项含 type（official | customer）、skill_id 与 version（必须锁定到具体版本号）
                multiagent:
                  type: object
                  description: 多智能体协作配置。不传或为空表示单智能体；配置后该智能体作为 coordinator 编排编队成员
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
                  description: 业务自定义键值，不影响模型行为
                  additionalProperties:
                    type: string
            example:
              name: data-analyst
              description: 数据分析助手
              model:
                id: qwen3.8-max
              system: 你是数据分析专家，使用 pandas 处理 CSV 文件。
              tools:
                - type: builtin_toolkit
                  default_config:
                    enabled: true
                    permission_policy:
                      type: always_allow
                  configs:
                    - name: bash
                      enabled: true
                      permission_policy:
                        type: always_ask
                    - name: read
                      enabled: true
                    - name: write
                      enabled: true
              mcp_servers: []
              skills:
                - type: customer
                  skill_id: skill_xxx
                  version: "1.0"
              multiagent:
                type: coordinator
                agents:
                  - type: self
                  - type: agent
                    id: agent_researcher
                    version: 3
              metadata:
                team: data
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
