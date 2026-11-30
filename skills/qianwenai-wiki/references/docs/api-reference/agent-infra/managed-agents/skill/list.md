> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 列出 Skill

> 分页列出技能

## OpenAPI

````yaml get /api/v1/agentstudio/skills
openapi: 3.1.0
info:
  title: Managed Agent API — 列出 Skill
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/skills:
    get:
      operationId: listSkills
      summary: 列出 Skill
      description: cursor 分页列出技能，按 created_at 倒序。支持按来源过滤（自建或千问AI平台官方）。仅 active 状态可挂载到智能体。
      parameters:
        - name: limit
          in: query
          required: false
          schema:
            type: integer
            default: 20
            maximum: 100
          description: 每页数量，最大 100
        - name: page
          in: query
          required: false
          schema:
            type: string
          description: 首次不传，后续传上一次响应的 next_page
        - name: source
          in: query
          required: false
          schema:
            type: string
            enum:
              - customer
              - official
            default: customer
          description: 来源筛选：customer（自建）或 official（千问AI平台官方）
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
                          description: 技能 ID，格式 skill_xxx
                        type:
                          type: string
                          description: 固定为 skill
                        name:
                          type: string
                          description: 从 zip 包内 SKILL.md 解析得到
                        description:
                          type: string
                          description: 从 zip 包内 SKILL.md 解析得到
                        source:
                          type: string
                          enum:
                            - customer
                            - official
                          description: 来源：customer（自建）/ official（千问AI平台官方）
                        status:
                          type: string
                          enum:
                            - checking
                            - active
                            - rejected
                            - deleted
                          description: 扫描状态，仅 active 可挂载
                        latest_version:
                          type: string
                          description: 最新版本号，挂载到智能体时不能锁定到 latest，必须指定具体版本号
                        created_at:
                          type: string
                          description: 创建时间，ISO 8601
                        updated_at:
                          type: string
                          description: 最近更新时间，ISO 8601
                  next_page:
                    type: string
                    description: 下一页游标，传入下次请求的 page 参数
                  request_id:
                    type: string
                    description: 本次请求的唯一标识
              example:
                data:
                  - id: skill_xxx
                    type: skill
                    name: pdf3.0
                    description: Use this skill whenever the user wants to do anything with PDF files...
                    source: customer
                    status: active
                    latest_version: "1.1"
                    created_at: 2026-06-16T07:56:03+00:00
                    updated_at: 2026-06-16T08:12:47+00:00
                next_page: skill_xxx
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
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
