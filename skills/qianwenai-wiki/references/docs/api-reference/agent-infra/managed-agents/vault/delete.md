> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 删除 Vault

> 硬删除密钥库

## OpenAPI

````yaml delete /api/v1/agentstudio/vaults/{vault_id}
openapi: 3.1.0
info:
  title: Managed Agent API — 删除 Vault
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/vaults/{vault_id}:
    delete:
      operationId: deleteVault
      summary: 删除 Vault
      description: 软删除指定 Vault，操作不可恢复。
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
                    description: 已删除的 Vault ID
                  type:
                    type: string
                    description: 固定为 vault_deleted
              example:
                id: vlt_xxx
                type: vault_deleted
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
