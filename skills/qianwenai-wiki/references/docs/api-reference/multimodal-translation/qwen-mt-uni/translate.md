> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-MT-Uni — 全模态翻译

> 调用 qwen-mt-uni 全模态翻译模型，支持同步直接返回结果与异步提交任务两种模式

<Note>
  [获取 API Key](/api-reference/preparation/api-key) 并[设置为环境变量](/api-reference/preparation/export-api-key-env)。
</Note>

Qwen-MT-Uni 是一款面向图片、文本、音频及各类文档的全模态翻译模型，通过统一的格式识别、智能路由、内容抽取、跨模态翻译与原格式重构链路，实现多类型输入的一体化高保真翻译。

## 同步与异步

同步与异步共用本页的同一个接口，请求体参数完全一致，仅由请求头 `X-DashScope-Async` 决定返回形式：

| 调用模式   | 请求头                         | 响应                             | 适用场景              |
| ------ | --------------------------- | ------------------------------ | ----------------- |
| 同步（默认） | 不设置 `X-DashScope-Async`     | 等待处理完成，直接返回翻译结果（译文文本或译后文件 URL） | 文本、图片、小文件等耗时较短的场景 |
| 异步     | `X-DashScope-Async: enable` | 立即返回 `task_id`，不等待翻译完成         | 大文档、长音频等耗时较长的场景   |

上方响应示例中，`SYNC_SUCCESS` 对应同步返回的翻译结果，`ASYNC_PENDING` 对应异步返回的 `task_id`。

### 异步调用流程

1. **创建任务获取任务 ID**：带 `X-DashScope-Async: enable` 发送本页的 POST 请求，返回 `task_id`。创建成功后 `task_id` 有效期为 24 小时，**请勿重复创建任务**，轮询获取即可。
2. **根据任务 ID 查询结果**：使用 `task_id` 调用[查询任务结果](/api-reference/multimodal-translation/qwen-mt-uni/query-result)接口轮询任务状态，直到任务完成并获得译后文件 URL 或译文文本。

## 支持的输入格式

输入与输出保持相同的格式形状：

- **字符串**：输入 `str` 或 `list[str]`，输出保持相同的标量/数组形状。
- **PDF**：输入 `.pdf`，输出 `.pdf`。
- **Word**：输入 `.docx`，输出 `.docx`。
- **PowerPoint**：输入 `.pptx`，输出 `.pptx`。
- **Excel**：输入 `.xlsx`，输出 `.xlsx`。
- **TXT**：输入 `.txt`，输出 `.txt`。
- **HTML**：输入 `.html`、`.htm`，输出 `.html`。
- **Markdown**：输入 `.md`、`.markdown`、`.mdown`、`.mkd`，输出 `.md`。
- **图像**：输入 `.png`、`.jpg`、`.jpeg`，输出 `.jpg`。
- **音频**：输入 `.mp3`、`.wav`，输出 `.mp3`。

<Note>
  * 单文件不超过 **100 MB**，文档不超过 **200 页**，音频时长需在 **3 秒～60 分钟** 之间。
  * URL 地址中不能包含中文字符。
  * 旧版二进制 Word（`.doc`）和 PowerPoint（`.ppt`）需要先转换为 OOXML 格式（`.docx`/`.pptx`）再传入。
</Note>

## 支持的语种

若不确定源语种，可将 `source_lang` 留空以自动识别。下表列出全部受支持的翻译方向：

| 源语种（中文名）   | 源语种（编码） | 可选目标语种                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| ---------- | ------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 中文（简体）     | `zh`    | 中文（繁体）（`zh-tw`）、英语（`en`）、日语（`ja`）、韩语（`ko`）、哈萨克语（`kk`）、马来语（`ms`）、泰语（`th`）                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 中文（繁体）     | `zh-tw` | 中文（简体）（`zh`）、英语（`en`）、日语（`ja`）、韩语（`ko`）、哈萨克语（`kk`）、马来语（`ms`）、泰语（`th`）                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| 英语         | `en`    | 阿拉伯语（`ar`）、阿塞拜疆语（`az`）、孟加拉语（`bn`）、波斯尼亚语（`bs`）、捷克语（`cs`）、丹麦语（`da`）、德语（`de`）、希腊语（`el`）、西班牙语（`es`）、爱沙尼亚语（`et`）、芬兰语（`fi`）、法语（`fr`）、希伯来语（`he`）、印地语（`hi`）、匈牙利语（`hu`）、印度尼西亚语（`id`）、意大利语（`it`）、日语（`ja`）、韩语（`ko`）、立陶宛语（`lt`）、拉脱维亚语（`lv`）、马来语（`ms`）、缅甸语（`my`）、尼泊尔语（`ne`）、荷兰语（`nl`）、挪威语（`no`）、波兰语（`pl`）、葡萄牙语-巴西（`pt`）、葡萄牙语-葡萄牙（`pt-pt`）、罗马尼亚语（`ro`）、罗马尼亚语-乌尔都（`ro_ur`）、俄语（`ru`）、僧伽罗语（`si`）、斯洛伐克语（`sk`）、斯洛文尼亚语（`sl`）、塞尔维亚语（`sr`）、瑞典语（`sv`）、泰语（`th`）、菲律宾语（`tl`）、土耳其语（`tr`）、乌克兰语（`uk`）、乌尔都语（`ur`）、越南语（`vi`）、中文（简体）（`zh`）、中文（繁体）（`zh-tw`） |
| 西班牙语       | `es`    | 保加利亚语（`bg`）、捷克语（`cs`）、丹麦语（`da`）、德语（`de`）、希腊语（`el`）、英语（`en`）、爱沙尼亚语（`et`）、芬兰语（`fi`）、法语（`fr`）、克罗地亚语（`hr`）、匈牙利语（`hu`）、意大利语（`it`）、立陶宛语（`lt`）、拉脱维亚语（`lv`）、荷兰语（`nl`）、挪威语（`no`）、波兰语（`pl`）、葡萄牙语-巴西（`pt`）、葡萄牙语-葡萄牙（`pt-pt`）、罗马尼亚语（`ro`）、俄语（`ru`）、斯洛伐克语（`sk`）、瑞典语（`sv`）                                                                                                                                                                                                                                                               |
| 阿拉伯语       | `ar`    | 英语（`en`）、土耳其语（`tr`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 土耳其语       | `tr`    | 阿拉伯语（`ar`）、捷克语（`cs`）、德语（`de`）、希腊语（`el`）、英语（`en`）、匈牙利语（`hu`）、罗马尼亚语（`ro`）、斯洛伐克语（`sk`）                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 罗马尼亚语      | `ro`    | 英语（`en`）、土耳其语（`tr`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 阿塞拜疆语      | `az`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 孟加拉语       | `bn`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 捷克语        | `cs`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 德语         | `de`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 希腊语        | `el`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 芬兰语        | `fi`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 法语         | `fr`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 希伯来语       | `he`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 印地语        | `hi`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 匈牙利语       | `hu`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 印度尼西亚语     | `id`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 意大利语       | `it`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 日语         | `ja`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 韩语         | `ko`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 马来语        | `ms`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 缅甸语        | `my`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 尼泊尔语       | `ne`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 荷兰语        | `nl`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 波兰语        | `pl`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 葡萄牙语（巴西）   | `pt`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 俄语         | `ru`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 僧伽罗语       | `si`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 瑞典语        | `sv`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 泰语         | `th`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 菲律宾语       | `tl`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 乌克兰语       | `uk`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 乌尔都语       | `ur`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 越南语        | `vi`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 保加利亚语      | `bg`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 波斯尼亚语      | `bs`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 丹麦语        | `da`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 爱沙尼亚语      | `et`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 克罗地亚语      | `hr`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 立陶宛语       | `lt`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 拉脱维亚语      | `lv`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 挪威语        | `no`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 葡萄牙语（葡萄牙）  | `pt-pt` | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 罗马尼亚语（乌尔都） | `ro_ur` | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 斯洛伐克语      | `sk`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 斯洛文尼亚语     | `sl`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 塞尔维亚语      | `sr`    | 英语（`en`）                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |

## 计费与限流

- 按 `input_tokens` 计费。同步与异步价格一致。
- 模型调用失败或处理错误不产生任何费用，也不消耗新人免费额度。
- 限流说明请参见[限流](/developer-guides/administration/rate-limits)。

## OpenAPI

````yaml post /services/aigc/multimodal-generation/generation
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
  /services/aigc/multimodal-generation/generation:
    post:
      operationId: createUniTranslation
      summary: 全模态翻译（同步/异步）
      description: |-
        调用 qwen-mt-uni 全模态翻译模型，支持**同步**与**异步**两种模式，由请求头 `X-DashScope-Async` 控制：

        - **同步**（默认）：不设置 `X-DashScope-Async`，请求等待处理完成后直接返回翻译结果（译文文本或译后文件 URL）。适合文本、图片、小文件等耗时较短的场景。
        - **异步**：设置 `X-DashScope-Async: enable`，请求立即返回 `task_id`，再通过[查询接口](/api-reference/multimodal-translation/qwen-mt-uni/query-result)轮询结果。适合大文档、长音频等耗时较长的场景。`task_id` 有效期为 24 小时，请勿重复创建任务，轮询获取即可。
      parameters:
        - name: X-DashScope-Async
          in: header
          required: false
          description: |-
            异步处理配置参数。
            - 不设置（默认）：同步模式，响应直接返回翻译结果。
            - 设置为 `enable`：异步模式，响应返回 `task_id`，需轮询[查询接口](/api-reference/multimodal-translation/qwen-mt-uni/query-result)获取结果。
          schema:
            type: string
            enum:
              - enable
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/UniTranslationRequest"
      responses:
        "200":
          description: 同步模式直接返回翻译结果；异步模式返回 task_id 用于查询任务状态与结果。
          content:
            application/json:
              schema:
                anyOf:
                  - $ref: "#/components/schemas/SyncTranslationResponse"
                  - $ref: "#/components/schemas/AsyncTaskSubmitResponse"
              examples:
                SYNC_SUCCESS:
                  summary: 同步调用成功（直接返回翻译结果）
                  value:
                    output:
                      Code: 200
                      Data:
                        FileType: image
                        TranslatedFileUrl: http://dashscope-a717.oss-cn-beijing.aliyuncs.com/xxx.jpg?Expires=xxx
                      Message: Success
                      RequestId: a20aa16a-2445-929f-9130-af70b4a0ade4
                      Success: true
                    usage:
                      input_tokens: 1887
                      input_tokens_details:
                        audio_tokens: 0
                        character_tokens: 0
                        document_tokens: 0
                        image_tokens: 1887
                      output_tokens: 1887
                      output_tokens_details:
                        audio_tokens: 0
                        character_tokens: 0
                        document_tokens: 0
                        image_tokens: 1887
                      total_tokens: 3774
                    request_id: a20aa16a-2445-929f-9130-af70b4a0ade4
                ASYNC_PENDING:
                  summary: 异步任务创建成功（返回 task_id，排队中）
                  value:
                    output:
                      task_id: 5dfd1549-e956-4f26-8802-6c9e06f704c6
                      task_status: PENDING
                    request_id: fe9a9059-02dd-497c-a62c-8e27a0081c02
        "400":
          description: 请求参数无效。
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DashScopeErrorResponse"
              examples:
                InvalidParameter:
                  summary: 缺少必填字段
                  value:
                    code: InvalidParameter
                    message: "InvalidParameter: missing required field: input.target_lang"
                    request_id: a20aa16a-2445-929f-9130-af70b4a0ade4
      x-codeSamples:
        - lang: curl
          label: cURL - 同步调用
          source: |-
            curl -X POST 'https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation' \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H 'Content-Type: application/json' \
              -d '{
                "model": "qwen-mt-uni",
                "input": {
                  "fileUrl": "https://maas-infra-public.oss-cn-hangzhou.aliyuncs.com/lzhe/test/03bc3a6a-a02b-11f1-8874-00163e79676e.jpg",
                  "target_lang": "zh"
                }
              }'
        - lang: curl
          label: cURL - 异步调用
          source: |-
            curl -X POST 'https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation' \
              -H 'X-DashScope-Async: enable' \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H 'Content-Type: application/json' \
              -d '{
                "model": "qwen-mt-uni",
                "input": {
                  "fileUrl": "https://maas-infra-public.oss-cn-hangzhou.aliyuncs.com/lzhe/test/03bc3a6a-a02b-11f1-8874-00163e79676e.jpg",
                  "target_lang": "zh"
                }
              }'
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
