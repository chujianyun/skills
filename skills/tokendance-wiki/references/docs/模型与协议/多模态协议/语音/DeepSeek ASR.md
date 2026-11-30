# DeepSeek ASR

:::group

```bash title="cURL"
curl https://tokendance.space/gateway/deepseek/v1/tools/asr \
  -H "Authorization: Bearer YOUR_KEY" \
  -F file=@speech.wav
```

```python title="Python"
import requests

with open("speech.wav", "rb") as audio:
    response = requests.post(
        "https://tokendance.space/gateway/deepseek/v1/tools/asr",
        headers={"Authorization": "Bearer YOUR_KEY"},
        files={"file": audio},
    )
response.raise_for_status()
result = response.json()
print(result["text"], result["duration_ms"])
```

:::

上传 16 位 PCM WAV 或 Ogg Opus 文件，自动识别语种；一次上传完整音频，一次返回完整转写。
