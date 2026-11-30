> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 用量与额度

> Token Plan 的 Credits 计费规则、抵扣顺序、重置规则、额度用尽和用量异常排查。

## 凭证与计费边界 <span id="tpuq-h-boundary" />

- **Token Plan 专属 API Key（`sk-sp-`）**：用于 Token Plan 套餐调用，抵扣套餐额度和加油包。

- **按量付费 API Key（`sk-ws-` 开头，早期创建的 Key 为 `sk-` 开头）**：**仅用于抵扣个人版附赠的 Harness 权益额度**，**不能用于抵扣模型调用额度**。

- **免费额度、资源包、节省计划和账户余额**：属于千问AI平台按量计费体系，**与 Token Plan 额度相互独立**。

## 抵扣顺序 <span id="tpuq-h-order" />

1. 优先抵扣当前订阅月的套餐额度；团队版为当前席位的月度额度。
2. 套餐额度用尽后，个人版自动抵扣加油包额度；团队版从加油包抵扣，持有多个加油包时优先抵扣最近到期的包。
3. 可用额度用尽后，消耗 Credits 的调用会被阻断，不会自动转为按量计费。可等待下一个订阅月重置、升级套餐或席位、购买加油包。

Harness 权益不参与上述抵扣顺序。详见[Harness 权益](/token-plan/personal/token-plan-harness-benefits)。

## 额度规则 <span id="tpuq-h-reset" />

### 重置与结转

- 额度按订阅月自动重置，每个订阅月开始时恢复为对应档位的满月额度。重置时间取决于订阅日期，不是每月 1 日。
- 订阅月内未用完的额度不结转至下一周期。

### 升级额度计算 <span id="tpuq-h-upgrade" />

升级套餐或席位不重置当前订阅周期：按当前订阅周期剩余天数补缴差价，当前周期仅按额度差折算发放新增 Credits，自下一个订阅月起按新档位月额度计量。

升级（含席位升级场景）发放的 Credits 并非新档位的全额月额度，而是按实付补差金额和当前订阅周期的实际剩余有效时长折算得出，折算公式如下。

```plaintext
升级补差金额 = (新档位价格 − 旧档位价格) × 剩余天数 ÷ 30
（不满一天按一天计算）

升级后当前周期新增额度 = 剩余天数 ÷ 30 × (升级后月额度 − 升级前月额度)
（不满一天按一天计算，结果向上取整）
```

实际补差金额以支付页面展示的价格明细为准。团队版按席位升级，实际补差金额和可用额度以工作台展示为准。

例如：9 月 2 日订阅个人版 Lite 套餐（39 元/月，月额度 20,000 Credits），9 月 12 日升级至 Essential 套餐（79 元/月，月额度 45,000 Credits），当前订阅周期剩余 20 天：补差金额为 (79 − 39) × 20 ÷ 30 ≈ 26.67 元，当前周期新增额度为 20 ÷ 30 × (45,000 − 20,000) ≈ 16,667 Credits（向上取整）。

升级后 Harness 权益的剩余额度计算详见[Harness 权益·升级后权益计算](/token-plan/personal/token-plan-harness-benefits#tphb-h-upgrade)。

### 续费与加购

- 续费仅延长订阅有效期，不增加当前订阅周期的额度。
- 加购席位的费用和 Credits 按剩余时长折算，与现有订阅统一到期。

## Credits 消耗规则 <span id="tpuq-h-example" />

Credits 是 Token Plan 的统一计量单位，不等于 Token。

个人版与团队版的计费逻辑一致：不同模型的单价不同，单次请求消耗的 Credits 由输入 Token、缓存 Token 和输出 Token 共同决定。以下以团队版 `qwen3.6-plus` 为例说明计算方式：

<table>
  <thead>
    <tr>
      <th>Token 类型</th>
      <th>数量</th>
      <th>消耗 Credits</th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td>输入 Token</td>
      <td>8,349</td>
      <td>1.67</td>
    </tr>

    <tr>
      <td>缓存 Token</td>
      <td>40,794</td>
      <td>0.82</td>
    </tr>

    <tr>
      <td>输出 Token</td>
      <td>573</td>
      <td>0.69</td>
    </tr>

    <tr>
      <td>合计</td>
      <td>—</td>
      <td>约 3.18 Credits</td>
    </tr>
  </tbody>
</table>

影响单次消耗的主要因素：

- 模型单价：高价模型在相同 Token 数下消耗更多 Credits。
- 上下文长度：历史消息越长，输入 Token 越多。
- 思考模式：开启思考会增加输出 Token。
- 工具调用：通过模型接口触发的内置工具、MCP 工具和子任务会增加模型调用次数，消耗 Credits；通过按量付费 API Key 直接调用的 Harness 权益工具不消耗 Credits。
- 缓存命中：缓存命中的 Token 单价通常低于正常输入 Token。

<Note>
  单次实际消耗以工作台**用量分析**为准；需要预估时，建议先用较短任务试跑，再查看用量分析中的消耗明细。
</Note>

## 降低 Credits 消耗 <span id="tpuq-h-save" />

Credits 消耗主要受上下文长度、模型单价、思考模式、工具调用和任务类型影响。

### 对话与上下文

- 压缩历史消息或新开对话，避免长上下文累积。
- 简单任务关闭思考模式，减少输出 Token。

### 模型与工具

- 非复杂任务改用轻量模型，例如用 `qwen3.8-flash` 替代 `qwen3.8-max`。
- 减少不必要的工具调用、MCP 调用和多 Agent 并行。
- 重复内容利用缓存，缓存命中的 Token 单价低于正常输入 Token。

### 视频等多模态 <span id="tpuq-h-multimodal" />

视频生成等多模态模型的单次消耗高于文本对话，且随时长、分辨率上升。异步任务在完成后统一结算，集中提交可能快速触顶；首次使用建议先用较短时长、较低分辨率试跑。

### 夜间折扣

个人版和团队版在每晚 22:00 - 次日 08:00 对部分模型提供 Credits 折扣，具体模型、折扣和活动有效期见[个人版支持的模型](/token-plan/personal/token-plan-personal-overview#tppo-h-models)和[团队版支持的模型](/token-plan/team/token-plan-team-overview#tpto-h-models)。

### 用量监控

定期查看[工作台用量分析](https://platform.qianwenai.com/home/analytics/token-plan/individual)，定位高消耗模型和成员。

## 额度用尽与恢复 <span id="tpuq-h-exhausted" />

套餐额度和加油包都用尽后，消耗 Credits 的模型调用会被阻断，不会自动按量计费。恢复方式：

- **等待重置**：下一个订阅月开始后，套餐额度自动恢复。
- **升级套餐或席位**：按剩余天数折算新增额度，详见[升级额度计算](#tpuq-h-upgrade)。
- **购买加油包**：个人版加油包见[个人版·套餐档位与定价](/token-plan/personal/token-plan-personal-overview#tppo-h-pricing)，团队版加油包见[团队版·加油包](/token-plan/team/token-plan-team-overview#tpt01-h-shared)。

## 用量异常排查 <span id="tpuq-h-troubleshooting" />

额度用尽、限流、并发限制和鉴权错误的区别，见[接入报错与限流](/token-plan/token-plan-faq#tpt-h-scenarios)。

如果消耗比预期快，检查上下文长度、思考模式、模型单价、工具调用和异步任务结算，详见[一次调用消耗多少 Credits](#tpuq-h-example)和[如何降低 Credits 消耗](#tpuq-h-save)。

### 第三方工具统计不一致

第三方工具（如 Claude Code）显示的 Token 用量可能低于千问AI平台工作台，常见原因：

- **统计口径不同**：第三方工具只显示模型输入输出 Token，工作台统计包含完整消耗项。
- **隐藏消耗**：系统提示词、工具定义（Schema）、项目约定、多轮对话历史、工具调用参数与返回结果、模型推理内容等都会计入 Credits，但不在工具中显示。
- **模型单价不同**：相同 Token 数下，高价模型的 Credits 消耗更高。

### 按量扣费

常见原因：

- **生效前调用**：开通 Token Plan 之前发生的调用属于独立计费，无法被套餐抵扣。
- **配置错误**：未使用 Token Plan 专属 API Key（`sk-sp-` 开头）和 Base URL，例如误用按量付费 Base URL `maas.qianwenaiapi.com` 或 Coding Plan 的 Key。

已产生的按量费用无法通过 Credits 事后抵扣或退款。请立即检查 API Key 和 Base URL，确保后续调用正常抵扣。

### 用量为 0

- 尚未产生实际消耗。
- 使用了非 Token Plan 专属 API Key。

如果用量为 0 但仍有调用，检查是否在工具中误用了按量付费 API Key 并产生按量计费。
