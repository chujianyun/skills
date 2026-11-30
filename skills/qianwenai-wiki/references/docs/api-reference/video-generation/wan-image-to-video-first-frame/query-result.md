> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Wan — 查询结果

> 查询视频生成任务状态

查询任务状态并获取生成的视频。

## 轮询策略

1. [创建任务](/api-reference/video-generation/wan-image-to-video-first-frame/create-task)，获取 `task_id`。
2. 每 **15 秒**轮询一次，直到 `task_status` 为 `SUCCEEDED` 或 `FAILED`。
3. 任务成功后，从 `video_url` 获取视频。

## 注意事项

- **URL 有效期**：视频 URL 在 **24 小时**后过期，请及时下载。
- **状态流转**：`PENDING` → `RUNNING` → `SUCCEEDED` 或 `FAILED`。

## OpenAPI

````yaml get /tasks/{task_id}
openapi: 3.1.0
info:
  title: Wan 图像转视频（首帧）API
  description: 使用 Wan 图像转视频模型，根据首帧图像和文字描述生成视频。支持音频同步、多镜头叙事以及多种分辨率规格。
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com/api/v1
    description: 千问AI平台
security:
  - BearerAuth: []
paths:
  /tasks/{task_id}:
    get:
      operationId: getI2VFirstFrameTaskStatus
      summary: 查询任务结果
      description: 查询视频生成任务的状态和结果。
      parameters:
        - name: task_id
          in: path
          required: true
          description: POST 接口返回的任务 ID。
          schema:
            type: string
      responses:
        "200":
          description: 成功获取任务状态
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/TaskStatusResponse"
              examples:
                SUCCEEDED:
                  summary: 任务成功
                  value:
                    request_id: c1209113-8437-424f-a386-xxxxxx
                    output:
                      task_id: 966cebcd-dedc-4962-af88-xxxxxx
                      task_status: SUCCEEDED
                      video_url: https://dashscope-result-sh.oss-accelerate.aliyuncs.com/xxx.mp4?Expires=xxx
                      task_metrics:
                        TOTAL: 1
                        SUCCEEDED: 1
                        FAILED: 0
                    usage:
                      video_count: 1
                      video_duration: 5
                FAILED:
                  summary: 任务失败
                  value:
                    request_id: c1209113-8437-424f-a386-xxxxxx
                    output:
                      task_id: 966cebcd-dedc-4962-af88-xxxxxx
                      task_status: FAILED
                      code: InvalidParameter
                      message: The specified parameter is not valid.
                      task_metrics:
                        TOTAL: 1
                        SUCCEEDED: 0
                        FAILED: 1
                RUNNING:
                  summary: 任务进行中
                  value:
                    request_id: c1209113-8437-424f-a386-xxxxxx
                    output:
                      task_id: 966cebcd-dedc-4962-af88-xxxxxx
                      task_status: RUNNING
                      task_metrics:
                        TOTAL: 1
                        SUCCEEDED: 0
                        FAILED: 0
        "400":
          description: 无效请求
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DashScopeErrorResponse"
      x-codeSamples:
        - lang: curl
          label: cURL - 查询任务结果
          source: |-
            # 将 {task_id} 替换为提交响应中返回的实际任务 ID
            curl -X GET 'https://maas.qianwenaiapi.com/api/v1/tasks/{task_id}' \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY"
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: 千问AI平台 API Key。详见[获取 API Key](/api-reference/preparation/api-key)。
  schemas:
    I2VFirstFrameRequest:
      type: object
      required:
        - model
        - input
      properties:
        model:
          type: string
          description: 模型名称。
          enum:
            - wan2.6-i2v-flash
            - wan2.6-i2v
            - wan2.5-i2v-preview
            - wan2.2-i2v-flash
            - wan2.2-i2v-plus
            - wanx2.1-i2v-turbo
            - wanx2.1-i2v-plus
          example: wan2.6-i2v-flash
        input:
          type: object
          required:
            - img_url
          description: 输入数据，包括首帧图像、提示词和可选音频。
          properties:
            prompt:
              type: string
              description: |-
                用于描述生成视频内容和视觉特征的文字提示词。支持中英文。不同模型的长度限制：
                - wan2.6 和 wan2.5 模型：最多 1,500 个字符。
                - wan2.2 和 wan2.1 模型：最多 800 个字符。

                超出限制的文本将自动截断。提示词撰写技巧请参见图生视频提示词指南。
              example: A cat running on the grass
            negative_prompt:
              type: string
              description: 负向提示词，描述不希望出现在视频中的内容。支持中英文，最多 500 个字符，超出部分自动截断。
              maxLength: 500
              example: low resolution, error, worst quality, low quality
            img_url:
              type: string
              description: |-
                首帧图像的 URL 或 Base64 字符串。

                **图像约束：**
                - 格式：JPEG、JPG、PNG（不支持透明通道）、BMP、WEBP。
                - 分辨率：宽高均需在 240 至 8,000 像素之间。
                - 文件大小：wan2.6 和 wan2.5 系列模型不超过 20 MB；wan2.2 和 wan2.1 系列模型不超过 10 MB。

                **支持的输入格式：**
                1. 公开 URL（支持 HTTP/HTTPS）。
                2. Base64 编码图像：`data:{MIME_type};base64,{base64_data}`。
              example: https://cdn.translate.alibaba.com/r/wanx-demo-1.png
            audio_url:
              type: string
              description: |-
                音频文件的 URL。模型在生成视频时将与该音频同步。仅 wan2.6 和 wan2.5 模型支持。

                **音频约束：**
                - 格式：wav、mp3。
                - 时长：3 至 30 秒。
                - 文件大小：不超过 15 MB。
                - 若音频时长超过视频 `duration`，将自动截断；若短于视频时长，剩余部分无声。
              example: https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250925/ozwpvi/rap.mp3
        parameters:
          $ref: "#/components/schemas/I2VFirstFrameParameters"
    I2VFirstFrameParameters:
      type: object
      description: 视频生成参数。
      properties:
        resolution:
          type: string
          description: |-
            生成视频的分辨率规格。模型会将输出缩放至相近的总像素数，宽高比与输入图像尽量保持一致。分辨率直接影响费用（1080P > 720P > 480P）。

            各模型默认值及可选项：
            - wan2.6-i2v-flash：720P、1080P（默认：1080P）
            - wan2.6-i2v：720P、1080P（默认：1080P）
            - wan2.5-i2v-preview：480P、720P、1080P（默认：1080P）
            - wan2.2-i2v-flash：480P、720P、1080P（默认：720P）
            - wan2.2-i2v-plus：480P、1080P（默认：1080P）
            - wanx2.1-i2v-turbo：480P、720P（默认：720P）
            - wanx2.1-i2v-plus：720P（固定）
          enum:
            - 480P
            - 720P
            - 1080P
          example: 720P
        duration:
          type: integer
          description: |-
            生成视频的时长（秒）。时长越长费用越高（按秒计费）。

            各模型有效值：
            - wan2.6-i2v-flash：2–15 的整数（默认：5）
            - wan2.6-i2v：2–15 的整数（默认：5）
            - wan2.5-i2v-preview：5、10（默认：5）
            - wan2.2-i2v-flash：固定为 5（不可配置）
            - wan2.2-i2v-plus：固定为 5（不可配置）
            - wanx2.1-i2v-turbo：3、4、5（默认：5）
            - wanx2.1-i2v-plus：固定为 5（不可配置）
          example: 5
        prompt_extend:
          type: boolean
          description: 是否启用提示词改写。启用后，LLM 将对输入提示词进行改写，可提升短提示词的生成质量，但会增加处理时间。
          default: true
          example: true
        shot_type:
          type: string
          description: 视频采用单一连续镜头还是多镜头切换。仅 wan2.6 模型支持，且仅在 `prompt_extend` 为 `true` 时生效。指定后将覆盖提示词中与镜头相关的描述。
          enum:
            - single
            - multi
          default: single
          example: single
        audio:
          type: boolean
          description: 是否生成有声视频。仅 wan2.6-i2v-flash 支持。优先级：`audio` > `audio_url`。若 `audio=false`，即使提供了 `audio_url`，输出视频也为无声。音频设置会影响定价。
          default: true
          example: true
        template:
          type: string
          description: 视频特效模板的名称。若未填写，表示不使用任何视频特效。不同模型支持不同的特效模板，调用前请查阅万相-图生视频-视频特效列表，以免调用失败。当使用视频特效参数（即 template 不为空）时，prompt 参数无效，无需填写。
          example: flying
        watermark:
          type: boolean
          description: 是否在视频右下角添加 "AI 生成" 水印。
          default: false
          example: false
        seed:
          type: integer
          description: 随机数种子，用于控制生成结果的可复现性。取值范围：[0, 2147483647]。若不设置，则随机使用种子。相同种子不保证生成完全相同的结果。
          minimum: 0
          maximum: 2147483647
          example: 12345
    AsyncTaskSubmitResponse:
      type: object
      description: 异步任务提交的响应结果。
      properties:
        request_id:
          type: string
          description: 唯一请求标识符，用于追踪和排查问题。
          example: 4909100c-7b5a-9f92-bfe5-xxxxxx
        output:
          type: object
          properties:
            task_id:
              type: string
              description: 用于轮询任务状态的任务 ID。配合 `GET /tasks/{task_id}` 使用，有效期 24 小时。
              example: 0385dc79-5ff8-4d82-bcb6-xxxxxx
            task_status:
              type: string
              description: 任务初始状态，通常为 `PENDING`。
              enum:
                - PENDING
                - RUNNING
                - SUCCEEDED
                - FAILED
                - CANCELED
                - UNKNOWN
              example: PENDING
    TaskStatusResponse:
      type: object
      description: 轮询任务状态的响应结果。
      properties:
        request_id:
          type: string
          description: 唯一请求标识符。
          example: 2ca1c497-f9e0-449d-9a3f-xxxxxx
        output:
          type: object
          properties:
            task_id:
              type: string
              description: 任务 ID。
              example: af6efbc0-4bef-4194-8246-xxxxxx
            task_status:
              type: string
              description: 当前任务状态。状态流转：PENDING → RUNNING → SUCCEEDED 或 FAILED。UNKNOWN 表示任务不存在或已过期。
              enum:
                - PENDING
                - RUNNING
                - SUCCEEDED
                - FAILED
                - CANCELED
                - UNKNOWN
            submit_time:
              type: string
              description: 任务提交时间。UTC+8 格式：YYYY-MM-DD HH:mm:ss.SSS。
              example: 2025-09-25 11:07:28.590
            scheduled_time:
              type: string
              description: 任务开始运行的时间。UTC+8 格式：YYYY-MM-DD HH:mm:ss.SSS。
              example: 2025-09-25 11:07:35.349
            end_time:
              type: string
              description: 任务完成时间。UTC+8 格式：YYYY-MM-DD HH:mm:ss.SSS。
              example: 2025-09-25 11:17:11.650
            video_url:
              type: string
              description: 生成视频的 URL。仅在 `task_status` 为 `SUCCEEDED` 时返回，有效期 24 小时，请及时下载。格式为 MP4（H.264 编码）。
              example: https://dashscope-result-sh.oss-cn-shanghai.aliyuncs.com/xxx.mp4?Expires=xxx
            orig_prompt:
              type: string
              description: 原始输入提示词。
            actual_prompt:
              type: string
              description: 当 `prompt_extend=true` 时，返回实际用于生成的优化后提示词。`prompt_extend=false` 时不返回。wan2.6 模型不返回此字段。
            code:
              type: string
              description: 错误码。仅在任务失败时返回。
            message:
              type: string
              description: 详细错误信息。仅在任务失败时返回。
        usage:
          type: object
          description: 输出统计信息。仅在任务成功时返回，具体字段因模型版本而异。
          properties:
            duration:
              type: integer
              description: 用于计费的视频总时长。对于 wan2.6 模型：`input_video_duration + output_video_duration`。
            input_video_duration:
              type: integer
              description: 输入视频时长（秒）。图像转视频时固定为 0。由 wan2.6 模型返回。
            output_video_duration:
              type: integer
              description: 输出视频时长（秒）。由 wan2.6 模型返回。
            video_count:
              type: integer
              description: 生成视频数量。固定为 1。
              example: 1
            SR:
              type: integer
              description: 生成视频的分辨率规格（如 720）。由 wan2.6、wan2.5 和 wan2.2 模型返回。
              example: 720
            audio:
              type: boolean
              description: 输出视频是否有声。仅 wan2.6-i2v-flash 返回。
            video_duration:
              type: integer
              description: 生成视频的时长（秒）。仅 wan2.1 模型返回。
            video_ratio:
              type: string
              description: 生成视频的宽高比。固定为 `standard`。仅 wan2.1 模型返回。
    DashScopeErrorResponse:
      type: object
      description: DashScope API 错误响应。
      properties:
        request_id:
          type: string
          description: 唯一请求标识符。
        code:
          type: string
          description: 错误码（如 `InvalidApiKey`、`InvalidParameter`、`Throttling`）。
          example: InvalidApiKey
        message:
          type: string
          description: 可读的错误信息。
          example: No API-key provided.
````
