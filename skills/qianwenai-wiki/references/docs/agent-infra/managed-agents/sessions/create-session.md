> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 发起会话

> 会话承载智能体的一次运行实例，全部消息、工具调用与状态变更以事件形式实时记录。

## 会话（Session）

会话是智能体的一次运行实例，承载多轮消息、工具调用与状态变更。控制台**新建会话**用于调试；生产环境通过 API 创建与驱动，详见 [创建 Session API](/api-reference/agent-infra/managed-agents/session/create)。

### 新建会话

在智能体详情页点击**新建会话**，绑定运行环境（必选），可按名称/值逐行填写环境变量（注入会话运行时，代码中直接按名读取），完成后进入会话页面。密钥类取值建议改用密钥库：容器内仅存放占位符，真实值由网关在出网时替换，区别详见[密钥库认证](/agent-infra/managed-agents/sessions/credentials)。创建时服务端快照当时的智能体配置，后续编辑智能体不影响已有会话。

绑定的环境配置了预装包时，需等待预热完成，准备中的环境无法创建会话，详见[环境预热](/agent-infra/managed-agents/environment/cloud-hosting#环境预热)。

通过 API 创建会话时，需绑定智能体与运行环境，服务端自动快照当前智能体配置。完整参数与响应字段详见 [创建 Session API](/api-reference/agent-infra/managed-agents/session/create)。

<CodeGroup dropdown>
  ```bash
  curl -X POST "https://maas.qianwenaiapi.com/api/v1/agentstudio/sessions" \
    -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{
      "agent": {"type": "agent", "id": "agent_xxx"},
      "environment_id": "env_xxx",
      "title": "Q3 销售数据分析",
      "resources": [
        {"type": "file", "file_id": "file_xxx", "mount_path": "/uploads/workspace/data.csv"}
      ],
      "environment_variables": {"API_BASE_URL": "https://api.example.com"}
    }'
  ```

  ```python
  session = client.sessions.create(
      agent={"type": "agent", "id": "agent_xxx"},
      environment_id="env_xxx",
      title="Q3 销售数据分析",
      resources=[
          {"type": "file", "file_id": "file_xxx", "mount_path": "/uploads/workspace/data.csv"},
      ],
  )
  print(session.id, session.status)
  ```

  ```java
  Session session = client.sessions().create(SessionCreateParam.builder()
      .agent(SessionAgent.ofOverride(Map.of("type", "agent", "id", "agent_xxx")))
      .environmentId("env_xxx")
      .title("Q3 销售数据分析")
      .resources(List.of(SessionResource.builder()
          .type("file")
          .fileId("file_xxx")
          .mountPath("/uploads/workspace/data.csv")
          .build()))
      .build());
  System.out.println(session.getId() + " " + session.getStatus());
  ```
</CodeGroup>

### 会话级配置与 MCP 请求头

创建会话时通过 `agent` 对象可覆盖本会话的系统提示词（`system`）、工具（`tools`）、MCP Server（`mcp_servers`）与技能（`skills`），只传 `id` 则仅引用智能体。覆盖只作用于本会话，不改动智能体本身——多个会话可基于同一智能体各自定制。`mcp_configs` 为指定 MCP Server 的全部请求注入自定义 Header，常用于透传租户 ID、鉴权 token 等。

会话的生效配置可在会话页面的**智能体**标签页查看。

<CodeGroup dropdown>
  ```bash
  curl -X POST "https://maas.qianwenaiapi.com/api/v1/agentstudio/sessions" \
    -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{
      "agent": {
        "type": "agent_with_overrides",
        "id": "agent_xxx",
        "system": "你是本会话专用的数据核对助手，只输出核对结论。"
      },
      "environment_id": "env_xxx",
      "mcp_configs": [
        {"mcp_server_name": "crm", "headers": {"X-Tenant-Id": "tenant-demo"}}
      ]
    }'
  ```

  ```python
  session = client.sessions.create(
      agent={"type": "agent_with_overrides", "id": "agent_xxx",
             "system": "你是本会话专用的数据核对助手，只输出核对结论。"},
      environment_id="env_xxx",
      mcp_configs=[{"mcp_server_name": "crm", "headers": {"X-Tenant-Id": "tenant-demo"}}],
  )
  ```

  ```java
  Map<String, Object> agentOverride = Map.of(
      "type", "agent_with_overrides",
      "id", "agent_xxx",
      "system", "你是本会话专用的数据核对助手，只输出核对结论。");
  Map<String, String> headers = Map.of("X-Tenant-Id", "tenant-demo");

  Session session = client.sessions().create(SessionCreateParam.builder()
      .agent(agentOverride)
      .environmentId("env_xxx")
      .mcpConfigs(List.of(Map.of(
          "mcp_server_name", "crm",
          "headers", headers)))
      .build());
  ```
</CodeGroup>

省略的覆盖字段继承智能体源配置。覆盖语义（省略 / `null` / 空数组）与全部字段详见 [创建 Session API](/api-reference/agent-infra/managed-agents/session/create)；会话创建后可继续修改，见[管理会话](/agent-infra/managed-agents/sessions/manage-sessions)。

### 会话页面布局

- **事件面板**：实时展示当轮的处理过程。左上角下拉框可按类型筛选事件（All events / User / Agent / Tool / Tool\_output / Error / Model / System）。
- **右侧标签页**：**智能体**、**环境**、**环境变量**、**文件**、**密钥库**五个标签页，分别查看当前会话快照的配置；**环境变量**展示创建时注入的环境变量。
- **输入区**：底部输入框输入消息，点击**发送**提交；处理中可点击**中断**停止当前轮。

### 挂载文件

在会话页面的**资源**区上传或挂载已有文件，智能体在工具调用中按 `mount_path` 读写。详见 [文件上传与挂载](/agent-infra/managed-agents/context/file-upload)。运行时也可通过 API 动态挂载、查询与卸载资源，详见 [运行时挂载资源 API](/api-reference/agent-infra/managed-agents/session/resource-create)。

### 归档与删除

会话支持归档和删除两种操作：

- **归档**：状态变为 `terminated`（终态），事件历史保留可查。适用于已完成的会话。
- **删除**：硬删除，会话元数据、事件历史、内部拷贝的资源全部清除，不可恢复。如需保留事件历史请改用归档。

## 下一步

- [管理会话](/agent-infra/managed-agents/sessions/manage-sessions)：了解状态机、工具调用流程与归档删除。
- [会话事件流（SSE）](/agent-infra/managed-agents/sessions/event-stream)：了解全部事件类型与 SSE 订阅。
- [创建 Session API](/api-reference/agent-infra/managed-agents/session/create)：用 API 创建会话、发消息、订阅事件流。
