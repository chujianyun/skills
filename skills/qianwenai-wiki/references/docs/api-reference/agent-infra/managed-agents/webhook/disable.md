> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 禁用 Webhook

> 手动禁用 Webhook

## OpenAPI

````yaml post /api/v1/agentstudio/webhook_endpoints/{id}/disable
openapi: 3.1.0
info:
  title: Managed Agent API — 禁用 Webhook
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/webhook_endpoints/{id}/disable:
    post:
      operationId: disableWebhookEndpoint
      summary: 禁用 Webhook
      description: 手动禁用 Webhook。请求体为空。禁用后不再投递新的事件，已产生但尚未投递的事件会被取消。
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: string
          description: Webhook ID，格式 wep_<ULID>
      responses:
        "200":
          description: 禁用成功
          content:
            application/json:
              schema:
                type: object
                properties:
                  id:
                    type: string
                  description:
                    type:
                      - string
                      - "null"
                  url:
                    type: string
                  events:
                    type: array
                    items:
                      type: string
                  status:
                    type: string
                    enum:
                      - ACTIVE
                      - DISABLED
                    description: 禁用后为 DISABLED
                  disabled_reason:
                    type:
                      - string
                      - "null"
                    description: 手动禁用为 MANUAL
                  consecutive_fail:
                    type: integer
                    description: 返回禁用完成时的当前值
                  last_success_at:
                    type:
                      - string
                      - "null"
                    description: 返回禁用完成时的当前值
                  last_failure_at:
                    type:
                      - string
                      - "null"
                    description: 返回禁用完成时的当前值
                  created_at:
                    type: string
                  updated_at:
                    type: string
                  request_id:
                    type: string
              example:
                id: wep_01JXX7YQGPRPV1BZXA35QE7WDP
                description: 生产环境会话事件
                url: https://example.com/managedagent/webhooks
                events:
                  - session.status_idled
                status: DISABLED
                disabled_reason: MANUAL
                consecutive_fail: 2
                last_success_at: 2026-08-06T10:05:00Z
                last_failure_at: 2026-08-06T10:10:00Z
                created_at: 2026-08-06T10:00:00Z
                updated_at: 2026-08-06T10:25:00Z
                request_id: 8e1d16e4
        "404":
          description: Webhook 不存在或已删除
          content:
            application/json:
              example:
                type: error
                request_id: 8e1d16e4
                error:
                  code: "11800001"
                  message: webhook not found
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
