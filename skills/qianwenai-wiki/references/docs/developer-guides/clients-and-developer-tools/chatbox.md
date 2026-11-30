> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Chatbox

> 在 Chatbox 中使用千问AI平台模型

Chatbox 是一款跨平台 AI 客户端应用，可以通过 Token Plan 个人版、Token Plan 团队版或按量计费接入千问AI平台。

## 快速开始 <span id="cb-config-h" />

<Steps>
  <Step title="获取 API Key">
    根据计费方案获取对应的 API Key：

    - Token Plan 个人版：[创建或查看 API Key](https://platform.qianwenai.com/home/api-keys)
    - Token Plan 团队版：[分配坐席并获取 API Key](https://platform.qianwenai.com/home/api-keys)
    - 按量计费：[千问AI平台 API Key](https://platform.qianwenai.com/home/api-keys)
  </Step>

  <Step title="配置模型">
    前往 [Chatbox 官网](https://chatboxai.app/zh)，根据操作系统下载并安装，或直接使用网页版。在 Chatbox 中点击左下角的**设置**，点击**模型提供方**，点击底部的**添加**。填写**名称**，**API 模式**选择 **OpenAI API 兼容**，点击**添加**。按计费方案填写配置：

    <Tabs>
      <Tab title="Token Plan">
| 配置项    | 值                                                                                                                                                |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| API 主机 | `https://token-plan.maas.qianwenaiapi.com/compatible-mode/v1`                                                                                    |
| API 密钥 | Token Plan 个人版或团队版专属 API Key                                                                                                                     |
| 模型     | 填写[个人版](/token-plan/personal/token-plan-personal-overview#tppo-h-models)或[团队版](/token-plan/team/token-plan-team-overview#tpto-h-models)支持的文本生成模型 |
      </Tab>

      <Tab title="按量计费">
        按实际调用量后付费。

| 配置项    | 值                                                                                                      |
| ------ | ------------------------------------------------------------------------------------------------------ |
| API 主机 | `https://maas.qianwenaiapi.com/compatible-mode/v1`                                                     |
| API 密钥 | 千问AI平台 [API Key](/developer-guides/administration/api-keys)                                            |
| 模型     | `qwen3.8-max` 或 `qwen3.8-flash`；可用模型见[支持的模型](/developer-guides/getting-started/text-generation-models) |
      </Tab>
    </Tabs>

    API 路径无需填写。
  </Step>

  <Step title="验证">
    <span id="cb-verify-h" />

    点击**新建**，在**模型 ID** 填入上表中的模型并保存。在对话框中选择该模型，发送"你好"，模型正常返回响应即配置成功。
  </Step>
</Steps>

## 错误码 <span id="cb-faq-errorcode-h" />

配置过程中遇到报错，参考对应计费方案的常见问题文档：

- Token Plan：[Token Plan 常见问题](/token-plan/token-plan-faq)
- 按量计费：[错误码排查](/api-reference/preparation/error-messages)

## 常见问题 <span id="cb-faq-h" />

<AccordionGroup>
  <Accordion title="调用时报错 401 Unauthorized">
    <span id="cb-faq-401-h" />

    可能原因：

    - API Key 与所选计费方案不匹配。Token Plan 和按量计费的 API Key 互不通用。
    - API Key 复制不完整，或包含多余的空格。

    使用对应方案的专属 API Key，并重新复制完整 Key。
  </Accordion>
</AccordionGroup>
