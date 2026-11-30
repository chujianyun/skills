> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 创建 Vault

> 创建一个密钥库

## OpenAPI

````yaml post /api/v1/agentstudio/vaults
openapi: 3.1.0
info:
  title: Managed Agent API — 创建 Vault
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/vaults:
    post:
      operationId: createVault
      summary: 创建 Vault
      description: 创建一个 Vault，用于集中存储和管理 Credential。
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
                    description: Vault ID，格式 vlt_xxx
                  type:
                    type: string
                    description: 固定为 vault
                  display_name:
                    type: string
                    description: Vault 可读名称
                  metadata:
                    type: object
                    description: 业务自定义键值对
                    additionalProperties:
                      type: string
                  archived_at:
                    type: string
                    nullable: true
                    description: 归档时间，未归档时为 null
                  created_at:
                    type: string
                    description: 创建时间，ISO 8601
                  updated_at:
                    type: string
                    description: 最近更新时间，ISO 8601
              example:
                id: vlt_xxx
                type: vault
                display_name: 生产环境密钥箱
                metadata:
                  environment: production
                archived_at: null
                created_at: 2026-06-20T10:00:00Z
                updated_at: 2026-06-20T10:00:00Z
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
                - display_name
              properties:
                display_name:
                  type: string
                  description: Vault 的可读名称，1-255 字符
                metadata:
                  type: object
                  description: 业务自定义键值对元数据
                  additionalProperties:
                    type: string
            example:
              display_name: 生产环境密钥箱
              metadata:
                environment: production
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
