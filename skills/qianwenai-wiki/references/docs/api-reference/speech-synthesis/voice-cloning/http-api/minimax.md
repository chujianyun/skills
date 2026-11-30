> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 声音复刻HTTP API参考：MiniMax 声音复刻

> MiniMax 声音复刻的请求参数、响应和代码示例。

完整调用流程、参数说明和示例见[声音复刻HTTP API参考](/api-reference/speech-synthesis/voice-cloning/http-api)。

## OpenAPI

````yaml post /api/v1/services/aigc/multimodal-generation/generation
openapi: 3.0.3
info:
  title: 声音复刻HTTP API参考
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - bearerAuth: []
paths:
  /api/v1/services/aigc/multimodal-generation/generation:
    post:
      summary: MiniMax 声音复刻
      operationId: voice_clone_design_http_api_post__api_v1_services_aigc_multimodal_generation_generation
      parameters: []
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
                      voice_id:
                        type: string
                        description: 音色 ID，可用于语音合成接口的 `voice` 参数。
                      base_resp:
                        type: object
                        properties:
                          status_code:
                            type: integer
                            description: |-
                              状态码

                              - 0: 请求结果正常
                              - 1000：未知错误
                              - 1001：超时
                              - 1002：触发限流
                              - 1004：鉴权失败
                              - 1013：服务内部错误
                              - 2013：输入格式信息不正常
                              - 2038：无复刻权限，请检查账号认证状态

                              状态码
                              - 0: 请求结果正常
                              - 1000：未知错误
                              - 1001：超时
                              - 1002：触发限流
                              - 1004：鉴权失败
                              - 1013：服务内部错误
                              - 2013：输入格式信息不正常
                              - 2038：无复刻权限，请检查账号认证状态
                          status_msg:
                            type: string
                            description: 状态详情
                      demo_audio:
                        type: string
                        description: 链接形式的试听音频。
                      input_sensitive:
                        type: boolean
                        description: 输入音频是否命中风控。
                      input_sensitive_type:
                        type: integer
                        description: |-
                          输入音频命中风控的类型，取值为以下其一：

                          - 0：正常
                          - 1：严重违规
                          - 2：色情
                          - 3：广告
                          - 4：违禁
                          - 5：谩骂
                          - 6：暴恐
                          - 7：其他

                          输入音频命中风控的类型，取值为以下其一：
                          - 0：正常
                          - 1：严重违规
                          - 2：色情
                          - 3：广告
                          - 4：违禁
                          - 5：谩骂
                          - 6：暴恐
                          - 7：其他
                      voice_list:
                        type: array
                        items:
                          type: object
                          properties:
                            voice_id:
                              type: string
                              description: 音色 ID，可用于语音合成接口的 `voice` 参数。
                            target_model:
                              type: string
                              description: 驱动音色的目标模型（语音合成或实时语音对话）。
                            gmt_create:
                              type: string
                              description: 创建时间。
                            gmt_modified:
                              type: string
                              description: 修改时间。
                            status:
                              type: string
                              description: 音色状态，取值参见"音色状态说明"。
                        description: 查询到的音色列表。
                      gmt_create:
                        type: string
                        description: 创建时间。
                      resource_link:
                        type: string
                        description: 音频文件的URL地址。
                      target_model:
                        type: string
                        description: 驱动音色的语音合成模型。
                      gmt_modified:
                        type: string
                        description: 修改时间。
                      status:
                        type: string
                        description: 音色状态，取值参见"音色状态说明"。
                    description: |-
                      模型返回的数据。

                      模型返回的数据，更新操作返回空对象。

                      模型返回的数据，为空对象。
                  usage:
                    type: object
                    properties:
                      count:
                        type: integer
                        description: |-
                          创建的音色数量，固定为1。

                          固定为 1。
                      characters:
                        type: integer
                        description: 输入文本的字符数。
                    description: |-
                      本次请求用量信息。

                      本次请求的字符用量。
                  request_id:
                    type: string
                    description: 本次调用的唯一标识符。
              examples:
                example1:
                  value:
                    output:
                      voice_id: qwen-audio-3.0-tts-flash-myvoice-xxxxxx
                    usage:
                      count: 1
                    request_id: xxxx-xxxx-xxxx
                example2:
                  value:
                    output:
                      base_resp:
                        status_code: 0
                        status_msg: success
                      demo_audio: https://minimax-algeng-chat-tts.oss-cn-wulanchabu.aliyuncs.com/audio%2Feffect%2F05fdf023562aea84632d2a8c01c2366f_1773059375796_1311.mp3?Expires=1773232175&OSSAccessKeyId=YOUR_ACCESS_KEY_ID&Signature=YOUR_SIGNATURE
                      input_sensitive: false
                      input_sensitive_type: 0
                    usage:
                      characters: 18
                    request_id: b1160386-ebf1-913f-9275-ef176c5e1c91
                example3:
                  value:
                    output:
                      voice_list:
                        - voice_id: qwen-audio-3.0-tts-flash-myvoice-xxxxxx
                          target_model: qwen-audio-3.0-tts-flash
                          gmt_create: 2024-12-11 13:38:02
                          gmt_modified: 2024-12-11 13:38:02
                          status: OK
                    usage:
                      count: 1
                    request_id: xxxx-xxxx-xxxx
                example4:
                  value:
                    output:
                      gmt_create: 2024-12-11 13:38:02
                      resource_link: https://yourAudioFileUrl
                      target_model: qwen-audio-3.1-tts-plus
                      gmt_modified: 2024-12-11 13:38:02
                      status: OK
                    usage:
                      count: 1
                    request_id: xxxx-xxxx-xxxx
                example5:
                  value:
                    output: {}
                    usage:
                      count: 1
                    request_id: xxxx-xxxx-xxxx
                example6:
                  value:
                    output:
                      gmt_create: 2024-12-11 13:38:02
                      resource_link: https://yourAudioFileUrl
                      target_model: qwen-audio-3.0-tts-flash
                      gmt_modified: 2024-12-11 13:38:02
                      status: OK
                    usage:
                      count: 1
                    request_id: xxxx-xxxx-xxxx
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                input:
                  type: object
                  properties:
                    action:
                      type: string
                      description: |-
                        **（必选）**

                        需要进行的操作，支持设置为：`voice_clone`（声音克隆）

                        **（必选）** 需要进行的操作，支持设置为：`voice_clone`（声音克隆）
                      enum:
                        - voice_clone
                    voice_id:
                      type: string
                      description: |-
                        **（必选）**

                        克隆音色的 voice_id，正确示例："MiniMax001"。用户进行自定义 voice_id 时需注意：

                        - 自定义的 voice_id 长度范围[8,256]
                        - 首字符必须为英文字母
                        - 允许数字、字母、-、_
                        - 末位字符不可为 -、_
                        - voice_id 不可与已有 id 重复，否则会报错

                        该参数全局唯一，建议使用时间戳等个性化信息命名。

                        **（必选）** 克隆音色的 voice_id，正确示例："MiniMax001"。用户进行自定义 voice_id 时需注意：
                        - 自定义的 voice_id 长度范围[8,256]
                        - 首字符必须为英文字母
                        - 允许数字、字母、-、_
                        - 末位字符不可为 -、_
                        - voice_id 不可与已有 id 重复，否则会报错 **说明：** 该参数全局唯一，建议使用时间戳等个性化信息命名。
                    audio_url:
                      type: string
                      description: |-
                        **（必选）**

                        需要复刻的音频文件 URL，音频需符合以下规范：

                        - 音频格式需为：mp3、m4a、wav 格式
                        - 音频的时长最少应不低于 10 秒，最长应不超过 5 分钟
                        - 音频文件大小需不超过 20 MB

                        **（必选）** 需要复刻的音频文件 URL，音频需符合以下规范：
                        - 音频格式需为：mp3、m4a、wav 格式
                        - 音频的时长最少应不低于 10 秒，最长应不超过 5 分钟
                        - 音频文件大小需不超过 20 MB
                    text:
                      type: string
                      description: |-
                        **（必选）**

                        复刻声音期望试听的内容。限制 1000 字符以内。

                        试听将根据字符数正常收取语音合成费用，收费标准参见[MiniMax模型价格](/developer-guides/getting-started/pricing)。

                        - 语气词标签：仅当模型选择 `speech-2.8-hd` 或 `speech-2.8-turbo` 时，支持在文本中插入语气词标签。支持的语气词：`(laughs)`（笑声）、`(chuckle)`（轻笑）、`(coughs)`（咳嗽）、`(clear-throat)`（清嗓子）、`(groans)`（呻吟）、`(breath)`（正常换气）、`(pant)`（喘气）、`(inhale)`（吸气）、`(exhale)`（呼气）、`(gasps)`（倒吸气）、`(sniffs)`（吸鼻子）、`(sighs)`（叹气）、`(snorts)`（喷鼻息）、`(burps)`（打嗝）、`(lip-smacking)`（咂嘴）、`(humming)`（哼唱）、`(hissing)`（嘶嘶声）、`(emm)`（嗯）、`(whistles)`（口哨）、`(sneezes)`（喷嚏）、`(crying)`（抽泣）、`(applause)`（鼓掌）

                        **（必选）** 复刻声音期望试听的内容。限制 1000 字符以内。 **说明：** 试听将根据字符数正常收取语音合成费用，收费标准参见[MiniMax模型价格](/developer-guides/getting-started/pricing)。
                        - 语气词标签：仅当模型选择 `speech-2.8-hd` 或 `speech-2.8-turbo` 时，支持在文本中插入语气词标签。支持的语气词：`(laughs)`（笑声）、`(chuckle)`（轻笑）、`(coughs)`（咳嗽）、`(clear-throat)`（清嗓子）、`(groans)`（呻吟）、`(breath)`（正常换气）、`(pant)`（喘气）、`(inhale)`（吸气）、`(exhale)`（呼气）、`(gasps)`（倒吸气）、`(sniffs)`（吸鼻子）、`(sighs)`（叹气）、`(snorts)`（喷鼻息）、`(burps)`（打嗝）、`(lip-smacking)`（咂嘴）、`(humming)`（哼唱）、`(hissing)`（嘶嘶声）、`(emm)`（嗯）、`(whistles)`（口哨）、`(sneezes)`（喷嚏）、`(crying)`（抽泣）、`(applause)`（鼓掌）
                    clone_prompt:
                      type: object
                      description: |-
                        **（可选）**

                        音色复刻示例音频，提供本参数将有助于增强语音合成的音色相似度和稳定性。若使用本参数，需准备一小段示例音频。

                        **（可选）** 音色复刻示例音频，提供本参数将有助于增强语音合成的音色相似度和稳定性。若使用本参数，需准备一小段示例音频。
                      properties:
                        prompt_audio:
                          type: string
                          description: |-
                            **（可选）**

                            示例音频文件 URL，音频需符合以下规范：

                            - 音频格式需为：mp3、m4a、wav 格式
                            - 音频时长小于 8 秒
                            - 音频文件大小需不超过 20 MB

                            **（可选）** 示例音频文件 URL，音频需符合以下规范：
                            - 音频格式需为：mp3、m4a、wav 格式
                            - 音频时长小于 8 秒
                            - 音频文件大小需不超过 20 MB
                        prompt_text:
                          type: string
                          description: |-
                            **（可选）**

                            示例音频的对应文本，需确保和音频内容一致，句末需有标点符号做结尾。

                            **（可选）** 示例音频的对应文本，需确保和音频内容一致，句末需有标点符号做结尾。
                    need_noise_reduction:
                      type: boolean
                      description: |-
                        **（可选）**默认值：false

                        音频复刻参数，表示是否开启降噪，默认值为 false。

                        **（可选）**默认值：false 音频复刻参数，表示是否开启降噪，默认值为 false。
                    need_volume_normalization:
                      type: boolean
                      description: |-
                        **（可选）**默认值：false

                        是否开启音量归一化。

                        **（可选）**默认值：false 是否开启音量归一化。
                    aigc_watermark:
                      type: boolean
                      description: |-
                        **（可选）**默认值：false

                        是否在合成试听音频的末尾添加音频节奏标识。

                        **（可选）**默认值：false 是否在合成试听音频的末尾添加音频节奏标识。
                  description: "**（必选）**"
                  required:
                    - action
                    - audio_url
                    - text
                    - voice_id
                model:
                  type: string
                  description: |-
                    **（必选）**

                    指定合成试听音频使用的语音模型。

                    支持的模型：

                    - MiniMax/speech-2.8-hd
                    - MiniMax/speech-02-hd
                    - MiniMax/speech-2.8-turbo
                    - MiniMax/speech-02-turbo

                    **（必选）** 指定合成试听音频使用的语音模型。 支持的模型：
                    - MiniMax/speech-2.8-hd
                    - MiniMax/speech-02-hd
                    - MiniMax/speech-2.8-turbo
                    - MiniMax/speech-02-turbo
              title: voice_clone
              required:
                - model
                - input
            examples:
              example1:
                summary: MiniMax / 请求体 / 可用选项
                value:
                  input:
                    action: voice_clone
                    voice_id: bailian-test-voice-22
                    audio_url: https://dashscope.oss-cn-beijing.aliyuncs.com/samples/audio/cosyvoice/cosyvoice-zeroshot-sample.wav
                    text: 今天天气怎么样？
                  model: MiniMax/speech-2.8-turbo
      x-codeSamples:
        - lang: bash
          label: 可用选项
          source: |-
            curl -X POST 'https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation' \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H 'Content-Type: application/json; charset=utf-8' \
              -d '{
                "input": {
                  "action": "voice_clone",
                  "voice_id": "bailian-test-voice-22",
                  "audio_url": "https://dashscope.oss-cn-beijing.aliyuncs.com/samples/audio/cosyvoice/cosyvoice-zeroshot-sample.wav",
                  "text": "今天天气怎么样？"
                },
                "model": "MiniMax/speech-2.8-turbo"
              }'
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
````
