> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 异步任务管理 API 参考：取消异步任务

> 取消异步任务的请求参数、响应和代码示例。

完整调用流程、参数说明和示例见[异步任务管理 API 参考](/api-reference/more/async-task-management)。

## OpenAPI

````yaml post /api/v1/tasks/{task_id}/cancel
openapi: 3.0.3
info:
  title: 异步任务管理 API 参考
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - bearerAuth: []
paths:
  /api/v1/tasks/{task_id}/cancel:
    post:
      summary: 取消异步任务
      operationId: async_task_api_post__api_v1_tasks__task_id__cancel
      parameters:
        - name: task_id
          in: path
          required: true
          schema:
            type: string
          description: 任务 ID，使用提交任务返回的 task_id。
      responses:
        "200":
          description: 成功响应；异步任务的业务状态需检查 task_status。
          content:
            application/json:
              schema:
                type: object
                properties:
                  request_id:
                    type: string
                    description: 本次请求的 ID。
                  output:
                    type: object
                    properties:
                      task_id:
                        type: string
                        description: 异步任务 ID。
                      task_status:
                        type: string
                        description: 任务状态，详见[任务状态](#任务状态)。
                      submit_time:
                        type: string
                        description: 任务提交时间。
                      scheduled_time:
                        type: string
                        description: 任务开始调度时间。
                      end_time:
                        type: string
                        description: 任务结束时间。
                      results:
                        type: array
                        items:
                          type: object
                          properties:
                            url:
                              type: string
                      task_metrics:
                        type: object
                        properties:
                          TOTAL:
                            type: integer
                          SUCCEEDED:
                            type: integer
                          FAILED:
                            type: integer
                        description: '子任务统计信息，格式为 `{"TOTAL": N, "SUCCEEDED": N, "FAILED": N}`。'
                      code:
                        type: string
                        description: 任务失败时的错误码。
                      message:
                        type: string
                        description: 任务失败时的错误信息。
                    description: 任务详情。
                  usage:
                    type: object
                    properties:
                      image_count:
                        type: integer
                    description: 资源用量，具体字段因任务类型不同而有所差异。
                  code:
                    type: string
                    description: |-
                      请求失败时的错误码。

                      取消失败时的错误码。
                  message:
                    type: string
                    description: |-
                      请求失败时的错误信息。

                      取消失败时的错误信息。
              examples:
                example1:
                  value:
                    request_id: 45ac7f13-xxxx-xxxx-xxxx-e03c35068d83
                    output:
                      task_id: 73205176-xxxx-xxxx-xxxx-16bd5d902219
                      task_status: SUCCEEDED
                      submit_time: 2023-12-20 21:36:31.896
                      scheduled_time: 2023-12-20 21:36:39.009
                      end_time: 2023-12-20 21:36:45.913
                      results:
                        - url: https://dashscope-result-bj.oss-cn-beijing.aliyuncs.com/xxx1.png
                        - url: https://dashscope-result-bj.oss-cn-beijing.aliyuncs.com/xxx2.png
                        - url: https://dashscope-result-bj.oss-cn-beijing.aliyuncs.com/xxx3.png
                        - code: DataInspectionFailed
                          message: Output data may contain inappropriate content.
                      task_metrics:
                        TOTAL: 4
                        SUCCEEDED: 3
                        FAILED: 1
                    usage:
                      image_count: 3
      x-codeSamples:
        - lang: bash
          label: 取消异步任务
          source: |-
            curl -X POST 'https://maas.qianwenaiapi.com/api/v1/tasks/{task_id}/cancel' \
            --header "Authorization: Bearer $DASHSCOPE_API_KEY"
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
````
