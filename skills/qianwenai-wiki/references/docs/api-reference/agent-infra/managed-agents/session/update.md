> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 更新 Session

> 更新会话元数据

## OpenAPI

````yaml post /api/v1/agentstudio/sessions/{session_id}
openapi: 3.1.0
info:
  title: Managed Agent API — 更新 Session
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sessions/{session_id}:
    post:
      operationId: updateSession
      summary: 更新 Session
      description: 更新会话：title、metadata、environment_variables、vault_ids、会话级 Agent 配置（agent patch）与会话级 MCP 请求头（mcp_configs）。数组与对象字段整体替换，空值清空。会话更新是唯一会触发 session.updated 事件的操作。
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
                    description: 当前会话状态（更新不改变状态）
                  title:
                    type: string
                    description: 请求体覆盖后的新值
                  metadata:
                    type: object
                    description: 请求体覆盖后的新值
                    additionalProperties:
                      type: string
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
                  agent:
                    type: object
                    description: 更新后的智能体配置快照，会话级覆盖已并入。结构与创建 Session 响应的 agent 一致
                  vault_ids:
                    type: array
                    description: 更新后的 Vault 绑定
                    items:
                      type: string
                  mcp_configs:
                    type: array
                    description: 更新后的会话级 MCP 请求头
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
                title: Q3 销售复盘
                metadata:
                  biz_ticket_id: "1234"
                  status: done
                updated_at: 2026-05-28T09:30:00Z
                request_id: xxx
                environment_variables:
                  API_BASE_URL: https://api.example.com
                  LOG_LEVEL: info
                agent:
                  id: agent_xxx
                  type: agent
                  version: 1
                  name: data-analyst
                  system: 你是本会话专用的项目分析助手。
                  tools: []
                  mcp_servers: []
                  skills: []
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
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                title:
                  type: string
                  description: 会话标题
                metadata:
                  type: object
                  description: 业务自定义键值。整体替换元数据；省略保持原值，null 不执行更新。嵌套与数量限制同创建时
                  additionalProperties:
                    type: string
                environment_variables:
                  type: object
                  description: 会话运行时注入的环境变量，字符串键值对，沙箱代码中可直接按名读取。整体替换；空对象清空，省略保持原值
                  additionalProperties:
                    type: string
                vault_ids:
                  type: array
                  description: 整体替换 Vault 绑定；空数组清空，省略保持原值
                  items:
                    type: string
                agent:
                  type: object
                  description: 会话级 Agent 配置 patch，只能携带 system / tools / mcp_servers / skills 四个覆盖字段，携带其他字段（如 type / id / version / model）返回 invalid_parameter。子字段语义：省略保留已有覆盖；null 删除该字段覆盖并重新继承智能体源配置；空数组明确覆盖为空；空字符串（仅 system）明确使用空提示词。更新仅影响本会话快照，不改动智能体本身
                  properties:
                    system:
                      type:
                        - string
                        - "null"
                      description: 覆盖系统提示词
                    tools:
                      type:
                        - array
                        - "null"
                      description: 覆盖工具包配置，结构与创建智能体的 tools 一致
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
                      description: 覆盖挂载的 MCP Server 列表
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
                      description: 覆盖挂载的技能列表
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
                mcp_configs:
                  type: array
                  description: 整体替换会话级 MCP 请求头；空数组清空，省略保持原值，null 非法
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
              title: Q3 销售复盘
              metadata:
                biz_ticket_id: "1234"
                status: done
              environment_variables:
                API_BASE_URL: https://api.example.com
                LOG_LEVEL: info
              vault_ids:
                - vlt_xxx
              agent:
                system: 你是本会话专用的项目分析助手。
                skills: []
              mcp_configs:
                - mcp_server_name: weather
                  headers:
                    X-Tenant-Id: tenant-demo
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
