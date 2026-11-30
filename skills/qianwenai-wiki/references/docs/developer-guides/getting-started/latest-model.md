> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 最新模型：Qwen4-Max

> 了解 Qwen4-Max 在编程、专业办公、长周期智能体与科学探索中的能力，以及模型规格、接入方式、显式缓存和思维链摘要功能。

Qwen4-Max 是 Qwen4 系列的首款模型，融合推理、原生视觉理解与长程任务执行能力，面向编程、专业办公、设计和科学探索等场景。模型可以结合工具执行与反馈验证推进复杂任务，将目标转化为可审阅的交付成果。

Model ID：`qwen4-max`

## 核心亮点

**编程与工程设计** — 将图纸理解、代码生成与专业工具调用串联起来。发布博客展示了 Unreal Engine 游戏开发、从二维布局构建三维产线，以及根据仿真反馈迭代加工方案等案例。

**专业办公** — 从资料整理、证据检索到分析与交付形成完整流程。金融投研案例交付了可追溯的 Excel 底稿和可编辑的 PPT 报告；法律尽调案例完成底稿归类、多源交叉核验与附引用的报告编制。

**长周期任务与持续交付** — 在长程任务中持续规划与迭代。结合 [Qwen Live Delivery 插件](https://github.com/QwenLM/Qwen-Live-Delivery-Plugin)，智能体可先交付可用首版，再逐版更新，用户能够依据阶段性成果评估进展、调整方向。

**科学探索** — 将文献研究、专业工具与实验反馈结合起来。博客展示了通过一体化实验平台设计、合成并验证新型冷却液分子的过程，以及通过计算评估优化候选药物、为后续湿实验验证提供研究方向的案例。

以上案例与完整评测数据详见[发布博客](https://qwen.ai/blog?id=qwen4-max)。

## 模型能力与规格

| 能力                                                                  | 支持 | 能力                                                           | 支持  |
| ------------------------------------------------------------------- | -- | ------------------------------------------------------------ | --- |
| [文本生成](/developer-guides/getting-started/text-generation-models)    | ✓  | [深度思考](/developer-guides/text-generation/thinking)           | ✓   |
| [函数调用](/developer-guides/tool-calling/function-calling)             | ✓  | [结构化输出](/developer-guides/text-generation/structured-output) | ✓   |
| [图像理解](/developer-guides/multimodal/vision)                         | ✓  | [视频理解](/developer-guides/multimodal/vision)                  | ✓   |
| [显式缓存（Qwen4）](/developer-guides/run-and-scale/explicit-cache-qwen4) | ✓  | [思维链摘要与加密](/developer-guides/text-generation/cot-summary)    | ✓   |
| [联网搜索](/developer-guides/tool-calling/web-search)                   | ✓  | [PDF 理解](/developer-guides/tool-calling/pdf-understanding)   | ✓   |
| [代码解释器](/developer-guides/tool-calling/code-interpreter)            | ✓  | [网页抓取](/developer-guides/tool-calling/web-scraping)          | ✓   |
| [以文搜图](/developer-guides/tool-calling/image-search)                 | ✓  | [以图搜图](/developer-guides/tool-calling/image-search)          | ✓   |
| [MCP](/developer-guides/tool-calling/mcp)                           | ✓  | [批量推理](/developer-guides/text-generation/batch)              | 不支持 |

还支持流式输出、并行工具调用、前缀补全与隐式缓存。

| 参数                  | 值               | 参数            | 值             |
| ------------------- | --------------- | ------------- | ------------- |
| 上下文长度               | 1,000,000 Token | 最大输出长度（非思考模式） | 131,072 Token |
| 最大输入长度（非思考模式）       | 991,808 Token   | 最大输入长度（思考模式）  | 983,616 Token |
| 思考与最终回答的最大 Token 总数 | 262,144 Token   | 默认思考预算        | 131,072 Token |

不支持模型调优或模型部署。价格与限流详见[计费说明](/developer-guides/getting-started/pricing#qwen4-max-pricing)和[限流](/developer-guides/administration/rate-limits)。按量付费调用提供 100 万 Token 免费额度，与 Token Plan Credits 独立，领取条件与有效期见[免费额度](/resources/free-quota)。

## 快速接入

[获取 API Key](/api-reference/preparation/api-key)，配置环境变量 `DASHSCOPE_API_KEY`，并安装所用语言的 OpenAI SDK。以下示例通过按量付费的 [Chat Completions API](/api-reference/chat/openai-chat) 调用模型；Token Plan 的专属凭证与端点见 [Token Plan](/token-plan/overview)。

<CodeGroup>
  ```python Python
  import os
  from openai import OpenAI

  client = OpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://maas.qianwenaiapi.com/compatible-mode/v1"
  )

  response = client.chat.completions.create(
    model="qwen4-max",
    messages=[
      {"role": "user", "content": "给出一个按阶段交付的项目计划，每个阶段列出目标、验收标准和交付产物。"}
    ]
  )
  print(response.choices[0].message.content)
  ```

  ```javascript Node.js
  import OpenAI from "openai";

  const client = new OpenAI({
    apiKey: process.env.DASHSCOPE_API_KEY,
    baseURL: "https://maas.qianwenaiapi.com/compatible-mode/v1"
  });

  const response = await client.chat.completions.create({
    model: "qwen4-max",
    messages: [
      { role: "user", content: "给出一个按阶段交付的项目计划，每个阶段列出目标、验收标准和交付产物。" }
    ]
  });
  console.log(response.choices[0].message.content);
  ```

  ```bash curl
  curl -X POST https://maas.qianwenaiapi.com/compatible-mode/v1/chat/completions \
    -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{
      "model": "qwen4-max",
      "messages": [
        {"role": "user", "content": "给出一个按阶段交付的项目计划，每个阶段列出目标、验收标准和交付产物。"}
      ]
    }'
  ```
</CodeGroup>

也可使用 [Responses](/api-reference/chat/openai-responses)、[Anthropic Messages](/api-reference/chat/anthropic) 或 [DashScope](/api-reference/chat/dashscope)。Qwen4-Max 使用 DashScope 多模态端点，即使仅输入文本也不使用文本端点。

## 使用说明

### 深度思考与工具调用

默认开启思考模式，使用 `reasoning_effort=high` 和 `thinking_budget=131072`。可选 `low`、`high`、`xhigh` 三档思考强度；在 Chat Completions 中设置 `enable_thinking=false` 可关闭思考。`max_completion_tokens` 限制思考与最终回答的总长度：思考模式上限为 262,144 Token，非思考模式为 131,072 Token。

`preserve_thinking` 默认开启，多轮工具调用时需保留历史 assistant 消息及其思考内容。详见[思考模式](/developer-guides/text-generation/thinking)和[函数调用](/developer-guides/tool-calling/function-calling)。Responses API 还支持 [MCP 工具调用](/developer-guides/tool-calling/mcp)。

<Accordion title="默认参数与各接口的思考强度设置">
  <table style={{ display: "table", tableLayout: "fixed", width: "100%" }}><colgroup><col style={{ width: "40%" }} /><col style={{ width: "60%" }} /></colgroup><thead><tr><th><p>参数</p></th><th><p>默认值</p></th></tr></thead><tbody><tr><td><p>temperature</p></td><td><p>思考模式为 1.0，非思考模式为 0.7。</p></td></tr><tr><td><p>top\_p</p></td><td><p>思考模式为 0.95，非思考模式为 0.8。</p></td></tr><tr><td><p>top\_k</p></td><td><p>20</p></td></tr><tr><td><p>repetition\_penalty</p></td><td><p>1.0</p></td></tr><tr><td><p>presence\_penalty</p></td><td><p>0.0 (思考); 1.5 (非思考)</p></td></tr><tr><td><p>logprobs</p></td><td><p>false</p></td></tr><tr><td><p>enable\_thinking</p></td><td><p>true</p></td></tr><tr><td><p>preserve\_thinking</p></td><td><p>true</p></td></tr><tr><td><p>reasoning\_effort</p></td><td><p>high</p></td></tr><tr><td><p>thinking\_budget</p></td><td><p>131072</p></td></tr><tr><td><p>max\_completion\_tokens</p></td><td><p>262144 (思考); 131072 (非思考)</p></td></tr></tbody></table>

  未传入 `reasoning_effort` 和 `thinking_budget` 时，默认使用 `reasoning_effort=high` 和 `thinking_budget=131072`。

| 协议                                  | 参数                     | 可选值                  | 默认值    | 映射关系                                                |
| ----------------------------------- | ---------------------- | -------------------- | ------ | --------------------------------------------------- |
| OpenAI Chat Completions / DashScope | `reasoning_effort`     | `low`、`high`、`xhigh` | `high` | `minimal` → `low`；`medium` → `high`；`max` → `xhigh` |
| OpenAI Responses                    | `reasoning.effort`     | `low`、`high`、`xhigh` | `high` | `minimal` → `low`；`medium` → `high`；`max` → `xhigh` |
| Anthropic Messages                  | `output_config.effort` | `low`、`high`、`xhigh` | `high` | `medium` → `high`；`max` → `xhigh`                   |
</Accordion>

### 显式缓存（Qwen4）

复用系统提示词、工具说明、参考文档等公共输入前缀，减少重复计算，降低响应延迟和输入成本。可手动设置缓存断点，也可由自动缓存设置断点；只要前缀完全一致且缓存仍在有效期内，后续请求就能确定性读取缓存。TTL 支持 `5m` 和 `1h`，默认 `5m`；自动识别公共前缀的隐式缓存不保证命中。

本功能支持 Chat Completions、Responses 和 Anthropic Messages，DashScope 不支持 Qwen4 新显式缓存。创建与读取缓存按模型独立单价计费，配置、续期与计费规则见[显式缓存（Qwen4）](/developer-guides/run-and-scale/explicit-cache-qwen4)。

### 思维链摘要与加密（CoT Summary）

开启后，不再以明文返回完整思维链，而是返回可展示的摘要与完整思维链密文。摘要用于展示，密文用于在后续轮次恢复历史思考。每轮请求都需开启该功能，并原样回传历史密文；摘要不能替代历史思考。

支持 Chat Completions、Responses、Anthropic Messages 和 DashScope。摘要或密文可能缺失，各接口的开启参数、流式返回字段与多轮用法见[思维链摘要与加密](/developer-guides/text-generation/cot-summary)。

## 在编程工具中使用

可通过 [Token Plan 个人版](/token-plan/personal/token-plan-personal-overview)、[团队版](/token-plan/team/token-plan-team-overview)或按量付费 API 接入 Qwen4-Max。Token Plan 使用 Credits 计量，需使用对应的专属 API Key 与端点。

<CardGroup cols={3}>
  <Card title="Claude Code" href="/developer-guides/clients-and-developer-tools/claude-code">
    配置方式与 Qwen4-Max 使用提示。
  </Card>

  <Card title="Codex" href="/developer-guides/clients-and-developer-tools/codex">
    配置方式与 Qwen4-Max 使用提示。
  </Card>

  <Card title="OpenCode" href="/developer-guides/clients-and-developer-tools/opencode">
    配置方式与 Qwen4-Max 使用提示。
  </Card>
</CardGroup>

<Note>
  `qwen4-max-preview` 已于 2026 年 11 月 25 日 10:00（UTC+8）下线。原模型 ID 仍可调用，请求自动路由至 `qwen4-max`，Credits 抵扣和用量统计均按 `qwen4-max` 计算；预览期的限时折扣不再适用，调用按 `qwen4-max` 标准价格计费，费用可能高于预览期。建议将配置中的模型 ID 更新为 `qwen4-max`。
</Note>
