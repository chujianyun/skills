# Higress 文档索引

本文件由 `scripts/sync_wiki_docs.py` 生成。日常问答优先运行 `scripts/search_docs.py`，需要浏览主题结构时再读取本索引。

- 来源：<https://higress.ai/docs/latest>
- 文档数：99

## 顶层目录

- `开发者指南`：12 篇
- `概述`：5 篇
- `用户指南`：65 篇
- `运维指南`：17 篇

## 目录树

```text
docs/
├── 开发者指南
│   ├── 社区贡献
│   │   ├── 提交者指南
│   │   │   ├── 版本发布向导.md
│   │   │   ├── 给问题打标签.md
│   │   │   └── 网站向导.md
│   │   ├── 贡献者指南
│   │   │   ├── 如何汇报安全漏洞.md
│   │   │   ├── 新贡献者向导.md
│   │   │   └── 测试覆盖率向导.md
│   │   └── 参与贡献.md
│   ├── Higress自定义CRD开发指引.md
│   ├── 教程：如何在本地开发和调试 Higress 控制台.md
│   ├── 教程：如何在本地进行higress调试和端到端测试.md
│   ├── 源码阅读指引.md
│   └── 组件编译说明.md
├── 概述
│   ├── FAQ.md
│   ├── Higress 是什么.md
│   ├── llms.txt.md
│   ├── 术语表.md
│   └── 版本计划.md
├── 用户指南
│   ├── 参考手册
│   │   ├── HTTP 转 Dubbo 配置说明.md
│   │   ├── Mcp Bridge 配置说明.md
│   │   ├── Nginx Ingress Annotation 兼容说明.md
│   │   ├── Wasm 插件镜像规范.md
│   │   ├── 全局配置说明.md
│   │   ├── 运维参数配置说明.md
│   │   └── 通过Ingress Annotation实现高阶流量治理.md
│   ├── 大模型 API 供应
│   │   ├── AI 代理.md
│   │   ├── AI 内容安全.md
│   │   ├── AI 提示词.md
│   │   └── AI 缓存.md
│   ├── 插件使用文档
│   │   ├── AI
│   │   │   ├── 其他工具
│   │   │   │   ├── AI RAG.md
│   │   │   │   ├── AI 历史对话.md
│   │   │   │   ├── AI 意图识别.md
│   │   │   │   └── AI 请求响应转换.md
│   │   │   ├── 大模型 API 开发
│   │   │   │   ├── AI Agent.md
│   │   │   │   ├── AI JSON 格式化.md
│   │   │   │   ├── AI 提示词模版.md
│   │   │   │   └── AI 搜索增强.md
│   │   │   ├── 大模型 API 消费
│   │   │   │   ├── AI Token限流.md
│   │   │   │   ├── AI 数据脱敏.md
│   │   │   │   └── AI 配额管理.md
│   │   │   └── 大模型 API 观测
│   │   │       ├── AI可观测.md
│   │   │       └── IP 地理位置.md
│   │   ├── Wasm 插件开发
│   │   │   ├── Higress 插件 Go SDK 与处理流程.md
│   │   │   ├── HTTP 调用.md
│   │   │   ├── Redis 调用.md
│   │   │   ├── Wasm 插件介绍和开发自定义插件.md
│   │   │   ├── Wasm 插件原理.md
│   │   │   └── Wasm 生效原理.md
│   │   ├── 安全
│   │   │   ├── Bot 拦截.md
│   │   │   ├── IP 访问限制.md
│   │   │   ├── WAF.md
│   │   │   ├── 请求屏蔽.md
│   │   │   ├── 跨域资源共享.md
│   │   │   └── 防重放攻击.md
│   │   ├── 流量
│   │   │   ├── 基于 Key 的本地限流.md
│   │   │   ├── 基于 Key 集群限流.md
│   │   │   ├── 流量染色.md
│   │   │   └── 请求协议校验.md
│   │   ├── 认证
│   │   │   ├── APISIX HMAC 认证.md
│   │   │   ├── Basic 认证.md
│   │   │   ├── HMAC 认证.md
│   │   │   ├── JWT 认证.md
│   │   │   ├── Key 认证.md
│   │   │   ├── OAuth2 认证.md
│   │   │   ├── OIDC 认证.md
│   │   │   ├── OPA.md
│   │   │   └── 外部认证.md
│   │   ├── 转换
│   │   │   ├── DeGraphQL.md
│   │   │   ├── 前端灰度.md
│   │   │   ├── 浏览器缓存控制.md
│   │   │   ├── 自定义应答.md
│   │   │   └── 请求响应转换.md
│   │   ├── 插件使用引导.md
│   │   └── 自定义插件.md
│   ├── 最佳实践示例
│   │   ├── Higress + Skywalking + SpringBoot 链路追踪探索.md
│   │   ├── Higress 对接 Dubbo 服务.md
│   │   ├── 使用 GO 语言开发 WASM 插件.md
│   │   ├── 基于 Prometheus 实现入口流量观测.md
│   │   ├── 实现 SpringCloud 服务发现和路由.md
│   │   ├── 开启 WAF 防护的最佳实践.md
│   │   ├── 通过 OpenKruise Rollout 实现灰度发布.md
│   │   └── 配置 Ingress 转发给注册在 Nacos 的服务.md
│   └── 快速开始.md
└── 运维指南
    ├── 安装部署
    │   ├── hgctl 工具使用说明.md
    │   ├── 使用 Helm 进行云原生部署.md
    │   ├── 基于 Docker Compose 进行独立部署.md
    │   ├── 基于 Docker 容器进行独立部署.md
    │   └── 通过阿里云计算巢快速部署.md
    ├── 操作指南
    │   ├── Nacos 3 兼容（legacy adapter）.md
    │   ├── 使用 HTTP-HTTPS 协议加载 Wasm 插件.md
    │   ├── 修改 Gateway 监听端口.md
    │   ├── 修改内置插件的镜像地址.md
    │   ├── 启用 Console 内的 Swagger UI.md
    │   ├── 查看日志.md
    │   ├── 查看运行时配置.md
    │   ├── 配置 TCP 四层路由.md
    │   ├── 配置路由指向 gRPC 服务.md
    │   └── 配置路由指向 HTTPS 服务.md
    ├── 日志说明.md
    └── 版本升级.md
```

## 全部文档

| 路径 | 标题 | 摘要 / 关键词 | 来源 |
|---|---|---|---|
| `开发者指南/Higress自定义CRD开发指引.md` | Higress自定义CRD开发指引 | 介绍Higress中自定义CRD的整个研发流程；CRD, customresourcedefinition, higress | [原文](<https://higress.ai/docs/latest/dev/customresourcedefinition/>) |
| `开发者指南/教程：如何在本地开发和调试 Higress 控制台.md` | 教程：如何在本地开发和调试 Higress 控制台 | 仅提供外部教程链接；console, console-dev, higress | [原文](<https://higress.ai/docs/latest/dev/console-dev/>) |
| `开发者指南/教程：如何在本地进行higress调试和端到端测试.md` | 教程：如何在本地进行higress调试和端到端测试 | 仅提供外部教程链接；e2e-debug, higress | [原文](<https://higress.ai/docs/latest/dev/e2e-debug/>) |
| `开发者指南/源码阅读指引.md` | 源码阅读指引 | Higress 源码阅读指引；code, coding, higress | [原文](<https://higress.ai/docs/latest/dev/code/>) |
| `开发者指南/社区贡献/参与贡献.md` | 参与贡献 | 如果您有兴趣攻克Higress，欢迎您。首先，我们非常鼓励这种意愿。这是为您提供帮助的列表；Higress, guide_dev | [原文](<https://higress.ai/docs/latest/developers/guide_dev/>) |
| `开发者指南/社区贡献/提交者指南/版本发布向导.md` | 版本发布向导 | 上游仅标注 TBD，未提供发布步骤；Higress, release-guide_dev | [原文](<https://higress.ai/docs/latest/developers/committer-guide/release-guide_dev/>) |
| `开发者指南/社区贡献/提交者指南/给问题打标签.md` | 给问题打标签 | 如果您正在处理一个问题，请记得给这个问题标记一个或者多个您认为有意义的标签。有了标签，其他开发人员就会很轻松地识别出问题，以便对其进行分类并跟踪进度；Higress, label-an-issue-guide_dev | [原文](<https://higress.ai/docs/latest/developers/committer-guide/label-an-issue-guide_dev/>) |
| `开发者指南/社区贡献/提交者指南/网站向导.md` | 网站向导 | Higress 网站向导；Higress, website-guide_dev | [原文](<https://higress.ai/docs/latest/developers/committer-guide/website-guide_dev/>) |
| `开发者指南/社区贡献/贡献者指南/如何汇报安全漏洞.md` | 如何汇报安全漏洞 | Higress在消除其软件项目中的安全性问题方面采取严格的立场，对与其功能和特性有关的问题非常敏感并很快提出；Higress, reporting-security-issues_dev | [原文](<https://higress.ai/docs/latest/developers/contributor-guide/reporting-security-issues_dev/>) |
| `开发者指南/社区贡献/贡献者指南/新贡献者向导.md` | 新贡献者向导 | 这篇向导旨在给正在准备向 Higress 提交贡献的新手提供指导；Higress, new-contributor-guide_dev | [原文](<https://higress.ai/docs/latest/developers/contributor-guide/new-contributor-guide_dev/>) |
| `开发者指南/社区贡献/贡献者指南/测试覆盖率向导.md` | 测试覆盖率向导 | 测试覆盖率向导；Higress, test-coverage-guide_dev | [原文](<https://higress.ai/docs/latest/developers/contributor-guide/test-coverage-guide_dev/>) |
| `开发者指南/组件编译说明.md` | 组件编译说明 | Higress 组件编译说明；architecture, higress | [原文](<https://higress.ai/docs/latest/dev/architecture/>) |
| `概述/FAQ.md` | FAQ | Higress FAQ；Higress, faq | [原文](<https://higress.ai/docs/latest/overview/faq/>) |
| `概述/Higress 是什么.md` | Higress 是什么? | Higress 是 CNCF Sandbox 开源 AI 网关，基于 Istio 与 Envoy 构建，统一治理 LLM API、AI Agent、MCP Server 与云原生流量；Higress, what-is-higress | [原文](<https://higress.ai/docs/latest/overview/what-is-higress/>) |
| `概述/llms.txt.md` | llms.txt | llms.txt 是为大语言模型（LLM）优化网站内容访问的新标准，提供了一个机器可读的网站说明文件；AI, LLM, llms, llms.txt, 大语言模型, 网站索引 | [原文](<https://higress.ai/docs/latest/overview/llms/>) |
| `概述/术语表.md` | 术语表 | Higress Terminology；Higress, terminology | [原文](<https://higress.ai/docs/latest/overview/terminology/>) |
| `概述/版本计划.md` | 版本计划 | Higress 版本计划；Higress, roadmap | [原文](<https://higress.ai/docs/latest/overview/roadmap/>) |
| `用户指南/参考手册/HTTP 转 Dubbo 配置说明.md` | HTTP 转 Dubbo 配置说明 | HTTP 转 Dubbo Http2Rpc 相关配置；Dubbo, discovery, dubbo-http2rpc | [原文](<https://higress.ai/docs/latest/user/dubbo-http2rpc/>) |
| `用户指南/参考手册/Mcp Bridge 配置说明.md` | Mcp Bridge 配置说明 | Higress Mcp Bridge 配置说明；discovery, mcp-bridge | [原文](<https://higress.ai/docs/latest/user/mcp-bridge/>) |
| `用户指南/参考手册/Nginx Ingress Annotation 兼容说明.md` | Nginx Ingress Annotation 兼容说明 | Higress Ingress Annotation 配置说明；Ingress, annotation | [原文](<https://higress.ai/docs/latest/user/annotation/>) |
| `用户指南/参考手册/Wasm 插件镜像规范.md` | Wasm 插件镜像规范 | Wasm 插件镜像规范；image, oci, wasm, wasm-image-spec | [原文](<https://higress.ai/docs/latest/user/wasm-image-spec/>) |
| `用户指南/参考手册/全局配置说明.md` | 全局配置说明 | 全局配置说明；Ingress, configmap | [原文](<https://higress.ai/docs/latest/user/configmap/>) |
| `用户指南/参考手册/运维参数配置说明.md` | 运维参数配置说明 | Higress 参数配置；Higress, configurations | [原文](<https://higress.ai/docs/latest/user/configurations/>) |
| `用户指南/参考手册/通过Ingress Annotation实现高阶流量治理.md` | 通过Ingress Annotation实现高阶流量治理 | 在Higress上使用Ingress并借助Annotation实现高阶流量治理；Ingress Annotation, annotation-use-case | [原文](<https://higress.ai/docs/latest/user/annotation-use-case/>) |
| `用户指南/大模型 API 供应/AI 代理.md` | AI 代理 | AI 代理插件配置参考；AI代理, AI网关, ai-proxy | [原文](<https://higress.ai/docs/latest/user/plugins/ai/api-provider/ai-proxy/>) |
| `用户指南/大模型 API 供应/AI 内容安全.md` | AI 内容安全 | 阿里云内容安全检测；AI, ai-security-guard, higress, security | [原文](<https://higress.ai/docs/latest/user/plugins/ai/api-provider/ai-security-guard/>) |
| `用户指南/大模型 API 供应/AI 提示词.md` | AI 提示词 | AI 提示词插件配置参考；AI提示词, AI网关, ai-prompt-decorator | [原文](<https://higress.ai/docs/latest/user/plugins/ai/api-provider/ai-prompt-decorator/>) |
| `用户指南/大模型 API 供应/AI 缓存.md` | AI 缓存 | AI 缓存插件配置参考；ai cache, ai-cache, higress | [原文](<https://higress.ai/docs/latest/user/plugins/ai/api-provider/ai-cache/>) |
| `用户指南/快速开始.md` | 快速开始 | Higress 快速开始；Higress, quickstart | [原文](<https://higress.ai/docs/latest/user/quickstart/>) |
| `用户指南/插件使用文档/AI/其他工具/AI RAG.md` | AI RAG | AI RAG 插件配置参考；AI RAG, AI网关, ai-rag | [原文](<https://higress.ai/docs/latest/user/plugins/ai/others/ai-rag/>) |
| `用户指南/插件使用文档/AI/其他工具/AI 历史对话.md` | AI 历史对话 | AI 历史对话插件配置参考；AI历史对话, AI网关, ai-history | [原文](<https://higress.ai/docs/latest/user/plugins/ai/others/ai-history/>) |
| `用户指南/插件使用文档/AI/其他工具/AI 意图识别.md` | AI 意图识别 | AI 意图识别插件配置参考；AI意图识别, AI网关, ai-intent | [原文](<https://higress.ai/docs/latest/user/plugins/ai/others/ai-intent/>) |
| `用户指南/插件使用文档/AI/其他工具/AI 请求响应转换.md` | AI 请求响应转换 | AI 请求响应转换插件配置参考；AI transformer, ai-transformer, higress | [原文](<https://higress.ai/docs/latest/user/plugins/ai/others/ai-transformer/>) |
| `用户指南/插件使用文档/AI/大模型 API 开发/AI Agent.md` | AI Agent | AI Agent插件配置参考；AI Agent, AI网关, ai-agent | [原文](<https://higress.ai/docs/latest/user/plugins/ai/api-dev/ai-agent/>) |
| `用户指南/插件使用文档/AI/大模型 API 开发/AI JSON 格式化.md` | AI JSON 格式化 | AI JSON 格式化插件配置参考；AI JSON 格式化, AI网关, ai-json-resp | [原文](<https://higress.ai/docs/latest/user/plugins/ai/api-dev/ai-json-resp/>) |
| `用户指南/插件使用文档/AI/大模型 API 开发/AI 提示词模版.md` | AI 提示词模版 | AI 提示词模版配置参考；AI提示词模版, AI网关, ai-prompt-template | [原文](<https://higress.ai/docs/latest/user/plugins/ai/api-dev/ai-prompt-template/>) |
| `用户指南/插件使用文档/AI/大模型 API 开发/AI 搜索增强.md` | AI 搜索增强 | higress 支持通过集成搜索引擎（Google/Bing/Arxiv/Elasticsearch等）的实时结果，增强DeepSeek-R1等模型等回答准确性和时效性；ai search, ai-search, higress | [原文](<https://higress.ai/docs/latest/user/plugins/ai/api-dev/ai-search/>) |
| `用户指南/插件使用文档/AI/大模型 API 消费/AI Token限流.md` | AI Token限流 | AI Token限流插件配置参考；AI token限流, AI网关, ai-token-ratelimit | [原文](<https://higress.ai/docs/latest/user/plugins/ai/api-consumer/ai-token-ratelimit/>) |
| `用户指南/插件使用文档/AI/大模型 API 消费/AI 数据脱敏.md` | AI 数据脱敏 | AI 数据脱敏插件配置参考；ai data masking, ai-data-masking, higress | [原文](<https://higress.ai/docs/latest/user/plugins/ai/api-consumer/ai-data-masking/>) |
| `用户指南/插件使用文档/AI/大模型 API 消费/AI 配额管理.md` | AI 配额管理 | AI 配额管理插件配置参考；AI网关, AI配额, ai-quota | [原文](<https://higress.ai/docs/latest/user/plugins/ai/api-consumer/ai-quota/>) |
| `用户指南/插件使用文档/AI/大模型 API 观测/AI可观测.md` | AI可观测 | AI可观测配置参考；AI, ai-statistics, higress, observability | [原文](<https://higress.ai/docs/latest/user/plugins/ai/api-o11y/ai-statistics/>) |
| `用户指南/插件使用文档/AI/大模型 API 观测/IP 地理位置.md` | IP 地理位置 | IP 地理位置插件配置参考；geo ip, geo-ip, higress | [原文](<https://higress.ai/docs/latest/user/plugins/ai/api-o11y/geo-ip/>) |
| `用户指南/插件使用文档/Wasm 插件开发/HTTP 调用.md` | HTTP 调用 | 1 Envoy 集群（Cluster）名称和服务发现来源、1.1 FQDN、1.2 当前路由的服务；Higress, wasm17 | [原文](<https://higress.ai/docs/latest/user/plugins/wasm-dev/wasm17/>) |
| `用户指南/插件使用文档/Wasm 插件开发/Higress 插件 Go SDK 与处理流程.md` | Higress 插件 Go SDK 与处理流程 | 1 Higress 插件 Go SDK、2 Higress 插件 Go SDK 开发、2.1 启动入口和 VM 上下文（CommonVmCtx）；Higress, wasm16 | [原文](<https://higress.ai/docs/latest/user/plugins/wasm-dev/wasm16/>) |
| `用户指南/插件使用文档/Wasm 插件开发/Redis 调用.md` | Redis 调用 | 1 Redis 调用、2 令牌桶限流、3 本地开发环境搭建；Higress, wasm18 | [原文](<https://higress.ai/docs/latest/user/plugins/wasm-dev/wasm18/>) |
| `用户指南/插件使用文档/Wasm 插件开发/Wasm 插件介绍和开发自定义插件.md` | Wasm 插件介绍和开发自定义插件 | 1 测试环境准备、2 Wasm 插件配置、3 Higress WasmPlugin CRD；Higress, wasm14 | [原文](<https://higress.ai/docs/latest/user/plugins/wasm-dev/wasm14/>) |
| `用户指南/插件使用文档/Wasm 插件开发/Wasm 插件原理.md` | Wasm 插件原理 | 1 Wasm、TinyGo、Proxy-Wasm Go SDK、1.1 Wasm、1.1.1 什么是 Wasm ？；Higress, wasm15 | [原文](<https://higress.ai/docs/latest/user/plugins/wasm-dev/wasm15/>) |
| `用户指南/插件使用文档/Wasm 插件开发/Wasm 生效原理.md` | Wasm 生效原理 | 1 测试插件链结构、2 全局/路由/域名/服务级生效原理、3 Wasm插件的 phase 和 priority；Higress, wasm19 | [原文](<https://higress.ai/docs/latest/user/plugins/wasm-dev/wasm19/>) |
| `用户指南/插件使用文档/安全/Bot 拦截.md` | Bot 拦截 | Bot 拦截插件配置参考；bot detect, bot-detect, higress | [原文](<https://higress.ai/docs/latest/user/plugins/security/bot-detect/>) |
| `用户指南/插件使用文档/安全/IP 访问限制.md` | IP 访问限制 | IP 访问限制插件配置参考；higress, ip restriction, ip-restriction | [原文](<https://higress.ai/docs/latest/user/plugins/security/ip-restriction/>) |
| `用户指南/插件使用文档/安全/WAF.md` | WAF | WAF 插件配置参考；higress, waf | [原文](<https://higress.ai/docs/latest/user/plugins/security/waf/>) |
| `用户指南/插件使用文档/安全/请求屏蔽.md` | 请求屏蔽 | 请求屏蔽插件配置参考；higress, request block, request-block | [原文](<https://higress.ai/docs/latest/user/plugins/security/request-block/>) |
| `用户指南/插件使用文档/安全/跨域资源共享.md` | 跨域资源共享 | 跨域资源共享插件配置参考；cors, higress | [原文](<https://higress.ai/docs/latest/user/plugins/security/cors/>) |
| `用户指南/插件使用文档/安全/防重放攻击.md` | 防重放攻击 | 防重放攻击插件配置参考；higress, replay-protection | [原文](<https://higress.ai/docs/latest/user/plugins/security/replay-protection/>) |
| `用户指南/插件使用文档/插件使用引导.md` | 插件使用引导 | Higress Wasm 插件使用引导；higress, intro, wasm | [原文](<https://higress.ai/docs/latest/user/plugins/intro/>) |
| `用户指南/插件使用文档/流量/基于 Key 的本地限流.md` | 基于 Key 的本地限流 | Key 本地限流插件配置参考；higress, key rate limit, key-rate-limit | [原文](<https://higress.ai/docs/latest/user/plugins/traffic/key-rate-limit/>) |
| `用户指南/插件使用文档/流量/基于 Key 集群限流.md` | 基于 Key 集群限流 | 基于 Key 集群限流插件配置参考；cluster-key-rate-limit, higress, rate-limit | [原文](<https://higress.ai/docs/latest/user/plugins/traffic/cluster-key-rate-limit/>) |
| `用户指南/插件使用文档/流量/流量染色.md` | 流量染色 | 流量染色插件配置参考；higress, traffic tag, traffic-tag | [原文](<https://higress.ai/docs/latest/user/plugins/traffic/traffic-tag/>) |
| `用户指南/插件使用文档/流量/请求协议校验.md` | 请求协议校验 | 请求协议校验插件配置参考；higress, request validation, request-validation | [原文](<https://higress.ai/docs/latest/user/plugins/traffic/request-validation/>) |
| `用户指南/插件使用文档/自定义插件.md` | 自定义插件 | 自定义插件配置参考；custom, higress, plugin | [原文](<https://higress.ai/docs/latest/user/plugins/custom/>) |
| `用户指南/插件使用文档/认证/APISIX HMAC 认证.md` | APISIX HMAC 认证 | APISIX HMAC 认证插件配置参考；apisix, higress, hmac auth, hmac-auth-apisix | [原文](<https://higress.ai/docs/latest/user/plugins/authentication/hmac-auth-apisix/>) |
| `用户指南/插件使用文档/认证/Basic 认证.md` | Basic 认证 | Basic 认证插件配置参考；basic auth, basic-auth, higress | [原文](<https://higress.ai/docs/latest/user/plugins/authentication/basic-auth/>) |
| `用户指南/插件使用文档/认证/HMAC 认证.md` | HMAC 认证 | HMAC 认证插件配置参考；higress, hmac auth, hmac-auth | [原文](<https://higress.ai/docs/latest/user/plugins/authentication/hmac-auth/>) |
| `用户指南/插件使用文档/认证/JWT 认证.md` | JWT 认证 | JWT 认证插件配置参考；higress, jwt auth, jwt-auth | [原文](<https://higress.ai/docs/latest/user/plugins/authentication/jwt-auth/>) |
| `用户指南/插件使用文档/认证/Key 认证.md` | Key 认证 | Key 认证插件配置参考；higress, key auth, key-auth | [原文](<https://higress.ai/docs/latest/user/plugins/authentication/key-auth/>) |
| `用户指南/插件使用文档/认证/OAuth2 认证.md` | OAuth2 认证 | OAuth2 认证插件配置参考；higress, oauth, oauth2 | [原文](<https://higress.ai/docs/latest/user/plugins/authentication/oauth/>) |
| `用户指南/插件使用文档/认证/OIDC 认证.md` | OIDC 认证 | OIDC 认证插件配置参考；higress, oidc | [原文](<https://higress.ai/docs/latest/user/plugins/authentication/oidc/>) |
| `用户指南/插件使用文档/认证/OPA.md` | OPA | OPA 策略控制插件配置参考；higress, opa | [原文](<https://higress.ai/docs/latest/user/plugins/authentication/opa/>) |
| `用户指南/插件使用文档/认证/外部认证.md` | 外部认证 | Ext 认证插件实现了调用外部授权服务进行认证鉴权的功能；auth, ext-auth, higress | [原文](<https://higress.ai/docs/latest/user/plugins/authentication/ext-auth/>) |
| `用户指南/插件使用文档/转换/DeGraphQL.md` | DeGraphQL | DeGraphQL 插件配置参考；DeGraphQL, de-graphql, higress | [原文](<https://higress.ai/docs/latest/user/plugins/transformation/de-graphql/>) |
| `用户指南/插件使用文档/转换/前端灰度.md` | 前端灰度 | 前端灰度插件配置参考；frontend gray, frontend-gray, higress | [原文](<https://higress.ai/docs/latest/user/plugins/transformation/frontend-gray/>) |
| `用户指南/插件使用文档/转换/浏览器缓存控制.md` | 浏览器缓存控制 | 浏览器缓存控制插件配置参考；cache-control, higress, 浏览器缓存控制 | [原文](<https://higress.ai/docs/latest/user/plugins/transformation/cache-control/>) |
| `用户指南/插件使用文档/转换/自定义应答.md` | 自定义应答 | 自定义应答插件配置参考；custom-response, customn response, higress | [原文](<https://higress.ai/docs/latest/user/plugins/transformation/custom-response/>) |
| `用户指南/插件使用文档/转换/请求响应转换.md` | 请求响应转换 | 请求响应转换插件配置参考；higress, transformer | [原文](<https://higress.ai/docs/latest/user/plugins/transformation/transformer/>) |
| `用户指南/最佳实践示例/Higress + Skywalking + SpringBoot 链路追踪探索.md` | Higress + Skywalking + SpringBoot 链路追踪探索 | 分布式链路追踪介绍、Skywalking介绍、Higress链路追踪能力；skywalking-springboot | [原文](<https://higress.ai/docs/latest/user/skywalking-springboot/>) |
| `用户指南/最佳实践示例/Higress 对接 Dubbo 服务.md` | Higress 对接 Dubbo 服务 | 实现 Dubbo 服务发现和路由；Dubbo, discovery, dubbo | [原文](<https://higress.ai/docs/latest/user/dubbo/>) |
| `用户指南/最佳实践示例/使用 GO 语言开发 WASM 插件.md` | 使用 GO 语言开发 WASM 插件 | 使用 GO 语言开发 WASM 插件；wasm, wasm-go | [原文](<https://higress.ai/docs/latest/user/wasm-go/>) |
| `用户指南/最佳实践示例/基于 Prometheus 实现入口流量观测.md` | 基于 Prometheus 实现入口流量观测 | 基于 Prometheus 实现入口流量观测；Higress, Prometheus, prometheus | [原文](<https://higress.ai/docs/latest/user/prometheus/>) |
| `用户指南/最佳实践示例/实现 SpringCloud 服务发现和路由.md` | 实现 SpringCloud 服务发现和路由 | 实现 SpringCloud 服务发现和路由；SpringCloud, discovery, spring-cloud | [原文](<https://higress.ai/docs/latest/user/spring-cloud/>) |
| `用户指南/最佳实践示例/开启 WAF 防护的最佳实践.md` | 开启 WAF 防护的最佳实践 | 相关知识介绍、ModSecurity、安全规则语言；waf | [原文](<https://higress.ai/docs/latest/user/waf/>) |
| `用户指南/最佳实践示例/通过 OpenKruise Rollout 实现灰度发布.md` | 通过 OpenKruise Rollout 实现灰度发布 | 通过 OpenKruise Rollout 实现灰度发布；gray, kruise-rollout, rollout | [原文](<https://higress.ai/docs/latest/user/kruise-rollout/>) |
| `用户指南/最佳实践示例/配置 Ingress 转发给注册在 Nacos 的服务.md` | 配置 Ingress 转发给注册在 Nacos 的服务 | 配置 Ingress 转发给注册在 Nacos 的服务；higress nacos, ingress, nacos-route | [原文](<https://higress.ai/docs/latest/user/nacos-route/>) |
| `运维指南/安装部署/hgctl 工具使用说明.md` | hgctl 工具使用说明 | hgctl 工具使用说明；Ingress, hgctl | [原文](<https://higress.ai/docs/latest/ops/hgctl/>) |
| `运维指南/安装部署/使用 Helm 进行云原生部署.md` | 使用 Helm 进行云原生部署 | Higress Helm部署；deploy, deploy-by-helm, helm, k8s, kubernetes, ops | [原文](<https://higress.ai/docs/latest/ops/deploy-by-helm/>) |
| `运维指南/安装部署/基于 Docker Compose 进行独立部署.md` | 基于 Docker Compose 进行独立部署 | 如何使用 Docker Compose 实现 Higress 的独立部署；deploy, deploy-by-docker-compose, docker, docker compose, ops | [原文](<https://higress.ai/docs/latest/ops/deploy-by-docker-compose/>) |
| `运维指南/安装部署/基于 Docker 容器进行独立部署.md` | 基于 Docker 容器进行独立部署 | 如何使用 Docker All-in-One 容器实现 Higress 的独立部署；all-in-one, deploy, deploy-by-docker, docker, ops | [原文](<https://higress.ai/docs/latest/ops/deploy-by-docker/>) |
| `运维指南/安装部署/通过阿里云计算巢快速部署.md` | 通过阿里云计算巢快速部署 | 如何使用阿里云计算巢实现Higress的快速部署；deploy, deploy-by-aliyun-computenest, docker, docker compose, ops, 计算巢, 阿里云 | [原文](<https://higress.ai/docs/latest/ops/deploy-by-aliyun-computenest/>) |
| `运维指南/操作指南/Nacos 3 兼容（legacy adapter）.md` | Nacos 3 兼容（legacy adapter） | 使用 Nacos 官方 nacos-api-legacy-adapter 恢复 v1/v2 HTTP API，解决 Higress MCP 动态发现请求 /nacos/v1/cs/configs 返回 404 的问题；adapter, legacy, mcp, nacos, nacos-3-legacy-adapter, ops, troubleshooting | [原文](<https://higress.ai/docs/latest/ops/how-tos/nacos-3-legacy-adapter/>) |
| `运维指南/操作指南/使用 HTTP-HTTPS 协议加载 Wasm 插件.md` | 使用 HTTP/HTTPS 协议加载 Wasm 插件 | 介绍如何为使用 HTTP/HTTPS 协议加载 Wasm 插件；config, http, https, load-wasm-with-http, ops, plugin, wasm | [原文](<https://higress.ai/docs/latest/ops/how-tos/load-wasm-with-http/>) |
| `运维指南/操作指南/修改 Gateway 监听端口.md` | 修改 Gateway 监听端口 | 介绍如何让 Gateway 监听非 80、443 端口；config, gateway-ports, ops, route, tcp | [原文](<https://higress.ai/docs/latest/ops/how-tos/gateway-ports/>) |
| `运维指南/操作指南/修改内置插件的镜像地址.md` | 修改内置插件的镜像地址 | 介绍如何修改 Higress Console 中内置插件的镜像地址；builtin-plugin-url, config, ops, plugin, repository, url | [原文](<https://higress.ai/docs/latest/ops/how-tos/builtin-plugin-url/>) |
| `运维指南/操作指南/启用 Console 内的 Swagger UI.md` | 启用 Console 内的 Swagger UI | 介绍如何启用 Higress Console 内的 Swagger UI；console, enable-swagger, ops, swagger | [原文](<https://higress.ai/docs/latest/ops/how-tos/enable-swagger/>) |
| `运维指南/操作指南/查看日志.md` | 查看日志 | 介绍如何查看 Higress 的运行日志；log, logging, ops, view-logs | [原文](<https://higress.ai/docs/latest/ops/how-tos/view-logs/>) |
| `运维指南/操作指南/查看运行时配置.md` | 查看运行时配置 | 介绍如何查看 Higress 的运行时配置；config, ops, runtime, view-configs | [原文](<https://higress.ai/docs/latest/ops/how-tos/view-configs/>) |
| `运维指南/操作指南/配置 TCP 四层路由.md` | 配置 TCP 四层路由 | 介绍如何配置 TCP 四层路由；config, ops, route, tcp, tcp-route | [原文](<https://higress.ai/docs/latest/ops/how-tos/tcp-route/>) |
| `运维指南/操作指南/配置路由指向 HTTPS 服务.md` | 配置路由指向 HTTPS 服务 | 介绍如何为使用 HTTPS 协议的后端服务配置路由；config, https, https-upstream, ops, route, upstream | [原文](<https://higress.ai/docs/latest/ops/how-tos/https-upstream/>) |
| `运维指南/操作指南/配置路由指向 gRPC 服务.md` | 配置路由指向 gRPC 服务 | 介绍如何为使用 gRPC 协议的后端服务配置路由；config, grpc, grpc-upstream, ops, route, upstream | [原文](<https://higress.ai/docs/latest/ops/how-tos/grpc-upstream/>) |
| `运维指南/日志说明.md` | 日志说明 | Higress 日志说明；higress, log | [原文](<https://higress.ai/docs/latest/ops/log/>) |
| `运维指南/版本升级.md` | 版本升级 | Higress 版本升级；Upgrade, upgrade | [原文](<https://higress.ai/docs/latest/ops/upgrade/>) |
