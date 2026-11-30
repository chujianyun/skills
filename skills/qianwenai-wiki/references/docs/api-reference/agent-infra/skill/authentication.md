> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Skill API 认证

> Skill API 使用千问AI平台 API Key 鉴权，所有接口使用统一服务地址。

Skill API 使用千问AI平台 API Key 鉴权。每个请求通过 HTTP Header 携带 API Key。

## 获取 API Key

1. 登录[千问AI平台控制台](https://platform.qianwenai.com/home)。
2. 前往 [API Key 页面](https://platform.qianwenai.com/home/api-keys)，创建并复制 API Key。

<Warning>
  API Key 具有业务空间级权限。请妥善保管，不要写入代码仓库或公开渠道。
</Warning>

## 配置 Endpoint

```text
https://maas.qianwenaiapi.com/api/v1/skills
```

请求里不需要传业务空间 ID：API Key 归属哪个[业务空间](/developer-guides/administration/workspace)，就能管理该空间下的 Skill 资源。换业务空间的办法是换用该业务空间下的 API Key。

## 发起请求

将 API Key 配置到环境变量：

```bash
export DASHSCOPE_API_KEY="sk-REDACTED"
```

每个请求携带 `Authorization` Header：

```bash
curl "https://maas.qianwenaiapi.com/api/v1/skills?pageNo=1&pageSize=10" \
  -H "Authorization: Bearer $DASHSCOPE_API_KEY"
```

## 权限说明

- API Key 归属于一个业务空间，可管理该业务空间下的 Skill。
- 不同业务空间的 API Key 互相隔离，无法访问其他业务空间的自定义 Skill。
- API Key 的权限范围由控制台配置决定。

<Note>
  API Key 缺失或无效时，接口返回 `401` `WORKSPACE_ID_ILLEGAL`。错误处理见 [Skill API 错误码](/api-reference/agent-infra/skill/errors)。
</Note>
