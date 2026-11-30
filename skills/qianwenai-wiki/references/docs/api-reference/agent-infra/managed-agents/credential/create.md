> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 创建 Credential

> 在密钥库中创建密钥

## OpenAPI

````yaml post /api/v1/agentstudio/vaults/{vault_id}/credentials
openapi: 3.1.0
info:
  title: Managed Agent API — 创建 Credential
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/vaults/{vault_id}/credentials:
    post:
      operationId: createCredential
      summary: 创建 Credential
      description: 在指定 Vault 中创建一个 Credential。auth 当前仅支持 environment_variable 类型。secret_value 等敏感值仅写入时传入，响应中不返回。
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
                $ref: "#/components/schemas/Credential"
              example:
                id: cred_xxx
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
                - auth
              properties:
                auth:
                  $ref: "#/components/schemas/CredentialAuthInput"
                display_name:
                  type: string
                  description: Credential 可读名称，最大 255 字符
                metadata:
                  type: object
                  description: 业务自定义键值对元数据
                  additionalProperties:
                    type: string
            example:
              display_name: 第三方 API 密钥
              auth:
                type: environment_variable
                secret_name: API_KEY
                secret_value: sk-xxxx
                networking:
                  allowed_hosts:
                    - api.example.com
                    - "*.example.com"
                injection_location:
                  header: true
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
  schemas:
    CredentialAuthInput:
      type: object
      description: 认证信息，固定为 environment_variable 类型。
      required:
        - type
        - secret_name
        - secret_value
        - networking
        - injection_location
      properties:
        type:
          type: string
          enum:
            - environment_variable
          description: 固定为 environment_variable
        secret_name:
          type: string
          description: 环境变量名称，需满足 ^[a-zA-Z][a-zA-Z0-9_]*$：以字母开头，仅支持字母、数字和下划线。创建后不可修改
        secret_value:
          type: string
          description: 环境变量值，仅写入时传入，响应中不返回
        networking:
          type: object
          description: 网络策略，限制只有发往指定域名的请求才会被替换为真实密钥
          required:
            - allowed_hosts
          properties:
            allowed_hosts:
              type: array
              items:
                type: string
              description: 允许替换真实密钥的域名列表，支持 *.example.com 通配子域，最多 10 个。填 * 对全部域名生效
              maxItems: 10
              example:
                - api.example.com
                - "*.example.com"
        injection_location:
          type: object
          description: 替换位置，标识密钥写入请求的位置。当前仅支持 Authorization 请求头，写入请求体暂不支持
          properties:
            header:
              type: boolean
              description: 是否写入 Authorization 请求头（Bearer 格式）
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
