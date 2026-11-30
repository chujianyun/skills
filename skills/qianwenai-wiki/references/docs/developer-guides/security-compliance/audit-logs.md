> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 审计与访问日志

> 追踪 API 使用情况，满足合规要求

千问AI平台通过用量分析、请求日志和限流提额页面提供用量追踪功能，帮助您监控 API 消耗、排查异常并满足合规报告需求。

## 用量分析

[按量付费用量](https://platform.qianwenai.com/home/analytics/pay-as-you-go/usage)页面展示业务空间的汇总用量指标：

- **Token**：输入和输出 Token 总量的变化趋势，可切换查看**次数**、**时长(秒)**、**字符**和 **API 调用**。
- **总请求数**：按模型和时间段统计的 API 调用量。
- **平均首包耗时**：首个响应包的平均延迟。
- **平均延迟**：完整响应的平均延迟。
- **平均成功率**：成功请求数占总请求数的比例。

支持按时间范围、模型和 API Key 筛选，并可切换按天/按小时粒度。页面还展示各模型的运行指标，包括平均 TPM、平均 RPM、总请求数、成功请求数、平均成功率、平均首包耗时和平均延迟。

## 请求日志

[请求日志](https://platform.qianwenai.com/home/analytics/pay-as-you-go/request-logs)页签提供请求级别的调用记录，包含每次请求的 Request ID、时间、模型、Token 用量、首包延迟、延迟和状态码，保留近 **14 天**。数据按当前业务空间隔离，仅覆盖按量付费请求。

请求日志只记录请求级元数据，**不包含 Prompt、响应内容、HTTP 请求头和请求体**。如需查看单次调用的详细记录和 Json 字段，请参见[用量分析与请求日志](/developer-guides/integrations/mlops-observability#请求日志)。

## 限流提额

[限流提额](https://platform.qianwenai.com/home/settings/rate-limit)页面用于管理频率限制提升申请和查看历史记录。

## 了解更多

- [用量分析与请求日志](/developer-guides/integrations/mlops-observability)：用量分析和请求日志的详细使用指南。
- [数据安全](/developer-guides/security-compliance/data-security)：加密、API Key 和内容审核。
- [限流](/developer-guides/administration/rate-limits)：了解和管理 API 限流。
