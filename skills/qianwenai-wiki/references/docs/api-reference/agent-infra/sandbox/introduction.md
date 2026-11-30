> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# API 总览与认证

> Sandbox API 兼容 E2B 协议，提供沙箱实例的生命周期管理与模版管理能力，通过千问AI平台 AI 网关转发。

Sandbox API 兼容 [E2B](https://e2b.dev/docs) 协议，提供沙箱实例的生命周期管理与模版管理能力。管控面请求经千问AI平台 AI 网关转发。

## 前提条件

1. **开通千问AI平台并创建 API Key**：通过 [API Key 页面](https://platform.qianwenai.com/home/api-keys)获取。

## Endpoint

API 基地址如下：

```text
https://maas.qianwenaiapi.com/api/v1/agentstudio/sandbox
```

## 鉴权

全部请求通过 HTTP Header 携带千问AI平台 API Key：

```text
Authorization: Bearer <your-api-key>
```

使用 E2B SDK 时，SDK 必填的 `X-API-Key` / `api_key` 仅用于满足 E2B 协议格式，千问AI平台侧不使用它做业务鉴权。推荐填写 `e2b_${ALIYUN_UID}`。

<Note>
  兼容 E2B 协议的接口返回体贴近 E2B 原生响应结构，不封装为千问AI平台统一 `Result<T>` 结构。
</Note>

## 可用 API

### 实例管理

| **能力** | **方法**   | **路径**                           |
| ------ | -------- | -------------------------------- |
| 创建实例   | `POST`   | `/sandboxes`                     |
| 列举实例   | `GET`    | `/v2/sandboxes`                  |
| 获取实例   | `GET`    | `/sandboxes/{sandboxID}`         |
| 连接实例   | `POST`   | `/sandboxes/{sandboxID}/connect` |
| 暂停实例   | `POST`   | `/sandboxes/{sandboxID}/pause`   |
| 恢复实例   | `POST`   | `/sandboxes/{sandboxID}/resume`  |
| 释放实例   | `DELETE` | `/sandboxes/{sandboxID}`         |

### 模版管理

| **能力** | **方法**   | **路径**                                              |
| ------ | -------- | --------------------------------------------------- |
| 创建模版   | `POST`   | `/v3/templates`                                     |
| 列举模版   | `GET`    | `/v2/templates`                                     |
| 获取模版   | `GET`    | `/templates/{templateCode}`                         |
| 更新模版   | `PUT`    | `/templates/{templateCode}`                         |
| 获取构建状态 | `GET`    | `/templates/{templateCode}/builds/{buildID}/status` |
| 删除模版   | `DELETE` | `/templates/{templateCode}`                         |

## 错误响应

调用出错时，接口返回的错误响应如下：

```json
{
  "code": 100004,
  "message": "参数缺失",
  "requestID": "request-id"
}
```

常见 HTTP 状态码含义如下：

| HTTP 状态码 | 说明               |
| -------- | ---------------- |
| 400      | 参数缺失、格式错误、超出取值范围 |
| 401      | API Key 无效       |
| 404      | 模版或实例不存在         |
| 409      | 当前资源状态不允许执行该操作   |
| 500      | 服务内部异常           |
| 501      | 当前版本暂不支持         |

## E2B 官方参考

Sandbox 当前对外提供兼容 E2B 协议的 HTTP API。各接口的方法、路径与响应结构贴近 E2B 官方定义，除更新模版为千问AI平台自定义协议外，其余接口的通用字段与语义可参阅 E2B 官方 API 文档：

- [E2B API Reference](https://docs.e2b.dev/api-reference)

<Note>
  本文仅列出千问AI平台侧已支持的接口与千问AI平台扩展字段。千问AI平台侧的鉴权、Endpoint 与扩展配置以本文为准；通用协议字段可对照 E2B 官方文档理解。
</Note>

## SDK

除直接调用 REST 接口外，还可通过 E2B 官方 SDK 接入。详见[实例管理与使用](/agent-infra/sandbox/sdk)。
