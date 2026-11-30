> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 获取模版

> 获取指定模版的详细配置

## OpenAPI

````yaml get /api/v1/agentstudio/sandbox/templates/{templateCode}
openapi: 3.1.0
info:
  title: Sandbox API — 获取模版
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sandbox/templates/{templateCode}:
    get:
      operationId: getTemplate
      summary: 获取模版
      description: 获取指定模版的详细配置。模版不存在时返回 404，错误文案为“沙箱模版不存在”。
      parameters:
        - name: templateCode
          in: path
          required: true
          schema:
            type: string
          description: 模版唯一 code
      responses:
        "200":
          description: 成功，返回模版的详细配置
          content:
            application/json:
              schema:
                type: object
                properties:
                  templateID:
                    type: string
                    description: 模版 ID
                  templateName:
                    type: string
                    description: 模版名称
                  cpuCount:
                    type: integer
                    description: vCPU 数量
                  memoryMB:
                    type: integer
                    description: 内存大小，单位 MB
                  public:
                    type: boolean
                    description: 是否公开
                  imageName:
                    type: string
                    description: 镜像展示名称
                  createdAt:
                    type: string
                    format: date-time
                    description: 创建时间
                  updatedAt:
                    type: string
                    format: date-time
                    description: 更新时间
                  spawnCount:
                    type: integer
                    description: 当前模版实例数量
                  buildCount:
                    type: integer
                    description: 模版版本数量
                  envdVersion:
                    type: string
                    description: envd 版本
                  builds:
                    type: array
                    description: 当前版本构建信息
                    items:
                      type: object
                      properties:
                        buildID:
                          type: string
                          description: 构建 ID
                        status:
                          type: string
                          description: 构建状态，例如 building、ready、error
                        createdAt:
                          type: string
                          format: date-time
                          description: 构建创建时间
                        updatedAt:
                          type: string
                          format: date-time
                          description: 构建更新时间
                        finishedAt:
                          type: string
                          format: date-time
                          description: 构建完成时间；无法提供准确值时省略
                        cpuCount:
                          type: integer
                          description: vCPU 数量
                        memoryMB:
                          type: integer
                          description: 内存大小，单位 MB
                        diskSizeMB:
                          type: integer
                          description: 磁盘大小，单位 MB
                        envdVersion:
                          type: string
                          description: envd 版本
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
````
