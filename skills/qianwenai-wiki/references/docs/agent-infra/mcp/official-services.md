> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# MCP 商店服务

> 千问AI平台 MCP 商店提供的 MCP 服务所有用户可见，均为 One Key MCP：无需开通，用按量付费 API Key 直接鉴权。支持挂载到 Managed Agent 由智能体自主调用，也支持通过外部调用集成至第三方应用或项目中。

MCP 商店服务均为 **One Key MCP**：无需手动开通，使用按量付费 API Key 直接鉴权，按量后付费。

<Note>
  MCP 商店的服务由千问AI平台在云端部署和托管。如服务支持填写您自己的密钥（例如做商业化定制时用的第三方 API Key），这类敏感信息会在创建时通过 KMS 加密管理。
</Note>

## One Key MCP

One Key MCP 服务无需手动开通，首次调用自动生效。以使用 **联网搜索增强版**（`EnhancedSearch`）MCP 服务为例：

<Steps>
  <Step title="进入 MCP 商店">
    前往[千问AI平台 MCP 商店](https://www.qianwenai.com/hub/mcp)，浏览并选择带有 One Key 标识的 MCP 服务。
  </Step>

  <Step title="获取接入配置">
    在服务详情页的**外部调用**区域，复制对应客户端的接入命令或 MCP 服务地址。使用您的按量付费 API Key（`DASHSCOPE_API_KEY`）即可完成鉴权，无需为该服务单独申请密钥。
  </Step>

  <Step title="开始调用">
    配置完成后即可调用。首次调用自动生效，无需手动开通。如服务提供免费额度，将自动激活。
  </Step>
</Steps>

## 挂载到 Managed Agent

在智能体编辑页的 **MCP 服务器** 区点击 **添加 MCP 服务**，从下拉选择目标服务；或在创建 / 更新智能体的 API 里用 `mcp_servers` 字段指定，详见 [Agent MCP](/agent-infra/managed-agents/build-agent/mcp)。挂载后由智能体根据对话内容自主判断是否调用、调用哪个工具。

以下是几个参考使用场景：

**网页内容问答（单 MCP 服务）**

挂载联网抓取（`WebFetch`）MCP 服务，让智能体能读取指定网页的正文。在会话中发送一条测试消息："`请抓取这两个页面，对比它们的主要观点：<网页地址1>、<网页地址2>`"。智能体将多次调用 MCP 服务分别取回两个网页的内容，再据此生成对比结论。

**数学求解（单 MCP 服务）**

挂载代码解释器 MCP 服务，让智能体在沙盒环境中编写并执行 Python 代码求解。在会话中发送一条测试消息："`请你解答这道"鸡兔同笼"问题：假设共有头12个，脚32只，请问鸡兔各有多少只？`"。

**搜索与可视化（多 MCP 服务）**

同时挂载联网搜索增强版和代码解释器 MCP 服务。在会话中发送一条测试消息："`请搜索杭州未来几天的气温，并用折线图绘制走势`"。智能体先联网搜索获取数据，再用代码解释器生成图表，多次调用两个 MCP 服务。

## 外部调用 MCP 服务

千问AI平台支持通过外部调用将 MCP 服务集成至第三方应用或项目中，详情参考[外部调用](/agent-infra/mcp/external-invocation)。
