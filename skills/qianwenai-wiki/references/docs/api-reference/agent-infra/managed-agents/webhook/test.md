> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 测试 Webhook

> 向回调地址发送一次测试事件

## OpenAPI

````yaml post /api/v1/agentstudio/webhook_endpoints/{id}/test
openapi: 3.1.0
info:
  title: Managed Agent API — 测试 Webhook
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/webhook_endpoints/{id}/test:
    post:
      operationId: testWebhookEndpoint
      summary: 测试 Webhook
      description: 向当前 Webhook 发送一次 webhook.test POST 请求，回调地址返回 2xx 后才返回成功。请求体为空。测试不重试，不保存投递记录，不影响连续失败计数。3xx 或安全校验失败仍会按安全规则禁用当前 Webhook。
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: string
          description: Webhook ID，格式 wep_<ULID>
      responses:
        "200":
          description: 测试投递成功
          content:
            application/json:
              schema:
                type: object
                properties:
                  type:
                    type: string
                    description: 固定为 event
                  id:
                    type: string
                    description: 事件 ID，格式 whe_<ULID>
                  created_at:
                    type: string
                  data:
                    type: object
                    properties:
                      id:
                        type: string
                        description: Webhook ID
                      type:
                        type: string
                        description: 固定为 webhook.test
                      workspace_id:
                        type: string
                  request_id:
                    type: string
              example:
                type: event
                id: whe_01JXX8JY9BBM4BK4C2P7K3M3ZR
                created_at: 2026-08-06T10:30:21.123Z
                data:
                  id: wep_01JXX7YQGPRPV1BZXA35QE7WDP
                  type: webhook.test
                  workspace_id: ws_xxx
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
        "409":
          description: Webhook 未启用
        "502":
          description: 目标地址未返回 2xx 或网络请求失败
          content:
            application/json:
              example:
                type: error
                request_id: 8e1d16e4
                error:
                  code: "11800015"
                  message: "Webhook endpoint returned HTTP 408, response body: request timeout"
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
