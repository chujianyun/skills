# 更新协议

规范来源：<https://higress.ai/docs/latest>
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

若当前 Agent 安装了 `$baize`，优先用它完成抓取、覆盖率核对、位置判断和自动化配置。没有可用调度器时不要私自修改系统 cron。

## Higress 抓取细节

- 依照 [来源与范围](SOURCE.md) 合并三个入口。按路径和语言过滤后检查每个网页的规范地址、标题及 `#markdown-content-storage` 中的 Markdown，去除站点元数据，保留作者和转换说明。正文为空或未完整下载时重试，仍缺失就停止。
- 优先沿用清单中的路径。相对文档链接按源文件所在目录解析。旧的 `plugins/` 路径需核对 `user/plugins/`，请求屏蔽插件位于 `security/request-block`。同步前检查链接、凭据占位符、许可和图片完整性。
- 区分公开版与本地扩展副本。本站图片沿用 `/img/` 后的路径，仅本地可把额外图片放在 `assets/external/`。不要把本地外链图或引用这些文件的清单提交到公开仓库。
