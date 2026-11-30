> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 创建 Environment

> 创建运行环境

## OpenAPI

````yaml post /api/v1/agentstudio/environments
openapi: 3.1.0
info:
  title: Managed Agent API — 创建环境
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/environments:
    post:
      operationId: createEnvironment
      summary: 创建 Environment
      description: 创建一个运行环境。请求体定义沙箱类型、预装依赖与网络策略；响应返回完整的 Environment 对象。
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
                    description: 环境 ID，格式 env_<base64 编码字符串>，示例值 env_N2M2OTc4NTY4ZjRkNDEwZT
                  type:
                    type: string
                    description: 固定为 environment
                  name:
                    type: string
                    description: 业务空间内唯一标识
                  description:
                    type: string
                    description: 环境用途说明
                  scope:
                    type: string
                    description: 作用域。organization 表示业务空间全部成员可见与复用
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
                  requestId:
                    type: string
                    description: 本次请求的唯一标识
              example:
                id: env_xxx
                type: environment
                name: data-sandbox
                description: 数据分析沙箱
                scope: organization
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
                archived_at: null
                created_at: 2026-06-16T12:45:34+08:00
                updated_at: 2026-06-16T12:45:34+08:00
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
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required:
                - name
              properties:
                name:
                  type: string
                  description: 业务空间内唯一标识
                description:
                  type: string
                  description: 环境用途说明
                scope:
                  type: string
                  enum:
                    - organization
                  description: 作用域。organization：业务空间全部成员可见与复用。默认 organization
                config:
                  type: object
                  description: 沙箱配置
                  properties:
                    type:
                      type: string
                      enum:
                        - cloud
                      description: cloud 云端容器。创建后不可修改。未传入时服务端默认补全为 cloud
                    packages:
                      type: object
                      description: 预装依赖，按包管理器分组。键为 apt | pip | npm，值为包名数组。安装可能需要预热时间，完成前环境不可被会话绑定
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
                  description: 业务自定义键值，不影响运行行为
                  additionalProperties:
                    type: string
            example:
              name: data-sandbox
              description: 数据分析沙箱
              scope: organization
              metadata:
                team: infra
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
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
