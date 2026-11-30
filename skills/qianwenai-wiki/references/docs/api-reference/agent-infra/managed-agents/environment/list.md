> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 列出 Environment

> 分页列出业务空间下的环境

## OpenAPI

````yaml get /api/v1/agentstudio/environments
openapi: 3.1.0
info:
  title: Managed Agent API — 列出环境
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/environments:
    get:
      operationId: listEnvironments
      summary: 列出 Environment
      description: 分页列出当前业务空间下的运行环境，按 created_at 倒序返回。默认不包含已归档项。
      parameters:
        - name: limit
          in: query
          required: false
          description: 每页数量，最大 100
          schema:
            type: integer
            default: 20
        - name: page
          in: query
          required: false
          description: 首次不传，后续传上一次响应的 next_page
          schema:
            type: string
        - name: include_archived
          in: query
          required: false
          description: 是否包含已归档环境
          schema:
            type: boolean
            default: false
      responses:
        "200":
          description: 成功
          content:
            application/json:
              schema:
                type: object
                properties:
                  data:
                    type: array
                    description: Environment 对象数组
                    items:
                      type: object
                      properties:
                        id:
                          type: string
                          description: 环境 ID，格式 env_ 前缀字符串
                        type:
                          type: string
                          description: 固定为 environment
                        name:
                          type: string
                          description: 环境名称
                        description:
                          type: string
                          description: 环境用途说明
                        scope:
                          type: string
                          description: 作用域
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
                        metadata:
                          type: object
                          description: 业务自定义键值
                          additionalProperties:
                            type: string
                        archived_at:
                          type:
                            - string
                            - "null"
                          description: 归档时间，未归档时为 null
                        created_at:
                          type: string
                          description: 创建时间，ISO 8601
                        updated_at:
                          type: string
                          description: 最近更新时间，ISO 8601
                  next_page:
                    type: string
                    description: 下一页游标
                  request_id:
                    type: string
                    description: 本次请求的唯一标识
              example:
                data:
                  - id: env_xxx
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
                    archived_at: null
                    created_at: 2026-06-16T12:45:34+08:00
                    updated_at: 2026-06-16T12:45:34+08:00
                next_page: xxx
                request_id: xxx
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
