> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 列举模版

> 列举当前工作空间下的模版

## OpenAPI

````yaml get /api/v1/agentstudio/sandbox/v2/templates
openapi: 3.1.0
info:
  title: Sandbox API — 列举模版
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sandbox/v2/templates:
    get:
      operationId: listTemplates
      summary: 列举模版
      description: 列举当前工作空间下的模版。兼容路由 GET /templates。
      parameters:
        - name: limit
          in: query
          required: false
          schema:
            type: integer
            default: 100
            maximum: 100
          description: 单页条数，默认 100，最大 100
        - name: cursor
          in: query
          required: false
          schema:
            type: string
          description: 分页位置标识
      responses:
        "200":
          description: 成功，直接返回模版数组
          content:
            application/json:
              schema:
                type: array
                items:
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
                    aliases:
                      type: array
                      items:
                        type: string
                      description: 别名列表
                    names:
                      type: array
                      items:
                        type: string
                      description: 模版名称列表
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
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
````
