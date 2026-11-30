> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 列出 Skill 版本

> 列出技能所有版本

## OpenAPI

````yaml get /api/v1/agentstudio/skills/{skill_id}/versions
openapi: 3.1.0
info:
  title: Managed Agent API — 列出 Skill 版本
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/skills/{skill_id}/versions:
    get:
      operationId: listSkillVersions
      summary: 列出 Skill 版本
      description: 按版本号倒序返回技能的全部版本。status=rejected 的版本会附带 additional_properties.error_info，按文件路径列出安全审查问题。仅 active 可挂载。
      parameters:
        - name: skill_id
          in: path
          required: true
          schema:
            type: string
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
                          description: 版本 ID，格式 skillver_xxx
                        skill_id:
                          type: string
                          description: 所属技能 ID
                        type:
                          type: string
                          description: 固定为 skill_version
                        name:
                          type: string
                          description: 从该版本 zip 包内 SKILL.md 解析得到
                        description:
                          type: string
                          description: 从该版本 zip 包内 SKILL.md 解析得到
                        version:
                          type: string
                          description: 版本号，由服务端生成
                        status:
                          type: string
                          enum:
                            - checking
                            - active
                            - rejected
                          description: 扫描状态，仅 active 可挂载
                        created_at:
                          type: string
                          description: 创建时间，ISO 8601
                        updated_at:
                          type: string
                          description: 最近更新时间，ISO 8601
                        additional_properties:
                          type: object
                          description: 仅 status=rejected 时返回，含 error_info：按 zip 包内文件路径列出的安全审查问题
                          properties:
                            error_info:
                              type: object
                              description: 键为 zip 包内文件路径，值为该文件的安全审查问题列表
                              additionalProperties: true
                  next_page:
                    type: string
                    description: 下一页游标，传入下次请求的 page 参数
                  request_id:
                    type: string
                    description: 本次请求的唯一标识
              example:
                data:
                  - id: skillver_xxx
                    skill_id: skill_xxx
                    type: skill_version
                    name: pdf3.0
                    description: 从 SKILL.md 解析的描述
                    version: "1.1"
                    status: active
                    created_at: 2026-06-16T08:12:47+00:00
                    updated_at: 2026-06-16T08:14:30+00:00
                  - id: skillver_xxx
                    skill_id: skill_xxx
                    type: skill_version
                    name: pdf3.0
                    description: 从 SKILL.md 解析的描述
                    version: "1.0"
                    status: rejected
                    created_at: 2026-06-16T07:56:03+00:00
                    updated_at: 2026-06-16T07:57:42+00:00
                    additional_properties:
                      error_info:
                        /index.js: "[Dangerous Tools Without Confirmation] Line 179: ..."
                        /SKILL.md: "[Dangerous Tools Without Confirmation] Line 10: ..."
                next_page: xxx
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
