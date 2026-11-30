> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 爱诗 PixVerse — 创建任务

> 基于首帧图片提交爱诗 PixVerse 图生视频异步任务

<Note>
  请先[获取 API Key](/api-reference/preparation/api-key) 并[配置为环境变量](/api-reference/preparation/export-api-key-env)。
</Note>

## 模型概览

| 模型名                           | 说明                                              |
| ----------------------------- | ----------------------------------------------- |
| pixverse/pixverse-v6-max-it2v | 新一代旗舰模型（推荐），支持最长 15 秒、有声视频与 360P～1080P 多种分辨率    |
| pixverse/pixverse-c1-it2v     | 旗舰动作与特效模型，适合动态镜头、打光等复杂运动场景；首帧模式支持通过提示词格式指定镜头类型  |
| pixverse/pixverse-v6-it2v     | 通用高质量模型，适合人像、风景等多种主题；通过 `shot_type` 参数开启多镜头模式   |
| pixverse/pixverse-v5.6-it2v   | 旧版模型，最大分辨率 1080P，支持时长 5、8、10 秒（1080P 仅支持 5、8 秒） |

## 输入限制

**首帧图像要求**

| 限制项    | 要求                                 |
| ------ | ---------------------------------- |
| 格式     | JPG、PNG、WEBP                       |
| 边长     | 建议单边不低于 100 像素；不支持单边超过 10000 像素的图片 |
| 文件大小   | 不超过 20 MB                          |
| URL 类型 | HTTP/HTTPS 公网可访问地址                 |
| 数量     | 推荐传入 1 张；传入多张时系统只采用最后一张            |

媒体对象的 `type` 固定为 `image_url`。**提示词**支持中英文，UTF-8 编码，超出长度会自动截断：v6-max、c1、v6 模型不超过 5000 字符，v5.6 模型不超过 2048 字符。

**分辨率与时长**

| 模型                            | 支持分辨率                | 支持时长                                  |
| ----------------------------- | -------------------- | ------------------------------------- |
| pixverse/pixverse-v6-max-it2v | 360P、540P、720P、1080P | 1–15 秒                                |
| pixverse/pixverse-c1-it2v     | 360P、540P、720P、1080P | 1–15 秒                                |
| pixverse/pixverse-v6-it2v     | 360P、540P、720P、1080P | 1–15 秒                                |
| pixverse/pixverse-v5.6-it2v   | 360P、540P、720P、1080P | 360P/540P/720P: 5、8、10 秒；1080P: 5、8 秒 |

## 多镜头模式

**c1 模型**：在 `input.prompt` 中描述多镜头场景即可，模型会根据提示词内容自动生成对应镜头运动。不支持设置 `shot_type` 参数。

**v6 模型**：将 `parameters.shot_type` 设为 `multi`，模型将自动生成多镜头组合视频；设为 `single`（默认）则输出单一连续镜头。

## 使用流程

1. 调用本接口提交图生视频任务，获取 `task_id`。
2. 调用[查询结果](/api-reference/video-generation/pixverse-image-to-video/query-result)接口，使用 `task_id` 轮询任务状态，直到获取生成的视频 URL。

## 错误码

大模型服务通用状态码请查阅[错误码](/api-reference/preparation/error-messages)。

<Tabs>
  <Tab title="Python SDK">
    ```python expandable
    import dashscope
    import os
    from dashscope import DashScopeError

    # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：api_key="sk-xxx"
    # 获取API Key：https://platform.qianwenai.com/home/api-keys
    client = dashscope.Client(
        api_key=os.getenv("DASHSCOPE_API_KEY"),
        base_url="https://maas.qianwenaiapi.com/api/v1",
    )

    media = [{'type': 'image_url', 'url': 'https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260121/zlpocv/wan-i2v-haigui.webp'}]

    def sample_async_call():
        # 异步提交视频生成任务
        try:
            # audio 不在具名签名内，经 parameters 透传
            job = client.videos.jobs.create(
                model='pixverse/pixverse-c1-it2v',
                media=media,
                prompt='镜头从海龟下方缓缓上移，海龟悠然游动，腹部细节清晰可见。',
                resolution='720P',
                duration=5,
                watermark=True,
                parameters={'audio': False})
            print(job)
            print("task_id: %s" % job.task_id)
        except DashScopeError as e:
            print(f"HTTP返回码：{e.status_code}")
            print(f"错误码：{e.code}")
            print(f"错误信息：{e.message}")
            print("请参考文档：/api-reference/preparation/error-messages")
            return

        # 查询任务状态
        try:
            snapshot = client.videos.jobs.fetch(job.task_id)
            print(snapshot.status)
        except DashScopeError as e:
            print(f"HTTP返回码：{e.status_code}")
            print(f"错误码：{e.code}")
            print(f"错误信息：{e.message}")
            print("请参考文档：/api-reference/preparation/error-messages")

        # 等待任务完成（指数退避轮询，默认总预算24小时）
        try:
            done = client.videos.jobs.wait(job)
            print(done)
            print(done.video_url)
        except DashScopeError as e:
            print(f"HTTP返回码：{e.status_code}")
            print(f"错误码：{e.code}")
            print(f"错误信息：{e.message}")
            print("请参考文档：/api-reference/preparation/error-messages")

    if __name__ == '__main__':
        sample_async_call()
    ```
  </Tab>
</Tabs>

## OpenAPI

````yaml post /services/aigc/video-generation/video-synthesis
openapi: 3.1.0
info:
  title: 爱诗 PixVerse 图生视频 API
  description: 爱诗 PixVerse 图生视频模型根据输入图像和文本提示词，生成一段流畅的视频。API 采用异步调用方式：先 POST 创建任务获取 task_id，再 GET 轮询查询任务状态与结果。
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com/api/v1
    description: 千问AI平台
security:
  - BearerAuth: []
paths:
  /services/aigc/video-generation/video-synthesis:
    post:
      operationId: createPixVerseImageToVideo
      summary: 创建图生视频任务
      description: 提交图生视频异步任务，返回 task_id 用于后续轮询查询。task_id 有效期为 24 小时，请勿重复创建任务。
      parameters:
        - name: X-DashScope-Async
          in: header
          required: true
          description: 异步处理配置参数。HTTP 请求只支持异步，必须设置为 `enable`。缺少此请求头将报错："current user api does not support synchronous calls"。
          schema:
            type: string
            enum:
              - enable
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/PixVerseImageToVideoRequest"
      responses:
        "200":
          description: 任务创建成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/AsyncTaskSubmitResponse"
        "400":
          description: 请求参数错误
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DashScopeErrorResponse"
      x-codeSamples:
        - lang: curl
          label: cURL - 图生视频（v6-max）
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/video-synthesis' \
              -H 'X-DashScope-Async: enable' \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H 'Content-Type: application/json' \
              -d '{
              "model": "pixverse/pixverse-v6-max-it2v",
              "input": {
                "media": [
                  {
                    "type": "image_url",
                    "url": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260121/zlpocv/wan-i2v-haigui.webp"
                  }
                ],
                "prompt": "镜头从海龟下方缓缓上移，海龟悠然游动，腹部细节清晰可见。"
              },
              "parameters": {
                "resolution": "720P",
                "duration": 5,
                "audio": true,
                "watermark": true
              }
            }'
        - lang: curl
          label: cURL - 图生视频（c1）
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/video-synthesis' \
              -H 'X-DashScope-Async: enable' \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H 'Content-Type: application/json' \
              -d '{
              "model": "pixverse/pixverse-c1-it2v",
              "input": {
                "media": [
                  {
                    "type": "image_url",
                    "url": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260121/zlpocv/wan-i2v-haigui.webp"
                  }
                ],
                "prompt": "镜头从海龟下方缓缓上移，海龟悠然游动，腹部细节清晰可见。"
              },
              "parameters": {
                "resolution": "720P",
                "duration": 5,
                "audio": false,
                "watermark": true
              }
            }'
        - lang: curl
          label: cURL - 图生视频多镜头（c1，prompt 方式）
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/video-synthesis' \
              -H 'X-DashScope-Async: enable' \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H 'Content-Type: application/json' \
              -d '{
              "model": "pixverse/pixverse-c1-it2v",
              "input": {
                "media": [
                  {
                    "type": "image_url",
                    "url": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260121/zlpocv/wan-i2v-haigui.webp"
                  }
                ],
                "prompt": "镜头1：从海龟下方缓缓上移，海龟悠然游动，腹部细节清晰可见。镜头2：远景，海龟旁边围绕着海草，海草也在左右摇摆"
              },
              "parameters": {
                "resolution": "720P",
                "duration": 8,
                "audio": false,
                "watermark": true
              }
            }'
        - lang: curl
          label: cURL - 图生视频多镜头（v6，shot_type 参数）
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/video-synthesis' \
              -H 'X-DashScope-Async: enable' \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H 'Content-Type: application/json' \
              -d '{
              "model": "pixverse/pixverse-v6-it2v",
              "input": {
                "media": [
                  {
                    "type": "image_url",
                    "url": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260121/zlpocv/wan-i2v-haigui.webp"
                  }
                ],
                "prompt": "镜头1：从海龟下方缓缓上移，海龟悠然游动，腹部细节清晰可见。镜头2：远景，海龟旁边围绕着海草，海草也在左右摇摆"
              },
              "parameters": {
                "resolution": "720P",
                "duration": 8,
                "shot_type": "multi",
                "audio": false,
                "watermark": true
              }
            }'
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: 千问AI平台 API Key。详见[获取 API Key](/api-reference/preparation/api-key)。
  schemas:
    PixVerseImageToVideoRequest:
      type: object
      required:
        - model
        - input
      properties:
        model:
          type: string
          description: |-
            模型名称。可选值：

            - `pixverse/pixverse-v6-max-it2v`：新一代旗舰模型，推荐使用
            - `pixverse/pixverse-c1-it2v`：针对打斗、法术特效及高速运动等动态场景
            - `pixverse/pixverse-v6-it2v`：通用场景
            - `pixverse/pixverse-v5.6-it2v`：旧版模型，建议升级至 v6
          enum:
            - pixverse/pixverse-v6-max-it2v
            - pixverse/pixverse-c1-it2v
            - pixverse/pixverse-v6-it2v
            - pixverse/pixverse-v5.6-it2v
          example: pixverse/pixverse-c1-it2v
        input:
          type: object
          required:
            - media
          description: 输入的基本信息，如提示词、媒体素材等。
          properties:
            prompt:
              type: string
              description: 文本提示词，用来描述生成视频中期望包含的元素和视觉特点。支持中英文，每个汉字/字母占一个字符。pixverse-v6-max-it2v、pixverse-c1-it2v 和 pixverse-v6-it2v 不超过 5000 个字符，pixverse-v5.6-it2v 不超过 2048 个字符，超过部分会自动截断。
              example: 镜头从海龟下方缓缓上移，海龟悠然游动，腹部细节清晰可见。
            media:
              type: array
              description: 媒体素材列表，用于指定视频生成所需的图像。图像数量推荐为 1 张，若传入多张图像系统将默认采用最后一个。
              items:
                type: object
                required:
                  - type
                  - url
                properties:
                  type:
                    type: string
                    description: 媒体素材类型。固定值为 `image_url`（图像 URL）。
                    enum:
                      - image_url
                  url:
                    type: string
                    format: uri
                    description: 图像文件的 URL 地址，必须为公网可访问的 URL。支持 HTTP 或 HTTPS 协议。格式支持 JPG、PNG、WEBP，分辨率不超过 10000 像素，文件大小不超过 20MB。
        parameters:
          $ref: "#/components/schemas/PixVerseImageToVideoParameters"
    PixVerseImageToVideoParameters:
      type: object
      required:
        - resolution
        - duration
      description: 视频处理参数，如设置视频分辨率、设置视频时长、开启音频生成、添加水印等。
      properties:
        resolution:
          type: string
          description: 指定生成的视频分辨率档位。resolution 直接影响费用，请在调用前确认模型价格。可选值：`360P`、`540P`、`720P`、`1080P`。
          enum:
            - 360P
            - 540P
            - 720P
            - 1080P
        duration:
          type: integer
          description: |-
            生成视频的时长，单位为秒。duration 直接影响费用，按秒计费。
            - pixverse-v6-max-it2v、pixverse-c1-it2v 和 pixverse-v6-it2v：取值范围 [1, 15] 之间的整数
            - pixverse-v5.6-it2v：360P/540P/720P 时取值为 5、8、10；1080P 时取值为 5、8
          minimum: 1
          maximum: 15
        audio:
          type: boolean
          description: 是否生成有声视频。开启后模型将根据视频内容自动生成匹配的背景音乐或音效。audio 直接影响费用，请在调用前确认模型价格。
          default: false
          enum:
            - false
            - true
        shot_type:
          type: string
          description: |-
            指定生成视频的镜头类型，控制视频是由一个连续镜头还是多镜头组成。仅 pixverse-v6-it2v 模型支持。
            - `single`：默认值，生成单镜头视频
            - `multi`：多镜头，系统会进行智能分镜

            使用建议：prompt 参数优先级高于 shot_type。若想稳定输出单镜头，设置 `shot_type="single"` 并在 prompt 中描述单镜头场景；若想稳定输出多镜头，设置 `shot_type="multi"` 并在 prompt 中描述多镜头场景。
          enum:
            - single
            - multi
          default: single
        watermark:
          type: boolean
          description: 是否添加水印标识，水印位于视频右下角，文案固定为"AI生成"。
          default: false
          enum:
            - false
            - true
        seed:
          type: integer
          description: 随机数种子，取值范围为 [0, 2147483647]。未指定时系统自动生成随机种子。若需提升生成结果的可复现性，建议固定 seed 值。注意：即使使用相同 seed，也不能保证每次生成结果完全一致。
          minimum: 0
          maximum: 2147483647
    AsyncTaskSubmitResponse:
      type: object
      description: 异步任务提交响应。请保存 task_id，用于查询任务状态与结果。
      properties:
        request_id:
          type: string
          description: 请求唯一标识。可用于请求明细溯源和问题排查。
          example: 4909100c-7b5a-9f92-bfe5-xxxxxx
        output:
          type: object
          description: 任务输出信息。
          properties:
            task_id:
              type: string
              description: 任务 ID。查询有效期 24 小时。
              example: 0385dc79-5ff8-4d82-bcb6-xxxxxx
            task_status:
              type: string
              description: 任务状态。初始状态通常为 `PENDING`。
              enum:
                - PENDING
                - RUNNING
                - SUCCEEDED
                - FAILED
    PixVerseI2VTaskStatusResponse:
      type: object
      description: 任务状态查询响应。
      properties:
        request_id:
          type: string
          description: 请求唯一标识。可用于请求明细溯源和问题排查。
          example: 7df19cf7-d76c-4bb8-b4c5-xxxxxx
        output:
          type: object
          description: 任务输出信息。
          properties:
            task_id:
              type: string
              description: 任务 ID。查询有效期 24 小时。
              example: 5abf2c85-ea81-4cbf-8918-xxxxxx
            task_status:
              type: string
              description: 任务状态。状态流转：PENDING（排队中）→ RUNNING（处理中）→ SUCCEEDED（成功）/ FAILED（失败）。CANCELED 表示任务已取消，UNKNOWN 表示任务不存在或状态未知。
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
              example: 2026-03-20 11:48:50.499
            scheduled_time:
              type: string
              description: 任务执行时间。格式为 YYYY-MM-DD HH:mm:ss.SSS。
              example: 2026-03-20 11:48:50.551
            end_time:
              type: string
              description: 任务完成时间。格式为 YYYY-MM-DD HH:mm:ss.SSS。仅在任务状态为 SUCCEEDED 或 FAILED 时返回。
              example: 2026-03-20 11:49:46.462
            orig_prompt:
              type: string
              description: 原始输入的 prompt，对应请求参数 prompt。
            video_url:
              type: string
              format: uri
              description: 视频 URL。仅在 task_status 为 SUCCEEDED 时返回。视频格式为 MP4（H.264 编码）。视频链接暂无过期时间，但不建议将其作为长期存储依赖，请及时下载。
              example: https://media.pixverseai.cn/xxxx.mp4
            code:
              type: string
              description: 请求失败的错误码。请求成功时不会返回此参数。
            message:
              type: string
              description: 请求失败的详细信息。请求成功时不会返回此参数。
        usage:
          type: object
          description: 输出信息统计，只对成功的结果计数。
          properties:
            duration:
              type: integer
              description: 生成视频的总视频时长，用于计费。
            shot_type:
              type: string
              description: 生成视频的镜头类型。
            size:
              type: string
              description: 生成视频的分辨率。
              example: 992*944
            fps:
              type: integer
              description: 生成视频的帧率。
              example: 24
            video_count:
              type: integer
              description: 生成视频的数量。固定为 1。
            audio:
              type: boolean
              description: 生成视频是否为有声视频。
            SR:
              type: string
              description: 生成视频的分辨率档位。
              example: "720"
    DashScopeErrorResponse:
      type: object
      description: DashScope API 错误响应。
      properties:
        request_id:
          type: string
          description: 请求唯一标识。可用于问题排查。
        code:
          type: string
          description: 错误码。
          example: InvalidParameter
        message:
          type: string
          description: 错误详情。
          example: Invalid model name
````
