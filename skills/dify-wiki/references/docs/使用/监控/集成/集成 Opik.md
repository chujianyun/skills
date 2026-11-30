# 集成 Opik

> 本文档由 AI 自动翻译。如有任何不准确之处，请参考 [英文原版](https://docs.dify.ai/en/cloud/use-dify/monitor/integrations/integrate-opik.md)。

## Opik 简介

Opik 是一个开源的 LLM 评估平台，用于评估、测试和监控大型语言模型（LLM）应用。它由 Comet 开发，旨在促进对基于 LLM 的应用进行更直观的协作、测试和监控。

> [!NOTE]
>
> 如需了解更多详情，请参考 [Opik](https://www.comet.com/site/products/opik/)。

***

## 开始配置 Opik

使用托管版 Opik 时，按以下步骤注册账户并获取 API 密钥。如果自部署实例未启用身份验证，**API Key** 可留空。

### 1. 注册/登录 [Opik](https://www.comet.com/signup?from=llm)

### 2. 获取 Opik API 密钥

从右上角的用户菜单中获取 Opik API 密钥。点击 **API Key**，然后点击 API Key 进行复制：

![](../../../../assets/images/6f8e514e92c5f58ce901743c.png)

### 3. 集成 Opik 与 Dify

在 Dify 应用中配置 Opik。打开需要监控的应用，在侧边菜单中打开 **监控**，并在页面上选择 **追踪应用性能**。

![](../../../../assets/images/c491684541adf4812c8fa596.png)

点击配置后，按需填写 **API Key**，并输入 **项目** 名称。项目留空时使用 `Default Project`；新项目在收到第一条追踪记录时创建。**Workspace** 可留空，使用账户的默认工作区。自部署 Opik 需将 **Url** 设为以 `/api/` 结尾的 API 基础 URL（默认为 `https://www.comet.com/opik/api/`），然后保存。

![](../../../../assets/images/4a9592b7b250799495c018bf.png)

成功保存后，你可以在当前页面查看监控状态。

## 查看监控数据

配置完成后，你可以照常调试或使用 Dify 应用。新的运行记录可在 Opik 中查看，启用前的使用历史不会补发。

![](../../../../assets/images/ff0e8ad0febff6d8dd0fad8d.png)

当你切换到 Opik 时，可以在仪表板中查看 Dify 应用的详细操作日志。

![](../../../../assets/images/1a5990a6ea5dcff7893138bc.png)

通过 Opik 的详细 LLM 操作日志将帮助你优化 Dify 应用的性能。

![](../../../../assets/images/b22de67cb637c8830be6053a.png)

> [!NOTE]
>
> 保存配置并启用追踪后，重新运行应用，在监控服务中确认是否出现新的追踪记录。追踪数据会异步发送，仅保存配置不能确认追踪数据已送达。
>
> 新版 Agent 应用和使用 [新版 Agent 节点](../../%E7%BC%96%E6%8E%92/Workflow%20%E4%B8%8E%20Chatflow/%E8%8A%82%E7%82%B9/Agent.md#new-agent) 的工作流默认关闭 **采集内容**：整个工作流的输入、输出和大部分元数据会被移除，错误文本也会被脱敏。开启该设置后才会发送这些内容。经典 `agent-chat` 应用和仅使用经典 Agent 节点的工作流仍使用常规追踪。

## 监控数据列表

以下数据说明适用于常规追踪。新版 Agent 应用或包含新版 Agent 节点的工作流的追踪会使用新的 UUIDv7 追踪 ID，源 ID 和追踪运行 ID 则保留在 `dify.source.id` 和 `dify.tracing.run_id` 属性中。对于新版 Agent 应用，开启 **采集 Agent 内部过程** 后，包含内部模型和工具调用的 `Agent attempt` span 会替代常规 `llm` span。通过此方式采集的运行不会单独导出审核、建议问题和命名记录。

Dify 会按父子层级导出执行操作：消息包含 `llm` 调用，Chatflow 消息包含工作流及其节点操作。下表中的追踪 ID 和 span ID 由 Dify 派生生成，并非直接复制数据库 ID。只有模型调用会填充监控服务的原生 token 用量字段。

对于 Chatflow，追踪根节点是 `message`，输入为用户查询；查询为空时，使用工作流输入。其 `workflow` 子节点保留工作流的输入和输出。

以下明细列出 Dify 的源记录和元数据。实际导出时仅发送相关且可用的值，不会完整发送原始记录。

### **Workflow/Chatflow 追踪信息**

**用于追踪 Workflow 和 Chatflow**

| 工作流 | Opik 追踪 |
| - | - |
| 派生的追踪 ID | id（追踪记录） |
| user\_id | metadata.user\_id |
| workflow（Workflow）/ message（Chatflow） | name |
| start\_time | start\_time |
| end\_time | end\_time |
| Workflow 输入 / Chatflow 查询（为空时使用工作流输入） | input |
| outputs | output |
| 模型 token 消耗（LLM 调用） | usage（仅 llm span，追踪主体不含此字段） |
| metadata | metadata |
| error | error\_info |
| 会话 ID | thread\_id（追踪记录） |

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

| 聊天 | Opik Trace |
| - | - |
| 派生的追踪 ID | id（追踪记录） |
| end\_user\_session\_id（或 user\_id） | metadata.user\_id（追踪记录） |
| message | name |
| start\_time | start\_time |
| end\_time | end\_time |
| inputs | input |
| outputs | output |
| 模型 token 消耗（LLM 调用） | usage（仅 llm span，追踪主体不含此字段） |
| metadata | metadata |
| 会话 ID | thread\_id（追踪记录） |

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

| 审核 | Opik Tool |
| - | - |
| user\_id | metadata.user\_id |
| "moderation" | name |
| start\_time | start\_time |
| end\_time | end\_time |
| inputs | input |
| action, flagged | output |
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

| 建议问题 | Opik 工具 span |
| - | - |
| user\_id | metadata.user\_id |
| "suggested\_question" | name |
| start\_time | start\_time |
| end\_time | end\_time |
| inputs | input |
| suggested\_question | output |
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

| 数据集检索 | Opik Retriever |
| - | - |
| user\_id | metadata.user\_id |
| "dataset\_retrieval" | name |
| start\_time | start\_time |
| end\_time | end\_time |
| inputs | input |
| documents | output |
| metadata | metadata |
| message\_id | trace\_id |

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

| 工具 | Opik Tool |
| - | - |
| user\_id | metadata.user\_id |
| tool\_name | name |
| start\_time | start\_time |
| end\_time | end\_time |
| tool\_inputs | input |
| tool\_outputs | output |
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

| 生成名称 | Opik Tool |
| - | - |
| user\_id | metadata.user\_id |
| generate\_name | name |
| start\_time | start\_time |
| end\_time | end\_time |
| inputs | input |
| outputs | output |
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
