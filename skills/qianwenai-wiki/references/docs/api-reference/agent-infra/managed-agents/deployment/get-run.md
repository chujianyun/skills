> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 获取 Run

> 获取单条运行记录详情

## OpenAPI

````yaml get /api/v1/agentstudio/deployment_runs/{deployment_run_id}
openapi: 3.1.0
info:
  title: Managed Agent API — 获取 Deployment Run
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/deployment_runs/{deployment_run_id}:
    get:
      operationId: getDeploymentRun
      summary: 获取 Deployment Run
      description: 获取单个 Deployment Run 的详细信息。
      parameters:
        - name: deployment_run_id
          in: path
          required: true
          schema:
            type: string
          description: Deployment Run ID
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
                    description: Deployment Run ID
                  type:
                    type: string
                    description: 固定值 deployment_run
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
                    description: ISO 8601 时间戳
                  finished_at:
                    type: string
                    nullable: true
                  request_id:
                    type: string
              example:
                id: drun_xxx
                type: deployment_run
                deployment_id: depl_xxx
                agent:
                  id: agent_xxx
                  version: 13
                session_id: sesn_xxx
                trigger_source: manual
                status: succeeded
                error: null
                started_at: 2026-07-28T02:00:00Z
                finished_at: 2026-07-28T02:03:00Z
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
        "404":
          description: 资源不存在
          content:
            application/json:
              example:
                code: DEPLOYMENT_RUN_NOT_FOUND
                status_code: 404
                message: Deployment run not found.
                request_id: req_xxx
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
````
