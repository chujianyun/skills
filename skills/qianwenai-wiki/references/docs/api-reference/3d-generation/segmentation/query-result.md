> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Tripo-网格分割：查询任务结果

> 查询任务结果的请求参数、响应和代码示例。

使用[Tripo-网格分割](/api-reference/3d-generation/segmentation)返回的 `task_id` 查询结果。

## 轮询与下载

- 首次在提交任务 **10 秒**后查询，之后每 **15～30 秒**查询一次，直到任务成功或失败。
- 任务 ID 有效期为 **24 小时**，过期后返回 `UNKNOWN`。
- 任务成功后下载结果文件。结果 URL 有效期为 **2 小时**，请及时下载。
- 查询接口默认 RPS 为 **20**。事件通知请参见[异步任务回调](/developer-guides/run-and-scale/async-task-management)，批量查询和取消任务请参见[管理异步任务](/api-reference/more/manage-asynchronous-tasks)。

## 错误码

如果调用失败，请参见[错误信息](/api-reference/preparation/error-messages)。

## OpenAPI

````yaml get /api/v1/tasks/{task_id}
openapi: 3.0.3
info:
  title: Tripo-网格分割
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - bearerAuth: []
paths:
  /api/v1/tasks/{task_id}:
    get:
      summary: 查询任务结果
      operationId: tripo_segmentation_api_reference_get__api_v1_tasks__task_id_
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
                    description: 任务输出信息。
                    properties:
                      task_id:
                        type: string
                        description: 任务ID。查询有效期24小时。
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
                          properties:
                            model_url:
                              type: string
                              description: 3D模型的URL。
                            seg_model_url:
                              type: string
                              description: 分割后模型的URL。
                            rendered_image_url:
                              type: string
                              description: 3D模型预览渲染图的URL。
                        description: 分割结果列表。仅在 task_status 为 SUCCEEDED 时返回。各URL均为带签名的临时链接，有效期2小时，请及时下载。
                      code:
                        type: string
                        description: 请求失败的错误码。请求成功时不会返回此参数，详情请参见[错误码](/api-reference/preparation/error-messages)。
                      message:
                        type: string
                        description: 请求失败的详细信息。请求成功时不会返回此参数，详情请参见[错误码](/api-reference/preparation/error-messages)。
                  usage:
                    type: object
                    description: 输出信息统计。仅在任务成功时返回，任务失败时不返回。
                    properties:
                      3d_task_type:
                        type: string
                        description: 任务类型。网格分割固定为`mesh-segmentation`。
                      credits_consumed:
                        type: integer
                        description: 本次任务消耗的积分。网格分割按次计费，无额外计费参数。
              examples:
                example1:
                  summary: 任务执行成功
                  value:
                    request_id: 187211b1-f86e-99b4-955f-xxxxxx
                    output:
                      task_id: d3ccfd45-e2ba-4fce-9b20-xxxxxx
                      task_status: SUCCEEDED
                      submit_time: 2026-10-19 09:48:34.962
                      scheduled_time: 2026-10-19 09:48:35.031
                      end_time: 2026-10-19 09:52:08.491
                      results:
                        - rendered_image_url: https://openapi.cdn.tripo3d.com/xxxx/legacy_mesh.webp?auth_key=xxxx
                          model_url: https://openapi.cdn.tripo3d.com/xxxx/tripo_mesh_seg_xxxx.glb?auth_key=xxxx
                          seg_model_url: https://openapi.cdn.tripo3d.com/xxxx/tripo_mesh_seg_xxxx.glb?auth_key=xxxx
                    usage:
                      3d_task_type: mesh-segmentation
                      credits_consumed: 40
                example2:
                  summary: 任务执行失败
                  value:
                    request_id: e5d70b02-ebd3-98ce-9fe8-xxxxxx
                    output:
                      task_id: 86ecf553-d340-4e21-af6e-xxxxxx
                      task_status: FAILED
                      code: InvalidParameter
                      message: The parameter is invalid xxxxxx
                example3:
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
                  message:
                    type: string
                  request_id:
                    type: string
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
                  message:
                    type: string
                  request_id:
                    type: string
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
      description: 首次在提交任务10秒后查询，之后每15～30秒轮询。任务ID有效期24小时；过期后返回UNKNOWN。结果URL有效期2小时，请及时下载。查询接口默认RPS为20。
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
````
