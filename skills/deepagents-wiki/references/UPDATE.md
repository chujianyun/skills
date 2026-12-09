# 更新协议

规范来源：<https://docs.langchain.com/oss/python/deepagents>

1. 重新盘点来源范围内的完整导航，不沿用旧页面数量猜测新范围。
2. 使用 `mktemp -d` 创建 staging，写入 `docs/`、可选 `assets/` 和 `inventory.json`。
3. `inventory.json` 使用 `schema_version: 1`，包含 `source_root`、`coverage`、`pages` 和可选 `assets`。每个 page 记录 `title`、`source_url`、`source_path`、`local_path`，可选 `summary` 与 `keywords`。
4. `coverage.discovered` 必须等于成功页数加失败页数，`coverage.captured` 必须等于 pages 数量。失败列表非空时默认停止。
5. 先预演：

   ```bash
   python3 <skill-root>/scripts/sync_wiki_docs.py \
     --skill-root <skill-root> \
     --staging-dir <staging> \
     --dry-run
   ```

6. 预演完整且没有未授权删页后去掉 `--dry-run`。上游删页或改路径时，只有获得授权才加 `--prune`；旧文件会移到 `references/.baize-trash/`。
7. `UNCHANGED` 表示成功且零文件写入。`CHANGED` 后重新验证本地搜索和安装副本。

若当前 Agent 安装了 `$baize`，优先用它完成抓取、覆盖率核对、位置判断和自动化配置。没有可用调度器时不要私自修改系统 cron。

## Deep Agents 来源发现与目录规则

1. 抓取 `https://docs.langchain.com/llms.txt`（Deep Agents 属于 AGENT RUNTIME 产品索引）、`https://docs.langchain.com/sitemap.xml`，以及 `https://raw.githubusercontent.com/langchain-ai/docs/main/src/docs.json`；同时把 docs.json 当次的提交 SHA 固定为配图下载地址。
2. 当前 docs.json 使用 `navigation.products[].menu[].dropdowns[]` 结构：进入 `AGENT RUNTIME → Build → dropdowns[Python]`，取 `tabs[].tab == "Deep Agents"` 的全部页面（含 group 的 `root` 与嵌套 group），再取 `tabs[].tab == "Learn"` 下 `oss/python/deepagents/*` 的教程页；与 sitemap 中 `/oss/python/deepagents/` 路径合并去重。参考 `NAVIGATION.json` 中保存的分组、旧入口和规范来源，但必须重新盘点，不能固定为 44 页。
3. 优先请求官方页面的 `.md` 导出并跟随重定向。`changelog-py` 的重定向终点只返回 HTML，需要直接抓取 `https://docs.langchain.com/oss/python/releases/changelog.md`。按最终规范 URL 去重：`mcp` → LangChain MCP、`a2a` → Agent Server A2A、`openwiki` → OpenWiki overview、`managed-deep-agents` → `managed-deep-agents-overview`。
4. 目录沿用现有文档映射（本地 `Examples/Deep Agents/` 对应导航 Learn → Tutorials → Deep Agents），分组自身有正文时使用该目录下的 `index.md`。保留全部代码、标签页、折叠区和表格；移除文首的 Documentation Index 提示；只在代码围栏之外改写链接，按规范 URL 与旧入口的完整映射将范围内链接改为本地相对路径（空格与括号做百分号编码，锚点保留）。
5. 在生成哈希前，把形如 `NAME_API_KEY="your-…"` 或 `NAME_API_KEY="<…API_KEY>"` 的示例密钥占位符统一为 `<API_KEY>`；`<LANGSMITH_AGENT_ID>`、URL、模型名等非密钥占位符保持原样。发现疑似真实凭据时停止并报告位置，不回显原值。
6. 正文配图在官方 `.md` 导出中以 `https://mintcdn.com/<project>/<token>/<repo path>` 形式出现；把 `<repo path>` 拼到 `https://raw.githubusercontent.com/langchain-ai/docs/<固定提交>/src/` 下载到 `assets/images/`，文件名取 URL 最后一段，同一图片去重，Markdown 中的图片说明按需转义下划线。保留上游 MIT 许可。
7. 在执行本页前面的 dry-run/sync 后，按实际盘点同步 `NAVIGATION.json` 和 `SOURCE.md` 的覆盖数、目录映射和来源证据。若语料、来源与映射均未变化，这些说明文件也不得重写。
8. 已知上游瑕疵：`Context management/Skills.md` 示例代码块中的 `references/api-patterns.md` 是仓库相对路径，不对应站内页面，保留原文不改写。运行本地全文检索至少验证 `create_deep_agent`、`CompositeBackend`、`interrupt_on`；检查所有本地图片与 Markdown 链接实际存在，再按所在仓库的注册、提交与安装规则收尾。
