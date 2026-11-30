> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 更新 Vault

> 更新密钥库信息

## OpenAPI

````yaml post /api/v1/agentstudio/vaults/{vault_id}
openapi: 3.1.0
info:
  title: Managed Agent API — 更新 Vault
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/vaults/{vault_id}:
    post:
      operationId: updateVault
      summary: 更新 Vault
      description: 使用补丁语义更新 Vault 的名称或元数据。display_name 和 metadata 至少提供一个。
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
                display_name: 生产环境密钥箱（已更名）
                metadata:
                  environment: production
                archived_at: null
                created_at: 2026-06-20T10:00:00Z
                updated_at: 2026-07-01T14:30:00Z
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
              description: display_name 和 metadata 至少提供一个。
              properties:
                display_name:
                  type: string
                  description: 新的可读名称，1-255 字符
                metadata:
                  type: object
                  description: 补丁语义：键设为字符串则追加或覆盖，设为 null 则删除该键
                  additionalProperties:
                    type: string
            example:
              display_name: 生产环境密钥箱（已更名）
              metadata:
                environment: production
                deprecated_key: null
      parameters:
        - name: vault_id
          in: path
          required: true
          schema:
            type: string
          description: Vault ID，格式 vlt_xxx
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
