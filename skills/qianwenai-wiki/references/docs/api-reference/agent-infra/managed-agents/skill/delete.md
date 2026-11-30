> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 删除 Skill

> 硬删除技能

## OpenAPI

````yaml delete /api/v1/agentstudio/skills/{skill_id}
openapi: 3.1.0
info:
  title: Managed Agent API — 删除 Skill
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/skills/{skill_id}:
    delete:
      operationId: deleteSkill
      summary: 删除 Skill
      description: 删除技能及全部版本，不可再挂载到新智能体。已挂载旧版本的智能体仍可正常使用，会话历史不受影响。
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
                    description: 被删除的技能 ID
                  type:
                    type: string
                    description: 固定为 skill_deleted
                  request_id:
                    type: string
                    description: 本次请求的唯一标识
              example:
                id: skill_xxx
                type: skill_deleted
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
