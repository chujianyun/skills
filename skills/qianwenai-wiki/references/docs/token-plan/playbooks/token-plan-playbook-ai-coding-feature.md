> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# AI Coding · 给现有系统加功能

> 一句话描述需求，AI 读入现有代码增量加功能不动老逻辑。

<Note>**免责声明**：本页展示内容均为 AI 模型生成，仅供参考，不构成任何效果承诺；实际产出效果与 Credits 消耗以平台用量统计为准。</Note>

本篇用一套销售 CRM 跑通：它缺「客户跟进提醒」，超期客户没人管——在 Qoder 里把现有代码交给 `qwen3.7-max`，一句话让它在不动搜索、筛选等老功能的前提下增量补上提醒。

工具：Qoder · `qwen3.7-max` 读入现有代码 → 增量开发。

## 实测产出

同一套现有代码、仅追加一条功能指令，加功能前后（均可点击试用）：

<table><tbody><tr><td style={{ verticalAlign: "top" }}><p>加功能前的基础 CRM</p><p><Image src="https://g-adoc.alcasset.com/media/maas_docs/sfm/zh/images/6a4b3c2d1e0f9e1d.png" alt="基础 CRM" /></p><p>[点击试用](https://g-adoc.alcasset.com/media/maas_docs/sfm/zh/files/6a4b3c2d1e0f9e1e.html)</p></td><td style={{ verticalAlign: "top" }}><p>新增跟进提醒后</p><p><Image src="https://g-adoc.alcasset.com/media/maas_docs/sfm/zh/images/6a4b3c2d1e0f9e1f.png" alt="新增跟进提醒" /></p><p>[点击试用](https://g-adoc.alcasset.com/media/maas_docs/sfm/zh/files/6a4b3c2d1e0f9e1c.html)</p></td></tr></tbody></table>

## 步骤：一句话加功能

在 Qoder 里把现有代码连同下面的指令发给 `qwen3.7-max`：

```plaintext
这是我现有的 CRM 系统代码（见下方）。请在不改动现有功能（搜索、状态筛选）
的前提下，新增「客户跟进提醒」功能：
1. 超过 7 天未跟进的客户整行标红置顶（已成交、已流失客户不参与提醒）；
2. 页面顶部显示统计条「待跟进提醒：N 位客户超过 7 天未跟进」；
3. 新增「距上次跟进」列，显示天数并对提醒客户标红加粗；
保持现有代码风格，输出完整修改后的文件。
【现有代码】{粘贴文件内容}
```

## 说明

- **消耗**：本玩法涉及单轮增量开发（Qoder 工具内，需读入现有代码全文）。存量开发的消耗与代码库大小正相关——现有代码要进上下文，代码越大单轮输入越高。
- **一致性**：功能一次通过，超期置顶标红、成交与流失客户正确排除、恰好 7 天不误报。
