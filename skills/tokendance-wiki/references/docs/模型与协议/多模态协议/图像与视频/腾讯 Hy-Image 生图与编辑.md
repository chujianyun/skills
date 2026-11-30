# 腾讯 Hy-Image 生图与编辑

同步返回图片，最终图片地址读取 `choices[0].delta.image.url`。

### 文生图

```bash title="cURL"
curl --fail-with-body https://tokendance.space/gateway/v1/wand/hunyuan-image/v35-generation \
  -H "Authorization: Bearer YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "MODEL_ID",
    "size": "1024x1024",
    "session": "hy-image-example",
    "messages": [{"role": "user", "content": [
      {"type": "text", "text": "简洁平面插画：一只橙色小猫坐在纯蓝色背景前，主体清晰，无文字。"}
    ]}]
  }' -o generated.json
```

### 参考图编辑

将参考图地址替换为可公开访问的图片 URL，也支持 `data:image/...;base64,...`。

```bash title="cURL"
curl --fail-with-body https://tokendance.space/gateway/v1/wand/hunyuan-image/v35-generation \
  -H "Authorization: Bearer YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "MODEL_ID",
    "size": "1024x1024",
    "messages": [{"role": "user", "content": [
      {"type": "text", "text": "保留参考图的主体和姿态，将背景改为纯绿色。"},
      {"type": "image_url", "image_url": {"url": "https://example.com/reference.png"}}
    ]}]
  }' -o reference.json
```

### 继续编辑

沿用文生图保存的 `generated.json`。将上一轮 `assembled_history` 原样追加到已有消息，再加本轮指令；tool 图片保留官方中间链接，不换成 Base64 或最终交付图。临时链接默认有效 12 小时。

```bash title="cURL"
python3 - <<'PY'
import json

with open("generated.json", encoding="utf-8") as file:
    previous = json.load(file)
messages = [{"role": "user", "content": [
    {"type": "text", "text": "简洁平面插画：一只橙色小猫坐在纯蓝色背景前，主体清晰，无文字。"}
]}]
messages += previous["assembled_history"]
messages += [{"role": "user", "content": [
    {"type": "text", "text": "保留这只橙色小猫的主体和姿态，仅将蓝色背景改为纯绿色。"}
]}]
with open("edit.json", "w", encoding="utf-8") as file:
    json.dump({"model": "MODEL_ID", "size": "1024x1024",
               "session": "hy-image-example", "messages": messages}, file, ensure_ascii=False)
PY
curl --fail-with-body https://tokendance.space/gateway/v1/wand/hunyuan-image/v35-generation \
  -H "Authorization: Bearer YOUR_KEY" \
  -H "Content-Type: application/json" \
  --data-binary @edit.json -o edited.json
```

请求中断或结果不确定时，勿自动重发生成。更多参数见[腾讯官方文档](https://cloud.tencent.com/document/product/1823/135745)。
