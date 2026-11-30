# 集成 LangSmith

> 本文档由 AI 自动翻译。如有任何不准确之处，请参考 [英文原版](https://docs.dify.ai/en/cloud/use-dify/monitor/integrations/integrate-langsmith.md)。

### LangSmith 简介

LangSmith 是一个用于构建生产级 LLM 应用的平台，它用于开发、协作、测试、部署和监控 LLM 应用。

LangSmith [官网介绍](https://www.langchain.com/langsmith)

### 配置 LangSmith

本章节将指引你注册 LangSmith 并将其集成至 Dify 平台内。

#### 1. 注册/登录 [LangSmith](https://www.langchain.com/langsmith)

#### 2. 创建项目

在 LangSmith 内创建项目，登录后在主页点击 **New Project** 创建一个自己的项目，**项目**将用于与 Dify 内的**应用**关联进行数据监测。

![在 LangSmith 内创建项目](../../../../assets/images/117327b00f92119ba505aff3.png)

在 LangSmith 内创建项目

创建完成之后在 Projects 内可以查看该项目。

![在 LangSmith 内查看已创建项目](../../../../assets/images/5a20fcc25444485c540577eb.png)

在 LangSmith 内查看已创建项目

#### 3. 创建项目凭据

创建项目凭据，在左侧边栏内找到项目设置 **Settings**。

![项目设置](../../../../assets/images/faed4a3915b4f2e2e62a7233.png)

项目设置

点击 **Create API Key**，创建一个项目凭据。

![创建一个项目 API Key](../../../../assets/images/bd7a737b69b5b500f7dda5a6.png)

创建一个项目 API Key

选择 **Personal Access Token** ，用于后续的 API 身份校验。

![创建一个 API Key](../../../../assets/images/688673877de5fef4284f3c50.png)

创建一个 API Key

将创建的 API key 复制保存。

![复制 API Key](../../../../assets/images/0ec895b37a65ea8230b75595.png)

复制 API Key

#### 4. 将 LangSmith 集成至 Dify 平台

在 Dify 应用内配置 LangSmith。打开需要监测的应用，在左侧边菜单内打开 **监测**，点击页面内的 **配置。**

![配置 LangSmith](../../../../assets/images/795eb8af3921653c71b59f8b.png)

配置 LangSmith

点击配置后，将 **API Key** 和 **项目** 名称粘贴到配置内并保存。密钥必须具备项目读取和追踪写入权限。**Endpoint** 默认为 `https://api.smith.langchain.com`；自定义 API 地址必须使用 HTTPS。

![配置 LangSmith](../../../../assets/images/1ad7078ccbbe77fe64a4fb7b.png)

配置 LangSmith

配置项目名需要与 LangSmith 内设置的项目一致，若项目不存在，LangSmith 会在收到第一条追踪记录时创建项目，保存配置时不会创建。

成功保存后可以在当前页面查看监测状态。

![查看配置状态](../../../../assets/images/b968d20875ba5109d33359d5.png)

查看配置状态

### 在 LangSmith 内查看监测数据

配置完成后，Dify 内应用的调试或生产数据可以在 LangSmith 查看监测数据。

![在 Dify 内调试应用](../../../../assets/images/c747a953d628d37f1c7d48b6.png)

在 Dify 内调试应用

![在 LangSmith 内查看应用数据](../../../../assets/images/68c43bb35e951aaff9d6143e.png)

在 LangSmith 内查看应用数据

![在 LangSmith 内查看应用数据](../../../../assets/images/a7904272830012a77dfab640.png)

在 LangSmith 内查看应用数据

> [!NOTE]
>
> 保存配置并启用追踪后，重新运行应用，在监控服务中确认是否出现新的追踪记录。追踪数据会异步发送，仅保存配置不能确认追踪数据已送达。
>
> 新版 Agent 应用和使用 [新版 Agent 节点](../../%E7%BC%96%E6%8E%92/Workflow%20%E4%B8%8E%20Chatflow/%E8%8A%82%E7%82%B9/Agent.md#new-agent) 的工作流默认关闭 **采集内容**：整个工作流的输入、输出和大部分元数据会被移除，错误文本也会被脱敏。开启该设置后才会发送这些内容。经典 `agent-chat` 应用和仅使用经典 Agent 节点的工作流仍使用常规追踪。

### 监测数据清单

以下数据说明适用于常规追踪。新版 Agent 应用或包含新版 Agent 节点的工作流的追踪会使用新的 UUIDv7 追踪 ID，源 ID 和追踪运行 ID 则保留在 `dify.source.id` 和 `dify.tracing.run_id` 属性中。对于新版 Agent 应用，开启 **采集 Agent 内部过程** 后，包含内部模型和工具调用的 `Agent attempt` span 会替代常规 `llm` span。通过此方式采集的运行不会单独导出审核、建议问题和命名记录。

Dify 会按父子层级导出执行操作：消息包含 `llm` 调用，Chatflow 消息包含工作流及其节点操作。未提供 `X-Trace-Id` 时，Chat/Chatflow 的根运行 ID 使用消息 ID，Workflow 使用工作流运行 ID。子运行 ID 通过派生生成。提供 `X-Trace-Id` 后，根运行 ID 也会通过派生生成，传入的 ID 保留在元数据中。`parent_run_id` 引用父运行导出后的运行 ID。只有模型调用会填充监控服务的原生 token 用量字段。

对于 Chatflow，追踪根节点是 `message`，输入为用户查询；查询为空时，使用工作流输入。其 `workflow` 子节点保留工作流的输入和输出。

以下明细列出 Dify 的源记录和元数据。实际导出时仅发送相关且可用的值，不会完整发送原始记录。

#### Workflow /Chatflow Trace 信息

**用于追踪 workflow 以及 chatflow**

| Workflow | LangSmith Chain |
| - | - |
| workflow\_run\_id（Workflow）/ message\_id（Chatflow），未提供 X-Trace-Id 时 | id（根运行） |
| user\_id | extra.metadata.user\_id |
| workflow（Workflow）/ message（Chatflow） | name |
| start\_time | start\_time |
| end\_time | end\_time |
| Workflow 输入 / Chatflow 查询（为空时使用工作流输入） | inputs |
| outputs | outputs |
| 模型 token 消耗（LLM 调用） | outputs.usage\_metadata |
| metadata | extra.metadata |
| error | error |
| 会话 ID | extra.metadata.session\_id |
| 父 span（如有） | parent\_run\_id |

**Workflow Trace Info**

* workflow\_id - Workflow 的唯一标识
* conversation\_id - 对话 ID
* workflow\_run\_id - 此次运行的 ID
* tenant\_id - 租户 ID
* elapsed\_time - 此次运行耗时
* status - 运行状态
* version - Workflow 版本
* total\_tokens - 此次运行使用的 token 总数
* file\_list - 处理的文件列表
* triggered\_from - 触发此次运行的来源
* workflow\_run\_inputs - 此次运行的输入数据
* workflow\_run\_outputs - 此次运行的输出数据
* error - 此次运行中发生的错误
* query - 运行时使用的查询
* workflow\_app\_log\_id - Workflow 应用日志 ID
* message\_id - 关联的消息 ID
* start\_time - 运行开始时间
* end\_time - 运行结束时间
* workflow node executions - workflow 节点运行信息
* Metadata
  * workflow\_id - Workflow 的唯一标识
  * conversation\_id - 对话 ID
  * workflow\_run\_id - 此次运行的 ID
  * tenant\_id - 租户 ID
  * elapsed\_time - 此次运行耗时
  * status - 运行状态
  * version - Workflow 版本
  * total\_tokens - 此次运行使用的 token 总数
  * file\_list - 处理的文件列表
  * triggered\_from - 触发来源

#### Message Trace 信息

**用于追踪 llm 对话相关**

| Chat | LangSmith Chain / LLM |
| - | - |
| message\_id（未提供 X-Trace-Id 时） | id（根运行） |
| end\_user\_session\_id | extra.metadata.end\_user\_session\_id |
| message | name |
| start\_time | start\_time |
| end\_time | end\_time |
| inputs | inputs |
| outputs | outputs |
| 模型 token 消耗（LLM 调用） | outputs.usage\_metadata |
| metadata | extra.metadata |
| error | error |
| 会话 ID | extra.metadata.session\_id |

**Message Trace Info**

* message\_id - 消息 ID
* message\_data - 消息数据
* end\_user\_session\_id - 用户的 session\_id
* conversation\_model - 对话模式
* message\_tokens - 消息中的令牌数
* answer\_tokens - 回答中的令牌数
* total\_tokens - 消息和回答中的总令牌数
* error - 错误信息
* inputs - 输入数据
* outputs - 输出数据
* file\_list - 处理的文件列表
* start\_time - 开始时间
* end\_time - 结束时间
* conversation\_mode - 对话模式
* Metadata
  * conversation\_id - 消息所属对话的 ID
  * ls\_provider - 模型提供者
  * ls\_model\_name - 模型 ID
  * status - 消息状态
  * from\_end\_user\_id - 发送用户的 ID
  * from\_account\_id - 发送账户的 ID
  * agent\_based - 是否基于代理
  * workflow\_run\_id - 工作流运行 ID
  * from\_source - 消息来源
  * message\_id - 消息 ID

#### Moderation Trace 信息

**用于追踪对话审查**

| Moderation | LangSmith Tool |
| - | - |
| user\_id | extra.metadata.user\_id |
| moderation | name |
| start\_time | start\_time |
| end\_time | end\_time |
| inputs | inputs |
| action, flagged | outputs |
| metadata | extra.metadata |
| message\_id | parent\_run\_id |

**Message Trace Info**

* message\_id - 消息 ID
* user\_id: 用户 id
* workflow\_app\_log\_id workflow\_app\_log\_id
* inputs - 审查的输入数据
* message\_data - 消息数据
* flagged - 是否被标记为需要注意的内容
* action - 执行的具体行动
* preset\_response - 预设响应
* start\_time - 审查开始时间
* end\_time - 审查结束时间
* Metadata
  * message\_id - 消息 ID
  * action - 执行的具体行动
  * preset\_response - 预设响应

#### Suggested Question Trace 信息

**用于追踪建议问题**

| Suggested Question | LangSmith Tool |
| - | - |
| user\_id | extra.metadata.user\_id |
| suggested\_question | name |
| start\_time | start\_time |
| end\_time | end\_time |
| inputs | inputs |
| suggested\_question | outputs |
| metadata | extra.metadata |
| message\_id | parent\_run\_id |

**Message Trace Info**

* message\_id - 消息 ID
* message\_data - 消息数据
* inputs - 输入的内容
* outputs - 输出的内容
* start\_time - 开始时间
* end\_time - 结束时间
* total\_tokens - 令牌数量
* status - 消息状态
* error - 错误信息
* from\_account\_id - 发送账户的 ID
* agent\_based - 是否基于代理
* from\_source - 消息来源
* model\_provider - 模型提供者
* model\_id - 模型 ID
* suggested\_question - 建议的问题
* level - 状态级别
* status\_message - 状态信息
* Metadata
  * message\_id - 消息 ID
  * ls\_provider - 模型提供者
  * ls\_model\_name - 模型 ID
  * status - 消息状态
  * from\_end\_user\_id - 发送用户的 ID
  * from\_account\_id - 发送账户的 ID
  * workflow\_run\_id - 工作流运行 ID
  * from\_source - 消息来源

#### Dataset Retrieval Trace 信息

**用于追踪知识库检索**

| Dataset Retrieval | LangSmith Retriever |
| - | - |
| user\_id | extra.metadata.user\_id |
| dataset\_retrieval | name |
| start\_time | start\_time |
| end\_time | end\_time |
| inputs | inputs |
| documents | outputs |
| metadata | extra.metadata |
| message\_id | parent\_run\_id |

**Dataset Retrieval Trace Info**

* message\_id - 消息 ID
* inputs - 输入内容
* documents - 文档数据
* start\_time - 开始时间
* end\_time - 结束时间
* message\_data - 消息数据
* Metadata
  * message\_id 消息 ID
  * ls\_provider 模型提供者
  * ls\_model\_name 模型 ID
  * status 消息状态
  * from\_end\_user\_id 发送用户的 ID
  * from\_account\_id 发送账户的 ID
  * agent\_based 是否基于代理
  * workflow\_run\_id 工作流运行 ID
  * from\_source 消息来源

#### Tool Trace 信息

**用于追踪工具调用**

| Tool | LangSmith Tool |
| - | - |
| user\_id | extra.metadata.user\_id |
| tool\_name | name |
| start\_time | start\_time |
| end\_time | end\_time |
| tool\_inputs | inputs |
| tool\_outputs | outputs |
| metadata | extra.metadata |
| message\_id | parent\_run\_id |

**Tool Trace Info**

* message\_id 消息 ID
* tool\_name 工具名称
* start\_time 开始时间
* end\_time 结束时间
* tool\_inputs 工具输入
* tool\_outputs 工具输出
* message\_data 消息数据
* error 错误信息，如果存在
* inputs 消息的输入内容
* outputs 消息的回答内容
* tool\_config 工具配置
* time\_cost 时间成本
* tool\_parameters 工具参数
* file\_url 关联文件的 URL
* Metadata
  * message\_id 消息 ID
  * tool\_name 工具名称
  * tool\_inputs 工具输入
  * tool\_outputs 工具输出
  * tool\_config 工具配置
  * time\_cost 时间成本
  * error 错误信息
  * tool\_parameters 工具参数
  * message\_file\_id 消息文件 ID
  * created\_by\_role 创建者角色
  * created\_user\_id 创建者用户 ID

#### Generate Name Trace 信息

**用于追踪会话标题生成**

| Generate Name | LangSmith Tool |
| - | - |
| user\_id | extra.metadata.user\_id |
| generate\_name | name |
| start\_time | start\_time |
| end\_time | end\_time |
| inputs | inputs |
| outputs | outputs |
| metadata | extra.metadata |

**Generate Name Trace Info**

* conversation\_id 对话 ID
* inputs 输入数据
* outputs 生成的会话名称
* start\_time 开始时间
* end\_time 结束时间
* tenant\_id 租户 ID
* Metadata
  * conversation\_id 对话 ID
  * tenant\_id 租户 ID
