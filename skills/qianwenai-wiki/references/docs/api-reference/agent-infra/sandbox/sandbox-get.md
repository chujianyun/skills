> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 获取实例

> 获取指定实例的详细信息

## OpenAPI

````yaml get /api/v1/agentstudio/sandbox/sandboxes/{sandboxID}
openapi: 3.1.0
info:
  title: Sandbox API — 获取实例
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sandbox/sandboxes/{sandboxID}:
    get:
      operationId: getSandbox
      summary: 获取实例
      description: 获取指定实例的详细信息。兼容 E2B 获取实例协议，对应 SDK 的 get_info()。实例不存在时返回 404，错误文案为“沙箱实例不存在”。无网络或生命周期配置时，对应字段省略或返回空对象。
      parameters:
        - name: sandboxID
          in: path
          required: true
          schema:
            type: string
          description: 实例唯一 ID
      responses:
        "200":
          description: 成功，返回实例的详细信息
          content:
            application/json:
              schema:
                type: object
                properties:
                  sandboxID:
                    type: string
                    description: 实例唯一 ID
                  bailianSandboxId:
                    type: string
                    description: 千问AI平台扩展标识；开发者通常无需使用
                  templateID:
                    type: string
                    description: 模版 ID
                  state:
                    type: string
                    description: 实例状态，例如 running
                  cpuCount:
                    type: integer
                    description: vCPU 核数
                  memoryMB:
                    type: integer
                    description: 内存大小，单位 MB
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
                  allowInternetAccess:
                    type: boolean
                    description: 是否允许实例访问公网
                  network:
                    type: object
                    description: 实例级网络配置。无网络配置时省略或返回空对象
                    properties:
                      allowPublicTraffic:
                        type: boolean
                        description: 是否允许公网流量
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
                  lifecycle:
                    type: object
                    description: 生命周期配置。无生命周期配置时省略或返回空对象
                    properties:
                      onTimeout:
                        type: string
                        description: 到期行为，例如 pause
                      autoResume:
                        type: boolean
                        description: 暂停后连接是否自动恢复
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
````
