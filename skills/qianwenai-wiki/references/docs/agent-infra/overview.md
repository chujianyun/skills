> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Agent 开发概览

> 千问AI平台 Agent 开发提供智能体托管运行时、知识库、MCP、记忆库、沙箱与 Skill 等能力，覆盖 Agent 从构建、运行、记忆到工具集成的全链路。

以下为各能力入口，按需选择。

<CardGroup cols={3}>
  <Card title="Managed Agent" icon="RobotOutlined" href="/agent-infra/managed-agents/introduction">
    智能体托管运行时，适用于多步工具调用、代码执行、文件处理等长时运行任务。平台托管会话状态、沙箱环境与工具执行。
  </Card>

  <Card title="知识库" icon="BooksOutlined" href="/agent-infra/rag/introduction">
    企业级 RAG 知识库与检索服务，接入企业数据，为智能体提供可检索、可问答的知识底座。
  </Card>

  <Card title="MCP" icon="PlugConnectedOutlined" href="/agent-infra/mcp/introduction">
    模型上下文协议，搭建大模型与外部工具之间的信息传递通道，让智能体接入海量第三方工具，无需逐个编写接口。
  </Card>

  <Card title="记忆库" icon="BrainOutlined" href="/agent-infra/memory/index">
    为智能体提供跨会话长期记忆的托管服务，通过 API 写入、检索与管理记忆。
  </Card>

  <Card title="Sandbox" icon="SandboxOutlined" href="/agent-infra/sandbox/index">
    云端安全沙箱，为 AI 智能体提供隔离的代码执行、浏览器操作与文件处理环境，兼容 E2B SDK/API 协议接入。
  </Card>

  <Card title="Skill" icon="PuzzleOutlined" href="/agent-infra/skills/introduction">
    封装端到端任务流程的工具组合，支持千问AI平台技能市场与自定义 Skill 两条路径。
  </Card>
</CardGroup>

## 更多功能

以下能力当前需在百炼 Agent Studio 使用，可前往百炼控制台体验。

| 能力              | 说明                                                                                                        | 控制台入口                                                                     |
| --------------- | --------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| Connector 数据连接  | 把企业系统与数据接入智能体的统一连接层，一次授权即可将钉钉、语雀、数据库、OSS 等外部系统能力封装为 MCP 工具供智能体调用。                                         | [前往控制台](https://bailian.console.aliyun.com/cn-beijing/connector/home)     |
| ParseX 文档解析     | 面向开发者和 Agent 的文档智能能力，将文档、图片和音视频转换为可读取的内容，或从图文材料中取得指定字段。                                                   | [前往控制台](https://agent.console.aliyun.com/parsex/document-parse)           |
| Evolution 评测与观测 | 一站式 Agent 全生命周期管理与智能分析平台，覆盖观测、评测、优化三大环节，基于 OpenTelemetry GenAI 开放标准即插即用。                                  | [前往控制台](https://bailian.console.aliyun.com/loop/quick-start)              |
| Agent 原生安全防护    | 为 Flow Agent、Managed Agent、RAG、Memory、Store 等模块提供全链路原生安全防护，含内容安全、沙箱与凭证隔离、文件预扫描、供应链静态扫描等，默认随 Agent 使用自动生效。 | [前往控制台](https://bailian.console.aliyun.com/settings/security?globalset=1) |
