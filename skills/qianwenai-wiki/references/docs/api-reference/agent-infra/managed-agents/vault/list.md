> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 列出 Vault

> 分页列出密钥库

## OpenAPI

````yaml get /api/v1/agentstudio/vaults
openapi: 3.1.0
info:
  title: Managed Agent API — 列出 Vault
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/vaults:
    get:
      operationId: listVaults
      summary: 列出 Vault
      description: 分页列出业务空间下的 Vault，默认不包含已归档项。
      parameters:
        - name: include_archived
          in: query
          required: false
          schema:
            type: boolean
            default: false
          description: 是否包含已归档 Vault，默认 false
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
          description: 分页游标，取自上一页响应的 next_page 值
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
                    description: Vault 对象数组
                    items:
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
                  next_page:
                    type: string
                    nullable: true
                    description: 下一页游标；无更多数据时为 null
              example:
                data:
                  - id: vlt_xxx
                    type: vault
                    display_name: 生产环境密钥箱
                    metadata:
                      environment: production
                    archived_at: null
                    created_at: 2026-06-20T10:00:00Z
                    updated_at: 2026-06-20T10:00:00Z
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
````
