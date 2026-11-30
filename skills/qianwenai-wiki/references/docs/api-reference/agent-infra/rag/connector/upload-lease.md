> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 申请上传租约

> 上传文件到数据中心的第一步，返回 OSS 预签名 URL 和租约 ID

<Note>
  文件上传分为三步：

  1. **申请租约**（本接口）— 获取 OSS 预签名 URL 和 `leaseId`
  2. **PUT 上传到 OSS** — 使用返回的 `param.url` 和 `param.headers` 通过 HTTP PUT 上传文件二进制内容
  3. **注册文件**（[`addFile`](/api-reference/agent-infra/rag/connector/add-file)）— 使用 `leaseId` 将文件注册到数据中心

  请注意 `sizeBytes` 必须以**字符串格式**传入（如 `"1048576"`），不能传数字。
</Note>

## OpenAPI

````yaml post /api/v1/connector/dash/applyFileUploadLease
openapi: 3.1.0
info:
  title: Connector 数据导入 API — 申请上传租约
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/connector/dash/applyFileUploadLease:
    post:
      operationId: applyFileUploadLease
      summary: 申请上传租约
      description: 上传文件到数据中心的第一步。返回 OSS 预签名 URL 和租约 ID，用于后续上传文件内容。完整上传流程为：1) 调用本接口获取租约 → 2) 使用返回的 URL 通过 PUT 上传文件到 OSS → 3) 调用 addFile 注册文件。
      parameters: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/ApplyFileUploadLeaseRequest"
            example:
              category: cate_abc123
              fileName: product-guide.pdf
              sizeBytes: "1048576"
              contentMd5: d41d8cd98f00b204e9800998ecf8427e
      responses:
        "200":
          description: 申请成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/ApplyFileUploadLeaseResponse"
              example:
                code: Success
                message: ""
                messageUnmodified: false
                requestId: xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
                data:
                  type: OSS.PreSignedUrl
                  param:
                    url: https://oss-example.aliyuncs.com/...
                    method: PUT
                    headers:
                      x-bailian-extra: MTkxMDA3MzE0NjA0NDgzNA==
                      Content-Type: text/plain
                  leaseId: 82845f78ab0343ada293c9595ed93dbf.1782191906659
                status: 200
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
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/connector/dash/applyFileUploadLease" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "category": "cate_abc123",
                "fileName": "product-guide.pdf",
                "sizeBytes": "1048576",
                "contentMd5": "d41d8cd98f00b204e9800998ecf8427e"
              }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/connector/dash/applyFileUploadLease",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={
                    "category": "cate_abc123",
                    "fileName": "product-guide.pdf",
                    "sizeBytes": "1048576",
                    "contentMd5": "d41d8cd98f00b204e9800998ecf8427e",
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
    ApplyFileUploadLeaseRequest:
      type: object
      required:
        - category
        - fileName
        - sizeBytes
        - contentMd5
      properties:
        category:
          type: string
          description: 类目 ID（注意：此字段名为 category，不是 categoryId），通过 listCategory 获取。
        fileName:
          type: string
          description: 文件名称，包含扩展名。
        sizeBytes:
          type: string
          description: 文件大小（字节），以字符串格式传入。
          minimum: 1
        contentMd5:
          type: string
          description: 文件内容的 MD5 值（Base64 编码）。
          minLength: 1
          maxLength: 64
        categoryType:
          type: string
          description: 类目类型，默认 `UNSTRUCTURED`。`UNSTRUCTURED`：类目，用于构建知识库；`SESSION_FILE`：用于智能体会话交互的文件。使用 `SESSION_FILE` 时，addFile 的 categoryType 也须传 `SESSION_FILE`；此类文件仅当前会话有效，关闭会话后过期（最长 7 天），不支持长期保存。
          enum:
            - UNSTRUCTURED
            - SESSION_FILE
          default: UNSTRUCTURED
        useInternalEndpoint:
          type: boolean
          default: false
          description: 是否使用安全存储空间的内网 Endpoint 上传，默认 false。
    ApplyFileUploadLeaseResponse:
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
            type:
              type: string
              description: 上传类型，固定为 `OSS.PreSignedUrl`。
            leaseId:
              type: string
              description: 上传租约 ID，在注册文件时使用。
            param:
              type: object
              description: OSS 上传参数。
              properties:
                url:
                  type: string
                  description: OSS 预签名上传 URL。
                method:
                  type: string
                  description: HTTP 方法，固定为 `PUT`。
                headers:
                  type: object
                  description: 上传时需要携带的请求头。
                  properties:
                    x-bailian-extra:
                      type: string
                      description: 千问AI平台附加信息。
                    Content-Type:
                      type: string
                      description: 内容类型。
        status:
          type: integer
          description: 业务状态码。成功为 `200`，参数错误等失败场景为 `400`。注意失败时 HTTP 状态码仍为 200，需根据本字段与 `code` 判断结果。
````
