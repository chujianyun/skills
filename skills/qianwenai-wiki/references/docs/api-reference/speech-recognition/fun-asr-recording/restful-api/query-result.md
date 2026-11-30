> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Fun-ASR非实时语音识别HTTP API参考：查询任务结果

> 查询任务结果的请求参数、响应和代码示例。

完整调用流程、参数说明和示例见[Fun-ASR非实时语音识别HTTP API参考](/api-reference/speech-recognition/fun-asr-recording/restful-api)。

## OpenAPI

````yaml get /api/v1/tasks/{task_id}
openapi: 3.0.3
info:
  title: Fun-ASR非实时语音识别HTTP API参考
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - bearerAuth: []
paths:
  /api/v1/tasks/{task_id}:
    get:
      summary: 查询任务结果
      operationId: fun_asr_recorded_speech_recognition_http_api_get__api_v1_tasks__task_id_
      parameters:
        - name: task_id
          in: path
          required: true
          schema:
            type: string
          description: "**（必选）** **提示：** 该参数为URL路径参数，无请求参数。 查询任务需指定其ID，该ID为[提交任务接口](/api-reference/speech-recognition/fun-asr-recording/restful-api)被调用后返回的`task_id`。"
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
                          任务状态。提交成功时返回`PENDING`。

                          被查询任务的状态。 **说明：** 当任务包含多个子任务时，只要存在任一子任务成功，整个任务状态将标记为`SUCCEEDED`，需通过`subtask_status`字段判断具体子任务结果。

                          被查询任务的状态。

                          当任务包含多个子任务时，只要存在任一子任务成功，整个任务状态将标记为`SUCCEEDED`，需通过`subtask_status`字段判断具体子任务结果。
                      task_id:
                        type: string
                        description: |-
                          任务ID。该ID在[查询任务接口](/api-reference/speech-recognition/fun-asr-recording/restful-api#查询任务接口)中作为string传入。

                          被查询任务的ID。

                          任务ID。该ID在[查询任务接口](/api-reference/speech-recognition/fun-asr-recording/restful-api)中作为[string](/api-reference/speech-recognition/fun-asr-recording/restful-api)传入。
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
                              description: |-
                                获取识别结果对应的链接。该链接有效期为24小时，超时后无法查询任务或通过先前查询结果中的URL下载结果。 识别结果保存为JSON文件，您可以通过上述链接下载该文件或直接通过HTTP请求读取该文件中的内容。JSON数据中各字段含义请参见[识别结果说明](/api-reference/speech-recognition/fun-asr-recording/restful-api#识别结果说明)。

                                获取识别结果对应的链接。该链接有效期为24小时，超时后无法查询任务或通过先前查询结果中的URL下载结果。 识别结果保存为JSON文件，您可以通过上述链接下载该文件或直接通过HTTP请求读取该文件中的内容。JSON数据中各字段含义请参见[识别结果说明](/api-reference/speech-recognition/fun-asr-recording/restful-api)。

                                获取识别结果对应的链接。该链接有效期为24小时，超时后无法查询任务或通过先前查询结果中的URL下载结果。

                                识别结果保存为JSON文件，您可以通过上述链接下载该文件或直接通过HTTP请求读取该文件中的内容。JSON数据中各字段含义请参见[识别结果说明](/api-reference/speech-recognition/fun-asr-recording/restful-api)。
                            subtask_status:
                              type: string
                              description: 子任务状态。
                            code:
                              type: string
                              description: |-
                                **提示：** 仅当子任务失败时返回。 子任务失败的错误码。

                                仅当子任务失败时返回。

                                子任务失败的错误码。
                            message:
                              type: string
                              description: |-
                                **提示：** 仅当子任务失败时返回。 子任务失败的错误信息。

                                仅当子任务失败时返回。

                                子任务失败的错误信息。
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
                    description: |-
                      提交任务返回的数据。

                      查询任务返回的数据。
                  request_id:
                    type: string
                    description: 本次调用的唯一标识符。
                  usage:
                    type: object
                    properties:
                      duration:
                        type: integer
              examples:
                example1:
                  value:
                    output:
                      task_status: PENDING
                      task_id: c2e5d63b-96e1-4607-bb91-************
                    request_id: 77ae55ae-be17-97b8-9942--************
                example2:
                  value:
                    request_id: f9e1afad-94d3-997e-a83b-************
                    output:
                      task_id: f86ec806-4d73-485f-a24f-************
                      task_status: SUCCEEDED
                      submit_time: 2024-09-12 15:11:40.041
                      scheduled_time: 2024-09-12 15:11:40.071
                      end_time: 2024-09-12 15:11:40.903
                      results:
                        - file_url: "{YOUR_AUDIO_URL}"
                          transcription_url: https://dashscope-result-bj.oss-cn-beijing.aliyuncs.com/pre/filetrans-16k/20240912/15%3A11/409a4b92-445b-4dd8-8c1d-f110954d82d8-1.json?Expires=1726211500&OSSAccessKeyId=YOUR_ACCESS_KEY_ID&Signature=YOUR_SIGNATURE
                          subtask_status: SUCCEEDED
                      task_metrics:
                        TOTAL: 1
                        SUCCEEDED: 1
                        FAILED: 0
                    usage:
                      duration: 9
      x-codeSamples:
        - lang: bash
          label: 上下文
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/tasks/{task_id}' \
                 --header "Authorization: Bearer $DASHSCOPE_API_KEY"
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
````
