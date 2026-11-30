> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 归档 Environment

> 归档指定的运行环境

## OpenAPI

````yaml post /api/v1/agentstudio/environments/{environment_id}/archive
openapi: 3.1.0
info:
  title: Managed Agent API — 归档 Environment
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/environments/{environment_id}/archive:
    post:
      operationId: archiveEnvironment
      summary: 归档 Environment
      description: 软归档：环境保留但默认不出现在列表中（除非 include_archived=true），仍可被 GET 查询。已绑定的会话继续可用。响应返回完整 Environment 对象，archived_at 字段被填入归档时间。
      parameters:
        - name: environment_id
          in: path
          required: true
          schema:
            type: string
          description: 环境 ID
      responses:
        "200":
          description: 成功
          content:
            application/json:
              schema:
                type: object
                properties:
                  id:
                    type: string
                    description: 环境 ID
                  type:
                    type: string
                    description: 固定为 environment
                  name:
                    type: string
                    description: 环境名称
                  description:
                    type: string
                    description: 环境用途说明
                  config:
                    type: object
                    description: 完整运行时配置（沙箱类型、预装依赖、网络策略）
                    properties:
                      type:
                        type: string
                        description: 沙箱类型
                      packages:
                        type: object
                        description: 预装依赖，按包管理器分组。键为 apt | pip | npm，值为包名数组
                        properties:
                          apt:
                            type: array
                            items:
                              type: string
                          pip:
                            type: array
                            items:
                              type: string
                          npm:
                            type: array
                            items:
                              type: string
                      networking:
                        type: object
                        description: '网络策略对象，结构 {"type": "unrestricted"}，目前仅支持放行全部出站访问'
                        properties:
                          type:
                            type: string
                            enum:
                              - unrestricted
                  scope:
                    type: string
                    description: 作用域
                  metadata:
                    type: object
                    description: 业务自定义键值
                    additionalProperties:
                      type: string
                  archived_at:
                    type: string
                    description: 归档时间，ISO 8601；归档接口返回的对象中该字段一定非空
                  created_at:
                    type: string
                    description: 创建时间，ISO 8601
                  updated_at:
                    type: string
                    description: 最近更新时间，ISO 8601
                  requestId:
                    type: string
                    description: 本次请求的唯一标识
              example:
                id: env_xxx
                type: environment
                name: data-sandbox
                description: 数据分析沙箱
                config:
                  type: cloud
                  packages:
                    apt:
                      - ffmpeg
                    pip:
                      - pandas
                      - numpy
                      - matplotlib
                  networking:
                    type: unrestricted
                metadata:
                  team: infra
                scope: organization
                archived_at: 2026-06-16T13:47:18+08:00
                created_at: 2026-06-16T12:45:34+08:00
                updated_at: 2026-06-16T13:47:18+08:00
                requestId: xxx
        "400":
          description: 请求参数无效
          content:
            application/json:
              example:
                code: InvalidParameter
                status_code: 400
                message: Required parameter missing or invalid.
                request_id: req_xxx
        "401":
          description: 鉴权失败
          content:
            application/json:
              example:
                code: InvalidApiKey
                status_code: 401
                message: Invalid API-key provided.
                request_id: req_xxx
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
