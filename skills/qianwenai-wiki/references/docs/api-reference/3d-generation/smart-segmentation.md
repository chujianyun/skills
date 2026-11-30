> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Tripo-智能分割

> Tripo智能分割提供端到端的分割流程，支持以图像或GLB格式的3D模型为输入，输出分割后的3D模型。与仅对已有模型进行分割的网格分割不同，智能分割包含自动建模。

## 前提条件

1. **开通服务**：前往[千问AI平台控制台](https://www.qianwenai.com/models)，搜索“**Tripo**”，找到Tripo模型卡片，单击**立即开通**，在弹窗内确认开通及授权。
2. **配置 API Key**：[获取与配置 API Key](/api-reference/preparation/api-key)，再[配置API Key到环境变量](/api-reference/preparation/export-api-key-env)。

## 查询任务结果

创建成功后，保存返回的 `task_id`，通过[查询任务结果](/api-reference/3d-generation/smart-segmentation/query-result)轮询状态并下载结果。任务 ID 有效期为 **24 小时**，请勿重复创建任务。

## 错误码

如果模型调用失败并返回报错信息，请参见[错误信息](/api-reference/preparation/error-messages)进行解决。

## 其他接口

- [查询任务结果](/api-reference/3d-generation/smart-segmentation/query-result)

## OpenAPI

````yaml post /api/v1/services/aigc/video-generation/3d-generation
openapi: 3.0.3
info:
  title: Tripo-智能分割
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - bearerAuth: []
paths:
  /api/v1/services/aigc/video-generation/3d-generation:
    post:
      summary: Tripo-智能分割
      operationId: tripo_smart_segmentation_api_reference_post__api_v1_services_aigc_video_generation_3d_generation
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
                  description: 模型名称。固定值：`Tripo/Tripo-SmartSegmentation`。
                  enum:
                    - Tripo/Tripo-SmartSegmentation
                input:
                  type: object
                  description: 输入信息。`seg_type`为`image`时，必须传入`image`；为`model`时，必须传入`model_url`和`parameters.transform`。
                  properties:
                    seg_type:
                      type: string
                      description: |-
                        输入类型。可选值：

                        - `image`：以图像为输入，需同时传入`image`。支持PNG、JPEG、WebP格式。
                        - `model`：以3D模型为输入，需同时传入`model_url`和`parameters.transform`。仅支持GLB格式。
                      enum:
                        - image
                        - model
                    image:
                      type: string
                      description: 输入图像的公网URL，支持PNG、JPEG、WebP格式，图片不超过20MB，不限制分辨率。**仅在`seg_type`为`image`时必填。**
                    model_url:
                      type: string
                      description: 模型文件的公网URL，仅支持GLB格式，非GLB文件返回400错误。文件不超过150MB。**仅在`seg_type`为`model`时必填。**
                  required:
                    - seg_type
                parameters:
                  type: object
                  description: 分割参数。
                  properties:
                    granularity:
                      type: string
                      description: |-
                        分割粒度。可选值：

                        - `coarse`：粗粒度，输出2\~3个大类，如人物、衣物。
                        - `medium`：默认值，输出4\~8个物体或部件，如人物、上衣、裤子、鞋、包。
                        - `fine`：细粒度，输出9\~52个细部件，如脸、头发、左臂、右臂。
                      enum:
                        - coarse
                        - medium
                        - fine
                      default: medium
                    hint:
                      type: string
                      description: 提示词，用于辅助识别需要分割的部件。不限制长度和语言，建议简短明确，例如“把杯身和杯盖分开”。
                    transform:
                      type: array
                      items:
                        type: number
                      description: |-
                        4×4列主序变换矩阵，必须由16个浮点数组成，元素不限取值范围。**仅在`seg_type`为`model`时必填。**

                        不传或元素个数不是16时返回400错误。`seg_type`为`image`时忽略该参数。

                        单位矩阵示例：`[1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]`。
                      minItems: 16
                      maxItems: 16
              required:
                - model
                - input
            examples:
              example1:
                summary: 以图像为输入
                value:
                  model: Tripo/Tripo-SmartSegmentation
                  input:
                    seg_type: image
                    image: https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260424/liafix/tripo-images-1.png
                  parameters:
                    hint: wheel
              example2:
                summary: 以模型为输入
                value:
                  model: Tripo/Tripo-SmartSegmentation
                  input:
                    seg_type: model
                    model_url: https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260507/ffaaxt/tripo-text-to-3d-result.glb
                  parameters:
                    transform:
                      - 1
                      - 0
                      - 0
                      - 0
                      - 0
                      - 1
                      - 0
                      - 0
                      - 0
                      - 0
                      - 1
                      - 0
                      - 0
                      - 0
                      - 0
                      - 1
      x-codeSamples:
        - lang: curl
          label: 以图像为输入
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "Tripo/Tripo-SmartSegmentation",
                "input": {
                    "seg_type": "image",
                    "image": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260424/liafix/tripo-images-1.png"
                },
                "parameters": {
                    "hint": "wheel"
                }
            }'
        - lang: curl
          label: 以模型为输入
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "Tripo/Tripo-SmartSegmentation",
                "input": {
                    "seg_type": "model",
                    "model_url": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260507/ffaaxt/tripo-text-to-3d-result.glb"
                },
                "parameters": {
                    "transform": [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]
                }
            }'
      description: 异步创建任务。保存返回的task_id，并通过查询接口获取结果。
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
````
