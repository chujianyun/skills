# 集成 Phoenix

> 本文档由 AI 自动翻译。如有任何不准确之处，请参考 [英文原版](https://docs.dify.ai/en/cloud/use-dify/monitor/integrations/integrate-phoenix.md)。

### Phoenix 简介

[Arize Phoenix](https://arize.com/phoenix/) 是 [Arize AI](https://arize.com/?utm_source=dify-docs\&utm_medium=partner\&utm_campaign=partner-docs\&utm_content=integrate-phoenix) 推出的开源平台，基于 OpenTelemetry 构建，为 LLM 工作流和 Agent 提供可观测性、评估、提示工程和实验能力。

可使用 Arize 托管的 [Phoenix Cloud](%E9%9B%86%E6%88%90%20Phoenix.md#配置-phoenix-cloud)，也可在自有基础设施上自部署 Phoenix（单个容器即可运行）。Dify 从服务端发送追踪数据，因此自部署的端点需要能从公网访问。

如需面向生产环境团队、AI 原生公司和企业的全功能平台，可改用 [Arize 集成](%E9%9B%86%E6%88%90%20Arize.md) 接入 [Arize AX](https://arize.com/products/ax/)。

追踪数据接入后，可参考 Arize 的 [Agent 评估指南](https://arize.com/ai-agents/agent-evaluation/) 和 [LLM 评估指南](https://arize.com/resources/llm-evaluation/)，了解如何用追踪数据调试故障、评估 Agent 行为、监控模型质量。

### 配置 Phoenix

本章节将指引你注册 Phoenix 并将其集成至 Dify 平台内。

如果自部署的 Phoenix 实例未启用身份验证，可跳过以下账户和 API 密钥步骤，并将 **API Key** 留空。

#### 1. 注册/登录 [Phoenix](https://app.arize.com/auth/phoenix/signup)

### 2. 获取 Phoenix API 密钥

从右上角的用户菜单中获取 Phoenix API 密钥。点击 **API Key**，然后点击 API Key 进行复制：

![](../../../../assets/images/84b834c8e90fc8641651b77b.png)

### 3. 集成 Phoenix 与 Dify

在 Dify 应用中配置 Phoenix。打开需要监控的应用，在侧边菜单中打开 **监控**，并在页面上选择 **追踪应用性能**。

![](../../../../assets/images/0064eeee767c6cc9705f4b36.png)

点击配置后，输入 **项目** 名称；若启用了身份验证，还需填写 **API Key**。在 **Endpoint** 中填写 Phoenix 实例的基础 URL，然后保存。不要添加 `/v1/traces`，Dify 会自动补全数据接入路径。

![](../../../../assets/images/7f88a5118c20eb357fea7590.png)

成功保存后，你可以在当前页面查看监控状态。

![](../../../../assets/images/50e276fc3a38e2b4db921beb.png)

### 配置 Phoenix Cloud

本章节将指引你注册 Phoenix Cloud 并将其集成至 Dify 平台内。

#### 1. 注册/登录 [Phoenix Cloud](https://app.arize.com/auth/phoenix/signup)

### 2. 创建你的 Phoenix 空间

你可以在右上角的用户菜单中创建 Phoenix 空间。点击 创建空间，然后为你的空间提供一个唯一的 URL 标识符：

![](../../../../assets/images/153e6beefff27284f8a01eb4.png)

保存成功后，你可以在概览页面查看空间的状态。

![](../../../../assets/images/dfc8b04fc0627152ff76b506.png)

### 3. 创建你的 Phoenix API 密钥

启动空间后，你可以在左下角的用户菜单中点击 设置 来创建 Phoenix API 密钥。点击 系统密钥，然后为你的 API 密钥命名：

![](../../../../assets/images/90d8f2c50520dfaa8602f8bd.png)

### 4. 集成 Phoenix Cloud 与 Dify

在 Dify 应用中配置 Phoenix。打开需要监控的应用，在侧边菜单中打开 **监控**，并在页面上选择 **追踪应用性能**。

![](../../../../assets/images/0064eeee767c6cc9705f4b36.png)

点击配置后，粘贴 **API Key** 和 **项目** 名称，并在 **Endpoint** 中填写完整的 Phoenix Cloud 空间 URL（例如 `https://app.phoenix.arize.com/s/<space>`），然后保存。

![](../../../../assets/images/7f88a5118c20eb357fea7590.png)

成功保存后，你可以在当前页面查看监控状态。

![](../../../../assets/images/50e276fc3a38e2b4db921beb.png)

> [!NOTE]
>
> 保存配置并启用追踪后，重新运行应用，在监控服务中确认是否出现新的追踪记录。追踪数据会异步发送，仅保存配置不能确认追踪数据已送达。
>
> 新版 Agent 应用和使用 [新版 Agent 节点](../../%E7%BC%96%E6%8E%92/Workflow%20%E4%B8%8E%20Chatflow/%E8%8A%82%E7%82%B9/Agent.md#new-agent) 的工作流默认关闭 **采集内容**：整个工作流的输入、输出和大部分元数据会被移除，错误文本也会被脱敏。开启该设置后才会发送这些内容。经典 `agent-chat` 应用和仅使用经典 Agent 节点的工作流仍使用常规追踪。

## 监控数据列表

以下数据说明适用于常规追踪。新版 Agent 应用或包含新版 Agent 节点的工作流的追踪会使用新的 UUIDv7 追踪 ID，源 ID 和追踪运行 ID 则保留在 `dify.source.id` 和 `dify.tracing.run_id` 属性中。对于新版 Agent 应用，开启 **采集 Agent 内部过程** 后，包含内部模型和工具调用的 `Agent attempt` span 会替代常规 `llm` span。通过此方式采集的运行不会单独导出审核、建议问题和命名记录。

Dify 会按父子层级导出执行操作：消息包含 `llm` 调用，Chatflow 消息包含工作流及其节点操作。对于消息 ID、工作流运行 ID 或调用方传入的 ID，追踪 ID 会保留非零 UUID 或 32 位十六进制 ID 的值，其他值则通过哈希转换。span ID 通过派生生成。提供的 `X-Trace-Id` 优先于消息 ID 或工作流运行 ID。只有模型调用会填充监控服务的原生 token 用量字段。

每个 span 的 `user.id` 优先使用 `end_user_session_id`，不可用时使用 `user_id`。独立的 `metadata.user_id` 字段仍保留 Dify 用户记录的 ID。

以下明细列出 Dify 的源记录和元数据。实际导出时仅发送相关且可用的值，不会完整发送原始记录。

### **Workflow/Chatflow 追踪信息**

**用于追踪 Workflow 和 Chatflow**

| 工作流 | Phoenix 追踪 |
| - | - |
| workflow\_run\_id | metadata.workflow\_run\_id |
| user\_id | user.id（回退值）；metadata.user\_id |
| workflow | name |
| start\_time | start\_time\_unix\_nano |
| end\_time | end\_time\_unix\_nano |
| inputs | input.value |
| outputs | output.value |
| 模型 token 消耗（LLM 调用） | llm.token\_count.prompt / completion / total |
| metadata | metadata |
| error | status.code / status.message |
| 会话 ID | session.id |

**工作流追踪信息**

* workflow\_id - 工作流唯一标识符
* conversation\_id - 对话 ID
* workflow\_run\_id - 当前运行的 ID
* tenant\_id - 租户 ID
* elapsed\_time - 当前运行所用时间
* status - 运行状态
* version - 工作流版本
* total\_tokens - 当前运行使用的总令牌数
* file\_list - 处理的文件列表
* triggered\_from - 触发当前运行的来源
* workflow\_run\_inputs - 当前运行的输入数据
* workflow\_run\_outputs - 当前运行的输出数据
* error - 当前运行期间遇到的错误
* query - 运行期间使用的查询
* workflow\_app\_log\_id - Workflow 应用日志 ID
* message\_id - 关联的消息 ID
* start\_time - 运行开始时间
* end\_time - 运行结束时间
* workflow node executions - 工作流节点执行信息
* 元数据
  * workflow\_id - 工作流唯一标识符
  * conversation\_id - 对话 ID
  * workflow\_run\_id - 当前运行的 ID
  * tenant\_id - 租户 ID
  * elapsed\_time - 当前运行所用时间
  * status - 运行状态
  * version - 工作流版本
  * total\_tokens - 当前运行使用的总令牌数
  * file\_list - 处理的文件列表
  * triggered\_from - 触发当前运行的来源

#### **消息追踪信息**

**用于追踪 LLM 相关对话**

| 聊天 | Phoenix Trace |
| - | - |
| message\_id（提供 X-Trace-Id 时除外） | trace\_id |
| end\_user\_session\_id | user.id；metadata.end\_user\_session\_id |
| message | name |
| start\_time | start\_time\_unix\_nano |
| end\_time | end\_time\_unix\_nano |
| inputs | input.value |
| outputs | output.value |
| 模型 token 消耗（LLM 调用） | llm.token\_count.prompt / completion / total |
| metadata | metadata |
| 会话 ID | session.id |

**消息追踪信息**

* message\_id - 消息 ID
* message\_data - 消息数据
* end\_user\_session\_id - 用户会话 ID
* conversation\_model - 对话模式
* message\_tokens - 消息中的令牌数
* answer\_tokens - 答案中的令牌数
* total\_tokens - 消息和答案中的总令牌数
* error - 错误信息
* inputs - 输入数据
* outputs - 输出数据
* file\_list - 处理的文件列表
* start\_time - 开始时间
* end\_time - 结束时间
* conversation\_mode - 对话模式
* 元数据
  * conversation\_id - 对话 ID
  * ls\_provider - 模型供应商
  * ls\_model\_name - 模型 ID
  * status - 消息状态
  * from\_end\_user\_id - 发送用户的 ID
  * from\_account\_id - 发送账户的 ID
  * agent\_based - 消息是否基于代理
  * workflow\_run\_id - 工作流运行 ID
  * from\_source - 消息来源

#### **审核追踪信息**

**用于追踪对话审核**

| 审核 | Phoenix Tool |
| - | - |
| user\_id | user.id（回退值）；metadata.user\_id |
| "moderation" | name |
| start\_time | start\_time\_unix\_nano |
| end\_time | end\_time\_unix\_nano |
| inputs | input.value |
| action, flagged | output.value |
| metadata | metadata |

**审核追踪信息**

* message\_id - 消息 ID
* user\_id - 用户 ID
* workflow\_app\_log\_id - Workflow 应用日志 ID
* inputs - 审核输入数据
* message\_data - 消息数据
* flagged - 内容是否被标记需要注意
* action - 采取的具体行动
* preset\_response - 预设响应
* start\_time - 审核开始时间
* end\_time - 审核结束时间
* 元数据
  * message\_id - 消息 ID
  * action - 采取的具体行动
  * preset\_response - 预设响应

#### **建议问题追踪信息**

**用于追踪建议问题**

以工具 span 的形式发送到消息的追踪中。

| 建议问题 | Phoenix 工具 span |
| - | - |
| user\_id | user.id（回退值）；metadata.user\_id |
| "suggested\_question" | name |
| start\_time | start\_time\_unix\_nano |
| end\_time | end\_time\_unix\_nano |
| inputs | input.value |
| suggested\_question | output.value |
| metadata | metadata |

**消息追踪信息**

* message\_id - 消息 ID
* message\_data - 消息数据
* inputs - 输入内容
* outputs - 输出内容
* start\_time - 开始时间
* end\_time - 结束时间
* total\_tokens - 令牌数量
* status - 消息状态
* error - 错误信息
* from\_account\_id - 发送账户的 ID
* agent\_based - 是否基于代理
* from\_source - 消息来源
* model\_provider - 模型供应商
* model\_id - 模型 ID
* suggested\_question - 建议问题
* level - 状态级别
* status\_message - 状态消息
* 元数据
  * message\_id - 消息 ID
  * ls\_provider - 模型供应商
  * ls\_model\_name - 模型 ID
  * status - 消息状态
  * from\_end\_user\_id - 发送用户的 ID
  * from\_account\_id - 发送账户的 ID
  * workflow\_run\_id - 工作流运行 ID
  * from\_source - 消息来源

#### **数据集检索追踪信息**

**用于追踪知识库检索**

| 数据集检索 | Phoenix Retriever |
| - | - |
| user\_id | user.id（回退值）；metadata.user\_id |
| "dataset\_retrieval" | name |
| start\_time | start\_time\_unix\_nano |
| end\_time | end\_time\_unix\_nano |
| inputs | input.value |
| documents | output.value |
| metadata | metadata |
| 由 message\_id 派生的 ID | parent\_span\_id |

**数据集检索追踪信息**

* message\_id - 消息 ID
* inputs - 输入内容
* documents - 文档数据
* start\_time - 开始时间
* end\_time - 结束时间
* message\_data - 消息数据
* 元数据
  * message\_id - 消息 ID
  * ls\_provider - 模型供应商
  * ls\_model\_name - 模型 ID
  * status - 消息状态
  * from\_end\_user\_id - 发送用户的 ID
  * from\_account\_id - 发送账户的 ID
  * agent\_based - 是否基于代理
  * workflow\_run\_id - 工作流运行 ID
  * from\_source - 消息来源

#### **工具追踪信息**

**用于追踪工具调用**

| 工具 | Phoenix Tool |
| - | - |
| user\_id | user.id（回退值）；metadata.user\_id |
| tool\_name | name |
| start\_time | start\_time\_unix\_nano |
| end\_time | end\_time\_unix\_nano |
| tool\_inputs | input.value |
| tool\_outputs | output.value |
| metadata | metadata |

#### **工具追踪信息**

* message\_id - 消息 ID
* tool\_name - 工具名称
* start\_time - 开始时间
* end\_time - 结束时间
* tool\_inputs - 工具输入
* tool\_outputs - 工具输出
* message\_data - 消息数据
* error - 错误信息（如果有）
* inputs - 消息的输入
* outputs - 消息的输出
* tool\_config - 工具配置
* time\_cost - 时间消耗
* tool\_parameters - 工具参数
* file\_url - 关联文件的 URL
* 元数据
  * message\_id - 消息 ID
  * tool\_name - 工具名称
  * tool\_inputs - 工具输入
  * tool\_outputs - 工具输出
  * tool\_config - 工具配置
  * time\_cost - 时间消耗
  * error - 错误信息（如果有）
  * tool\_parameters - 工具参数
  * message\_file\_id - 消息文件 ID
  * created\_by\_role - 创建者角色
  * created\_user\_id - 创建者用户 ID

#### **生成名称追踪信息**

**用于追踪对话标题生成**

| 生成名称 | Phoenix Tool |
| - | - |
| user\_id | user.id（回退值）；metadata.user\_id |
| generate\_name | name |
| start\_time | start\_time\_unix\_nano |
| end\_time | end\_time\_unix\_nano |
| inputs | input.value |
| outputs | output.value |
| metadata | metadata |

**生成名称追踪信息**

* conversation\_id - 对话 ID
* inputs - 输入数据
* outputs - 生成的对话名称
* start\_time - 开始时间
* end\_time - 结束时间
* tenant\_id - 租户 ID
* 元数据
  * conversation\_id - 对话 ID
  * tenant\_id - 租户 ID
