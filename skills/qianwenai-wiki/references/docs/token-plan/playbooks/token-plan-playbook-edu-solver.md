> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 交互式教育解题 · 一题变讲解网页

> 一道题变成分步讲解 + 可拖动验证的单文件交互网页。

<Note>**免责声明**：本页展示内容均为 AI 模型生成，仅供参考，不构成任何效果承诺；实际产出效果与 Credits 消耗以平台用量统计为准。</Note>

本篇用一道长方形花园题跑通：一句话把题目丢给 `qwen3.8-max`，直接产出可在浏览器打开的交互网页——分步讲解逐步展开，拖动滑块实时校验答案，学生动手探索，老师零代码出课件。

调用链：`qwen3.8-max`（一句话需求 → 完整交互 HTML）。纯文本生成，产出可直接在浏览器打开。

## 实测产出

以一道长方形花园题跑通，输出的交互式讲解网页（分步展开 + 拖动滑块实时校验）：

<Image src="https://g-adoc.alcasset.com/media/maas_docs/sfm/zh/images/6a4b3c2d1e0f9e16.png" alt="交互式讲解网页截图" width={480} />

可点击试用：[交互式讲解网页](https://g-adoc.alcasset.com/media/maas_docs/sfm/zh/files/6a4b3c2d1e0f9e15.html)

## 步骤：一题变交互网页

把题目连同下面的指令发给 `qwen3.8-max`：

```plaintext
你是一位耐心的初中数学老师。把这道题做成单文件交互式讲解网页（纯 HTML+CSS+JS）：
「长方形花园，长比宽多 4 米，周长 28 米，求长宽与面积」。
要求：分步讲解默认折叠、点击逐步展开；拖动滑块猜测宽度实时校验、命中答案高亮祝贺；
底部给标准答案与面积。只输出完整可运行的单文件 HTML。
```

## 说明

- **消耗**：本玩法涉及文本生成（`qwen3.8-max`，一次产出完整交互网页）。生成完整交互 HTML 输出量大且含思考过程，单次消耗明显高于普通问答，属正常现象。
- **产出**：产出为可直接在浏览器运行的单文件网页，无需服务器。
