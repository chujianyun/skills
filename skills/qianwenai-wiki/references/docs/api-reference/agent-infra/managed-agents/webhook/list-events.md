> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 查询 Webhook 事件

> 查询指定 Webhook 最近 7 天的投递事件

## OpenAPI

````yaml get /api/v1/agentstudio/webhook_endpoints/{id}/events
openapi: 3.1.0
info:
  title: Managed Agent API — 查询指定 Webhook 的事件
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/webhook_endpoints/{id}/events:
    get:
      operationId: listWebhookEvents
      summary: 查询指定 Webhook 的事件
      description: 按 event_id 倒序返回指定 Webhook 最近 7 天的投递事件，每个事件包含当前 Webhook 的 delivery 信息。没有匹配记录时返回空数组；Webhook 删除后，已有投递事件在 7 天保留期内仍可查询。
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: string
          description: Webhook ID，格式 wep_<ULID>
        - name: limit
          in: query
          required: false
          schema:
            type: integer
            default: 20
            minimum: 1
            maximum: 100
          description: 每页数量，默认 20，范围 1～100
        - name: page
          in: query
          required: false
          schema:
            type: string
          description: 不透明分页游标；首页不传，后续传上一页返回的 next_page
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
                        type:
                          type: string
                          description: 固定为 event
                        id:
                          type: string
                          description: 事件 ID，格式 whe_<ULID>；同一事件的所有投递尝试使用相同外层 id
                        created_at:
                          type: string
                        data:
                          type: object
                          properties:
                            id:
                              type: string
                              description: 资源标识；Thread 事件中为 Session 标识
                            type:
                              type: string
                              description: 事件类型
                            workspace_id:
                              type: string
                            session_thread_id:
                              type: string
                              description: Thread 事件中为具体 Thread 标识
                        delivery:
                          type: object
                          description: 当前 Webhook 的投递信息
                          properties:
                            webhook_id:
                              type: string
                            status:
                              type: string
                              description: 投递状态，如 SUCCEEDED
                            attempt_count:
                              type: integer
                              description: 投递尝试次数
                            delivery_at:
                              type: string
                            finish_at:
                              type: string
                            failure_reason:
                              type:
                                - string
                                - "null"
                  next_page:
                    type:
                      - string
                      - "null"
                    description: 下一页游标，末页为 null
                  request_id:
                    type: string
              example:
                data:
                  - type: event
                    id: whe_01JXX8JY9BBM4BK4C2P7K3M3ZR
                    created_at: 2026-08-06T10:30:21.123Z
                    data:
                      id: sesn_xxx
                      type: session.thread_idled
                      workspace_id: ws_xxx
                      session_thread_id: sthread_xxx
                    delivery:
                      webhook_id: wep_01JXX7YQGPRPV1BZXA35QE7WDP
                      status: SUCCEEDED
                      attempt_count: 1
                      delivery_at: 2026-08-06T10:30:21.450Z
                      finish_at: 2026-08-06T10:30:21.780Z
                      failure_reason: null
                next_page: null
                request_id: 8e1d16e4
        "400":
          description: webhook_id 格式或分页参数非法
          content:
            application/json:
              example:
                type: error
                request_id: 8e1d16e4
                error:
                  code: "11800016"
                  message: invalid webhook event query
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
