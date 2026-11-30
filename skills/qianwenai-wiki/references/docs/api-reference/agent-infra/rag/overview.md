> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# API 概览

> 了解知识库 API 的服务地址、协议约定、请求格式与限流规则

通过知识库 API，您可以以编程方式管理知识库、导入文档、执行检索以及调用知识问答服务。所有接口均通过 DashScope 网关提供服务。

<Note>
  调用 API 前，请先[获取 API Key](/api-reference/agent-infra/rag/authentication)。
</Note>

## 服务地址

所有接口使用统一的服务地址：

```
https://maas.qianwenaiapi.com
```

知识库 API 包含三组接口，路径前缀不同：

| 接口组   | 路径前缀                      | 说明                    |
| ----- | ------------------------- | --------------------- |
| 知识库管理 | `/api/v1/indices/`        | 知识库 CRUD、文档管理、切片管理、检索 |
| 数据导入  | `/api/v1/connector/dash/` | 类目管理、文件上传、连接器配置       |
| 知识问答  | `/api/v2/apps/knowledge/` | 知识问答服务（SSE 流式）        |

例如，检索接口的完整地址为：

```
https://maas.qianwenaiapi.com/api/v1/indices/rag/index/retrieve
```

## 协议约定

- 所有接口均通过 **HTTPS** 访问，不支持 HTTP。
- 请求体和响应体均为 **JSON** 格式，字符集 **UTF-8**。
- 知识库管理、文档管理、切片管理、检索、数据导入等接口统一使用 `POST` 方法；少数查询接口使用 `GET` 方法并通过 query string 传参，包括**查询知识库列表**、**查询文档列表**、**查询导入任务状态**。各接口的实际方法与参数位置以接口说明为准。

## 通用请求头

| Header          | 必填 | 说明                                                                                                                                        |
| --------------- | -- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `Authorization` | 是  | `Bearer <API-Key>`，在[API Key 页面](https://platform.qianwenai.com/home/api-keys)获取。详见[鉴权说明](/api-reference/agent-infra/rag/authentication)。 |
| `Content-Type`  | 是  | POST 请求为 `application/json`。                                                                                                              |

## 通用响应格式

所有接口返回统一的 JSON 结构。

**成功响应：**

```json
{
  "code": "Success",
  "status_code": 200,
  "data": { },
  "success": true,
  "message": "success",
  "request_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
}
```

**失败响应：**

```json
{
  "code": "Index.InvalidParameter",
  "status_code": 400,
  "message": "Required parameter(xxx) missing or invalid, please check the request parameters.",
  "request_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
}
```

排查问题时，请提供 `request_id`，以便技术支持快速定位。完整错误码见[错误码参考](/api-reference/agent-infra/rag/errors)。

## 分页

列表接口支持分页查询。不同接口的请求方法、参数命名与传参位置存在差异，调用时需注意区分：

| 适用接口     | 方法   | 页码参数                  | 每页条数        | 传参位置         |
| -------- | ---- | --------------------- | ----------- | ------------ |
| 查询知识库列表  | GET  | `page_number`（从 1 开始） | `page_size` | Query String |
| 查询文档列表   | GET  | `page_num`            | `page_size` | Query String |
| 查询切片列表   | POST | `page_num`            | `page_size` | Request Body |
| 查询文件详情列表 | POST | `pageNumber`（从 1 开始）  | `pageSize`  | Request Body |

<Note>
  查询知识库列表的分页参数必须通过 query string 传递（`page_number`、`page_size`，注意是 `page_number` 而非 `page_num`）；若放在请求体中，服务端会忽略并按默认值返回。
</Note>

## 限流

各接口设有请求频率限制，超出时返回 HTTP `429`。完整的限流规则见[限流说明](/api-reference/agent-infra/rag/rate-limits)。
