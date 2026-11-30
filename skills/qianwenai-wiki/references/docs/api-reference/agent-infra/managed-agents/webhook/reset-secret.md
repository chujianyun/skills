> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 重置 Signing Secret

> 重置验签密钥

## OpenAPI

````yaml post /api/v1/agentstudio/webhook_endpoints/{id}/reset_secret
openapi: 3.1.0
info:
  title: Managed Agent API — 重置 Signing Secret
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/webhook_endpoints/{id}/reset_secret:
    post:
      operationId: resetWebhookSigningSecret
      summary: 重置 Signing Secret
      description: 重置 Webhook 的 Signing Secret。请求体为空。新的 Signing Secret 只在本次响应返回，后续投递使用重置后的 Secret 重新计算签名。
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: string
          description: Webhook ID，格式 wep_<ULID>
      responses:
        "200":
          description: 重置成功
          content:
            application/json:
              schema:
                type: object
                properties:
                  id:
                    type: string
                  signing_secret:
                    type: string
                    description: 新的验签密钥，格式 whsec_ 加标准 Base64 文本。仅在本次响应返回
                  updated_at:
                    type: string
                  request_id:
                    type: string
              example:
                id: wep_01JXX7YQGPRPV1BZXA35QE7WDP
                signing_secret: whsec_new_xxx
                updated_at: 2026-08-06T10:35:00Z
                request_id: 8e1d16e4
        "404":
          description: Webhook 不存在、已删除或 Secret 重置失败
          content:
            application/json:
              example:
                type: error
                request_id: 8e1d16e4
                error:
                  code: "11800005"
                  message: failed to reset webhook signing secret
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
