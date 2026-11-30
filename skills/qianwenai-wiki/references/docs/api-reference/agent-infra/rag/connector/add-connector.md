> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 新增连接器

> 创建新的数据连接器，用于管理数据导入来源

<Note>
  当前 `connectorType` 仅支持 `FILE` 类型。`storeType` 为 `CUSTOM` 时需要额外传入 `regionId` 和 `bucketName`。
</Note>

## OpenAPI

````yaml post /api/v1/connector/dash/addConnector
openapi: 3.1.0
info:
  title: Connector 数据导入 API — 新增连接器
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/connector/dash/addConnector:
    post:
      operationId: addConnector
      summary: 新增连接器
      description: 创建新的数据连接器，用于管理数据导入来源。
      parameters: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/AddConnectorRequest"
            example:
              connectorType: FILE
              connectorName: 产品文档连接器
              description: 用于导入产品文档的文件连接器
              fileConnectorConfig:
                storeType: PLATFORM
      responses:
        "200":
          description: 创建成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/AddConnectorResponse"
              example:
                code: Success
                status_code: 200
                data:
                  connectorId: conn_abc123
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
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/connector/dash/addConnector" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "connectorType": "FILE",
                "connectorName": "产品文档连接器",
                "description": "用于导入产品文档的文件连接器",
                "fileConnectorConfig": {
                  "storeType": "PLATFORM"
                }
              }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/connector/dash/addConnector",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={
                    "connectorType": "FILE",
                    "connectorName": "产品文档连接器",
                    "description": "用于导入产品文档的文件连接器",
                    "fileConnectorConfig": {
                        "storeType": "PLATFORM",
                    },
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
    AddConnectorRequest:
      type: object
      required:
        - connectorType
        - connectorName
        - description
        - fileConnectorConfig
      properties:
        connectorType:
          type: string
          description: 连接器类型，当前仅支持 `FILE`。
          enum:
            - FILE
        connectorName:
          type: string
          description: 连接器名称。
          minLength: 1
          maxLength: 20
        description:
          type: string
          description: 连接器描述信息。
          minLength: 1
          maxLength: 200
        fileConnectorConfig:
          type: object
          description: 文件连接器配置。
          required:
            - storeType
          properties:
            storeType:
              type: string
              description: 存储类型：`PLATFORM`（平台托管）或 `CUSTOM`（自定义 OSS）。
              enum:
                - PLATFORM
                - CUSTOM
            regionId:
              type: string
              description: OSS 地域 ID，当 storeType 为 `CUSTOM` 时需要。
            bucketName:
              type: string
              description: OSS Bucket 名称，当 storeType 为 `CUSTOM` 时需要。
    AddConnectorResponse:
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
            connectorId:
              type: string
              description: 新创建的连接器 ID。
        status:
          type: integer
          description: 业务状态码。成功为 `200`，参数错误等失败场景为 `400`。注意失败时 HTTP 状态码仍为 200，需根据本字段与 `code` 判断结果。
````
