> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 下载 Skill

> 获取技能包下载 URL

## OpenAPI

````yaml get /api/v1/agentstudio/skills/{skill_id}/versions/{version}/content
openapi: 3.1.0
info:
  title: Managed Agent API — 下载 Skill 包
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/skills/{skill_id}/versions/{version}/content:
    get:
      operationId: downloadSkill
      summary: 下载 Skill 包
      description: 返回 OSS 预签名 URL（file_url），有效期 2 小时，可直接 GET 该 URL 拿到 zip 包内容。
      responses:
        "200":
          description: 成功
          content:
            application/json:
              schema:
                type: object
                properties:
                  skill_id:
                    type: string
                    description: 所属技能 ID
                  version:
                    type: string
                    description: 版本号
                  file_url:
                    type: string
                    description: OSS 预签名下载 URL，有效期 2 小时
                  request_id:
                    type: string
                    description: 本次请求的唯一标识
              example:
                skill_id: skill_xxx
                version: "1.0"
                file_url: https://<oss-bucket>.oss-cn-xxx.aliyuncs.com/...?Expires=...&Signature=...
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
        - name: version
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
