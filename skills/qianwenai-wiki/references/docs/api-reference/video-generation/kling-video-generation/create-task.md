> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 可灵视频生成 — 创建任务

> 提交可灵视频生成异步任务

可灵视频生成模型支持文本、图片和视频素材输入，可生成最长 30 秒、最高 1080P 分辨率的视频。

- **文生视频**：输入文字提示词生成视频。3.0 模型支持智能分镜（由模型自动规划多镜头叙事）和自定义分镜，4.0 模型默认智能分镜。
- **图生视频（首帧）**：以图片作为视频首帧驱动视频生成。
- **图生视频（首尾帧）**：同时指定首帧和尾帧，模型生成中间过渡内容；4.0 模型还支持中间帧，首帧、中间帧、尾帧可任意组合。
- **参考生视频**：以参考图像、视频素材为主体，结合提示词生成新视频，支持多主体组合。
- **视频编辑**：基于输入视频进行编辑。

## 模型概览

| 模型名称                                           | 能力支持                         | 输入模态            | 输出视频规格                                                            |
| ---------------------------------------------- | ---------------------------- | --------------- | ----------------------------------------------------------------- |
| kling/kling-v3-turbo-video-generation          | 文生视频、图生视频（首帧）                | 文本、图像           | 分辨率：std（720P）、pro（1080P）；宽高比：16:9、9:16、1:1；时长：3-15秒               |
| kling/kling-v3-video-generation                | 文生视频、图生视频（首帧/首尾帧）            | 文本、图像           | 分辨率：std（720P）、pro（1080P）、4k；宽高比：16:9、9:16、1:1；时长：3-15秒            |
| kling/kling-v3-omni-video-generation           | 文生视频、图生视频（首帧/首尾帧）、参考生视频、视频编辑 | 文本、图像、视频        | 分辨率：std（720P）、pro（1080P）、4k；宽高比：16:9、9:16、1:1；时长：3-15秒            |
| kling/kling-v4-video-generation                | 文生视频、关键帧生视频（首帧、中间帧、尾帧可任意组合）  | 文本、帧图           | 分辨率：std（720P）、pro（1080P）；宽高比：21:9、16:9、9:16、1:1；时长：3-30秒；固定生成有声视频 |
| kling/kling-v4-omni-reference-video-generation | 文生视频、关键帧生视频、参考生视频、视频编辑       | 文本、帧图、参考图、视频、主体 | 分辨率：std（720P）、pro（1080P）；宽高比：21:9、16:9、9:16、1:1；时长：3-30秒；固定生成有声视频 |

两个 Kling 4.0 模型采用相同的异步调用流程，但支持的素材不同：`kling/kling-v4-video-generation` 仅支持文本和帧图，不支持参考图、参考视频、待编辑视频和主体；`kling/kling-v4-omni-reference-video-generation` 支持上述全部素材。4.0 固定生成有声视频，不支持 `4k` 模式。主体 ID 仅可来自[可灵-官方主体与音色库](/api-reference/image-generation/kling-subject-id-list#entity-library)，音色 ID 仅可来自官方音色库。

<Note>
  所有视频生成接口均为异步接口。提交任务后，使用返回的 `task_id` 轮询[查询接口](/api-reference/video-generation/kling-video-generation/query-result)获取结果。
</Note>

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

    def sample_async_call():
      # 异步提交视频生成任务
      # mode/aspect_ratio/audio 为 parameters 段字段，不在具名签名内，经 parameters 透传
      try:
        job = client.videos.jobs.create(model='kling/kling-v3-turbo-video-generation',
                        prompt='一只小猫在月光下奔跑',
                        duration=5,
                        watermark=True,
                        parameters={'mode': 'std',
                              'aspect_ratio': '16:9',
                              'audio': False})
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

      # 等待任务完成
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
  title: 可灵视频生成 API
  version: 1.0.0
  description: 可灵（Kling）视频生成异步 API，支持文生视频、图生视频（首帧/首尾帧）、参考生视频等多种模式。
servers:
  - url: https://maas.qianwenaiapi.com/api/v1
    description: 千问AI平台
security:
  - BearerAuth: []
paths:
  /services/aigc/video-generation/video-synthesis:
    post:
      operationId: createKlingVideoTask
      summary: 提交可灵视频生成任务
      description: 提交可灵视频生成异步任务。任务提交后返回 `task_id`，通过查询接口轮询任务状态。
      parameters:
        - name: X-DashScope-Async
          in: header
          required: true
          schema:
            type: string
            enum:
              - enable
          description: 固定填 `enable`，启用异步模式。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/KlingVideoRequest"
      responses:
        "200":
          description: 任务提交成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/AsyncTaskSubmitResponse"
              example:
                output:
                  task_status: PENDING
                  task_id: 0385dc79-5ff8-4d82-bcb6-xxxxxx
                request_id: 4909100c-7b5a-9f92-bfe5-xxxxxx
        4XX:
          description: 请求错误
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DashScopeErrorResponse"
              example:
                code: InvalidApiKey
                message: No API-key provided.
                request_id: 7438d53d-6eb8-4596-8835-xxxxxx
      x-codeSamples:
        - lang: bash
          label: 文生视频
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/video-synthesis' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "kling/kling-v3-video-generation",
                "input": {
                    "prompt": "一只小猫在月光下奔跑"
                },
                "parameters": {
                    "mode": "std",
                    "aspect_ratio": "16:9",
                    "duration": 5,
                    "audio": false,
                    "watermark": true
                }
            }'
        - lang: bash
          label: 文生视频（智能分镜）
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/video-synthesis' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "kling/kling-v3-video-generation",
                "input": {
                    "prompt": "",
                    "multi_shot": true,
                    "shot_type": "customize",
                    "multi_prompt": [
                        {"index": 1, "prompt": "雾岭镇比地图上更小，山雾像棉絮一样堵在街口。邮局背后果然有三棵槐树，第三棵树根旁的泥土被人动过。", "duration": 5},
                        {"index": 2, "prompt": "林澈蹲下挖出一个铁盒，里面除了一把生锈的钥匙，还有一盘老旧的录音带。录音机是邮局借的，按下播放键时，父亲的声音从沙沙杂音里爬出来："如果你听到这段话，说明你已经走到我走过的路上了。"", "duration": 5}
                    ],
                    "media": [],
                    "element_list": []
                },
                "parameters": {
                    "mode": "pro",
                    "duration": 10,
                    "audio": true,
                    "aspect_ratio": "9:16",
                    "watermark": true
                }
            }'
        - lang: bash
          label: 图生视频（首帧）
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/video-synthesis' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "kling/kling-v3-omni-video-generation",
                "input": {
                    "prompt": "让图片中的人物动起来，头发被微风吹动",
                    "media": [{"type": "first_frame", "url": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260121/zlpocv/wan-i2v-haigui.webp"}]
                },
                "parameters": {
                    "mode": "std",
                    "duration": 5,
                    "audio": false,
                    "watermark": true
                }
            }'
        - lang: bash
          label: 图生视频（首尾帧）
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/video-synthesis' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "kling/kling-v3-omni-video-generation",
                "input": {
                    "prompt": "写实风格，一只黑色小猫好奇地看向天空，镜头从平视逐渐上升，最后俯拍它的好奇的眼神。",
                    "media": [
                        {"type": "first_frame", "url": "https://wanx.alicdn.com/material/20250318/first_frame.png"},
                        {"type": "last_frame", "url": "https://wanx.alicdn.com/material/20250318/last_frame.png"}
                    ]
                },
                "parameters": {
                    "mode": "std",
                    "duration": 5,
                    "audio": false,
                    "watermark": true
                }
            }'
        - lang: bash
          label: 参考生视频（视频+图像）
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/video-synthesis' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "kling/kling-v3-omni-video-generation",
                "input": {
                    "prompt": "<<<element_1>>>背景，<<<image_2>>>和<<<image_1>>>握手交谈，<<<video_1>>>人物穿着黑色风衣的侦探站在公寓楼顶，手持望远镜观察街道",
                    "multi_shot": false,
                    "shot_type": "intelligence",
                    "multi_prompt": [],
                    "media": [
                        {"url": "https://p2-kling.klingai.com/kcdn/cdn-kcdn112452/kling-qa-test/lip_sync_5s.mp4", "type": "base", "keep_original_sound": "yes"},
                        {"type": "refer", "url": "https://p2-kling.klingai.com/kcdn/cdn-kcdn112452/kling-qa-test/zem_test/yangmi01.jpg"},
                        {"type": "refer", "url": "https://p2-kling.klingai.com/kcdn/cdn-kcdn112452/kling-qa-test/human_2.JPG"}
                    ],
                    "element_list": [{"element_id": 171}]
                },
                "parameters": {
                    "mode": "pro",
                    "duration": 10,
                    "audio": false,
                    "aspect_ratio": "1:1",
                    "watermark": true
                }
            }'
        - lang: bash
          label: Kling 4.0 关键帧生视频
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/video-synthesis' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "kling/kling-v4-video-generation",
                "input": {
                    "prompt": "镜头从近景缓慢拉远，人物站在海边看向远处，头发被海风吹动，海浪声渐强",
                    "media": [
                        {"type": "first_frame", "url": "https://example.com/first.jpeg"},
                        {"type": "last_frame", "url": "https://example.com/last.jpeg"}
                    ]
                },
                "parameters": {
                    "mode": "pro",
                    "duration": 10,
                    "watermark": false
                }
            }'
        - lang: bash
          label: Kling 4.0 全能参考生视频
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/video-synthesis' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "kling/kling-v4-omni-reference-video-generation",
                "input": {
                    "prompt": "让<<<element_1>>>模仿<<<video_1>>>中的动作，从画面左侧走向镜头，整体保持电影感夜景氛围",
                    "media": [
                        {"type": "feature", "url": "https://example.com/reference.mp4"}
                    ],
                    "element_list": [
                        {"element_id": 148}
                    ]
                },
                "parameters": {
                    "mode": "pro",
                    "duration": 10,
                    "aspect_ratio": "16:9",
                    "watermark": false
                }
            }'
components:
  schemas:
    KlingVideoRequest:
      type: object
      required:
        - model
        - input
      properties:
        model:
          type: string
          enum:
            - kling/kling-v3-turbo-video-generation
            - kling/kling-v3-video-generation
            - kling/kling-v3-omni-video-generation
            - kling/kling-v4-video-generation
            - kling/kling-v4-omni-reference-video-generation
          description: 模型 ID。`kling/kling-v3-turbo-video-generation` 支持文生视频和图生视频（首帧）；`kling/kling-v3-video-generation` 支持文生视频、图生视频（首帧/首尾帧）和多镜头叙事；`kling/kling-v3-omni-video-generation` 支持所有模式，包括参考生视频和视频编辑。`kling/kling-v4-video-generation` 支持文生视频和关键帧生视频（首帧、中间帧、尾帧任意组合）；`kling/kling-v4-omni-reference-video-generation` 在此基础上额外支持参考图、参考视频、待编辑视频和主体。两个 4.0 模型固定生成有声视频，不支持 `4k` 模式。
        input:
          type: object
          required: []
          description: 任务输入参数。
          properties:
            prompt:
              type: string
              maxLength: 2500
              description: 视频描述提示词。3.0 模型最多 2500 个字符，`shot_type=intelligence` 时必填，`shot_type=customize` 时不使用本字段；使用 omni 模型的参考生视频模式时，可通过 `<<<element_1>>>`、`<<<image_1>>>`、`<<<video_1>>>` 语法引用 `element_list` 和 `media` 中的素材。4.0 模型可在提示词中同时描述期望和不期望出现的内容，并直接描述分镜需求：`kling/kling-v4-video-generation` 文生视频时必填、传入帧图时可不填，`kling/kling-v4-omni-reference-video-generation` 必填；纯英文最多 26000 个字符，纯非英文最多 11000 个字符，中英文混合时英文字符数 ÷ 26000 + 非英文字符数 ÷ 11000 ≤ 1。4.0 还可使用 `<<<voice_1>>>` 等标记按 `voice_list` 顺序引用音色。
            negative_prompt:
              type: string
              maxLength: 2500
              description: 3.0 模型的负向提示词，用于描述不希望在结果中出现的内容，不超过 2500 个字符。`kling/kling-v3-turbo-video-generation` 不支持该字段（负向描述可写入 `prompt`）；支持模型：`kling/kling-v3-video-generation`、`kling/kling-v3-omni-video-generation`。4.0 模型该字段不生效，请将负向描述写入 `prompt`。
            media:
              type: array
              description: 输入媒体列表。kling-v3-turbo-video-generation 仅支持 `first_frame`；kling-v3-video-generation 支持 `first_frame`、`last_frame`；kling-v3-omni-video-generation 额外支持 `refer`、`base`、`feature`。`kling/kling-v4-video-generation` 支持 `first_frame`、`middle_frame`、`last_frame` 任意组合，也可不传 `media` 进行文生视频，首帧和尾帧各最多 1 张、帧图总数不超过 10 张，不支持 `refer`、`feature`、`base` 及主体；`kling/kling-v4-omni-reference-video-generation` 在此基础上额外支持 `refer`、`feature`、`base` 及主体，图片（首帧、中间帧、尾帧和参考图）合计不超过 10 张，首帧和尾帧各最多 1 张，视频（`feature` 和 `base`）合计不超过 5 个且 `base` 最多 1 个。
              items:
                type: object
                required:
                  - type
                  - url
                properties:
                  type:
                    type: string
                    enum:
                      - first_frame
                      - middle_frame
                      - last_frame
                      - refer
                      - base
                      - feature
                    description: 媒体类型。`first_frame`：图生视频首帧；`middle_frame`：图生视频中间帧（4.0 模型，可传多张）；`last_frame`：图生视频尾帧；`refer`：参考图像；`base`：参考视频（omni 模型）；`feature`：特征参考视频（omni 模型）。
                  url:
                    type: string
                    format: uri
                    description: 媒体文件的公网 URL。图像限制：3.0 模型格式 JPEG、JPG、PNG（不支持透明通道），宽高范围 [300, 8000] 像素，宽高比 1:2.5~2.5:1，文件不超过 10MB；4.0 模型格式 JPG、JPEG、PNG，宽高均不小于 300 像素，宽高比 2:5~5:2，文件不超过 30MB。视频限制：3.0 Omni 模型格式 mp4、mov，文件不超过 200MB，时长 3~15.5 秒，宽高范围 [700, 4553] 像素且像素总面积不超过 8294400，宽高比 0.4~2，帧率 24~60fps；4.0 Omni 模型（`feature`、`base`）格式 MP4、MOV，单个文件不超过 300MB，单个视频及输入视频总时长均为 3~30 秒（输入视频总时长还包含视频角色主体的时长），宽高均在 700~4553 像素之间且像素总面积不超过 8294400，宽高比 2:5~5:2，帧率 24~60fps。
                  keep_original_sound:
                    type: string
                    enum:
                      - yes
                      - no
                    default: no
                    description: 是否保留原视频音频，仅 omni 模型且 `type` 为 `base` 或 `feature` 时有效。`yes`：保留；`no`（默认）：不保留。4.0 Omni 模型不保留输入视频原声：传 `yes` 会导致参数错误，传 `no` 或不传不受影响。
            multi_shot:
              type: boolean
              default: false
              description: 3.0 模型是否启用多镜头模式，启用时须指定 `shot_type`。4.0 模型默认智能分镜，无需设置此字段，传入任何值均不生效，分镜需求直接写在 `prompt` 中。
            shot_type:
              type: string
              enum:
                - intelligence
                - customize
              description: 3.0 模型的多镜头分镜策略，`multi_shot=true` 时必填。`intelligence`：由模型自动规划分镜；`customize`：按 `multi_prompt` 自定义分镜。4.0 模型不使用此字段；传入 `shot_type=customize` 会导致参数错误，分镜需求请直接写在 `prompt` 中。
            multi_prompt:
              type: array
              description: 3.0 模型的自定义多镜头提示词列表，`shot_type=customize` 时必填。最多 6 个镜头，index 从 1 开始。4.0 模型传入此字段会导致参数错误。
              maxItems: 6
              items:
                type: object
                required:
                  - index
                  - prompt
                  - duration
                properties:
                  index:
                    type: integer
                    minimum: 1
                    maximum: 6
                    description: 镜头编号，从 1 开始。
                  prompt:
                    type: string
                    maxLength: 512
                    description: 该镜头的描述提示词，最多 512 个字符。
                  duration:
                    type: integer
                    minimum: 1
                    description: 该镜头时长（秒），须 ≥ 1 且 ≤ `parameters.duration`。
            element_list:
              type: array
              description: 元素列表，用于参考生视频模式。`kling/kling-v3-turbo-video-generation` 和 `kling/kling-v4-video-generation` 不支持主体，该字段不可传。4.0 Omni 模型最多传 7 个主体，其中视频角色主体最多 3 个；视频角色主体与输入视频合计不超过 5 个；图片、视频、主体、音色合计不超过 15 个。主体 ID 仅可来自官方主体库，不支持主体创建接口。
              items:
                type: object
                required:
                  - element_id
                properties:
                  element_id:
                    type: integer
                    description: 元素 ID，请在[可灵-官方主体与音色库](/api-reference/image-generation/kling-subject-id-list#entity-library)获取。
            voice_list:
              type: array
              maxItems: 3
              description: 音色列表，仅适用于 4.0 模型，最多 3 个；已绑定音色的主体不占此数量。可在 `prompt` 中通过 `<<<voice_1>>>`、`<<<voice_2>>>` 等标记，按 `voice_list` 顺序引用音色。
              items:
                type: object
                required:
                  - voice_id
                properties:
                  voice_id:
                    type: string
                    description: 音色 ID，仅可来自[官方音色库](/api-reference/image-generation/kling-subject-id-list#voice-library)，不支持音色定制接口。
        parameters:
          type: object
          description: 生成参数。
          properties:
            mode:
              type: string
              enum:
                - pro
                - std
                - 4k
              default: pro
              description: 生成模式。`pro`（默认）：专业模式，输出 1080P；`std`：标准模式，输出 720P；`4k`：4K模式，输出视频分辨率为4K，仅适用于支持该模式的 3.0 模型。`kling/kling-v3-turbo-video-generation` 和两个 4.0 模型仅支持 `std`、`pro`，不支持 `4k`；4.0 默认 `pro`。
            aspect_ratio:
              type: string
              enum:
                - 21:9
                - 16:9
                - 9:16
                - 1:1
              default: 16:9
              description: 视频宽高比。3.0 模型可选 `16:9`、`9:16`、`1:1`：文生视频和参考生视频（refer/feature）模式必填，图生视频（首帧/首尾帧）模式自动继承输入图像比例。4.0 模型额外可选 `21:9`：`kling/kling-v4-video-generation` 仅在文生视频时生效，不传则先按提示词中的比例生成、未指明时使用 `16:9`，传入帧图时跟随首帧、中间帧首张或尾帧；`kling/kling-v4-omni-reference-video-generation` 可显式指定，不传则先按提示词比例，未指明时依次跟随待编辑视频、首帧、中间帧首张、尾帧，均无时使用 `16:9`。
            duration:
              type: integer
              minimum: 3
              maximum: 30
              default: 5
              description: 视频时长（秒）。3.0 模型范围 3–15，默认 5；使用 omni 模型且传入视频时：`type=feature` 取值为 [3, 10] 之间的整数，默认 5；`type=base` 时输出视频时长与传入视频时长相同，当前参数无效，按输入视频时长四舍五入取整计量计费。4.0 模型范围 3–30，不传时先按提示词中的时长描述生成，若未指明，Omni 模型有待编辑视频时跟随该视频时长，否则默认 10 秒。计费见[模型价格](/developer-guides/getting-started/model-prices)。
            audio:
              type: boolean
              default: false
              description: 3.0 模型是否自动生成配音，默认 false；当传入视频（`type` 为 `base` 或 `feature`）时，`audio` 只能设置为 `false`。两个 4.0 模型固定生成有声视频，传入任何 `audio` 值均不生效，不能关闭声音。
            watermark:
              type: boolean
              default: false
              description: 是否同时生成含水印的视频。3.0 模型的水印位于视频右下角，文案固定为"可灵AI"。3.0 和 4.0 模型设置为 true 时，响应中均额外返回 `watermark_video_url` 字段。默认 false。
    AsyncTaskSubmitResponse:
      type: object
      properties:
        output:
          type: object
          properties:
            task_id:
              type: string
              description: 任务 ID，用于轮询任务状态。
            task_status:
              type: string
              enum:
                - PENDING
              description: 任务初始状态，固定为 `PENDING`。
        request_id:
          type: string
          description: 请求唯一标识符。
    KlingTaskQueryResponse:
      type: object
      properties:
        request_id:
          type: string
          description: 请求唯一标识符。
        output:
          type: object
          properties:
            task_id:
              type: string
              description: 任务 ID。
            task_status:
              type: string
              enum:
                - PENDING
                - RUNNING
                - SUCCEEDED
                - FAILED
                - CANCELED
                - UNKNOWN
              description: 任务状态。`PENDING`：等待中；`RUNNING`：生成中；`SUCCEEDED`：成功；`FAILED`：失败；`CANCELED`：任务已取消；`UNKNOWN`：task_id 查询有效期（24 小时）已过期。
            submit_time:
              type: string
              description: 任务提交时间。
            scheduled_time:
              type: string
              description: 任务调度时间。
            end_time:
              type: string
              description: 任务结束时间。
            video_url:
              type: string
              format: uri
              description: 生成的视频 URL，任务成功后返回，有效期 **30 天**。
            watermark_video_url:
              type: string
              format: uri
              description: 带水印视频 URL，仅在 `task_status` 为 SUCCEEDED 且启用水印时返回，有效期 **30 天**。
            orig_prompt:
              type: string
              description: 实际使用的提示词（经模型改写后）。
            code:
              type: string
              description: 错误码，任务失败时返回。
            message:
              type: string
              description: 错误信息，任务失败时返回。
        usage:
          type: object
          description: 用量统计，任务成功后返回。
          properties:
            duration:
              type: number
              description: 计费时长（秒）。无视频输入时等于生成视频时长；3.0 Omni 的 `base` 视频编辑按输入视频时长四舍五入取整计量；4.0 模型有视频输入时等于 max（输入视频总时长，生成视频时长）+ 生成视频时长。
            input_video_duration:
              type: number
              description: 4.0 模型的输入视频总时长（秒），保留两位小数，包含特征参考视频、待编辑视频与视频角色主体；无视频输入时为 0.00。
            output_video_duration:
              type: number
              description: 4.0 模型生成的视频时长（秒），保留两位小数。
            reference_type:
              type: string
              description: 4.0 模型存在视频输入（特征参考视频、待编辑视频、视频角色主体任一）时返回 `video`；无视频输入时不返回该字段。
            size:
              type: string
              description: 视频分辨率，格式如 `1280*720`。
            fps:
              type: integer
              description: 帧率（FPS）。
            video_count:
              type: integer
              description: 生成的视频数量。
            audio:
              type: boolean
              description: 生成视频是否为有声视频。`kling/kling-v3-turbo-video-generation` 和两个 4.0 模型恒为 true（固定音画同出）。
            SR:
              type: string
              description: 超分辨率信息。
    DashScopeErrorResponse:
      type: object
      properties:
        code:
          type: string
          description: 错误码。
        message:
          type: string
          description: 错误信息。
        request_id:
          type: string
          description: 请求唯一标识符。
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: 千问AI平台 API Key。详见[获取 API Key](/api-reference/preparation/api-key)。
````
