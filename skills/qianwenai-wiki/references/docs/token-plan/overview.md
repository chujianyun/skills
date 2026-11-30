> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Token Plan 概述

> Token Plan 是千问AI平台推出的 AI 大模型订阅服务，以 Credits 统一计量，支持在兼容的 AI 工具中交互式使用。

<meta property="og:title" content="Token Plan 概述" />

## 快速接入

选择套餐并获取 API Key，按使用的工具复制命令完成接入。

<CardGroup cols={3}>
  <Card title="1. 购买套餐">
    <Tabs>
      <Tab title="个人版" id="buy-personal">
        选择套餐档位，[订阅个人版](https://platform.qianwenai.com/pricing/token-plan)，支持包月、包季、包年订阅。
      </Tab>

      <Tab title="团队版" id="buy-team">
        选择席位档位和数量，[订阅团队版](https://platform.qianwenai.com/pricing/token-plan)，支持包月、包季、包年订阅。
      </Tab>
    </Tabs>
  </Card>

  <Card title="2. 获取 API Key">
    <Tabs>
      <Tab title="个人版" id="key-personal">
        生成[套餐专属 API Key](https://platform.qianwenai.com/home/analytics/token-plan/individual)，请复制并保存，之后<strong>无法再次查看</strong>。
      </Tab>

      <Tab title="团队版" id="key-team">
        分配席位并生成[套餐专属 API Key](https://platform.qianwenai.com/home/analytics/token-plan/team)，请复制并保存，之后<strong>无法再次查看</strong>。
      </Tab>
    </Tabs>
  </Card>

  <Card title="3. 接入 AI 工具">
    在下方「接入 AI 工具」中选择工具，按对应接入指南中的 Token Plan 个人版或团队版配置操作。没有可用的 AI 工具？请使用[通用接入指南](/developer-guides/clients-and-developer-tools/other-tools)。
  </Card>
</CardGroup>

## 接入 AI 工具 <span id="connect-tools" />

选择你使用的工具，按接入指南中的 Token Plan 个人版或团队版配置操作。

<CardGroup cols={3}>
  <Card title="Qoder" icon="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/images/6a4b3c2d1e0f9234.svg" href="/developer-guides/clients-and-developer-tools/qoder">面向真实软件开发的 Agentic 编码平台</Card>
  <Card title="Claude Code" icon="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/images/6a4b3c2d1e0f923d.svg" href="/developer-guides/clients-and-developer-tools/claude-code">AI 终端编码助手，支持自然语言编程</Card>
  <Card title="Codex" icon="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/images/6a4b3c2d1e0f9232.svg" href="/developer-guides/clients-and-developer-tools/codex">OpenAI 推出的命令行编程工具</Card>
  <Card title="Qwen Code" icon="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/images/6a4b3c2d1e0f9231.svg" href="/developer-guides/clients-and-developer-tools/qwen-code">开源命令行 AI 编码工具</Card>
  <Card title="OpenClaw" icon="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/images/6a4b3c2d1e0f923f.svg" href="/developer-guides/clients-and-developer-tools/openclaw">开源、自托管个人 AI 助手</Card>
  <Card title="Hermes Agent" icon="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/images/6a4b3c2d1e0f923e.svg" href="/developer-guides/clients-and-developer-tools/hermes-agent">开源 AI 代理框架，内置自学习循环</Card>
  <Card title="Trae" icon="https://api.iconify.design/thesvg-color/trae.svg" href="/developer-guides/clients-and-developer-tools/trae">自定义模型接入，无需安装插件</Card>
  <Card title="DeepSeek Harness" icon="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/images/6a4b3c2d1e0f9249.svg" href="/developer-guides/clients-and-developer-tools/deepseek-harness">开源插件化 Agent 框架，Web UI 与命令行双模式</Card>
  <Card title="WorkBuddy" icon="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/images/6a4b3c2d1e0f9248.svg" href="/developer-guides/clients-and-developer-tools/workbuddy">桌面 AI Agent 工作台</Card>
  <Card title="通用接入指南" icon="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/images/6a4b3c2d1e0f93bb.svg" href="/developer-guides/clients-and-developer-tools/other-tools">其他编程工具</Card>
</CardGroup>

## 接入其他模型

AI 工具原生只处理文本协议，图像、视频、语音等能力需要通过扩展机制接入，详见[接入概览](/token-plan/best-practices/integration-overview)。

<CardGroup cols={3}>
  <Card title="接入决策模型" icon="BrainOutlined" href="/token-plan/best-practices/decision-model">按置信度自动放行、隐藏或转人工。</Card>
  <Card title="接入图像生成模型" icon="ImageInPictureOutlined" href="/token-plan/best-practices/image-generation">根据文字描述生成图片。</Card>
  <Card title="接入视频生成模型" icon="VideoOutlined" href="/token-plan/best-practices/video-generation">提交异步任务并下载视频。</Card>
  <Card title="接入语音合成模型" icon="TextSizeOutlined" href="/token-plan/best-practices/speech-synthesis">将文本转为音频。</Card>
  <Card title="接入语音识别模型" icon="MicrophoneOutlined" href="/token-plan/best-practices/speech-recognition">将音频转为转写文本。</Card>
  <Card title="接入实时语音对话模型" icon="WaveSineOutlined" href="/token-plan/best-practices/realtime-voice">创建并运行实时语音客户端。</Card>
</CardGroup>

## 用量与问题

<CardGroup cols={4}>
  <Card title="用量与额度" icon="GaugeOutlined" href="/token-plan/token-plan-usage-quota">Credits 怎么计算、额度何时重置、用完了怎么办。</Card>
  <Card title="个人版订阅与权益" icon="UserOutlined" href="/token-plan/personal/token-plan-personal-overview">升级、续费、退订，以及 Harness 权益。</Card>
  <Card title="团队版订阅与权益" icon="TeamOutlined" href="/token-plan/team/token-plan-team-overview">席位、成员、加油包和团队管理。</Card>
  <Card title="常见问题" icon="QuestionCircleOutlined" href="/token-plan/token-plan-faq">购买、退订、使用限制和接入报错。</Card>
</CardGroup>

## 接入 Harness 权益

个人版 Standard 与 Pro 套餐附赠 Harness 权益，可调用自研工具，不占用 Credits。订阅后系统自动识别并应用附赠的免费额度与折扣。接入方式见[接入 Harness 工具](/token-plan/best-practices/built-in-tools)，额度与折扣见[Harness 权益](/token-plan/personal/token-plan-harness-benefits)。

## 场景 Playbook

<CardGroup cols={3}>
  <Card title="AI Coding / 开发" icon="CodeOutlined" href="/token-plan/playbooks/token-plan-playbook-ai-coding-feature">给现有系统加功能、搭建个人小工具或评审代码。</Card>
  <Card title="自媒体 / 内容创作" icon="PencilOutlined" href="/token-plan/playbooks/token-plan-playbook-redbook-cover">制作封面与文案、故事配音或商品展示视频。</Card>
  <Card title="资料与数据处理" icon="TableOutlined" href="/token-plan/playbooks/token-plan-playbook-sheet-analysis">分析表格、提取网页字段或阅读长文并问答。</Card>
  <Card title="生活娱乐" icon="SparklesOutlined" href="/token-plan/playbooks/token-plan-playbook-old-photo">修复老照片、规划周末出游或排查居家隐患。</Card>
  <Card title="求职职场" icon="BriefcaseOutlined" href="/token-plan/playbooks/token-plan-playbook-resume-doctor">按岗位要求改写简历、练习面试或制作解题讲解网页。</Card>
</CardGroup>
