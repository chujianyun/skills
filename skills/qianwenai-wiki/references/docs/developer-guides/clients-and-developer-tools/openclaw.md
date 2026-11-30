> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# OpenClaw

> 在 OpenClaw 中使用千问AI平台模型

OpenClaw（昵称"龙虾"）是一个开源的个人 AI 助手平台，支持通过多种消息渠道与 AI 交互。

<Note>
  使用 qwen4-max 时，可用 `params.cacheRetention` 设置 `short`、`long` 或 `none`，`long` 对应 1 小时 TTL。qwen4-max 的上下文长度为 1M Token；非思考模式最大输出 131,072 Token，思考与最终回答合计最大 262,144 Token；默认 reasoning\_effort=high，thinking\_budget=131072。
</Note>

## 安装 OpenClaw

OpenClaw 需要 Node.js 24.16+ 或 26.1+。可通过以下命令检查 Node.js 版本：

```bash
node --version
```

如果未安装或版本不符合要求，请访问 [Node.js 官网](https://nodejs.org/)下载安装。

<Tabs>
  <Tab title="macOS / Linux">
    推荐使用官方安装脚本：

    ```bash
    curl -fsSL https://openclaw.ai/install.sh | bash
    ```

    或通过 npm 全局安装：

    ```bash
    npm install -g openclaw@latest
    ```
  </Tab>

  <Tab title="Windows">
    在 PowerShell 中执行：

    ```powershell
    iwr -useb https://openclaw.ai/install.ps1 | iex
    ```

    或通过 npm 全局安装：

    ```bash
    npm install -g openclaw@latest
    ```
  </Tab>
</Tabs>

首次安装后，OpenClaw 会自动启动引导式配置。2026.7.1 及以上可执行 `openclaw onboard`（引导式）或 `openclaw onboard --classic`（经典向导）；2026.6.35 及以下直接执行 `openclaw onboard`（即经典向导）。

## 快速开始

<Steps>
  <Step title="安装 Qwen 插件">
    ```bash
    openclaw plugins install @openclaw/qwen-provider
    ```

    <Note>
      无法安装插件时，参考[通过配置文件接入](#通过配置文件接入)。
    </Note>
  </Step>

  <Step title="获取 API Key">
    <Tabs>
      <Tab title="Token Plan">
        按 Token Plan 版本获取 API Key：

        - Token Plan 个人版：[创建或查看 API Key](https://platform.qianwenai.com/home/api-keys)
        - Token Plan 团队版：[分配坐席并获取 API Key](https://platform.qianwenai.com/home/api-keys)
      </Tab>

      <Tab title="按量计费">
        从 [千问AI平台 API Key 页面](https://platform.qianwenai.com/home/api-keys) 获取 API Key。
      </Tab>
    </Tabs>
  </Step>

  <Step title="配置模型">
    按计费方案运行对应命令，并按提示输入 API Key。

    <Tabs>
      <Tab title="Token Plan">
        ```bash
        openclaw onboard --auth-choice qwen-token-plan-cn
        ```
      </Tab>

      <Tab title="按量计费">
        ```bash
        openclaw onboard --auth-choice qwen-standard-api-key-cn
        ```
      </Tab>
    </Tabs>
  </Step>

  <Step title="验证">
    运行以下命令确认模型列表和调用结果：

    ```bash
    openclaw models list --provider qwen-token-plan
    openclaw agent --model qwen-token-plan/qwen3.8-max --message "只回复 ok"
    ```
  </Step>
</Steps>

## 通过配置文件接入

### Token Plan 个人版

| 配置项          | 说明                                                                                     |
| ------------ | -------------------------------------------------------------------------------------- |
| **API Key**  | Token Plan 个人版专属 [API Key](https://platform.qianwenai.com/home/api-keys)               |
| **Base URL** | `https://token-plan.maas.qianwenaiapi.com/apps/anthropic`                              |
| **可用模型**     | Token Plan 个人版[支持的模型](/token-plan/personal/token-plan-personal-overview#tppo-h-models) |

配置文件位于 `~/.openclaw/openclaw.json`，OpenClaw 启动时会自动读取。

<Note>
  示例禁用了网关鉴权（`auth.mode: none`），仅适合单机本地使用。如需共享或远程访问，请运行 `openclaw doctor --generate-gateway-token` 生成 token，再重启 Gateway。
</Note>

**首次配置**：复制以下内容到配置文件，将 `YOUR_API_KEY` 替换为 Token Plan 个人版 API Key。

**已有配置**：若需保留已有配置，请勿直接全量替换，详见[已有配置如何安全修改](#cp-openclaw-faq-safe-modify)。

```json
{
  "models": {
    "mode": "merge",
    "providers": {
      "qianwen-token-plan": {
        "baseUrl": "https://token-plan.maas.qianwenaiapi.com/apps/anthropic",
        "apiKey": "YOUR_API_KEY",
        "api": "anthropic-messages",
        "models": [
          {
            "id": "auto",
            "name": "auto",
            "reasoning": false,
            "input": ["text"],
            "contextWindow": 1000000,
            "maxTokens": 393216,
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
          },
          {
            "id": "qwen4-max",
            "name": "qwen4-max",
            "reasoning": true,
            "input": [
              "text",
              "image"
            ],
            "contextWindow": 1000000,
            "maxTokens": 262144,
            "cost": {
              "input": 0,
              "output": 0,
              "cacheRead": 0,
              "cacheWrite": 0
            }
          },
          {
            "id": "qwen3.8-max",
            "name": "qwen3.8-max",
            "reasoning": true,
            "input": ["text", "image"],
            "contextWindow": 983616,
            "maxTokens": 131072,
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "compat": { "thinkingFormat": "openai" }
          },
          {
            "id": "qwen3.8-flash",
            "name": "qwen3.8-flash",
            "reasoning": true,
            "input": ["text", "image"],
            "contextWindow": 983616,
            "maxTokens": 131072,
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "compat": { "thinkingFormat": "openai" }
          },
          {
            "id": "qwen3.7-max",
            "name": "qwen3.7-max",
            "reasoning": false,
            "input": ["text"],
            "contextWindow": 1000000,
            "maxTokens": 65536,
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "compat": { "thinkingFormat": "openai" }
          },
          {
            "id": "qwen3.7-plus",
            "name": "qwen3.7-plus",
            "reasoning": false,
            "input": ["text", "image"],
            "contextWindow": 1000000,
            "maxTokens": 65536,
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "compat": { "thinkingFormat": "openai" }
          },
          {
            "id": "qwen3.6-flash",
            "name": "qwen3.6-flash",
            "reasoning": false,
            "input": ["text", "image"],
            "contextWindow": 1000000,
            "maxTokens": 32768,
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "compat": { "thinkingFormat": "openai" }
          },
          {
            "id": "glm-5.3",
            "name": "glm-5.3",
            "reasoning": false,
            "input": ["text"],
            "contextWindow": 1000000,
            "maxTokens": 16384,
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "compat": { "thinkingFormat": "openai" }
          },
          {
            "id": "glm-5.2",
            "name": "glm-5.2",
            "reasoning": false,
            "input": ["text"],
            "contextWindow": 1000000,
            "maxTokens": 16384,
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
            "compat": { "thinkingFormat": "openai" }
          },
          {
            "id": "deepseek-v4-pro",
            "name": "deepseek-v4-pro",
            "reasoning": false,
            "input": ["text"],
            "contextWindow": 163840,
            "maxTokens": 32768,
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
          },
          {
            "id": "deepseek-v4-pro-0813",
            "name": "deepseek-v4-pro-0813",
            "reasoning": false,
            "input": ["text"],
            "contextWindow": 163840,
            "maxTokens": 32768,
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
          },
          {
            "id": "deepseek-v4-flash-0731",
            "name": "deepseek-v4-flash-0731",
            "reasoning": false,
            "input": ["text"],
            "contextWindow": 1000000,
            "maxTokens": 393216,
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
          },
          {
            "id": "deepseek-v4.1-flash",
            "name": "deepseek-v4.1-flash",
            "reasoning": false,
            "input": ["text", "image"],
            "contextWindow": 1000000,
            "maxTokens": 393216,
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
          },
          {
            "id": "deepseek-v4.1-flash-1017",
            "name": "deepseek-v4.1-flash-1017",
            "reasoning": false,
            "input": ["text", "image"],
            "contextWindow": 1000000,
            "maxTokens": 393216,
            "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
          }
        ]
      }
    }
  },
  "agents": {
    "defaults": {
      "model": {
        "primary": "qianwen-token-plan/auto"
      },
      "models": {
        "qianwen-token-plan/auto": {},
        "qianwen-token-plan/qwen3.8-max": {},
        "qianwen-token-plan/qwen4-max": {},
        "qianwen-token-plan/qwen3.8-flash": {},
        "qianwen-token-plan/qwen3.7-max": {},
        "qianwen-token-plan/qwen3.7-plus": {},
        "qianwen-token-plan/qwen3.6-flash": {},
        "qianwen-token-plan/glm-5.3": {},
        "qianwen-token-plan/glm-5.2": {},
        "qianwen-token-plan/deepseek-v4-pro": {},
        "qianwen-token-plan/deepseek-v4-pro-0813": {},
        "qianwen-token-plan/deepseek-v4-flash-0731": {},
        "qianwen-token-plan/deepseek-v4.1-flash": {},
        "qianwen-token-plan/deepseek-v4.1-flash-1017": {}
      }
    }
  },
  "gateway": {
    "mode": "local",
    "auth": { "mode": "none" }
  }
}
```

### Token Plan 团队版

| 配置项          | 说明                                                                             |
| ------------ | ------------------------------------------------------------------------------ |
| **API Key**  | Token Plan 团队版专属 [API Key](https://platform.qianwenai.com/home/api-keys)       |
| **Base URL** | `https://token-plan.maas.qianwenaiapi.com/apps/anthropic`                      |
| **可用模型**     | Token Plan 团队版[支持的模型](/token-plan/team/token-plan-team-overview#tpto-h-models) |

配置文件位于 `~/.openclaw/openclaw.json`，OpenClaw 启动时会自动读取。

<Note>
  示例禁用了网关鉴权（`auth.mode: none`），仅适合单机本地使用。如需共享或远程访问，请运行 `openclaw doctor --generate-gateway-token` 生成 token，再重启 Gateway。
</Note>

<Tabs>
  <Tab title="方式一：终端方式">
    1. **打开配置文件**

    ```bash
    nano ~/.openclaw/openclaw.json
    ```

    2. **写入配置**

       **首次配置**：复制以下内容到配置文件，将 `YOUR_API_KEY` 替换为 Token Plan 团队版 API Key。

       **已有配置**：若需保留已有配置，请勿直接全量替换，详见[已有配置如何安全修改](#cp-openclaw-faq-safe-modify)。

    ```json
    {
      "models": {
        "mode": "merge",
        "providers": {
          "qianwen-token-plan": {
            "baseUrl": "https://token-plan.maas.qianwenaiapi.com/apps/anthropic",
            "apiKey": "YOUR_API_KEY",
            "api": "anthropic-messages",
            "models": [
              {
                "id": "auto",
                "name": "auto",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 1000000,
                "maxTokens": 393216,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
              },
              {
                "id": "qwen4-max",
                "name": "qwen4-max",
                "reasoning": true,
                "input": [
                  "text",
                  "image"
                ],
                "contextWindow": 1000000,
                "maxTokens": 262144,
                "cost": {
                  "input": 0,
                  "output": 0,
                  "cacheRead": 0,
                  "cacheWrite": 0
                }
              },
              {
                "id": "qwen3.8-max",
                "name": "qwen3.8-max",
                "reasoning": true,
                "input": ["text", "image"],
                "contextWindow": 983616,
                "maxTokens": 131072,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "qwen3.8-flash",
                "name": "qwen3.8-flash",
                "reasoning": true,
                "input": ["text", "image"],
                "contextWindow": 983616,
                "maxTokens": 131072,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "qwen3.7-max",
                "name": "qwen3.7-max",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 1000000,
                "maxTokens": 65536,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "qwen3.7-plus",
                "name": "qwen3.7-plus",
                "reasoning": false,
                "input": ["text", "image"],
                "contextWindow": 1000000,
                "maxTokens": 65536,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "qwen3.6-plus",
                "name": "qwen3.6-plus",
                "reasoning": false,
                "input": ["text", "image"],
                "contextWindow": 1000000,
                "maxTokens": 65536,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "qwen3.6-flash",
                "name": "qwen3.6-flash",
                "reasoning": false,
                "input": ["text", "image"],
                "contextWindow": 1000000,
                "maxTokens": 32768,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "deepseek-v4-pro",
                "name": "deepseek-v4-pro",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 163840,
                "maxTokens": 32768,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
              },
              {
                "id": "deepseek-v4-pro-0813",
                "name": "deepseek-v4-pro-0813",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 163840,
                "maxTokens": 32768,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
              },
              {
                "id": "deepseek-v4-flash-0731",
                "name": "deepseek-v4-flash-0731",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 1000000,
                "maxTokens": 393216,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
              },
              {
                "id": "deepseek-v4.1-flash",
                "name": "deepseek-v4.1-flash",
                "reasoning": false,
                "input": ["text", "image"],
                "contextWindow": 1000000,
                "maxTokens": 393216,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
              },
              {
                "id": "deepseek-v4.1-flash-1017",
                "name": "deepseek-v4.1-flash-1017",
                "reasoning": false,
                "input": ["text", "image"],
                "contextWindow": 1000000,
                "maxTokens": 393216,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
              },
              {
                "id": "kimi-k2.7-code",
                "name": "kimi-k2.7-code",
                "reasoning": false,
                "input": ["text", "image"],
                "contextWindow": 262144,
                "maxTokens": 32768,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "kimi-k2.6",
                "name": "kimi-k2.6",
                "reasoning": false,
                "input": ["text", "image"],
                "contextWindow": 262144,
                "maxTokens": 16384,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "kimi-k2.5",
                "name": "kimi-k2.5",
                "reasoning": false,
                "input": ["text", "image"],
                "contextWindow": 262144,
                "maxTokens": 16384,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "glm-5.3",
                "name": "glm-5.3",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 1000000,
                "maxTokens": 16384,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "glm-5.2",
                "name": "glm-5.2",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 1000000,
                "maxTokens": 16384,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "glm-5.1",
                "name": "glm-5.1",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 202752,
                "maxTokens": 16384,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "glm-5",
                "name": "glm-5",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 202752,
                "maxTokens": 16384,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "MiniMax-M2.5",
                "name": "MiniMax-M2.5",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 204800,
                "maxTokens": 131072,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
              }
            ]
          }
        }
      },
      "agents": {
        "defaults": {
          "model": {
            "primary": "qianwen-token-plan/auto"
          },
          "models": {
            "qianwen-token-plan/auto": {},
            "qianwen-token-plan/qwen3.8-max": {},
            "qianwen-token-plan/qwen4-max": {},
            "qianwen-token-plan/qwen3.8-flash": {},
            "qianwen-token-plan/qwen3.7-max": {},
            "qianwen-token-plan/qwen3.7-plus": {},
            "qianwen-token-plan/qwen3.6-plus": {},
            "qianwen-token-plan/qwen3.6-flash": {},
            "qianwen-token-plan/deepseek-v4-pro": {},
            "qianwen-token-plan/deepseek-v4-pro-0813": {},
            "qianwen-token-plan/deepseek-v4-flash-0731": {},
            "qianwen-token-plan/deepseek-v4.1-flash": {},
            "qianwen-token-plan/deepseek-v4.1-flash-1017": {},
            "qianwen-token-plan/kimi-k2.7-code": {},
            "qianwen-token-plan/kimi-k2.6": {},
            "qianwen-token-plan/kimi-k2.5": {},
            "qianwen-token-plan/glm-5.3": {},
            "qianwen-token-plan/glm-5.2": {},
            "qianwen-token-plan/glm-5.1": {},
            "qianwen-token-plan/glm-5": {},
            "qianwen-token-plan/MiniMax-M2.5": {}
          }
        }
      },
      "gateway": {
        "mode": "local",
        "auth": { "mode": "none" }
      }
    }
    ```

    3. **保存并退出**

       按 `Ctrl+X`，按 `Y` 确认保存，按 `Enter` 确认文件名。
    4. **使配置生效**

       运行以下命令重启网关，使配置生效。

    ```bash
    openclaw gateway restart
    ```
  </Tab>

  <Tab title="方式二：Web UI 方式">
    1. **启动 Web UI**

       在终端运行以下命令启动 Web UI：

    ```bash
    openclaw dashboard
    ```

    在浏览器打开的页面中，单击左侧菜单 **设置**，将编辑器模式从 **Form** 切换为 **Raw**。
    2\. **写入配置**

    **首次配置**：复制以下内容到配置文件，将 `YOUR_API_KEY` 替换为 Token Plan 团队版 API Key。

    **已有配置**：若需保留已有配置，请勿直接全量替换，详见[已有配置如何安全修改](#cp-openclaw-faq-safe-modify)。

    ```json
    {
      "models": {
        "mode": "merge",
        "providers": {
          "qianwen-token-plan": {
            "baseUrl": "https://token-plan.maas.qianwenaiapi.com/apps/anthropic",
            "apiKey": "YOUR_API_KEY",
            "api": "anthropic-messages",
            "models": [
              {
                "id": "auto",
                "name": "auto",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 1000000,
                "maxTokens": 393216,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
              },
              {
                "id": "qwen3.8-max",
                "name": "qwen3.8-max",
                "reasoning": true,
                "input": ["text", "image"],
                "contextWindow": 983616,
                "maxTokens": 131072,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "qwen3.8-flash",
                "name": "qwen3.8-flash",
                "reasoning": true,
                "input": ["text", "image"],
                "contextWindow": 983616,
                "maxTokens": 131072,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "qwen3.7-max",
                "name": "qwen3.7-max",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 1000000,
                "maxTokens": 65536,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "qwen3.7-plus",
                "name": "qwen3.7-plus",
                "reasoning": false,
                "input": ["text", "image"],
                "contextWindow": 1000000,
                "maxTokens": 65536,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "qwen3.6-plus",
                "name": "qwen3.6-plus",
                "reasoning": false,
                "input": ["text", "image"],
                "contextWindow": 1000000,
                "maxTokens": 65536,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "qwen3.6-flash",
                "name": "qwen3.6-flash",
                "reasoning": false,
                "input": ["text", "image"],
                "contextWindow": 1000000,
                "maxTokens": 32768,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "deepseek-v4-pro",
                "name": "deepseek-v4-pro",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 163840,
                "maxTokens": 32768,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
              },
              {
                "id": "deepseek-v4-pro-0813",
                "name": "deepseek-v4-pro-0813",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 163840,
                "maxTokens": 32768,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
              },
              {
                "id": "deepseek-v4-flash-0731",
                "name": "deepseek-v4-flash-0731",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 1000000,
                "maxTokens": 393216,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
              },
              {
                "id": "deepseek-v4.1-flash",
                "name": "deepseek-v4.1-flash",
                "reasoning": false,
                "input": ["text", "image"],
                "contextWindow": 1000000,
                "maxTokens": 393216,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
              },
              {
                "id": "deepseek-v4.1-flash-1017",
                "name": "deepseek-v4.1-flash-1017",
                "reasoning": false,
                "input": ["text", "image"],
                "contextWindow": 1000000,
                "maxTokens": 393216,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
              },
              {
                "id": "kimi-k2.7-code",
                "name": "kimi-k2.7-code",
                "reasoning": false,
                "input": ["text", "image"],
                "contextWindow": 262144,
                "maxTokens": 32768,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "kimi-k2.6",
                "name": "kimi-k2.6",
                "reasoning": false,
                "input": ["text", "image"],
                "contextWindow": 262144,
                "maxTokens": 16384,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "kimi-k2.5",
                "name": "kimi-k2.5",
                "reasoning": false,
                "input": ["text", "image"],
                "contextWindow": 262144,
                "maxTokens": 16384,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "glm-5.3",
                "name": "glm-5.3",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 1000000,
                "maxTokens": 16384,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "glm-5.2",
                "name": "glm-5.2",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 1000000,
                "maxTokens": 16384,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "glm-5.1",
                "name": "glm-5.1",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 202752,
                "maxTokens": 16384,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "glm-5",
                "name": "glm-5",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 202752,
                "maxTokens": 16384,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "MiniMax-M2.5",
                "name": "MiniMax-M2.5",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 204800,
                "maxTokens": 131072,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
              }
            ]
          }
        }
      },
      "agents": {
        "defaults": {
          "model": {
            "primary": "qianwen-token-plan/auto"
          },
          "models": {
            "qianwen-token-plan/auto": {},
            "qianwen-token-plan/qwen3.8-max": {},
            "qianwen-token-plan/qwen3.8-flash": {},
            "qianwen-token-plan/qwen3.7-max": {},
            "qianwen-token-plan/qwen3.7-plus": {},
            "qianwen-token-plan/qwen3.6-plus": {},
            "qianwen-token-plan/qwen3.6-flash": {},
            "qianwen-token-plan/deepseek-v4-pro": {},
            "qianwen-token-plan/deepseek-v4-pro-0813": {},
            "qianwen-token-plan/deepseek-v4-flash-0731": {},
            "qianwen-token-plan/deepseek-v4.1-flash": {},
            "qianwen-token-plan/deepseek-v4.1-flash-1017": {},
            "qianwen-token-plan/kimi-k2.7-code": {},
            "qianwen-token-plan/kimi-k2.6": {},
            "qianwen-token-plan/kimi-k2.5": {},
            "qianwen-token-plan/glm-5.3": {},
            "qianwen-token-plan/glm-5.2": {},
            "qianwen-token-plan/glm-5.1": {},
            "qianwen-token-plan/glm-5": {},
            "qianwen-token-plan/MiniMax-M2.5": {}
          }
        }
      },
      "gateway": {
        "mode": "local",
        "auth": { "mode": "none" }
      }
    }
    ```

    3. **保存并应用**

       先单击 **Save** 按钮将配置写入磁盘，再单击 **Apply** 按钮重启网关使配置生效。
  </Tab>
</Tabs>

### 按量计费

| 配置项          | 说明                                                                            |
| ------------ | ----------------------------------------------------------------------------- |
| **API Key**  | 千问AI平台 [API Key](/developer-guides/administration/api-keys)，格式为 `sk-ws-xxxxx` |
| **Base URL** | `https://maas.qianwenaiapi.com/apps/anthropic`                                |
| **可用模型**     | 填入[模型市场](https://www.qianwenai.com/models)中支持的模型                              |

配置文件位于 `~/.openclaw/openclaw.json`，OpenClaw 启动时会自动读取。

<Note>
  示例禁用了网关鉴权（`auth.mode: none`），仅适合单机本地使用。如需共享或远程访问，请运行 `openclaw doctor --generate-gateway-token` 生成 token，再重启 Gateway。
</Note>

<Tabs>
  <Tab title="方式一：终端方式">
    1. **打开配置文件**

    ```bash
    nano ~/.openclaw/openclaw.json
    ```

    2. **写入配置**

       **首次配置**：复制以下内容到配置文件，将 `YOUR_API_KEY` 替换为千问AI平台 API Key。

       **已有配置**：若需保留已有配置，请勿直接全量替换，详见[已有配置如何安全修改](#cp-openclaw-faq-safe-modify)。

    ```json
    {
      "models": {
        "mode": "merge",
        "providers": {
          "qianwen": {
            "baseUrl": "https://maas.qianwenaiapi.com/apps/anthropic",
            "apiKey": "YOUR_API_KEY",
            "api": "anthropic-messages",
            "models": [
              {
                "id": "qwen3.6-plus",
                "name": "qwen3.6-plus",
                "reasoning": false,
                "input": ["text", "image"],
                "contextWindow": 1000000,
                "maxTokens": 65536,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "MiniMax-M2.5",
                "name": "MiniMax-M2.5",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 204800,
                "maxTokens": 131072,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
              },
              {
                "id": "glm-5",
                "name": "glm-5",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 202752,
                "maxTokens": 16384,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              }
            ]
          }
        }
      },
      "agents": {
        "defaults": {
          "model": {
            "primary": "qianwen/qwen3.6-plus"
          },
          "models": {
            "qianwen/qwen3.6-plus": {},
            "qianwen/MiniMax-M2.5": {},
            "qianwen/glm-5": {}
          }
        }
      },
      "gateway": {
        "mode": "local",
        "auth": { "mode": "none" }
      }
    }
    ```

    3. **保存并退出**

       按 `Ctrl+X`，按 `Y` 确认保存，按 `Enter` 确认文件名。
    4. **使配置生效**

       运行以下命令重启网关，使配置生效。

    ```bash
    openclaw gateway restart
    ```
  </Tab>

  <Tab title="方式二：Web UI 方式">
    1. **启动 Web UI**

       在终端运行以下命令启动 Web UI：

    ```bash
    openclaw dashboard
    ```

    在浏览器打开的页面中，单击左侧菜单 **设置**，将编辑器模式从 **Form** 切换为 **Raw**。
    2\. **写入配置**

    **首次配置**：复制以下内容到配置文件，将 `YOUR_API_KEY` 替换为千问AI平台 API Key。

    **已有配置**：若需保留已有配置，请勿直接全量替换，详见[已有配置如何安全修改](#cp-openclaw-faq-safe-modify)。

    ```json
    {
      "models": {
        "mode": "merge",
        "providers": {
          "qianwen": {
            "baseUrl": "https://maas.qianwenaiapi.com/apps/anthropic",
            "apiKey": "YOUR_API_KEY",
            "api": "anthropic-messages",
            "models": [
              {
                "id": "qwen3.6-plus",
                "name": "qwen3.6-plus",
                "reasoning": false,
                "input": ["text", "image"],
                "contextWindow": 1000000,
                "maxTokens": 65536,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              },
              {
                "id": "MiniMax-M2.5",
                "name": "MiniMax-M2.5",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 204800,
                "maxTokens": 131072,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 }
              },
              {
                "id": "glm-5",
                "name": "glm-5",
                "reasoning": false,
                "input": ["text"],
                "contextWindow": 202752,
                "maxTokens": 16384,
                "cost": { "input": 0, "output": 0, "cacheRead": 0, "cacheWrite": 0 },
                "compat": { "thinkingFormat": "openai" }
              }
            ]
          }
        }
      },
      "agents": {
        "defaults": {
          "model": {
            "primary": "qianwen/qwen3.6-plus"
          },
          "models": {
            "qianwen/qwen3.6-plus": {},
            "qianwen/MiniMax-M2.5": {},
            "qianwen/glm-5": {}
          }
        }
      },
      "gateway": {
        "mode": "local",
        "auth": { "mode": "none" }
      }
    }
    ```

    3. **保存并应用**

       先单击 **Save** 按钮将配置写入磁盘，再单击 **Apply** 按钮重启网关使配置生效。
  </Tab>
</Tabs>

## 接入消息渠道

### 钉钉

#### 步骤一：创建钉钉应用并获取凭证

1. **选择或创建组织**

   1. 登录[钉钉开放平台](https://open-dev.dingtalk.com/)，选择您有开发者权限的组织，或者选择某个组织后，[获取开发者权限](https://open.dingtalk.com/document/orgapp/obtain-developer-permissions)。
   2. 如果没有开发者权限，请直接创建一个组织。使用移动端钉钉扫描下方二维码，可快速完成创建。
2. **创建钉钉机器人应用**

   1. 登录[钉钉开放平台](https://open-dev.dingtalk.com/)，在顶部菜单栏，选择**应用**。
   2. 在页面右侧，单击**创建应用**，填写应用名称（例如"AI 助手"）和描述，然后单击**保存**，系统自动进入应用详情页。
   3. 在应用详情的**添加应用能力**页面，选择添加**机器人**。
   4. 配置机器人：

      - 开启**机器人配置**开关。
      - 填写机器人名称等必填项。
      - **消息接收模式** 采用默认的 **Stream 模式**。
      - 单击**发布**。
3. **获取应用凭证**

   在左侧导航栏，单击**凭证与基础信息**，获取Client ID和Client Secret。后续部署时使用。
4. **发布应用**

   1. 在应用详情的左侧导航栏，单击**版本管理与发布**。
   2. 在页面右侧，单击**创建新版本**，填写版本号（例如 1.0.0）。
   3. 设置可见范围，例如**仅我可见**。
   4. 单击**保存**，然后确认发布。

#### 步骤二：安装钉钉渠道插件

1. 在终端执行以下命令安装钉钉渠道插件

```bash
openclaw plugins install @soimy/dingtalk
```

2. 安装完成后，执行以下命令确认插件已加载：

```bash
openclaw plugins list
```

输出中应该包含`dingtalk`插件且状态为 `loaded`。

#### 步骤三：配置钉钉渠道

在 `~/.openclaw/openclaw.json` 中添加 `channels` 和 `plugins.allow` 配置。将 `YOUR_DINGTALK_APPKEY` 和 `YOUR_DINGTALK_APPSECRET` 替换为[步骤一](/developer-guides/clients-and-developer-tools/openclaw)中获取的凭证。请将 `channels` 和 `plugins` 添加到已有配置文件的对应位置，不要覆盖已有的 `models`、`agents` 等配置。

<Note>
  如果使用轻量应用服务器或无影云电脑部署 OpenClaw，通常可以通过图形化界面进行配置，无需手动修改配置文件，具体请参见对应产品的文档。
</Note>

```json
{
  "channels": {
    "dingtalk": {
      "enabled": true,
      "clientId": "YOUR_DINGTALK_APPKEY",
      "clientSecret": "YOUR_DINGTALK_APPSECRET",
      "robotCode": "YOUR_DINGTALK_APPKEY",
      "dmPolicy": "open",
      "groupPolicy": "open",
      "messageType": "markdown"
    }
  },
  "plugins": {
    "allow": ["dingtalk"],
    "entries": {
      "dingtalk": {
        "enabled": true
      }
    }
  }
}
```

以上配置中 `dmPolicy` 和 `groupPolicy` 均设为 `open`，适用于测试或个人使用场景。生产环境中建议设为 `allowlist`，通过白名单限制可访问的用户和群组，降低安全风险。

切换到 `allowlist` 模式时，将 `dmPolicy` 和 `groupPolicy` 改为 `"allowlist"`，并添加 `allowFrom` 字段，填入允许访问的工号和群 ID。示例：

```json
"dmPolicy": "allowlist",
"groupPolicy": "allowlist",
"allowFrom": ["你的工号", "群ID"]
```

#### 步骤四：测试

1. 执行以下命令重启网关。

```bash
openclaw gateway restart
```

2. 执行以下命令检查钉钉渠道状态

```bash
openclaw status
```

在 Channels 部分，DingTalk 应显示为 `ON` 且状态为 `OK - configured`。
3\. 在钉钉群聊中找到机器人，发送消息进行测试。

### 飞书

#### 步骤一：创建飞书应用

1. 访问[飞书开放平台](https://open.feishu.cn/app)，单击**创建企业自建应用**，填写应用名称和描述，选择应用图标，单击**创建**。
2. 左侧导航栏单击**凭证与基础信息** 页面，复制**App ID**（格式如 `cli_xxx`）和**App Secret**。
3. 左侧导航栏单击 **权限管理**页面，单击**批量导入/导出权限** 按钮，粘贴以下 JSON 配置，单击**下一步，确认新增权限**，单击**申请开通**。

<Accordion title="JSON配置文件内容">
  ```bash
     {
       "scopes": {
         "tenant": [
           "aily:file:read",
           "aily:file:write",
           "application:application.app_message_stats.overview:readonly",
           "application:application:self_manage",
           "application:bot.menu:write",
           "cardkit:card:write",
           "contact:user.employee_id:readonly",
           "corehr:file:download",
           "docs:document.content:read",
           "event:ip_list",
           "im:chat",
           "im:chat.access_event.bot_p2p_chat:read",
           "im:chat.members:bot_access",
           "im:message",
           "im:message.group_at_msg:readonly",
           "im:message.group_msg",
           "im:message.p2p_msg:readonly",
           "im:message:readonly",
           "im:message:send_as_bot",
           "im:resource",
           "sheets:spreadsheet",
           "wiki:wiki:readonly"
         ],
         "user": ["aily:file:read", "aily:file:write", "im:chat.access_event.bot_p2p_chat:read"]
       }
     }
  ```
</Accordion>

1. 左侧导航栏中单击**添加应用能力**， 选择**按能力添加**页签，找到**机器人**卡片，单击**配置**。
2. 配置事件订阅。

   1. 在飞书开放平台左侧导航栏单击**事件与回调**，在**事件配置**页签中单击**订阅方式**，选择**使用 长连接 接收事件**，单击**保存**。
   2. 在事件配置页面，单击**添加事件**，搜索事件`im.message.receive_v1`（接收消息），单击**确认添加**。
3. 在 **版本管理与发布** 页面创建版本，填写**应用版本号**和**更新说明**，单击**保存**，提交审核并发布。

#### 步骤二：配置飞书机器人

1. 在终端中输入以下命令配置飞书渠道

```bash
openclaw channels add
```

根据界面交互提示，完成以下配置。

- 选择 **Feishu**
- 输入 **App ID**
- 输入 **App Secret**

配置完成后，重启网关。 2. 创建群聊或在已有群聊中添加机器人，在飞书群中\*\*@机器人**进行对话，或通过搜索的方式与机器人私聊进行测试。 3. 在群聊中添加机器人：**设置群机器人添加机器人**。 4. 单击机器人头像，单击发送消息，可向机器人私发一条消息，机器人会回复一条包含**配对码\*\*的消息。 5. 复制消息的最后一行，在 OpenClaw 对话中发送，OpenClaw 会自动完成飞书机器人配对。

#### 步骤三：测试

1. 执行以下命令重启网关。

```bash
openclaw gateway restart
```

2. 执行以下命令检查飞书渠道状态

```bash
openclaw status
```

在 Channels 部分，Feishu 应显示为 `ON` 且状态为 `OK`。 3. 在飞书中发送消息进行测试。

### 微信

<Note>
  请确保微信版本不低于 8.0.70。
</Note>

#### 步骤一：安装微信渠道插件

1. 在终端中执行以下命令安装微信渠道插件。

```bash
npx -y @tencent-weixin/openclaw-weixin-cli@latest install
```

2. 安装完成后，终端会显示一个二维码，使用微信扫描该二维码完成身份绑定。绑定成功后，微信会自动弹出 ClawBot 的聊天页面。
3. 安装完成后，执行以下命令确认插件已加载：

```bash
openclaw plugins list
```

输出中应包含 `openclaw-weixin` 插件且状态为 `loaded`。

#### 步骤二：测试

1. 执行以下命令重启网关。

```bash
openclaw gateway restart
```

2. 在微信中找到 ClawBot，发送消息进行测试。

### QQ

#### 步骤一：安装 QQ 渠道插件

1. 在终端中执行以下命令安装 QQ 渠道插件：

```bash
openclaw plugins install @sliverp/qqbot
```

2. 安装完成后，执行以下命令确认插件已加载：

```bash
openclaw plugins list
```

输出中应该包含`qqbot`插件且状态为`loaded` 。

#### 步骤二：创建 QQ 机器人

1. 访问[QQ 开放平台](https://q.qq.com/#/)，注册并登录开发者账号。
2. 在[OpenClaw 专属页面](https://q.qq.com/qqbot/openclaw/index.html)创建机器人，并获取 AppID 和 AppSecret。

   <Note>
     AppSecret 不支持明文保存，二次查看将会强制重置，请自行妥善保存。
   </Note>
3. 创建完毕后，QQ 会自动弹出机器人聊天页面。

#### 步骤三：接入 QQ 消息渠道

1. 在 `~/.openclaw/openclaw.json` 中添加 `channels` 和 `plugins.allow` 配置。将 `YOUR_APP_ID` 和 `YOUR_APP_SECRET` 替换为[步骤二](/developer-guides/clients-and-developer-tools/openclaw)中获取的凭证。请将 `channels` 和 `plugins` 添加到已有配置文件的对应位置，不要覆盖已有的 `models`、`agents` 等配置。

```json
{
  "channels": {
    "qqbot": {
      "enabled": true,
      "appId": "YOUR_APP_ID",
      "clientSecret": "YOUR_APP_SECRET",
      "dmPolicy": "open",
      "allowFrom": ["*"]
    }
  },
  "plugins": {
    "allow": ["qqbot"],
    "entries": {
      "qqbot": {
        "enabled": true,
        "config": {}
      }
    }
  }
}
```

以上配置中`dmPolicy`设为`open`表示允许私聊，`allowFrom`设为`["*"]`表示允许所有用户消息，适用于测试或个人使用场景，生产环境中建议根据实际需求限制访问范围。 2. 配置完成后重启网关。

```bash
openclaw gateway restart
```

1. 在 QQ 中向机器人发送消息进行测试。

### 邮箱

通过邮箱渠道，您可以使用 163 邮箱等支持 IMAP/SMTP 协议的邮箱与 OpenClaw 进行交互。

#### 步骤一：安装邮箱渠道插件

1. 在终端中执行以下命令安装邮箱渠道插件：

```bash
openclaw plugins install @openclaw/email
```

2. 安装完成后，执行以下命令确认插件已加载：

```bash
openclaw plugins list
```

输出中应包含 `email` 插件且状态为 `loaded`。

#### 步骤二：配置邮箱渠道

在 `~/.openclaw/openclaw.json` 中添加 `channels` 和 `plugins.allow` 配置。请将 `channels` 和 `plugins` 添加到已有配置文件的对应位置，不要覆盖已有的 `models`、`agents` 等配置。

以 163 邮箱为例，将 `YOUR_EMAIL` 替换为您的 163 邮箱地址，将 `YOUR_AUTH_CODE` 替换为 163 邮箱的授权码（非登录密码，需在 163 邮箱设置中开启 IMAP 服务后获取）。

```json
{
  "channels": {
    "email": {
      "enabled": true,
      "imap": {
        "host": "imap.163.com",
        "port": 993,
        "secure": true,
        "user": "YOUR_EMAIL",
        "password": "YOUR_AUTH_CODE"
      },
      "smtp": {
        "host": "smtp.163.com",
        "port": 465,
        "secure": true,
        "user": "YOUR_EMAIL",
        "password": "YOUR_AUTH_CODE"
      }
    }
  },
  "plugins": {
    "allow": ["email"],
    "entries": {
      "email": {
        "enabled": true
      }
    }
  }
}
```

#### 步骤三：测试

1. 执行以下命令重启网关。

```bash
openclaw gateway restart
```

2. 执行以下命令检查邮箱渠道状态。

```bash
openclaw status
```

在 Channels 部分，Email 应显示为 `ON` 且状态为 `OK`。
3\. 向配置的邮箱地址发送一封邮件，验证机器人是否自动回复。

## 错误码

配置过程中遇到报错，参考对应计费方案的常见问题文档：

- Token Plan：[Token Plan 常见问题](/token-plan/token-plan-faq)
- 按量计费：[错误码](/api-reference/preparation/error-messages)

## 常见问题

<AccordionGroup>
  <Accordion title="如何查看已配置的模型？">
    在终端输入`openclaw tui`，进入 OpenClaw 终端命令行，接着输入`/model`查看模型列表。按回车键选中模型，按Esc键退出模型列表。
  </Accordion>

  <Accordion title="为什么报错&#x22;HTTP 401: Incorrect API key provided.&#x22;、&#x22;No API key found for provider xxx&#x22;或&#x22;HTTP 401: invalid_iam_token&#x22;？">
    可能原因：

    1. API Key 无效、过期、为空、格式错误，或与端点环境不匹配。请检查 API Key 是否与所使用的付费方式匹配，并确保复制完整且无空格；确认订阅状态有效。
    2. OpenClaw 的历史配置缓存导致配置错误，请删除`~/.openclaw/agents/main/agent/models.json`文件中的`providers`配置项，并重启 OpenClaw。
    3. `invalid_iam_token` 表示 API Key 鉴权校验失败。常见场景：API Key 已被吊销或禁用、API Key 与 Base URL 不匹配、使用临时凭证且已过期。请核对 API Key 与 Base URL 是否匹配，并确认 API Key 状态正常。
  </Accordion>

  <Accordion title="我已经配置过钉钉等其他渠道，如何安全地添加新套餐模型（防止原有配置丢失）？" id="cp-openclaw-faq-safe-modify">
    - **请勿直接全量覆盖**。直接"全部替换"会覆盖掉自定义配置，请进行**局部修改**。
    - 可以选择以下方式完成配置：

      - **若 OpenClaw 可正常对话**：直接在 OpenClaw 对话中输入指令完成配置合并。
      - **若 OpenClaw 未配置模型或无法对话**：请手动编辑 `~/.openclaw/openclaw.json`，只修改需要变更的字段，保留原有配置不变。

    重启网关后，已有会话可能无法正常对话，请重启会话。
  </Accordion>

  <Accordion title="报错 device identity required 怎么办？">
    详细报错信息：

    ```plaintext
    http://127.0.0.1:18791/15:05:56 [ws] closed before connect conn=xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx remote=127.0.0.1 fwd=n/a origin=n/a host=127.0.0.1:18789 ua=n/a code=1008 reason=device identity required
    ```

    **原因：**

    客户端连接网关时未提供设备身份信息，通常由以下原因导致：

    - 首次打开浏览器访问地址，尚未完成设备配对。
    - 浏览器缓存被清除，设备密钥丢失。
    - 重装或升级 OpenClaw 后，`~/.openclaw/identity/` 目录下的密钥文件缺失。

    **解决方法：**

    在终端执行以下命令，允许当前设备连接并重新生成浏览器访问地址：

    ```bash
    openclaw devices approve --latest
    openclaw dashboard --no-open
    ```

    如果仍未解决，先清除异常的设备记录再重试：

    ```bash
    openclaw devices clear --pending --yes
    openclaw dashboard --no-open
    ```

    执行 `openclaw devices list`，确认设备显示在 Paired 列表中即为正常。
  </Accordion>

  <Accordion title="没有主动使用 OpenClaw，但仍产生了 Token 消耗">
    \*\*原因：\*\*OpenClaw 内置心跳机制（Heartbeat），网关运行期间会按固定间隔（默认 30 分钟）自动调用已配置的模型，检查是否有待处理任务。每次心跳都会消耗少量 Token。

    \*\*如何确认：\*\*查看 `~/.openclaw/agents/main/sessions/` 目录下的会话记录文件（.jsonl），其中包含 `[OpenClaw heartbeat poll]` 标记的心跳调用记录。

    **解决方法：**

    - **停止网关**：不使用时执行 `openclaw gateway stop`，心跳随即停止。
    - **增大心跳间隔**：在 `~/.openclaw/openclaw.json` 中设置 `agents.defaults.heartbeat.every`，例如 `"2h"` 表示每 2 小时一次。
  </Accordion>
</AccordionGroup>
