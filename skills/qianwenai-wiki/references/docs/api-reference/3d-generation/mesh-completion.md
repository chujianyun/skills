> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Tripo-网格补全

> Tripo网格补全可补全网格分割后的部件并修复缺失区域，支持AI补全和快速封口两种方式。

## 前提条件

1. **开通服务**：前往[千问AI平台控制台](https://www.qianwenai.com/models)，搜索“**Tripo**”，找到Tripo模型卡片，单击**立即开通**，在弹窗内确认开通及授权。
2. **配置 API Key**：[获取与配置 API Key](/api-reference/preparation/api-key)，再[配置API Key到环境变量](/api-reference/preparation/export-api-key-env)。
3. **准备前序任务**：先通过[Tripo-网格分割](/api-reference/3d-generation/segmentation)创建任务，待任务执行成功后，将其`task_id`传入`original_model_task_id`。

## 查询任务结果

创建成功后，保存返回的 `task_id`，通过[查询任务结果](/api-reference/3d-generation/mesh-completion/query-result)轮询状态并下载结果。任务 ID 有效期为 **24 小时**，请勿重复创建任务。

## 错误码

如果模型调用失败并返回报错信息，请参见[错误信息](/api-reference/preparation/error-messages)进行解决。

## 其他接口

- [查询任务结果](/api-reference/3d-generation/mesh-completion/query-result)

## OpenAPI

````yaml post /api/v1/services/aigc/video-generation/3d-generation
openapi: 3.0.3
info:
  title: Tripo-网格补全
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - bearerAuth: []
paths:
  /api/v1/services/aigc/video-generation/3d-generation:
    post:
      summary: Tripo-网格补全
      operationId: tripo_mesh_completion_api_reference_post__api_v1_services_aigc_video_generation_3d_generation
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
                  description: 模型名称。固定值：`Tripo/Tripo-MeshCompletion`。
                  enum:
                    - Tripo/Tripo-MeshCompletion
                input:
                  type: object
                  description: 输入信息。
                  properties:
                    original_model_task_id:
                      type: string
                      description: |-
                        前序任务ID。仅支持[Tripo-网格分割](/api-reference/3d-generation/segmentation)任务，传入该任务创建时返回的`task_id`，系统会对该任务输出的分割部件进行补全。也可传入[Tripo-智能分割](/api-reference/3d-generation/smart-segmentation)结果中的`seg_task_id`。

                        - 前序任务必须已执行成功。
                        - 发起本次调用的账号须与前序任务的账号一致，引用其他账号创建的任务将返回400错误。
                  required:
                    - original_model_task_id
                parameters:
                  type: object
                  description: 补全参数。`face_limit`参数不支持网格补全，传入会被忽略。
                  properties:
                    model_version:
                      type: string
                      description: |-
                        补全算法版本。可选值：

                        - `v1.0-20250506`：默认值，当前唯一版本。传入其他值返回400错误。
                      enum:
                        - v1.0-20250506
                      default: v1.0-20250506
                    completion_mode:
                      type: string
                      description: |-
                        补全方式，按不同积分计费。可选值：

                        - `ai_completion`：默认值，AI扩散补全。生成真实几何以填充缺失区域。
                        - `quick_cap`：快速封口。快速封闭开放边界，不使用AI生成。
                      enum:
                        - ai_completion
                        - quick_cap
                      default: ai_completion
                    part_names:
                      type: array
                      items:
                        type: string
                      description: |-
                        需要补全的部件名称列表。

                        - 部件名取自前序网格分割任务结果模型（GLB）中的部件节点名，形如`tripo_part_0`、`tripo_part_1`；任务结果字段不单独返回部件名，且编号可能不连续，请读取 GLB 的节点名获取。
                        - 仅当前序任务为[Tripo-网格分割](/api-reference/3d-generation/segmentation)任务（或[Tripo-智能分割](/api-reference/3d-generation/smart-segmentation)返回的`seg_task_id`）时有效。
                        - 不传则处理全部部件。
                        - 传入不存在的名称不报错、照常计费。
              required:
                - model
                - input
            examples:
              example1:
                summary: AI补全
                value:
                  model: Tripo/Tripo-MeshCompletion
                  input:
                    original_model_task_id: ca51d54a-ffba-4ecc-8e42-xxxxxx
                  parameters:
                    completion_mode: ai_completion
              example2:
                summary: 快速封口（指定部件）
                value:
                  model: Tripo/Tripo-MeshCompletion
                  input:
                    original_model_task_id: ca51d54a-ffba-4ecc-8e42-xxxxxx
                  parameters:
                    completion_mode: quick_cap
                    part_names:
                      - tripo_part_0
                      - tripo_part_1
      x-codeSamples:
        - lang: curl
          label: AI补全
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "Tripo/Tripo-MeshCompletion",
                "input": {
                    "original_model_task_id": "ca51d54a-ffba-4ecc-8e42-xxxxxx"
                },
                "parameters": {
                    "completion_mode": "ai_completion"
                }
            }'
        - lang: curl
          label: 快速封口（指定部件）
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
                -H 'X-DashScope-Async: enable' \
                -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
                -H 'Content-Type: application/json' \
                -d '{
                "model": "Tripo/Tripo-MeshCompletion",
                "input": {
                    "original_model_task_id": "ca51d54a-ffba-4ecc-8e42-xxxxxx"
                },
                "parameters": {
                    "completion_mode": "quick_cap",
                    "part_names": ["tripo_part_0", "tripo_part_1"]
                }
            }'
      description: 异步创建任务。保存返回的task_id，并通过查询接口获取结果。
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
````
