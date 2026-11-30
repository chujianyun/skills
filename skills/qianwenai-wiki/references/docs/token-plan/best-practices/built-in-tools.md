> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 接入 Harness 工具

> 接入 Token Plan 个人版 Harness 权益提供的自研工具，并示例联网搜索增强版 MCP 的接入流程。

## Harness 权益工具接入

Standard 与 Pro 套餐附赠的 Harness 权益覆盖联网搜索、图像生成、语音合成、知识库等自研工具。这些工具均为千问AI平台 [MCP 商店](https://www.qianwenai.com/hub/mcp)的 One Key MCP 服务，用**按量付费 API Key** 直接鉴权；订阅后系统自动识别并应用附赠的免费额度与折扣，无需单独开通，不占用 Credits。

<Note>
  Harness 权益工具使用**按量付费 API Key**（`sk-ws-` 开头，早期创建的 Key 为 `sk-` 开头）鉴权，请勿使用 Token Plan 专属 API Key（`sk-sp-` 开头）。按量付费 API Key 在 [API Keys](https://platform.qianwenai.com/home/api-keys) 页面的**按量付费**区域查看。
</Note>

- **查看可用工具与额度**：在 [Token Plan](https://platform.qianwenai.com/home/analytics/token-plan/individual) 页面切换到 **Harness 权益用量**页签。
- **接入工具**：在 [MCP 商店](https://www.qianwenai.com/hub/mcp)点击服务卡片进入详情页，在**外部调用**区域选择目标客户端，复制平台给出的接入命令。

Harness 权益的额度与折扣说明详见 [Harness 权益](/token-plan/personal/token-plan-harness-benefits)。

## 示例：接入联网搜索增强版

以联网搜索增强版为例，展示 Harness 权益工具的接入流程。联网搜索增强版是 Standard 与 Pro 套餐附赠的 Harness 权益工具，订阅即享每月免费额度与 88 折后付费，无需单独开通，不占用 Credits。额度与折扣详见 [Harness 权益](/token-plan/personal/token-plan-harness-benefits)。

### 前提条件

1. 已订阅 Token Plan 个人版 Standard 或 Pro 套餐。
2. 已在 AI 编程工具（如 Claude Code、Qwen Code）中完成接入配置且能正常对话，详见[快速开始](/token-plan/overview)。
3. 已获取[按量付费 API Key](/api-reference/preparation/api-key)（格式为 `sk-ws-xxxxx`，早期创建的 Key 为 `sk-xxxxx`），用于调用 MCP 服务，与 Token Plan 专属 API Key（格式为 `sk-sp-xxxxx`）不同。

### 手动接入

直接将 MCP 配置写入本地 Agent 的全局配置。各工具的 MCP 地址在 [MCP 商店](https://www.qianwenai.com/hub/mcp)对应服务详情页的**外部调用**区域获取，API Key 用前提条件中的按量付费 API Key（`sk-ws-xxxxx`）。

以联网搜索增强版为例，URL 为 `https://maas.qianwenaiapi.com/api/v1/mcps/EnhancedSearch/mcp`，请求头 `Authorization: Bearer YOUR_API_KEY`，类型 HTTP Streamable。以下以几个工具为例：

<Tabs>
  <Tab title="OpenCode">
    ```bash
    opencode mcp add EnhancedSearch --url https://maas.qianwenaiapi.com/api/v1/mcps/EnhancedSearch/mcp --header "Authorization=Bearer YOUR_API_KEY"
    ```

    进入 OpenCode 后执行 `/mcps` 确认 EnhancedSearch 状态为 connected。
  </Tab>

  <Tab title="Codex">
    ```bash
    codex mcp add EnhancedSearch --url https://maas.qianwenaiapi.com/api/v1/mcps/EnhancedSearch/mcp
    ```

    Codex 不支持命令行设鉴权头，需在 `~/.codex/config.toml` 的 `[mcp_servers.EnhancedSearch]` 下添加：

    ```toml
    [mcp_servers.EnhancedSearch]
    url = "https://maas.qianwenaiapi.com/api/v1/mcps/EnhancedSearch/mcp"
    bearer_token_env_var = "DASHSCOPE_API_KEY"
    ```

    设置环境变量：`export DASHSCOPE_API_KEY=YOUR_API_KEY`
  </Tab>

  <Tab title="Claude Code">
    ```bash
    claude mcp add EnhancedSearch https://maas.qianwenaiapi.com/api/v1/mcps/EnhancedSearch/mcp -t http -H "Authorization: Bearer YOUR_API_KEY"
    ```

    进入 Claude Code 后执行 `/mcp` 确认 EnhancedSearch 状态为 connected。
  </Tab>

  <Tab title="Qwen Code">
    在 `~/.qwen/settings.json` 的 `mcpServers` 中添加：

    ```json
    "EnhancedSearch": {
      "httpUrl": "https://maas.qianwenaiapi.com/api/v1/mcps/EnhancedSearch/mcp",
      "headers": { "Authorization": "Bearer YOUR_API_KEY" }
    }
    ```
  </Tab>
</Tabs>

其他 Harness 权益工具的 MCP 地址同样在 [MCP 商店](https://www.qianwenai.com/hub/mcp)对应服务详情页的**外部调用**区域获取，配置方式相同。完整的 MCP 外部调用说明（含 SDK 集成）详见[外部调用](/agent-infra/mcp/external-invocation)。
