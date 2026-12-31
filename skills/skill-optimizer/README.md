# skill-optimizer

审查并优化已有 Skill，帮助它用尽量少、确实有效的指令稳定完成任务。既查缺失的保障，也识别冗余规则、过宽触发和不必要的停顿；有效的内容可以保留原样。

## 核心检查项与六步闭环

围绕六大常见问题审查并按需重构：

1. **触发描述复杂 → 明确触发意图**：精简 `description`，前移核心用途与触发时机，按需补反触发。
2. **SKILL.md 冗长 → 拆解并压缩**：按职责分流到 `references/`、`scripts/`、`assets/`（一级引用深度），删减重复与无增量说明。
3. **长资料无 TOC → 建立目录索引**：所有超过 200 行的 Markdown 文档（含长 `SKILL.md` 与 `references/`）优先在顶部创建并同步 TOC。
4. **长步骤无清单 → 补充 Checklist**：有明确多步骤（如 ≥3–4 个先后依赖步骤或含门禁/验收）的 Skill 优先提供可勾选 Checklist 或阶段检查点；简单单步任务不强加清单。
5. **情感与敏感信息过滤**：清理主观情绪化修辞、客套话与口水话；脱敏密钥、Token、隐私信息与本机路径，报告绝不回显明文值。
6. **缺少设计模式 → 引入模式优化**：结合 Tool Wrapper / Generator / Reviewer / Inversion / Pipeline 与配套模板库，按需引入最小骨架。

整包重构遵循 6 步闭环（局部小改仅执行相关步骤，不过度包装）：

```text
审查 → 拆解 → 压缩 → 索引 → 检查点 → 情感与敏感信息过滤
```

本技能审查技能本身，不负责执行被审查技能的业务任务。

## 从失败开始验证

保留旧版和失败样本，改动后复查原失败与相邻反例。安装了 `skill-evals` 时可继续测触发选择、比较新旧输出或匿名换序评审。仅诊断时仍保持只读，缺少配套技能也可单独使用。打包时需保留预检脚本。

## 如何使用

- “大概怎么优化这个 Skill”：运行只读预检并交付按 P0/P1/P2 排序的问题、逐项修改建议与设计模式判断，不改文件。
- “只检查 description”：围绕触发边界做局部审查。
- 讨论方案后说“按这个思路改好并验证”：按闭环完成范围内重构、预检复扫与必要校验，不重复询问已有授权。

### 只读预检脚本（Python 3 标准库，零外部依赖）

```bash
python3 skills/skill-optimizer/scripts/preflight_scan.py /path/to/target-skill
python3 skills/skill-optimizer/scripts/preflight_scan.py /path/to/target-skill --strict --json
```

脚本自动检查 Markdown 行数与 >200 行缺 TOC、TOC 锚点与引用断链、一级引用深度、多步骤缺 Checklist 提示，以及明文密钥/Token/内网地址/本机路径/隐私信息位置（严格不回显明文值）。

## 验证与边界

验证结果区分静态审查、脚本预检、场景推演与实际运行；未实测不宣称触发率或完成率提升。

授权按完整对话与仓库规则判断：只要建议时保持只读，已授权实施时连续完成重构与复扫；高风险或范围外操作需单独确认。每个环节结束都会明确交代你现在是否需要操作，以及下一步是等待核对、自动继续、受阻还是本轮已完成。

## 目录结构

- [SKILL.md](SKILL.md)：执行入口与六步闭环工作流
- [scripts/preflight_scan.py](scripts/preflight_scan.py)：只读预检与收尾复扫脚本
- [references/review-checklist.md](references/review-checklist.md)：六大维度审查清单、验证与优先级标准
- [references/skill-design-review-framework.md](references/skill-design-review-framework.md)：指令取舍、自由度平衡、拆解与五大模式框架
- [references/refactor-templates.md](references/refactor-templates.md)：触发改写、TOC、Checklist、模式骨架与脱敏模板库
- [references/skill-creation-best-practices-claude-api-docs.md](references/skill-creation-best-practices-claude-api-docs.md)：Claude 平台编写细节参考（通用规范优先）
- [tests/test_preflight_scan.py](tests/test_preflight_scan.py)：预检脚本单元测试（`python3 -m unittest discover -s skills/skill-optimizer/tests -v`）
