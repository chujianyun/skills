> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 从 OSS 批量导入

> 从已授权的阿里云 OSS Bucket 批量导入文件到数据中心

<Note>
  使用前需要通过\*\*服务关联角色（SLR）\*\*授权千问AI平台访问您的 OSS Bucket。请在阿里云 RAM 控制台确认已创建 `AliyunServiceRoleForBailian` 服务关联角色，否则调用将返回权限错误。
</Note>

## OpenAPI

````yaml post /api/v1/connector/dash/addFilesFromAuthorizedOss
openapi: 3.1.0
info:
  title: Connector 数据导入 API — 从 OSS 批量导入
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/connector/dash/addFilesFromAuthorizedOss:
    post:
      operationId: addFilesFromAuthorizedOss
      summary: 从 OSS 批量导入
      description: 从已授权的阿里云 OSS Bucket 批量导入文件。使用前需通过服务关联角色（SLR）授权千问AI平台访问 OSS。
      parameters: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/AddFilesFromAuthorizedOssRequest"
            example:
              categoryId: cate_abc123
              categoryType: UNSTRUCTURED
              ossBucket: my-docs-bucket
              ossRegionId: cn-beijing
              fileDetails:
                - fileName: product-guide.pdf
                  ossKey: docs/product-guide.pdf
                - fileName: faq.docx
                  ossKey: docs/faq.docx
      responses:
        "200":
          description: 导入任务已提交
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/AddFilesFromAuthorizedOssResponse"
              example:
                code: Success
                status_code: 200
                data: {}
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
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/connector/dash/addFilesFromAuthorizedOss" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "categoryId": "cate_abc123",
                "categoryType": "UNSTRUCTURED",
                "ossBucket": "my-docs-bucket",
                "ossRegionId": "cn-beijing",
                "fileDetails": [
                  {"fileName": "product-guide.pdf", "ossKey": "docs/product-guide.pdf"},
                  {"fileName": "faq.docx", "ossKey": "docs/faq.docx"}
                ]
              }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/connector/dash/addFilesFromAuthorizedOss",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={
                    "categoryId": "cate_abc123",
                    "categoryType": "UNSTRUCTURED",
                    "ossBucket": "my-docs-bucket",
                    "ossRegionId": "cn-beijing",
                    "fileDetails": [
                        {"fileName": "product-guide.pdf", "ossKey": "docs/product-guide.pdf"},
                        {"fileName": "faq.docx", "ossKey": "docs/faq.docx"},
                    ],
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
    AddFilesFromAuthorizedOssRequest:
      type: object
      required:
        - categoryId
        - categoryType
        - ossBucket
        - ossRegionId
        - fileDetails
      properties:
        categoryId:
          type: string
          description: 类目 ID，通过 listCategory 获取。
        categoryType:
          type: string
          description: 类目类型。
          enum:
            - UNSTRUCTURED
            - SESSION_FILE
          default: UNSTRUCTURED
        ossBucket:
          type: string
          description: OSS Bucket 名称。
        ossRegionId:
          type: string
          description: OSS 所在地域，如 cn-beijing。
          example: cn-beijing
        fileDetails:
          type: array
          description: 要导入的文件详情列表。
          minItems: 1
          maxItems: 10
          items:
            type: object
            required:
              - fileName
              - ossKey
            properties:
              fileName:
                type: string
                description: 导入后的文件名称。
                minLength: 1
                maxLength: 500
              ossKey:
                type: string
                description: OSS 对象 Key（文件在 Bucket 中的路径）。
                minLength: 1
                maxLength: 256
              parser:
                type: string
                description: 解析器类型，取值见[注册文件 — 解析器选择](/api-reference/agent-infra/rag/connector/add-file#解析器选择)。UNSTRUCTURED 按类目解析设置；SESSION_FILE 不支持更改
                enum:
                  - AUTO_SELECT
                  - DOCMIND
                  - DOCMIND_DIGITAL
                  - DOCMIND_LLM_VERSION
                  - DASH_QWEN_VL_PARSER
                  - DOCMIND_LLM_VERSION_MEDIA
                default: AUTO_SELECT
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
        tags:
          type: array
          items:
            type: string
          maxItems: 10
          description: 文件关联的标签列表，最多 10 个。
        overWriteFileByOssKey:
          type: boolean
          default: false
          description: 当 ossKey 对应的文件已存在时是否覆盖，默认 false。
    AddFilesFromAuthorizedOssResponse:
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
          description: 导入结果。
          properties:
            fileIds:
              type: array
              items:
                type: string
              description: 导入成功的文件 ID 列表。
        status:
          type: integer
          description: 业务状态码。成功为 `200`，参数错误等失败场景为 `400`。注意失败时 HTTP 状态码仍为 200，需根据本字段与 `code` 判断结果。
````
