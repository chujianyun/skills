> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 删除模版

> 删除指定模版

## OpenAPI

````yaml delete /api/v1/agentstudio/sandbox/templates/{templateCode}
openapi: 3.1.0
info:
  title: Sandbox API — 删除模版
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sandbox/templates/{templateCode}:
    delete:
      operationId: deleteTemplate
      summary: 删除模版
      description: 删除指定模版。存在活跃实例时禁止删除：若该模版仍存在运行中或暂停中的实例，接口返回 409 拒绝删除，需先释放这些实例后再删除模版。删除成功无响应体。
      parameters:
        - name: templateCode
          in: path
          required: true
          schema:
            type: string
          description: 模版唯一 code
      responses:
        "204":
          description: 删除成功，无响应体
        "409":
          description: 模版仍存在活跃实例，拒绝删除。需先释放关联实例
          content:
            application/json:
              schema:
                type: object
                properties:
                  code:
                    type: integer
                    description: 错误码
                  message:
                    type: string
                    description: 错误信息，保留 sandboxId 与 sandboxInstanceId，例如 template has running or paused sandbox instance, sandboxId=xxx, sandboxInstanceId=sbx-xxx
                  requestID:
                    type: string
                    description: 请求 ID
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
````
