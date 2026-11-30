> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Tripo-贴图

> Tripo贴图可为已有3D模型生成贴图，支持PBR材质和最高8K贴图质量。

## 前提条件

1. **开通服务**：前往[千问AI平台控制台](https://www.qianwenai.com/models)，搜索“**Tripo**”，找到Tripo模型卡片，单击**立即开通**，在弹窗内确认开通及授权。
2. **配置 API Key**：[获取与配置 API Key](/api-reference/preparation/api-key)，再[配置API Key到环境变量](/api-reference/preparation/export-api-key-env)。
3. **准备前序任务**：先创建可产出3D模型的任务（如[Tripo-文生/图生3D模型](/api-reference/3d-generation/create-task)），待任务执行成功后，将其`task_id`传入`original_model_task_id`；也可不创建前序任务，通过`model_url`直接传入模型文件的公网URL。

## 查询任务结果

创建成功后，保存返回的 `task_id`，通过[查询贴图结果](/api-reference/3d-generation/texture/query-result)轮询任务状态并下载模型。任务 ID 有效期为 **24 小时**，请勿重复创建任务。

## 错误码

如果模型调用失败并返回报错信息，请参见[错误信息](/api-reference/preparation/error-messages)进行解决。

## OpenAPI

````yaml post /api/v1/services/aigc/video-generation/3d-generation
openapi: 3.0.3
info:
  title: Tripo-贴图
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - bearerAuth: []
paths:
  /api/v1/services/aigc/video-generation/3d-generation:
    post:
      summary: Tripo-贴图
      operationId: tripo_texture_api_reference_post__api_v1_services_aigc_video_generation_3d_generation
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
          description: 任务提交成功。保存task_id用于查询状态和结果。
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
                        description: 任务状态：PENDING（排队中）、RUNNING（处理中）、SUCCEEDED（成功）、FAILED（失败）、CANCELED（取消）、UNKNOWN（不存在或已过期）。
                        enum:
                          - PENDING
                          - RUNNING
                          - SUCCEEDED
                          - FAILED
                          - CANCELED
                          - UNKNOWN
                      task_id:
                        type: string
                        description: 任务ID。查询有效期24小时。
                    description: 任务输出信息。
                  request_id:
                    type: string
                    description: 请求唯一标识。可用于请求明细溯源和问题排查。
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
                    description: 请求失败的错误码。请求成功时不会返回此参数，详情请参见[错误码](/api-reference/preparation/error-messages)。
                  message:
                    type: string
                    description: 请求失败的详细信息。请求成功时不会返回此参数，详情请参见[错误码](/api-reference/preparation/error-messages)。
                  request_id:
                    type: string
                    description: 请求唯一标识。可用于请求明细溯源和问题排查。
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
                    description: 请求失败的错误码。请求成功时不会返回此参数，详情请参见[错误码](/api-reference/preparation/error-messages)。
                  message:
                    type: string
                    description: 请求失败的详细信息。请求成功时不会返回此参数，详情请参见[错误码](/api-reference/preparation/error-messages)。
                  request_id:
                    type: string
                    description: 请求唯一标识。可用于请求明细溯源和问题排查。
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
                  description: 模型名称。固定值：`Tripo/Tripo-Texture`。
                  enum:
                    - Tripo/Tripo-Texture
                input:
                  type: object
                  properties:
                    model_url:
                      type: string
                      description: |-
                        可公开访问的3D模型文件URL。与`original_model_task_id`二选一。

                        模型限制：

                        - 支持格式：GLB、GLTF、FBX、OBJ、STL。
                        - 文件大小：不超过150MB。
                    original_model_task_id:
                      type: string
                      description: |-
                        前序任务ID。传入前序任务创建时返回的`task_id`，系统会自动使用该任务输出的3D模型。与`model_url`二选一。

                        前序任务可为任意产出3D模型文件（如GLB）的任务，例如[Tripo-文生/图生3D模型](/api-reference/3d-generation/create-task)。需满足以下条件：

                        - 前序任务必须已执行成功。
                        - 发起本次调用的账号须与前序任务的账号一致，引用其他账号创建的任务将返回400错误。
                        - 前序任务不是Tripo-文生/图生3D模型任务时，须同时传入`texture_prompt`。
                        - 使用`part_names`时，须传入[Tripo-网格分割](/api-reference/3d-generation/segmentation)任务的`task_id`。
                  description: 输入信息。`original_model_task_id`与`model_url`必须二选一，不能同时传入。
                parameters:
                  type: object
                  properties:
                    texture_quality:
                      type: string
                      description: |-
                        贴图质量。可选值：

                        - `standard`：默认值，标清贴图，兼顾质量与速度。
                        - `detailed`：高清贴图，保真度更高，生成速度较慢。
                        - `extreme`：8K贴图，保真度最高，相比`detailed`消耗更多积分。
                      enum:
                        - standard
                        - detailed
                        - extreme
                      default: standard
                    texture_prompt:
                      type: object
                      properties:
                        text:
                          type: string
                          description: 描述期望贴图风格的文本提示词。
                        image:
                          type: string
                          description: 单张参考图的公网URL。
                        style_image:
                          type: string
                          description: 风格参考图的公网URL，仅可与text搭配使用，建议分辨率不低于256×256像素。
                        images:
                          description: 多视角参考图，必须提供正面且至少提供2个视角。对象省略缺失视角；数组按正面、左侧、背面、右侧排列，缺失视角传null或空字符串。
                          oneOf:
                            - type: object
                              required:
                                - front
                              minProperties: 2
                              additionalProperties: false
                              properties:
                                front:
                                  type: string
                                  description: 正面参考图的公网URL。
                                left:
                                  type: string
                                  description: 左侧参考图的公网URL。
                                back:
                                  type: string
                                  description: 背面参考图的公网URL。
                                right:
                                  type: string
                                  description: 右侧参考图的公网URL。
                              title: 按视角名称传入（对象）
                            - type: array
                              minItems: 4
                              maxItems: 4
                              items:
                                type: string
                                nullable: true
                              title: 按视角顺序传入（数组）
                      description: |-
                        贴图引导输入，用于通过文本或参考图指导贴图生成。待贴图模型由Tripo生成时可不传，但前序任务不是Tripo-文生/图生3D模型任务（如网格分割任务）时必须传入，否则任务失败。`text`、`image`、`images`三者互斥，只能选择其一；`style_image`仅可与`text`搭配使用。

                        - `text`：描述期望贴图风格的文本提示词。示例：

                          ```json
                          {"text": "磨损的皮革带划痕"}
                          ```

                        - `style_image`：风格参考图的公网URL，仅可与`text`搭配使用，建议分辨率不低于256×256像素。示例：

                          ```json
                          {"text": "赛博朋克风格", "style_image": "https://.../xx.png"}
                          ```
                        - `image`：单张参考图的公网URL。
                        - `images`：多视角参考图，须传入正面视角，且至少提供2个视角。支持以下两种写法：
                          - key-value写法（推荐）：传入一个对象，以视角名称为键、图片的公网URL为值。视角名称可选`front`（正面）、`left`（左侧）、`back`（背面）、`right`（右侧），没有的视角直接省略。

                            ```json
                            {
                                "images": {
                                    "front": "https://.../front.png",
                                    "left": "https://.../left.png"
                                }
                            }
                            ```

                          - 数组写法：传入长度为4的数组，按正面、左侧、背面、右侧的顺序依次填入图片的公网URL，缺失的视角传`null`或`""`占位。

                            ```json
                            {
                                "images": [
                                    "https://.../front.png",
                                    "https://.../left.png",
                                    null,
                                    null
                                ]
                            }
                            ```

                        参考图（`style_image`、`image`、`images`）须为公网URL，单张图片不超过20MB，建议使用JPG、PNG或WebP格式。

                        若通过`original_model_task_id`发起贴图任务，建议在本次请求中重新传入参考图。

                        `text`、`image`、`images`必须三选一，不能同时传入；`style_image`仅可与`text`搭配使用。
                    model_version:
                      type: string
                      description: |-
                        贴图模型版本。请根据源3D模型的生成版本选择。可选值：

                        - `v3.0-20250812`：默认值。推荐用于`v3.0-20250812`或`v3.1-20260211`版本生成的模型。
                        - `v2.5-20250123`：推荐用于`v2.5-20250123`版本生成的模型。
                      enum:
                        - v3.0-20250812
                        - v2.5-20250123
                      default: v3.0-20250812
                    pbr:
                      type: boolean
                      description: 是否生成PBR材质。默认值为`true`。
                      default: true
                    texture_alignment:
                      type: string
                      description: |-
                        贴图对齐优先级。可选值：

                        - `original_image`：默认值，优先匹配输入图像的颜色。
                        - `geometry`：优先匹配几何体。
                      enum:
                        - original_image
                        - geometry
                      default: original_image
                    texture_seed:
                      type: integer
                      description: |-
                        贴图生成的随机种子。取值范围：-2147483648\~2147483647。

                        使用相同种子将生成相同的贴图。不设置时每次使用随机种子。
                      minimum: -2147483648
                      maximum: 2147483647
                    bake:
                      type: boolean
                      description: 是否将高级材质效果烘焙到基础贴图中，以提高兼容性。默认值为`true`。
                      default: true
                    part_names:
                      type: array
                      items:
                        type: string
                      description: |-
                        需要贴图的部件名称列表。

                        - 部件名取自前序网格分割任务结果模型（GLB）中的部件节点名，形如`tripo_part_0`、`tripo_part_1`；任务结果字段不单独返回部件名，且编号可能不连续，请读取 GLB 的节点名获取。
                        - 仅当前序任务为[Tripo-网格分割](/api-reference/3d-generation/segmentation)任务（或[Tripo-智能分割](/api-reference/3d-generation/smart-segmentation)返回的`seg_task_id`）时有效。
                        - 不传则处理全部部件。
                        - 传入不存在的名称不报错、照常计费。
                    compress:
                      type: string
                      description: |-
                        压缩模式。不传则不压缩。可选值：

                        - `geometry`：使用 meshopt 压缩几何数据，减小文件体积。
                      enum:
                        - geometry
                  description: 贴图参数。
              required:
                - model
                - input
            examples:
              example1:
                summary: 模型URL + 文本引导
                value:
                  model: Tripo/Tripo-Texture
                  input:
                    model_url: https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260507/ffaaxt/tripo-text-to-3d-result.glb
                  parameters:
                    texture_quality: standard
                    texture_prompt:
                      text: 橘白相间的短毛猫
              example2:
                summary: 任务ID + 参考图引导
                value:
                  model: Tripo/Tripo-Texture
                  input:
                    original_model_task_id: 57f62a73-a9f0-4846-9627-xxxxxx
                  parameters:
                    texture_quality: detailed
                    pbr: false
                    bake: true
                    texture_alignment: geometry
                    texture_prompt:
                      image: https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260424/liafix/tripo-images-1.png
      x-codeSamples:
        - lang: curl
          label: 模型URL + 文本引导
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "Tripo/Tripo-Texture",
                "input": {
                    "model_url": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260507/ffaaxt/tripo-text-to-3d-result.glb"
                },
                "parameters": {
                    "texture_quality": "standard",
                    "texture_prompt": {
                        "text": "橘白相间的短毛猫"
                    }
                }
            }'
        - lang: curl
          label: 任务ID + 参考图引导
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "Tripo/Tripo-Texture",
                "input": {
                    "original_model_task_id": "57f62a73-a9f0-4846-9627-xxxxxx"
                },
                "parameters": {
                    "texture_quality": "detailed",
                    "pbr": false,
                    "bake": true,
                    "texture_alignment": "geometry",
                    "texture_prompt": {
                        "image": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260424/liafix/tripo-images-1.png"
                    }
                }
            }'
      description: 为已有3D模型生成贴图。异步提交后，使用返回的task_id查询结果。
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
````
