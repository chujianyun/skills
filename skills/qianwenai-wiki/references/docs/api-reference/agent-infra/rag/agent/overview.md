> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Agent 管理概述

> 知识库 Agent 实例的全生命周期管理 API

知识库 Agent 是知识检索（[`knowledge/search`](/api-reference/agent-infra/rag/knowledge/search)）和知识问答（[`knowledge/chat`](/api-reference/agent-infra/rag/knowledge/chat)）的运行主体。Agent 管理 API 支持通过代码完成 Agent 的创建、配置、发布、查询和删除，无需前往控制台手动操作。

## 和运行时 API 的关系

```mermaid
graph LR
  subgraph 管理["管理 API（本组）"]
    direction TB
    M1["create / update / deploy"]
    M2["list / get"]
    M3["copy / delete"]
  end
  M1 -->|"产出 agent_id"| R1["knowledge/search"]
  M1 -->|"产出 agent_id"| R2["knowledge/chat"]
```

先用管理 API 创建并发布 Agent，获取 `agent_id` 后，再用运行时 API 发起检索或问答。

## 生命周期

```mermaid
graph TD
  C["create"] --> D["draft / beta"]
  D --> U["update（编辑草稿配置）"]
  U --> DP["deploy"]
  DP --> S["deployed / 版本号自增"]
  S -->|"改描述"| U2["update（仅版本描述）"]
  S -->|"改配置"| U
  S --> CP["copy → 新 Agent<br/>（draft / beta）"]
  D --> DEL["delete → deleted"]
  S --> DEL2["delete → deleted"]
```

<Note>
  `agent_config` 仅支持修改 `beta` 草稿版本。已发布版本仅能修改 `agent_version_desc` 字段；如需更新配置，须先通过 update 接口更新草稿，再通过 deploy 接口发布新版本。删除为软删除，接口幂等：重复删除不会报错。
</Note>

## API 列表

所有端点均为 POST + JSON body，路径前缀 `/api/v1/indices/rag/app/`。

| 操作       | 端点                 | 说明                     |
| -------- | ------------------ | ---------------------- |
| 创建 Agent | `POST /app/create` | 创建新 Agent，初始状态 `draft` |
| 更新 Agent | `POST /app/update` | 更新名称、描述或草稿配置           |
| 发布 Agent | `POST /app/deploy` | 将 beta 草稿发布为新版本        |
| 删除 Agent | `POST /app/delete` | 软删除，接口幂等               |
| 查询列表     | `POST /app/list`   | 分页查询当前租户下的 Agent       |
| 查询详情     | `POST /app/get`    | 获取 Agent 完整信息，支持指定版本   |
| 复制 Agent | `POST /app/copy`   | 复制已有 Agent，生成新的草稿      |

## 场景

Agent 分为两种场景（`agent_scene`）：

| 场景   | 值        | 用途              | 对应运行时 API          |
| ---- | -------- | --------------- | ------------------ |
| 知识问答 | `chat`   | 配置问答模型、引用、拒答等   | `knowledge/chat`   |
| 知识检索 | `search` | 配置多库路由、混排、检索参数等 | `knowledge/search` |

两种场景的 `agent_config` 结构不同，详见各接口文档。

<Note>
  对外使用 `chat`（内部映射为 `general`）；`search` 内外一致。
</Note>
