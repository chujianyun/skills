> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 概览

> 多知识库聚合问答体验入口

Playground 是知识库的交互式调试面板。选择一个或多个知识库，输入问题，即可实时查看检索结果与模型回答。

<Note>
  知识问答会消耗免费额度或产生按量付费费用。
</Note>

## 功能

| 功能      | 说明                                                |
| ------- | ------------------------------------------------- |
| 检索/问答切换 | 顶部切换 **知识问答**（检索后由大模型生成回答）与 **知识检索**（仅返回相关切片，不生成） |
| 模型切换    | 支持 Qwen 系列模型，可对比生成效果                              |
| 引用高亮    | 回答中标注引用来源，点击可定位到原文切片                              |
| 知识源可视化  | 显示命中文档卡片与数据源计数                                    |

## 使用步骤

<Steps>
  <Step title="进入 Playground">
    登录控制台，进入 [**Playground**](https://platform.qianwenai.com/agent-infra/rag/playground)。
  </Step>

  <Step title="选择知识库">
    在知识库列表中点击选择一个知识库卡片。
  </Step>

  <Step title="选择检索或问答模式">
    在顶部切换 **知识问答**（检索后生成自然语言回答）或 **知识检索**（仅返回相关切片列表）。
  </Step>

  <Step title="输入问题">
    在底部输入框输入问题，按回车发送。系统会先检索相关切片，再调用大模型生成回答。
  </Step>

  <Step title="查看结果">
    结果区域会展示：

    - 模型生成的回答文本
    - 引用标注（如 \[1] \[2]），点击可展开原文
    - 命中的切片列表与相关性分数
  </Step>
</Steps>

## 使用建议

<Tip>
  Playground 适合用来验证知识库的检索质量和问答效果。在正式接入应用前，建议先在 Playground 中测试几轮，确认召回和回答符合预期。
</Tip>

- **切片质量检查**：观察返回的切片是否包含正确答案，如果命中率低，调整[切片策略](/agent-infra/rag/data/chunking)
- **模型对比**：切换不同 Qwen 模型对比回答质量，选择最适合业务场景的模型

## 与知识库详情页的区别

| 入口            | 适用场景               |
| ------------- | ------------------ |
| Playground    | 选择一个知识库快速验证检索与问答效果 |
| 知识库详情页 → 知识检索 | 针对单个知识库做召回测试       |
| 知识库详情页 → 知识问答 | 针对单个知识库做问答测试       |
