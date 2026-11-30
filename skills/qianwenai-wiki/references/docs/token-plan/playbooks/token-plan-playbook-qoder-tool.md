> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qoder 搭个人小工具

> 在 Qoder 里对话式搭记账、单词卡等个人小应用，零基础也能上手。

<Note>**免责声明**：本页展示内容均为 AI 模型生成，仅供参考，不构成任何效果承诺；实际产出效果与 Credits 消耗以平台用量统计为准。</Note>

本篇以一个单文件 HTML 记账本跑通「出码 → 自审修复」两轮 Agent 编码循环：先让模型出码，再让它以代码审查者身份自查边界问题并修复，最终产出可直接运行的记账本。

工具：Qoder · `qwen3.7-max` 两轮编码循环。

## 实测产出

以一个单文件 HTML 记账本跑通，输出的运行界面（示例数据）：

<Image src="https://g-adoc.alcasset.com/media/maas_docs/sfm/zh/images/6a4b3c2d1e0f9e3c.png" alt="记账本运行截图" width={360} />

可点击试用：[小记账本](https://g-adoc.alcasset.com/media/maas_docs/sfm/zh/files/6a4b3c2d1e0f9e3d.html)

## 步骤一：一句话需求

在 Qoder 里把下面的需求发给 `qwen3.7-max`：

```plaintext
帮我做一个单文件 HTML 记账本：
支持记录 日期/分类/金额/备注，数据存 localStorage，
顶部显示本月支出总额和分类饼图（不用外部库，Canvas 手绘），
手机浏览器可用，配色清爽治愈系。输出完整可运行的单文件 HTML。
```

## 步骤二：自审修复（Agent 循环关键步）

```plaintext
请你以严格代码审查者身份自查上面的代码：找出功能缺陷、边界问题
（如金额非法输入、localStorage 解析失败、饼图无数据时的显示），
修复后输出最终完整单文件 HTML。只输出最终版。
```

## 说明

- **消耗**：本玩法涉及 2 轮编码循环（出码 → 自审修复），第 2 轮要回读全部代码，所以明显比第 1 轮贵。
- **产出**：最终产出 23.8K 字符、可直接运行的单文件记账本。
