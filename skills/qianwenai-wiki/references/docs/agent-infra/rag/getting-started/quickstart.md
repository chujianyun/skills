> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 快速开始

> 3 步创建知识库，完成一次检索与问答

完成本指南后，将创建一个文档知识库，上传文档，在 Playground 中体验检索与问答，并通过 API 发起一次检索请求。

<Tip>
  首次登录控制台时自动开通知识库服务，并发放 720 小时免费额度。
</Tip>

## 前置条件

- [千问AI平台账号](https://platform.qianwenai.com/)
- 千问AI平台 API Key（在[API Key 页面](https://platform.qianwenai.com/home/api-keys)创建，以 `sk-` 开头）

## 操作步骤

<Steps>
  <Step title="创建知识库并上传文档">
    进入控制台 [**知识管理**](https://platform.qianwenai.com/agent-infra/rag/knowledge/list)，点击 **创建知识库**。

    1. 填写名称和描述，知识库类型选择 **文档搜索**，使用场景选择 **基础文档问答**，点击 **下一步**。
    2. 数据来源选择 **上传文件**，拖拽或点击上传一份 PDF / Word / Markdown 文件。
    3. 索引设置保持默认，点击 **创建知识库**。

    系统自动完成解析、切片、向量化与索引构建。知识库状态变为 **已就绪** 即可检索。

    <Tip>
      知识库类型、使用场景、切片策略等完整配置说明见[创建知识库](/agent-infra/rag/data/create-kb)。
    </Tip>
  </Step>

  <Step title="在 Playground 中试问答">
    点击左侧 **Playground**，选择刚创建的知识库，在顶部切换到 **知识问答**，输入一个问题。

    系统先检索相关切片，再调用大模型生成带引用的回答。可切换不同模型（Qwen / DeepSeek）对比效果。
  </Step>

  <Step title="通过 API 接入应用">
    先将千问AI平台 API Key 配置到环境变量：

    ```bash
    export DASHSCOPE_API_KEY="REDACTED"
    ```

    再发起一次检索请求：

    ```bash
    curl -X POST https://maas.qianwenaiapi.com/api/v1/indices/rag/index/retrieve \
      -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
      -H "Content-Type: application/json" \
      -d '{
        "index_id": "<知识库ID>",
        "query": "<查询内容>",
        "top_k": 5
      }'
    ```

    `index_id` 在知识管理页面点击对应知识库即可复制。返回的 `nodes` 数组包含命中切片，按相关性分数倒序排列。API 检索返回的是相关内容，不是大模型生成的回答；带引用的回答在第 2 步的控制台知识问答中查看。
  </Step>
</Steps>

## 下一步

- 了解 RAG 工作原理：[核心概念](/agent-infra/rag/getting-started/concepts)
- 接入外部数据源：[数据连接器](/agent-infra/rag/data/connectors)
- 创建检索服务实现多库联合检索：[知识检索](/agent-infra/rag/service/retrieval)
- 创建问答服务获得流式回答：[知识问答](/agent-infra/rag/service/qa)
- 查看完整 API：[API 参考](/api-reference/agent-infra/rag/overview)
