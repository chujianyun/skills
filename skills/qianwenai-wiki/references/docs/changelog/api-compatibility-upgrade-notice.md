> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# API 兼容性升级

> 千问AI平台 API 兼容性升级记录，持续更新请求参数、响应结构及接口行为调整。

为提升协议兼容性，千问AI平台将持续升级 API 的请求参数、响应结构和接口行为。以下按公告更新日期记录升级内容。

## 2026 年 11 月 2 日

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "20%" }} />

    <col style={{ width: "25%" }} />

    <col style={{ width: "55%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>升级点</th>
      <th style={{ verticalAlign: "top" }}>涉及 API</th>
      <th style={{ verticalAlign: "top" }}>说明</th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `max_tokens` 行为调整，对齐 OpenAI 最新协议
      </td>

      <td style={{ verticalAlign: "top" }}>
        [OpenAI Chat Completions API](/api-reference/chat/openai-chat)、[DashScope API](/api-reference/chat/dashscope)
      </td>

      <td style={{ verticalAlign: "top" }}>
        - **升级前**：限制范围随模型及 `thinking_budget` 设置而异，可能仅包含最终回答，也可能包含思考与回答。
        - **升级后**：自 `qwen4-max-preview` / `qwen4-max` 起，Qwen 系列新模型的 `max_tokens` 等效于 `max_completion_tokens`，限制思考内容与最终回答的 Token 总量；`max_completion_tokens` 含义不变。开启思考时，思考内容占用同一输出预算。`qwen4-max-preview` 之前的存量模型行为不变。
      </td>
    </tr>
  </tbody>
</table>
