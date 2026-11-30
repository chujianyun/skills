> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 创建 Skill

> 上传技能包创建新技能

## OpenAPI

````yaml post /api/v1/agentstudio/skills
openapi: 3.1.0
info:
  title: Managed Agent API — 创建 Skill
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/skills:
    post:
      operationId: createSkill
      summary: 创建 Skill
      description: 从已上传的 zip 包创建技能。请求体仅含 file_id，name 与 description 由服务端从 zip 包内的 SKILL.md 解析得到。新建技能进入 checking 状态，扫描通过后变为 active，仅 active 可挂载到智能体；命中安全风险变为 rejected。挂载到智能体时不能锁定到 latest，必须指定具体版本号。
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
                  request_id:
                    type: string
                    description: 本次请求的唯一标识
              example:
                id: skill_xxx
                type: skill
                name: pdf3.0
                description: Use this skill whenever the user wants to do anything with PDF files...
                source: customer
                status: checking
                latest_version: "1.0"
                created_at: 2026-06-16T07:56:03Z
                updated_at: 2026-06-16T07:56:03Z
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
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required:
                - file_id
              properties:
                file_id:
                  type: string
                  description: 已上传的 zip 包文件 ID，对应文件须为 .zip 且通过审核；zip 包根目录须包含 SKILL.md
            example:
              file_id: file_xxx
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
