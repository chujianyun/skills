> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 删除 Credential

> 硬删除密钥

## OpenAPI

````yaml delete /api/v1/agentstudio/vaults/{vault_id}/credentials/{credential_id}
openapi: 3.1.0
info:
  title: Managed Agent API — 删除 Credential
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/vaults/{vault_id}/credentials/{credential_id}:
    delete:
      operationId: deleteCredential
      summary: 删除 Credential
      description: 永久删除指定 Credential，删除后不可恢复。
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
                    description: 已删除的 Credential ID
                  type:
                    type: string
                    description: 固定为 credential_deleted
                  request_id:
                    type: string
                    description: 请求唯一标识
              example:
                id: cred_xxx
                type: credential_deleted
                request_id: req_xxx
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
        - name: credential_id
          in: path
          required: true
          schema:
            type: string
          description: Credential ID，格式 cred_xxx
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
