# 自定义端点扫描服务 API

> 搭建供 Dify 通过公网调用的扫描服务，逐一检查上传至知识库的文件

> 本文档由 AI 自动翻译。如有任何不准确之处，请参考 [英文原版](https://docs.dify.ai/en/cloud/use-dify/knowledge/file-security-scan-custom-endpoint.md)。

知识库选用 **自定义端点** 扫描服务后，Dify 会把上传到该知识库的文件发给你的扫描服务，由服务为每个文件返回判定结果：安全的文件照常索引，已感染的文件则被拦截。

为知识库开启扫描的方法详见 [扫描上传文件中的恶意软件](%E6%89%AB%E6%8F%8F%E4%B8%8A%E4%BC%A0%E6%96%87%E4%BB%B6%E4%B8%AD%E7%9A%84%E6%81%B6%E6%84%8F%E8%BD%AF%E4%BB%B6.md)。

> [!NOTE]
>
> 这类扫描服务与 **集成** 中的 **自定义端点** 板块无关。后者存放的是基于 API 的扩展，请求格式也不同。

## 接收文件

Dify 为每个文件单独发送一个请求：

```text theme={null}
POST <Endpoint URL>
Authorization: Bearer <API key>
Content-Type: multipart/form-data
```

自己定一个保密的字符串作为 API 密钥，添加扫描服务时填入 Dify，再让你的服务在每次请求时校验它。密钥不匹配时，返回 `401`。

表单包含文件本身和 5 个文本字段：

**file** `file`

待扫描的文件。

**scan\_id** `string`

本次扫描的 ID。Dify 自动重试同一次扫描时会发送相同的 ID，因此你的服务收到重复请求时，可直接返回首次扫描的结果，无需重新扫描。之后在知识库中重试该文件，则会发起新的扫描，ID 也随之更换。

**file\_name** `string`

文件名，如 `report.docx`。

**file\_size** `string`

文件大小，单位为字节，以十进制字符串表示，如 `482113`。

**mime\_type** `string`

文件的 MIME 类型。Dify 无法确定类型时为空。

**file\_hash** `string`

文件内容的 SHA3-256 哈希值，以十六进制表示，可能为空。如果你的服务每次都需要哈希值，可根据文件内容自行计算。

## 返回判定结果

返回任意 `2xx` 状态码和一个 JSON 对象：

```json theme={null}
{
  "verdict": "infected",
  "threats": ["EICAR-Test-File"],
  "engine": "MyScanner 2.1"
}
```

**verdict** `string` *required*

`clean`、`infected` 或 `unscannable`。

**threats** `string[]`

检测到的威胁名称。文件被拦截时，用户会在提示中看到这些名称。未提供时，提示中显示检测到 `unknown`。

Dify 最多保留 20 个名称，每个名称最长 200 个字符，超出部分截断。

**engine** `string`

扫描引擎的名称或版本。Dify 不会在产品中显示该值。

**message** `string`

服务无法扫描该文件的原因，与 `unscannable` 一起返回。Dify 最多保留 500 个字符，且不会在产品中显示该值。

服务无法判定某个文件时，该文件是被拦截（默认）还是不经扫描直接放行，取决于知识库的 **文件无法扫描时（已加密或过大）** 选项。文件被拦截时，用户看到什么错误信息，由你返回的内容决定：

* **文件过大**：返回 `413`。错误信息会提示文件超出扫描服务的大小上限。
* **已加密、格式不受支持或其他任何原因**：返回 `unscannable`。无论实际原因是什么，错误信息都会提示扫描服务不支持该文件。

## 选择合适的状态码

Dify 根据你返回的状态码和响应体决定如何处理文件。

| 你的响应 | Dify 的处理方式 |
| :- | :- |
| `2xx` 且 `verdict` 有效 | 按判定结果处理 |
| `401` 或 `403` | 视为密钥无效：无论知识库如何设置都拦截该文件，不重试，并将扫描服务的状态置为 **异常** |
| `402` 或 `429` | 视为额度已用完，处理方式与 `401` 和 `403` 相同 |
| `413` | 视为文件过大，按知识库的 **文件无法扫描时（已加密或过大）** 选项处理 |
| `5xx`、超时或连接错误 | 先完成可能的自动重试，再按知识库的 **扫描服务不可用时** 选项处理 |
| 其他任何状态码、重定向、非 JSON 响应体或未知的 `verdict` | 视为无法解析的响应：不重试，按知识库的 **扫描服务不可用时** 选项处理 |

> [!NOTE]
>
> 服务过载时，返回 `503`，不要返回 `429`。

## 及时响应

每个请求都要尽快响应。在 Agent 知识库中，响应太慢会导致上传对话框报错。

扫描耗时过长时，中止扫描并立即返回 `unscannable`。Dify 随后会按知识库的 **文件无法扫描时（已加密或过大）** 选项处理。

## 从示例开始

将以下 Flask 端点中的 `my_scanner` 替换为你自己的扫描逻辑：

```python scanner.py theme={null}
import hmac
import os

from flask import Flask, jsonify, request

app = Flask(__name__)
API_KEY = os.environ["SCANNER_API_KEY"]  # the API key you enter in Dify


def my_scanner(content: bytes) -> list[str]:
    """Replace with your scanning logic: return the names of any threats found."""
    return []


@app.post("/scan")
def scan():
    expected = f"Bearer {API_KEY}"
    received = request.headers.get("Authorization", "")
    if not hmac.compare_digest(received.encode(), expected.encode()):
        return jsonify(error="invalid API key"), 401

    content = request.files["file"].read()
    threats = my_scanner(content)
    if threats:
        return jsonify(verdict="infected", threats=threats, engine="MyScanner")
    return jsonify(verdict="clean", engine="MyScanner")
```

将代码保存为 `scanner.py`，安装 Flask，然后用要在 Dify 中填写的 API 密钥启动端点：

```bash theme={null}
pip install flask
SCANNER_API_KEY=your-api-key flask --app scanner run --host 0.0.0.0 --port 8000
```

## 在本地测试端点

在端点所在的机器上，向它发送一个与 Dify 格式相同的请求：

```bash theme={null}
curl http://localhost:8000/scan \
  -H "Authorization: Bearer your-api-key" \
  -F "file=@report.docx" \
  -F "scan_id=test-1" \
  -F "file_name=report.docx" \
  -F "file_size=482113" \
  -F "mime_type=application/vnd.openxmlformats-officedocument.wordprocessingml.document" \
  -F "file_hash="
```

扫描逻辑就绪后，将该请求发送两次：一次附带安全的文件，一次附带 EICAR 测试文件，并相应修改 `file_name`、`file_size` 和 `mime_type`。端点应对前者返回 `clean`，对后者返回 `infected`。

> [!NOTE]
>
> EICAR 测试文件本身无害，但所有杀毒引擎都会把它识别为恶意软件，可从 [eicar.org](https://www.eicar.org) 下载。

另外，再挑一些真实文件发送测试，以便在知识库启用该扫描服务之前发现误报。

Dify 会记住判定结果。在同一工作空间中，同一扫描服务再次检查相同的内容时，Dify 会直接沿用之前的判定结果，不再调用你的端点：

* **`infected`**：永久沿用。如果你的服务把安全文件误判为感染，即使之后修好了扫描服务，这个文件也会一直被拦截。
* **`clean`**：沿用 24 小时。在此期间，即使扫描服务更新后已经能检出这个文件，它也照样会被放行。

## 确保端点可访问

在 Dify 中添加端点之前，确认它满足以下两点：

* 运行在公网地址上。私有地址或内网地址会被拦截，解析到这类地址的主机名也一样。
* 通过 `https` 提供服务，并配有有效的 TLS 证书。Dify 也接受 `http`，但这样每个文件和你的 API 密钥都会以明文经过公网传输。

## 在 Dify 中添加扫描服务

在 **集成** > **文件安全扫描** 中点击 **添加扫描服务** > **自定义端点**，将端点的完整 URL（含路径）填入 **端点 URL**，如 `https://scanner.example.com/scan`。Dify 不会跟随重定向，因此如果 `http` 地址会重定向到 `https`，直接填写 `https` 地址。

保存扫描服务时，以及每次点击 **测试** 时，Dify 都会发送一个文件来检查连接：

* `file`：`clean-test.txt`，类型为 `text/plain`
* `scan_id`：`connectivity-check`
* `file_hash`：空

只要返回有效的判定结果，检查即通过，返回 `413` 也算通过。只有检查通过，Dify 才会保存扫描服务。

知识库启用该扫描服务后，可在其中 [上传 EICAR 测试文件](%E6%89%AB%E6%8F%8F%E4%B8%8A%E4%BC%A0%E6%96%87%E4%BB%B6%E4%B8%AD%E7%9A%84%E6%81%B6%E6%84%8F%E8%BD%AF%E4%BB%B6.md#验证扫描是否生效)，检查整条链路是否正常。
