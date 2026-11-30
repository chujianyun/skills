> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Trae

> 在 Trae 中使用千问AI平台模型。

## 快速开始

登录后按以下步骤配置。

<Steps>
  <Step title="获取 API Key">
    根据计费方案获取对应的 API Key：

    - Token Plan：[Token Plan API Key](https://platform.qianwenai.com/home/api-keys)
    - 按量计费：[千问AI平台 API Key](https://platform.qianwenai.com/home/api-keys)
  </Step>

  <Step title="配置模型">
    在 Trae 中前往**设置** > **模型**，点击**添加模型**。

    <Tabs>
      <Tab title="Token Plan">
        选择**自定义模型**，按下表填写：

| 配置项    | 值                                                                                                                                                |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| API 格式 | 兼容 OpenAI                                                                                                                                        |
| 请求地址   | `https://token-plan.maas.qianwenaiapi.com/compatible-mode/v1`                                                                                    |
| 模型 ID  | 填写[个人版](/token-plan/personal/token-plan-personal-overview#tppo-h-models)或[团队版](/token-plan/team/token-plan-team-overview#tpto-h-models)支持的文本生成模型 |
| API 密钥 | 上一步获取的 Token Plan API Key                                                                                                                        |
      </Tab>

      <Tab title="按量计费">
        选择**阿里云**，填写上一步获取的千问AI平台 API Key，选择套餐支持的文本生成模型。
      </Tab>
    </Tabs>
  </Step>

  <Step title="验证">
    在对话框右下角的模型列表中选择已配置的模型，发送一条消息。收到回复即表示配置成功。
  </Step>
</Steps>

## 错误码

配置过程中遇到报错，参考对应计费方案的常见问题文档：

- Token Plan：[Token Plan 常见问题](/token-plan/token-plan-faq)
- 按量计费：[错误码](/api-reference/preparation/error-messages)

## 常见问题

<AccordionGroup>
  <Accordion title="调用时报错 401 Unauthorized">
    API Key 与所选方案不匹配，或订阅已过期。确认 API Key 类型与所选方案一致，并重新获取、填写。
  </Accordion>

  <Accordion title="调用时报错模型不存在">
    模型 ID 与所选方案不匹配。选择对应方案支持的文本生成模型。
  </Accordion>
</AccordionGroup>
