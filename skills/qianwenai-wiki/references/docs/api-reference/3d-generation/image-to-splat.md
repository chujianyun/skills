> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Tripo-图片生成Gaussian Splat

> 根据单张图片生成3D Gaussian Splat文件（.splat格式）。Gaussian Splatting是一种新型3D表示方式，适用于高质量实时渲染与真实感场景重建，生成的.splat文件可使用主流Gaussian Splat查看器和渲染器加载。

如需实时渲染或真实感场景重建，请使用本接口；如需网格、贴图或可编辑的3D资产，请使用[Tripo-文生/图生3D模型](/api-reference/3d-generation/create-task)。

## 前提条件

1. **开通服务**：前往[千问AI平台控制台](https://www.qianwenai.com/models)，搜索“**Tripo**”，找到Tripo模型卡片，单击**立即开通**，在弹窗内确认开通及授权。
2. **配置 API Key**：[获取与配置 API Key](/api-reference/preparation/api-key)，再[配置API Key到环境变量](/api-reference/preparation/export-api-key-env)。

## 查询任务结果

创建成功后，保存返回的 `task_id`，通过[查询任务结果](/api-reference/3d-generation/image-to-splat/query-result)轮询状态并下载结果。任务 ID 有效期为 **24 小时**，请勿重复创建任务。

## 错误码

如果模型调用失败并返回报错信息，请参见[错误信息](/api-reference/preparation/error-messages)进行解决。

## 其他接口

- [查询任务结果](/api-reference/3d-generation/image-to-splat/query-result)

## OpenAPI

````yaml post /api/v1/services/aigc/video-generation/3d-generation
openapi: 3.0.3
info:
  title: Tripo-图片生成Gaussian Splat
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - bearerAuth: []
paths:
  /api/v1/services/aigc/video-generation/3d-generation:
    post:
      summary: Tripo-图片生成Gaussian Splat
      operationId: tripo_image_to_splat_api_reference_post__api_v1_services_aigc_video_generation_3d_generation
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
                  description: 模型名称。固定值：`Tripo/Tripo-ImageToSplat`。
                  enum:
                    - Tripo/Tripo-ImageToSplat
                input:
                  type: object
                  description: 输入信息。
                  properties:
                    image:
                      type: string
                      description: |-
                        用于生成Gaussian Splat的源图像，需传入可公开访问的图片URL。

                        图像限制：

                        - 格式：PNG、JPEG、WebP。
                        - 文件大小：不超过20MB。
                        - 分辨率：建议不低于256×256像素。主体应清晰可见，背景干净，遮挡尽量少。
                  required:
                    - image
                parameters:
                  type: object
                  description: 生成参数。
                  properties:
                    model_seed:
                      type: integer
                      description: |-
                        随机种子。取值范围：-2147483648\~2147483647。

                        使用相同的种子和相同的输入将生成完全相同的.splat结果。未设置时，每次使用随机种子。
              required:
                - model
                - input
            examples:
              example1:
                summary: 图片生成Gaussian Splat
                value:
                  model: Tripo/Tripo-ImageToSplat
                  input:
                    image: https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260424/cfbxhg/tripo-single.jpg
      x-codeSamples:
        - lang: curl
          label: 图片生成Gaussian Splat
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "Tripo/Tripo-ImageToSplat",
                "input": {
                    "image": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260424/cfbxhg/tripo-single.jpg"
                }
            }'
      description: 异步创建任务。保存返回的task_id，并通过查询接口获取结果。
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
````
