> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 列出 Run

> 分页列出指定部署的运行历史

## OpenAPI

````yaml get /api/v1/agentstudio/deployments/{deployment_id}/runs
openapi: 3.1.0
info:
  title: Managed Agent API — 列出 Deployment Runs
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/deployments/{deployment_id}/runs:
    get:
      operationId: listDeploymentRuns
      summary: 列出 Deployment Runs
      description: 分页列出指定 Deployment 的执行记录。
      parameters:
        - name: deployment_id
          in: path
          required: true
          schema:
            type: string
          description: Deployment ID
        - name: limit
          in: query
          required: false
          schema:
            type: integer
            default: 20
            maximum: 100
          description: 分页大小
        - name: page
          in: query
          required: false
          schema:
            type: string
          description: 分页游标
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
                    items:
                      type: object
                      properties:
                        id:
                          type: string
                        type:
                          type: string
                        deployment_id:
                          type: string
                        agent:
                          type: object
                          properties:
                            id:
                              type: string
                            version:
                              type: integer
                        session_id:
                          type: string
                          nullable: true
                        trigger_source:
                          type: string
                          enum:
                            - manual
                            - schedule
                        status:
                          type: string
                          enum:
                            - running
                            - succeeded
                            - failed
                        error:
                          type: object
                          description: 错误信息，仅运行失败时返回
                          nullable: true
                          additionalProperties: true
                        started_at:
                          type: string
                        finished_at:
                          type: string
                          nullable: true
                        request_id:
                          type: string
                  next_page:
                    type: string
                    nullable: true
              example:
                data:
                  - id: drun_xxx
                    type: deployment_run
                    deployment_id: depl_xxx
                    agent:
                      id: agent_xxx
                      version: 13
                    session_id: sesn_xxx
                    trigger_source: schedule
                    status: succeeded
                    error: null
                    started_at: 2026-07-28T01:00:00Z
                    finished_at: 2026-07-28T01:05:00Z
                    request_id: req_xxx
                next_page: null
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
