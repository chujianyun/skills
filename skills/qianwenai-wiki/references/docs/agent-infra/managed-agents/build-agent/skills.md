> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Agent Skills

> 技能是打包后的能力集合，封装常见任务的端到端流程。在控制台 Skill 管理页面管理，可被多个智能体复用。

## 类型

技能分两类：

- **市场技能**：控制台**技能**页面上的**前往 Skills 市场**链接指向主站的[技能市场](https://www.qianwenai.com/hub/skills)，可在市场中浏览和安装技能。
- **自定义**：以 zip 包形式上传的自有技能（不超过 10 MiB）。zip 包根目录须包含 `SKILL.md`，以 YAML 格式声明技能名称与描述，智能体根据描述决定何时调用。编写规范见[Skill 简介](/agent-infra/skills/introduction#创建自定义-skill)。

## 上传自定义技能

1. 在控制台**技能**页面点击**自定义 Skill**。
2. 选择本地 zip 包（不超过 10 MiB，根目录须包含 `SKILL.md`），提交后系统自动审查内容，进入 `checking` 状态。审查通过变为 `active`，可挂载到智能体；审查未通过变为 `rejected`，不能挂载。

通过 API 上传时，需先调用文件上传接口获得 `file_id`，再传入创建接口。完整参数与响应字段详见 [创建 Skill API](/api-reference/agent-infra/managed-agents/skill/create)。

<CodeGroup dropdown>
  ```bash
  curl -X POST "https://maas.qianwenaiapi.com/api/v1/agentstudio/skills" \
    -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{"file_id": "file_xxx"}'
  ```

  ```python
  skill = client.skills.create(file_id="file_xxx")
  print(skill.id)
  ```

  ```java
  Skill skill = client.skills().create(SkillCreateParam.builder()
      .fileId("file_xxx").build());
  System.out.println(skill.getId());
  ```
</CodeGroup>

## 版本管理

在技能详情页可上传新版本。挂载到智能体时必须指定具体版本号，后续上传新版本不影响已挂载的智能体。

通过 API 上传新版本时，同样需要先获得 `file_id`。版本号由服务端自动生成。完整参数与响应字段详见 [Skill API](/api-reference/agent-infra/managed-agents/skill/upload-version)。

<CodeGroup dropdown>
  ```bash
  curl -X POST "https://maas.qianwenaiapi.com/api/v1/agentstudio/skills/skill_xxx/versions" \
    -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{"file_id": "file_xxx"}'
  ```

  ```python
  sv = client.skills.versions.create("skill_xxx", file_id="file_xxx")
  print(sv.version)
  ```

  ```java
  SkillVersion sv = client.skills().createVersion("skill_xxx",
      SkillCreateParam.builder().fileId("file_xxx").build());
  System.out.println(sv.getVersion());
  ```
</CodeGroup>

## 挂载到智能体

在智能体编辑页的**技能**区点击**添加技能**，从下拉选择技能并指定版本。通过 API 创建或更新智能体时，在 `skills` 字段中指定技能 ID 与版本，详见 [创建 Agent API](/api-reference/agent-infra/managed-agents/agent/create)。

<CodeGroup dropdown>
  ```bash
  curl -X POST "https://maas.qianwenaiapi.com/api/v1/agentstudio/agents" \
    -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{
      "name": "my-agent",
      "model": {"id": "qwen3.7-max"},
      "skills": [
        {"type": "customer", "skill_id": "skill_xxx", "version": "1.0"}
      ]
    }'
  ```

  ```python
  agent = client.agents.create(
      name="my-agent",
      model="qwen3.7-max",
      skills=[
          {"type": "customer", "skill_id": "skill_xxx", "version": "1.0"},
      ],
  )
  print(agent.id)
  ```

  ```java
  Agent agent = client.agents().create(AgentCreateParam.builder()
      .name("my-agent")
      .model("qwen3.7-max")
      .skills(List.of(SkillConfig.builder()
          .type("customer")
          .skillId("skill_xxx")
          .version("1.0")
          .build()))
      .build());
  System.out.println(agent.getId());
  ```
</CodeGroup>

## 删除

技能只支持删除，不支持归档。在技能详情页点击**删除**，技能将被硬删除，不可恢复。已挂载到智能体的技能引用将失效。

<CodeGroup dropdown>
  ```bash
  curl -X DELETE "https://maas.qianwenaiapi.com/api/v1/agentstudio/skills/skill_xxx" \
    -H "Authorization: Bearer $DASHSCOPE_API_KEY"
  ```

  ```python
  client.skills.delete("skill_xxx")
  ```

  ```java
  client.skills().delete("skill_xxx");
  ```
</CodeGroup>

## 下一步

- [定义 Agent](/agent-infra/managed-agents/build-agent/define-agent)：在智能体上挂载技能。
- [发起会话](/agent-infra/managed-agents/sessions/create-session)：观察智能体如何调用技能。
- [Skill 简介](/agent-infra/skills/introduction)：Skill 与 MCP 的区别、自定义 Skill、调用触发机制。
