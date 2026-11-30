> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 创建 Session

> 启动一个新会话

## OpenAPI

````yaml post /api/v1/agentstudio/sessions
openapi: 3.1.0
info:
  title: Managed Agent API — 创建 Session
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sessions:
    post:
      operationId: createSession
      summary: 创建 Session
      description: 创建一个会话实例：绑定智能体与运行环境。会话创建时拍摄智能体当时最新版本的完整快照；agent 对象可锁定版本并按需建立会话级覆盖，mcp_configs 注入会话级 MCP 请求头。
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
                    description: 会话状态：idle / running / terminated。新建会话为 idle
                  agent:
                    type: object
                    description: 智能体配置完整快照，含 id/version/name/model/system/tools 等；会话级覆盖已并入快照。本响应不含 mcp_configs，可通过获取 Session 接口查询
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
                  resources:
                    type: array
                    description: 挂载的文件列表。文件为副本挂载
                    items:
                      type: object
                      description: 文件挂载
                      properties:
                        id:
                          type: string
                          description: 资源 ID
                        type:
                          type: string
                          enum:
                            - file
                        file_id:
                          type: string
                          description: 内部副本 ID
                        mount_path:
                          type: string
                          description: 含前缀的完整路径
                        created_at:
                          type: string
                        updated_at:
                          type: string
                  metadata:
                    type: object
                    description: 业务自定义键值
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
              example:
                id: sesn_xxx
                type: session
                status: idle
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
                resources:
                  - id: sesrsc_xxx
                    type: file
                    file_id: file_xxx
                    mount_path: /mnt/session/uploads/workspace/data.csv
                    created_at: 2026-05-28T08:23:11Z
                    updated_at: 2026-05-28T08:23:11Z
                metadata:
                  biz_ticket_id: "1234"
                archived_at: null
                created_at: 2026-05-28T08:23:11Z
                updated_at: 2026-05-28T08:23:11Z
                request_id: xxx
                environment_variables:
                  API_BASE_URL: https://api.example.com
                  LOG_LEVEL: info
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
                - agent
                - environment_id
              properties:
                agent:
                  type: object
                  description: 绑定的智能体引用对象。可仅引用智能体，也可锁定版本并按需建立会话级覆盖（system / tools / mcp_servers / skills），覆盖仅作用于本会话，不改动智能体本身
                  properties:
                    type:
                      type: string
                      enum:
                        - agent
                        - agent_with_overrides
                      description: agent（仅引用智能体）| agent_with_overrides（引用智能体并建立会话级覆盖）
                    id:
                      type: string
                      description: 智能体 ID
                    version:
                      type: integer
                      description: 锁定的智能体版本号，省略时使用当前最新版本；版本不存在时返回 not_found
                    system:
                      type:
                        - string
                        - "null"
                      description: 覆盖系统提示词。省略继承智能体源配置；null 不建立覆盖；空字符串明确使用空提示词
                    tools:
                      type:
                        - array
                        - "null"
                      description: 覆盖工具包配置，结构与创建智能体的 tools 一致。省略继承源配置；null 不建立覆盖；空数组明确覆盖为空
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
                            description: 工具包默认配置，作为该工具包下全部工具的默认开关与默认审批策略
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
                            description: 当前工具包中单个工具的启用和审批策略配置；逐工具配置覆盖 default_config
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
                          mcp_server_name:
                            type: string
                            description: mcp_toolkit 类型必填，对应的 MCP Server 名称。MCP 工具的审批策略配置在本工具项的 default_config / configs 中，不在 mcp_servers[] 中设置
                    mcp_servers:
                      type:
                        - array
                        - "null"
                      description: 覆盖挂载的 MCP Server 列表。省略继承源配置；null 不建立覆盖；空数组明确覆盖为空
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
                    skills:
                      type:
                        - array
                        - "null"
                      description: 覆盖挂载的技能列表。省略继承源配置；null 不建立覆盖；空数组明确覆盖为空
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
                  required:
                    - id
                environment_id:
                  type: string
                  description: 绑定的运行环境 ID。环境配置预装包时创建后可能需要预热，准备中的环境不可被会话绑定（返回 invalid_parameter），需等待预热完成
                title:
                  type: string
                  description: 会话标题，便于在列表中辨识
                resources:
                  type: array
                  description: 创建时挂载的文件列表。文件挂载后以副本形式进入会话沙箱
                  items:
                    type: object
                    description: 文件挂载
                    properties:
                      type:
                        type: string
                        enum:
                          - file
                      file_id:
                        type: string
                        description: 已上传的文件 ID
                      mount_path:
                        type: string
                        description: 挂载路径，必须以 /uploads/ 开头，实际路径会加上 /mnt/session 前缀
                    required:
                      - type
                      - file_id
                      - mount_path
                vault_ids:
                  type: array
                  description: Vault ID 列表。将指定 Vault 中的 Credential 注入会话运行环境，使智能体可访问对应密钥
                  items:
                    type: string
                metadata:
                  type: object
                  description: 业务自定义键值，不影响模型行为
                  additionalProperties:
                    type: string
                environment_variables:
                  type: object
                  description: 会话运行时注入的环境变量，字符串键值对，沙箱代码中可直接按名读取
                  additionalProperties:
                    type: string
                mcp_configs:
                  type: array
                  description: 会话级 MCP 请求头，独立于 agent 字段。对指定 MCP Server 的全部出网请求注入自定义 Header；省略时为空数组。传入不存在的 MCP Server 名称不报错，运行时该配置不生效。接入方法与示例见[自定义 MCP 与 Skills](/agent-infra/managed-agents/best-practices/custom-mcp-skills#动态传入-mcp-鉴权-header)
                  items:
                    type: object
                    properties:
                      mcp_server_name:
                        type: string
                        description: MCP Server 名称
                      headers:
                        type: object
                        description: 请求头键值对，key 与 value 均为字符串
                        additionalProperties:
                          type: string
                    required:
                      - mcp_server_name
                      - headers
            example:
              agent:
                type: agent_with_overrides
                id: agent_xxx
                system: 你是本会话专用的数据分析助手。
                tools: []
                mcp_servers: []
                skills: []
              environment_id: env_xxx
              title: Q3 销售数据分析
              resources:
                - type: file
                  file_id: file_xxx
                  mount_path: /uploads/workspace/data.csv
              vault_ids:
                - vlt_xxx
              metadata:
                biz_ticket_id: "1234"
              environment_variables:
                API_BASE_URL: https://api.example.com
                LOG_LEVEL: info
              mcp_configs:
                - mcp_server_name: weather
                  headers:
                    X-Tenant-Id: tenant-demo
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
