> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 错误码

> API 业务错误码与处理建议

本页列出知识检索、知识问答和 Agent 列表的常见业务错误。具体响应结构与触发条件以对应接口为准，不要将所有接口都按 `error.code` 嵌套结构解析。

知识检索失败响应示例：

```json
{
  "success": false,
  "status": "ERROR",
  "status_code": 400,
  "code": "InvalidParameter",
  "message": "Required parameter(query) missing or invalid, please check the request parameters.",
  "request_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
}
```

始终检查 `success`，并结合 `code` 与 `message` 定位。下表的 `status_code` 是响应体业务状态码，不是传输层 HTTP 状态码。动态标识及下标为示例，以实际响应为准。

## 参数与服务错误

| code                    | status\_code | 场景示例                                    | message                                                                                                     |
| ----------------------- | ------------ | --------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| `InvalidParameter`      | 400          | `agent_id` 与 `pipeline_id_list` 均未提供有效值 | `Agent application not found.`                                                                              |
| `InvalidParameter`      | 400          | Agent 列表 `agent_scene` 缺失               | `Required parameter(agent_scene is empty error) missing or invalid, please check the request parameters.`   |
| `InvalidParameter`      | 400          | Agent 列表 `agent_scene` 取值非法             | `Required parameter(agent_scene is invalid error) missing or invalid, please check the request parameters.` |
| `RagAgentGroupNotExist` | 400          | 服务不存在，或将知识库 ID 作为 `agent_id`            | `Agent application not found.`                                                                              |
| `RagAgentNotExist`      | 400          | 未指定版本，且服务未发布                            | `Agent application not published.`                                                                          |
| `RagAgentNotExist`      | 400          | 指定的服务版本不存在                              | `Agent application not found.`                                                                              |
| `InvalidApiKey`         | 401          | API Key 无效或缺失                           | `Invalid API-key provided.`                                                                                 |

## HTTP 状态与重试

HTTP 状态描述传输层结果，不能替代业务结果判定。先检查业务 `code` 与 `message`，再决定是否重试。

| 错误类型         | 处理建议                                    |
| ------------ | --------------------------------------- |
| 参数错误、鉴权或权限失败 | 修正参数、凭证或权限后重试，不自动重试                     |
| 资源不存在或配置错误   | 核对资源和配置；即使业务 `status_code` 为 500，也先修复原因 |
| HTTP 429 限流  | 有 `Retry-After` 时按其指示等待，否则退避重试          |
| 临时服务异常       | 建议 1s、2s、4s 加随机抖动，最多重试 3 次；持续失败联系支持     |
| 超时或连接中断      | 只读请求可退避重试；写请求先确认是否已执行成功，避免重复操作          |

排查问题或联系支持时，请提供 `request_id`。其他接口错误见对应接口页面，可从[查询知识库列表](/api-reference/agent-infra/rag/kb/list-indices)开始。
