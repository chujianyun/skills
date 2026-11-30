> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 用量分析与请求日志

> 查看 Token 消耗、请求日志与性能指标，并按 Request ID 排查单次调用

前往[按量付费用量](https://platform.qianwenai.com/home/analytics/pay-as-you-go/usage)页面查看业务空间的用量和分析数据。页面包含**用量**和**日志**两个页签，日志页签也可通过[请求日志](https://platform.qianwenai.com/home/analytics/pay-as-you-go/request-logs)直接打开。

<Note>
  该页面仅展示按量付费产生的数据，不包含 Token Plan 等订阅套餐的用量。用量和日志都按**当前业务空间**隔离，在控制台左侧边栏的业务空间切换器中切换后，数据随之切换。费用详情请参考账单数据。
</Note>

## 用量

### 筛选条件

- **时间范围**：选择时间窗口（如近 7 天）。
- **模型**：筛选特定模型或查看所有模型。
- **API Keys**：筛选特定 API Key 的用量。
- **粒度**：选择聚合间隔（按天或按小时）。

### 指标

页面展示以下关键指标：

| 指标         | 说明             |
| ---------- | -------------- |
| **Token**  | Token 总消耗量     |
| **次数**     | API 请求总数       |
| **时长(秒)**  | 音视频等按时长计费的模型用量 |
| **字符**     | 按字符计费的模型用量     |
| **API 调用** | API 调用总数       |

此外还展示请求数、平均首包延迟、平均延迟和成功率的趋势图。下方表格按模型展示模型 Code、平均 TPM、平均 RPM、总请求数、成功请求数、平均成功率、平均首包耗时和平均延迟，支持导出。

## 请求日志

在[按量付费用量](https://platform.qianwenai.com/home/analytics/pay-as-you-go/usage)页面切换到**日志**页签，或直接打开[请求日志](https://platform.qianwenai.com/home/analytics/pay-as-you-go/request-logs)页面。页面展示近 **14 天**的按量付费请求调用日志。

### 筛选条件

- **时间范围**：选择查询的时间窗口。
- **模型**：筛选特定模型。
- **API Keys**：筛选特定 API Key 的请求，下拉项展示 API Key ID 及其描述。
- **请求来源**：区分 API 调用与网页端调用（如模型体验页面），精准定位流量来源。
- **状态**：按状态码区间筛选，可选**请求成功但用户主动中断（0）**、**成功（200）**、**用户行为导致的异常（4XX）**、**服务不可用（5XX）**。
- **Request ID**：精确搜索特定请求。

### 日志字段

| 字段         | 说明                         |
| ---------- | -------------------------- |
| Request ID | 请求唯一标识                     |
| 创建时间       | 请求发起时间                     |
| 模型         | 调用的模型                      |
| 请求来源       | API 调用或网页端调用               |
| API Key    | 发起请求使用的 API Key ID 与描述     |
| 用量         | 本次请求的 Token 消耗明细（全部/输出/输入） |
| 首包延迟       | 首个响应包的延迟（TTFT）             |
| 延迟         | 完整响应的总延迟                   |
| 状态         | HTTP 状态码                   |

### 请求详情

点击**详情**打开**请求详情**侧边面板。面板支持**列表**和 **Json** 两种展示形式：

- **列表**：Request ID、开始时间、模型、用量（全部/输出/输入 Token）、性能（首包延迟、总耗时、状态码）。
- **Json**：一条完整的请求记录，包含列表未展示的字段，详见下表。

| 字段                                    | 说明                                                                                              |
| ------------------------------------- | ----------------------------------------------------------------------------------------------- |
| `request_id`                          | 请求唯一标识                                                                                          |
| `start_time` / `start_unix_timestamp` | 请求开始时间（可读格式 / 毫秒时间戳）                                                                            |
| `model`                               | 调用的模型                                                                                           |
| `status_code`                         | HTTP 状态码                                                                                        |
| `duration`                            | 总耗时，单位毫秒                                                                                        |
| `first_output_duration`               | 首包延迟，单位毫秒                                                                                       |
| `usage`                               | Token 用量明细，含 `input_tokens`、`output_tokens`、`total_tokens`、`reasoning_tokens`、`cached_tokens` 等 |
| `workspace_id`                        | 请求所属的业务空间 ID，例如 `llm-xxxxxxxxxxxx`                                                              |
| `apikey_id`                           | 发起请求的 API Key ID                                                                                |
| `uid`                                 | 账号 ID                                                                                           |
| `client_ip`                           | 客户端 IP                                                                                          |
| `region`                              | 请求处理的地域                                                                                         |
| `source`                              | 请求来源，例如 `model` 表示 API 调用                                                                       |
| `channel`                             | 调用通道，默认 `default`                                                                               |
| `extras`                              | 协议与模型信息，含 `protocol`（如 `SSE`、`HTTP`）、`sub_protocol`、`model_type`、`encrypt`                      |

点击**导出**可下载日志文件。

### 日志不包含的内容

<Warning>
  请求日志只记录请求级元数据，**不记录也不展示 HTTP 请求头、请求体（Prompt、图片、音频等入参）和响应体（模型输出）**，详情中也不包含错误码和错误信息。如需排查参数错误或模型输出问题，请结合客户端返回的错误码与错误信息，以及应用侧的请求日志。
</Warning>

需要复现异常请求时，可以在应用侧自行记录以下信息后重试：

- 请求参数、请求体和响应内容（注意不要记录 API Key 等敏感信息）。
- SDK 调试日志：Python 可设置 `DASHSCOPE_LOGGING_LEVEL=debug`；HTTP 调用可使用 `curl -v` 或本地代理工具抓取请求。
- 响应返回的 Request ID，用于在请求日志中精确定位该次调用。

### 获取业务空间 ID

请求日志按业务空间隔离，`workspace_id` 只在**详情 > Json** 中展示。其他获取方式请参见[业务空间](/developer-guides/administration/workspace)。

### 提交工单时提供的信息

若日志中的信息不足以定位问题，可提交工单，并附上：

- Request ID
- 业务空间 ID（`workspace_id`）
- 地域（`region`）、模型和请求时间
- 状态码、客户端返回的错误码与错误信息
- 可复现的最小请求（脱敏后可复制的代码或请求体）

## 各模型类型的用量单位

| 类型        | 子类别                            | 单位          | 计费方式                                     |
| --------- | ------------------------------ | ----------- | ---------------------------------------- |
| **大语言模型** | 文本生成、深度思考、视觉理解                 | Token       | 按输入和输出 Token 数计费                         |
| **视觉模型**  | 图像生成                           | 张（数量）       | 按成功生成的图片数计费                              |
| **视觉模型**  | 视频生成                           | 秒           | 按成功生成的视频时长计费                             |
| **语音模型**  | TTS、实时 TTS、文件 ASR、实时 ASR、音视频翻译 | 秒、字符或 Token | 因模型而异——可能按音频时长、文本字符数或 Token 数计费          |
| **全模态模型** | 全模态、实时多模态                      | Token       | 文本按 Token 计费；其他模态（音频、图像、视频）按对应 Token 数计费 |
