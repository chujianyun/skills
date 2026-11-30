> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 更新模版

> 更新指定模版的配置

## OpenAPI

````yaml put /api/v1/agentstudio/sandbox/templates/{templateCode}
openapi: 3.1.0
info:
  title: Sandbox API — 更新模版
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sandbox/templates/{templateCode}:
    put:
      operationId: updateTemplate
      summary: 更新模版
      description: 更新指定模版的配置。该接口为千问AI平台扩展协议，不声明完全兼容 E2B Update Template v2。templateID 在更新前后保持不变；每次成功更新后 version 递增。createdAt 表示模版首次创建时间，updatedAt 表示本次更新时间。更新成功表示新一轮构建已提交；是否可创建实例以构建状态为准。
      parameters:
        - name: templateCode
          in: path
          required: true
          schema:
            type: string
          description: 模版唯一 code（即创建接口返回的 templateID）
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                name:
                  type: string
                  description: 模版名称，未传时保留原名称
                cpuCount:
                  type: integer
                  description: vCPU 数量，必须与 memoryMB 同时传；未传时保留原规格
                memoryMB:
                  type: integer
                  description: 内存大小，单位 MB，必须与 cpuCount 同时传；未传时保留原规格
                fromImage:
                  type: string
                  description: 基础镜像，未传时保留原镜像
                imageName:
                  type: string
                  description: 镜像展示名称，未传时保留原展示名称
                mntConfig:
                  type: array
                  description: 文件挂载配置，传入时重新校验文件 ID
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
                  description: 网络规则，与创建模版一致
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
                  description: 替换为本次传入的环境变量键值对
                autoPauseTime:
                  type: integer
                  minimum: 300
                  maximum: 604800
                  description: 到期自动暂停时间，单位秒，取值范围 [300,604800]
                maxRunningTimeout:
                  type: integer
                  minimum: 300
                  maximum: 604800
                  description: 最大运行时间，单位秒，取值范围 [300,604800]
                description:
                  type: string
                  description: 模版描述
      responses:
        "200":
          description: 更新成功，返回更新后的模版对象。buildStatus 可能为 building，表示新一轮构建已提交
          content:
            application/json:
              schema:
                type: object
                properties:
                  templateID:
                    type: string
                    description: 模版 ID，更新前后保持不变
                  templateName:
                    type: string
                    description: 模版名称
                  cpuCount:
                    type: integer
                    description: vCPU 数量
                  memoryMB:
                    type: integer
                    description: 内存大小，单位 MB
                  buildID:
                    type: string
                    description: 新版本构建 ID，用于查询构建状态
                  buildStatus:
                    type: string
                    description: 构建状态，可能为 building
                  version:
                    type: integer
                    description: 模版版本号，每次成功更新后递增
                  createdAt:
                    type: string
                    format: date-time
                    description: 模版首次创建时间
                  updatedAt:
                    type: string
                    format: date-time
                    description: 本次更新时间
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
````
