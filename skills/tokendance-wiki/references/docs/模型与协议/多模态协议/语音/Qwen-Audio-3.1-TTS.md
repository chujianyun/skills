# Qwen-Audio-3.1-TTS

用 Python 3 和 `websockets` 14 或更高版本运行示例。将 TokenDance API Key 放入环境变量 `TOKENDANCE_API_KEY`。连接成功后，示例使用同一个任务 ID 分两次发送文本，收到完成事件后将音频保存为 `speech.mp3`。

支持模型 `qwen-audio-3.1-tts-plus` 和 `qwen-audio-3.1-tts-flash`。使用已就绪的复刻音色时，将示例中的 `longanhuan_v3.1` 替换为当前用户在同一上游账号、同一目标型号创建的 `output.voice_id`。协议上报输入字符数、输入 Token 和输出 Token，实际费用按所选端点配置的费项和单价计算。

```python
import asyncio
import json
import os
import uuid
from pathlib import Path

from websockets.asyncio.client import connect


async def main():
    url = "wss://tokendance.space/gateway/alibaba/tts/api-ws/v1/inference"
    headers = {"Authorization": "Bearer " + os.environ["TOKENDANCE_API_KEY"]}
    task_id = uuid.uuid4().hex

    def frame(action, payload):
        return json.dumps({
            "header": {"action": action, "task_id": task_id, "streaming": "duplex"},
            "payload": payload,
        })

    async with connect(url, additional_headers=headers) as ws:
        await ws.send(frame("run-task", {
            "task_group": "audio", "task": "tts", "function": "SpeechSynthesizer",
            "model": "MODEL_ID",
            "parameters": {"text_type": "PlainText", "voice": "longanhuan_v3.1",
                           "format": "mp3", "sample_rate": 22050},
            "input": {},
        }))
        audio = bytearray()
        async for message in ws:
            if isinstance(message, bytes):
                audio.extend(message)
                continue
            event = json.loads(message)
            kind = event["header"]["event"]
            if kind == "task-started":
                for text in ("你好。", "欢迎使用实时语音合成。"):
                    await ws.send(frame("continue-task", {"input": {"text": text}}))
                await ws.send(frame("finish-task", {"input": {}}))
            elif kind == "task-failed":
                raise RuntimeError(event["header"])
            elif kind == "task-finished":
                if not audio:
                    raise RuntimeError("合成结束，但没有收到音频")
                Path("speech.mp3").write_bytes(audio)
                print(event["payload"].get("usage"))
                return
        raise RuntimeError("连接在合成完成前关闭")


asyncio.run(main())
```
