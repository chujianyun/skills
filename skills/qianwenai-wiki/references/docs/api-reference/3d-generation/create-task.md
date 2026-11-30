> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Tripo -- 3D 生成

> 提交 Tripo 3D 生成任务

Tripo 3D 生成模型支持**文生 3D**、**单图生 3D** 和**多图生 3D**。

## 前提条件

1. 前往[模型市场](https://www.qianwenai.com/models)，搜索"Tripo"，找到 Tripo 模型卡片，单击**立即开通**。
2. [获取 API Key](/api-reference/preparation/api-key)。

## OpenAPI

````yaml post /services/aigc/video-generation/3d-generation
openapi: 3.1.0
info:
  title: Tripo 文生/图生 3D 模型 API
  description: 使用 Tripo 模型通过文本、单张图像或多张图像生成 3D 模型。异步提交任务后，通过 `GET /tasks/{task_id}` 轮询获取结果。
  version: 1.1.0
servers:
  - url: https://maas.qianwenaiapi.com/api/v1
    description: 千问AI平台
security:
  - BearerAuth: []
paths:
  /services/aigc/video-generation/3d-generation:
    post:
      operationId: createTripo3DGeneration
      summary: 提交 3D 模型生成任务
      description: 提交 3D 模型生成任务，返回 `task_id` 用于轮询查询。支持文生 3D 模型、单图生 3D 模型、多图生 3D 模型。
      parameters:
        - name: X-DashScope-Async
          in: header
          required: true
          description: 必须设置为 `enable`，表示异步提交任务。
          schema:
            type: string
            enum:
              - enable
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/Tripo3DRequest"
      responses:
        "200":
          description: 任务提交成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/AsyncTaskSubmitResponse"
        "400":
          description: 请求参数无效
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DashScopeErrorResponse"
      x-codeSamples:
        - lang: curl
          label: cURL - 文生 3D 模型（有贴图）
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
              -H 'X-DashScope-Async: enable' \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H 'Content-Type: application/json' \
              -d '{
              "model": "Tripo/Tripo-P1.0",
              "input": {
                "prompt": "一只可爱的猫"
              },
              "parameters": {
                "texture_quality": "standard"
              }
            }'
        - lang: curl
          label: cURL - 单图生 3D 模型（有贴图）
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
              -H 'X-DashScope-Async: enable' \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H 'Content-Type: application/json' \
              -d '{
              "model": "Tripo/Tripo-P1.0",
              "input": {
                "image": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260424/cfbxhg/tripo-single.jpg"
              },
              "parameters": {
                "texture_quality": "standard"
              }
            }'
        - lang: curl
          label: cURL - 单图生 3D 模型（H3.1 超清）
          source: |-
            # 仅 Tripo/Tripo-H3.1 支持 geometry_quality 和 quad 参数
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
              -H 'X-DashScope-Async: enable' \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H 'Content-Type: application/json' \
              -d '{
              "model": "Tripo/Tripo-H3.1",
              "input": {
                "image": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260424/cfbxhg/tripo-single.jpg"
              },
              "parameters": {
                "texture_quality": "detailed",
                "geometry_quality": "ultra",
                "quad": true
              }
            }'
        - lang: curl
          label: cURL - 多图生 3D 模型（4张图）
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
              -H 'X-DashScope-Async: enable' \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H 'Content-Type: application/json' \
              -d '{
              "model": "Tripo/Tripo-P1.0",
              "input": {
                "images": [
                  { "type": "png", "file_token": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260424/liafix/tripo-images-1.png" },
                  { "type": "png", "file_token": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260424/slgluy/tripo-images-2.png" },
                  { "type": "png", "file_token": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260424/zjqhyn/tripo-images-3.png" },
                  { "type": "png", "file_token": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260424/mqfzww/tripo-images-4.png" }
                ]
              },
              "parameters": {
                "texture_quality": "standard"
              }
            }'
        - lang: curl
          label: cURL - 多图生 3D 模型（2张图）
          source: |-
            # 图片顺序为前、左、后、右，不需要的视角传入空对象 {} 即可；前视角（第1个元素）必须传入图片
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
              -H 'X-DashScope-Async: enable' \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H 'Content-Type: application/json' \
              -d '{
              "model": "Tripo/Tripo-P1.0",
              "input": {
                "images": [
                  { "type": "png", "file_token": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260424/liafix/tripo-images-1.png" },
                  {},
                  { "type": "png", "file_token": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260424/zjqhyn/tripo-images-3.png" },
                  {}
                ]
              },
              "parameters": {
                "texture_quality": "standard"
              }
            }'
        - lang: curl
          label: cURL - 无贴图生成
          source: |-
            # 需同时将 texture 和 pbr 设为 false
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/3d-generation' \
              -H 'X-DashScope-Async: enable' \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H 'Content-Type: application/json' \
              -d '{
              "model": "Tripo/Tripo-P1.0",
              "input": {
                "prompt": "一只可爱的猫"
              },
              "parameters": {
                "texture": false,
                "pbr": false
              }
            }'
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: 千问AI平台 API Key。详见[获取 API Key](/api-reference/preparation/api-key)。
  schemas:
    Tripo3DRequest:
      type: object
      required:
        - model
        - input
      properties:
        model:
          type: string
          description: |-
            模型名称。可选值：
            - `Tripo/Tripo-H3.1`：高精度 3D 模型生成，输出产物最高 200 万面。对应 Tripo 官方 API 版本 `v3.1-20260211`。
            - `Tripo/Tripo-P1.0`：专业 3D 模型生成，输出产物最高 2 万面，速度更快。对应 Tripo 官方 API 版本 `P1-20260311`。
          enum:
            - Tripo/Tripo-H3.1
            - Tripo/Tripo-P1.0
          example: Tripo/Tripo-P1.0
        input:
          type: object
          description: 输入信息。`prompt`、`image`、`images` 三者互斥，仅能选择其中一种输入方式。同时传入多个将会报错。
          properties:
            prompt:
              type: string
              description: 文本提示词，用于描述期望生成的 3D 模型。仅在文生 3D 模型时必填。支持多语言（中文、英文等），每个字符（含中文汉字、英文字母等）均计为 1 个字符，最大长度 1024 个字符。
              example: 一只可爱的猫
            image:
              type: string
              format: uri
              description: 单张图像的 URL。仅在单图生 3D 模型时必填。格式：JPEG、PNG。分辨率：宽和高的范围为 [20, 6000] 像素，建议边长大于 256 像素。文件大小：不超过 20 MB。支持 HTTP 和 HTTPS 协议。
            images:
              type: array
              items:
                type: object
                properties:
                  type:
                    type: string
                    description: 图像格式。
                    enum:
                      - jpeg
                      - png
                  file_token:
                    type: string
                    format: uri
                    description: 图像的公网 URL。
              description: |-
                多张图像的对象列表。仅在多图生 3D 模型时必填。数组长度固定为 4，对应图片顺序为**前、左、后、右**。

                - 某个视角不需要图片时传入空对象 `{}`；前视角（第 1 个元素）必须传入图片，有效图片数量为 2~4 张。
                - 每张图像的限制与 `image` 参数相同，分辨率和宽高比不要求一致。
                - 建议所有图像为同一物体在一致光照下的不同视角，多视角输入可提高几何精度和贴图覆盖度。
              minItems: 4
              maxItems: 4
        parameters:
          $ref: "#/components/schemas/Tripo3DParameters"
    Tripo3DParameters:
      type: object
      description: 3D 模型生成参数。
      properties:
        texture_quality:
          type: string
          description: |-
            贴图质量。贴图是覆盖在 3D 模型表面的纹理图像，决定了模型的外观细节和视觉效果。可选值：
            - `standard`（默认）：标清贴图，兼顾质量与速度。
            - `detailed`：高清贴图，保真度更高，生成速度较慢。
            - `extreme`：8K 贴图，保真度最高。
          enum:
            - standard
            - detailed
            - extreme
          default: standard
        geometry_quality:
          type: string
          description: |-
            几何精度。仅 `Tripo/Tripo-H3.1` 支持，`Tripo/Tripo-P1.0` 传入此参数会被忽略，不会报错。可选值：
            - `standard`（默认）：标准版，兼顾质量与速度。生成的 3D 模型最高 150 万面。
            - `ultra`：超清版，几何细节更精细。生成的 3D 模型最高 200 万面。等同于 Tripo 官方 API 的 `detailed`。
          enum:
            - standard
            - ultra
          default: standard
        pbr:
          type: boolean
          description: 是否生成 PBR 材质模型。PBR 材质包含基础色（base_color）、金属度（metallic）、粗糙度（roughness）和法线（normal）贴图。默认值：`true`。当 `pbr` 为 `true` 时，会强制启用贴图（即 `texture` 也会被设为 `true`），返回结果中包含 `pbr_model_url`。
          default: true
        texture:
          type: boolean
          description: 是否生成贴图。默认值：`true`。如需生成无贴图模型，需同时设置 `texture` 和 `pbr` 为 `false`，返回结果中包含 `base_model_url`。
          default: true
        quad:
          type: boolean
          description: 是否输出四边面网格（而非三角面）。仅 `Tripo/Tripo-H3.1` 支持，`Tripo/Tripo-P1.0` 传入此参数会被忽略，不会报错。默认值：`false`。开启后，输出格式强制为 FBX；未设置 `face_limit` 时，默认面数为 10,000。
          default: false
        smart_low_poly:
          type: boolean
          description: 是否生成智能低模，即具有手工建模风格、拓扑干净的低面数模型。仅 `Tripo/Tripo-H3.1` 支持，`Tripo/Tripo-P1.0` 传入此参数会被忽略，不会报错。默认值：`false`。适合结构简单的输入，复杂模型可能偶尔生成失败。开启后，`face_limit` 的取值范围为：三角面 500~20,000，四边面 500~10,000。与 `generate_parts` 同时开启时，`generate_parts` 不生效。
          default: false
        generate_parts:
          type: boolean
          description: |-
            是否生成可编辑的分割部件。仅 `Tripo/Tripo-H3.1` 支持，`Tripo/Tripo-P1.0` 传入此参数会被忽略，不会报错。默认值：`false`。开启后，与以下参数不兼容：
            - `texture`、`pbr`：不传时二者默认按 `false` 处理。设置 `texture` 或 `pbr` 为 `true`，或传入 `texture_quality` 时，返回 400 错误。
            - `quad`：设置为 `true` 时会被忽略，返回的部件为三角面网格。
            - `smart_low_poly`：同时开启时，`smart_low_poly` 优先，不会生成部件。
            如需生成部件，`texture` 和 `pbr` 可不传或设置为 `false`，且不要传入 `texture_quality`、`quad` 和 `smart_low_poly`。
          default: false
        compress:
          type: string
          description: |-
            压缩模式。仅 `Tripo/Tripo-H3.1` 支持。不传则不压缩。可选值：
            - `geometry`：使用 meshopt 压缩几何数据，减小文件体积。
          enum:
            - geometry
        negative_prompt:
          type: string
          description: 反向提示词，用于描述不希望在 3D 模型中出现的内容。最大长度 255 个字符。
        face_limit:
          type: integer
          description: |-
            生成的 3D 模型面数上限。不传时由模型自适应决定。取值范围：
            - `Tripo/Tripo-H3.1`：三角面不超过 1,500,000（`geometry_quality` 为 `ultra` 时不超过 2,000,000）；四边面（`quad` 为 `true`）不超过 150,000。未开启 `smart_low_poly` 时建议不低于 500，需要更低面数时请开启 `smart_low_poly` 或使用 Tripo 重拓扑。开启 `smart_low_poly` 时的取值范围见该参数说明。
            - `Tripo/Tripo-P1.0`：50~20,000，超出范围返回 400 错误。
            建议值：游戏资产 50,000~100,000，Web 和移动端 10,000~50,000。
        model_seed:
          type: integer
          description: 几何体生成的随机种子。取值范围：-2147483648~2147483647。使用相同种子和相同输入将生成相同的 3D 网格。不设置时每次使用随机种子。
        image_seed:
          type: integer
          description: 图像生成环节的随机种子。取值范围：-2147483648~2147483647。主要用于文生 3D 模型时根据提示词生成参考图。单图、多图生 3D 模型仅在开启 `enable_image_autofix`，或 `texture_quality` 为 `detailed`、`extreme` 时生效，一般无需设置。
        texture_seed:
          type: integer
          description: 贴图生成的随机种子。取值范围：-2147483648~2147483647。使用相同种子将生成相同的贴图。不设置时每次使用随机种子。如需获取几何体相同、贴图不同的模型，请保持 `model_seed` 不变并更改 `texture_seed`。
        texture_alignment:
          type: string
          description: |-
            贴图对齐方式。可选值：
            - `original_image`（默认）：优先匹配输入图像的颜色。
            - `geometry`：优先匹配生成的几何体。
          enum:
            - original_image
            - geometry
          default: original_image
        orientation:
          type: string
          description: |-
            模型朝向。仅当 `texture` 为 `true` 时生效。可选值：
            - `default`（默认）：自动朝向。
            - `align_image`：将模型对齐至输入图像的视角。
          enum:
            - default
            - align_image
          default: default
        export_orientation:
          type: string
          description: |-
            导出模型的朝向（前向轴）。可选值：
            - `+x`（默认）：X 轴正方向朝前。
            - `-x`：X 轴负方向朝前。
            - `+y`：Y 轴正方向朝前。
            - `-y`：Y 轴负方向朝前。
            注意：此参数仅作用于本次生成。如需将模型用于后续的贴图、绑定、重定向、格式转换等后处理任务，不建议设置此参数。设置此参数后再进行后处理，可能因模型方向错误影响最终效果，但任务状态仍为 `SUCCEEDED`，不会报错。如计划对模型做后处理，建议不设置此参数，在最后一步通过格式转换调整朝向。
          enum:
            - +x
            - -x
            - +y
            - -y
          default: +x
        auto_size:
          type: boolean
          description: 是否自动将模型缩放至真实世界尺寸。默认值：`false`。开启后模型尺寸以米为单位，适用于 AR/VR 或游戏引擎场景。
          default: false
        export_uv:
          type: boolean
          description: 是否在生成过程中进行 UV 展开。默认值：`true`。设为 `false` 可加快生成速度并减小文件体积，UV 展开将在贴图阶段处理。
          default: true
        enable_image_autofix:
          type: boolean
          description: 是否自动修复输入图像。默认值：`false`。仅在单图生 3D 模型（传入 `image`）时生效。
          default: false
    AsyncTaskSubmitResponse:
      type: object
      description: 异步任务提交响应。
      properties:
        request_id:
          type: string
          description: 请求唯一标识，用于链路追踪和问题排查。
          example: 4909100c-7b5a-9f92-bfe5-xxxxxx
        output:
          type: object
          properties:
            task_id:
              type: string
              description: 任务 ID，用于后续轮询查询任务状态。配合 `GET /tasks/{task_id}` 使用。
              example: 0385dc79-5ff8-4d82-bcb6-xxxxxx
            task_status:
              type: string
              description: 初始任务状态，通常为 `PENDING`。
              enum:
                - PENDING
                - RUNNING
                - SUCCEEDED
                - FAILED
    Tripo3DTaskStatusResponse:
      type: object
      description: Tripo 3D 模型生成任务状态响应。
      properties:
        request_id:
          type: string
          description: 请求唯一标识。联系技术支持时请提供此 ID。
        output:
          type: object
          properties:
            task_id:
              type: string
              description: 任务 ID。提交后 24 小时内可查询。
            task_status:
              type: string
              description: 任务状态流转：`PENDING` -> `RUNNING` -> `SUCCEEDED` 或 `FAILED`。手动取消为 `CANCELED`，过期为 `UNKNOWN`。
              enum:
                - PENDING
                - RUNNING
                - SUCCEEDED
                - FAILED
                - CANCELED
                - UNKNOWN
            submit_time:
              type: string
              description: 任务提交时间（UTC+8，`YYYY-MM-DD HH:mm:ss.SSS`）。
            scheduled_time:
              type: string
              description: 任务开始执行时间（UTC+8，`YYYY-MM-DD HH:mm:ss.SSS`）。
            end_time:
              type: string
              description: 任务结束时间（UTC+8）。仅在 `SUCCEEDED` 或 `FAILED` 时返回。
            results:
              type: array
              description: 生成结果列表。仅在 `task_status` 为 `SUCCEEDED` 时返回。
              items:
                type: object
                properties:
                  model_url:
                    type: string
                    format: uri
                    description: 3D 模型的 URL，生成任务均返回。当 `texture` 为 `true`、`pbr` 为 `false` 时，带贴图的模型通过此字段获取。链接有效期 2 小时，请及时下载。
                  pbr_model_url:
                    type: string
                    format: uri
                    description: PBR 材质模型的 URL。未开启 `quad` 时为 GLB 格式，开启 `quad` 时为 FBX 格式。当 `pbr` 为 `true`（默认）且未开启 `generate_parts` 时返回。`texture` 为 `true`、`pbr` 为 `false` 时不返回，带贴图的模型通过 `model_url` 获取。链接有效期 2 小时，请及时下载。
                  base_model_url:
                    type: string
                    format: uri
                    description: 无贴图基础模型的 URL。未开启 `quad` 时为 GLB 格式，开启 `quad` 时为 FBX 格式。当请求参数中 `texture` 和 `pbr` 均为 `false` 时返回。链接有效期 2 小时，请及时下载。
                  rendered_image_url:
                    type: string
                    format: uri
                    description: 3D 模型预览渲染图的 URL（1 张）。链接有效期 2 小时，请及时下载。
                  generated_image_url:
                    type: string
                    format: uri
                    description: 文生 3D 模型时，根据提示词生成的中间图像的 URL。链接有效期 2 小时，请及时下载。
            orig_prompt:
              type: string
              description: 原始输入的 prompt，对应请求参数 `prompt`。
            code:
              type: string
              description: 错误码。仅在 `task_status` 为 `FAILED` 时返回。
            message:
              type: string
              description: 错误信息。仅在 `task_status` 为 `FAILED` 时返回。
        usage:
          type: object
          description: 输出信息统计。仅在 `task_status` 为 `SUCCEEDED` 时返回。
          properties:
            3d_task_type:
              type: string
              description: 3D 模型生成任务类型。枚举值：`text-to-3d`（文生 3D 模型）、`image-to-3d`（单图生 3D 模型）、`multi-image-to-3d`（多图生 3D 模型）。
              enum:
                - text-to-3d
                - image-to-3d
                - multi-image-to-3d
            credits_consumed:
              type: integer
              description: 本次任务消耗的积分。计算公式：`credits_consumed` = 基础项积分 + `texture_quality` + `geometry_quality` + `quad` + `smart_low_poly` + `generate_parts`。基础项积分由模型和任务类型决定，不单独返回，各计费项的积分请参见[模型调用价格](/developer-guides/getting-started/model-prices)。公式中的计费参数为 `usage` 中返回的积分增量，积分增量为 0 的计费参数不返回，按 0 计算。
            texture_quality:
              type: integer
              description: 生成贴图增加的积分，按贴图质量计算。生成贴图但未传 `texture_quality` 时（包括不传任何贴图参数），按 `standard` 计费。生成无贴图模型（`texture` 和 `pbr` 均为 `false`）时不返回。
            geometry_quality:
              type: integer
              description: 使用高精度几何增加的积分。仅 `Tripo/Tripo-H3.1` 且 `geometry_quality` 为 `ultra` 时返回。
            quad:
              type: integer
              description: 输出四边面网格增加的积分。仅 `Tripo/Tripo-H3.1` 开启 `quad` 时返回。
            smart_low_poly:
              type: integer
              description: 生成智能低模增加的积分。仅 `Tripo/Tripo-H3.1` 开启 `smart_low_poly` 时返回。
            generate_parts:
              type: integer
              description: 按部件生成增加的积分。仅 `Tripo/Tripo-H3.1` 开启 `generate_parts` 且生效时返回。
    DashScopeErrorResponse:
      type: object
      description: DashScope API 错误响应。
      properties:
        request_id:
          type: string
          description: 请求唯一标识，用于链路追踪和问题排查。
        code:
          type: string
          description: 错误码（如 `InvalidParameter`、`Throttling`、`Unauthorized`）。
          example: InvalidParameter
        message:
          type: string
          description: 错误描述信息。
          example: Invalid model name
````
