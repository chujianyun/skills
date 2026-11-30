> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 删除 Environment

> 硬删除环境

## OpenAPI

````yaml delete /api/v1/agentstudio/environments/{environment_id}
openapi: 3.1.0
info:
  title: Managed Agent API — 删除环境
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/environments/{environment_id}:
    delete:
      operationId: deleteEnvironment
      summary: 删除 Environment
      description: 硬删除：环境配置一并清除，不可恢复。若需保留配置请改用归档接口。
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
                    description: 被删除的环境 ID
                  type:
                    type: string
                    description: 固定为 environment_deleted
                  request_id:
                    type: string
                    description: 本次请求的唯一标识
              example:
                id: env_xxx
                type: environment_deleted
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
        - name: environment_id
          in: path
          required: true
          description: 环境 ID
          schema:
            type: string
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
