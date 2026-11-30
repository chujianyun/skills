> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 列举实例

> 列举当前工作空间下的沙箱实例

## OpenAPI

````yaml get /api/v1/agentstudio/sandbox/v2/sandboxes
openapi: 3.1.0
info:
  title: Sandbox API — 列举实例
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sandbox/v2/sandboxes:
    get:
      operationId: listSandboxes
      summary: 列举实例
      description: 列举当前工作空间下的沙箱实例。兼容 E2B 列举实例协议，兼容路由 GET /sandboxes。
      parameters:
        - name: templateID
          in: query
          required: false
          schema:
            type: string
          description: 按模版 ID 过滤。兼容 templateId、template
        - name: sandboxID
          in: query
          required: false
          schema:
            type: string
          description: 按实例 ID 精确过滤
        - name: state
          in: query
          required: false
          schema:
            type: string
          description: 按状态过滤，例如 running、paused
        - name: limit
          in: query
          required: false
          schema:
            type: integer
            default: 20
            maximum: 50
          description: 单页条数，默认 20，最大 50
      responses:
        "200":
          description: 成功，直接返回实例数组
          content:
            application/json:
              schema:
                type: array
                items:
                  type: object
                  properties:
                    clientID:
                      type: string
                      description: 客户端标识
                    sandboxID:
                      type: string
                      description: 实例唯一 ID
                    bailianSandboxId:
                      type: string
                      description: 千问AI平台扩展标识；开发者通常无需使用
                    templateID:
                      type: string
                      description: 模版 ID
                    alias:
                      type: string
                      description: 模版别名
                    state:
                      type: string
                      description: 实例状态，例如 running
                    cpuCount:
                      type: integer
                      description: vCPU 核数
                    memoryMB:
                      type: integer
                      description: 内存大小，单位 MB
                    diskSizeMB:
                      type: integer
                      description: 磁盘大小，单位 MB
                    envdVersion:
                      type: string
                      description: envd 版本
                    startedAt:
                      type: string
                      format: date-time
                      description: 实例启动时间
                    endAt:
                      type: string
                      format: date-time
                      description: 实例到期时间
                    metadata:
                      type: object
                      description: 自定义元数据
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
````
