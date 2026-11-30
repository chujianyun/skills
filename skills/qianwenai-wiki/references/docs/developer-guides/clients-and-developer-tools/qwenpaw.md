> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# QwenPaw

> 在 QwenPaw 中使用千问AI平台模型

QwenPaw（原 CoPaw）是 AgentScope 团队开源的个人 AI 助手，支持本地或云端部署，可通过 Token Plan 个人版、Token Plan 团队版或按量计费接入千问AI平台。

<Note>
  使用 qwen4-max 时，1.1.x 默认 `max_tokens=8192`，需在 `generate_kwargs.max_tokens` 中调大；2.2.x 也建议显式设置。qwen4-max 的上下文长度为 1M Token；非思考模式最大输出 131,072 Token，思考与最终回答合计最大 262,144 Token；默认 reasoning\_effort=high，thinking\_budget=131072。
</Note>

## 安装 QwenPaw

推荐 pip 包或一键安装脚本。Docker、桌面端、ModelScope 在线运行等方式参考 [QwenPaw 官方文档](https://qwenpaw.agentscope.io/)。

<Tabs>
  <Tab title="一键脚本">
    脚本自动安装 uv、创建虚拟环境并下载依赖，无需手动配置 Python。根据操作系统选择对应命令：

    - macOS / Linux：

    ```bash
    curl -fsSL https://qwenpaw.agentscope.io/install.sh | bash
    ```

    - Windows（CMD）：

    ```bash
    curl -fsSL https://qwenpaw.agentscope.io/install.bat -o install.bat && install.bat
    ```

    - Windows（PowerShell）：

    ```powershell
    irm https://qwenpaw.agentscope.io/install.ps1 | iex
    ```

    安装完成后，在新终端执行：

    ```bash
    qwenpaw init --defaults
    qwenpaw app
    ```
  </Tab>

  <Tab title="pip 安装">
    需 Python 3.10 \~ 3.13：

    ```bash
    pip install qwenpaw
    qwenpaw init --defaults
    qwenpaw app
    ```
  </Tab>
</Tabs>

启动后访问 `http://127.0.0.1:8088/` 打开 QwenPaw Console。

## 快速开始

<Steps>
  <Step title="获取 API Key">
    根据计费方案获取对应的 API Key：

    - Token Plan 个人版：[创建或查看 API Key](https://platform.qianwenai.com/home/api-keys)
    - Token Plan 团队版：[分配坐席并获取 API Key](https://platform.qianwenai.com/home/api-keys)
    - 按量计费：[千问AI平台 API Key](https://platform.qianwenai.com/home/api-keys)
  </Step>

  <Step title="配置模型">
    ```bash
    qwenpaw models config
    ```

    按提示依次选择提供商、粘贴 API Key、选择模型。提供商对应关系：

    - Token Plan：**Aliyun Token Plan**（`aliyun-tokenplan`）
    - 按量计费：**DashScope**（`dashscope`）
  </Step>

  <Step title="验证">
    ```bash
    qwenpaw task -i "你好"
    ```

    返回 `status: success` 即配置成功。
  </Step>
</Steps>

## 通过控制台接入

也可以使用 Console 可视化配置。在 Console 点击**设置** > **模型**，根据计费方案配置对应的提供商。

### Token Plan 个人版

进入内置的 **Aliyun Token Plan** 提供商**设置**页面，填入 API Key。

| 配置项        | 说明                                                                                                                          |
| ---------- | --------------------------------------------------------------------------------------------------------------------------- |
| **API 密钥** | 填入 Token Plan 个人版专属 [API Key](https://platform.qianwenai.com/home/api-keys)。                                                |
| **模型**     | 已预设常用模型。新增模型点击**添加模型**，**模型 ID** 填入 Token Plan 个人版[支持的模型](/token-plan/personal/token-plan-personal-overview#tppo-h-models)。 |

### Token Plan 团队版

进入内置的 **Aliyun Token Plan** 提供商**设置**页面，填入 API Key。

| 配置项        | 说明                                                                                                                  |
| ---------- | ------------------------------------------------------------------------------------------------------------------- |
| **API 密钥** | 填入 Token Plan 团队版专属 [API Key](https://platform.qianwenai.com/home/api-keys)。                                        |
| **模型**     | 已预设常用模型。新增模型点击**添加模型**，**模型 ID** 填入 Token Plan 团队版[支持的模型](/token-plan/team/token-plan-team-overview#tpto-h-models)。 |

### 按量计费

进入内置的 **DashScope** 提供商**设置**页面，填入 API Key。

| 配置项        | 说明                                                                                                                                     |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| **API 密钥** | 填入[千问AI平台 API Key](/api-reference/preparation/api-key)。                                                                                |
| **基础 URL** | `https://maas.qianwenaiapi.com/compatible-mode/v1`                                                                                     |
| **模型**     | 已预设常用模型。新增模型点击**添加模型**，**模型 ID** 填入[支持的模型](/developer-guides/getting-started/text-generation-models)，例如 `qwen3.8-max`、`qwen3.8-flash`。 |

### 设置默认模型

进入**设置** > **模型** > **默认LLM**选择模型并**保存**。聊天页面右上角下拉菜单可临时切换当前会话的提供商和模型。

## 通过配置文件接入

除了上述方式，也可以通过配置文件接入。

<Steps>
  <Step title="打开或新建配置文件">
    `~/.qwenpaw.secret/providers/custom/<provider-id>.json`
  </Step>

  <Step title="写入配置">
    <Tabs>
      <Tab title="Token Plan 个人版">
        将 `YOUR_API_KEY` 替换为 Token Plan 个人版 API Key。

        ```json
        {
          "id": "qianwen-token-plan",
          "name": "Qianwen AI Platform",
          "base_url": "https://token-plan.maas.qianwenaiapi.com/compatible-mode/v1",
          "api_key": "YOUR_API_KEY",
          "chat_model": "OpenAIChatModel",
          "models": [
            {
              "id": "auto",
              "name": "Auto",
              "supports_image": false,
              "max_tokens": 65536,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "qwen4-max",
              "name": "Qwen4 Max",
              "supports_image": true,
              "max_tokens": 262144,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "qwen3.8-max",
              "name": "Qwen3.8 Max",
              "supports_image": true,
              "max_tokens": 131072,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "qwen3.8-flash",
              "name": "Qwen3.8 Flash",
              "supports_image": true,
              "max_tokens": 131072,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "qwen3.7-max",
              "name": "Qwen3.7 Max",
              "supports_image": false,
              "max_tokens": 131072,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "qwen3.7-plus",
              "name": "Qwen3.7 Plus",
              "supports_image": true,
              "max_tokens": 65536,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "qwen3.6-flash",
              "name": "Qwen3.6 Flash",
              "supports_image": true,
              "max_tokens": 65536,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "deepseek-v4.1-flash",
              "name": "DeepSeek V4.1 Flash",
              "supports_image": true,
              "max_tokens": 65536,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "deepseek-v4.1-flash-1017",
              "name": "DeepSeek V4.1 Flash 1017",
              "supports_image": true,
              "max_tokens": 65536,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "deepseek-v4-pro",
              "name": "DeepSeek V4 Pro",
              "supports_image": false,
              "max_tokens": 65536,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "deepseek-v4-pro-0813",
              "name": "DeepSeek V4 Pro 0813",
              "supports_image": false,
              "max_tokens": 65536,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "deepseek-v4-flash-0731",
              "name": "DeepSeek V4 Flash 0731",
              "supports_image": false,
              "max_tokens": 65536,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "glm-5.3",
              "name": "GLM-5.3",
              "supports_image": false,
              "max_tokens": 16384,
              "max_input_length": 202752,
              "generate_kwargs": {}
            },
            {
              "id": "glm-5.2",
              "name": "GLM-5.2",
              "supports_image": false,
              "max_tokens": 16384,
              "max_input_length": 202752,
              "generate_kwargs": {}
            }
          ],
          "is_custom": true
        }
        ```
      </Tab>

      <Tab title="Token Plan 团队版">
        将 `YOUR_API_KEY` 替换为 Token Plan 团队版 API Key。

        ```json
        {
          "id": "qianwen-token-plan",
          "name": "Qianwen AI Platform",
          "base_url": "https://token-plan.maas.qianwenaiapi.com/compatible-mode/v1",
          "api_key": "YOUR_API_KEY",
          "chat_model": "OpenAIChatModel",
          "models": [
            {
              "id": "auto",
              "name": "Auto",
              "supports_image": false,
              "max_tokens": 65536,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "qwen4-max",
              "name": "Qwen4 Max",
              "supports_image": true,
              "max_tokens": 262144,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "qwen3.8-max",
              "name": "Qwen3.8 Max",
              "supports_image": true,
              "max_tokens": 131072,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "qwen3.8-flash",
              "name": "Qwen3.8 Flash",
              "supports_image": true,
              "max_tokens": 131072,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "qwen3.7-max",
              "name": "Qwen3.7 Max",
              "supports_image": false,
              "max_tokens": 131072,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "qwen3.7-plus",
              "name": "Qwen3.7 Plus",
              "supports_image": true,
              "max_tokens": 65536,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "qwen3.6-plus",
              "name": "Qwen3.6 Plus",
              "supports_image": true,
              "max_tokens": 65536,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "qwen3.6-flash",
              "name": "Qwen3.6 Flash",
              "supports_image": true,
              "max_tokens": 65536,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "deepseek-v4.1-flash",
              "name": "DeepSeek V4.1 Flash",
              "supports_image": true,
              "max_tokens": 65536,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "deepseek-v4.1-flash-1017",
              "name": "DeepSeek V4.1 Flash 1017",
              "supports_image": true,
              "max_tokens": 65536,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "deepseek-v4-pro",
              "name": "DeepSeek V4 Pro",
              "supports_image": false,
              "max_tokens": 65536,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "deepseek-v4-pro-0813",
              "name": "DeepSeek V4 Pro 0813",
              "supports_image": false,
              "max_tokens": 65536,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "deepseek-v4-flash-0731",
              "name": "DeepSeek V4 Flash 0731",
              "supports_image": false,
              "max_tokens": 65536,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "kimi-k2.7-code",
              "name": "Kimi K2.7 Code",
              "supports_image": true,
              "max_tokens": 98304,
              "max_input_length": 262144,
              "generate_kwargs": {}
            },
            {
              "id": "kimi-k2.6",
              "name": "Kimi K2.6",
              "supports_image": true,
              "max_tokens": 98304,
              "max_input_length": 262144,
              "generate_kwargs": {}
            },
            {
              "id": "kimi-k2.5",
              "name": "Kimi K2.5",
              "supports_image": true,
              "max_tokens": 98304,
              "max_input_length": 262144,
              "generate_kwargs": {}
            },
            {
              "id": "glm-5.3",
              "name": "GLM-5.3",
              "supports_image": false,
              "max_tokens": 16384,
              "max_input_length": 202752,
              "generate_kwargs": {}
            },
            {
              "id": "glm-5.2",
              "name": "GLM-5.2",
              "supports_image": false,
              "max_tokens": 16384,
              "max_input_length": 202752,
              "generate_kwargs": {}
            },
            {
              "id": "glm-5.1",
              "name": "GLM-5.1",
              "supports_image": false,
              "max_tokens": 16384,
              "max_input_length": 202752,
              "generate_kwargs": {}
            },
            {
              "id": "glm-5",
              "name": "GLM-5",
              "supports_image": false,
              "max_tokens": 16384,
              "max_input_length": 202752,
              "generate_kwargs": {}
            },
            {
              "id": "MiniMax-M2.5",
              "name": "MiniMax M2.5",
              "supports_image": false,
              "max_tokens": 32768,
              "max_input_length": 196608,
              "generate_kwargs": {}
            }
          ],
          "is_custom": true
        }
        ```
      </Tab>

      <Tab title="按量计费">
        将 `YOUR_API_KEY` 替换为千问AI平台 API Key。

        ```json
        {
          "id": "qianwen-payg",
          "name": "Qianwen AI Platform",
          "base_url": "https://maas.qianwenaiapi.com/compatible-mode/v1",
          "api_key": "YOUR_API_KEY",
          "chat_model": "OpenAIChatModel",
          "models": [
            {
              "id": "qwen3.8-max",
              "name": "Qwen3.8 Max",
              "supports_image": true,
              "max_tokens": 131072,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "qwen3.7-plus",
              "name": "Qwen3.7 Plus",
              "supports_image": true,
              "max_tokens": 65536,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "qwen3.8-flash",
              "name": "Qwen3.8 Flash",
              "supports_image": true,
              "max_tokens": 131072,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "deepseek-v4-pro-0813",
              "name": "DeepSeek V4 Pro 0813",
              "supports_image": false,
              "max_tokens": 65536,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            },
            {
              "id": "deepseek-v4.1-flash",
              "name": "DeepSeek V4.1 Flash",
              "supports_image": true,
              "max_tokens": 65536,
              "max_input_length": 1000000,
              "generate_kwargs": {}
            }
          ],
          "is_custom": true
        }
        ```
      </Tab>
    </Tabs>
  </Step>
</Steps>

## 错误码

按计费方案排查：

- Token Plan：[Token Plan 常见问题](/token-plan/token-plan-faq)
- 按量计费：[错误码](/api-reference/preparation/error-messages)

## 常见问题

### 报错 401 Incorrect API key provided

可能原因：

- 各计费方案的 API Key 不通用，确认 API Key 与基础 URL 来自同一方案。

### 长对话或工具调用时报错上下文超限

在该模型的提供商**设置**页面展开**进阶配置**，按 JSON 格式调整 `max_tokens` 等生成参数后保存：

```json
{
  "temperature": 0.7,
  "top_p": 0.9,
  "max_tokens": 4096
}
```
