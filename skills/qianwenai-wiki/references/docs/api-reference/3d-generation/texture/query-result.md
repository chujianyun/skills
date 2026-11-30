> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Tripo-贴图：查询任务结果

> 查询Tripo贴图任务状态，获取贴图后的3D模型和预览图。

使用[创建贴图任务](/api-reference/3d-generation/texture)返回的 `task_id` 查询结果。

## 轮询与下载

- 首次在提交任务 **10 秒**后查询，之后每 **15～30 秒**查询一次，直到任务成功或失败。
- 任务 ID 有效期为 **24 小时**，过期后返回 `UNKNOWN`。
- 任务成功后，通过 `model_url` 下载贴图后的模型；`pbr_model_url` 按需返回。模型和预览图链接有效期为 **2 小时**，请及时下载。
- 查询接口默认 RPS 为 **20**。如需事件通知，请[配置异步任务回调](/developer-guides/run-and-scale/async-task-management)。
- 批量查询、取消任务等操作请参见[管理异步任务](/api-reference/more/manage-asynchronous-tasks)。

## 错误码

如果模型调用失败并返回报错信息，请参见[错误信息](/api-reference/preparation/error-messages)进行解决。

## OpenAPI

````yaml get /api/v1/tasks/{task_id}
openapi: 3.0.3
info:
  title: Tripo-贴图
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - bearerAuth: []
paths:
  /api/v1/tasks/{task_id}:
    get:
      summary: 查询任务结果
      operationId: tripo_texture_api_reference_get__api_v1_tasks__task_id_
      parameters:
        - name: task_id
          in: path
          required: true
          schema:
            type: string
          description: 任务 ID，使用提交任务返回的 task_id。
      responses:
        "200":
          description: 任务状态查询成功。HTTP 200 表示查询请求成功；任务是否执行成功请检查 output.task_status。FAILED 和 UNKNOWN 等状态也通过此响应返回。
          content:
            application/json:
              schema:
                type: object
                properties:
                  output:
                    type: object
                    properties:
                      task_status:
                        type: string
                        description: 任务状态：PENDING（排队中）、RUNNING（处理中）、SUCCEEDED（成功）、FAILED（失败）、CANCELED（取消）、UNKNOWN（不存在或已过期）。
                        enum:
                          - PENDING
                          - RUNNING
                          - SUCCEEDED
                          - FAILED
                          - CANCELED
                          - UNKNOWN
                      task_id:
                        type: string
                        description: 任务ID。查询有效期24小时。
                      submit_time:
                        type: string
                        description: 任务提交时间。格式为 YYYY-MM-DD HH:mm:ss.SSS。
                      scheduled_time:
                        type: string
                        description: 任务执行时间。格式为 YYYY-MM-DD HH:mm:ss.SSS。
                      end_time:
                        type: string
                        description: 任务完成时间。格式为 YYYY-MM-DD HH:mm:ss.SSS。
                      results:
                        type: array
                        items:
                          type: object
                          properties:
                            rendered_image_url:
                              type: string
                              description: 3D模型预览渲染图的URL。
                            model_url:
                              type: string
                              description: 贴图后3D模型的URL。有效期2小时，请及时下载。
                            pbr_model_url:
                              type: string
                              description: PBR材质模型的URL。按需返回。
                        description: 贴图结果列表。仅在 task_status 为 SUCCEEDED 时返回。各URL均为带签名的临时链接，有效期2小时，请及时下载。
                      code:
                        type: string
                        description: 请求失败的错误码。请求成功时不会返回此参数，详情请参见[错误码](/api-reference/preparation/error-messages)。
                      message:
                        type: string
                        description: 请求失败的详细信息。请求成功时不会返回此参数，详情请参见[错误码](/api-reference/preparation/error-messages)。
                    description: 任务输出信息。
                  request_id:
                    type: string
                    description: 请求唯一标识。可用于请求明细溯源和问题排查。
                  usage:
                    type: object
                    properties:
                      3d_task_type:
                        type: string
                        description: 任务类型。贴图固定为`texture`。
                        enum:
                          - texture
                      credits_consumed:
                        type: integer
                        description: 本次任务消耗的积分，等于`texture_quality`。
                      texture_quality:
                        type: integer
                        description: 生成贴图消耗的积分，按贴图质量计算。
                    description: 输出信息统计。仅在任务成功时返回，任务失败时不返回。
                  code:
                    type: string
                    description: 请求失败的错误码。请求成功时不会返回此参数，详情请参见[错误码](/api-reference/preparation/error-messages)。
                  message:
                    type: string
                    description: 请求失败的详细信息。请求成功时不会返回此参数，详情请参见[错误码](/api-reference/preparation/error-messages)。
              examples:
                succeeded:
                  summary: 任务执行成功
                  value:
                    request_id: 26070204-a08e-998e-9366-xxxxxx
                    output:
                      task_id: 0cc7f681-4547-4183-af5e-xxxxxx
                      task_status: SUCCEEDED
                      submit_time: 2026-10-19 09:20:29.666
                      scheduled_time: 2026-10-19 09:20:29.731
                      end_time: 2026-10-19 09:21:36.232
                      results:
                        - rendered_image_url: https://openapi.cdn.tripo3d.com/xxxx/legacy_mesh.webp?auth_key=xxxx
                          model_url: https://openapi.cdn.tripo3d.com/xxxx/tripo_texture_xxxx.glb?auth_key=xxxx
                    usage:
                      3d_task_type: texture
                      credits_consumed: 10
                      texture_quality: 10
                failed:
                  summary: 任务执行失败
                  value:
                    request_id: e5d70b02-ebd3-98ce-9fe8-xxxxxx
                    output:
                      task_id: 86ecf553-d340-4e21-af6e-xxxxxx
                      task_status: FAILED
                      code: InvalidParameter
                      message: The parameter is invalid xxxxxx
                unknown:
                  summary: 任务查询过期
                  value:
                    request_id: a4de7c32-7057-9f82-8581-xxxxxx
                    output:
                      task_id: 502a00b1-19d9-4839-a82f-xxxxxx
                      task_status: UNKNOWN
        "400":
          description: 请求参数无效。根据错误信息检查参数、请求格式和接口要求。
          content:
            application/json:
              schema:
                type: object
                properties:
                  code:
                    type: string
                    description: 请求失败的错误码。请求成功时不会返回此参数，详情请参见[错误码](/api-reference/preparation/error-messages)。
                  message:
                    type: string
                    description: 请求失败的详细信息。请求成功时不会返回此参数，详情请参见[错误码](/api-reference/preparation/error-messages)。
                  request_id:
                    type: string
                    description: 请求唯一标识。可用于请求明细溯源和问题排查。
              example:
                code: InvalidParameter
                message: The parameter is invalid.
                request_id: 7438d53d-6eb8-4596-8835-xxxxxx
        "401":
          description: API Key 无效或缺失，鉴权失败。
          content:
            application/json:
              schema:
                type: object
                properties:
                  code:
                    type: string
                    description: 请求失败的错误码。请求成功时不会返回此参数，详情请参见[错误码](/api-reference/preparation/error-messages)。
                  message:
                    type: string
                    description: 请求失败的详细信息。请求成功时不会返回此参数，详情请参见[错误码](/api-reference/preparation/error-messages)。
                  request_id:
                    type: string
                    description: 请求唯一标识。可用于请求明细溯源和问题排查。
              example:
                code: InvalidApiKey
                message: No API-key provided.
                request_id: 7438d53d-6eb8-4596-8835-xxxxxx
      x-codeSamples:
        - lang: curl
          label: 查询任务结果
          source: |-
            curl -X GET https://maas.qianwenaiapi.com/api/v1/tasks/{task_id} \
            --header "Authorization: Bearer $DASHSCOPE_API_KEY"
      description: 首次在提交任务10秒后查询，之后每15～30秒轮询。task_id有效期24小时，过期后返回UNKNOWN。查询接口默认RPS为20。模型和预览图URL有效期2小时，请及时下载。
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
````
