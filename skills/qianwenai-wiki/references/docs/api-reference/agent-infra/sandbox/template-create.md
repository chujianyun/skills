> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 创建模版

> 创建一个沙箱模版

## OpenAPI

````yaml post /api/v1/agentstudio/sandbox/v3/templates
openapi: 3.1.0
info:
  title: Sandbox API — 创建模版
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sandbox/v3/templates:
    post:
      operationId: createTemplate
      summary: 创建模版
      description: 创建一个沙箱模版。兼容路由 POST /templates。创建成功后返回 templateID 与 buildID，需等待构建状态变为 ready 后再创建实例。CPU 与内存必须同时传递，且必须匹配平台提供的资源规格组合。非法 JSON 返回明确的格式错误。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required:
                - name
                - cpuCount
                - memoryMB
              properties:
                name:
                  type: string
                  description: 模版名称
                cpuCount:
                  type: integer
                  minimum: 1
                  description: vCPU 数量，必须大于 0，且与内存匹配平台支持的规格组合
                memoryMB:
                  type: integer
                  minimum: 1
                  description: 内存大小，单位 MB，必须大于 0，且与 CPU 匹配平台支持的规格组合
                fromImage:
                  type: string
                  description: 基础镜像，填写完整镜像地址。官方镜像位于 fc-e2b-registry.cn-beijing.cr.aliyuncs.com/runtime/ 下，可选 code-interpreter-v1、browser、all-in-one。缺省时使用平台默认镜像（代码解释器镜像）。
                  example: fc-e2b-registry.cn-beijing.cr.aliyuncs.com/runtime/browser:v0.0.52
                imageName:
                  type: string
                  description: 镜像展示名称
                tags:
                  type: array
                  items:
                    type: string
                  description: E2B 标签
                alias:
                  type: string
                  description: E2B 模版别名
                mntConfig:
                  type: array
                  description: 文件挂载配置
                  items:
                    type: object
                    required:
                      - originFileId
                      - mountPath
                    properties:
                      originFileName:
                        type: string
                        description: 原始文件名
                      originFileId:
                        type: string
                        description: 当前工作空间中真实存在的文件 ID
                      mountPath:
                        type: string
                        description: 实例中的挂载路径
                networkConfig:
                  type: object
                  description: 网络规则
                  properties:
                    allowOut:
                      type: array
                      items:
                        type: string
                      description: 出口白名单，支持 IPv4、IPv6、CIDR 和域名
                    denyOut:
                      type: array
                      items:
                        type: string
                      description: 出口黑名单，仅支持 IPv4、IPv6 和 CIDR，不支持域名
                envConfig:
                  type: object
                  additionalProperties:
                    type: string
                  description: 写入模版运行环境的环境变量键值对
                autoPauseTime:
                  type: integer
                  minimum: 300
                  maximum: 604800
                  description: 到期自动暂停时间，单位秒，取值范围 [300,604800]
                maxRunningTimeout:
                  type: integer
                  minimum: 300
                  maximum: 604800
                  description: 最大运行时间，单位秒，取值范围 [300,604800]。到期自动释放。仅传 autoPauseTime 时到期自动暂停；两者都传时 maxRunningTimeout 优先生效；两者都不传时默认最大运行时间为 604800 秒
                description:
                  type: string
                  description: 模版描述
      responses:
        "202":
          description: 创建成功，模版已提交构建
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
                  templateType:
                    type: string
                    description: 模版类型，例如 CUSTOM
                  cpuCount:
                    type: integer
                    description: vCPU 数量
                  memoryMB:
                    type: integer
                    description: 内存大小，单位 MB
                  public:
                    type: boolean
                    description: 是否公开
                  regionId:
                    type: string
                    description: 地域
                  imageName:
                    type: string
                    description: 镜像展示名称
                  buildID:
                    type: string
                    description: 构建 ID，用于查询构建状态
                  buildStatus:
                    type: string
                    description: 构建状态，例如 building
                  createdAt:
                    type: string
                    format: date-time
                    description: 创建时间
                  updatedAt:
                    type: string
                    format: date-time
                    description: 更新时间
                  version:
                    type: integer
                    description: 模版版本号
                  tags:
                    type: array
                    items:
                      type: string
                    description: 标签。在能够被后续列举/获取模版稳定返回前，不作为持久化字段
                  aliases:
                    type: array
                    items:
                      type: string
                    description: 别名列表。在能够被后续列举/获取模版稳定返回前，不作为持久化字段
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
````
