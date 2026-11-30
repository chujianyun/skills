# DeepSeek TTS

:::group

```bash title="cURL"
curl https://tokendance.space/gateway/deepseek/v1/tools/tts \
  -H "Authorization: Bearer YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"text":"你好，世界。","voice_id":"stella","format":"wav"}' \
  --output speech.wav
```

```python title="Python"
import requests

with requests.post(
    "https://tokendance.space/gateway/deepseek/v1/tools/tts",
    headers={"Authorization": "Bearer YOUR_KEY"},
    json={"text": "你好，世界。", "voice_id": "stella", "format": "wav"},
    stream=True,
) as response:
    response.raise_for_status()
    with open("speech.wav", "wb") as audio:
        for chunk in response.iter_content(16384):
            audio.write(chunk)
```

:::

`voice_id` 可使用 `stella`（海星）或 `tide`（暗潮）。`format=pcm` 返回 24 kHz、16 位、单声道原始 PCM；提前断开的音频视为失败。
