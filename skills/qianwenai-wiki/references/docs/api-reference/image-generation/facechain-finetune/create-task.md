> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 人物形象训练 — 创建任务

> 提交 FaceChain 人物形象训练任务

<Note>
  请先[获取 API Key](/api-reference/preparation/api-key) 并[设置为环境变量](/api-reference/preparation/export-api-key-env)。
</Note>

## OpenAPI

````yaml post /fine-tunes
openapi: 3.1.0
info:
  title: FaceChain 人物形象训练 API
  description: 提交 FaceChain 人物形象训练任务，使用 1-10 张人像图片训练专属人像模型。训练完成后，使用 `finetuned_output` 中的模型名称调用人物写真生成 API 生成写真。
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com/api/v1
    description: 千问AI平台 API 端点
security:
  - BearerAuth: []
paths:
  /fine-tunes:
    post:
      operationId: createFaceChainFinetuneTask
      summary: 提交训练任务
      description: |-
        提交 FaceChain 人物形象训练任务。上传 1-10 张人像图片后，API 立即返回 `job_id`，训练在后台异步执行。通过 `GET /fine-tunes/{job_id}` 轮询训练状态。

        - QPS 限制：2 次/秒
        - 并发任务数限制：每个账号同时只能有 1 个训练任务在运行
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/FaceChainFinetuneRequest"
      responses:
        "200":
          description: 训练任务提交成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/FaceChainFinetuneResponse"
              examples:
                success:
                  summary: 任务已接受（PENDING）
                  value:
                    request_id: b6c9e77d-02a1-4a70-b127-xxxxxx
                    output:
                      job_id: ft-202509020951-f8bf
                      job_name: ft-202509020951-f8bf
                      status: PENDING
                      finetuned_output: facechain-finetune-ft-202509020951-f8bf
                      model: facechain-finetune
                      base_model: facechain-finetune
                      training_file_ids:
                        - https://dashscope.oss-cn-beijing.aliyuncs.com/samples/fine-tune/facechain/sample1.jpg
                      validation_file_ids: []
                      hyper_parameters: {}
                      training_type: sft
                      create_time: 2025-09-02 09:51:02
                      workspace_id: llm-dmt509ikxxxxxx
                      user_identity: 12402258xxxxxx
                      modifier: 124022586xxxxxx
                      creator: 1240225868xxxxxx
                      group: facechain
                      model_name: ft-202509020951-f8bf
                      max_output_cnt: 1
        "400":
          description: 请求参数错误
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DashScopeErrorResponse"
              examples:
                MissingTrainingFiles:
                  summary: 缺少训练文件
                  value:
                    request_id: a4d78a5f-655f-9639-8437-xxxxxx
                    code: InvalidParameter
                    message: Missing training files.
                UnsupportedOperation:
                  summary: 不支持的操作
                  value:
                    request_id: a4d78a5f-655f-9639-8437-xxxxxx
                    code: UnsupportedOperation
                    message: The fine-tune job can not be deleted because it is succeeded,failed or canceled
        "401":
          description: 认证失败，API Key 无效或缺失
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DashScopeErrorResponse"
        "404":
          description: 资源不存在
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DashScopeErrorResponse"
              examples:
                NotFound:
                  summary: 任务不存在
                  value:
                    request_id: a4d78a5f-655f-9639-8437-xxxxxx
                    code: NotFound
                    message: job {job_id} not found.
        "409":
          description: 冲突
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DashScopeErrorResponse"
              examples:
                Conflict:
                  summary: 模型实例已存在
                  value:
                    request_id: a4d78a5f-655f-9639-8437-xxxxxx
                    code: Conflict
                    message: Model instance xxxxx already exists, please specify a suffix
        "429":
          description: 请求频率超限
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DashScopeErrorResponse"
              examples:
                Throttling:
                  summary: 运行中任务数超限
                  value:
                    request_id: a4d78a5f-655f-9639-8437-xxxxxx
                    code: Throttling
                    message: Too many fine-tune job in running, please retry later
        "500":
          description: 服务器内部错误
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DashScopeErrorResponse"
              examples:
                InternalError:
                  summary: 服务器内部错误
                  value:
                    request_id: a4d78a5f-655f-9639-8437-xxxxxx
                    code: InternalError
                    message: Internal server error!
      x-codeSamples:
        - lang: curl
          label: cURL
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/fine-tunes' \
            --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
            --header 'Content-Type: application/json' \
            --data '{
              "model": "facechain-finetune",
              "training_file_ids": [
                "https://dashscope.oss-cn-beijing.aliyuncs.com/samples/fine-tune/facechain/sample1.jpg"
              ]
            }'
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: 千问AI平台 API Key。详见[获取 API Key](/api-reference/preparation/api-key)。
  schemas:
    FaceChainFinetuneRequest:
      type: object
      required:
        - model
        - training_file_ids
      properties:
        model:
          type: string
          description: 模型名称，固定值 `facechain-finetune`。
          enum:
            - facechain-finetune
          example: facechain-finetune
        training_file_ids:
          type: array
          description: |-
            训练图片 URL 或文件 ID 列表。提供 1-10 张人像图片。

            - 支持公开可访问的图片 URL（例如 `https://dashscope.oss-cn-beijing.aliyuncs.com/...`）
            - 或通过文件管理 API 上传后获取的 file_id
            - 建议使用清晰的正脸照片以获得最佳训练效果
          items:
            type: string
          minItems: 1
          maxItems: 10
          example:
            - https://dashscope.oss-cn-beijing.aliyuncs.com/samples/fine-tune/facechain/sample1.jpg
    FaceChainFinetuneResponse:
      type: object
      description: 提交训练任务的响应。
      properties:
        request_id:
          type: string
          description: 请求唯一标识符，用于追踪和排查问题。
          example: b6c9e77d-02a1-4a70-b127-xxxxxx
        output:
          type: object
          description: 训练任务输出信息。
          properties:
            job_id:
              type: string
              description: 训练任务 ID。通过 `GET /fine-tunes/{job_id}` 查询任务状态。
              example: ft-202509020951-f8bf
            job_name:
              type: string
              description: 训练任务名称，与 `job_id` 相同。
              example: ft-202509020951-f8bf
            status:
              type: string
              description: 训练任务当前状态。
              enum:
                - PENDING
                - RUNNING
                - SUCCEEDED
                - FAILED
                - CANCELED
                - UNKNOWN
              example: PENDING
            finetuned_output:
              type: string
              description: 微调后的模型名称。训练成功后，将此值作为 `model` 参数传入人物写真生成 API。
              example: facechain-finetune-ft-202509020951-f8bf
            model:
              type: string
              description: 训练使用的模型。
              example: facechain-finetune
            base_model:
              type: string
              description: 基础模型名称。
              example: facechain-finetune
            training_file_ids:
              type: array
              description: 训练图片 URL 或文件 ID 列表。
              items:
                type: string
            validation_file_ids:
              type: array
              description: 验证文件 ID 列表（FaceChain 训练为空）。
              items:
                type: string
            hyper_parameters:
              type: object
              description: 训练使用的超参数（FaceChain 训练为空）。
            training_type:
              type: string
              description: 训练类型。
              example: sft
            create_time:
              type: string
              description: 任务创建时间，东八区。格式：`YYYY-MM-DD HH:mm:ss`。
              example: 2025-09-02 09:51:02
            workspace_id:
              type: string
              description: 工作空间 ID。
              example: llm-dmt509ikxxxxxx
            user_identity:
              type: string
              description: 用户标识。
              example: 12402258xxxxxx
            modifier:
              type: string
              description: 最后修改者标识。
              example: 124022586xxxxxx
            creator:
              type: string
              description: 创建者标识。
              example: 1240225868xxxxxx
            group:
              type: string
              description: 模型组。
              example: facechain
            model_name:
              type: string
              description: 模型名称标识符。
              example: ft-202509020951-f8bf
            max_output_cnt:
              type: integer
              description: 最大输出模型数量。
              example: 1
    FaceChainFinetuneStatusResponse:
      type: object
      description: 查询训练任务状态的响应。
      properties:
        request_id:
          type: string
          description: 请求唯一标识符，用于追踪和排查问题。
          example: fcfb99e6-7ae5-48b2-acca-xxxxxx
        output:
          type: object
          description: 训练任务输出信息。
          properties:
            job_id:
              type: string
              description: 训练任务 ID。
              example: ft-202509020951-f8bf
            job_name:
              type: string
              description: 训练任务名称。
              example: ft-202509020951-f8bf
            status:
              type: string
              description: 训练任务当前状态。
              enum:
                - PENDING
                - RUNNING
                - SUCCEEDED
                - FAILED
                - CANCELED
                - UNKNOWN
            finetuned_output:
              type: string
              description: 微调后的模型名称。训练成功后，将此值作为 `model` 参数传入人物写真生成 API。
              example: facechain-finetune-ft-202509020951-f8bf
            model:
              type: string
              description: 训练使用的模型。
              example: facechain-finetune
            base_model:
              type: string
              description: 基础模型名称。
              example: facechain-finetune
            training_file_ids:
              type: array
              description: 训练图片 URL 或文件 ID 列表。
              items:
                type: string
            validation_file_ids:
              type: array
              description: 验证文件 ID 列表。
              items:
                type: string
            hyper_parameters:
              type: object
              description: 训练使用的超参数。
            training_type:
              type: string
              description: 训练类型。
              example: sft
            create_time:
              type: string
              description: 任务创建时间，东八区。格式：`YYYY-MM-DD HH:mm:ss`。
              example: 2025-09-02 09:51:02
            workspace_id:
              type: string
              description: 工作空间 ID。
              example: llm-dmt509ikxxxxxxx
            user_identity:
              type: string
              description: 用户标识。
              example: 1240225868xxxxxx
            modifier:
              type: string
              description: 最后修改者标识。
              example: 1240225868xxxxxx
            creator:
              type: string
              description: 创建者标识。
              example: 1240225868xxxxxx
            end_time:
              type: string
              description: 任务结束时间，东八区。格式：`YYYY-MM-DD HH:mm:ss`。仅在 `status` 为 `SUCCEEDED` 或 `FAILED` 时返回。
              example: 2025-09-02 09:56:04
            group:
              type: string
              description: 模型组。
              example: facechain
            usage:
              type: integer
              description: 训练次数（用于计费）。仅在 `status` 为 `SUCCEEDED` 时返回。
              example: 1
            model_name:
              type: string
              description: 模型名称标识符。
              example: ft-202509020951-f8bf
            max_output_cnt:
              type: integer
              description: 最大输出模型数量。
              example: 1
            output_cnt:
              type: integer
              description: 已生成的模型数量。仅在训练完成后返回。
              example: 1
    DashScopeErrorResponse:
      type: object
      description: DashScope API 错误响应。
      properties:
        request_id:
          type: string
          description: 请求唯一标识符。
          example: a4d78a5f-655f-9639-8437-xxxxxx
        code:
          type: string
          description: 错误码。可选值包括：`InvalidParameter`、`UnsupportedOperation`、`NotFound`、`Conflict`、`Throttling`、`InternalError`。
          example: InvalidParameter
        message:
          type: string
          description: 错误详情描述。
          example: Missing training files.
````
