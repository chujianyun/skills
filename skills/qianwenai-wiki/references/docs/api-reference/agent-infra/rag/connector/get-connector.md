> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 查询连接器

> 查询指定连接器的详细信息

<Note>
  `connectorId` 和 `connectorName` 至少需要传入一个。两者都传入时，以 `connectorId` 为准。
</Note>

## OpenAPI

````yaml post /api/v1/connector/dash/getConnector
openapi: 3.1.0
info:
  title: Connector 数据导入 API — 查询连接器
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/connector/dash/getConnector:
    post:
      operationId: getConnector
      summary: 查询连接器
      description: 查询指定连接器的详细信息。可通过连接器 ID 或名称查询，至少传入其中一个参数。
      parameters: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/GetConnectorRequest"
            example:
              connectorId: conn_abc123
      responses:
        "200":
          description: 查询成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/GetConnectorResponse"
              example:
                code: Success
                message: ""
                messageUnmodified: false
                requestId: xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
                data:
                  connectorId: conn_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx_xxxxxx
                  connectorName: 默认文件连接器
                  connectorType: FILE
                  connectorSubType: UNSTRUCTURED
                  description: 默认文件类型连接器
                  gmtCreate: 2026-03-16 16:13:26
                  gmtModified: 2026-03-16 16:13:26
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
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/connector/dash/getConnector" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "connectorId": "conn_abc123"
              }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/connector/dash/getConnector",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={"connectorId": "conn_abc123"},
            )
            print(resp.json())
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key，在控制台 [API Key 页面](https://platform.qianwenai.com/home/api-keys) 获取。
  schemas:
    GetConnectorRequest:
      type: object
      properties:
        connectorId:
          type: string
          description: 连接器 ID，与 connectorName 至少传入一个。
        connectorName:
          type: string
          description: 连接器名称，与 connectorId 至少传入一个。
          maxLength: 20
    GetConnectorResponse:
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
              description: 连接器 ID。
            connectorType:
              type: string
              description: 连接器类型，当前仅支持 FILE。
              enum:
                - FILE
            connectorName:
              type: string
              description: 连接器名称。
            description:
              type: string
              description: 连接器描述。
            connectorSubType:
              type: string
              description: 连接器子类型，如 `UNSTRUCTURED`。
            gmtCreate:
              type: string
              description: 创建时间，格式 `YYYY-MM-DD HH:mm:ss`。
            gmtModified:
              type: string
              description: 最后修改时间，格式 `YYYY-MM-DD HH:mm:ss`。
        status:
          type: integer
          description: 业务状态码。成功为 `200`，参数错误等失败场景为 `400`。注意失败时 HTTP 状态码仍为 200，需根据本字段与 `code` 判断结果。
````
