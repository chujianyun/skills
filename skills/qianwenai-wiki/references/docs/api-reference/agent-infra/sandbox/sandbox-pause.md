> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 暂停实例

> 暂停实例，保留文件系统与内存状态

## OpenAPI

````yaml post /api/v1/agentstudio/sandbox/sandboxes/{sandboxID}/pause
openapi: 3.1.0
info:
  title: Sandbox API — 暂停实例
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sandbox/sandboxes/{sandboxID}/pause:
    post:
      operationId: pauseSandbox
      summary: 暂停实例
      description: 暂停指定实例，保留文件系统与内存状态。再次连接实例时自动恢复。兼容 E2B 暂停实例协议，对应 SDK 的 pause()。
      parameters:
        - name: sandboxID
          in: path
          required: true
          schema:
            type: string
          description: 实例唯一 ID
      responses:
        "204":
          description: 暂停成功，无响应体
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
````
