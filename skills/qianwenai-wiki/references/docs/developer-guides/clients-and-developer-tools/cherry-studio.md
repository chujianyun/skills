> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Cherry Studio

> 在 Cherry Studio 中使用千问AI平台模型

Cherry Studio 是一款开源 AI 桌面客户端，可以通过 Token Plan 个人版、Token Plan 团队版或按量计费接入千问AI平台。

## 快速开始 <span id="cs-quickstart-h" />

<Steps>
  <Step title="获取 API Key">
    根据计费方案获取对应的 API Key：

    - Token Plan 个人版：[创建或查看 API Key](https://platform.qianwenai.com/home/api-keys)
    - Token Plan 团队版：[分配坐席并获取 API Key](https://platform.qianwenai.com/home/api-keys)
    - 按量计费：[千问AI平台 API Key](https://platform.qianwenai.com/home/api-keys)
  </Step>

  <Step title="配置模型">
    <span id="connect_bailian_h" />

    前往 [Cherry Studio 下载页面](https://www.cherry-ai.com/download)下载并安装 Cherry Studio，打开后点击右上角的设置按钮，在**模型**栏点击**添加**，填写供应商名称（例如 `千问AI平台`），提供商类型选择 **OpenAI**。按计费方案填写配置：

    <Tabs>
      <Tab title="Token Plan">
        <span id="tpp_config_h" />

        <span id="tp_config_h" />

| 配置项    | 值                                                                                                                                                |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| API 密钥 | Token Plan 个人版或团队版专属 API Key                                                                                                                     |
| API 地址 | `https://token-plan.maas.qianwenaiapi.com/compatible-mode/v1`                                                                                    |
| 模型     | 填写[个人版](/token-plan/personal/token-plan-personal-overview#tppo-h-models)或[团队版](/token-plan/team/token-plan-team-overview#tpto-h-models)支持的文本生成模型 |
      </Tab>

      <Tab title="按量计费">
        <span id="payg_config_h" />

        按实际调用量后付费。

| 配置项    | 值                                                                                                                    |
| ------ | -------------------------------------------------------------------------------------------------------------------- |
| API 密钥 | 千问AI平台 [API Key](/api-reference/preparation/api-key)                                                                 |
| API 地址 | `https://maas.qianwenaiapi.com/compatible-mode/v1`                                                                   |
| 模型     | `qwen3.8-max` 或 `qwen3.8-flash`；可用模型见 [OpenAI 兼容接口支持的模型](/api-reference/toolkitframework/openai-compatible/overview) |
      </Tab>
    </Tabs>
  </Step>

  <Step title="验证">
    <span id="verify_h" />

    在**模型 ID** 填入模型，点击**添加**。返回对话界面，选择刚添加的模型并发送任意消息，模型正常返回响应即配置成功。
  </Step>
</Steps>

## 错误码 <span id="faq_error_h3" />

配置过程中遇到报错，参考对应计费方案的常见问题文档：

- Token Plan：[Token Plan 常见问题](/token-plan/token-plan-faq)
- 按量计费：[错误码](/api-reference/preparation/error-messages)

## 常见问题 <span id="18040c60b4sve" />

<AccordionGroup>
  <Accordion title="调用时报错 401 Unauthorized">
    <span id="cs-faq-401-h" />

    可能原因：

    - API Key 与所选计费方案不匹配。Token Plan 和按量计费的 API Key 互不通用。

    使用对应方案的专属 API Key 后重试。
  </Accordion>

  <Accordion title="报错 The value of the enable_thinking parameter is restricted to True">
    <span id="b17bed2ce46hy" />

    **原因**：该模型仅支持在思考模式下运行，但调用时未开启思考模式。

    **解决方案**：在客户端中开启思考模式。
  </Accordion>

  <Accordion title="接入按量计费时，有免费额度但产生了费用">
    <span id="4ed36453edmeh" />

    可能的原因：

    - **额度按模型独立计算**：各模型的免费额度相互独立，不可跨模型共享。
    - **数据更新延迟**：工作台显示的免费额度数据每小时更新。即使工作台显示仍有余量，实际额度也可能已耗尽。

    可通过[如何查看产生费用的模型？](/resources/free-quota)及[如何查看模型调用记录？](/resources/free-quota)确认费用详情。
  </Accordion>
</AccordionGroup>
