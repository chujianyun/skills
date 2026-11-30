> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 记忆库

> 千问AI平台记忆库——为智能体提供跨会话长期记忆的托管服务，通过 API 写入、检索与管理记忆。

大模型受上下文窗口限制，跨会话无法保留信息。记忆库自动从对话中提取关键信息并持久化存储，在后续对话中按语义检索并注入上下文，让智能体记住用户偏好与历史事件。

记忆库以 API 形式开放，可接入任意应用，多个应用也可共享同一记忆库。每个账号自带一个默认记忆库，无需创建即可直接调用。

<Note>
  记忆库已开始商业化计费，并提供免费额度。详见[计费说明](/agent-infra/memory/reference/billing)。
</Note>

<CardGroup cols={2}>
  <Card title="快速开始" icon="rocket" href="/agent-infra/memory/getting-started/quickstart">
    3 步体验记忆的写入、查看和检索
  </Card>

  <Card title="核心概念" icon="book-open" href="/agent-infra/memory/getting-started/concepts">
    事实记忆、用户画像与工作原理
  </Card>

  <Card title="创建记忆库" icon="folder-plus" href="/agent-infra/memory/guide/create-memory">
    使用默认记忆库，或创建与删除自定义记忆库
  </Card>

  <Card title="配置记忆规则" icon="sliders-horizontal" href="/agent-infra/memory/guide/configure-rules">
    配置事实记忆与用户画像的提取规则
  </Card>

  <Card title="使用用户画像" icon="user-circle" href="/agent-infra/memory/guide/user-profile">
    通过 API 创建画像模板并提取结构化属性
  </Card>

  <Card title="管理记忆" icon="list" href="/agent-infra/memory/guide/manage-memory">
    查看、检索调试、更新和删除记忆
  </Card>

  <Card title="计费说明" icon="credit-card" href="/agent-infra/memory/reference/billing">
    Pro/Lite 策略版本定价、免费额度与计费示例
  </Card>

  <Card title="API 参考" icon="code" href="/api-reference/agent-infra/memory/overview">
    全部接口的参数说明
  </Card>
</CardGroup>
