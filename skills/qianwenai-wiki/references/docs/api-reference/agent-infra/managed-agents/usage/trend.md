> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 查询用量趋势

> 按小时、UTC+8 自然日或自然月分页查询工作空间或 Agent 的用量趋势。

## 查询维度

`dimension` 仅支持小写 `workspace`、`agent`，不支持 `session`。`workspace` 维度不传 Agent 筛选参数，传入时返回 HTTP 400 / `invalid_parameter`；`agent` 维度的 `agent_id` 必须为非空单值。时间格式、粒度选择和区间对齐规则见 [查询用量汇总](/api-reference/agent-infra/managed-agents/usage/summary#时间范围与粒度)。

## 分页

将上一页返回的 `next_page_token` 原样传入 `page_token`。保持同一主账号、工作空间、维度、Agent、版本、原始起止时间、实际粒度及 `page_size`。起止时间按同一绝对时刻比较，等价时区写法可以互换；即使对齐后的 `query_range` 相同，也不能修改原始时间边界。

- 每个游标自生成起有效期为 15 分钟，有效期内可重试；重试同一游标不会延长其有效期。游标失效返回 HTTP 410 / `page_token_expired`，此时去掉 `page_token`，重新查询第一页。
- 分页单位是完整时间段，`page_size` 只限制时间段数量。一个时间段内的模型和工具明细一起返回；本页全部时间段的模型与工具明细项合计最多 100,000，汇总 `total` 不计入该上限。
- 只返回有汇总统计记录的时间段，不自动填充缺失时间段。已有记录的指标即使为 `0` 或 `null`，该时间段仍会返回。
- 首次查询没有记录时，返回 `points=[]`、`has_more=false`、`next_page_token=null`，仍保留实际 `query_range` 和 `granularity`。
- 分页期间统计数据可能继续更新，游标不锁定数据快照。续页从上一页最后一个时间段之后开始；后补到已翻过时间段的数据不会在后续页重复返回。需要刷新时从第一页重查，结果仍可能短暂命中缓存。

`data.query_range` 是整次查询对齐后的实际区间，各页保持一致，不是当前页的起止范围。`data_updated_at` 表示当前页返回用量记录中最近的已知更新时间，不同页的值可能不同。用量对象结构和空结果规则见 [查询用量汇总](/api-reference/agent-infra/managed-agents/usage/summary#用量对象)，错误码见[查询用量汇总](/api-reference/agent-infra/managed-agents/usage/summary#错误码)。

## OpenAPI

````yaml post /api/v1/agentstudio/usage/trend
openapi: 3.1.0
info:
  title: Agent Studio API — 查询用量趋势
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - BearerAuth: []
paths:
  /api/v1/agentstudio/usage/trend:
    post:
      operationId: getUsageTrend
      summary: 查询用量趋势
      description: 按小时、UTC+8 自然日或自然月查询工作空间或 Agent 的用量变化。每个时间段返回总量、模型明细和工具明细，结果按时间升序分页。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required:
                - dimension
                - time_range
              properties:
                dimension:
                  type: string
                  enum:
                    - workspace
                    - agent
                  description: 取值仅为小写 workspace、agent，区分大小写。不支持 session
                agent_id:
                  type: string
                  description: dimension=agent 时必填，指定一个 Agent；workspace 维度不传。必须为非空单值
                agent_version:
                  type:
                    - string
                    - "null"
                  description: 仅 dimension=agent 可用。不传或为 null 时合并全部版本；不能是空字符串或纯空白，按原始字符串精确匹配，不自动去除首尾空格
                time_range:
                  type: object
                  description: 查询时间范围。时间范围按 UTC+8 对齐
                  required:
                    - start_time
                    - end_time
                  properties:
                    start_time:
                      type: string
                      format: date-time
                      description: 带时区的秒级 RFC 3339 开始时间；秒可以非零，无需对齐整分钟，不接受小数秒
                    end_time:
                      type: string
                      format: date-time
                      description: 结束时间，格式同上，必须晚于开始时间
                granularity:
                  type: string
                  enum:
                    - hour
                    - day
                    - month
                  description: hour、day 或 month；不传时自动选择，不接受显式 null
                page_size:
                  type: integer
                  minimum: 1
                  maximum: 100
                  default: 100
                  description: 每页最多返回的时间段数量，取值 1～100，默认 100；不接受显式 null
                page_token:
                  type: string
                  description: 首次查询不传。续页原样传入上一页的 next_page_token，不解析或自行拼接；不接受显式 null、空字符串、纯空白或无效游标。游标自生成起有效期为 15 分钟，失效后返回 HTTP 410 / page_token_expired
            example:
              dimension: workspace
              time_range:
                start_time: 2026-11-02T10:15:30+08:00
                end_time: 2026-11-02T14:00:01+08:00
              granularity: hour
              page_size: 1
      responses:
        "200":
          description: 成功
          content:
            application/json:
              schema:
                type: object
                properties:
                  request_id:
                    type: string
                    description: 请求标识
                  data:
                    type: object
                    properties:
                      query_range:
                        description: 整次查询对齐后的实际区间，各页保持一致，不是当前页的起止范围
                        $ref: "#/components/schemas/QueryRange"
                      data_updated_at:
                        type:
                          - string
                          - "null"
                        description: 当前页返回用量记录中最近的已知更新时间，无记录或更新时间未知时为 null。不同页的值可能不同
                      granularity:
                        type: string
                        enum:
                          - hour
                          - day
                          - month
                        description: 实际使用的粒度
                      points:
                        type: array
                        description: 当前页的时间段列表，按 start_time 升序；无记录时为 []
                        items:
                          $ref: "#/components/schemas/UsagePoint"
                      has_more:
                        type: boolean
                        description: 是否还有下一页
                      next_page_token:
                        type:
                          - string
                          - "null"
                        description: 下一页游标。has_more=true 时为非空字符串；末页为 null
              example:
                request_id: req_trend_example
                data:
                  query_range:
                    start_time: 2026-11-02T10:00:00+08:00
                    end_time: 2026-11-02T15:00:00+08:00
                  data_updated_at: 2026-11-02T11:05:00+08:00
                  granularity: hour
                  points:
                    - start_time: 2026-11-02T10:00:00+08:00
                      end_time: 2026-11-02T11:00:00+08:00
                      usage:
                        total:
                          input_tokens:
                            value: 600
                            unit: tokens
                          output_tokens:
                            value: 120
                            unit: tokens
                          total_tokens:
                            value: 720
                            unit: tokens
                          cache_read_tokens:
                            value: 240
                            unit: tokens
                          cache_creation_tokens:
                            value: 60
                            unit: tokens
                          cache_hit_ratio:
                            value: 0.4
                            unit: ratio
                          model_call_count:
                            value: 3
                            unit: count
                          tool_call_count:
                            value: 2
                            unit: count
                          builtin_tool_call_count:
                            value: 0
                            unit: count
                          mcp_tool_call_count:
                            value: 2
                            unit: count
                          custom_tool_call_count:
                            value: 0
                            unit: count
                          turns:
                            value: 1
                            unit: count
                          steps:
                            value: 5
                            unit: count
                          interrupt_error_count:
                            value: 0
                            unit: count
                          model_failed_count:
                            value: 1
                            unit: count
                          tool_failed_count:
                            value: 1
                            unit: count
                          runtime_ms:
                            value: 36000
                            unit: ms
                        models:
                          - model_name: qwen-plus
                            usage:
                              input_tokens:
                                value: 600
                                unit: tokens
                              output_tokens:
                                value: 120
                                unit: tokens
                              total_tokens:
                                value: 720
                                unit: tokens
                              cache_read_tokens:
                                value: 240
                                unit: tokens
                              cache_creation_tokens:
                                value: 60
                                unit: tokens
                              cache_hit_ratio:
                                value: 0.4
                                unit: ratio
                              call_count:
                                value: 3
                                unit: count
                              failed_count:
                                value: 1
                                unit: count
                        tools:
                          - source: mcp
                            tool_name: web_search
                            usage:
                              call_count:
                                value: 2
                                unit: count
                              failed_count:
                                value: 1
                                unit: count
                  has_more: true
                  next_page_token: v1_0123456789abcdef0123456789abcdef
        "400":
          description: 参数不合法、游标不匹配或明细超过上限
          content:
            application/json:
              examples:
                invalid_parameter:
                  value:
                    type: error
                    error:
                      code: invalid_parameter
                      message: granularity is invalid.
                    request_id: req_xxx
                invalid_page_token:
                  value:
                    type: error
                    error:
                      code: invalid_page_token
                      message: page_token does not match the query.
                    request_id: req_xxx
                query_limit_exceeded:
                  value:
                    type: error
                    error:
                      code: query_limit_exceeded
                      message: The number of model and tool detail items exceeds 100000.
                    request_id: req_xxx
        "401":
          description: API Key 缺失或无效
          content:
            application/json:
              example:
                request_id: req_auth_error_example
                code: InvalidApiKey
                message: Invalid API-key provided.
        "403":
          description: 无权访问工作空间，或工作空间不存在
          content:
            application/json:
              example:
                request_id: req_auth_error_example
                code: Endpoint.AccessDenied
                message: Access denied to the workspace.
        "410":
          description: 分页游标已失效
          content:
            application/json:
              example:
                type: error
                error:
                  code: page_token_expired
                  message: page_token has expired; restart pagination from the first page.
                request_id: req_error_example
        "429":
          description: 请求频率超限
          content:
            application/json:
              example:
                type: error
                error:
                  code: rate_limit
                  message: Too many requests; retry later.
                request_id: req_xxx
        "500":
          description: 服务内部异常
          content:
            application/json:
              example:
                type: error
                error:
                  code: internal_error
                  message: Internal server error.
                request_id: req_xxx
        "503":
          description: 用量查询或分页服务暂不可用
          content:
            application/json:
              example:
                type: error
                error:
                  code: service_unavailable
                  message: The service is temporarily unavailable; retry later.
                request_id: req_xxx
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: DashScope API Key
  schemas:
    Metric:
      type: object
      description: 指标值与单位。指标未知时保留对象和单位，value 为 null；已知零用量返回 0。不要将 null 当作零
      required:
        - value
        - unit
      properties:
        value:
          type:
            - integer
            - number
            - "null"
          description: 指标值。tokens、count、ms 为整数，ratio 为小数
        unit:
          type: string
          enum:
            - tokens
            - count
            - ms
            - ratio
          description: 指标单位
    QueryRange:
      type: object
      description: 整次查询对齐后的实际区间，左闭右开。各页保持一致，不是当前页的起止范围
      properties:
        start_time:
          type: string
          description: 整次查询的开始时间，包含该时刻，使用 +08:00 时区
        end_time:
          type: string
          description: 整次查询的结束时间，不包含该时刻，使用 +08:00 时区
    UsageTotal:
      type: object
      description: 当前时间段的汇总指标
      properties:
        input_tokens:
          description: 模型输入 Token 数
          $ref: "#/components/schemas/Metric"
        output_tokens:
          description: 模型输出 Token 数
          $ref: "#/components/schemas/Metric"
        total_tokens:
          description: 输入与输出 Token 之和；任一项未知时为 null
          $ref: "#/components/schemas/Metric"
        cache_read_tokens:
          description: 从缓存读取的输入 Token 数
          $ref: "#/components/schemas/Metric"
        cache_creation_tokens:
          description: 创建缓存的输入 Token 数
          $ref: "#/components/schemas/Metric"
        cache_hit_ratio:
          description: cache_read_tokens / input_tokens。输入为 0、输入未知或缓存读取量未知时为 null；结果保留 8 位小数，四舍五入
          $ref: "#/components/schemas/Metric"
        model_call_count:
          description: 模型调用次数，按已记录的模型请求结束事件统计，包含成功和失败调用
          $ref: "#/components/schemas/Metric"
        tool_call_count:
          description: 工具调用次数，按调用开始统计，包含成功、失败和尚未结束的调用
          $ref: "#/components/schemas/Metric"
        builtin_tool_call_count:
          description: 内置工具调用次数
          $ref: "#/components/schemas/Metric"
        mcp_tool_call_count:
          description: MCP 工具调用次数
          $ref: "#/components/schemas/Metric"
        custom_tool_call_count:
          description: 自定义工具调用次数
          $ref: "#/components/schemas/Metric"
        turns:
          description: 交互轮数，按 role=user 的事件计数
          $ref: "#/components/schemas/Metric"
        steps:
          description: 执行步骤数，每次模型请求结束、每次工具调用开始各计一步
          $ref: "#/components/schemas/Metric"
        interrupt_error_count:
          description: 非模型、工具调用类的错误事件数；模型和工具调用失败分别计入对应失败数
          $ref: "#/components/schemas/Metric"
        model_failed_count:
          description: 模型调用失败次数
          $ref: "#/components/schemas/Metric"
        tool_failed_count:
          description: 已确认的工具调用失败次数
          $ref: "#/components/schemas/Metric"
        runtime_ms:
          description: 已结算运行片段的累计时长，尚未结算的运行片段暂不计入
          $ref: "#/components/schemas/Metric"
    ModelUsage:
      type: object
      description: 按模型名称分组的用量明细
      properties:
        model_name:
          type:
            - string
            - "null"
          description: 模型名称
        usage:
          type: object
          description: 当前模型的用量指标
          properties:
            input_tokens:
              description: 当前模型的输入 Token 数
              $ref: "#/components/schemas/Metric"
            output_tokens:
              description: 当前模型的输出 Token 数
              $ref: "#/components/schemas/Metric"
            total_tokens:
              description: 当前模型的输入与输出 Token 之和；任一项未知时为 null
              $ref: "#/components/schemas/Metric"
            cache_read_tokens:
              description: 当前模型的缓存读取 Token 数
              $ref: "#/components/schemas/Metric"
            cache_creation_tokens:
              description: 当前模型的缓存创建 Token 数
              $ref: "#/components/schemas/Metric"
            cache_hit_ratio:
              description: 当前模型的缓存命中率，计算规则与汇总相同
              $ref: "#/components/schemas/Metric"
            call_count:
              description: 当前模型的调用次数
              $ref: "#/components/schemas/Metric"
            failed_count:
              description: 当前模型的调用失败次数
              $ref: "#/components/schemas/Metric"
    ToolUsage:
      type: object
      description: 按工具来源和名称分组的用量明细；同名但来源不同的工具分别返回
      properties:
        source:
          type:
            - string
            - "null"
          description: 工具来源：builtin（内置工具）、mcp（MCP 工具）、custom（自定义工具）；未知时为 null
        tool_name:
          type:
            - string
            - "null"
          description: 工具名称
        usage:
          type: object
          description: 当前工具的用量指标。工具明细不包含 Token 或运行时长指标
          properties:
            call_count:
              description: 调用次数
              $ref: "#/components/schemas/Metric"
            failed_count:
              description: 已确认的调用失败次数
              $ref: "#/components/schemas/Metric"
    Usage:
      type: object
      description: 当前时间段的用量，包含 total、models、tools。total、models、tools 是同一范围的不同统计视图，不应将总量与明细重复相加
      properties:
        total:
          $ref: "#/components/schemas/UsageTotal"
        models:
          type: array
          description: 按模型名称分组的用量明细，无明细时为 []
          items:
            $ref: "#/components/schemas/ModelUsage"
        tools:
          type: array
          description: 按工具来源和名称分组的用量明细，无明细时为 []
          items:
            $ref: "#/components/schemas/ToolUsage"
    UsagePoint:
      type: object
      description: 一个时间段的用量
      properties:
        start_time:
          type: string
          description: 当前时间段的开始时间，包含该时刻，使用 +08:00 时区
        end_time:
          type: string
          description: 当前时间段的结束时间，不包含该时刻，使用 +08:00 时区
        usage:
          $ref: "#/components/schemas/Usage"
````
