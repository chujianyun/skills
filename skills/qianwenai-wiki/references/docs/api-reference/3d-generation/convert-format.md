> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Tripo-格式转换

> Tripo格式转换可将3D模型转换为GLTF、USDZ、FBX、OBJ、STL、3MF等格式，并支持网格处理、贴图烘焙和导出设置。

## 前提条件

1. **开通服务**：前往[千问AI平台控制台](https://www.qianwenai.com/models)，搜索“**Tripo**”，找到Tripo模型卡片，单击**立即开通**，在弹窗内确认开通及授权。
2. **配置 API Key**：[获取与配置 API Key](/api-reference/preparation/api-key)，再[配置API Key到环境变量](/api-reference/preparation/export-api-key-env)。
3. **准备前序任务**：先创建可产出3D模型的任务（如[Tripo-文生/图生3D模型](/api-reference/3d-generation/create-task)），待任务执行成功后，将其`task_id`传入`original_model_task_id`。

## 查询任务结果

创建成功后，保存返回的 `task_id`，通过[查询任务结果](/api-reference/3d-generation/convert-format/query-result)轮询状态并下载结果。任务 ID 有效期为 **24 小时**，请勿重复创建任务。

## 计费与参数说明

- **计费档位**：格式转换分为基础转换和高级转换两档计费，高级转换消耗更多积分。满足以下任一条件即按高级转换计费，均不满足时按基础转换计费。实际消耗的积分见查询结果中的`usage.convert_level`。
  - `quad`为`true`
  - `face_limit`为非`null`的值
  - `flatten_bottom`为`true`
  - `flatten_bottom_threshold`不为`0.01`
  - `texture_size`不为`4096`
  - `texture_format`不为`JPEG`
  - `pivot_to_center_bottom`为`true`
  - `scale_factor`不为`1.0`
- **不支持的参数**：`smart_low_poly`（智能低模）是[Tripo-文生/图生3D模型](/api-reference/3d-generation/create-task)接口的参数，格式转换接口不支持。如果请求中带了该参数（例如沿用生成任务的参数），会被忽略，不报错也不计费。
- **未列出的参数**：除`smart_low_poly`外，传入本文未列出的参数将返回400错误（`InvalidParameter`）。

## 错误码

如果模型调用失败并返回报错信息，请参见[错误信息](/api-reference/preparation/error-messages)进行解决。

## 其他接口

- [查询任务结果](/api-reference/3d-generation/convert-format/query-result)

## OpenAPI

````yaml post /api/v1/services/aigc/video-generation/3d-generation
openapi: 3.0.3
info:
  title: Tripo-格式转换
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - bearerAuth: []
paths:
  /api/v1/services/aigc/video-generation/3d-generation:
    post:
      summary: Tripo-格式转换
      operationId: tripo_convert_format_api_reference_post__api_v1_services_aigc_video_generation_3d_generation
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
                  description: 模型名称。固定值：`Tripo/Tripo-ConvertFormat`。
                  enum:
                    - Tripo/Tripo-ConvertFormat
                input:
                  type: object
                  description: 输入信息。
                  properties:
                    original_model_task_id:
                      type: string
                      description: |-
                        前序任务ID。传入前序任务创建时返回的`task_id`，系统会自动使用该任务输出的3D模型。

                        前序任务可为任意产出3D模型文件（如GLB）的任务，例如[Tripo-文生/图生3D模型](/api-reference/3d-generation/create-task)。需满足以下条件：

                        - 前序任务必须已执行成功。
                        - 发起本次调用的账号须与前序任务的账号一致，引用其他账号创建的任务将返回400错误。
                        - 使用`part_names`时，须传入[Tripo-网格分割](/api-reference/3d-generation/segmentation)任务的`task_id`。

                        模型限制：

                        - 支持格式：GLB、GLTF、FBX、OBJ、STL。
                        - 文件大小：不超过150MB。
                    format:
                      type: string
                      description: |-
                        目标导出格式。可选值：

                        - `GLTF`：适用于Web查看器、WebGL引擎（如Three.js、Babylon.js）。
                        - `USDZ`：适用于Apple AR Quick Look、RealityKit。
                        - `FBX`：适用于Unreal、Unity及Maya、Blender等DCC工具。
                        - `OBJ`：传统交换格式，不支持动画。
                        - `STL`：适用于3D打印，仅包含几何体。
                        - `3MF`：适用于3D打印。

                        兼容写法：`format`也可传入`glb`，效果与传入`GLTF`相同。
                      enum:
                        - GLTF
                        - USDZ
                        - FBX
                        - OBJ
                        - STL
                        - 3MF
                  required:
                    - original_model_task_id
                    - format
                parameters:
                  type: object
                  description: 格式转换参数。
                  properties:
                    quad:
                      type: boolean
                      description: |-
                        是否输出四边面网格（而非三角面）。默认值为`false`。

                        开启后，输出格式强制为FBX；未设置`face_limit`时，默认面数为10,000。

                        设置为`true`时按高级转换计费。
                      default: false
                    force_symmetry:
                      type: boolean
                      description: 是否强制模型对称。默认值为`false`。仅当`quad`为`true`时生效。
                      default: false
                    face_limit:
                      type: integer
                      description: |-
                        输出模型的最大面数。建议不低于100。

                        默认值为`null`，即不限制面数，保持原模型面数；开启`quad`时默认面数为10,000。

                        传入非`null`的值时按高级转换计费。
                    flatten_bottom:
                      type: boolean
                      description: 是否将模型底部压平。默认值为`false`。设置为`true`时按高级转换计费。
                      default: false
                    flatten_bottom_threshold:
                      type: number
                      description: 底部压平的深度阈值。默认值为`0.01`。仅当`flatten_bottom`为`true`时生效。取值不为`0.01`时按高级转换计费。
                      default: 0.01
                    texture_size:
                      type: integer
                      description: |-
                        漫反射贴图的尺寸，单位为像素。建议取值512\~8192，不要求为2的幂。

                        默认值为`4096`。取值不为`4096`时按高级转换计费。
                      default: 4096
                    texture_format:
                      type: string
                      description: |-
                        贴图格式。取值不为`JPEG`时按高级转换计费。可选值：

                        - `JPEG`：默认值，文件体积最小。
                        - `PNG`：无损格式，支持透明度。
                        - `WEBP`：现代Web格式。
                        - `BMP`、`DPX`、`HDR`、`OPEN_EXR`、`TARGA`、`TIFF`：适用于专业用途。
                      enum:
                        - JPEG
                        - PNG
                        - WEBP
                        - BMP
                      default: JPEG
                    pivot_to_center_bottom:
                      type: boolean
                      description: 是否将模型轴心点移至底部中心。默认值为`false`。设置为`true`时按高级转换计费。
                      default: false
                    scale_factor:
                      type: number
                      description: |-
                        导出模型的缩放系数。取值须大于0。

                        默认值为`1.0`。传入0或负数不会报错，但无法保证转换结果。取值不为`1.0`时按高级转换计费。
                      default: 1
                    bake:
                      type: boolean
                      description: 是否将高级材质烘焙为基础贴图。默认值为`true`。
                      default: true
                    pack_uv:
                      type: boolean
                      description: 是否将所有UV合并到统一布局。默认值为`false`。
                      default: false
                    with_animation:
                      type: boolean
                      description: 是否包含骨骼和动画数据。默认值为`true`。
                      default: true
                    animate_in_place:
                      type: boolean
                      description: 是否导出原地动画（无根骨骼位移）。默认值为`false`。
                      default: false
                    part_names:
                      type: array
                      items:
                        type: string
                      description: |-
                        要导出的部件名称列表。

                        - 部件名取自前序网格分割任务结果模型（GLB）中的部件节点名，形如`tripo_part_0`、`tripo_part_1`；任务结果字段不单独返回部件名，且编号可能不连续，请读取 GLB 的节点名获取。
                        - 仅当前序任务为[Tripo-网格分割](/api-reference/3d-generation/segmentation)任务（或[Tripo-智能分割](/api-reference/3d-generation/smart-segmentation)返回的`seg_task_id`）时有效。
                        - 不传则处理全部部件。
                        - 传入不存在的名称不报错、照常计费。
                    export_vertex_colors:
                      type: boolean
                      description: 是否导出顶点色。默认值为`false`。仅对`OBJ`和`GLTF`格式生效。
                      default: false
                    export_orientation:
                      type: string
                      description: |-
                        导出模型的朝向（前向轴）。可选值：

                        - `+x`：默认值，X轴正方向朝前。
                        - `-x`：X轴负方向朝前。
                        - `+y`：Y轴正方向朝前。
                        - `-y`：Y轴负方向朝前。
                      enum:
                        - +x
                        - -x
                        - +y
                        - -y
                      default: +x
                    fbx_preset:
                      type: string
                      description: |-
                        FBX格式的兼容预设。可选值：

                        - `blender`：默认值，针对Blender导入优化。
                        - `3dsmax`：针对3ds Max导入优化。
                        - `mixamo`：兼容Mixamo绑骨。
                        - `bake_scale`：导出FBX时将缩放变换烘焙进几何体，而不保留在节点transform上。
                      enum:
                        - blender
                        - 3dsmax
                        - mixamo
                        - bake_scale
                      default: blender
              required:
                - model
                - input
            examples:
              example1:
                summary: 基础转换
                value:
                  model: Tripo/Tripo-ConvertFormat
                  input:
                    original_model_task_id: ca51d54a-ffba-4ecc-8e42-xxxxxx
                    format: GLTF
              example2:
                summary: 高级转换（四边面）
                value:
                  model: Tripo/Tripo-ConvertFormat
                  input:
                    original_model_task_id: ca51d54a-ffba-4ecc-8e42-xxxxxx
                    format: FBX
                  parameters:
                    quad: true
                    face_limit: 5000
                    fbx_preset: blender
      x-codeSamples:
        - lang: curl
          label: 基础转换
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "Tripo/Tripo-ConvertFormat",
                "input": {
                    "original_model_task_id": "ca51d54a-ffba-4ecc-8e42-xxxxxx",
                    "format": "GLTF"
                }
            }'
        - lang: curl
          label: 高级转换（四边面）
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "Tripo/Tripo-ConvertFormat",
                "input": {
                    "original_model_task_id": "ca51d54a-ffba-4ecc-8e42-xxxxxx",
                    "format": "FBX"
                },
                "parameters": {
                    "quad": true,
                    "face_limit": 5000,
                    "fbx_preset": "blender"
                }
            }'
      description: 异步创建任务。保存返回的task_id，并通过查询接口获取结果。
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
````
