> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 模版管理

> 模版定义沙箱的基础镜像、资源规格、文件挂载、网络策略、环境变量与生命周期。基于模版可创建多个隔离实例。

模版是创建沙箱实例的前提。一个模版可创建多个实例，实例继承模版的运行环境配置。在 [Sandbox > 我的模版](https://platform.qianwenai.com/agent-infra/sandbox/my-template) 管理全部模版。

## 创建模版

点击**创建模版**，配置以下字段。

### 选择镜像

从七种基础镜像中选择其一：

| **镜像**           | **说明**                       | **适用场景**                 |
| ---------------- | ---------------------------- | ------------------------ |
| 代码解释器            | 轻量代码执行环境，支持 Python / Node.js | 代码执行、数据分析、脚本运行           |
| 浏览器              | 浏览器执行环境，可进行 UI 操作            | 网页自动化、截图、UI 测试           |
| 全能型              | 集成多种运行时的镜像                   | 需要多语言或综合能力的任务            |
| DeepSeek Harness | 预装 DeepSeek Harness 的运行环境    | 使用 DeepSeek Harness 执行任务 |
| OpenClaw         | 预装 OpenClaw 的运行环境            | 使用 OpenClaw 执行任务         |
| Codex            | 预装 Codex 的运行环境               | 使用 Codex 执行编码任务          |
| Hermes Agent     | 预装 Hermes Agent 的运行环境        | 使用 Hermes Agent 执行任务     |

### 基础配置

| **字段** | **说明**                                       |
| ------ | -------------------------------------------- |
| 模版名称   | 必填，自定义                                       |
| 资源配置   | 必选。1 Core｜2 GB（推荐）、2 Core｜4 GB 或 4 Core｜8 GB |

### 高级配置

按需展开高级配置，设置以下能力。

| **配置项** | **说明**                    |
| ------- | ------------------------- |
| 文件挂载    | 选择本地文件初始化到指定目录，最多上传 5 个文件 |
| 网络配置    | 设置访问白名单规则与黑名单规则           |
| 环境变量    | 以键值对形式注入环境变量              |
| 生命周期控制  | 空闲超时与最大存活时间二选一，最长保持 1 天   |

- **空闲超时（秒）**：无请求超时后自动休眠，不恢复状态，最长保持 1 天后释放。
- **最大存活时间（秒）**：实例首次创建或恢复后最长运行 1 天。

填写完成后点击**创建**。创建成功后模版出现在列表中。

## 查看与编辑模版

在模版列表中点击目标模版，查看基本信息并编辑资源规格、网络策略、环境变量等配置。每次更新后模版版本递增。

## 删除模版

在模版列表中删除不再使用的模版。

<Note>
  若模版仍存在运行中或已暂停的实例，将无法删除，需先释放这些实例。释放实例的操作详见[实例管理与使用](/agent-infra/sandbox/sdk)。
</Note>

## 通过 API 管理模版

除控制台外，还可通过 API 管理模版。详见 [Sandbox API - 模版管理](/api-reference/agent-infra/sandbox/introduction)。
