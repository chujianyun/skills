> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Tripo-网格分割

> Tripo网格分割可对3D模型进行语义分割，自动拆分为各个部件。支持基于几何拓扑的v1.0版本（默认）和基于语义标注与几何的v2.0版本。

## 前提条件

1. **开通服务**：前往[千问AI平台控制台](https://www.qianwenai.com/models)，搜索“**Tripo**”，找到Tripo模型卡片，单击**立即开通**，在弹窗内确认开通及授权。
2. **配置 API Key**：[获取与配置 API Key](/api-reference/preparation/api-key)，再[配置API Key到环境变量](/api-reference/preparation/export-api-key-env)。
3. **准备前序任务**：先创建可产出3D模型的任务（如[Tripo-文生/图生3D模型](/api-reference/3d-generation/create-task)），待任务执行成功后，将其`task_id`传入`original_model_task_id`；也可不创建前序任务，通过`model_url`直接传入模型文件的公网URL。

## 查询任务结果

创建成功后，保存返回的 `task_id`，通过[查询任务结果](/api-reference/3d-generation/segmentation/query-result)轮询状态并下载结果。任务 ID 有效期为 **24 小时**，请勿重复创建任务。

## 错误码

如果模型调用失败并返回报错信息，请参见[错误信息](/api-reference/preparation/error-messages)进行解决。

## 其他接口

- [查询任务结果](/api-reference/3d-generation/segmentation/query-result)

## OpenAPI

````yaml post /api/v1/services/aigc/video-generation/3d-generation
openapi: 3.0.3
info:
  title: Tripo-网格分割
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - bearerAuth: []
paths:
  /api/v1/services/aigc/video-generation/3d-generation:
    post:
      summary: Tripo-网格分割
      operationId: tripo_segmentation_api_reference_post__api_v1_services_aigc_video_generation_3d_generation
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
                  description: 模型名称。固定值：`Tripo/Tripo-Segmentation`。
                  enum:
                    - Tripo/Tripo-Segmentation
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

                        - 支持格式：GLB、GLTF、FBX、OBJ、STL。
                        - 文件大小：不超过150MB。
                parameters:
                  type: object
                  description: 分割参数。
                  properties:
                    model_version:
                      type: string
                      description: |-
                        分割算法版本。可选值：

                        - `v1.0-20250506`：默认值，基于几何拓扑进行分割。
                        - `v2.0-20260430`：Beta版本，基于语义标注与几何进行分割。
                      enum:
                        - v1.0-20250506
                        - v2.0-20260430
                      default: v1.0-20250506
                    segmentation_granularity:
                      type: string
                      description: |-
                        分割精度，控制部件拆分的粗细。仅`model_version`为`v2.0-20260430`时生效。可选值：

                        - `simple`：粗粒度，拆分出的部件少而大。
                        - `balanced`：默认值。
                        - `detailed`：细粒度，拆分出的部件多而细。
                      enum:
                        - simple
                        - balanced
                        - detailed
                      default: balanced
                    split_by_connectivity:
                      type: boolean
                      description: 是否按连通域拆分。默认值为`true`。仅`model_version`为`v2.0-20260430`时生效。
                      default: true
                    ref_image:
                      type: string
                      description: |-
                        用于辅助语义分析的参考图的公网URL。仅`model_version`为`v2.0-20260430`时支持，`model_version`为`v1.0-20250506`时传入将返回400错误。

                        参考图为与3D模型对应的颜色编码分割图，每种颜色代表一个部件。图片不超过20MB，建议使用PNG格式。

                        传入此参数后，`segmentation_granularity`和`split_by_connectivity`不生效。

                        > 左：3D 模型 (.glb) | 右：作为 `ref_image` 传入的分割 mask
              required:
                - model
                - input
            examples:
              example1:
                summary: v1.0
                value:
                  model: Tripo/Tripo-Segmentation
                  input:
                    original_model_task_id: ca51d54a-ffba-4ecc-8e42-xxxxxx
                  parameters:
                    model_version: v1.0-20250506
              example2:
                summary: v2.0（指定分割精度）
                value:
                  model: Tripo/Tripo-Segmentation
                  input:
                    model_url: https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260507/ffaaxt/tripo-text-to-3d-result.glb
                  parameters:
                    model_version: v2.0-20260430
                    segmentation_granularity: detailed
      x-codeSamples:
        - lang: curl
          label: v1.0
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "Tripo/Tripo-Segmentation",
                "input": {
                    "original_model_task_id": "ca51d54a-ffba-4ecc-8e42-xxxxxx"
                },
                "parameters": {
                    "model_version": "v1.0-20250506"
                }
            }'
        - lang: curl
          label: v2.0（指定分割精度）
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "Tripo/Tripo-Segmentation",
                "input": {
                    "model_url": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260507/ffaaxt/tripo-text-to-3d-result.glb"
                },
                "parameters": {
                    "model_version": "v2.0-20260430",
                    "segmentation_granularity": "detailed"
                }
            }'
      description: 异步创建任务。保存返回的task_id，并通过查询接口获取结果。
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
````
