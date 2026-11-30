> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Tripo-自动绑骨

> Tripo自动绑骨可自动为3D模型添加骨骼绑定，支持多种骨骼类型。建议先进行可绑骨检查，验证模型兼容性。

## 前提条件

1. **开通服务**：前往[千问AI平台控制台](https://www.qianwenai.com/models)，搜索“**Tripo**”，找到Tripo模型卡片，单击**立即开通**，在弹窗内确认开通及授权。
2. **配置 API Key**：[获取与配置 API Key](/api-reference/preparation/api-key)，再[配置API Key到环境变量](/api-reference/preparation/export-api-key-env)。
3. **准备前序任务**：先创建可产出3D模型的任务（如[Tripo-文生/图生3D模型](/api-reference/3d-generation/create-task)），待任务执行成功后，将其`task_id`传入`original_model_task_id`；也可不创建前序任务，通过`model_url`直接传入模型文件的公网URL。建议先通过[Tripo-可绑骨检查](/api-reference/3d-generation/rig-check)确认模型可绑骨并获取骨骼类型。

## 查询任务结果

创建成功后，保存返回的 `task_id`，通过[查询任务结果](/api-reference/3d-generation/auto-rig/query-result)轮询状态并下载结果。任务 ID 有效期为 **24 小时**，请勿重复创建任务。

## 错误码

如果模型调用失败并返回报错信息，请参见[错误信息](/api-reference/preparation/error-messages)进行解决。

## 其他接口

- [查询任务结果](/api-reference/3d-generation/auto-rig/query-result)

## OpenAPI

````yaml post /api/v1/services/aigc/video-generation/3d-generation
openapi: 3.0.3
info:
  title: Tripo-自动绑骨
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - bearerAuth: []
paths:
  /api/v1/services/aigc/video-generation/3d-generation:
    post:
      summary: Tripo-自动绑骨
      operationId: tripo_auto_rig_api_reference_post__api_v1_services_aigc_video_generation_3d_generation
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
                  description: 模型名称。固定值：`Tripo/Tripo-AutoRig`。
                  enum:
                    - Tripo/Tripo-AutoRig
                input:
                  type: object
                  description: 输入信息。`original_model_task_id`与`model_url`必须二选一，不能同时传入。
                  properties:
                    original_model_task_id:
                      type: string
                      description: |-
                        前序任务ID。传入前序任务创建时返回的`task_id`，系统会自动使用该任务输出的3D模型。与`model_url`二选一。

                        前序任务可为任意产出3D模型文件（如GLB）的任务，例如[Tripo-文生/图生3D模型](/api-reference/3d-generation/create-task)。需满足以下条件：

                        - 前序任务必须已执行成功。
                        - 发起本次调用的账号须与前序任务的账号一致，引用其他账号创建的任务将返回400错误。
                    model_url:
                      type: string
                      description: |-
                        模型文件的公网URL。与`original_model_task_id`二选一。

                        模型限制：

                        - 支持格式：GLB、FBX、OBJ、STL。
                        - 文件大小：不超过150MB。
                parameters:
                  type: object
                  description: 绑骨参数。传入未列出的字段将返回400错误。
                  properties:
                    out_format:
                      type: string
                      description: |-
                        输出格式。默认值为`glb`。可选值：

                        - `glb`：二进制glTF格式，适用于Web。
                        - `fbx`：FBX格式，适用于DCC工具和游戏引擎。

                        传入其他值返回400错误。
                      enum:
                        - glb
                        - fbx
                      default: glb
                    spec:
                      type: string
                      description: |-
                        绑骨规范，即骨骼的命名规范。仅在`rig_type`为`biped`时生效。默认值为`tripo`。可选值：

                        - `tripo`：Tripo原生骨骼命名。
                        - `mixamo`：兼容Mixamo的骨骼命名。使用此规范绑骨的模型不能用于[Tripo-动画重定向](/api-reference/3d-generation/animation-retarget)。
                      enum:
                        - tripo
                        - mixamo
                      default: tripo
                    rig_type:
                      type: string
                      description: |-
                        骨骼类型。默认值为`biped`。建议先调用[Tripo-可绑骨检查](/api-reference/3d-generation/rig-check)，使用其返回的`rig_type`。可选值：

                        - `biped`：双足人形。
                        - `quadruped`：四足动物。
                        - `hexapod`：六足生物。
                        - `octopod`：八足生物。
                        - `avian`：鸟类或有翼生物。
                        - `serpentine`：蛇形生物。
                        - `aquatic`：鱼类或水生生物。
                      enum:
                        - biped
                        - quadruped
                        - hexapod
                        - octopod
                        - avian
                        - serpentine
                        - aquatic
                      default: biped
                    model_version:
                      type: string
                      description: |-
                        绑骨算法版本。默认值为`v1.0-20240301`。可选值：

                        - `v1.0-20240301`：仅适用于（且推荐用于）双足人形绑骨，支持90多种预设动画。
                        - `v2.5-20260210`：适用于非人形的动物绑骨，包括四足、六足、八足、蛇形、水生和鸟类。
                      enum:
                        - v1.0-20240301
                        - v2.5-20260210
                      default: v1.0-20240301
              required:
                - model
                - input
            examples:
              example1:
                summary: 传入前序任务ID
                value:
                  model: Tripo/Tripo-AutoRig
                  input:
                    original_model_task_id: ca51d54a-ffba-4ecc-8e42-xxxxxx
                  parameters:
                    rig_type: biped
              example2:
                summary: 传入模型URL
                value:
                  model: Tripo/Tripo-AutoRig
                  input:
                    model_url: https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260507/ffaaxt/tripo-text-to-3d-result.glb
                  parameters:
                    out_format: fbx
                    rig_type: quadruped
      x-codeSamples:
        - lang: curl
          label: 传入前序任务ID
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "Tripo/Tripo-AutoRig",
                "input": {
                    "original_model_task_id": "ca51d54a-ffba-4ecc-8e42-xxxxxx"
                },
                "parameters": {
                    "rig_type": "biped"
                }
            }'
        - lang: curl
          label: 传入模型URL
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "Tripo/Tripo-AutoRig",
                "input": {
                    "model_url": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260507/ffaaxt/tripo-text-to-3d-result.glb"
                },
                "parameters": {
                    "out_format": "fbx",
                    "rig_type": "quadruped"
                }
            }'
      description: 异步创建任务。保存返回的task_id，并通过查询接口获取结果。
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
````
