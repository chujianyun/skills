> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Cursor

> 在 Cursor 中使用千问AI平台模型

Cursor 是一款 AI 驱动的代码编辑器，可以通过按量计费、Token Plan 个人版或 Token Plan 团队版接入千问AI平台。

## 快速开始 <span id="cursor-quickstart-h" />

<Steps>
  <Step title="获取 API Key">
    根据所选计费方案获取 API Key：

    - Token Plan 个人版：[创建或查看 API Key](https://platform.qianwenai.com/home/api-keys)
    - Token Plan 团队版：[分配坐席并获取 API Key](https://platform.qianwenai.com/home/api-keys)
    - 按量计费：[千问AI平台 API Key](https://platform.qianwenai.com/home/api-keys)
  </Step>

  <Step title="配置模型">
    通过 [Cursor 官网](https://cursor.com/features)下载并安装 Cursor。在 Cursor 中打开 **Cursor Settings** > **Models**，开启 **OpenAI API Key** 和 **Override OpenAI Base URL**，按所选方案填写。

    <Tabs>
      <Tab title="Token Plan">
| 配置项      | 值                                                                                                                                                                 |
| -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Base URL | `https://token-plan.maas.qianwenaiapi.com/compatible-mode/v1`                                                                                                     |
| API Key  | Token Plan 个人版或团队版专属 API Key                                                                                                                                      |
| 模型       | 填写[个人版](/token-plan/personal/token-plan-personal-overview#tppo-h-models)或[团队版](/token-plan/team/token-plan-team-overview#tpto-h-models)支持的文本生成模型；部分模型需要设置别名，见常见问题 |
      </Tab>

      <Tab title="按量计费">
| 配置项      | 值                                                                                                         |
| -------- | --------------------------------------------------------------------------------------------------------- |
| Base URL | `https://maas.qianwenaiapi.com/compatible-mode/v1`                                                        |
| API Key  | 千问AI平台 [API Key](/developer-guides/administration/api-keys)                                               |
| 模型       | 例如 `qwen3.8-max` 或 `qwen3.8-flash`；可用模型见[支持的模型](/developer-guides/getting-started/text-generation-models) |
      </Tab>
    </Tabs>
  </Step>

  <Step title="验证">
    <span id="cursor-verify-h" />

    在 Cursor 聊天面板发送一条消息，模型正常返回响应即表示配置成功。
  </Step>
</Steps>

## 错误码 <span id="faq_error_h3" />

配置过程中遇到报错，参考对应计费方案的常见问题文档：

- Token Plan：[Token Plan 常见问题](/token-plan/token-plan-faq)
- 按量计费：[错误码排查](/api-reference/preparation/error-messages)

## 常见问题

<AccordionGroup>
  <Accordion title="在 Cursor 中无法调用已添加的模型">
    报错信息如下：

    - The model xxx does not work with your current plan or api key.
    - Named models unavailable Free plans can only use Auto. Switch to Auto or upgrade plans to continue.

    **原因**：Cursor 免费版仅支持 Auto 模式，不支持调用自定义模型。

    **解决方案**：升级至 **Cursor Pro 及以上套餐**。
  </Accordion>

  <Accordion title="配置完成后找不到添加的模型">
    在聊天面板关闭 **Auto** 模式，在模型下拉栏选择所需模型。
  </Accordion>

  <Accordion title="部分模型名称无法调用">
    部分模型 ID 与 Cursor 内置模型名冲突，需要改写为连字符形式：

    - glm-5.3 写为 `glm-5-3`，glm-5.2 写为 `glm-5-2`，glm-5.1 写为 `glm-5-1`，glm-5 写为 `glm-5-0`
    - kimi-k2.6 写为 `kimi-k2-6`，kimi-k2.5 写为 `kimi-k2-5`

    各方案支持的模型不同，以对应支持列表为准。
  </Accordion>

  <Accordion title="调用模型报错 &#x22;We're having trouble connecting to the model provider.&#x22; 或 &#x22;Unauthorized User API key&#x22;">
    请逐项排查：

    - API Key、Base URL 和模型名称是否与所选计费方案一致。不同方案的凭证不通用。
    - 模型名称是否需要改写，参见上一条。
  </Accordion>
</AccordionGroup>
