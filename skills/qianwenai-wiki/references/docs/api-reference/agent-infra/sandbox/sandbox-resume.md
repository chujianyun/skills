> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 恢复实例

> 恢复已暂停的实例，从暂停点继续运行

## OpenAPI

````yaml post /api/v1/agentstudio/sandbox/sandboxes/{sandboxID}/resume
openapi: 3.1.0
info:
  title: Sandbox API — 恢复实例
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sandbox/sandboxes/{sandboxID}/resume:
    post:
      operationId: resumeSandbox
      summary: 恢复实例
      description: 恢复已暂停的实例，从暂停时的文件系统与内存状态继续运行。兼容 E2B 恢复实例协议。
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
                  description: 恢复后实例的超时时间，单位秒，取值范围 [300,604800]
      responses:
        "200":
          description: 恢复成功，返回完整连接信息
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
