> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 列出 Deployment

> 分页列出业务空间下的部署

## OpenAPI

````yaml get /api/v1/agentstudio/deployments
openapi: 3.1.0
info:
  title: Managed Agent API — 列出 Deployment
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/deployments:
    get:
      operationId: listDeployments
      summary: 列出 Deployment
      description: 分页查询 Deployment 列表，支持按 Agent、状态、关键词等条件筛选。
      parameters:
        - name: agent_id
          in: query
          required: false
          schema:
            type: string
          description: 按 Agent ID 筛选
        - name: keyword
          in: query
          required: false
          schema:
            type: string
          description: 按 ID 或名称模糊搜索
        - name: status
          in: query
          required: false
          schema:
            type: string
            enum:
              - active
              - paused
          description: 按状态筛选
        - name: include_archived
          in: query
          required: false
          schema:
            type: boolean
            default: false
          description: 是否包含已归档的 Deployment
        - name: limit
          in: query
          required: false
          schema:
            type: integer
            default: 20
            maximum: 100
          description: 每页返回数量，最大 100
        - name: page
          in: query
          required: false
          schema:
            type: string
          description: 分页游标
        - name: created_at[gte]
          in: query
          required: false
          schema:
            type: string
          description: 创建时间下界，RFC 3339
        - name: created_at[lte]
          in: query
          required: false
          schema:
            type: string
          description: 创建时间上界，RFC 3339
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
                    items:
                      type: object
                      properties:
                        id:
                          type: string
                        type:
                          type: string
                        name:
                          type: string
                        description:
                          type: string
                        agent:
                          type: object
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
                              type: string
                            model:
                              type: string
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
                        environment_id:
                          type: string
                        schedule:
                          type: object
                          description: 定时触发配置
                          properties:
                            type:
                              type: string
                            expression:
                              type: string
                              description: Cron 表达式
                            timezone:
                              type: string
                              description: 时区
                            last_run_at:
                              type: string
                              nullable: true
                            next_run_at:
                              type: string
                              nullable: true
                        initial_events:
                          type: array
                          items:
                            type: object
                            additionalProperties: true
                        resources:
                          type: array
                          items:
                            type: object
                            properties:
                              type:
                                type: string
                                enum:
                                  - file
                              file_id:
                                type: string
                              mount_path:
                                type: string
                        vault_ids:
                          type: array
                          items:
                            type: string
                        metadata:
                          type: object
                          additionalProperties:
                            type: string
                        status:
                          type: string
                          enum:
                            - active
                            - paused
                        paused_reason:
                          type: object
                          description: 暂停原因，仅暂停状态时返回
                          nullable: true
                          additionalProperties: true
                        archived_at:
                          type: string
                          nullable: true
                        created_at:
                          type: string
                        updated_at:
                          type: string
                        request_id:
                          type: string
                        environment_variables:
                          type: object
                          description: 部署运行时注入的环境变量
                          additionalProperties:
                            type: string
                  next_page:
                    type: string
                    nullable: true
              example:
                data:
                  - id: depl_xxx
                    type: deployment
                    name: 每日订单汇总
                    status: active
                    agent:
                      id: agent_xxx
                      version: 12
                    environment_id: env_xxx
                    schedule:
                      type: cron
                      expression: 0 9 * * 1-5
                      timezone: Asia/Shanghai
                      last_run_at: null
                      next_run_at: 2026-07-28T01:00:00Z
                    initial_events: []
                    resources: []
                    vault_ids: []
                    metadata: {}
                    paused_reason: null
                    archived_at: null
                    created_at: 2026-07-28T01:00:00Z
                    updated_at: 2026-07-28T01:00:00Z
                    request_id: req_xxx
                    environment_variables:
                      API_BASE_URL: https://api.example.com
                      LOG_LEVEL: info
                next_page: null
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
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
