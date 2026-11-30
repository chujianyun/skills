> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Agent 平台功能更新

> Managed Agent、知识库、MCP 的功能更新记录

<Update label="2026年11月11日">
  ## Managed Agent：用量查询 API 上线

  新增用量查询 API：`POST /usage/summary` 查询工作空间、Agent 或 Session 的用量汇总，`POST /usage/trend` 按小时、UTC+8 自然日或自然月分页查询用量趋势。两个接口均返回 Token、模型调用、工具调用和运行时长指标。详见[查询用量汇总](/api-reference/agent-infra/managed-agents/usage/summary)。
</Update>

<Update label="2026年10月15日">
  ## Managed Agent：新增 todo\_write 工具与可选模型

  内置工具新增 `todo_write`，智能体可维护结构化的待办列表，拆解多步任务并跟踪每一步的状态。可选模型新增 `deepseek-v4.1-flash`、`deepseek-v4.1-flash-1017`、`glm-5.3`。详见 [Agent 工具配置](/agent-infra/managed-agents/build-agent/tools) 与 [定义 Agent](/agent-infra/managed-agents/build-agent/define-agent)。
</Update>

<Update label="2026年10月14日">
  ## Managed Agent：会话级 Agent 配置覆盖与 MCP 请求头

  创建会话时可通过 `agent` 对象覆盖系统提示词、工具、MCP Server 与技能，并通过 `mcp_configs` 为指定 MCP Server 注入自定义请求头。详见[发起会话](/agent-infra/managed-agents/sessions/create-session)。
</Update>

<Update label="2026年10月8日">
  ## Managed Agent：环境预热与智能模式

  配置预装包的环境创建后可能需要预热，准备中的环境无法被会话引用，详见[云托管环境](/agent-infra/managed-agents/environment/cloud-hosting)。`model.id` 新增 `auto`、`performance`、`balanced`、`economy` 四档智能路由，详见[定义 Agent](/agent-infra/managed-agents/build-agent/define-agent)。
</Update>

<Update label="2026年9月21日">
  ## Managed Agent：单文件上传上限提升至 50 MB

  详见[文件上传与挂载](/agent-infra/managed-agents/context/file-upload)。
</Update>

<Update label="2026年9月20日">
  ## Managed Agent：定时任务上线

  定时任务（Scheduled Task，原部署）绑定智能体后按 cron 表达式或手动触发运行，每次触发创建一个会话。详见[定时任务](/agent-infra/managed-agents/sessions/scheduled-tasks)。
</Update>

<Update label="2026年9月18日">
  ## Managed Agent：新增 web\_search 与 web\_fetch 内置工具

  `web_search` 搜索互联网信息，返回相关网页的标题、链接和内容摘要；`web_fetch` 读取指定网页地址的正文内容并转换为文本。详见[Agent 工具配置](/agent-infra/managed-agents/build-agent/tools)。
</Update>

<Update label="2026年9月10日">
  ## Managed Agent、知识库、MCP 文档上线

  Managed Agent、知识库（RAG）、MCP 三个模块的文档首次上线。
</Update>
