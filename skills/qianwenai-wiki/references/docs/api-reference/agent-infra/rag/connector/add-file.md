> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 注册文件

> 上传文件的最后一步，将通过 OSS 上传的文件注册到数据中心

<Warning>
  类目 ID 的参数名为 `category`，**不是** `categoryId`。这与 [`listFile`](/api-reference/agent-infra/rag/connector/list-file)、[`addFilesFromAuthorizedOss`](/api-reference/agent-infra/rag/connector/oss-import) 等接口使用的 `categoryId` 参数名不同，请注意区分。
</Warning>

## OpenAPI

````yaml post /api/v1/connector/dash/addFile
openapi: 3.1.0
info:
  title: Connector 数据导入 API — 注册文件
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/connector/dash/addFile:
    post:
      operationId: addFile
      summary: 注册文件
      description: 上传文件的最后一步。在通过 OSS 上传文件内容后，调用此接口将文件注册到数据中心。完整上传流程为：1) 调用 applyFileUploadLease 获取租约 → 2) 使用返回的 URL 通过 PUT 上传文件到 OSS → 3) 调用本接口注册文件。
      parameters: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/AddFileRequest"
            example:
              leaseId: lease_abc123
              category: cate_abc123
              categoryType: UNSTRUCTURED
              parser: AUTO_SELECT
              tags:
                - 产品
                - 指南
      responses:
        "200":
          description: 注册成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/AddFileResponse"
              example:
                code: Success
                status_code: 200
                data:
                  fileId: file_abc123
                requestId: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
        "400":
          description: 请求参数无效
          content:
            application/json:
              example:
                code: InvalidParameter
                status_code: 400
                message: Required parameter missing or invalid.
                requestId: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
        "401":
          description: 鉴权失败 — API Key 无效或缺失
          content:
            application/json:
              example:
                code: InvalidApiKey
                status_code: 401
                message: Invalid API-key provided.
                requestId: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
      x-codeSamples:
        - lang: bash
          label: cURL
          source: |-
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/connector/dash/addFile" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "leaseId": "lease_abc123",
                "category": "cate_abc123",
                "categoryType": "UNSTRUCTURED",
                "parser": "AUTO_SELECT",
                "tags": ["产品", "指南"]
              }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/connector/dash/addFile",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={
                    "leaseId": "lease_abc123",
                    "category": "cate_abc123",
                    "categoryType": "UNSTRUCTURED",
                    "parser": "AUTO_SELECT",
                    "tags": ["产品", "指南"],
                },
            )
            print(resp.json())
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key，在控制台 [API Key 页面](https://platform.qianwenai.com/home/api-keys) 获取。
  schemas:
    AddFileRequest:
      type: object
      required:
        - leaseId
        - category
        - parser
      properties:
        leaseId:
          type: string
          description: 上传租约 ID，即 applyFileUploadLease 接口返回的 `fileUploadLeaseId`。
        category:
          type: string
          description: 类目 ID（注意：此字段名为 category，不是 categoryId），通过 listCategory 获取。可传入 `default` 使用系统默认类目；categoryType 为 `SESSION_FILE` 时传入 `default` 即可。
        categoryType:
          type: string
          description: 类目类型，默认 `UNSTRUCTURED`。`UNSTRUCTURED`：类目，用于构建知识库；`SESSION_FILE`：用于智能体会话交互的文件。使用 `SESSION_FILE` 时，applyFileUploadLease 的 categoryType 也须传 `SESSION_FILE`；此类文件仅当前会话有效，关闭会话后过期（最长 7 天），不支持长期保存。
          enum:
            - UNSTRUCTURED
            - SESSION_FILE
          default: UNSTRUCTURED
        parser:
          type: string
          description: 解析器类型，取值见解析器选择表。UNSTRUCTURED 按类目解析设置；SESSION_FILE 不支持更改
          enum:
            - AUTO_SELECT
            - DOCMIND
            - DOCMIND_DIGITAL
            - DOCMIND_LLM_VERSION
            - DASH_QWEN_VL_PARSER
            - DOCMIND_LLM_VERSION_MEDIA
        tags:
          type: array
          items:
            type: string
            maxLength: 32
          minItems: 1
          maxItems: 100
          description: 文件关联的标签列表，默认为空（不设置标签）。最多传入 100 个标签，所有标签字符长度总和不超过 700，单个标签最多 32 个字符。
        originalFileUrl:
          type: string
          description: 为文件关联一个 URL。构建文档搜索类知识库时系统记录该链接，与智能体对话时随该文件召回结果返回（通过 `docUrl` 字段）。智能体须开启知识库并启用“展示回答来源”，否则此参数不生效。
        parserConfig:
          type: object
          description: 解析配置，仅 parser 为 `DASH_QWEN_VL_PARSER` 时必填，其他解析方式无需传入。
          properties:
            modelName:
              type: string
              enum:
                - qwen3-vl-plus
              description: 视觉解析模型。
            modelPrompt:
              type: string
              minLength: 1
              maxLength: 1500
              description: 解析提示词，长度 1~1500 字符。
    AddFileResponse:
      type: object
      properties:
        code:
          type: string
          description: 响应码，成功时为 `Success`。
        message:
          type: string
          description: 错误或提示信息，成功时为空字符串。
        requestId:
          type: string
          description: 请求唯一标识，排查问题时请提供此 ID。
        data:
          type: object
          properties:
            fileId:
              type: string
              description: 注册成功后的文件 ID。
            parser:
              type: string
              description: 实际使用的解析器。
            status:
              type: string
              description: 文件注册状态，成功为 `SUCCESS`。
        status:
          type: integer
          description: 业务状态码。成功为 `200`，参数错误等失败场景为 `400`。注意失败时 HTTP 状态码仍为 200，需根据本字段与 `code` 判断结果。
````
