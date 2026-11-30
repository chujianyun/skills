> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 删除 Webhook

> 删除 Webhook，停止后续事件投递

## OpenAPI

````yaml delete /api/v1/agentstudio/webhook_endpoints/{id}
openapi: 3.1.0
info:
  title: Managed Agent API — 删除 Webhook
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/webhook_endpoints/{id}:
    delete:
      operationId: deleteWebhookEndpoint
      summary: 删除 Webhook
      description: 删除 Webhook。删除后不再投递新的事件，已产生但尚未投递的事件会被取消。已有投递事件在 7 天保留期内仍可查询。
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: string
          description: Webhook ID，格式 wep_<ULID>
      responses:
        "200":
          description: 删除成功
          content:
            application/json:
              schema:
                type: object
                properties:
                  request_id:
                    type: string
              example:
                request_id: 8e1d16e4
        "404":
          description: Webhook 不存在、已删除或不属于当前 Workspace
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
