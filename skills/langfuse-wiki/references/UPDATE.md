# 更新协议

规范来源：<https://langfuse.com/docs>
用户原始入口见 [来源链接](INPUT-URLS.md)，机器可读列表位于 `wiki-manifest.json` 的 `wiki.input_urls`。

1. 先读取原始入口、规范根和已记录范围，保留语言、版本和子目录限制。重定向不替换原始入口；新增链接不自动扩大授权范围。再重新盘点来源范围内的完整导航，不沿用旧页面数量猜测新范围。
2. 使用 `mktemp -d` 创建 staging，写入 `docs/`、可选 `assets/` 和 `inventory.json`。
3. `inventory.json` 使用 `schema_version: 1`，包含 `source_root`、`input_urls`、`coverage`、`pages` 和可选 `assets`。每个 page 记录 `title`、`source_url`、`source_path`、`local_path`，可选 `summary` 与 `keywords`。
4. `coverage.discovered` 必须等于成功页数加失败页数，`coverage.captured` 必须等于 pages 数量。失败列表非空时默认停止。
5. 先预演：

   ```bash
   python3 <skill-root>/scripts/sync_wiki_docs.py \
     --skill-root <skill-root> \
     --staging-dir <staging> \
     --dry-run
   ```

6. 预演完整且没有未授权删页后去掉 `--dry-run`。上游删页或改路径时，只有获得授权才加 `--prune`；旧文件会移到 `references/.baize-trash/`。
7. 本次用户新增入口写入 `inventory.input_urls`，脚本会去重追加并保留旧入口；旧清单没有原始入口时不猜测，用规范根及已记录范围更新。带凭据或签名的链接不落盘，先取得可长期使用的安全地址。
8. `UNCHANGED` 表示成功且零文件写入。`CHANGED` 后重新验证本地搜索和安装副本。

## Langfuse 抓取细节

- 重新比对 [产品文档索引](https://langfuse.com/llms-docs.txt)、[站点地图](https://langfuse.com/sitemap-0.xml)、Docs 导航及 [官方源码](https://github.com/langfuse/langfuse-docs/tree/main/content/docs)。逐页请求规范地址加 `.md`，检查重定向，合并重复入口。保留原始链接及已知页面的路径映射。
- 去除 `<!-- agent-instructions -->` 起的通用页脚。保留代码围栏、表格、折叠内容与图示，检查动态生成的 RBAC 权限、路线图和公开示例的警告。将内链和图片改为本地相对路径，保留外链，检查示例凭据与上游许可。配图按原路径放入 `assets/images/`。
- 核对每页标题、路径、来源和非空正文。部分失败时停止，不用残缺数据刷新。新版本上线前复测中文和英文检索、链接、哈希及二次同步的零写入行为。

若当前 Agent 安装了 `$baize`，优先用它完成抓取、覆盖率核对、位置判断和自动化配置。没有可用调度器时不要私自修改系统 cron。
