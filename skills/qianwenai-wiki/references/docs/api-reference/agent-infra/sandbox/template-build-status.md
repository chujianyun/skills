> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 获取构建状态

> 查询模版的镜像构建状态

## OpenAPI

````yaml get /api/v1/agentstudio/sandbox/templates/{templateCode}/builds/{buildID}/status
openapi: 3.1.0
info:
  title: Sandbox API — 获取构建状态
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sandbox/templates/{templateCode}/builds/{buildID}/status:
    get:
      operationId: getTemplateBuildStatus
      summary: 获取构建状态
      description: 查询模版的镜像构建状态。兼容路由 GET /templates/{templateCode}/builds/{buildID}。buildID 来自创建/更新模版接口的响应。构建状态变为 ready 后才能基于该模版创建实例。
      parameters:
        - name: templateCode
          in: path
          required: true
          schema:
            type: string
          description: 模版唯一 code（即 templateID）
        - name: buildID
          in: path
          required: true
          schema:
            type: string
          description: 构建 ID，来自创建/更新模版接口的响应
      responses:
        "200":
          description: 成功，返回模版构建状态。构建失败时返回 reason 对象说明失败原因
          content:
            application/json:
              schema:
                type: object
                properties:
                  templateID:
                    type: string
                    description: 模版 ID
                  buildID:
                    type: string
                    description: 构建 ID
                  status:
                    type: string
                    enum:
                      - building
                      - ready
                      - error
                    description: 构建状态，最终为 ready；失败时为 error
                  logs:
                    type: array
                    items:
                      type: string
                    description: 构建日志
                  logEntries:
                    type: array
                    items:
                      type: object
                    description: 结构化构建日志条目
                  reason:
                    type: object
                    description: 构建失败原因；成功时省略
                    properties:
                      code:
                        type: string
                        description: 失败原因码，例如 InvalidArgument
                      message:
                        type: string
                        description: 失败原因说明
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
````
