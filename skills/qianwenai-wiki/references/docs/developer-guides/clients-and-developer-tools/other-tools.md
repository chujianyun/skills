> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 其他 AI 工具

> 兼容 OpenAI/Anthropic 协议的工具

除已列出的工具外，千问AI平台还支持接入兼容 OpenAI / Anthropic API 协议且支持自定义服务端点的第三方编程工具。可通过按量计费、Token Plan 个人版或 Token Plan 团队版接入。

## 快速开始 <span id="quick-connect" />

<Steps>
  <Step title="获取 API Key">
    根据计费方案获取 API Key：

    - Token Plan 个人版：[创建或查看 API Key](https://platform.qianwenai.com/home/api-keys)
    - Token Plan 团队版：[分配坐席并获取 API Key](https://platform.qianwenai.com/home/api-keys)
    - 按量计费：[千问AI平台 API Key](https://platform.qianwenai.com/home/api-keys)
  </Step>

  <Step title="选择协议和 Base URL">
    <span id="connection-reference" />

    <span id="mt-config-h" />

    在工具的自定义模型设置中选择协议，并填写对应 Base URL。OpenAI 协议使用 `compatible-mode/v1` 或 `/v1` 地址，Anthropic 协议使用 `/apps/anthropic` 地址。各方案的具体地址见下方配置接入凭证。
  </Step>

  <Step title="填写模型">
    按计费方案填写模型 ID：

    - Token Plan：填写[个人版](/token-plan/personal/token-plan-personal-overview#tppo-h-models)或[团队版](/token-plan/team/token-plan-team-overview#tpto-h-models)支持的文本生成模型
    - 按量计费：例如 `qwen3.8-max` 或 `qwen3.8-flash`
  </Step>

  <Step title="验证">
    发送一条测试消息。收到模型回复即表示接入成功。
  </Step>
</Steps>

## 配置接入凭证

### Token Plan 个人版

| API 协议    | Base URL                                                      | API Key                                                                                         | 支持模型                                                                             |
| --------- | ------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| OpenAI    | `https://token-plan.maas.qianwenaiapi.com/compatible-mode/v1` | Token Plan 个人版专属 [API Key](https://platform.qianwenai.com/home/analytics/token-plan/individual) | [支持的模型](/token-plan/personal/token-plan-personal-overview#tppo-h-models)（仅文本生成类） |
| Anthropic | `https://token-plan.maas.qianwenaiapi.com/apps/anthropic`     | Token Plan 个人版专属 [API Key](https://platform.qianwenai.com/home/analytics/token-plan/individual) | [支持的模型](/token-plan/personal/token-plan-personal-overview#tppo-h-models)（仅文本生成类） |

### Token Plan 团队版

| API 协议    | Base URL                                                      | API Key                                                                                   | 支持模型                                                                     |
| --------- | ------------------------------------------------------------- | ----------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| OpenAI    | `https://token-plan.maas.qianwenaiapi.com/compatible-mode/v1` | Token Plan 团队版专属 [API Key](https://platform.qianwenai.com/home/analytics/token-plan/team) | [支持的模型](/token-plan/team/token-plan-team-overview#tpto-h-models)（仅文本生成类） |
| Anthropic | `https://token-plan.maas.qianwenaiapi.com/apps/anthropic`     | Token Plan 团队版专属 [API Key](https://platform.qianwenai.com/home/analytics/token-plan/team) | [支持的模型](/token-plan/team/token-plan-team-overview#tpto-h-models)（仅文本生成类） |

### 按量计费

| API 协议    | Base URL                                           | API Key                                              | 支持模型                                                              |
| --------- | -------------------------------------------------- | ---------------------------------------------------- | ----------------------------------------------------------------- |
| OpenAI    | `https://maas.qianwenaiapi.com/compatible-mode/v1` | 千问AI平台 [API Key](/api-reference/preparation/api-key) | [支持的模型](/developer-guides/getting-started/text-generation-models) |
| Anthropic | `https://maas.qianwenaiapi.com/apps/anthropic`     | 千问AI平台 [API Key](/api-reference/preparation/api-key) | [支持的模型](/developer-guides/getting-started/text-generation-models) |

## 不支持的工具类型 <span id="mt-unsupported-h" />

Token Plan 个人版和 Token Plan 团队版仅限在 AI 编程工具和 OpenClaw 类型 Agent 中使用，以下类型的工具**不支持**接入：

- **工作流/自动化平台**：如 Dify、n8n、Coze 等。
- **API 测试工具**：如 Postman、Insomnia 等。
- **自定义应用程序**：直接在自动化脚本、应用后端代码中调用 API 等。

将套餐 API Key 用于允许范围之外的调用可能被视为违规或滥用，导致订阅暂停或 API Key 被封禁。
