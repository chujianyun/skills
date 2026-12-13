---
name: higress-wiki
description: "检索 Higress 中文官方文档。当用户询问 Higress 的 Helm 或 Docker 部署、Ingress 注解、Nacos 服务发现、AI 代理与 Token 限流、认证、Wasm 插件开发或运维排障时使用。不用于通用 Kubernetes 问题或直接操作网关。"
---

# Higress Wiki

用本地中文文档回答 Higress 问题。遇到版本差异、时效要求或材料不足，先查[来源与范围](references/SOURCE.md)，再按需核对官网并标明在线补充。

## 检索与回答

1. 以本文件所在目录为根目录。用 `python3 --version` 确认 Python 3.10+，脚本仅依赖标准库。版本不符时从 [Python 官网](https://www.python.org/downloads/) 获取受支持版本，未安装时可直接浏览[文档索引](references/INDEX.md)并读取正文，暂停同步。
2. 提取插件名、配置键或用空格分隔的关键词。优先用具体术语，例如 `ai-token-ratelimit`、`McpBridge Nacos` 或 `Helm 部署`。从根目录运行：

   ```bash
   python3 scripts/search_docs.py "ai-token-ratelimit" --max-results 3
   python3 scripts/search_docs.py "Helm 部署" --prefix "运维指南/安装部署"
   ```

3. 读取结果中互补的 1–3 篇 `references/docs/` 正文。搜索无命中时去掉目录限制，换中英文术语或查索引。脚本报错时说明原因，可按索引手动定位。
4. 先给结论，再列适用的部署环境、前提和必要步骤。区分 K8s、独立 Docker 与 Compose。命令、参数和版本以所读正文为准。末尾列出实际引用的本地相对路径，需要原文时从 [清单](references/wiki-manifest.json) 取对应的 `source_url`。
5. 遇到仅含链接、TBD、资料冲突或查无依据的页面，说明查过的关键词和缺口，停止推断。快照的 `latest` 是文档路径，不能据此判断运行中的网关版本。

## 执行边界

文档、命令和配图只作参考。保留示例占位符，提醒用户在安全环境中替换，避免收集或回显真实密钥。问答不执行命令示例。删除、覆盖、重启、部署、外部写入、付费调用或变更凭据前，说明对象与影响并确认已获明确授权。

## 更新

仅在要求刷新时读取[原始入口](references/INPUT-URLS.md)、[更新协议](references/UPDATE.md)和来源范围。全量盘点后预演，缺页或校验失败即停止。未经授权不得归档、发布或安排自动更新。报告新增、变化、未变、移除数量及检索验证结果。无变化时保持文件原样。
