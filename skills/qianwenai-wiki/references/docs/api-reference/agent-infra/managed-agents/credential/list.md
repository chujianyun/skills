> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 列出 Credential

> 分页列出密钥

## OpenAPI

````yaml get /api/v1/agentstudio/vaults/{vault_id}/credentials
openapi: 3.1.0
info:
  title: Managed Agent API — 列出 Credential
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/vaults/{vault_id}/credentials:
    get:
      operationId: listCredentials
      summary: 列出 Credential
      description: 分页列出指定 Vault 下的全部 Credential。
      parameters:
        - name: vault_id
          in: path
          required: true
          schema:
            type: string
          description: Vault ID，格式 vlt_xxx
        - name: include_archived
          in: query
          required: false
          schema:
            type: boolean
            default: false
          description: 是否包含已归档的 Credential，默认 false
        - name: limit
          in: query
          required: false
          schema:
            type: integer
            default: 20
            maximum: 100
          description: 每页返回数量，默认 20，最大 100
        - name: page
          in: query
          required: false
          schema:
            type: string
          description: 分页游标，从上一次响应的 next_page 获取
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
                    description: Credential 对象数组
                    items:
                      $ref: "#/components/schemas/Credential"
                  next_page:
                    type:
                      - string
                      - "null"
                    description: 下一页游标，无更多数据时为 null
              example:
                data:
                  - id: cred_xxx
                    type: credential
                    vault_id: vlt_xxx
                    display_name: 第三方 API 密钥
                    auth:
                      type: environment_variable
                      secret_name: API_KEY
                      networking:
                        allowed_hosts:
                          - api.example.com
                          - "*.example.com"
                      injection_location:
                        header: true
                    metadata: {}
                    archived_at: null
                    created_at: 2026-07-10T08:00:00Z
                    updated_at: 2026-07-10T08:00:00Z
                    request_id: req_xxx
                next_page: null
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
  schemas:
    CredentialAuth:
      type: object
      description: 认证信息，敏感值已脱敏（如 secret_value 不返回）。
      properties:
        type:
          type: string
          enum:
            - environment_variable
          description: 认证类型，当前仅支持 environment_variable
        secret_name:
          type: string
          description: 环境变量名称，格式 ^[a-zA-Z][a-zA-Z0-9_]*$
        networking:
          type: object
          description: 网络策略
          properties:
            allowed_hosts:
              type: array
              items:
                type: string
              description: 允许替换真实密钥的域名列表
        injection_location:
          type: object
          description: 替换位置。当前仅支持 Authorization 请求头，写入请求体暂不支持
          properties:
            header:
              type: boolean
    Credential:
      type: object
      description: Credential 对象。
      properties:
        id:
          type: string
          description: Credential ID，格式 cred_xxx
        type:
          type: string
          description: 固定为 credential
        vault_id:
          type: string
          description: 所属 Vault ID
        display_name:
          type: string
          description: Credential 可读名称
        auth:
          $ref: "#/components/schemas/CredentialAuth"
        metadata:
          type: object
          description: 业务自定义键值对
          additionalProperties:
            type: string
        archived_at:
          type:
            - string
            - "null"
          description: 归档时间，未归档时为 null
        created_at:
          type: string
          description: 创建时间，ISO 8601
        updated_at:
          type: string
          description: 最近更新时间，ISO 8601
        request_id:
          type: string
          description: 请求唯一标识
````
