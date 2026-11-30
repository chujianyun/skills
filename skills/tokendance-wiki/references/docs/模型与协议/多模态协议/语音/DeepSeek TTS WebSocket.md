# DeepSeek TTS WebSocket

```python title="Python"
import asyncio
import json
import websockets  # 14+

async def main():
    url = "wss://tokendance.space/gateway/deepseek/v1/tools/tts?voice_id=stella&format=pcm"
    async with websockets.connect(
        url, additional_headers={"Authorization": "Bearer YOUR_KEY"}
    ) as socket:
        for text in ["你好，", "世界。"]:
            await socket.send(json.dumps({"event": "text", "text": text}))
        await socket.send(json.dumps({"event": "finish_text"}))
        with open("speech.pcm", "wb") as audio:
            async for message in socket:
                if isinstance(message, bytes):
                    audio.write(message)
                    continue
                result = json.loads(message)
                if result.get("event") == "finish":
                    if result["code"] != "success":
                        raise RuntimeError(result)
                    return
        raise RuntimeError("未收到成功终态")

asyncio.run(main())
```

PCM 为 24 kHz、16 位、单声道；`format=opus` 返回无容器的 Opus 数据包，不能直接保存为 Ogg。
