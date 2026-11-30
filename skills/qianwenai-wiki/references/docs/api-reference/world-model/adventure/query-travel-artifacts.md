> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# HappyOyster-Adventure-查询Travel产物 API参考

> 查询已完成 Adventure Travel 的录制原片和三个合成变体。对外交付推荐使用 withInstructionAndWatermark。

## 适用范围 <span id="ho-adv-querytravelartifacts-scope" />

`withInstruction` 在 Adventure 中表示**探索交互贴图版**，不是文本指令字幕版。对外交付推荐使用 `withInstructionAndWatermark`。调用前请确认：

- 仅支持**主 API Key**调用，临时 API Key 不可用（错误码 `403003`）。
- Travel 状态为 `completed`，原片 URL 可用是返回产物响应的前提。可通过[查询Travel状态](/api-reference/world-model/adventure/query-travel-status)接口确认。
- `composeStatus != ready` 时可按受控间隔轮询。

调用失败时，请参见[HappyOyster 错误码](/api-reference/world-model/happyoyster-error-code)。

## OpenAPI

````yaml get /api/v2/apps/happyoyster-1.0-adventure/openapi/v1/travels/artifacts
openapi: 3.1.0
info:
  title: HappyOyster Adventure Open API
  description: HappyOyster 世界探索（Adventure）模式 Open API。创建/管理 World、换取体验凭证、查询历史与产物。服务端通过主 API Key 调用，标准 HTTPS REST。客户端通过临时 API Key + ticket 走 RTC 通道实时体验。
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
    description: 千问AI平台
security:
  - BearerAuth: []
paths:
  /api/v2/apps/happyoyster-1.0-adventure/openapi/v1/travels/artifacts:
    get:
      operationId: queryAdventureTravelArtifacts
      summary: 查询Travel产物
      description: 查询已完成 Adventure Travel 的录制原片和三个合成变体。withInstruction 在 Adventure 中表示探索交互贴图版，不是文本指令字幕版。对外交付推荐使用 withInstructionAndWatermark。鉴权要求：仅支持主 API Key 调用，临时 API Key 不可用（错误码 403003）。Travel 状态为 completed，原片 URL 可用是返回产物响应的前提。服务端调用。
      parameters:
        - name: Authorization
          in: header
          required: true
          schema:
            type: string
          description: API Key 鉴权。仅支持主 API Key，以 sk- 开头，如 sk-xxx。通常配置为环境变量 $DASHSCOPE_API_KEY。临时 API Key（st- 开头）调用返回 403003。
        - name: encryptedTravelId
          in: query
          required: true
          schema:
            type: string
          description: 状态为 completed 的 Adventure 加密 Travel ID。由客户端进入房间接口返回。
      responses:
        "200":
          description: 查询产物成功。
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/TravelArtifactsResponse"
              examples:
                all_ready:
                  summary: 四路产物全部就绪
                  value:
                    code: 0
                    message: null
                    data:
                      encryptedTravelId: trvl_a1b2****
                      composeStatus: ready
                      video:
                        original:
                          url: https://cdn.happyoyster.com/exports/trvl_a1b2c3d4e5f6_raw.mp4?v=2
                          status: ready
                          resolution: 720p
                          durationSec: 90
                        withWatermark:
                          url: https://cdn.happyoyster.com/exports/trvl_a1b2c3d4e5f6_wm.mp4?v=2
                          status: ready
                          resolution: null
                          durationSec: 90
                        withInstruction:
                          url: https://cdn.happyoyster.com/exports/trvl_a1b2c3d4e5f6_overlay.mp4?v=2
                          status: ready
                          resolution: null
                          durationSec: 90
                        withInstructionAndWatermark:
                          url: https://cdn.happyoyster.com/exports/trvl_a1b2c3d4e5f6_all.mp4?v=2
                          status: ready
                          resolution: null
                          durationSec: 90
                processing:
                  summary: 合成仍在处理
                  value:
                    code: 0
                    message: null
                    data:
                      encryptedTravelId: trvl_a1b2****
                      composeStatus: processing
                      video:
                        original:
                          url: https://cdn.happyoyster.com/exports/trvl_a1b2c3d4e5f6_raw.mp4?v=2
                          status: ready
                          resolution: 720p
                          durationSec: 90
                        withWatermark:
                          url: null
                          status: processing
                          resolution: null
                          durationSec: null
                        withInstruction:
                          url: null
                          status: processing
                          resolution: null
                          durationSec: null
                        withInstructionAndWatermark:
                          url: null
                          status: processing
                          resolution: null
                          durationSec: null
        "400":
          description: 请求参数错误。
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/HappyOysterErrorResponse"
        "403":
          description: 鉴权或权限错误（如使用临时 API Key 调用、跨千问AI平台账号引用资源）。
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/HappyOysterErrorResponse"
        "404":
          description: 资源不存在或不归属当前账号。
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/HappyOysterErrorResponse"
      x-codeSamples:
        - lang: curl
          label: cURL - 查询Travel产物
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v2/apps/happyoyster-1.0-adventure/openapi/v1/travels/artifacts?encryptedTravelId={encryptedTravelId}' \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY"
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: 千问AI平台 API Key。仅支持主 API Key（sk- 开头）。详见[获取 API Key](/api-reference/preparation/api-key)。
  schemas:
    AdventureCreateWorldRequest:
      type: object
      required:
        - perspective
        - prompt
        - firstFrameImage
      description: Adventure 创建 World 请求体。
      properties:
        async:
          type: boolean
          description: 是否异步创建。默认 true。true：立即返回，World 在后台构建，客户端轮询查询World构建状态；false：服务端每 3 秒轮询一次，最长等待 120 秒，构建完成后返回，超时仍返回 generating，客户端随后改为自行轮询。
          default: true
        perspective:
          type: string
          description: 视角。缺少该字段返回 400000。
          enum:
            - first_person
            - third_person
        prompt:
          type: string
          description: 世界主题描述，支持中英文。非空，最长 2000 字符。缺失、空白或超限返回 400000。
        creationModel:
          type: string
          description: 创建子模式。默认 simple，Adventure 仅支持 simple。
          default: simple
          enum:
            - simple
        uploadMode:
          type: string
          description: 图片上传模式。默认 first_frame，Adventure 仅支持 first_frame。
          default: first_frame
          enum:
            - first_frame
        eventStyle:
          type: string
          description: 事件风格，用于选择剧本生成模板。默认 normal。normal：常规/标准风格（默认），按用户意图补全 4-5 幕，节奏相对平稳；dramatic：戏剧/冲突风格，按约 180 秒三幕骨架生成剧本；regular：旧值，等同 normal，仅用于兼容历史入参，新调用请勿再使用。
          default: normal
          enum:
            - normal
            - dramatic
            - regular
        refWorldId:
          type: string
          description: 基于已有 Adventure World 衍生创建。必须是当前千问AI平台账号名下的 Adventure 加密 World ID；其它模型或其它千问AI平台账号的 World 返回 403001。
        firstFrameImage:
          $ref: "#/components/schemas/FirstFrameImage"
    FirstFrameImage:
      type: object
      description: 直接复用为 World 首帧的图片引用。url 与 base64 二选一且互斥。图片约束：格式 JPG/JPEG/PNG/WebP；单张严格小于 6 MB；宽高比必须为横屏，宽/高为 1.5-2.0；未通过内容安全或版权/IP 校验返回 403004/403005。
      properties:
        url:
          type: string
          description: 首帧图片 URL。与 base64 二选一且互斥。必须是带 Host 的合法 http/https URL，并可由服务端访问。真实格式、大小和首帧宽高比在转存后校验。异步请求可能先返回 generating，随后 World 因图片校验失败进入 failed。
        base64:
          type: string
          description: 首帧图片 base64。与 url 二选一且互斥。推荐使用完整 data URI data:image/<subtype>;base64,<payload>。在创建入口同步校验格式、大小和首帧宽高比。
        referenceType:
          type: string
          description: 参考图类型。默认 default，当前按 default 使用。
          default: default
    CreateWorldResponse:
      type: object
      description: 创建 World 响应。
      properties:
        code:
          type: integer
          description: 返回码。0 表示成功，非 0 为错误码。
        message:
          type: string
          description: 错误信息。成功时为 null。
        data:
          type: object
          description: 响应数据。失败时为 null。
          properties:
            encryptedWorldId:
              type: string
              description: 服务端生成的加密 World ID。同步和异步模式均返回，后续构建状态轮询、详情查询、换取体验凭证均使用此值。
            status:
              type: string
              description: 当前创建状态：generating（构建中）或 ready（就绪）；同步构建失败时也可能为 failed。
              enum:
                - generating
                - ready
                - failed
            firstFrame:
              type: string
              description: World 首帧 URL；尚未生成时为 null。
    HappyOysterErrorResponse:
      type: object
      description: HappyOyster API 错误响应。
      properties:
        code:
          type: integer
          description: 返回码。0 表示成功，非 0 为错误码。
        message:
          type: string
          description: 人类可读的错误信息。成功时为 null。
        data:
          description: 响应数据。失败时为 null。
    AdventureDeleteWorldRequest:
      type: object
      required:
        - encryptedWorldId
      description: Adventure 删除 World 请求体。
      properties:
        encryptedWorldId:
          type: string
          description: 要删除的 Adventure 加密 World ID。由创建World接口返回。
    DeleteWorldResponse:
      type: object
      description: 删除 World 响应。
      properties:
        code:
          type: integer
          description: 返回码。0 表示成功，非 0 为错误码。
        message:
          type: string
          description: 错误信息。成功时为 null。
        data:
          type: object
          description: 响应数据。失败时为 null。
          properties:
            encryptedWorldId:
              type: string
              description: 请求中的加密 World ID。
            deleted:
              type: boolean
              description: true 表示已删除；false 表示本次未删除到 World。
    AdventureEndTravelRequest:
      type: object
      required:
        - encryptedTravelId
      description: Adventure 结束 Travel 请求体。
      properties:
        encryptedTravelId:
          type: string
          description: 要结束的 Adventure 加密 Travel ID。由客户端进入房间接口返回。
        failCode:
          type: string
          description: 无推流超时的失败结束原因。省略时按正常结束处理。当前仅支持 TRAVEL_NO_STREAM_AUTO_END（用于进入房间后超过 noStreamAutoEndTimeoutSec 仍未收到推流的场景，该结束方式不生成回放产物）。传入未支持的值返回 400000。
          enum:
            - TRAVEL_NO_STREAM_AUTO_END
        userAgent:
          type: string
          description: SDK 或客户端版本标识。非空字符串，优先于 HTTP User-Agent。
    EndTravelResponse:
      type: object
      description: 结束 Travel 响应。
      properties:
        code:
          type: integer
          description: 返回码。0 表示成功，非 0 为错误码。
        message:
          type: string
          description: 错误信息。成功时为 null。
        data:
          type: object
          description: 响应数据。失败时为 null。
          properties:
            encryptedTravelId:
              type: string
              description: 已结束的加密 Travel ID。
            status:
              type: string
              description: 结束状态：completed（正常结束）或 failed（带受支持 failCode 时的失败结束）。
              enum:
                - completed
                - failed
            errorCode:
              type: string
              description: 失败原因代码；正常结束时为 null。
            errorMessage:
              type: string
              description: 失败说明；正常结束时为 null。
            endedAt:
              type: string
              description: 结束时间，ISO 8601 格式。
            durationSec:
              type: integer
              description: 有效视频时长秒数；无推流失败结束或时长尚不可解析时为 null。
    AdventureEnterTravelRequest:
      type: object
      required:
        - ticket
      description: Adventure 客户端进入房间请求体。
      properties:
        ticket:
          type: string
          description: 未过期且未使用的一次性凭证。由获取体验凭证接口换取。同一 ticket 再次使用返回 401011。
        maxExperienceTimeSec:
          type: integer
          description: 最大体验时长，单位秒，必须是 JSON 整数。默认 60。可选值：60、90、120。不接受字符串或其它数值（如 "60" 不是合法值）；非法档位返回 400000。服务端在达到该时长后自动结束 Travel。
          enum:
            - 60
            - 90
            - 120
          default: 60
    EnterTravelResponse:
      type: object
      description: 客户端进入房间响应。
      properties:
        code:
          type: integer
          description: 返回码。0 表示成功，非 0 为错误码。
        message:
          type: string
          description: 错误信息。成功时为 null。
        data:
          type: object
          description: 响应数据。失败时为 null。
          properties:
            encryptedTravelId:
              type: string
              description: 新创建的加密 Travel ID。后续查询Travel状态、结束、产物查询均使用此值。
            encryptedWorldId:
              type: string
              description: 当前 Travel 对应的加密 World ID。
            mode:
              type: integer
              description: Adventure 恒为 1。
            creationModel:
              type: string
              description: Adventure 恒为 simple。
            playUrl:
              type: string
              description: 暂不可用，固定为 null。
            firstFrame:
              type: string
              description: World 首帧 URL。
            rtcConfig:
              type: object
              description: RTC 入会配置；没有可用推流频道时为 null，客户端不能据此开始播放。
              properties:
                channelId:
                  type: string
                  description: RTC 频道 ID。
                appId:
                  type: string
                  description: 平台分配的 RTC 应用 ID。
                token:
                  type: string
                  description: RTC 入会 Token。
                userId:
                  type: string
                  description: RTC 入会用户 ID，固定为 user_1。
            version:
              type: string
              description: Adventure 进房版本，固定为 wanderV2。须按此版本通过 SDK sendCommand 发送控制数据。
            aspectRatio:
              type: string
              description: Adventure 固定为 null；播放器画幅不从本字段读取，跟随首帧图比例。
            noStreamAutoEndTimeoutSec:
              type: integer
              description: 无推流自动结束超时秒数，默认 30，以实际响应为准。进房后若在此时间内 rtcStatus 未进入推流态，应调用结束Travel并传入 failCode=TRAVEL_NO_STREAM_AUTO_END。
            maxExperienceTimeSec:
              type: integer
              description: 服务端实际采用的体验时长，只会是 60 / 90 / 120。达到该时长后服务端自动结束 Travel。
    AdventureGetTravelCredentialRequest:
      type: object
      required:
        - encryptedWorldId
      description: Adventure 获取体验凭证请求体。
      properties:
        encryptedWorldId:
          type: string
          description: 当前千问AI平台账号名下、状态为 ready 的 Adventure World ID。由创建World接口返回。
    TravelCredentialResponse:
      type: object
      description: 获取体验凭证响应。
      properties:
        code:
          type: integer
          description: 返回码。0 表示成功，非 0 为错误码。
        message:
          type: string
          description: 错误信息。成功时为 null。
        data:
          type: object
          description: 响应数据。失败时为 null。
          properties:
            ticket:
              type: string
              description: 前缀为 tk_ 的一次性 Travel 凭证。有效期 1800 秒（30 分钟），且只能成功使用一次。
            expiresIn:
              type: integer
              description: 有效期秒数，固定为 1800，即 30 分钟。
            encryptedWorldId:
              type: string
              description: 凭证对应的加密 World ID。
    TravelArtifactsResponse:
      type: object
      description: 查询 Travel 产物响应。
      properties:
        code:
          type: integer
          description: 返回码。0 表示成功，非 0 为错误码。
        message:
          type: string
          description: 错误信息。成功时为 null。
        data:
          type: object
          description: 响应数据。失败时为 null。
          properties:
            encryptedTravelId:
              type: string
              description: 加密 Travel ID。
            composeStatus:
              type: string
              description: 三个合成变体的聚合状态：ready（withWatermark、withInstruction、withInstructionAndWatermark 均为 ready）、partial（至少一个合成变体为 ready，但未全部就绪）、processing（三个合成变体均不是 ready）。只聚合三个合成变体，不包含 original。
              enum:
                - ready
                - partial
                - processing
            video:
              type: object
              description: 主线视频的四种固定变体。每项含 url、status、resolution、durationSec。
              properties:
                original:
                  $ref: "#/components/schemas/TravelArtifactVideoVariant"
                withWatermark:
                  $ref: "#/components/schemas/TravelArtifactVideoVariant"
                withInstruction:
                  $ref: "#/components/schemas/TravelArtifactVideoVariant"
                withInstructionAndWatermark:
                  $ref: "#/components/schemas/TravelArtifactVideoVariant"
    TravelArtifactVideoVariant:
      type: object
      description: 视频变体信息。
      properties:
        url:
          type: string
          description: 下载 URL；processing 或 unavailable 时为 null。
        status:
          type: string
          description: 单项状态：ready（已就绪，url 可访问）、processing（仍在合成，url=null）、unavailable（合成失败或 URL 暂不可用，url=null）。
          enum:
            - ready
            - processing
            - unavailable
        resolution:
          type: string
          description: original 命中 720p 时为 "720p"；其它情况可能为 null。
        durationSec:
          type: integer
          description: 统一解析得到的视频时长秒数；可解析时所有 ready 变体均填写该值，processing / unavailable 或时长暂不可解析时可为 null。
    TravelListResponse:
      type: object
      description: 查询 Travel 列表响应。
      properties:
        code:
          type: integer
          description: 返回码。0 表示成功，非 0 为错误码。
        message:
          type: string
          description: 错误信息。成功时为 null。
        data:
          type: object
          description: 响应数据。失败时为 null。
          properties:
            items:
              type: array
              description: 当前页 Travel 列表；无结果时为空数组。每项含 encryptedTravelId、status、mode（恒为 1）、encryptedWorldId、durationSec（进行中、失败或时长尚不可用时为 null）、createdAt、endedAt（进行中时为 null）。
              items:
                $ref: "#/components/schemas/TravelListItem"
            pagination:
              $ref: "#/components/schemas/Pagination"
    TravelListItem:
      type: object
      description: Travel 列表项。
      properties:
        encryptedTravelId:
          type: string
          description: 加密 Travel ID。
        status:
          type: string
          description: Travel 生命周期状态：init、pending、running、failed、completed。
          enum:
            - init
            - pending
            - running
            - failed
            - completed
        mode:
          type: integer
          description: Adventure 恒为 1。
        encryptedWorldId:
          type: string
          description: 关联的加密 World ID。
        durationSec:
          type: integer
          description: 有效视频时长秒数；进行中、失败或时长尚不可用时为 null。
        createdAt:
          type: string
          description: 创建时间，ISO 8601 格式。
        endedAt:
          type: string
          description: 结束时间，ISO 8601 格式；进行中时为 null。
    Pagination:
      type: object
      description: 分页信息。
      properties:
        page:
          type: integer
          description: 当前页码。
        pageSize:
          type: integer
          description: 每页条数。
        total:
          type: integer
          description: 总条数。
        hasMore:
          type: boolean
          description: page * pageSize < total 时为 true。
    TravelStatusResponse:
      type: object
      description: 查询 Travel 状态响应。
      properties:
        code:
          type: integer
          description: 返回码。0 表示成功，非 0 为错误码。
        message:
          type: string
          description: 错误信息。成功时为 null。
        data:
          type: object
          description: 响应数据。失败时为 null。
          properties:
            encryptedTravelId:
              type: string
              description: 加密 Travel ID。
            status:
              type: string
              description: Travel 生命周期状态：init（正在初始化会话资源）、pending（排队或等待服务资源）、running（正在运行，可以通过 SDK sendCommand 实时操控）、failed（Travel 失败）、completed（Travel 已结束，可查询产物）。Adventure 产品能力没有 paused 状态。
              enum:
                - init
                - pending
                - running
                - failed
                - completed
            rtcStatus:
              type: string
              description: 服务端 RTC 推流状态；与客户端上报的 clientStreamStatus 不同。
            updateTime:
              type: string
              description: 最近更新时间，ISO 8601 格式。
            userInstructions:
              type: array
              description: 用户文本指令列表；Adventure 不支持 HTTP instruct，通常为 null。
              items:
                type: string
            chapters:
              type: array
              description: 章节列表；未生成章节数据时为 null。
              items:
                type: object
            characterActions:
              type: array
              description: 当前角色 / 主体可用动作 ID；无推荐时为 []。通常返回 2-4 个。常见动作：dash（前冲）、jump（跳跃）、crouch（下蹲 / 下趴）、attack（攻击）。
              items:
                type: string
            environmentActions:
              type: array
              description: 当前场景可用环境交互动作 ID；无推荐时为 []。服务端按场景从固定动作池中选择 0-3 个，可返回空数组。常见动作：ride_horse、ride_bicycle、ride_motorcycle、enter_exit_car、open_close_door、take_cover、car_light、car_horn。
              items:
                type: string
    WorldBuildStatusResponse:
      type: object
      description: 查询 World 构建状态响应。
      properties:
        code:
          type: integer
          description: 返回码。0 表示成功，非 0 为错误码。
        message:
          type: string
          description: 错误信息。成功时为 null。
        data:
          type: object
          description: 响应数据。失败时为 null。
          properties:
            encryptedWorldId:
              type: string
              description: 加密 World ID。
            status:
              type: string
              description: 构建状态：generating（构建中）、ready（就绪，可换取体验凭证并进房）、failed（构建失败）。
              enum:
                - generating
                - ready
                - failed
            firstFrame:
              type: string
              description: World 首帧 URL；尚未生成或构建失败时为 null。
            name:
              type: string
              description: World 名称。仅 status=ready 时返回。
            mode:
              type: integer
              description: Adventure 恒为 1。仅 status=ready 时返回。
    WorldDetailResponse:
      type: object
      description: 查询 World 详情响应。
      properties:
        code:
          type: integer
          description: 返回码。0 表示成功，非 0 为错误码。
        message:
          type: string
          description: 错误信息。成功时为 null。
        data:
          type: object
          description: 响应数据。失败时为 null。
          properties:
            encryptedWorldId:
              type: string
              description: 加密 World ID。
            name:
              type: string
              description: World 名称。
            status:
              type: string
              description: 构建状态：generating / ready / failed。
              enum:
                - generating
                - ready
                - failed
            mode:
              type: integer
              description: Adventure 恒为 1。
            creationModel:
              type: string
              description: Adventure 恒为 simple。
            prompt:
              type: string
              description: 创建时提交的顶层 Prompt。
            eventStyle:
              type: string
              description: 创建时的事件风格：normal / dramatic / regular。
              enum:
                - normal
                - dramatic
                - regular
            perspective:
              type: string
              description: 视角：first_person / third_person。
              enum:
                - first_person
                - third_person
            uploadMode:
              type: string
              description: 固定为 first_frame。
            resolution:
              type: string
              description: Adventure 不使用该字段，通常为 null。
            aspectRatio:
              type: string
              description: Adventure 不使用该字段，固定为 null。
            layout:
              type: string
              description: Adventure 不使用该字段，通常为 null。
            narrative:
              type: string
              description: Adventure 不使用该字段，通常为 null。
            refWorldId:
              type: string
              description: 衍生创建时使用的加密参考 World ID；无则为 null。
            firstFrameImage:
              type: object
              description: 创建时的必填首帧图片；只返回 URL 形式。含 url 和 referenceType。
              properties:
                url:
                  type: string
                  description: 首帧图片 URL。
                referenceType:
                  type: string
                  description: 参考图类型。
            inputImages:
              type: string
              description: Adventure 当前不使用该字段。
            sceneImage:
              type: string
              description: Adventure 不使用该字段，通常为 null。
            roleImage:
              type: string
              description: Adventure 不使用该字段，通常为 null。
            scenePrompt:
              type: string
              description: Adventure 不使用该字段，通常为 null。
            rolePrompt:
              type: string
              description: Adventure 不使用该字段，通常为 null。
            scriptList:
              type: string
              description: Adventure 不支持 ScriptList，固定为 null。
            previewUrl:
              type: string
              description: 当前固定为 null。
            createdAt:
              type: string
              description: 创建时间，ISO 8601 格式。
            updatedAt:
              type: string
              description: 最近更新时间，ISO 8601 格式。
    WorldListResponse:
      type: object
      description: 查询 World 列表响应。
      properties:
        code:
          type: integer
          description: 返回码。0 表示成功，非 0 为错误码。
        message:
          type: string
          description: 错误信息。成功时为 null。
        data:
          type: object
          description: 响应数据。失败时为 null。
          properties:
            items:
              type: array
              description: 当前页 World 列表；无结果时为空数组。每项含 encryptedWorldId、name、status、mode（恒为 1）、previewUrl（通常为 null）、createdAt、perspective、creationModel（恒为 simple）、uploadMode（固定为 first_frame）。
              items:
                $ref: "#/components/schemas/WorldListItem"
            pagination:
              $ref: "#/components/schemas/Pagination"
    WorldListItem:
      type: object
      description: World 列表项。
      properties:
        encryptedWorldId:
          type: string
          description: 加密 World ID。
        name:
          type: string
          description: World 名称。
        status:
          type: string
          description: 构建状态：generating / ready / failed。
          enum:
            - generating
            - ready
            - failed
        mode:
          type: integer
          description: Adventure 恒为 1。
        previewUrl:
          type: string
          description: 预览 URL，通常为 null。
        createdAt:
          type: string
          description: 创建时间，ISO 8601 格式。
        perspective:
          type: string
          description: 视角：first_person / third_person。
          enum:
            - first_person
            - third_person
        creationModel:
          type: string
          description: Adventure 恒为 simple。
        uploadMode:
          type: string
          description: 固定为 first_frame。
````
