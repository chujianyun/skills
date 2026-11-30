> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 归档 Vault

> 归档指定的密钥库

## OpenAPI

````yaml post /api/v1/agentstudio/vaults/{vault_id}/archive
openapi: 3.1.0
info:
  title: Managed Agent API — 归档 Vault
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/vaults/{vault_id}/archive:
    post:
      operationId: archiveVault
      summary: 归档 Vault
      description: 软归档指定 Vault。归档后默认不出现在列表中，已绑定会话仍可使用其 Credential。
      parameters:
        - name: vault_id
          in: path
          required: true
          schema:
            type: string
          description: Vault ID，格式 vlt_xxx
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
                    description: 归档时间，已填入归档时间，ISO 8601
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
                archived_at: 2026-07-10T08:00:00Z
                created_at: 2026-06-20T10:00:00Z
                updated_at: 2026-07-10T08:00:00Z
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
