> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 创建实例

> 基于模版创建一个沙箱实例

## OpenAPI

````yaml post /api/v1/agentstudio/sandbox/sandboxes
openapi: 3.1.0
info:
  title: Sandbox API — 创建实例
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sandbox/sandboxes:
    post:
      operationId: createSandbox
      summary: 创建实例
      description: 基于已构建完成的模版创建一个沙箱实例。创建成功后返回实例的 sandboxID，用于后续访问与管理。兼容 E2B 创建实例协议。模版尚未构建完成时返回 409。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required:
                - templateID
              properties:
                templateID:
                  type: string
                  description: 已创建且构建完成的模版 ID
                timeout:
                  type: integer
                  minimum: 300
                  maximum: 604800
                  description: 实例生命周期时间，单位秒，取值范围 [300,604800]
                allow_internet_access:
                  type: boolean
                  description: 是否允许实例访问公网
                metadata:
                  type: object
                  additionalProperties:
                    type: string
                  description: 自定义元数据，键和值均为字符串
                envVars:
                  type: object
                  additionalProperties:
                    type: string
                  description: 实例级环境变量
                autoPause:
                  type: boolean
                  description: timeout 到期后是否暂停实例
                autoResume:
                  type: boolean
                  description: '是否在连接时自动恢复；兼容对象形式 {"enabled": true}'
                lifecycle:
                  type: object
                  description: 生命周期配置
                  properties:
                    on_timeout:
                      type: string
                      description: 到期行为，pause 表示到期暂停；也可传对象形式携带 action
                    auto_resume:
                      type: boolean
                      description: 暂停后连接是否自动恢复
                network:
                  type: object
                  description: 实例级网络配置。兼容 allow_public_traffic、allow_out、deny_out、mask_request_host
                  properties:
                    allowOut:
                      type: array
                      items:
                        type: string
                      description: 出口白名单
                    denyOut:
                      type: array
                      items:
                        type: string
                      description: 出口黑名单
                    maskRequestHost:
                      type: string
                      description: 可选的请求 Host 覆盖
                    rules:
                      type: object
                      description: 扩展网络规则
      responses:
        "201":
          description: 创建成功，返回实例的连接信息
          content:
            application/json:
              schema:
                type: object
                properties:
                  clientID:
                    type: string
                    description: 客户端标识
                  sandboxID:
                    type: string
                    description: 实例唯一 ID，用于后续生命周期与数据面调用
                  bailianSandboxId:
                    type: string
                    description: 千问AI平台扩展标识；开发者通常无需使用
                  templateID:
                    type: string
                    description: 模版 ID
                  alias:
                    type: string
                    description: 模版别名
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
