> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 获取知识库监控数据

> 查询指定知识库的存储用量和 QPS 监控数据

<Warning>
  时间戳为**秒级**（不是毫秒），且必须以**字符串格式**传入（如 `"1780900000"`），不能传数字。
</Warning>

## OpenAPI

````yaml post /api/v1/indices/rag/index/monitor
openapi: 3.1.0
info:
  title: RAG 知识库管理 API — 获取监控数据
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/indices/rag/index/monitor:
    post:
      operationId: getIndexMonitor
      summary: 获取知识库监控数据
      description: 查询指定知识库在给定时间范围内的存储用量和 QPS 监控数据。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/GetIndexMonitorRequest"
            example:
              indexId: your_kb_id
              startTimestamp: "1780900000"
              endTimestamp: "1781000000"
      responses:
        "200":
          description: 查询成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/GetIndexMonitorResponse"
              example:
                code: Success
                status_code: 200
                data:
                  storageMonitorData: []
                  qpsMonitorData: []
                request_id: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
      x-codeSamples:
        - lang: bash
          label: cURL
          source: |-
            curl -X POST "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/monitor" \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H "Content-Type: application/json" \
              -d '{
                "indexId": "your_index_id",
                "startTimestamp": "1780900000",
                "endTimestamp": "1781000000"
              }'
        - lang: python
          label: Python
          source: |-
            import os
            import requests

            resp = requests.post(
                "https://maas.qianwenaiapi.com/api/v1/indices/rag/index/monitor",
                headers={
                    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
                    "Content-Type": "application/json",
                },
                json={
                    "indexId": "your_index_id",
                    "startTimestamp": "1780900000",
                    "endTimestamp": "1781000000",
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
    GetIndexMonitorRequest:
      type: object
      required:
        - indexId
        - startTimestamp
        - endTimestamp
      properties:
        indexId:
          type: string
          description: 知识库 ID。
        startTimestamp:
          type:
            - string
            - integer
          description: 查询起始时间，秒级 Unix 时间戳（不是毫秒），支持字符串或整数格式（如 `"1780900000"` 或 `1780900000`）。
        endTimestamp:
          type:
            - string
            - integer
          description: 查询结束时间，格式同 startTimestamp。结束时间最晚不超过起始时间 + 30 天。
    GetIndexMonitorResponse:
      type: object
      properties:
        code:
          type: string
          description: 响应码，成功时为 `Success`。
        status_code:
          type: integer
          description: HTTP 状态码。
        request_id:
          type: string
          description: 请求唯一标识，排查问题时请提供此 ID。
        data:
          type: object
          properties:
            pipelineCommercialType:
              type: string
              description: 知识库商业化类型，如 `standard`。
            storageMonitorData:
              type: object
              description: 存储用量监控数据。
              properties:
                indexStorageLimit:
                  type: number
                  description: 存储上限，单位 GB。
                indexStorageUsage:
                  type: number
                  description: 已用存储，单位 GB。
            qpsMonitorData:
              type: object
              description: QPS 监控数据。
              properties:
                peakQps:
                  type: integer
                  description: 统计区间内的峰值 QPS。
                totalRequests:
                  type: integer
                  description: 窗口内请求总数。
                avgQpsOfActiveSeconds:
                  type: number
                  description: 窗口内活跃秒的平均 QPS。
                monitorData:
                  type: array
                  description: 按时间窗口聚合的监控数据列表。
                  items:
                    type: object
                    properties:
                      windowRange:
                        type: integer
                        description: 窗口开始时间，Unix 时间戳（秒）。
                      windowRangeEnd:
                        type: integer
                        description: 窗口结束时间，Unix 时间戳（秒）。
                      peakQpsInWindowRange:
                        type: integer
                        description: 窗口内峰值 QPS。
                      totalRequests:
                        type: integer
                        description: 窗口内请求总数。
                      avgQpsOfActiveSeconds:
                        type: number
                        description: 窗口内活跃秒的平均 QPS。
                      successData:
                        type: object
                        properties:
                          peakQpsInWindowRange:
                            type: integer
                            description: 窗口内峰值 QPS。
                          totalRequests:
                            type: integer
                            description: 请求总数。
                          avgQpsOfActiveSeconds:
                            type: number
                            description: 活跃秒的平均 QPS。
                      limitData:
                        type: object
                        properties:
                          peakQpsInWindowRange:
                            type: integer
                            description: 窗口内峰值 QPS。
                          totalRequests:
                            type: integer
                            description: 请求总数。
                          avgQpsOfActiveSeconds:
                            type: number
                            description: 活跃秒的平均 QPS。
                      failData:
                        type: object
                        properties:
                          peakQpsInWindowRange:
                            type: integer
                            description: 窗口内峰值 QPS。
                          totalRequests:
                            type: integer
                            description: 请求总数。
                          avgQpsOfActiveSeconds:
                            type: number
                            description: 活跃秒的平均 QPS。
        success:
          type: boolean
          description: 请求是否成功。
        message:
          type: string
          description: 提示信息，成功时为 `success`。
        status:
          type: string
          description: 请求状态：`SUCCESS` 或 `FAILED`。
````
