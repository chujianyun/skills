# OAuth 式 API Key 授权

用户登录 TokenDance 并确认授权后，你的应用就能获得该用户的 API Key。模型调用费用从用户的账户余额中扣除。用户可以随时在[API 密钥](https://tokendance.space/keys)页面禁用或删除这把密钥。

## PKCE 接入指南

### 第一步：将用户带到 TokenDance {#authorize}

为本次授权生成一个随机的 `code_verifier`，用它计算 `code_challenge`，然后引导用户访问以下授权链接。`callback_url` 是应用接收授权结果的地址。

```text title="授权地址"
https://tokendance.space/auth?callback_url=<CALLBACK_URL>&code_challenge=<CODE_CHALLENGE>&code_challenge_method=S256
```

推荐使用 [S256 PKCE](https://oauth.net/2/pkce/)。这样，即使授权码泄露，也只有持有原始 `code_verifier` 的应用能换取密钥。

#### 生成 S256 code challenge {#pkce}

每次授权都要生成新的 `code_verifier`。下面的示例将它暂存在当前标签页的 `sessionStorage` 中，供第二步换取密钥时使用。请勿将它放入 URL。

```javascript title="生成 code challenge"
function base64url(bytes) {
  return btoa(String.fromCharCode(...bytes))
    .replace(/\+/g, '-')
    .replace(/\//g, '_')
    .replace(/=+$/, '')
}

const verifier = base64url(crypto.getRandomValues(new Uint8Array(32)))
const digest = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(verifier))
const challenge = base64url(new Uint8Array(digest))
sessionStorage.setItem('code_verifier', verifier)
console.log(challenge)
```

#### 本地应用

线上应用的回调地址须使用 HTTPS。本地应用也可以使用 HTTP 回环地址，端口不限，例如 `http://127.0.0.1:51423/callback`。

#### Headless 应用（SSH、远程开发机、容器） {#headless}

如果应用无法接收回调，请省略 `callback_url`。这种模式必须使用 S256 PKCE。

```text title="无回调的授权地址"
https://tokendance.space/auth?code_challenge=<CODE_CHALLENGE>&code_challenge_method=S256
```

用户在浏览器中确认授权后，将页面显示的授权码粘贴回应用，再按第二步换取密钥。

#### 可选参数

授权链接支持以下可选参数。用户可以在授权页修改预填的密钥名称、有效期和消费限额。

| 参数 | 说明 |
|---|---|
| `key_name` | 授权页显示的应用名称，也是新密钥的默认名称。 |
| `expiration` | 从用户确认授权时起算的有效期。可选 `1-hour`、`1-day`、`7-days`、`30-days`、`90-days`、`180-days`、`1-year` 或 `never`（默认长期有效）。 |
| `limit` | 消费限额，单位为元，范围为 0.01 至 999,999.99，最多两位小数。留空表示不限额。 |
| `quota_period` | 限额周期。可选 `total`（总额，默认）、`day`（每天）、`week`（每周）或 `month`（每月）。 |
| `app_url` | 用于[应用归因](../%E5%BA%94%E7%94%A8%E4%B8%8E%E5%BC%80%E6%94%BE%E8%83%BD%E5%8A%9B/%E5%BA%94%E7%94%A8%E5%BD%92%E5%9B%A0.md#dimensions)的固定网址，后续使用该密钥的请求会继承这个地址。 |

例如，`limit=20&quota_period=week` 表示每周限额 20 元。额度在每周一零点（北京时间）重置。

### 第二步：用授权码交换 API Key {#exchange}

用户确认授权后，TokenDance 会在 `callback_url` 的查询参数中加入授权码 `code`，并将用户重定向到该地址。如果用户拒绝授权，回调会带上 `error=access_denied`。

授权码的有效期为 10 分钟。在回调页读取授权码，将它与第一步保存的 `code_verifier` 一起提交给交换接口。

```javascript title="交换 API Key"
const params = new URLSearchParams(window.location.search)
if (params.get('error') === 'access_denied') {
  sessionStorage.removeItem('code_verifier')
  throw new Error('用户已拒绝授权')
}
const code = params.get('code')
const verifier = sessionStorage.getItem('code_verifier')
if (!code || !verifier) throw new Error('缺少授权码或 code_verifier，请重新授权')

const response = await fetch('https://tokendance.space/portal/api/v1/auth/keys', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ code, code_verifier: verifier, code_challenge_method: 'S256' }),
})
if (!response.ok) throw new Error(`换取 API Key 失败（HTTP ${response.status}）`)
const { key } = await response.json()
sessionStorage.removeItem('code_verifier')
```

无回调应用使用用户粘贴的授权码，请求格式相同。有回调的应用如果省略了 PKCE，交换时只需提交 `{"code":"授权码"}`。

```json title="成功响应"
{"key":"新创建的 TokenDance API Key"}
```

授权码只能成功交换一次。如果丢失了成功响应，请重新授权并删除旧密钥。

### 第三步：使用 API Key {#use-key}

用第二步获得的 API Key [调用 TokenDance 模型](../%E5%BF%AB%E9%80%9F%E5%85%A5%E9%97%A8/%E5%BF%AB%E9%80%9F%E5%BC%80%E5%A7%8B.md#make-request)。持有这把密钥的人可以使用用户的账户余额。
请在服务端加密保存密钥，或在桌面和移动应用中使用系统密钥链。

同源脚本可以读取 `localStorage`、`sessionStorage`、IndexedDB 和未设置 `HttpOnly` 的 Cookie。请勿在这些位置保存密钥，也不要将密钥写入 URL 或日志。

:::group

```typescript title="TypeScript SDK"
import OpenAI from 'openai'

const client = new OpenAI({
  apiKey: process.env.TOKENDANCE_API_KEY,
  baseURL: 'https://tokendance.space/gateway/v1',
})

const response = await client.responses.create({
  model: 'deepseek-flash-latest',
  input: '你好！',
})
console.log(response.output_text)
```

```typescript title="TypeScript (fetch)"
const response = await fetch('https://tokendance.space/gateway/v1/responses', {
  method: 'POST',
  headers: {
    Authorization: `Bearer ${process.env.TOKENDANCE_API_KEY}`,
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({ model: 'deepseek-flash-latest', input: '你好！' }),
})
if (!response.ok) throw new Error(`请求失败（HTTP ${response.status}）`)

const { output } = await response.json()
for (const item of output) {
  if (item.type !== 'message') continue
  for (const part of item.content) {
    if (part.type === 'output_text') console.log(part.text)
  }
}
```

```python title="Python"
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["TOKENDANCE_API_KEY"],
    base_url="https://tokendance.space/gateway/v1",
)
response = client.responses.create(model="deepseek-flash-latest", input="你好！")
print(response.output_text)
```

```go title="Go"
package main

import (
	"context"
	"fmt"
	"log"
	"os"

	"github.com/openai/openai-go/v3"
	"github.com/openai/openai-go/v3/option"
	"github.com/openai/openai-go/v3/responses"
)

func main() {
	client := openai.NewClient(
		option.WithAPIKey(os.Getenv("TOKENDANCE_API_KEY")),
		option.WithBaseURL("https://tokendance.space/gateway/v1"),
	)
	response, err := client.Responses.New(context.Background(), responses.ResponseNewParams{
		Model: "deepseek-flash-latest",
		Input: responses.ResponseNewParamsInputUnion{OfString: openai.String("你好！")},
	})
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(response.OutputText())
}
```

```bash title="cURL"
curl -fsS https://tokendance.space/gateway/v1/responses \
  -H "Authorization: Bearer $TOKENDANCE_API_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"model": "deepseek-flash-latest", "input": "你好！"}' \
  | jq -r '.output[] | select(.type == "message") | .content[] | select(.type == "output_text") | .text'
```

:::

```text title="示例输出"
你好！有什么可以帮你？
```

### 可选：处理 Key 失效与余额不足 {#recover-key}

调用模型失败时，可以通过响应头 `TokenDance-Recovery-Action` 判断如何处理。如果没有该响应头，请查看接口返回的错误信息。

| 响应头的值 | 含义 | 处理方式 |
|---|---|---|
| `top_up_balance` | 用户账户余额不足 | 提示用户充值，原密钥仍然有效。 |
| `reauthorize_api_key` | 密钥缺失、无效、已禁用、已过期，或已用完总额度 | 重新发起授权。 |
| `api_key_quota` | 已用完本日、本周或本月的额度 | 提示用户等待额度重置，或重新授权。 |

## 错误处理 {#errors}

- `400`：检查回调地址和 PKCE 参数。回调地址不能包含用户名、密码或片段（`#`）。使用 PKCE 时，`code_challenge_method` 应为 `S256`，`code_verifier` 须由 43 至 128 个字母、数字或 `-._~` 字符组成。
- `403`：授权码无效、已过期、已使用，或 `code_verifier` 不匹配。请检查 verifier 是否来自本次授权。如果授权码已过期或已使用，请重新发起授权。

## 相关文档 {#related}

- [API Key](API%20%E5%AF%86%E9%92%A5.md) — 使用、限制和管理 Key
- [应用归因](../%E5%BA%94%E7%94%A8%E4%B8%8E%E5%BC%80%E6%94%BE%E8%83%BD%E5%8A%9B/%E5%BA%94%E7%94%A8%E5%BD%92%E5%9B%A0.md) — 同一个 App URL 在 API Key 与单次请求上的两个维度
- [用 AI 接入](../%E5%BF%AB%E9%80%9F%E5%85%A5%E9%97%A8/%E7%94%A8%20AI%20%E6%8E%A5%E5%85%A5.md) — 让 coding agent 自动完成授权与项目配置
- [开放平台 API](../%E5%BA%94%E7%94%A8%E4%B8%8E%E5%BC%80%E6%94%BE%E8%83%BD%E5%8A%9B/%E5%BC%80%E6%94%BE%E5%B9%B3%E5%8F%B0%20API.md) — 使用已有 Key 管理账户
