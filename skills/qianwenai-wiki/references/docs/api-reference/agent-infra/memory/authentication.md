> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 鉴权

> API Key 获取与使用方式

记忆库 API 采用 **API Key** 鉴权。请求通过 `Authorization` Header 携带 API Key。

## 获取凭证

<Steps>
  <Step title="进入控制台">
    打开[记忆库控制台](https://platform.qianwenai.com/agent-infra/memory/list)，使用千问AI平台账号登录。
  </Step>

  <Step title="获取 API Key">
    在 [API Key 页面](https://platform.qianwenai.com/home/api-keys)创建 `DASHSCOPE_API_KEY`，以 `sk-` 开头。详见[获取 API Key](/api-reference/preparation/api-key)。

    <Warning>
      API Key 具有账号级权限，请妥善保管，不要在公开渠道分享或提交到代码仓库。
    </Warning>
  </Step>
</Steps>

## 使用方式

将 API Key 配置到环境变量：

```bash
export DASHSCOPE_API_KEY="REDACTED"
```

每个请求携带 `Authorization` Header：

```bash
curl https://maas.qianwenaiapi.com/api/v2/apps/memory/add \
  -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
  -H "Content-Type: application/json"
```

## 安全建议

- **不入代码仓库**：使用环境变量存储 API Key
- **按应用拆分**：每个应用使用独立的 API Key，便于追踪和撤销
- **定期轮转**：定期更换 API Key，降低泄露风险

<Tip>
  准备好凭证后，查看 [AddMemory 接口](/api-reference/agent-infra/memory/fragments/add-memory)开始调用。
</Tip>
