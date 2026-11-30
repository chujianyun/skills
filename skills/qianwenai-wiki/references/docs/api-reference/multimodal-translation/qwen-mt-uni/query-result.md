> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 查询任务结果

> 查询 qwen-mt-uni 全模态翻译任务状态和结果

## OpenAPI

````yaml get /tasks/{task_id}
openapi: 3.0.0
info:
  title: 千问-全模态翻译 API 参考
  description: |-
    Qwen-MT-Uni 是一款面向图片、文本、音频及各类文档的全模态翻译模型，通过统一的格式识别、智能路由、内容抽取、跨模态翻译与原格式重构链路，实现多类型输入的一体化高保真翻译。

    同一接口支持**同步**与**异步**两种调用模式，请求体参数完全一致，由请求头 `X-DashScope-Async` 控制返回形式。同步调用请求后等待并直接返回翻译结果，适合文本、图片、小文件等耗时较短的场景。

    异步调用流程分两步：
    1. **创建任务获取任务 ID**：发送 POST 请求创建任务，返回 task_id。
    2. **根据任务 ID 查询结果**：使用 task_id 轮询任务状态，直到任务完成并获得译后文件 URL 或译文文本。
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com/api/v1
    description: DashScope API
security:
  - BearerAuth: []
paths:
  /tasks/{task_id}:
    get:
      operationId: getUniTranslationTaskStatus
      summary: 根据任务 ID 查询结果
      description: |-
        查询全模态翻译任务的状态和结果。

        注意事项：
        - `task_id` 有效期为 **24 小时**，若 ID 不存在或已过期，任务状态将返回 `UNKNOWN`。
        - 任务成功后返回的 `TranslatedFileUrl` 有效期为 **24 小时**，请及时下载并保存文件。
        - 此查询接口的默认 RPS 为 1。如需更高频次的查询或事件通知，请配置异步任务回调。
        - `task_status` 为 `PENDING` / `RUNNING` 时，`TranslatedFileUrl`、`TranslatedTexts`、`usage`、`end_time` 均为空，调用方需继续轮询。
        - 业务失败时 `task_status` 仍为 `SUCCEEDED`，需通过 `output.Success = false` 判断。
      parameters:
        - name: task_id
          in: path
          required: true
          description: 任务标识。由创建接口返回的 task_id。
          schema:
            type: string
      responses:
        "200":
          description: 成功获取任务状态和结果。
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/UniTaskStatusResponse"
              examples:
                PENDING:
                  summary: 任务排队中
                  value:
                    request_id: 6e8d1dd6-9e02-9793-ad25-6e7fda5eeea0
                    output:
                      task_id: df8fc25e-b9ee-4e96-9aa2-24d69681299e
                      task_status: PENDING
                RUNNING:
                  summary: 任务处理中
                  value:
                    request_id: 6e8d1dd6-9e02-9793-ad25-6e7fda5eeea0
                    output:
                      task_id: df8fc25e-b9ee-4e96-9aa2-24d69681299e
                      task_status: RUNNING
                SUCCEEDED:
                  summary: 任务执行成功
                  value:
                    request_id: 47bb236e-4ecc-90a7-ac39-9ab3435d2cc8
                    output:
                      task_id: 9a7ccda6-4604-4541-a2f3-f9d412c0779b
                      task_status: SUCCEEDED
                      submit_time: 2026-09-15 13:35:06.883
                      scheduled_time: 2026-09-15 13:35:06.931
                      end_time: 2026-09-15 13:35:10.149
                      Message: Success
                      RequestId: 9a7ccda6-4604-4541-a2f3-f9d412c0779b
                      Data:
                        FileType: image
                        TranslatedFileUrl: http://dashscope-a717.oss-cn-beijing.aliyuncs.com/xxx.jpg?Expires=xxx
                      Code: 200
                      Success: true
                    usage:
                      input_tokens_details:
                        document_tokens: 0
                        audio_tokens: 0
                        character_tokens: 0
                        image_tokens: 1887
                      total_tokens: 3774
                      output_tokens: 1887
                      input_tokens: 1887
                      output_tokens_details:
                        document_tokens: 0
                        audio_tokens: 0
                        character_tokens: 0
                        image_tokens: 1887
                FAILED:
                  summary: 业务失败（task_status 仍为 SUCCEEDED，需结合 Success 判断）
                  value:
                    request_id: <查询请求id>
                    output:
                      task_id: <task-id>
                      task_status: SUCCEEDED
                      submit_time: 2026-09-14 11:09:36.876
                      scheduled_time: 2026-09-14 11:09:36.926
                      end_time: 2026-09-14 11:09:37.050
                      Success: false
                      Code: 400
                      Message: "InvalidParameter: missing required field: input.target_lang"
                      RequestId: <task_id>
                    usage: {}
        "400":
          description: 请求参数无效。
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DashScopeErrorResponse"
      x-codeSamples:
        - lang: curl
          label: cURL - 查询任务结果
          source: |-
            # 将 86ecf553-d340-4e21-xxxxxxxxx 替换为真实的 task_id
            curl -X GET https://maas.qianwenaiapi.com/api/v1/tasks/86ecf553-d340-4e21-xxxxxxxxx \
              --header "Authorization: Bearer $DASHSCOPE_API_KEY"
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: 千问AI平台 API Key。详见[获取 API Key](/api-reference/preparation/api-key)。
  schemas:
    UniTranslationRequest:
      type: object
      description: 全模态翻译请求体。使用 qwen-mt-uni 模型进行图片、文本、音频及各类文档的翻译。
      required:
        - model
        - input
      properties:
        model:
          type: string
          enum:
            - qwen-mt-uni
          description: 模型名称，必须设置为 `qwen-mt-uni`。
        input:
          type: object
          description: 输入参数对象。`fileUrl` 与 `source_texts` 必须且只能提供一个。
          required:
            - target_lang
          properties:
            fileUrl:
              type: string
              description: |-
                可访问的 HTTP(S) URL，服务端自动判断模态类型（文档 / 图片 / 音频）。与 `source_texts` **必须且只能提供一个**。

                - **支持格式**：PDF、DOCX、PPTX、XLSX、TXT、HTML、Markdown、JPG、PNG、MP3、WAV。
                - **大小限制**：单文件不超过 100 MB，文档不超过 200 页，音频时长需在 3 秒～60 分钟之间。
                - URL 地址中不能包含中文字符。
            source_texts:
              type: string
              description: 一条非空字符串或非空字符串数组（`string | array<string>`）。批量翻译保持输入顺序，响应保持标量/数组形状。与 `fileUrl` **必须且只能提供一个**。
            source_lang:
              type: string
              description: 源语言代码，例如 `zh`。不填则自动识别。
            target_lang:
              type: string
              description: 目标语言代码或项目支持的语言名称，例如 `ko`。详见[支持的语种](/api-reference/multimodal-translation/qwen-mt-uni/translate#支持的语种)。
            ext:
              type: object
              description: 可选扩展参数。
              properties:
                domainHint:
                  type: string
                  description: |-
                    英文领域提示，最多 200 个英文单词。为使译文风格更贴合特定领域，可以使用英文描述使用场景、译文风格等需求。

                    领域提示语句当前**只支持英文**。

                    示例：`These sentences are from seller-buyer conversations on a B2C ecommerce platform. Translate them into clear, engaging customer service language.`
                format_hint:
                  type: string
                  description: 格式提示。当 `fileUrl` 没有可识别后缀时，用它显式指定格式，如 `pdf`、`image`。
                sensitives:
                  type: array
                  description: |-
                    敏感词列表，**区分大小写**，最多 50 个非空字符串。提取文本与某项完全相同时保留原文且不发送给模型。

                    示例：`["全场9折", "七天无理由退换"]`
                  items:
                    type: string
                  maxItems: 50
                glossary:
                  type: array
                  description: |-
                    术语表，最多 100 组 `{"src": "源文本", "tgt": "目标文本"}`。当前作为 Prompt 术语表接入，支持保持原文、指定翻译和空目标词。

                    示例：`[{"src": "应用程序接口", "tgt": "API"}, {"src": "机器学习", "tgt": "ML"}]`
                  items:
                    type: object
                    required:
                      - src
                      - tgt
                    properties:
                      src:
                        type: string
                        description: 术语的源文本。
                      tgt:
                        type: string
                        description: 术语的目标文本。
                  maxItems: 100
                config:
                  type: object
                  description: 额外配置选项。
                  properties:
                    imageSegment:
                      type: boolean
                      default: false
                      description: |-
                        **仅图像格式生效**。是否开启图像主体分割。开启后，将跳过对图像中主体（如人物、商品、Logo）上文字的翻译。

                        - `false`：（默认值）翻译图像中的所有文字
                        - `true`：不翻译图像主体的文字
    SyncTranslationResponse:
      type: object
      description: 同步调用成功时的响应。顶层有 `output` 表示成功（结果在 `output.Data`，用量在 `usage`）。
      properties:
        request_id:
          type: string
          description: 顶层请求 ID，成功和失败均返回。
        output:
          type: object
          description: 业务结果容器；成功时返回。
          properties:
            Success:
              type: boolean
              description: 是否成功，成功为 `true`。
            Code:
              type: integer
              description: 业务结果码，成功为 `200`。
            Message:
              type: string
              description: 结果说明，成功固定为 `Success`。
            RequestId:
              type: string
              description: 本次调用的唯一 ID，便于问题排查。
            Data:
              type: object
              description: 翻译结果。
              properties:
                FileType:
                  type: string
                  enum:
                    - strings
                    - document
                    - image
                    - audio
                  description: 结果类型：`strings`（文本）/ `document`（文档）/ `image`（图片）/ `audio`（音频）。
                TranslatedTexts:
                  type: string
                  description: 文本翻译结果。**仅传 `source_texts` 时返回**，形状与入参一致（`string | array<string>`）。
                TranslatedFileUrl:
                  type: string
                  description: 译后文件的下载地址（带签名，有有效期）。**仅传 `fileUrl` 时返回**。
        usage:
          type: object
          description: Token 用量统计（在 output 之外的顶层），按 `input_tokens` 计费。
          properties:
            input_tokens:
              type: integer
              description: 输入 Token 总量。
            output_tokens:
              type: integer
              description: 输出 Token 总量。
            total_tokens:
              type: integer
              description: 输入与输出 Token 总量。
            input_tokens_details:
              type: object
              description: 按内容类型划分的输入 Token 用量明细。
              properties:
                document_tokens:
                  type: integer
                  description: 文档类输入 Token 数。
                audio_tokens:
                  type: integer
                  description: 音频类输入 Token 数。
                character_tokens:
                  type: integer
                  description: 字符类输入 Token 数。
                image_tokens:
                  type: integer
                  description: 图像类输入 Token 数。
            output_tokens_details:
              type: object
              description: 按内容类型划分的输出 Token 用量明细，字段同 `input_tokens_details`。
              properties:
                document_tokens:
                  type: integer
                  description: 文档类输出 Token 数。
                audio_tokens:
                  type: integer
                  description: 音频类输出 Token 数。
                character_tokens:
                  type: integer
                  description: 字符类输出 Token 数。
                image_tokens:
                  type: integer
                  description: 图像类输出 Token 数。
    AsyncTaskSubmitResponse:
      type: object
      description: 异步任务成功创建时的响应。
      properties:
        request_id:
          type: string
          description: 请求唯一标识。可用于请求明细溯源和问题排查。
        output:
          type: object
          description: 任务输出信息。
          properties:
            task_id:
              type: string
              description: 任务 ID。查询有效期 24 小时。
            task_status:
              type: string
              enum:
                - PENDING
              description: 任务状态。新创建的任务始终返回 `PENDING`。
    UniTaskStatusResponse:
      type: object
      description: 查询全模态翻译任务状态和结果时的响应。
      properties:
        request_id:
          type: string
          description: 本次查询请求的唯一标识；三种状态均返回。
        output:
          type: object
          description: 异步任务状态及执行结果。
          properties:
            task_id:
              type: string
              description: 异步任务的唯一标识；三种状态均返回。
            task_status:
              type: string
              enum:
                - PENDING
                - RUNNING
                - SUCCEEDED
                - FAILED
                - UNKNOWN
              description: |-
                异步任务状态。
                - PENDING：任务排队中
                - RUNNING：任务处理中
                - SUCCEEDED：任务执行完成，需结合 `output.Success` 判断业务是否成功
                - FAILED：任务执行失败
                - UNKNOWN：任务不存在或状态未知
            submit_time:
              type: string
              description: 任务提交时间，格式为 `yyyy-MM-dd HH:mm:ss.SSS`。
            scheduled_time:
              type: string
              description: 任务开始调度时间，格式为 `yyyy-MM-dd HH:mm:ss.SSS`。
            end_time:
              type: string
              description: 任务结束时间，格式为 `yyyy-MM-dd HH:mm:ss.SSS`。
            Success:
              type: boolean
              description: 业务执行是否成功。`true`：成功；`false`：失败。待处理示例不返回。
            Code:
              type: integer
              description: 业务结果码。`200` 表示成功，`400` 表示请求参数错误。待处理示例不返回。
            Message:
              type: string
              description: 业务执行结果说明。成功示例为 `Success`；失败时返回错误详情。
            RequestId:
              type: string
              description: 业务执行请求标识。成功和失败示例均返回。
            Data:
              type: object
              description: 翻译结果数据；**仅业务成功时返回**。
              properties:
                FileType:
                  type: string
                  enum:
                    - strings
                    - document
                    - image
                    - audio
                  description: 结果类型：`strings`（文本）/ `document`（文档）/ `image`（图片）/ `audio`（音频）。
                TranslatedTexts:
                  type: string
                  description: 文本翻译结果。**仅传 `source_texts` 时返回**，形状与入参一致（`string | array<string>`）。
                TranslatedFileUrl:
                  type: string
                  description: 译后文件的下载地址（带签名及有效期参数）。**仅传 `fileUrl` 时返回**。
        usage:
          type: object
          description: Token 用量统计。成功示例返回详细统计；失败示例返回空对象 `{}`；待处理示例不返回。按 `input_tokens` 计费。
          properties:
            input_tokens:
              type: integer
              description: 输入 Token 总量。
            output_tokens:
              type: integer
              description: 输出 Token 总量。
            total_tokens:
              type: integer
              description: 输入与输出 Token 总量。
            input_tokens_details:
              type: object
              description: 按内容类型划分的输入 Token 用量明细。
              properties:
                document_tokens:
                  type: integer
                  description: 文档类输入 Token 数。
                audio_tokens:
                  type: integer
                  description: 音频类输入 Token 数。
                character_tokens:
                  type: integer
                  description: 字符类输入 Token 数。
                image_tokens:
                  type: integer
                  description: 图像类输入 Token 数。
            output_tokens_details:
              type: object
              description: 按内容类型划分的输出 Token 用量明细，字段同 `input_tokens_details`。
              properties:
                document_tokens:
                  type: integer
                  description: 文档类输出 Token 数。
                audio_tokens:
                  type: integer
                  description: 音频类输出 Token 数。
                character_tokens:
                  type: integer
                  description: 字符类输出 Token 数。
                image_tokens:
                  type: integer
                  description: 图像类输出 Token 数。
    DashScopeErrorResponse:
      type: object
      description: DashScope API 错误响应。
      properties:
        code:
          type: string
          description: 错误码字符串（如 `InvalidParameter`、`InvalidApiKey`）。
        message:
          type: string
          description: "错误详情，形如 `InvalidParameter: <原因>`。"
        request_id:
          type: string
          description: 请求唯一标识。
````
