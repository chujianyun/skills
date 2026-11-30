> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Paraformer非实时语音识别HTTP API：查询任务结果

> 查询任务结果的请求参数、响应和代码示例。

完整调用流程、参数说明和示例见[Paraformer非实时语音识别HTTP API](/api-reference/speech-recognition/paraformer-asr-file/api-reference)。

## OpenAPI

````yaml get /api/v1/tasks/{task_id}
openapi: 3.0.3
info:
  title: Paraformer非实时语音识别HTTP API
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - bearerAuth: []
paths:
  /api/v1/tasks/{task_id}:
    get:
      summary: 查询任务结果
      operationId: paraformer_recorded_speech_recognition_restful_api_get__api_v1_tasks__task_id_
      parameters:
        - name: task_id
          in: path
          required: true
          schema:
            type: string
          description: |-
            任务 ID，使用提交任务返回的 task_id。

            查询任务需指定其ID，该ID为[提交任务接口](/api-reference/speech-recognition/paraformer-asr-file/api-reference)被调用后返回的`task_id`。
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

                          被查询任务的状态。
                          当任务包含多个子任务时，只要存在任一子任务成功，整个任务状态将标记为`SUCCEEDED`，需通过`subtask_status`字段判断具体子任务结果。
                      task_id:
                        type: string
                        description: 被查询任务的ID。
                      submit_time:
                        type: string
                      scheduled_time:
                        type: string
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
                                获取识别结果对应的链接。该链接有效期为24小时，超时后无法查询任务或通过先前查询结果中的URL下载结果。
                                识别结果保存为JSON文件，您可以通过上述链接下载该文件或直接通过HTTP请求读取该文件中的内容。
                                JSON数据中各字段含义请参见[识别结果说明](/api-reference/speech-recognition/paraformer-asr-file/api-reference)。
                            subtask_status:
                              type: string
                              description: 子任务状态。
                      task_metrics:
                        type: object
                        properties:
                          TOTAL:
                            type: integer
                          SUCCEEDED:
                            type: integer
                          FAILED:
                            type: integer
                  request_id:
                    type: string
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
          label: cURL
          source: "curl --location 'https://maas.qianwenaiapi.com/api/v1/tasks/{task_id}' --header \"Authorization: Bearer $DASHSCOPE_API_KEY\""
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
````
