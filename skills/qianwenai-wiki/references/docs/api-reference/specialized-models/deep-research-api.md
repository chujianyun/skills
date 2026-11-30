> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-Deep-Research API 参考

> Qwen-Deep-Research 深入研究模型的输入与输出参数说明

<Note>
  - 模型当前仅支持通过 DashScope SDK（Python）和 HTTP API 调用，暂不支持 Java SDK 与 OpenAI 兼容接口。
  - 如需通过 HTTP 实现流式输出，请添加 `X-DashScope-SSE: enable` 请求头。
</Note>

## 调用流程

Qwen-Deep-Research 采用两步式调用流程：

1. **反问确认**：发送用户研究主题，模型返回澄清式问题帮助聚焦方向。
2. **深入研究**：将原始问题、模型反问、用户回答作为多轮对话发送，模型执行深度搜索并生成研究报告。

设置 `parameters.enable_feedback` 为 `false` 可跳过第一步，直接进入研究流程。

## 请求体 <span id="2a1c410015otp" />

<strong>model</strong>`string`<strong>（必选）</strong>

模型名称。支持的模型：`qwen-deep-research`、`qwen-deep-research-2025-12-15`。

<strong>input.messages</strong>`array`<strong>（必选）</strong>

传递给大模型的上下文，按对话顺序排列。

<Accordion title="消息类型" defaultOpen>
  User Message`object`<strong>（必选）</strong>

  用户消息，用于向模型传递问题、指令或上下文。在 Qwen-Deep-Research 的两阶段调用流程中，用户消息起到不同作用：

  - <strong>第一步（模型反问确认）</strong>：用户消息用于发起初始的研究请求，提出一个较为宽泛的研究主题。
  - <strong>第二步（深入研究）</strong>：用户消息用于回答模型提出的澄清式问题，帮助模型聚焦研究方向，进行更具针对性的深入分析。

  <Accordion title="属性">
    <strong>content</strong>`string`<strong>（必选）</strong>

    消息内容。

    <strong>role</strong>`string`<strong>（必选）</strong>

    系统消息的角色，固定为user。
  </Accordion>

  Assistant Message `object`（可选）

  模型对用户消息的回复。在第二步（深入研究）的API调用中，此参数用以传入模型在第一步（反问确认）中返回的澄清式问题，作为对话历史的一部分，从而引导模型进行更具针对性的分析。

  <strong>content</strong>`string`（可选）

  消息内容。

  <strong>role</strong>`string`<strong>（必选）</strong>

  固定为`assistant`。
</Accordion>

<strong>output\_format</strong>`string`（可选）

指定输出研究报告的格式和详细程度。支持以下取值：

- `model_detailed_report`（默认） 生成一份结构完整、内容详尽的深度研究报告，篇幅约6000 Token，适合需要全面深入分析的场景。
- `model_summary_report` 生成一份核心观点突出、内容精炼的摘要式研究报告，篇幅约1500-2000 Token，适合快速了解关键信息和结论的场景。

## 响应对象 <span id="0e1c44902ea1e" />

<strong>status\_code</strong>`string`

本次请求的状态码。200 表示请求成功，否则表示请求失败。

> 调用失败会抛出异常，异常信息为<strong>status\_code</strong>和<strong>message</strong>的内容。

<strong>request\_id</strong>`string`

本次调用的唯一标识符。

<strong>code</strong>`string`

错误码，调用成功时为空值。

> 只有Python SDK返回该参数。

<strong>message</strong> `string`

错误提示信息，调用成功时为空值。

<strong>output</strong>`object`

调用结果信息。

<Accordion title="属性">
  <strong>text</strong>`string`

  该参数当前固定为`null`。

  <strong>finish\_reason</strong>`string`

  模型结束生成的原因。有以下情况：

  - 正在生成时为`null`；
  - 模型输出自然结束为`stop`；
  - 因生成长度过长而结束为`length`

  <strong>choices</strong>`array`

  模型的输出信息。

  <Accordion title="属性">
    <strong>finish\_reason</strong>`string`

    有以下情况：

    - 正在生成时为`null`；
    - 因模型输出自然结束为`stop`；
    - 因生成长度过长而结束为`length`
  </Accordion>

  <strong>message</strong>`object`

  模型输出的消息对象。

  <Accordion title="属性">
    <strong>属性</strong>

    <strong>phase</strong>`string`

    当前所处阶段，其中包含：

    - answer：反问确认与回答阶段;
    - ResearchPlanning：研究规划阶段
    - WebResearch：网络搜索阶段
    - KeepAlive：连接保持阶段

    <strong>role</strong>`string`

    输出消息的角色，固定为`assistant`。

    <strong>content</strong>`string`

    模型的输出内容。

    <strong>extra</strong> `array`

    模型获取的网络搜索与参考信息。

    <strong>deep\_research</strong>`object`

    仅在`answer`与`WebResearch`阶段包含获取的网络搜索与参考信息，其余阶段均为null。

    <strong>research</strong>`object`

    模型的研究过程与内容信息。

    <Accordion title="属性">
      <strong>researchGoal</strong>`string`

      研究目标。

      <strong>query</strong>`string`

      研究过程中的搜索内容。

      <strong>id</strong>`integer`

      搜索的轮数\*，\*取值范围 \[1-15]。

      <strong>learningMap</strong>`object`

      从调用工具总结获取到的内容，和调用工具相关联。

      <strong>references</strong>`object`

      模型生成答案所引用的内容，仅回答阶段包含此参数。

      <Accordion title="属性">
        <strong>icon</strong> `string`

        参考内容URL的网页图标链接。

        <strong>index\_number</strong> `integer`

        参考内容的索引。

        <strong>description</strong>`string`

        参考内容的简介。

        <strong>title</strong>`string`

        参考内容的网页标题。

        <strong>url</strong> `string`

        参考内容的网页URL。
      </Accordion>

      <strong>webSites</strong>`object`

      模型研究过程中所参考的内容，仅网络搜索阶段包含此参数。

      <Accordion title="属性">
        <strong>icon</strong> `string`

        参考内容URL的网页图标链接。

        <strong>index\_number</strong> `integer`

        参考内容的索引。

        <strong>description</strong>`string`

        参考内容的简介。

        <strong>title</strong>`string`

        参考内容的网页标题。

        <strong>url</strong> `string`

        参考内容的网页URL。
      </Accordion>
    </Accordion>

    <strong>status</strong>`string`

    模型输出过程中不同阶段的状态：

    - typing：正在生成该阶段内容。
    - finished：阶段已完成。
    - streamingQueries：正在生成研究目标和搜索查询
    - streamingWebResult：正在执行搜索、网页阅读和代码执行
    - WebResultFinished：网络搜索阶段完成
  </Accordion>

  <strong>finished</strong>`boolean`

  标识模型的内容流式输出是否已全部完成。有以下情况：

  - 内容仍在持续输出中为`false`；
  - 内容已全部输出完毕，当前为最后一个响应为`true`

  <strong>finished\_reason</strong> `string`

  标识模型的内容流式输出结束的原因。有以下情况：

  - 正在生成时为`null`；
  - 模型内容流式输出自然结束为`stop`
</Accordion>

<strong>usage</strong>`object`

本次请求使用的Token信息。

<Accordion title="属性">
  <strong>input\_tokens</strong> `integer`

  输入 Token 数。

  <strong>output\_tokens</strong> `integer`

  输出 Token 数。
</Accordion>

## 流式响应阶段

通过 `X-DashScope-SSE: enable` 请求头启用流式输出后，响应按以下阶段依次返回：

<CodeGroup>
  ```json 研究规划阶段
  {
    "output": {
      "message": {
        "phase": "ResearchPlanning",
        "role": "assistant",
        "content": "",
        "extra": { "deep_research": {} },
        "status": "typing"
      },
      "fininshed": false,
      "fininshed_reason": "null"
    },
    "usage": { "input_tokens": 694, "output_tokens": 0 }
  }
  ```

  ```json 网络搜索阶段
  {
    "output": {
      "message": {
        "phase": "WebResearch",
        "role": "assistant",
        "content": "",
        "extra": {
          "deep_research": {
            "query": {
              "researchGoal": "通过查找相关资料...",
              "query": "人工智能 教育 应用",
              "id": 1
            }
          }
        },
        "status": "streamingThinking"
      },
      "fininshed": false,
      "fininshed_reason": "null"
    },
    "usage": { "input_tokens": 694, "output_tokens": 0 }
  }
  ```

  ```json 连接保持阶段
  {
    "output": {
      "message": {
        "phase": "KeepAlive",
        "role": "assistant",
        "content": "",
        "extra": { "deep_research": {} },
        "status": "typing"
      },
      "fininshed": false,
      "fininshed_reason": "null"
    },
    "usage": { "input_tokens": 694, "output_tokens": 0 }
  }
  ```

  ```json 回答阶段
  {
    "output": {
      "message": {
        "phase": "answer",
        "role": "assistant",
        "content": "根据研究分析，人工智能在教育领域...",
        "extra": {
          "deep_research": {
            "references": [
              {
                "icon": "",
                "index_number": 1,
                "description": "AI 在个性化学习中的应用研究",
                "title": "人工智能与教育变革",
                "url": "https://example.com/ai-education"
              }
            ]
          }
        },
        "status": "typing"
      },
      "fininshed": false,
      "fininshed_reason": "null"
    },
    "usage": { "input_tokens": 694, "output_tokens": 128 }
  }
  ```
</CodeGroup>

## 模型版本差异

| 特性                    | qwen-deep-research                        | qwen-deep-research-2025-12-15 |
| --------------------- | ----------------------------------------- | ----------------------------- |
| `enable_feedback`     | 支持                                        | 支持                            |
| `research_tools`（MCP） | 不支持                                       | 支持                            |
| WebResearch 阶段 status | `streamingQueries` / `streamingWebResult` | `streamingThinking`（合并了前两者）   |
