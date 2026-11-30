> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# ZCode

> 在 ZCode 中使用千问AI平台模型。

## 快速开始

<Steps>
  <Step title="获取 API Key">
    根据计费方案获取 API Key：

    - Token Plan：[Token Plan API Key](https://platform.qianwenai.com/home/api-keys)
    - 按量计费：[千问AI平台 API Key](https://platform.qianwenai.com/home/api-keys)
  </Step>

  <Step title="添加供应商">
    在 ZCode 中进入模型设置，在左侧供应商列表底部添加供应商，填写自定义名称。
  </Step>

  <Step title="选择协议和 Base URL">
    ZCode 支持 Anthropic 和 OpenAI 协议，Base URL 不追加 `/chat/completions`。

    <Tabs>
      <Tab title="Token Plan">
        - OpenAI Base URL：`https://token-plan.maas.qianwenaiapi.com/compatible-mode/v1`
        - Anthropic Base URL：`https://token-plan.maas.qianwenaiapi.com/apps/anthropic`
      </Tab>

      <Tab title="按量计费">
        - OpenAI Base URL：`https://maas.qianwenaiapi.com/compatible-mode/v1`
        - Anthropic Base URL：`https://maas.qianwenaiapi.com/apps/anthropic`
      </Tab>
    </Tabs>
  </Step>

  <Step title="填写 API Key">
    填入所选方案的 API Key。
  </Step>

  <Step title="填写模型并保存">
    按计费方案填写模型 ID，开启启用开关后保存：

    - Token Plan：填写[个人版](/token-plan/personal/token-plan-personal-overview#tppo-h-models)或[团队版](/token-plan/team/token-plan-team-overview#tpto-h-models)支持的文本生成模型
    - 按量计费：例如 `qwen3.8-max` 或 `qwen3.8-flash`
  </Step>

  <Step title="验证">
    在 ZCode 中选择已添加的模型，发送一条测试消息。收到模型回复即表示接入成功。
  </Step>
</Steps>

## 常见问题

<AccordionGroup>
  <Accordion title="模型未出现在 ZCode 的模型列表中">
    确认已添加模型、开启启用开关并保存配置。返回模型设置检查供应商和模型条目是否完整。
  </Accordion>

  <Accordion title="无法调用模型或返回 401">
    确认 API Key、Base URL 和模型属于同一方案。Token Plan 与按量计费的 API Key 互不通用。
  </Accordion>

  <Accordion title="请求返回 404 或提示端点不存在">
    检查 Base URL 是否误加了 `/chat/completions`。ZCode 使用 Base URL，不追加该路径。
  </Accordion>
</AccordionGroup>
