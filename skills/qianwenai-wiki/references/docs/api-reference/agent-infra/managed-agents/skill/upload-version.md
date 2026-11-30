> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 上传 Skill 新版本

> 上传技能包新版本

## OpenAPI

````yaml post /api/v1/agentstudio/skills/{skill_id}/versions
openapi: 3.1.0
info:
  title: Managed Agent API — 上传 Skill 新版本
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/skills/{skill_id}/versions:
    post:
      operationId: uploadSkillVersion
      summary: 上传 Skill 新版本
      description: 为已有技能上传新版本的 zip 包。请求体仅含 file_id，版本号由服务端生成；新版本同样需经过安全扫描，仅 active 可挂载；已挂载旧版本的智能体不受影响。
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
              example:
                id: skillver_xxx
                skill_id: skill_xxx
                type: skill_version
                name: pdf3.0
                description: 从 SKILL.md 解析的描述
                version: "1.1"
                status: checking
                created_at: 2026-06-15T08:23:11.456+00:00
                updated_at: 2026-06-15T08:23:11.456+00:00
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
                  description: 已上传的新版本 zip 包文件 ID
            example:
              file_id: file_xxx
      parameters:
        - name: skill_id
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
