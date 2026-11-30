> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 非实时语音识别（Qwen-ASR）API参考：DashScope 同步调用

> DashScope 同步调用的请求参数、响应和代码示例。

完整调用流程、参数说明和示例见[非实时语音识别（Qwen-ASR）API参考](/api-reference/speech-recognition/qwen-asr/api-reference)。

## OpenAPI

````yaml post /api/v1/services/aigc/multimodal-generation/generation
openapi: 3.0.3
info:
  title: 非实时语音识别（Qwen-ASR）API参考
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - bearerAuth: []
paths:
  /api/v1/services/aigc/multimodal-generation/generation:
    post:
      summary: DashScope 同步调用
      operationId: qwen_asr_api_reference_post__api_v1_services_aigc_multimodal_generation_generation
      parameters:
        - name: X-DashScope-SSE
          in: header
          required: false
          schema:
            type: string
            enum:
              - enable
          description: 仅流式输出时设置为 enable。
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
                      choices:
                        type: array
                        items:
                          type: object
                          properties:
                            finish_reason:
                              type: string
                              description: |-
                                有三种情况：
                                - 正在生成时为null；
                                - 因模型输出自然结束，或触发输入参数中的stop条件而结束时为stop；
                                - 因生成长度过长而结束为length。

                                有三种情况：

                                - 正在生成时为null；
                                - 因模型输出自然结束，或触发输入参数中的stop条件而结束时为stop；
                                - 因生成长度过长而结束为length。
                            message:
                              type: object
                              properties:
                                annotations:
                                  type: array
                                  items:
                                    type: object
                                    properties:
                                      language:
                                        type: string
                                        description: |-
                                          被识别音频的语种。当请求参数`language`已指定语种时，该值与所指定的参数一致。
                                          - zh：中文（普通话、四川话、闽南语、吴语）
                                          - yue：粤语
                                          - en：英文
                                          - ja：日语
                                          - de：德语
                                          - ko：韩语
                                          - ru：俄语
                                          - fr：法语
                                          - pt：葡萄牙语
                                          - ar：阿拉伯语
                                          - it：意大利语
                                          - es：西班牙语
                                          - hi：印地语
                                          - id：印尼语
                                          - th：泰语
                                          - tr：土耳其语
                                          - uk：乌克兰语
                                          - vi：越南语
                                          - cs：捷克语
                                          - da：丹麦语
                                          - fil：菲律宾语
                                          - fi：芬兰语
                                          - is：冰岛语
                                          - ms：马来语
                                          - no：挪威语
                                          - pl：波兰语
                                          - sv：瑞典语
                                      type:
                                        type: string
                                        description: 固定为`audio_info`，表示音频信息。
                                        enum:
                                          - audio_info
                                      emotion:
                                        type: string
                                        description: |-
                                          被识别音频的情感。支持的情感如下：
                                          - `surprised`：惊讶
                                          - `neutral`：平静
                                          - `happy`：愉快
                                          - `sad`：悲伤
                                          - `disgusted`：厌恶
                                          - `angry`：愤怒
                                          - `fearful`：恐惧

                                          被识别音频的情感。支持的情感如下：

                                          - `surprised`：惊讶
                                          - `neutral`：平静
                                          - `happy`：愉快
                                          - `sad`：悲伤
                                          - `disgusted`：厌恶
                                          - `angry`：愤怒
                                          - `fearful`：恐惧
                                  description: 输出标注信息（如语种）
                                content:
                                  type: array
                                  items:
                                    type: object
                                    properties:
                                      text:
                                        type: string
                                        description: 语音识别结果。
                                  description: 输出消息的内容。
                                role:
                                  type: string
                                  description: 输出消息的角色，固定为assistant。
                              description: 模型输出的消息对象。
                        description: 模型的输出信息。当result_format为message时返回choices参数。
                    description: 调用结果信息。
                  usage:
                    type: object
                    properties:
                      input_tokens_details:
                        type: object
                        properties:
                          text_tokens:
                            type: integer
                            description: 无需关注该参数。
                        description: 千问3-ASR-Flash输入内容长度（Token）。
                      output_tokens_details:
                        type: object
                        properties:
                          text_tokens:
                            type: integer
                            description: 千问3-ASR-Flash输出的识别结果文本长度（Token）。
                        description: 千问3-ASR-Flash输出内容长度（Token）。
                      seconds:
                        type: integer
                        description: 千问3-ASR-Flash音频时长（秒）。
                    description: 本次请求的Token消耗信息。
                  request_id:
                    type: string
                    description: |-
                      本次调用的唯一标识符。 > Java SDK返回参数为**requestId。**

                      本次调用的唯一标识符。

                      > Java SDK返回参数为**requestId。**
              examples:
                example1:
                  value:
                    output:
                      choices:
                        - finish_reason: stop
                          message:
                            annotations:
                              - language: zh
                                type: audio_info
                                emotion: neutral
                            content:
                              - text: 欢迎使用阿里云。
                            role: assistant
                    usage:
                      input_tokens_details:
                        text_tokens: 0
                      output_tokens_details:
                        text_tokens: 6
                      seconds: 1
                    request_id: 568e2bf0-d6f2-97f8-9f15-a57b11dc6977
            text/event-stream:
              schema:
                type: string
                description: SSE 流式响应。事件顺序、中间结果和最终结果见本页完整调用参考。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              anyOf:
                - type: object
                  properties:
                    model:
                      type: string
                      description: |-
                        **（必选）**

                        [模型](/developer-guides/speech/asr)名称。仅适用于千问3-ASR-Flash模型。
                    input:
                      type: object
                      properties:
                        messages:
                          type: array
                          items:
                            type: object
                            properties:
                              content:
                                type: array
                                items:
                                  type: object
                                  properties:
                                    audio:
                                      type: string
                              role:
                                type: string
                          description: |-
                            **（必选）**

                            消息列表。

                            > 通过HTTP调用时，请将**messages**放入 **input** 对象中。
                      required:
                        - messages
                    parameters:
                      type: object
                      properties:
                        asr_options:
                          type: object
                          properties:
                            enable_itn:
                              type: boolean
                              description: |-
                                （可选）默认值为`false`

                                是否启用ITN（Inverse Text Normalization，逆文本标准化）。该功能仅适用于中文和英文音频。

                                开启后，语音识别结果中的中文数字（如"一百二十三"）或英文数字（如"one hundred"）将自动转换为阿拉伯数字（如"123"）。

                                参数值：

                                - true：开启；
                                - false：关闭。
                          description: |-
                            （可选）

                            用来指定某些功能是否启用。

                            仅千问3-ASR-Flash支持该参数。
                  title: DashScope同步调用
                  required:
                    - model
                - type: object
                  properties:
                    model:
                      type: string
                      description: |-
                        **（必选）**

                        [模型](/developer-guides/speech/asr)名称。仅适用于千问3-ASR-Flash模型。
                    input:
                      type: object
                      properties:
                        messages:
                          type: array
                          items:
                            type: object
                            properties:
                              content:
                                type: array
                                items:
                                  type: object
                                  properties:
                                    audio:
                                      type: string
                              role:
                                type: string
                          description: |-
                            **（必选）**

                            消息列表。

                            > 通过HTTP调用时，请将**messages**放入 **input** 对象中。
                      required:
                        - messages
                    parameters:
                      type: object
                      properties:
                        incremental_output:
                          type: boolean
                        asr_options:
                          type: object
                          properties:
                            enable_itn:
                              type: boolean
                              description: |-
                                （可选）默认值为`false`

                                是否启用ITN（Inverse Text Normalization，逆文本标准化）。该功能仅适用于中文和英文音频。

                                开启后，语音识别结果中的中文数字（如"一百二十三"）或英文数字（如"one hundred"）将自动转换为阿拉伯数字（如"123"）。

                                参数值：

                                - true：开启；
                                - false：关闭。
                          description: |-
                            （可选）

                            用来指定某些功能是否启用。

                            仅千问3-ASR-Flash支持该参数。
                  title: DashScope同步调用
                  required:
                    - model
            examples:
              example1:
                summary: 请求参数 / 调用示例 / 输入内容：音频文件URL
                value:
                  model: qwen3-asr-flash
                  input:
                    messages:
                      - content:
                          - audio: "{YOUR_AUDIO_URL}"
                        role: user
                  parameters:
                    asr_options:
                      enable_itn: false
              example2:
                summary: 请求参数 / 调用示例 / cURL
                value:
                  model: qwen3-asr-flash
                  input:
                    messages:
                      - content:
                          - audio: "{YOUR_AUDIO_URL}"
                        role: user
                  parameters:
                    incremental_output: true
                    asr_options:
                      enable_itn: false
      x-codeSamples:
        - lang: bash
          label: cURL
          source: |-
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation" \
            -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
            -H "Content-Type: application/json" \
            -H "X-DashScope-SSE: enable" \
            -d '{
                "model": "qwen3-asr-flash",
                "input": {
                    "messages": [
                        {
                            "content": [
                                {
                                    "audio": "{YOUR_AUDIO_URL}"
                                }
                            ],
                            "role": "user"
                        }
                    ]
                },
                "parameters": {
                    "incremental_output": true,
                    "asr_options": {
                        "enable_itn": false
                    }
                }
            }'
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
````
