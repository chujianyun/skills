> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 接入概览

> Agent 工具原生只处理文本生成协议。图像生成、视频生成、语音合成、语音识别、实时语音对话和决策模型需要通过 Slash Command、Skill 或 Agent 调用原生接口。

<meta property="og:title" content="接入概览" />

## 为什么需要扩展 <span id="tp-ext-why" />

Claude Code、Codex、OpenCode、Qwen Code 等 Agent 工具原生只处理文本生成协议（OpenAI 兼容或 Anthropic 兼容）。Token Plan 中的图像生成、视频生成、语音合成、语音识别、实时语音对话和决策模型不在这套协议内，需要工具通过 Slash Command、Skill 或 Agent 调用各自的接口。

## 接口总览 <span id="tp-ext-endpoints" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "75%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>能力</th>
      <th style={{ verticalAlign: "top" }}>接口</th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        决策模型
      </td>

      <td style={{ verticalAlign: "top" }}>
        `https://token-plan.maas.qianwenaiapi.com/compatible-mode/v1/systemone`
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        图像生成
      </td>

      <td style={{ verticalAlign: "top" }}>
        `https://token-plan.maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation`
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        视频生成（提交）
      </td>

      <td style={{ verticalAlign: "top" }}>
        `https://token-plan.maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/video-synthesis`
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        视频生成（查询）
      </td>

      <td style={{ verticalAlign: "top" }}>
        `https://token-plan.maas.qianwenaiapi.com/api/v1/tasks/{task_id}`
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        语音合成
      </td>

      <td style={{ verticalAlign: "top" }}>
        `https://token-plan.maas.qianwenaiapi.com/api/v1/services/audio/tts/SpeechSynthesizer`
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        语音识别
      </td>

      <td style={{ verticalAlign: "top" }}>
        `https://token-plan.maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation`
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        实时语音对话
      </td>

      <td style={{ verticalAlign: "top" }}>
        `wss://token-plan.maas.qianwenaiapi.com/api-ws/v1/realtime?model=qwen-audio-3.0-realtime-plus`
      </td>
    </tr>
  </tbody>
</table>

## 快速接入 <span id="tp-ext-access" />

按要接入的能力选择对应文档，具体配置步骤见各文档。

<CardGroup cols={3}>
  <Card title="接入决策模型" href="/token-plan/best-practices/decision-model">
    同步，结构化返回
  </Card>

  <Card title="接入图像生成模型" href="/token-plan/best-practices/image-generation">
    同步
  </Card>

  <Card title="接入视频生成模型" href="/token-plan/best-practices/video-generation">
    异步任务
  </Card>

  <Card title="接入语音合成模型" href="/token-plan/best-practices/speech-synthesis">
    同步
  </Card>

  <Card title="接入语音识别模型" href="/token-plan/best-practices/speech-recognition">
    同步
  </Card>

  <Card title="接入实时语音对话模型" href="/token-plan/best-practices/realtime-voice">
    WebSocket
  </Card>

  <Card title="添加视觉理解能力" href="/token-plan/best-practices/add-vision-skill">
    切换视觉模型，或 Skill/Agent 代调
  </Card>
</CardGroup>

### 前提 <span id="tp-ext-prereq" />

- 已订阅 Token Plan。个人版在 [我的订阅（个人版）](https://platform.qianwenai.com/home/analytics/token-plan/individual) 获取以 `sk-sp-` 开头的 API Key；团队版在 [成员管理](https://platform.qianwenai.com/home/analytics/token-plan/team) 分配席位后获取 API Key。
- 使用的工具支持上表中的扩展方式。

### 工具配置路径 <span id="tp-ext-tools" />

下表以图像生成为例。接入其他能力时，将 `text-to-image` 替换为对应能力的命令名，将 `token-plan-image` 替换为对应的 Skill 名。

| 工具           | 扩展机制          | 配置文件路径                                                   |
| ------------ | ------------- | -------------------------------------------------------- |
| Claude Code  | Slash Command | `.claude/commands/text-to-image.md`                      |
| Codex        | Skill         | `~/.codex/skills/token-plan-image/SKILL.md`              |
| Qwen Code    | Skill         | `~/.qwen/skills/text-to-image/SKILL.md`                  |
| OpenCode     | Agent         | `.opencode/agents/text-to-image.md`                      |
| OpenClaw     | Skill         | `~/.openclaw/workspace/skills/token-plan-image/SKILL.md` |
| Hermes Agent | Skill         | `~/.hermes/skills/media/text-to-image/SKILL.md`          |
| Qoder        | Skill         | `~/.qoder/skills/text-to-image/SKILL.md`                 |

## 计费与安全 <span id="tp-ext-billing" />

- 各能力的计费方式不同，实际 Credits 消耗以控制台[用量统计](https://platform.qianwenai.com/home/analytics/token-plan/individual)为准。
- API Key 只在工具配置或环境变量中使用，不要写入命令文件、代码仓库或日志。
- 生成结果的 URL 有时效，使用后及时下载。
