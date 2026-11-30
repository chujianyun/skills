> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Tripo-动画重定向

> Tripo动画重定向可将预设动画应用到已绑骨的3D模型上，单次最多5个动画。

## 前提条件

1. **开通服务**：前往[千问AI平台控制台](https://www.qianwenai.com/models)，搜索“**Tripo**”，找到Tripo模型卡片，单击**立即开通**，在弹窗内确认开通及授权。
2. **配置 API Key**：[获取与配置 API Key](/api-reference/preparation/api-key)，再[配置API Key到环境变量](/api-reference/preparation/export-api-key-env)。
3. **准备前序任务**：先通过[Tripo-自动绑骨](/api-reference/3d-generation/auto-rig)创建任务（`spec`不能为`mixamo`），待任务执行成功后，将其`task_id`传入`original_model_task_id`。

## 查询任务结果

创建成功后，保存返回的 `task_id`，通过[查询任务结果](/api-reference/3d-generation/animation-retarget/query-result)轮询状态并下载结果。任务 ID 有效期为 **24 小时**，请勿重复创建任务。

## 动画名称列表

以下为`parameters.animations`和`parameters.animation`参数的可选值。名称须带`preset:`前缀，区分大小写。

### 常用动画

- `preset:idle`：待机
- `preset:walk`：行走
- `preset:run`：奔跑
- `preset:jump`：跳跃
- `preset:climb`：攀爬
- `preset:dive`：俯冲
- `preset:slash`：挥砍
- `preset:shoot`：射击
- `preset:hurt`：受击
- `preset:fall`：跌落
- `preset:turn`：转身

### 非人形骨骼

非人形骨骼仅支持以下名称，写法为`preset:<体型>:<动作>`。

- 四足（`quadruped`）：`preset:quadruped:walk`、`preset:quadruped:catwalk`
- 水生（`aquatic`）：`preset:aquatic:march`
- 蛇形（`serpentine`）：`preset:serpentine:march`
- 六足（`hexapod`）：`preset:hexapod:walk`
- 八足（`octopod`）：`preset:octopod:walk`

### 人形骨骼

人形骨骼（`biped`）的动作名有两种等价写法：`preset:<动作>`或`preset:biped:<动作>`，例如`preset:walk`与`preset:biped:walk`效果相同。

- `preset:afraid`、`preset:agree`、`preset:angry_01`、`preset:angry_02`、`preset:angry_03`
- `preset:basketball_shot`、`preset:blade_wraparound_test`、`preset:bow`、`preset:box_01`、`preset:box_02`、`preset:box_03`
- `preset:cast_a_spell`、`preset:cheer`、`preset:chop`、`preset:clap`、`preset:climb`、`preset:complain_01`、`preset:complain_02`、`preset:cpr`、`preset:cross_body_crunch`、`preset:crossover_dribble`、`preset:cry`
- `preset:dance_01`、`preset:dance_02`、`preset:dance_03`、`preset:dance_04`、`preset:dance_05`、`preset:dance_06`、`preset:defeat_02`、`preset:defeat_03`、`preset:depressed`、`preset:dig`、`preset:dive`、`preset:dribble`
- `preset:fall`、`preset:fire`、`preset:flee_01`、`preset:flee_02`、`preset:flip`、`preset:fold_arms`、`preset:football_catch`、`preset:football_pass`、`preset:football_save`、`preset:freaky`、`preset:frightened`、`preset:front_kick_01`、`preset:front_kick_02`、`preset:frustrated_01`、`preset:frustrated_02`
- `preset:golf`、`preset:greet_01`、`preset:greet_02`、`preset:greet_03`、`preset:greet_04`
- `preset:heart_pose`、`preset:hit_to_body_01`、`preset:hit_to_body_02`、`preset:hit_to_head`、`preset:hit_to_side`、`preset:hit_to_stomach`、`preset:hug`、`preset:hurt`
- `preset:idle`
- `preset:jump`、`preset:jump_down`、`preset:jump_rope_01`、`preset:jump_rope_02`
- `preset:laugh_01`、`preset:laugh_02`、`preset:lift_heavy`、`preset:look_around`
- `preset:make_a_call_01`、`preset:make_a_call_02`
- `preset:pitch_baseball`、`preset:play_mobile_game`、`preset:play_video_game`、`preset:press-up`
- `preset:run`、`preset:run_upstairs`
- `preset:scared_01`、`preset:scared_02`、`preset:scratch`、`preset:shoot`、`preset:shovel`、`preset:sing_01`、`preset:sing_02`、`preset:sing_03`、`preset:sing_04`、`preset:sit`、`preset:slash`、`preset:sob`、`preset:standing_relax`、`preset:surf`、`preset:swagger`、`preset:swim`、`preset:sword_judgment_test`
- `preset:turn`
- `preset:victory_celebration`、`preset:volleyball`
- `preset:wait`、`preset:walk`、`preset:warm_up`、`preset:wave_goodbye_01`、`preset:wave_goodbye_02`

## 错误码

如果模型调用失败并返回报错信息，请参见[错误信息](/api-reference/preparation/error-messages)进行解决。

## 其他接口

- [查询任务结果](/api-reference/3d-generation/animation-retarget/query-result)

## OpenAPI

````yaml post /api/v1/services/aigc/video-generation/3d-generation
openapi: 3.0.3
info:
  title: Tripo-动画重定向
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - bearerAuth: []
paths:
  /api/v1/services/aigc/video-generation/3d-generation:
    post:
      summary: Tripo-动画重定向
      operationId: tripo_animation_retarget_api_reference_post__api_v1_services_aigc_video_generation_3d_generation
      parameters:
        - name: X-DashScope-Async
          in: header
          required: true
          schema:
            type: string
            enum:
              - enable
          description: 必须设置为enable。缺少此请求头将报错：current user api does not support synchronous calls。
      responses:
        "200":
          description: 任务创建成功。使用返回的task_id查询任务状态和结果。
          content:
            application/json:
              schema:
                type: object
                properties:
                  output:
                    type: object
                    description: 任务输出信息。
                    properties:
                      task_id:
                        type: string
                        description: 任务ID。查询有效期24小时。
                      task_status:
                        type: string
                        description: 任务状态：PENDING（排队中）、RUNNING（处理中）、SUCCEEDED（成功）、FAILED（失败）、CANCELED（取消）、UNKNOWN（不存在或已过期）。
                        enum:
                          - PENDING
                          - RUNNING
                          - SUCCEEDED
                          - FAILED
                          - CANCELED
                          - UNKNOWN
                  request_id:
                    type: string
                    description: 请求唯一标识。可用于请求明细溯源和问题排查。
                  code:
                    type: string
                    description: 请求失败的错误码。请求成功时不会返回此参数，详情请参见[错误码](/api-reference/preparation/error-messages)。
                  message:
                    type: string
                    description: 请求失败的详细信息。请求成功时不会返回此参数，详情请参见[错误码](/api-reference/preparation/error-messages)。
              example:
                output:
                  task_status: PENDING
                  task_id: 0385dc79-5ff8-4d82-bcb6-xxxxxx
                request_id: 4909100c-7b5a-9f92-bfe5-xxxxxx
        "400":
          description: 请求参数无效。根据错误信息检查参数、请求格式和接口要求。
          content:
            application/json:
              schema:
                type: object
                properties:
                  code:
                    type: string
                  message:
                    type: string
                  request_id:
                    type: string
              example:
                code: InvalidParameter
                message: The parameter is invalid.
                request_id: 7438d53d-6eb8-4596-8835-xxxxxx
        "401":
          description: API Key 无效或缺失，鉴权失败。
          content:
            application/json:
              schema:
                type: object
                properties:
                  code:
                    type: string
                  message:
                    type: string
                  request_id:
                    type: string
              example:
                code: InvalidApiKey
                message: No API-key provided.
                request_id: 7438d53d-6eb8-4596-8835-xxxxxx
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                model:
                  type: string
                  description: 模型名称。固定值：`Tripo/Tripo-AnimationRetarget`。
                  enum:
                    - Tripo/Tripo-AnimationRetarget
                input:
                  type: object
                  description: 输入信息。
                  properties:
                    original_model_task_id:
                      type: string
                      description: |-
                        前序任务ID。仅支持[Tripo-自动绑骨](/api-reference/3d-generation/auto-rig)任务，传入该任务创建时返回的`task_id`，系统会自动使用该任务输出的已绑骨模型。

                        - 前序任务必须已执行成功。
                        - 发起本次调用的账号须与前序任务的账号一致，引用其他账号创建的任务将返回400错误。
                        - 使用`mixamo`规格（`spec`）绑骨的模型不能用于动画重定向。
                  required:
                    - original_model_task_id
                parameters:
                  type: object
                  description: 动画重定向参数。`animations`与`animation`必须二选一，不能同时传入。
                  properties:
                    animations:
                      type: array
                      items:
                        type: string
                      description: |-
                        预设动画名称列表，最多5个，**按动画个数计费**。与`animation`互斥，只能二选一。

                        每个元素须为带`preset:`前缀的预制动画名称（如`preset:walk`），区分大小写。不在列表中的名称在创建任务时返回400错误，不扣费。

                        完整的动画名称请参见[动画名称列表](/api-reference/3d-generation/animation-retarget#动画名称列表)。
                      minItems: 1
                      maxItems: 5
                    animation:
                      type: string
                      description: 单个预设动画名称，取值要求与`animations`相同。与`animations`互斥，只能二选一。此参数为旧版参数，计为1个动画，计费与`animations`只传1个动画时相同。
                    out_format:
                      type: string
                      description: |-
                        输出格式。默认值为`glb`。可选值：

                        - `glb`：二进制glTF格式，适用于Web。
                        - `fbx`：FBX格式，适用于DCC工具和游戏引擎。
                      enum:
                        - glb
                        - fbx
                      default: glb
                    bake_animation:
                      type: boolean
                      description: 是否烘焙动画。该参数已废弃，传入不会报错，也不会生效或计费，仅为向后兼容保留，无需传入。
                      deprecated: true
                    export_with_geometry:
                      type: boolean
                      description: 导出时是否包含几何体。默认值为`true`。
                      default: true
                    animate_in_place:
                      type: boolean
                      description: 是否原地播放动画。默认值为`false`。设为`true`时，模型在动画中不产生位移。
                      default: false
              required:
                - model
                - input
                - parameters
            examples:
              example1:
                summary: 单个动画
                value:
                  model: Tripo/Tripo-AnimationRetarget
                  input:
                    original_model_task_id: ca51d54a-ffba-4ecc-8e42-xxxxxx
                  parameters:
                    animations:
                      - preset:walk
                    out_format: fbx
              example2:
                summary: 多个动画
                value:
                  model: Tripo/Tripo-AnimationRetarget
                  input:
                    original_model_task_id: ca51d54a-ffba-4ecc-8e42-xxxxxx
                  parameters:
                    animations:
                      - preset:walk
                      - preset:run
                    out_format: glb
              example3:
                summary: 非人形骨骼
                value:
                  model: Tripo/Tripo-AnimationRetarget
                  input:
                    original_model_task_id: ca51d54a-ffba-4ecc-8e42-xxxxxx
                  parameters:
                    animations:
                      - preset:quadruped:walk
      x-codeSamples:
        - lang: curl
          label: 单个动画
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "Tripo/Tripo-AnimationRetarget",
                "input": {
                    "original_model_task_id": "ca51d54a-ffba-4ecc-8e42-xxxxxx"
                },
                "parameters": {
                    "animations": ["preset:walk"],
                    "out_format": "fbx"
                }
            }'
        - lang: curl
          label: 多个动画
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "Tripo/Tripo-AnimationRetarget",
                "input": {
                    "original_model_task_id": "ca51d54a-ffba-4ecc-8e42-xxxxxx"
                },
                "parameters": {
                    "animations": ["preset:walk", "preset:run"],
                    "out_format": "glb"
                }
            }'
        - lang: curl
          label: 非人形骨骼
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "Tripo/Tripo-AnimationRetarget",
                "input": {
                    "original_model_task_id": "ca51d54a-ffba-4ecc-8e42-xxxxxx"
                },
                "parameters": {
                    "animations": ["preset:quadruped:walk"]
                }
            }'
      description: 异步创建任务。保存返回的task_id，并通过查询接口获取结果。
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
````
