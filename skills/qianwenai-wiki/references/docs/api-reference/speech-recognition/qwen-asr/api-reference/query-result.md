> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 非实时语音识别（Qwen-ASR）API参考：查询任务结果

> 查询任务结果的请求参数、响应和代码示例。

完整调用流程、参数说明和示例见[非实时语音识别（Qwen-ASR）API参考](/api-reference/speech-recognition/qwen-asr/api-reference)。

## OpenAPI

````yaml get /api/v1/tasks/{task_id}
openapi: 3.0.3
info:
  title: 非实时语音识别（Qwen-ASR）API参考
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - bearerAuth: []
paths:
  /api/v1/tasks/{task_id}:
    get:
      summary: 查询任务结果
      operationId: qwen_asr_api_reference_get__api_v1_tasks__task_id_
      parameters:
        - name: task_id
          in: path
          required: true
          schema:
            type: string
          description: "**（必选）** 任务ID。将[提交任务](/developer-guides/speech/asr)返回结果中的task_id作为参数传入，查询语音识别结果。"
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
                    description: 本次调用的唯一标识符。
                  output:
                    type: object
                    properties:
                      task_id:
                        type: string
                        description: 任务ID。该ID在查询语音识别任务接口中作为请求参数传入。
                      task_status:
                        type: string
                        description: |-
                          任务状态：
                          - PENDING：任务排队中
                          - RUNNING：任务处理中
                          - SUCCEEDED：任务执行成功
                          - FAILED：任务执行失败
                          - UNKNOWN：任务不存在或状态未知

                          任务状态：

                          - PENDING：任务排队中
                          - RUNNING：任务处理中
                          - SUCCEEDED：任务执行成功
                          - FAILED：任务执行失败
                          - UNKNOWN：任务不存在或状态未知
                      submit_time:
                        type: string
                        description: 任务提交时间。
                      scheduled_time:
                        type: string
                      task_metrics:
                        type: object
                        properties:
                          TOTAL:
                            type: integer
                            description: 子任务总数。
                          SUCCEEDED:
                            type: integer
                            description: 子任务成功数。
                          FAILED:
                            type: integer
                            description: 子任务失败数。
                        description: 任务指标，包含子任务状态的统计信息。
                      end_time:
                        type: string
                        description: 任务结束时间。
                      result:
                        type: object
                        properties:
                          transcription_url:
                            type: string
                            description: |-
                              识别结果文件的下载 URL，链接有效期为 24 小时。过期后无法查询任务，也无法通过先前的 URL 下载结果。
                              识别结果以 JSON 文件保存，可通过该链接下载文件，或直接使用 HTTP 请求读取文件内容。
                               详情参见[异步调用识别结果说明](/api-reference/speech-recognition/qwen-asr/api-reference#异步调用识别结果说明)。

                              识别结果文件的下载 URL，链接有效期为 24 小时。过期后无法查询任务，也无法通过先前的 URL 下载结果。
                              识别结果以 JSON 文件保存，可通过该链接下载文件，或直接使用 HTTP 请求读取文件内容。
                               详情参见[异步调用识别结果说明](/developer-guides/speech/asr)。

                              识别结果文件的下载 URL，链接有效期为 24 小时。过期后无法查询任务，也无法通过先前的 URL 下载结果。
                              识别结果以 JSON 文件保存，可通过该链接下载文件，或直接使用 HTTP 请求读取文件内容。

                              详情参见[异步调用识别结果说明](/developer-guides/speech/asr)。
                        description: 语音识别结果。
                      code:
                        type: string
                        description: 错误码，仅在任务失败时返回。
                      message:
                        type: string
                        description: 错误信息，仅任务失败时返回。
                      schedule_time:
                        type: string
                        description: 任务调度时间，即开始执行时间。
                      usage:
                        type: object
                        description: 本次请求的Token消耗信息。
                        properties:
                          seconds:
                            type: integer
                            description: 千问3-ASR-Flash音频时长（秒）。
                    description: 调用结果信息。
                  usage:
                    type: object
                    properties:
                      seconds:
                        type: integer
              examples:
                example1:
                  value:
                    request_id: 92e3decd-0c69-47a8-************
                    output:
                      task_id: 8fab76d0-0eed-4d20-************
                      task_status: PENDING
                example2:
                  value:
                    request_id: 6769df07-2768-4fb0-ad59-************
                    output:
                      task_id: 9be1700a-0f8e-4778-be74-************
                      task_status: RUNNING
                      submit_time: 2025-10-27 14:19:31.150
                      scheduled_time: 2025-10-27 14:19:31.233
                      task_metrics:
                        TOTAL: 1
                        SUCCEEDED: 0
                        FAILED: 0
                example3:
                  value:
                    request_id: 1dca6c0a-0ed1-4662-aa39-************
                    output:
                      task_id: 8fab76d0-0eed-4d20-929f-************
                      task_status: SUCCEEDED
                      submit_time: 2025-10-27 13:57:45.948
                      scheduled_time: 2025-10-27 13:57:46.018
                      end_time: 2025-10-27 13:57:47.079
                      result:
                        transcription_url: http://dashscope-result-bj.oss-cn-beijing.aliyuncs.com/pre/pre-funasr-mlt-v1/20251027/13%3A57/7a3a8236-ffd1-4099-a280-0299686ac7da.json?Expires=1761631066&OSSAccessKeyId=YOUR_ACCESS_KEY_ID&Signature=YOUR_SIGNATURE&response-content-disposition=attachment%3Bfilename%3D7a3a8236-ffd1-4099-a280-0299686ac7da.json
                    usage:
                      seconds: 3
                example4:
                  value:
                    request_id: 3d141841-858a-466a-9ff9-************
                    output:
                      task_id: c58c7951-7789-4557-9ea3-************
                      task_status: FAILED
                      submit_time: 2025-10-27 15:06:06.915
                      scheduled_time: 2025-10-27 15:06:06.967
                      end_time: 2025-10-27 15:06:07.584
                      code: FILE_403_FORBIDDEN
                      message: FILE_403_FORBIDDEN
      x-codeSamples:
        - lang: bash
          label: cURL
          source: |-
            curl --location --request GET 'https://maas.qianwenaiapi.com/api/v1/tasks/{task_id}' \
            --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
            --header "Content-Type: application/json"
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：DASHSCOPE_API_KEY = "sk-xxx"
            DASHSCOPE_API_KEY = os.getenv("DASHSCOPE_API_KEY")

            # 替换为实际的task_id
            task_id = "xxx"
            url = f"https://maas.qianwenaiapi.com/api/v1/tasks/{task_id}"

            headers = {
                "Authorization": f"Bearer {DASHSCOPE_API_KEY}",
                "Content-Type": "application/json"
            }

            response = requests.get(url, headers=headers)
            print(response.json())
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
````
