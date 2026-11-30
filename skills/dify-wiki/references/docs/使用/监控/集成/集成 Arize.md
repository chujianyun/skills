# 集成 Arize

> 本文档由 AI 自动翻译。如有任何不准确之处，请参考 [英文原版](https://docs.dify.ai/en/cloud/use-dify/monitor/integrations/integrate-arize.md)。

### Arize 简介

[Arize AX](https://arize.com/products/ax/) 是 [Arize AI](https://arize.com/?utm_source=dify-docs\&utm_medium=partner\&utm_campaign=partner-docs\&utm_content=integrate-arize) 推出的全功能平台，为 LLM 和 Agent 驱动的应用提供可观测性、在线与离线评估、监控和实验能力。它面向生产环境团队、AI 原生公司和企业，支持托管云与企业自部署两种部署方式。

如需用于实验或单容器自部署的开源方案，可改用 [Phoenix 集成](%E9%9B%86%E6%88%90%20Phoenix.md)。

追踪数据接入后，可参考 Arize 的 [Agent 评估指南](https://arize.com/ai-agents/agent-evaluation/) 和 [LLM 评估指南](https://arize.com/resources/llm-evaluation/)，了解如何用追踪数据调试故障、评估 Agent 行为、监控模型质量。

### 配置 Arize

本章节将指引你注册 Arize 并将其集成至 Dify 平台内。

#### 1. 注册/登录 [Arize](https://app.arize.com/auth/join)

### 2. 获取 Arize API 密钥

从右上角的用户菜单中获取 Arize API 密钥。点击 **API Key**，然后点击 API Key 进行复制：

![](../../../../assets/images/2f9ce26bbc58bd2cbd5976f7.png)

### 3. 集成 Arize 与 Dify

在 Dify 应用中配置 Arize。打开需要监控的应用，在侧边菜单中打开 **监控**，并在页面上选择 **追踪应用性能**。

![](../../../../assets/images/543b1ae3e42470d75b25b774.png)

点击配置后，将 **API Key**、**Space ID** 和 **项目** 名称粘贴到配置中并保存。**Endpoint** 默认为 `https://otlp.arize.com`，必须指向 OTLP/gRPC 收集器。URL 中的路径不会使用，不要填写 HTTP `/v1/traces` 地址。

![](../../../../assets/images/0db72a47b2eb8526843a6105.png)

成功保存后，你可以在当前页面查看监控状态。

![](../../../../assets/images/8584d5d4174d65b43d0bb82b.png)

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

| 工作流 | Arize 追踪 |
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

| 聊天 | Arize Trace |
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

| 审核 | Arize Tool |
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

| 建议问题 | Arize 工具 span |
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

| 数据集检索 | Arize Retriever |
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

| 工具 | Arize Tool |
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

| 生成名称 | Arize Tool |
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
