> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 限流说明

> 记忆库 API 的请求频率限制

记忆库 API 的限流为千问AI平台账号级别。

| API 接口         | 限流             |
| -------------- | -------------- |
| 全部接口           | 总计不超过 3000 QPM |
| 事实记忆 add 接口    | 120 QPM        |
| 事实记忆 search 接口 | 300 QPM        |

超出限流时返回 HTTP `429`，建议使用退避重试策略。

如需扩容限流额度，请[提交工单](https://platform.qianwenai.com/home/support/list)申请。

<Tip>
  计费规则参见[计费说明](/agent-infra/memory/reference/billing)。
</Tip>
