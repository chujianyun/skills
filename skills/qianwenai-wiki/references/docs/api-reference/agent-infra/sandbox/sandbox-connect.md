> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 连接实例

> 连接到已有实例，返回数据面访问信息

## OpenAPI

````yaml post /api/v1/agentstudio/sandbox/sandboxes/{sandboxID}/connect
openapi: 3.1.0
info:
  title: Sandbox API — 连接实例
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sandbox/sandboxes/{sandboxID}/connect:
    post:
      operationId: connectSandbox
      summary: 连接实例
      description: 连接到已有实例，返回数据面访问所需的 token 与 domain 信息。兼容 E2B 连接实例协议，对应 SDK 的 connect()。
      parameters:
        - name: sandboxID
          in: path
          required: true
          schema:
            type: string
          description: 实例唯一 ID
      requestBody:
        required: false
        content:
          application/json:
            schema:
              type: object
              properties:
                timeout:
                  type: integer
                  minimum: 300
                  maximum: 604800
                  description: 连接后实例的超时时间，单位秒，取值范围 [300,604800]
      responses:
        "200":
          description: 成功，返回数据面 token 与 domain 信息
          content:
            application/json:
              schema:
                type: object
                properties:
                  sandboxID:
                    type: string
                    description: 实例唯一 ID
                  templateID:
                    type: string
                    description: 模版 ID
                  envdVersion:
                    type: string
                    description: envd 版本
                  domain:
                    type: string
                    description: 数据面访问域名
                  envdAccessToken:
                    type: string
                    description: envd 访问 token
                  trafficAccessToken:
                    type: string
                    nullable: true
                    description: 流量访问 token
                  envdUrl:
                    type: string
                    description: envd 访问地址
                  state:
                    type: string
                    description: 实例状态，例如 running
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
````
