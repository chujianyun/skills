> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 团队版订阅与权益

> Token Plan 团队版的套餐权益、账号权限、席位管理、升级续费和退订规则。

Token Plan 团队版是千问AI平台推出的 AI 大模型订阅服务，以 Credits 统一计量，支持文本生成、图像生成、视频生成、语音识别与实时语音对话模型，兼容主流 AI 编程与智能体工具，提供团队管理后台、数据安全保障，调用平稳运行。

## 核心特性

- **多模型灵活切换**：支持多模型按需切换，按 Credits 统一抵扣。
- **兼容多种工具**：适配多种主流编程工具及热门 Agent 工具。工作台提供快速接入 AI 工具入口，支持 Qwen Code、Claude Code、Qoder、OpenClaw 等工具接入。详见[快速开始](/token-plan/overview)。
- **多档位套餐**：提供标准席位、高级席位、尊享席位多档位套餐，匹配不同使用强度。
- **团队管理**：提供管理后台，支持席位分配与回收、成员用量分析等团队管理能力。
- **预算可控**：支持按月订阅，预算可控。
- **数据安全**：承诺不使用对话数据进行模型训练，满足企业级数据隐私要求。
- **平稳运行**：多租户隔离架构，调用高峰期间不排队。

Token Plan 团队版提供套餐 Base URL，兼容 OpenAI、Anthropic 接口标准，具体地址可在工作台**API Key**页面查看，详见[快速开始](/token-plan/overview)。

## 支持的模型 <span id="tpto-h-models" />

<Note title="重要">
  - **auto 模型**：平台提供的智能模型，按请求内容自动匹配底层模型，兼顾效果与成本。
  - `qwen4-max-preview` 已于 2026 年 11 月 25 日 10:00（UTC+8）下线。原模型 ID 仍可调用，请求自动路由至 `qwen4-max`，Credits 抵扣和用量统计均按 `qwen4-max` 计算；预览期的限时折扣不再适用，调用按 `qwen4-max` 标准价格计费，费用可能高于预览期。建议将配置中的模型 ID 更新为 `qwen4-max`。
  - **限时夜间五折**：每晚 22:00 - 次日 08:00 调用 deepseek-v4-pro-0813、deepseek-v4-flash-0731、deepseek-v4.1-flash、deepseek-v4.1-flash-1017，Credits 消耗享 5 折优惠。

  千问AI平台有权根据运营情况对活动进行变更或调整，包括不限于活动内容和有效期等，请以页面最新内容或通知为准。
</Note>

> `auto` 模型不支持 `tool_choice`、`thinking.budget_tokens`（Anthropic 兼容）和 `thinking_budget`（OpenAI 兼容）参数。

| 品牌         | 模型                           | 模型能力           |
| ---------- | ---------------------------- | -------------- |
| 千问         | auto                         | 推理模型、文本生成      |
| 千问         | qwen4-max                    | 推理模型、视觉理解、文本生成 |
| 千问         | qwen3.8-max                  | 推理模型、视觉理解、文本生成 |
| 千问         | qwen3.8-flash                | 推理模型、视觉理解、文本生成 |
| 千问         | qwen3.7-max                  | 推理模型、文本生成      |
| 千问         | qwen3.7-plus                 | 推理模型、视觉理解、文本生成 |
| 千问         | qwen3.6-plus                 | 推理模型、视觉理解、文本生成 |
| 千问         | qwen3.6-flash                | 推理模型、视觉理解、文本生成 |
| 千问         | qwen-image-2.0               | 图片生成           |
| 千问         | qwen-image-2.0-pro           | 图片生成           |
| 千问         | qwen-image-3.0-pro           | 图片生成           |
| 千问         | qwen-audio-3.0-tts-plus      | 语音合成           |
| 千问         | qwen-audio-3.0-realtime-plus | 实时语音对话         |
| 千问         | qwen-audio-3.0-asr-flash     | 语音识别           |
| 万相         | wan2.7-image                 | 图片生成           |
| 万相         | wan2.7-image-pro             | 图片生成           |
| 万相         | wan3.0-video                 | 视频生成           |
| DeepSeek   | deepseek-v4-pro              | 推理模型、文本生成      |
| DeepSeek   | deepseek-v4-pro-0813         | 推理模型、文本生成      |
| DeepSeek   | deepseek-v4-flash-0731       | 推理模型、文本生成      |
| DeepSeek   | deepseek-v4.1-flash          | 推理模型、视觉理解、文本生成 |
| DeepSeek   | deepseek-v4.1-flash-1017     | 推理模型、视觉理解、文本生成 |
| 月之暗面       | kimi-k2.7-code               | 推理模型、视觉理解、文本生成 |
| 月之暗面       | kimi-k2.6                    | 推理模型、视觉理解、文本生成 |
| 月之暗面       | kimi-k2.5                    | 推理模型、视觉理解、文本生成 |
| 智谱 AI      | glm-5.3                      | 推理模型、文本生成      |
| 智谱 AI      | glm-5.2                      | 推理模型、文本生成      |
| 智谱 AI      | glm-5.1                      | 推理模型、文本生成      |
| 智谱 AI      | glm-5                        | 推理模型、文本生成      |
| MiniMax    | MiniMax-M2.5                 | 推理模型、文本生成      |
| HappyHorse | happyhorse-1.1-t2v           | 视频生成           |
| HappyHorse | happyhorse-1.1-i2v           | 视频生成           |
| HappyHorse | happyhorse-1.1-r2v           | 视频生成           |

## 支持的模型内置工具 <span id="tpt01-h-builtin" />

模型内置工具是模型自带能力，通过 Responses API 调用模型时自动触发，按 Credits 抵扣，无需单独接入。

| 工具能力  | 工具名称               |
| ----- | ------------------ |
| 联网搜索  | web\_search        |
| 文搜图   | web\_search\_image |
| 图搜图   | image\_search      |
| 网页抓取  | web\_extractor     |
| 代码解释器 | code\_interpreter  |

## 套餐与定价 <span id="tpt01-h-pricing" />

前往 [Token Plan 团队版购买页面](https://platform.qianwenai.com/pricing/token-plan)，选择席位类型、数量和订阅周期，完成订阅。

### Token Plan 团队版 <span id="tpt01-h-seat-plans" />

提供标准席位、高级席位、尊享席位三个档位，匹配不同使用强度。

席位是 Token Plan 团队版的最小订阅单位，代表一个团队成员的使用名额。管理员在[团队管理](/token-plan/team/team-management)中将席位分配给成员后，系统自动为该成员生成独立的 API Key。每个席位绑定一个成员、对应一个 API Key，不可共享。

| 席位类型 | 价格              | 额度                   | 适用场景                  |
| ---- | --------------- | -------------------- | --------------------- |
| 标准席位 | **¥150/席位/月**   | 25,000 Credits/席位/月  | 轻度使用 AI 辅助的团队成员       |
| 高级席位 | **¥550/席位/月**   | 100,000 Credits/席位/月 | 日常高频使用 AI 编程或办公的团队成员  |
| 尊享席位 | **¥1,298/席位/月** | 250,000 Credits/席位/月 | 重度依赖 AI 的核心开发者或高强度使用者 |

### 加油包 <span id="tpt01-h-shared" />

跨席位共享的弹性加油包，当个别席位用量超出套餐额度时，可从加油包中抵扣。每个加油包有效期为 1 个月，到期未使用的额度自动清零。持有多个加油包时，优先抵扣最近到期的加油包。所有者和管理员可按成员设置加油包可用额度上限（每 24 小时仅可设置一次），控制单个成员的用量，详见[设置加油包可用额度](/token-plan/team/team-management#设置加油包可用额度)。抵扣顺序见[用量与额度·抵扣顺序](/token-plan/token-plan-usage-quota#tpuq-h-order)。

| 档位                   | 价格       | 额度                |
| -------------------- | -------- | ----------------- |
| Token Plan 团队版 - 加油包 | ¥5,000/个 | 625,000 Credits/个 |

## 订阅管理 <span id="tpt01-h-sub-mgmt" />

在 [Token Plan 管理页面](https://platform.qianwenai.com/home/analytics/token-plan/team)，可对团队版订阅进行以下操作：

### 增购席位 <span id="tpt01-h-add-seat" />

点击**增购席位**，选择席位类型和数量。新增席位与现有订阅统一到期，费用和 Credits 额度均按剩余时长折算。

### 升级席位 <span id="tpt01-h-upgrade-seat" />

在用量详情的席位列表中，点击对应席位的**升级**，将低档位席位升级为高档位，按剩余时长补缴差价。升级新增的 Credits 额度同步按剩余时长折算后发放，实际可用额度以工作台展示为准。补差金额和新增额度的折算见[用量与额度·升级额度计算](/token-plan/token-plan-usage-quota#tpuq-h-upgrade)。

### 续费 <span id="tpt01-h-renew" />

- 点击**续费**，续费周期与订阅时一致，到期前完成可避免服务中断。
- **自动续费**：点击**开启自动续费**，确认后次日生效，到期前 3 天系统按订阅周期自动扣款续费。如需关闭，点击**关闭自动续费**并确认。

### 退订席位 <span id="tpt01-h-refund" />

在席位列表中，点击席位的**退席位**进行退订。已有用量消耗的席位不可退订。退款原路退回支付账户，预计 1-3 个工作日到账。

### 购买加油包 <span id="tpt01-h-shared-buy" />

在加油包区域点击**购买加油包**，每个加油包有效期为 1 个月。价格和额度见上方“加油包”，抵扣顺序见[用量与额度·抵扣顺序](/token-plan/token-plan-usage-quota#tpuq-h-order)。

### 注意事项 <span id="tpt01-h-sub-notice" />

- 退订后 API Key 变为不可用；重新购买成功后，原 API Key 恢复可用，无需在工具中重新配置。如需更换成员的 API Key，可[重置 API Key](/token-plan/team/team-management#重置-api-key)。
- 续费不增加当前订阅周期的额度，规则见[用量与额度·额度规则](/token-plan/token-plan-usage-quota#tpuq-h-reset)。
- 团队版不支持降配，如需使用更低席位类型，可在当前订阅到期后重新订阅。
- 团队版与个人版可同时持有，各自独立计费。

## 用量与额度

Credits 消耗规则、抵扣顺序、额度重置、升级折算和用量查看，见[用量与额度](/token-plan/token-plan-usage-quota)。在 [Token Plan 管理页面](https://platform.qianwenai.com/home/analytics/token-plan/team)查看总额度使用百分比、重置时间、团队席位分配情况，以及各席位与加油包的状态和到期时间；在**席位分配&查看用量**进入的管理平台中，**组织用量**页面可查看近 1、7、30 天的 Credits 消耗趋势、各模型用量和成员消耗明细，详见[团队管理](/token-plan/team/team-management#组织用量)。

## 订阅前须知

1. **使用范围**：仅限在兼容的 AI 编程和智能体工具中交互式使用，不可用于自动化脚本或应用后端。违规使用可能导致订阅暂停或 API Key 封禁。
2. **数据安全**：Token Plan 团队版不会使用对话数据训练模型。
3. **账号规范**：API Key 仅限已分配席位的成员本人使用，不可共享或公开泄露。
4. **服务地域**：Token Plan 团队版目前仅在特定地域提供服务，如需从海外调用，请确认符合当地法律法规要求。
