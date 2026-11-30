> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 取消暂停 Deployment

> 恢复部署为 active 状态

## OpenAPI

````yaml post /api/v1/agentstudio/deployments/{deployment_id}/unpause
openapi: 3.1.0
info:
  title: Managed Agent API — 恢复 Deployment
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/deployments/{deployment_id}/unpause:
    post:
      operationId: unpauseDeployment
      summary: 恢复 Deployment
      description: 将已暂停的 Deployment 恢复为活跃状态。
      parameters:
        - name: deployment_id
          in: path
          required: true
          schema:
            type: string
          description: Deployment ID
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
                    description: Deployment ID
                  type:
                    type: string
                    description: 固定值 deployment
                  name:
                    type: string
                    description: Deployment 名称
                  description:
                    type: string
                    description: Deployment 描述
                  agent:
                    type: object
                    properties:
                      id:
                        type: string
                      version:
                        type: integer
                  environment_id:
                    type: string
                  schedule:
                    type: object
                    description: 定时触发配置
                    properties:
                      type:
                        type: string
                      expression:
                        type: string
                        description: Cron 表达式
                      timezone:
                        type: string
                        description: 时区
                      last_run_at:
                        type: string
                        nullable: true
                      next_run_at:
                        type: string
                        nullable: true
                  initial_events:
                    type: array
                    items:
                      type: object
                      additionalProperties: true
                  resources:
                    type: array
                    items:
                      type: object
                      properties:
                        type:
                          type: string
                          enum:
                            - file
                        file_id:
                          type: string
                        mount_path:
                          type: string
                  vault_ids:
                    type: array
                    items:
                      type: string
                  metadata:
                    type: object
                    additionalProperties:
                      type: string
                  status:
                    type: string
                    enum:
                      - active
                      - paused
                  paused_reason:
                    type: string
                    nullable: true
                  archived_at:
                    type: string
                    nullable: true
                  created_at:
                    type: string
                  updated_at:
                    type: string
                  request_id:
                    type: string
              example:
                id: depl_xxx
                type: deployment
                name: Daily Report Generator
                description: Generates daily sales reports
                agent:
                  id: agent_xxx
                  version: 13
                environment_id: env_xxx
                schedule:
                  cron: 0 9 * * *
                initial_events: []
                resources: []
                vault_ids: []
                metadata: {}
                status: active
                paused_reason: null
                archived_at: null
                created_at: 2026-07-20T10:00:00Z
                updated_at: 2026-07-28T02:00:00Z
                request_id: req_xxx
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
        "409":
          description: 状态冲突
          content:
            application/json:
              example:
                code: DEPLOYMENT_STATE_CONFLICT
                status_code: 409
                message: Cannot unpause an archived deployment.
                request_id: req_xxx
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
