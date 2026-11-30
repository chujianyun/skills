> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# DeepSeek Harness

> 在千问AI平台中使用 DeepSeek Harness

<Note>
  使用 qwen4-max 时，需要显式缓存可添加 `compat.cacheControlFormat: anthropic`；需要更高输出可设置 `maxTokens: 262144`。qwen4-max 的上下文长度为 1M Token；非思考模式最大输出 131,072 Token，思考与最终回答合计最大 262,144 Token；默认 reasoning\_effort=high，thinking\_budget=131072。
</Note>

## 安装 DeepSeek Harness

1. 安装 [Node.js](https://nodejs.org/en/download/)（v22.19.0 或 v24.0.0 及以上版本）。
2. 在终端中执行以下命令启动 DeepSeek Harness Web UI：

```bash
npx @deepseek-ai/dsh web
```

命令执行后，Web UI 默认运行在 `http://127.0.0.1:3080`。

## 快速开始

<Steps>
  <Step title="启动 Web UI">
    运行以下命令启动 DeepSeek Harness Web UI：

    ```bash
    dsh web
    ```

    默认地址为 `http://127.0.0.1:3080`，本机启动时会自动打开浏览器。
  </Step>

  <Step title="获取 API Key">
    根据计费方案获取对应的 API Key：

    - Token Plan 个人版：[创建或查看 API Key](https://platform.qianwenai.com/home/api-keys)
    - Token Plan 团队版：[分配坐席并获取 API Key](https://platform.qianwenai.com/home/api-keys)
    - 按量计费：[按量付费 API Key](https://platform.qianwenai.com/home/api-keys)
  </Step>

  <Step title="配置模型">
    在 Web UI 中进入 **设置 → 模型**，点击 **添加模型提供商**，切换到 **自定义模型 API**。

    <Tabs>
      <Tab title="Token Plan">
| 配置项         | 值                                                                                                                                                |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| Provider ID | `qianwen-token-plan`                                                                                                                             |
| 显示名称        | Qianwen AI Platform                                                                                                                              |
| 基础 URL      | `https://token-plan.maas.qianwenaiapi.com/compatible-mode/v1`                                                                                    |
| API 协议      | OpenAI Chat Completions                                                                                                                          |
| API 密钥      | 上一步获取的 Token Plan API Key                                                                                                                        |
| 模型          | 填写[个人版](/token-plan/personal/token-plan-personal-overview#tppo-h-models)或[团队版](/token-plan/team/token-plan-team-overview#tpto-h-models)支持的文本生成模型 |
      </Tab>

      <Tab title="按量计费">
| 配置项         | 值                                                  |
| ----------- | -------------------------------------------------- |
| Provider ID | `qianwen`                                          |
| 显示名称        | Qianwen AI Platform                                |
| 基础 URL      | `https://maas.qianwenaiapi.com/compatible-mode/v1` |
| API 协议      | OpenAI Chat Completions                            |
| API 密钥      | 上一步获取的按量付费 API Key                                 |
| 模型          | 例如 `qwen3.8-max`、`qwen3.8-flash`                   |
      </Tab>
    </Tabs>

    保存后，在 Web UI 的模型选择器中选择已添加的模型。
  </Step>

  <Step title="验证">
    在 Web UI 中发送一条消息，模型正常返回响应即表示配置成功。
  </Step>
</Steps>

## 通过配置文件接入

除了上述方式，也可以通过配置文件接入。

<Steps>
  <Step title="打开或新建配置文件">
    `~/.dsh/profiles/web/cordis.patch.yml`
  </Step>

  <Step title="写入配置">
    按计费方案添加以下配置。只添加对应条目，不要覆盖已有配置。启动前设置 `DASHSCOPE_API_KEY` 环境变量：

    ```bash
    export DASHSCOPE_API_KEY="REDACTED"
    ```

    <Tabs>
      <Tab title="Token Plan 个人版">
        ```yaml
        - id: llm-pi-ai
          config:
            providers:
              qianwen-token-plan:
                apiKeyEnv: DASHSCOPE_API_KEY
                api: openai-completions
                baseURL: https://token-plan.maas.qianwenaiapi.com/compatible-mode/v1
                models:
                  - id: auto
                  - id: qwen4-max
                  - id: qwen3.8-max
                  - id: qwen3.8-flash
                  - id: qwen3.7-max
                  - id: qwen3.7-plus
                  - id: qwen3.6-flash
                  - id: deepseek-v4.1-flash
                  - id: deepseek-v4.1-flash-1017
                  - id: deepseek-v4-pro
                  - id: deepseek-v4-pro-0813
                  - id: deepseek-v4-flash-0731
                  - id: glm-5.3
                  - id: glm-5.2
        ```
      </Tab>

      <Tab title="Token Plan 团队版">
        ```yaml
        - id: llm-pi-ai
          config:
            providers:
              qianwen-token-plan:
                apiKeyEnv: DASHSCOPE_API_KEY
                api: openai-completions
                baseURL: https://token-plan.maas.qianwenaiapi.com/compatible-mode/v1
                models:
                  - id: auto
                  - id: qwen4-max
                  - id: qwen3.8-max
                  - id: qwen3.8-flash
                  - id: qwen3.7-max
                  - id: qwen3.7-plus
                  - id: qwen3.6-plus
                  - id: qwen3.6-flash
                  - id: deepseek-v4.1-flash
                  - id: deepseek-v4.1-flash-1017
                  - id: deepseek-v4-pro
                  - id: deepseek-v4-pro-0813
                  - id: deepseek-v4-flash-0731
                  - id: kimi-k2.7-code
                  - id: kimi-k2.6
                  - id: kimi-k2.5
                  - id: glm-5.3
                  - id: glm-5.2
                  - id: glm-5.1
                  - id: glm-5
                  - id: MiniMax-M2.5
        ```
      </Tab>

      <Tab title="按量计费">
        ```yaml
        - id: llm-pi-ai
          config:
            providers:
              qianwen:
                apiKeyEnv: DASHSCOPE_API_KEY
                api: openai-completions
                baseURL: https://maas.qianwenaiapi.com/compatible-mode/v1
                models:
                  - id: qwen3.8-max
                  - id: qwen3.7-plus
                  - id: qwen3.8-flash
                  - id: deepseek-v4-pro-0813
                  - id: deepseek-v4.1-flash
        ```
      </Tab>
    </Tabs>
  </Step>
</Steps>

保存后重启 DeepSeek Harness，在模型选择器中选择已添加的模型。

## 错误码

配置过程中遇到报错，参考对应计费方案的常见问题文档：

- Token Plan：[Token Plan 常见问题](/token-plan/token-plan-faq)
- 按量计费：[错误码](/api-reference/preparation/error-messages)

## 常见问题

### Fetch available models 返回 401

千问AI平台 OpenAI 兼容端点不提供 `GET /models` 接口，点击 **Fetch available models** 会返回 401 或 404。该按钮可忽略，在模型目录中手动输入模型 ID 即可。

### 报错 MISSING\_CREDENTIAL

在 Web UI 的 **设置 → 模型** 中重新输入 API Key 并保存；或确认环境变量 `DASHSCOPE_API_KEY` 已设置并重启 DeepSeek Harness。

### 配置后找不到已添加的模型

重启 DeepSeek Harness，再在 Web UI 的模型选择器中选择。新增模型时，在 **设置 → 模型** 中编辑该提供商，在模型目录中添加模型 ID 并保存；也可以编辑 `cordis.patch.yml` 的 `models`。
