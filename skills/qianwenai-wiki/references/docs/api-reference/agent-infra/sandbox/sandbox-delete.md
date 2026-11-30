> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 释放实例

> 释放指定实例，回收计算与网络资源

## OpenAPI

````yaml delete /api/v1/agentstudio/sandbox/sandboxes/{sandboxID}
openapi: 3.1.0
info:
  title: Sandbox API — 释放实例
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/sandbox/sandboxes/{sandboxID}:
    delete:
      operationId: deleteSandbox
      summary: 释放实例
      description: 释放指定实例，回收计算与网络资源。释放后实例不可恢复。兼容 E2B 释放实例协议，对应 SDK 的 kill()。
      parameters:
        - name: sandboxID
          in: path
          required: true
          schema:
            type: string
          description: 实例唯一 ID
      responses:
        "204":
          description: 释放成功，无响应体
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
````
