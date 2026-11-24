---
name: ant-design-wiki
description: "Ant Design (antd) 官方英文文档离线 Wiki，覆盖 React 开发指南、全部 75 篇组件文档与代码示例、75 篇 Semantic DOM 样式规范、42 篇设计规范、Design Language (DESIGN.md)、Resources 与 Changelog。用于查询 antd 组件用法、API、主题定制、Token、SSR、Next.js/Vite 集成、v6 迁移、国际化、语义化 DOM 样式与设计规范，以及增量更新本 Wiki；不用于 Ant Design Mobile、Ant Design Pro 或其他 UI 组件库。"
---

# Ant Design Wiki

使用随 Skill 打包的 Wiki 文档回答问题。离线文档是第一依据；只有本地材料不足、用户要求核对最新版或问题超出快照范围时，才补查规范来源。

## 资源

- [文档索引](references/INDEX.md)：浏览完整主题结构或搜索词不确定时读取。
- [用户来源链接](references/INPUT-URLS.md)：刷新前读取用户最初提供的入口、语言、版本和子目录。
- [来源与范围](references/SOURCE.md)：回答版本、许可证、完整性或时效性问题时读取。
- [更新协议](references/UPDATE.md)：用户要求刷新、同步或自动更新本 Wiki Skill 时读取。
- [上游 MIT 许可](references/LICENSE-UPSTREAM.txt)：上游版权及许可原文。
- `references/discovery.json`：`llms.txt` 与 `sitemap.xml` 逐页交叉盘点结果。
- `references/docs/`：保持 Wiki 导航层级的 Markdown 正文；只读取与问题直接相关的文件。
- `references/wiki-manifest.json`：页面来源、路径和逐文档 SHA-256 清单。
- `scripts/search_docs.py`：零第三方依赖的本地全文检索。
- `scripts/capture_docs.py`：重新盘点并抓取官方英文文档到临时目录。

## 主题定位

正文保留官方英文原文；中文问题先转换成英文组件名或术语再搜索。例如“主题定制/暗黑模式”搜索 `customize theme dark token`，“表单校验”搜索 `Form validate rules`，“语义化样式”搜索 `semantic classNames styles`。

| 问题 | 目录 / 搜索词 |
| --- | --- |
| 介绍、安装、Vite / Next.js / Umi / Rsbuild / Farm / Refine 集成 | `Development/`、`Development/Basic Usage/`；`getting started next vite` |
| 主题定制、Design Token、CSS 兼容、SSR、国际化、自定义日期库、公共属性 | `Development/Advanced/`；`customize theme ssr i18n common props` |
| v6 迁移升级、版本变更记录 | `Development/Migration/`、`Changelog.md`；`migration v6 breaking` |
| AI / Agent / MCP / CLI / LLMs.txt / DESIGN.md | `Development/AI/`、`Design Language.md`；`for agents mcp cli` |
| 通用、布局、导航、数据录入、数据展示、反馈与其他 React 组件 | `Components/`（按 General / Layout / Navigation / Data Entry / Data Display / Feedback / Other 分组） |
| 组件语义化 DOM 结构与 `classNames` / `styles` 钩子 | `Semantic DOM/`；`<ComponentName> semantic` |
| 设计价值观、全局样式（色彩/布局/字体/图标/动效）与设计模式 | `Design/`；`colors layout typography motion` |
| 设计与开发资源、FAQ、贡献指南 | `Resources.md`、`Development/Other/`；`faq resources` |

## 依赖

检索、抓取和同步脚本仅依赖 Python 3.10+ 标准库（抓取优先调用系统 `curl`，缺失时自动回退到 `urllib`）。运行前用 `python3 --version` 检查；版本不足时停止并提示安装兼容 Python，不自行安装。抓取需要访问 `https://ant.design` 公共 HTTPS 端点；网络或页面失败时保留旧快照并报告缺口，不写入不完整更新。

## 回答工作流

1. 从当前 `SKILL.md` 所在目录确定 Skill 根目录，不假设用户工作目录。
2. 把问题提炼为 2–5 个关键词，保留产品名、类名、命令、包名和错误码。
3. 运行：

   ```bash
   python3 <skill-root>/scripts/search_docs.py "<keywords>"
   ```

   搜索过宽时加 `--prefix <directory>`；没有结果时换同义词或旧/新术语重试一次。
4. 读取排名最高且互相补充的 1–3 篇文档。需要理解主题全貌时再读索引，不一次加载全部语料。
5. 根据已读资料给出直接结论、必要步骤和前置条件。版本、包名、导入路径、配置键和命令不能凭记忆补全。
6. 文档不足或用户要求最新版时，只补查 `references/SOURCE.md` 指定的规范来源，并明确标为在线补充。

## 更新入口

用户要求更新本 Wiki Skill 时，完整阅读 [更新协议](references/UPDATE.md)。必须重新抓取完整范围到临时目录并先 dry-run；内容与元数据都没变化时保持正文、索引和清单原样。未经授权不得归档上游删页、创建后台任务、提交、推送或公开发布。

## 常见陷阱

- 离线快照不天然代表最新版本；版本敏感问题先看来源边界。
- 搜索无结果不等于功能不存在。更换产品术语、类名、命令或目录前缀后再判断。
- 同一主题可能分散在概览、教程、参考和排障文档；必要时交叉读取。
- 示例中的凭据只能当占位符，不读取、输出或写入用户真实密钥。
- 清单中的来源 URL 只用于溯源，不能据此绕过登录或访问控制。

## 输出契约

回答至少包含：直接结论或可执行做法，以及 `参考文档` 列表（实际读取的 `references/docs/...` 相对路径）。快照可能过期、资料冲突或使用在线补充时再添加版本说明。证据不足时明确列出已搜索关键词和语料缺口，不编造答案。
