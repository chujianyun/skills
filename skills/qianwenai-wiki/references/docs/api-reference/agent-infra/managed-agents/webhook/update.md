> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 更新 Webhook

> 更新 Webhook 的描述、回调地址或订阅事件

## OpenAPI

````yaml put /api/v1/agentstudio/webhook_endpoints/{id}
openapi: 3.1.0
info:
  title: Managed Agent API — 更新 Webhook
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/webhook_endpoints/{id}:
    put:
      operationId: updateWebhookEndpoint
      summary: 更新 Webhook
      description: 更新 Webhook 的描述、回调地址或订阅事件。字段缺省表示保持不变。
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: string
          description: Webhook ID，格式 wep_<ULID>
      responses:
        "200":
          description: 更新成功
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
                  disabled_reason:
                    type:
                      - string
                      - "null"
                  consecutive_fail:
                    type: integer
                    description: 返回更新完成时的当前值
                  last_success_at:
                    type:
                      - string
                      - "null"
                    description: 返回更新完成时的当前值
                  last_failure_at:
                    type:
                      - string
                      - "null"
                    description: 返回更新完成时的当前值
                  created_at:
                    type: string
                  updated_at:
                    type: string
                  request_id:
                    type: string
              example:
                id: wep_01JXX7YQGPRPV1BZXA35QE7WDP
                description: 生产环境 Agent 与 Session 事件
                url: https://example.com/managedagent/webhooks-v2
                events:
                  - agent.updated
                  - session.status_idled
                status: ACTIVE
                disabled_reason: null
                consecutive_fail: 2
                last_success_at: 2026-08-06T10:05:00Z
                last_failure_at: 2026-08-06T10:10:00Z
                created_at: 2026-08-06T10:00:00Z
                updated_at: 2026-08-06T10:15:00Z
                request_id: 8e1d16e4
        "400":
          description: 请求参数非法
          content:
            application/json:
              example:
                type: error
                request_id: 8e1d16e4
                error:
                  code: "11800016"
                  message: invalid webhook request
        "404":
          description: Webhook 不存在
          content:
            application/json:
              example:
                type: error
                request_id: 8e1d16e4
                error:
                  code: "11800001"
                  message: webhook not found
      requestBody:
        required: false
        content:
          application/json:
            schema:
              type: object
              properties:
                description:
                  type:
                    - string
                    - "null"
                  description: 最长 256 个字符；null 或空字符串表示清空，字段缺省表示保持不变
                url:
                  type: string
                  description: 新回调地址；传入时重新校验，私网、回环、链路本地和保留地址会被拒绝
                events:
                  type: array
                  items:
                    type: string
                  description: 使用具名事件类型替换整个订阅列表；字段缺省表示保持不变
            example:
              description: 生产环境 Agent 与 Session 事件
              url: https://example.com/managedagent/webhooks-v2
              events:
                - agent.updated
                - session.status_idled
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
