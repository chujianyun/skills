> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 管理异步任务：批量查询异步任务状态

> 批量查询异步任务状态的请求参数、响应和代码示例。

完整调用流程、参数说明和示例见[管理异步任务](/api-reference/more/manage-asynchronous-tasks)。

## OpenAPI

````yaml get /api/v1/tasks
openapi: 3.0.3
info:
  title: 管理异步任务
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - bearerAuth: []
paths:
  /api/v1/tasks:
    get:
      summary: 批量查询异步任务状态
      operationId: manage_asynchronous_tasks_get__api_v1_tasks
      parameters:
        - name: start_time
          in: query
          required: false
          schema:
            type: string
          description: 起始时间（格式：YYYYMMDDhhmmss）。默认为 end_time 前 24 小时；若 end_time 也未指定，则默认为最近 24 小时。时间范围不能超过 24 小时。
        - name: end_time
          in: query
          required: false
          schema:
            type: string
          description: 结束时间（格式：YYYYMMDDhhmmss）。默认为 start_time 后 24 小时。时间范围不能超过 24 小时。
        - name: status
          in: query
          required: false
          schema:
            type: string
          description: 任务状态：PENDING, RUNNING, SUCCEEDED, FAILED, CANCELED, UNKNOWN
        - name: page_no
          in: query
          required: false
          schema:
            type: integer
          description: 页码，默认值：1。
        - name: page_size
          in: query
          required: false
          schema:
            type: integer
          description: 每页条数，默认值：10。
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
                    description: |-
                      本次请求的唯一标识。

                      本次请求的系统唯一码
                  output:
                    type: object
                    properties:
                      task_id:
                        type: string
                        description: |-
                          所查询的任务 ID。

                          查询任务的 task_id
                      task_status:
                        type: string
                        description: |-
                          任务状态。包含多个子任务时，只要有一个子任务成功，整个任务即标记为 SUCCEEDED，失败的子任务会在 output 中显示错误信息。

                          任务状态

                          - 对于包含多个子任务的任务，只要有一个子任务成功，整个任务会被标记为成功

                          - 对于失败的子任务，会在 output 中展示具体报错
                      submit_time:
                        type: string
                        description: 任务提交时间。
                      scheduled_time:
                        type: string
                        description: |-
                          任务开始执行时间。

                          任务调度时间，即开始执行时间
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
                        description: |-
                          子任务状态统计。

                          任务指标，包含子任务状态的统计信息
                      code:
                        type: string
                        description: |-
                          错误码，仅在失败时返回。

                          错误码，仅在任务失败时返回
                      message:
                        type: string
                        description: |-
                          错误信息，仅在失败时返回。

                          错误信息，仅任务失败时返回
                    description: |-
                      成功时包含任务结果，失败时包含错误码和错误信息。对于包含多个子任务的请求，可能同时包含结果和错误信息。

                      - 任务成功时，`output` 包含模型生成的结果对象，具体内容因任务类型而异

                      - 任务失败或部分失败时，`output` 会返回对应的 `code` 和 `message`，说明失败原因

                      - 对于包含多个子任务的任务，`output` 可能同时包含成功的子任务结果和失败的错误信息
                  usage:
                    type: object
                    properties:
                      image_count:
                        type: integer
                    description: |-
                      本次请求的计费信息，因任务类型而异。

                      本次请求产生的计量信息，根据实际任务的不同，相关的计量信息也有所不同
                  code:
                    type: string
                    description: |-
                      错误码，仅在失败时返回。

                      调用失败的时候返回的错误码
                  message:
                    type: string
                    description: |-
                      错误信息，仅在失败时返回。

                      调用失败的时候返回的错误信息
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
          label: cURL
          source: |-
            curl -X GET 'https://maas.qianwenaiapi.com/api/v1/tasks/?start_time=xxx&end_time=xxx&status=xxx' \
            --header "Authorization: Bearer $DASHSCOPE_API_KEY"
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
````
