# 用白泽构建本机快照

需要 Python 3.10+、可访问 Qoder CN 官网及其公开图片的网络，以及[公开仓库](https://github.com/chujianyun/skills)中的[白泽 Skill](https://github.com/chujianyun/skills/tree/main/skills/baize)。只安装了本 Skill 时，先获取仓库以使用白泽的构建和安装脚本。抓取脚本通过官网导航、[官方索引](https://docs.qoder.cn/llms.txt)和[站点地图](https://docs.qoder.cn/sitemap.xml)核对范围，逐页下载 Markdown，并保存图片和清单。简体中文栏目中的 API 参考和 SDK 也在范围内。图文快照仅用于本地检索，公开再分发许可需向上游确认。[Qoder CN 用户协议](https://terms.alicdn.com/legal-agreement/terms/c_platform_service_agreement/20231023213402278/20231023213402278.html)

在仓库根目录执行。第二条命令成功后再构建。

```sh
staging_dir=$(mktemp -d)
python3 skills/qoder-cn-wiki/scripts/capture_docs.py --staging-dir "$staging_dir"
```

如脚本报告导航不一致、正文缺失或图片下载失败，检查错误并重试。保持现有快照可用，待临时目录生成有效的 `inventory.json` 后继续。

首次构建时，选择公开仓库之外的本地目标目录。以下命令先生成到临时目录，再用白泽安装。

```sh
wiki_build_dir=$(mktemp -d)
python3 skills/baize/scripts/build_wiki_skill.py \
  --staging-dir "$staging_dir" \
  --target-parent "$wiki_build_dir" \
  --name qoder-cn-wiki \
  --title "Qoder CN" \
  --source-url https://docs.qoder.cn \
  --language "简体中文（中国大陆版）" \
  --scope "全部 11 个简体中文产品栏目与侧边导航" \
  --input-url https://docs.qoder.cn/user-guide/what-is-qoder-cn \
  --input-url https://docs.qoder.cn/cli/overview \
  --input-url https://docs.qoder.cn/cli/sdk/overview \
  --input-url https://docs.qoder.cn/cloud-agents/define-agent \
  --input-url https://docs.qoder.cn/qoderwake/overview \
  --description "Qoder CN 国内版官方文档离线 Wiki，用于检索国内版 11 个栏目及 API 参考。国际版 Qoder 使用对应版本的文档。"

python3 skills/baize/scripts/install_skill.py "$wiki_build_dir/qoder-cn-wiki" --dry-run
python3 skills/baize/scripts/install_skill.py "$wiki_build_dir/qoder-cn-wiki"
```

安装位置由白泽报告。如果目标已有同名 Skill，确认要替换这一安装后，可在安装命令末尾添加 `--replace`。已有离线快照时走下方的刷新流程。构建、检索和刷新流程均在本机运行。

刷新已有离线快照时，重新抓取到新的临时目录，并用已安装离线 Skill 的 `scripts/sync_wiki_docs.py` 先运行 `--dry-run`；详情见离线 Skill 自带的 `references/UPDATE.md`。刷新完成后用 `scripts/search_docs.py` 搜索《定义 Agent》或其他代表性标题。同步预演报告 `UNCHANGED` 时可以保留当前内容。
