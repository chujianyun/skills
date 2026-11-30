> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-Audio-ASR-Filetrans：查询任务结果

> 查询任务结果的请求参数、响应和代码示例。

完整调用流程、参数说明和示例见[Qwen-Audio-ASR-Filetrans HTTP API参考](/api-reference/speech-recognition/qwen-audio-asr-filetrans/http-api)。

## OpenAPI

````yaml get /api/v1/tasks/{task_id}
openapi: 3.0.3
info:
  title: Qwen-Audio-ASR-Filetrans HTTP API
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - bearerAuth: []
paths:
  /api/v1/tasks/{task_id}:
    get:
      summary: 查询任务结果
      operationId: qwen_audio_filetrans_fun_asr_recorded_speech_recognition_http_api_get__api_v1_tasks__task_id_
      parameters:
        - name: task_id
          in: path
          required: true
          schema:
            type: string
          description: 提交任务时返回的 `output.task_id`，填入请求 URL 的 `{task_id}` 路径段。
      responses:
        "200":
          description: 成功响应；异步任务的业务状态需检查 task_status。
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
                        description: |-
                          任务状态。

                          - `PENDING`：排队中。
                          - `RUNNING`：执行中。
                          - `SUCCEEDED`：当任务包含多个子任务时，只要其中一个子任务成功，整个任务的状态就会标记为 `SUCCEEDED`。请查看 `results[].subtask_status` 判断各文件的转写状态。
                          - `FAILED`：失败。查看 `code` 和 `message`。
                          - `UNKNOWN`：任务不存在或状态未知。
                        enum:
                          - PENDING
                          - RUNNING
                          - SUCCEEDED
                          - FAILED
                          - UNKNOWN
                      task_id:
                        type: string
                        description: 被查询任务的ID。
                      submit_time:
                        type: string
                        description: 任务提交时间。
                      scheduled_time:
                        type: string
                        description: 任务被调度执行的时间。
                      end_time:
                        type: string
                        description: 任务结束时间，日期时间字符串。下载识别结果中的句/词 end_time 是以毫秒计的音频时间戳，二者不同。
                      results:
                        type: array
                        items:
                          type: object
                          properties:
                            file_url:
                              type: string
                              description: 文件转写任务中所处理的文件URL。
                            transcription_url:
                              type: string
                              description: 成功子任务的 JSON 结果文件地址，有效期为 24 小时。下载方式和数据结构见[下载识别结果](/api-reference/speech-recognition/qwen-audio-asr-filetrans/http-api#下载识别结果)。
                            subtask_status:
                              type: string
                              description: 子任务状态。
                            code:
                              type: string
                              description: 子任务失败的错误码。仅当子任务失败时返回。
                            message:
                              type: string
                              description: 子任务失败的错误信息。仅当子任务失败时返回。
                        description: 每个待识别音频文件对应的子任务结果列表。
                      task_metrics:
                        type: object
                        properties:
                          TOTAL:
                            type: integer
                            description: 子任务总数。
                          SUCCEEDED:
                            type: integer
                            description: 成功的子任务数。
                          FAILED:
                            type: integer
                            description: 失败的子任务数。
                        description: 任务整体执行情况统计。
                      code:
                        type: string
                        description: 任务失败时返回的错误码。
                      message:
                        type: string
                        description: 任务失败时返回的错误信息。
                    description: 查询任务返回的数据。
                  request_id:
                    type: string
                    description: 本次调用的唯一标识符。
                  usage:
                    type: object
                    properties:
                      duration:
                        type: integer
                        description: 已处理的音频时长，单位为秒。`qwen-audio-3.0-asr-flash-filetrans` 仅对识别为语音的部分计费，静音等非语音片段不计费。
                      input_tokens:
                        type: integer
                        description: 本次调用消耗的输入 Token 数。
                      output_tokens:
                        type: integer
                        description: 本次调用消耗的输出 Token 数。
                      total_tokens:
                        type: integer
                        description: 本次调用消耗的总 Token 数，等于 `input_tokens` 与 `output_tokens` 之和。
                    description: |-
                      用量信息。任务成功后返回。

                      - `qwen-audio-3.0-asr-flash-filetrans` 按识别的语音时长计费（`duration`）。
                      - `qwen-audio-3.1-asr-flash-filetrans` 按输入和输出 Token 计费（`input_tokens`、`output_tokens`），总数见 `total_tokens`。
              examples:
                success:
                  summary: 成功
                  value:
                    request_id: b0f27e9b-5edf-985b-9d9c-b00261806e85
                    output:
                      task_id: e5e1c28f-b60b-423f-a007-e73e92c4affe
                      task_status: SUCCEEDED
                      submit_time: 2026-11-26 23:40:27.017
                      scheduled_time: 2026-11-26 23:40:27.065
                      end_time: 2026-11-26 23:40:27.788
                      results:
                        - file_url: "{YOUR_AUDIO_URL}"
                          subtask_status: SUCCEEDED
                          transcription_url: https://example.com/result.json
                    usage:
                      duration: 6
                      total_tokens: 94
                      output_tokens: 16
                      input_tokens: 78
                failure:
                  summary: 失败
                  value:
                    request_id: a7ec39f3-becd-9927-9fac-cc0808100a00
                    output:
                      task_id: 70c92287-64f1-4bb5-b2fb-5717ff0f5cc0
                      task_status: FAILED
                      submit_time: 2026-11-26 23:40:27.757
                      scheduled_time: 2026-11-26 23:40:27.803
                      end_time: 2026-11-26 23:40:28.418
                      code: FILE_403_FORBIDDEN
                      message: FILE_403_FORBIDDEN
                      results:
                        - file_url: "{YOUR_AUDIO_URL}"
                          subtask_status: FAILED
      x-codeSamples:
        - lang: bash
          label: 查询任务结果
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/tasks/{task_id}' \
                 --header "Authorization: Bearer $DASHSCOPE_API_KEY"
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
````
