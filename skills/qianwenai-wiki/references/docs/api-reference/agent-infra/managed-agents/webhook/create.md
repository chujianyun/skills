> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 创建 Webhook

> 创建一个 Webhook endpoint 并订阅事件

## OpenAPI

````yaml post /api/v1/agentstudio/webhook_endpoints
openapi: 3.1.0
info:
  title: Managed Agent API — 创建 Webhook
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/webhook_endpoints:
    post:
      operationId: createWebhookEndpoint
      summary: 创建 Webhook
      description: 创建一个 Webhook endpoint，订阅具名事件并投递到指定回调地址。Signing Secret 只在本次响应返回，后续查询不再返回。每个 Workspace 最多创建 20 个 Webhook。
      responses:
        "201":
          description: 创建成功
          content:
            application/json:
              schema:
                type: object
                properties:
                  id:
                    type: string
                    description: Webhook ID，格式 wep_<ULID>
                  description:
                    type:
                      - string
                      - "null"
                    description: 描述
                  url:
                    type: string
                    description: 回调地址
                  events:
                    type: array
                    items:
                      type: string
                    description: 订阅的具名事件类型
                  status:
                    type: string
                    enum:
                      - ACTIVE
                      - DISABLED
                    description: Webhook 状态
                  disabled_reason:
                    type:
                      - string
                      - "null"
                    description: 禁用原因，未禁用时为 null
                  consecutive_fail:
                    type: integer
                    description: 当前连续失败数，新建时为 0
                  last_success_at:
                    type:
                      - string
                      - "null"
                    description: 最近成功投递时间，新建时为 null
                  last_failure_at:
                    type:
                      - string
                      - "null"
                    description: 最近失败投递时间，新建时为 null
                  signing_secret:
                    type: string
                    description: 验签密钥，格式 whsec_ 加标准 Base64 文本。仅在创建和重置成功响应返回
                  created_at:
                    type: string
                    description: 创建时间，ISO 8601
                  updated_at:
                    type: string
                    description: 最近更新时间，ISO 8601
                  request_id:
                    type: string
                    description: 本次请求的唯一标识
              example:
                id: wep_01JXX7YQGPRPV1BZXA35QE7WDP
                description: 生产环境会话事件
                url: https://example.com/managedagent/webhooks
                events:
                  - session.updated
                  - session.status_idled
                  - session.thread_terminated
                status: ACTIVE
                disabled_reason: null
                consecutive_fail: 0
                last_success_at: null
                last_failure_at: null
                signing_secret: whsec_xxx
                created_at: 2026-08-06T10:00:00Z
                updated_at: 2026-08-06T10:00:00Z
                request_id: 8e1d16e4
        "400":
          description: 参数、订阅事件或网址校验失败
          content:
            application/json:
              example:
                type: error
                request_id: 8e1d16e4
                error:
                  code: "11800016"
                  message: invalid webhook request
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
                - url
                - events
              properties:
                url:
                  type: string
                  description: 回调地址；允许 HTTP 或 HTTPS，端口不限，可用域名或公网 IP；私网、回环、链路本地和保留地址会被拒绝
                events:
                  type: array
                  items:
                    type: string
                  description: 可订阅的具名事件类型数组，不支持通配订阅
                description:
                  type: string
                  description: 描述，最长 256 个字符
            example:
              description: 生产环境会话事件
              url: https://example.com/managedagent/webhooks
              events:
                - session.updated
                - session.status_idled
                - session.thread_terminated
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
