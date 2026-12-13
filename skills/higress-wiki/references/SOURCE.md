# Higress 中文文档来源

[原始入口](INPUT-URLS.md)对应[官网概述页](https://higress.ai/docs/latest/overview/what-is-higress/)。规范范围是 `https://higress.ai/docs/latest/` 下的简体中文页面。以 [清单](wiki-manifest.json) 中各页的来源、哈希和变更时间为准。

## 收录规则

- 对照官网侧栏、[llms.txt](https://higress.ai/llms.txt) 和[站点地图](https://higress.ai/sitemap-0.xml)，按规范 URL 去重。首次收录 91 个导航页及 8 个补充页。7 篇社区文档归入开发者指南的社区贡献目录，SkyWalking 案例归入用户指南的最佳实践示例。
- 保留此路径下的 AI 插件文档。独立的 AI 网关、HiMarket、其他语言或版本和博客不在范围内。控制台开发与端到端调试页仅提供教程链接，版本发布向导原文仅为 TBD。
- 从官网页面的 Markdown 副本提取正文，保留正文、表格和示例，统一标题与相对路径，修复旧版插件链接，替换示例密钥与令牌。占位符不能直接用于认证。

## 署名及许可

Higress 官网项目及贡献者提供原始材料。[网站源码](https://github.com/higress-group/higress-group.github.io)采用 [Apache License 2.0](LICENSE-Higress.txt)。上游材料沿用原许可，保留原作者署名。离线转换不代表官方背书。

公开版本收录本站配图。外站配图的单独再分发许可未核实，公开版本保留原网址。仅供本地使用的副本可包含离线外链图，以清单中的 `assets` 为准，请勿将本地扩展副本直接发布。计算巢部署徽标以文字链接保留。
