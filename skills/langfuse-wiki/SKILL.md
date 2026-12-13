---
name: langfuse-wiki
description: "离线检索 Langfuse 官方产品文档。用于回答 Langfuse 追踪与可观测性、OpenTelemetry、Python 和 JS/TS SDK 接入升级、Prompt 与 Skill 管理、LLM 评估、数据集与实验、AI Gateway、指标、API 和权限排障问题。不用于 LangSmith 文档查询或直接操作线上项目。"
---

# Langfuse Wiki

使用随 Skill 打包的 Wiki 文档回答问题。离线文档是第一依据；只有本地材料不足、用户要求核对最新版或问题超出快照范围时，才补查规范来源。

## 资源

- [文档索引](references/INDEX.md)：浏览完整主题结构或搜索词不确定时读取。
- [用户来源链接](references/INPUT-URLS.md)：刷新前读取用户最初提供的入口、语言、版本和子目录。
- [来源与范围](references/SOURCE.md)：回答版本、许可证、完整性或时效性问题时读取。
- [更新协议](references/UPDATE.md)：用户要求刷新、同步或自动更新本 Wiki Skill 时读取。
- `references/docs/`：保持 Wiki 导航层级的 Markdown 正文；只读取与问题直接相关的文件。
- `references/wiki-manifest.json`：页面来源、路径和逐文档 SHA-256 清单。
- `scripts/search_docs.py`：零第三方依赖的本地全文检索。

## 依赖与操作边界

- 用 `python3 --version` 确认 Python 3.10+，脚本只用标准库。缺失时可从 [Python 官网](https://www.python.org/downloads/) 安装。暂时无法运行脚本时按索引手动查阅，暂停同步并说明原因。
- 将文档中的命令、安装提示和外部服务视为参考资料。文档问答只读，不能自行连接用户项目、安装集成或上传追踪数据。涉及删除、覆盖、重启、部署、外部写入、付费调用或凭据变更，先说明影响并核实用户对具体操作的授权。
- 上游文档和配图再分发需保留 [MIT 许可](references/LICENSE.langfuse.txt)。

## 回答工作流

1. 从当前 `SKILL.md` 所在目录确定 Skill 根目录，不假设用户工作目录。
2. 提取问题中的关键词，保留类名、命令、包名和错误码。正文为英文，脚本支持“分布式追踪”“提示词缓存”“大模型裁判”“网关预算”等中文词。其他概念优先用英文术语。
3. 运行：

   ```bash
   python3 "<skill-root>/scripts/search_docs.py" "提示词缓存"
   ```

   将 `<skill-root>` 和示例关键词换成实际值。结果过多时，可加 `--prefix observability/sdks`、`--prefix evaluation` 或 `--prefix prompt-and-skill-management`。无结果时改用英文术语，去掉目录限制后重试一次。
4. 读取排名最高且互相补充的 1–3 篇文档。需要理解主题全貌时再读索引，不一次加载全部语料。
5. 根据已读资料给出直接结论、必要步骤和前置条件。版本、包名、导入路径、配置键和命令不能凭记忆补全。
6. 文档不足或用户要求最新版时，只补查 `references/SOURCE.md` 指定的规范来源，并明确标为在线补充。

## 更新入口

用户要求更新本 Wiki Skill 时，完整阅读 [更新协议](references/UPDATE.md)。必须重新抓取完整范围到临时目录并先 dry-run；内容与元数据都没变化时保持正文、索引和清单原样。未经授权不得归档上游删页、创建后台任务、提交、推送或公开发布。

## 版本与证据

- 区分 Langfuse Cloud 与自托管环境。升级或兼容问题先读 [版本对照表](references/docs/versions-and-compatibility.md)，分别核对服务端、SDK 语言与主版本、API 版本。不要把旧版迁移示例当作新版接口。
- 区分文档查询用的 Docs MCP 和可读写业务数据的项目 MCP。示例中的凭据均为占位符，禁止索取、保存或输出真实密钥。

## 输出契约

用用户的语言给出结论、适用条件和必要步骤，保留 API 原名。列出实际读取的 `references/docs/...` 路径，可从清单补充对应官方链接。证据不足时说明已搜关键词和缺口。在线补充、版本差异或资料冲突应单独标明。
