> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 千问

> 千问 APP 中的工作助理功能支持通过 Token Plan 接入千问AI平台，使用 Token Plan 模型处理文档、表格等办公任务。桌面端和手机 APP 均可使用。

## 快速开始 <span id="qoa-quickstart-h" /> <span id="qoa_prereq_h" /> <span id="qoa_steps_h" />

<Steps>
  <Step title="获取 API Key">
    开通 Token Plan，按版本获取 API Key：

    - Token Plan 个人版：[创建或查看 API Key](https://platform.qianwenai.com/home/api-keys)
    - Token Plan 团队版：[分配坐席并获取 API Key](https://platform.qianwenai.com/home/api-keys)
  </Step>

  <Step title="配置模型">
    打开千问 APP 或桌面端，进入**工作助理**，点击**添加模型**，粘贴 Token Plan API Key，点击校验保存。然后在模型面板中选择 Token Plan 模型（如 Qwen3.8-Max）。
  </Step>

  <Step title="验证">
    <span id="qoa-verify-h" />

    在工作助理中发送一条消息，模型正常返回响应即表示配置成功。
  </Step>
</Steps>

## 可用模型 <span id="qoa_models_h" />

| 模型            | 定位           |
| ------------- | ------------ |
| Qwen4-Max     | 旗舰模型，复杂推理与编程 |
| Qwen3.8-Max   | 复杂推理与编程      |
| Qwen3.8-Flash | 快速、低成本       |
| Qwen3.7-Max   | 复杂推理         |
| Qwen3.7-Plus  | 性能与成本均衡      |
| Qwen3.6-Flash | 快速、低成本       |

## 错误码 <span id="qoa-error-h" />

配置过程中遇到报错，参考对应计费方案的常见问题文档：

- Token Plan：[Token Plan 常见问题](/token-plan/token-plan-faq#tpt-h-errors)

## 常见问题 <span id="qoa_faq_h" />

<AccordionGroup>
  <Accordion title="是否支持按量计费">
    <span id="qoa_faq_plan_h" />

    千问工作助理仅支持 Token Plan（个人版和团队版），不支持按量计费。
  </Accordion>

  <Accordion title="手机 APP 找不到 Token Plan 模型入口">
    <span id="qoa_faq_version_h" />

    请确认千问 APP 已升级到 7.1.2 及以上版本。低版本不支持此功能。
  </Accordion>

  <Accordion title="校验 API Key 失败">
    <span id="qoa_faq_error_h" />

    请确认使用的是 Token Plan API Key，而非按量计费的 API Key。不同计费方案的凭证不通用。更多错误信息请参考 [Token Plan 常见问题](/token-plan/token-plan-faq#tpt-h-errors)。
  </Accordion>
</AccordionGroup>
