> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Cline

> 在 Cline 中使用千问AI平台模型

Cline 是一款 VSCode 智能编程插件，可以通过 Token Plan 个人版、Token Plan 团队版或按量计费接入千问AI平台。

## 快速开始 <span id="cline-quickstart-h" /> <span id="cline_install_h2" /> <span id="cline_config_h2" />

<Steps>
  <Step title="获取 API Key">
    根据所选计费方案获取 API Key：

    - Token Plan 个人版：[创建或查看 API Key](https://platform.qianwenai.com/home/api-keys)
    - Token Plan 团队版：[分配坐席并获取 API Key](https://platform.qianwenai.com/home/api-keys)
    - 按量计费：[千问AI平台 API Key](https://platform.qianwenai.com/home/api-keys)
  </Step>

  <Step title="配置模型">
    下载并安装 [VSCode](https://code.visualstudio.com/)，在扩展商店搜索 `Cline` 并安装。安装完成后，点击左侧边栏的 Cline 图标进入配置界面，点击 **Bring my own API key**，将 API Provider 设为 **OpenAI Compatible**，按所选方案填写。已配置过 Cline 时，点击右上角设置图标进入配置界面。

    <Tabs>
      <Tab title="Token Plan">
        <span id="cline_tpp_h3" />

        <span id="cline_tp_h3" />

| 配置项          | 值                                                                                                                                                |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| API Provider | 选择 **OpenAI Compatible**                                                                                                                         |
| Base URL     | `https://token-plan.maas.qianwenaiapi.com/compatible-mode/v1`                                                                                    |
| API Key      | Token Plan API Key                                                                                                                               |
| Model ID     | 填写[个人版](/token-plan/personal/token-plan-personal-overview#tppo-h-models)或[团队版](/token-plan/team/token-plan-team-overview#tpto-h-models)支持的文本生成模型 |
      </Tab>

      <Tab title="按量计费">
        <span id="cline_payg_h3" />

| 配置项          | 值                                                  |
| ------------ | -------------------------------------------------- |
| API Provider | 选择 **OpenAI Compatible**                           |
| Base URL     | `https://maas.qianwenaiapi.com/compatible-mode/v1` |
| API Key      | 千问AI平台 API Key                                     |
| Model ID     | 例如 `qwen3.8-max` 或 `qwen3.8-flash`                 |
      </Tab>
    </Tabs>
  </Step>

  <Step title="验证">
    <span id="cline-verify-h" />

    在 Cline 对话面板发送一条消息，模型正常返回响应即表示配置成功。
  </Step>
</Steps>

## 接入 CLI 工具 <span id="cline_cli_h" />

[千问AI平台 CLI](/api-reference/preparation/cli) 安装时会向 `~/.cline/skills/` 注册 Skill，Cline 可以通过对话调用平台能力。前置要求 [Node.js](https://nodejs.org/zh-cn/download) 18+。

<Steps>
  <Step title="安装 CLI">
    在 Cline 对话中执行：

    ```plaintext
    请帮我全局安装千问AI平台 CLI 命令行工具：npm install -g @qianwenai/qianwen-cli
    ```
  </Step>

  <Step title="配置 API Key">
    前往[千问AI平台控制台](https://platform.qianwenai.com/home/api-keys)获取 API Key，然后在对话中让 Cline 配置该 API Key。
  </Step>
</Steps>

## 错误码 <span id="cline_faq_error_h3" />

配置过程中遇到报错，参考对应计费方案的常见问题文档：

- Token Plan：[Token Plan 常见问题](/token-plan/token-plan-faq)
- 按量计费：[错误码](/api-reference/preparation/error-messages)

## 常见问题 <span id="cline_faq_h2" />

<AccordionGroup>
  <Accordion title="报错 401 Incorrect API key provided">
    <span id="cline_faq_401_h3" />

    可能原因：

    - API Key 与 Base URL 不匹配。不同计费方案的 API Key 不通用，请确认 API Key 和 Base URL 来自同一方案。
  </Accordion>

  <Accordion title="报错 400 InternalError.Algo.InvalidParameter">
    <span id="cline_faq_qwq_h3" />

    使用 Qwen3 思考模式或 QwQ 模型时，在设置界面点击 `MODEL CONFIGURATION`，勾选 **Enable R1 messages format**。
  </Accordion>
</AccordionGroup>
