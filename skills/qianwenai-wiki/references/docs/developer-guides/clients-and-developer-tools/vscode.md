> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# VS Code

> 在 VS Code 中使用千问AI平台模型。

## 快速开始

<Steps>
  <Step title="获取 API Key">
    根据计费方案获取 API Key：

    - Token Plan：[Token Plan API Key](https://platform.qianwenai.com/home/api-keys)
    - 按量计费：[千问AI平台 API Key](https://platform.qianwenai.com/home/api-keys)
  </Step>

  <Step title="打开模型管理">
    在 VS Code 中执行 `Chat: Manage Language Models`，选择 **Add Models** > **Custom Endpoint**，协议选择 **Chat Completions**。
  </Step>

  <Step title="填写连接信息">
    按向导填写组名、显示名称和所选方案的 API Key。向导会为 `apiKey` 生成安全输入引用，不要写入明文 API Key。
  </Step>

  <Step title="选择模型">
    按计费方案填写连接地址和模型：

    <Tabs>
      <Tab title="Token Plan">
        - Base URL：`https://token-plan.maas.qianwenaiapi.com/compatible-mode/v1`
        - 完整 `url`：`https://token-plan.maas.qianwenaiapi.com/compatible-mode/v1/chat/completions`
        - 模型：填写[个人版](/token-plan/personal/token-plan-personal-overview#tppo-h-models)或[团队版](/token-plan/team/token-plan-team-overview#tpto-h-models)支持的文本生成模型
      </Tab>

      <Tab title="按量计费">
        - Base URL：`https://maas.qianwenaiapi.com/compatible-mode/v1`
        - 完整 `url`：`https://maas.qianwenaiapi.com/compatible-mode/v1/chat/completions`
        - 模型：例如 `qwen3.8-max` 或 `qwen3.8-flash`
      </Tab>
    </Tabs>
  </Step>

  <Step title="配置模型参数">
    在 `chatLanguageModels.json` 中配置以下字段：

    - `vendor`：`customendpoint`
    - `apiType`：`chat-completions`
    - `models[].id`：上一步的模型 ID
    - `models[].name`：自定义显示名称
    - `models[].url`：上一步的完整 `url`
    - `models[].toolCalling`、`vision`、`maxInputTokens`、`maxOutputTokens`：按模型规格填写

    先确认方案支持该模型，再查阅[模型列表](/models/model-list)；输入与输出 Token 数之和不超过模型上下文长度。字段说明见 [VS Code 官方文档](https://code.visualstudio.com/docs/agent-customization/language-models)。
  </Step>

  <Step title="验证">
    在 Chat 的模型选择器中选择已配置的模型，发送“你好”。收到回复即表示接入成功。
  </Step>
</Steps>

## 常见问题

<AccordionGroup>
  <Accordion title="模型未出现在 VS Code Chat 的模型选择器中">
    保存 `chatLanguageModels.json` 后重启 VS Code，再检查模型选择器。
  </Accordion>

  <Accordion title="无法调用模型或返回 401">
    确认 API Key、Base URL 和模型属于同一方案。Token Plan 与按量计费的 API Key 互不通用。
  </Accordion>

  <Accordion title="组织策略限制 BYOK">
    联系 Copilot Business / Enterprise 管理员确认 **Bring Your Own Language Model Key in VS Code** 策略。
  </Accordion>
</AccordionGroup>
