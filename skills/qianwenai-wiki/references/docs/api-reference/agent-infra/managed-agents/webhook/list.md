> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 查询 Webhook 列表

> 返回当前 Workspace 下全部未删除的 Webhook

## OpenAPI

````yaml get /api/v1/agentstudio/webhook_endpoints
openapi: 3.1.0
info:
  title: Managed Agent API — 查询 Webhook 列表
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/webhook_endpoints:
    get:
      operationId: listWebhookEndpoints
      summary: 查询 Webhook 列表
      description: 返回当前 Workspace 下全部未删除的 Webhook。接口不分页。列表不返回 Signing Secret。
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
                    items:
                      type: object
                      properties:
                        id:
                          type: string
                          description: Webhook ID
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
                        disabled_reason:
                          type:
                            - string
                            - "null"
                        consecutive_fail:
                          type: integer
                          description: 当前连续失败数
                        last_success_at:
                          type:
                            - string
                            - "null"
                          description: 最近成功投递时间
                        last_failure_at:
                          type:
                            - string
                            - "null"
                          description: 最近失败投递时间
                        created_at:
                          type: string
                        updated_at:
                          type: string
                  request_id:
                    type: string
              example:
                data:
                  - id: wep_01JXX7YQGPRPV1BZXA35QE7WDP
                    description: 生产环境会话事件
                    url: https://example.com/managedagent/webhooks
                    events:
                      - session.updated
                      - session.status_idled
                      - session.thread_terminated
                    status: ACTIVE
                    disabled_reason: null
                    consecutive_fail: 2
                    last_success_at: 2026-08-06T10:05:00Z
                    last_failure_at: 2026-08-06T10:10:00Z
                    created_at: 2026-08-06T10:00:00Z
                    updated_at: 2026-08-06T10:00:00Z
                request_id: 8e1d16e4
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
