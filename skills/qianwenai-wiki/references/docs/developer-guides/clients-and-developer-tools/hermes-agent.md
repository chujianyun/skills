> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Hermes Agent

> 在 Hermes Agent 中使用千问AI平台模型

<Note>
  使用 qwen4-max 时，`provider` 必须保持 `custom`，不要设为 `anthropic`，否则模型名会被改写并返回 400。qwen4-max 的上下文长度为 1M Token；非思考模式最大输出 131,072 Token，思考与最终回答合计最大 262,144 Token；默认 reasoning\_effort=high，thinking\_budget=131072。
</Note>

## 快速接入 <span id="ha-quickstart-h" />

选择你使用的客户端，完成配置。

<Tabs>
  <Tab title="CLI">
    <Steps>
      <Step title="获取 API Key">
        - Token Plan 个人版：[创建或查看 API Key](https://platform.qianwenai.com/home/api-keys)
        - Token Plan 团队版：[分配坐席并获取 API Key](https://platform.qianwenai.com/home/api-keys)
        - 按量计费：[千问AI平台 API Key](https://platform.qianwenai.com/home/api-keys)
      </Step>

      <Step title="配置模型">
        运行 `hermes model`，按计费方案选择 provider，输入 API Key 并选择模型。

        <Tabs>
          <Tab title="Token Plan">
            1. 选择 `Qwen` > `Alibaba Cloud (Token Plan, China)`。
            2. 输入 Token Plan API Key，Base URL 保持默认。
            3. 选择模型。支持的模型见个人版[支持的模型](/token-plan/personal/token-plan-personal-overview#tppo-h-models)和团队版[支持的模型](/token-plan/team/token-plan-team-overview#tpto-h-models)。
          </Tab>

          <Tab title="按量计费">
            1. 选择 `Qwen` > `Alibaba Cloud DashScope (China)`。
            2. 输入千问AI平台 API Key。
            3. Base URL 填写 `https://maas.qianwenaiapi.com/compatible-mode/v1`。
            4. 选择模型。支持的模型见[支持的模型](/api-reference/chat/openai-chat)。
          </Tab>
        </Tabs>

        <Note>
          provider 列表中的模型可能多于当前套餐支持的模型，实际可用模型以套餐支持列表为准。
        </Note>
      </Step>

      <Step title="验证">
        <span id="ha-verify-h" />

        运行以下命令验证：

        ```bash
        hermes chat -q "你好"
        ```
      </Step>
    </Steps>
  </Tab>

  <Tab title="桌面版">
    <span id="ha-desktop-h" />

    <Steps>
      <Step title="配置模型">
        按[通过配置文件接入](#ha-manual-h)写入对应方案的配置，或先在 CLI 中完成配置。
      </Step>

      <Step title="选择模型">
        打开 Hermes Desktop，进入 **Settings → Model**，选择同名 provider 和模型。
      </Step>
    </Steps>
  </Tab>
</Tabs>

## 通过配置文件接入 <span id="ha-plans-h" /> <span id="tp-ha-config-h" /> <span id="ha-manual-h" />

`hermes model` 的 provider 列表从 v2026.8.31 起包含千问AI平台。列表中没有时，按以下步骤接入。

<Steps>
  <Step title="打开或新建配置文件">
    - macOS / Linux / WSL2：`~/.hermes/config.yaml`
    - Windows：`%LOCALAPPDATA%\hermes\config.yaml`
  </Step>

  <Step title="写入配置">
    将 `YOUR_API_KEY` 替换为对应方案的 API Key。将配置写入 `model` 部分。

    <Tabs>
      <Tab title="Token Plan">
        <span id="ha-tpp-h" />

        <span id="ha-tp-h" />

        **OpenAI 兼容协议**

        ```yaml
        model:
          default: auto
          provider: custom
          base_url: https://token-plan.maas.qianwenaiapi.com/compatible-mode/v1
          api_key: YOUR_API_KEY
        ```

        **Anthropic 兼容协议**

        ```yaml
        model:
          default: auto
          provider: custom
          base_url: https://token-plan.maas.qianwenaiapi.com/apps/anthropic
          api_mode: anthropic_messages
          api_key: YOUR_API_KEY
        ```
      </Tab>

      <Tab title="按量计费">
        <span id="ha-payg-h" />

        <span id="ha-payg-config-h" />

        **OpenAI 兼容协议**

        ```yaml
        model:
          default: qwen3.8-max
          provider: custom
          base_url: https://maas.qianwenaiapi.com/compatible-mode/v1
          api_key: YOUR_API_KEY
        ```

        **Anthropic 兼容协议**

        ```yaml
        model:
          default: qwen3.8-max
          provider: custom
          base_url: https://maas.qianwenaiapi.com/apps/anthropic
          api_mode: anthropic_messages
          api_key: YOUR_API_KEY
        ```
      </Tab>
    </Tabs>
  </Step>

  <Step title="验证">
    保存后运行 `hermes chat -q "你好"` 验证。
  </Step>
</Steps>

## 错误码 <span id="ha-faq-error-h" />

配置过程中遇到报错，参考对应计费方案的常见问题文档：

- Token Plan：[Token Plan 常见问题](/token-plan/token-plan-faq)
- 按量计费：[错误码](/api-reference/preparation/error-messages)

## 常见问题 <span id="ha-faq-h" />

<AccordionGroup>
  <Accordion title="hermes model 中没有千问AI平台">
    通过[配置文件接入](#ha-manual-h)。 <span id="ha-faq-provider-h" />
  </Accordion>

  <Accordion title="模型不可用">
    `hermes model` 的模型列表可能包含当前套餐不支持的模型。按对应套餐的支持列表选择，或选择 `Enter custom model name` 后输入模型 ID。 <span id="ha-faq-model-h" />
  </Accordion>
</AccordionGroup>
