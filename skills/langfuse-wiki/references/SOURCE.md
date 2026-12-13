# 来源与范围

- Wiki：Langfuse
- 规范来源：<https://langfuse.com/docs>
- 语言 / 版本：英文，Langfuse 在线产品文档，含 Python 和 JS/TS SDK 升级指南
- 抓取范围：langfuse.com/docs 的公开产品文档。独立的 Integrations、Self Hosting、Academy、Guides、FAQ、更新日志和 SDK/API 参考站不在离线范围内。
- 当前快照：完整；精确覆盖数与最近一次有变化的同步时间见 `wiki-manifest.json`
- 上游许可：上游文档与配图遵循 MIT 许可，Copyright (c) 2022-2025 Langfuse GmbH。见 [许可原文](LICENSE.langfuse.txt)。

## 快照核对

2026-12-13 核对 [官方文档索引](https://langfuse.com/llms-docs.txt)、[站点地图](https://langfuse.com/sitemap-0.xml)、页面导航和 [官方源码树](https://github.com/langfuse/langfuse-docs/tree/a9a8e7bfc851a85757a4623b83b098feea5e810b/content/docs)。前两者各列出相同的 135 篇正文。导航中的旧实验入口合并到 Experiments via UI，`/docs/v4` 已跳转到范围外的更新日志。首次快照收录 135 篇，失败 0 篇。

正文采用官网 Markdown 导出，移除了每页重复的 Agent Instructions 和订阅提示。网页补充了 Roadmap 的更新列表和 Example Project 的公开数据提示。组织与项目权限表取自同一源码树的 RBAC 页面。107 张静态图片逐项匹配上游 Git 对象，保留原文件。视频保留说明与在线链接，交互式演示需联网。示例中的项目密钥改用环境变量，修正了部分失效的章节锚点。

上游材料保留原有 MIT 许可。官方在线内容会变化，以上源码版本供核对，不能代表全部在线页面的构建版本。版本敏感问题以对应版本文档为准。
