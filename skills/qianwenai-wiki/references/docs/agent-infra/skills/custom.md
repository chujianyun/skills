> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 技能市场

> 介绍千问AI平台技能市场首页结构、技能包，以及如何安装技能和技能包。

技能市场是千问AI平台开放的 Skill 共享社区，所有用户都可以浏览、安装和发布 Skill。

<Note>
  技能市场的 Skill 装给 Agent 客户端（Qoder、Claude Code 等）用；控制台的自定义 Skill 装到千问AI平台的智能体上。两条路互不影响，详见 [Skill 简介](/agent-infra/skills/introduction)。
</Note>

## 技能市场首页

首页顶部**精选技能**与**技能包**左右排布，下方是全部 **Skills** 列表：

- **精选技能**：平台推荐的单个技能，如技能查找、千问-文本生成、千问-视觉理解等。每个技能卡片显示名称、安全检测状态、作者和热度（综合浏览与安装次数得出）。
- **技能包**：多个相关技能的集合，如千问AI平台技能包、阿里云平台技能包。点击可查看包内包含的技能列表。
- **Skills**：全部技能列表，支持按**技能类型**筛选（内容创作、通用工具、开发运维、数据分析、企业经营、金融服务、产业服务等）和关键词搜索。

如果你想把自己开发的 Skill 发布到技能市场，详见[发布和管理 Skill](/agent-infra/skills/publish)。

## 安装千问AI平台技能市场

首页顶部有一段提示词：

> 请根据 [skillshub.md](https://www.qianwenai.com/hub/install/skillshub.md) 安装千问AI平台技能市场

点击**复制给你的 Agent**按钮，把这段提示词贴给你的 Agent（如 Qoder、Claude Code），Agent 会按 `skillshub.md` 的说明自动完成以下动作：

1. 检查本地是否已安装千问AI平台 CLI，未安装或版本过低会自动安装/更新。
2. 下载默认技能**技能查找**，让 Agent 具备检索技能市场全部 Skill 的能力。

完成后，Agent 就可以按需在技能市场里查找并安装其他 Skill。

## 技能包

技能包是多个相关技能的集合，适合一次性安装一组功能互补的 Skill。技能包详情页展示：

- 技能包名称、标识和描述。
- 包含的技能列表（技能名称、类型、提供方、热度）。
- 安装方式：与单个技能一致（让 Agent 装 / 我自己装），区别在于安装的是整个技能包英文标识（形如 `qianwen-forge-pack`），Agent 或 CLI 会一次性拉取包内全部技能。

## 安装技能和技能包

每个技能或技能包的详情页右侧都有**安装方式**区，提供两种安装方式。

### 让 Agent 装

点击**让 Agent 装**标签，页面给出一段提示词，形如：

- **技能**：「请根据 `https://www.qianwenai.com/hub/install/skillshub.md`，安装 `@qianwen-ai/qianwen-find-skills`。」
- **技能包**：「请根据 `https://www.qianwenai.com/hub/install/skillshub-pack-install`，安装 `qianwen-forge-pack`。」

点**复制提示词**贴给你的 Agent，Agent 会自动完成检测和安装。也可以点**加入我的 Agent**直接添加。

### 我自己装

点击**我自己装**标签，提供两种手动方式：

**方式一：CLI 安装**（需千问AI平台 CLI 1.8.0 及以上版本，用法见 [CLI](/api-reference/preparation/cli)）

先安装或更新 CLI：

```bash
npm install -g @qianwenai/qianwen-cli@latest
```

然后安装技能：

```bash
qianwen skills install @qianwen-ai/qianwen-text
```

**方式二：下载 Zip**

点**下载 Zip**按钮，把技能包解压到本地的 skills 目录。这种方式不需要 CLI。

<Note>
  走「让 Agent 装」时，如果 CLI 缺失或版本过低，Agent 会按提示词指向的说明自行安装，不需要你手动干预。只有「下载 Zip」这一种方式不需要 CLI。
</Note>

## 与智能体联动

技能市场和控制台的自定义 Skill 是两条路：

|         | 技能市场                           | 自定义 Skill       |
| ------- | ------------------------------ | --------------- |
| **面向**  | 所有用户                           | 当前账号            |
| **安装到** | Agent 客户端（Qoder、Claude Code 等） | 千问AI平台的智能体      |
| **发布**  | 需实名认证，受开源协议约束                  | 上传 ZIP 包即可，不进社区 |
| **管理**  | 在「我的 Skills」中管理版本              | 在控制台**技能**页面管理  |

### 把技能市场的 Skill 加入到托管智能体

有两种方式把技能市场的 Skill 加入到托管智能体：从 Skill 详情页加入，或在智能体详情页直接配置。

**方式一：从 Skill 详情页加入**

1. 在技能市场的 Skill 详情页点击**加入我的 Agent**。
2. 选择目标**业务空间**和该空间下对应的**智能体**。
3. 点击**同意并添加**，即可把该 Skill 加入到所选智能体。

**方式二：在智能体详情页配置**

1. 进入[托管智能体列表](https://platform.qianwenai.com/agent-infra/managed-agent/agents)，选择目标业务空间。
2. 点击目标智能体的**详情**，进入详情页。
3. 点击**编辑**，在技能区为智能体配置技能市场中的 Skill 并指定版本，保存即可。

无论用哪种方式，加入后该智能体会话时可自动调用该 Skill。在控制台或通过 API 管理 Skill 的挂载、版本指定与删除见 [Agent Skills](/agent-infra/managed-agents/build-agent/skills)。

## 下一步

- [发布和管理 Skill](/agent-infra/skills/publish)：把自己开发的 Skill 发布到技能市场供所有人安装，并管理已发布版本。
- [Skill 简介](/agent-infra/skills/introduction)：Skill 是什么、自定义 Skill 的 ZIP 包规范。
- [Agent Skills](/agent-infra/managed-agents/build-agent/skills)：在控制台或 API 上传、挂载、管理版本。
