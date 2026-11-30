# DeepSeek OCR

:::group

```bash title="cURL"
curl https://tokendance.space/gateway/deepseek/v1/tools/ocr \
  -H "Authorization: Bearer YOUR_KEY" \
  -F purpose=text_recognition \
  -F file=@document.pdf
```

```python title="Python"
import requests

with open("document.pdf", "rb") as document:
    response = requests.post(
        "https://tokendance.space/gateway/deepseek/v1/tools/ocr",
        headers={"Authorization": "Bearer YOUR_KEY"},
        data={"purpose": "text_recognition"},
        files={"file": document},
        timeout=200,
    )
response.raise_for_status()
result = response.json()
if "error" in result:
    raise RuntimeError(result["error"])
for page in result["pages"]:
    print(page["index"], page["text"], page["finish_reason"])
```

:::

富布局识别将 `purpose` 改为 `rich_layout_recognition`。文件路径替换为本地文档或图片；不要自行设置 multipart 的 Content-Type。
HTTP 200 也需检查 `error`；`finish_reason=length` 表示该页文本不完整。连接中断后识别仍可能完成并计费，勿自动重发。
