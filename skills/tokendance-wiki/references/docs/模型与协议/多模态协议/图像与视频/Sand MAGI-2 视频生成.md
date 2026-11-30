# Sand MAGI-2 视频生成

<!-- model-detail-quickstart:start -->

### 文生视频

将 `MODEL_ID` 替换为模型调用标识。Sand 国内原生模型为 `magi-2`，支持 1080p 输出。可用 `enhancePrompt` 开关提示词增强、`generateAudio` 控制音轨、`seed` 指定种子、`watermark` 添加显式水印。

```bash title="cURL"
curl https://tokendance.space/gateway/sandai/v2/generations \
  -H "Authorization: Bearer YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"MODEL_ID","parts":[{"type":"text","text":"镜头缓缓推向清晨的海岸"}],"duration":5,"aspectRatio":"16:9"}'
```

### 上传素材

使用图片、音频或视频文件。返回的数字 `id` 需要保留全部十进制位。

```bash title="cURL"
curl https://tokendance.space/gateway/sandai/v1/assets \
  -H "Authorization: Bearer YOUR_KEY" \
  -F "file=@reference.png"
```

### 查询素材

使用上传响应的 `id` 替换 `ASSET_ID`，从 `url` 获取临时访问地址。标准副本仍在处理时 `url` 为空，请稍后再查。

```bash title="cURL"
curl https://tokendance.space/gateway/sandai/v1/assets/ASSET_ID \
  -H "Authorization: Bearer YOUR_KEY"
```

### 使用参考素材生成视频

下例引用已上传的图片。视频与音频分别用 `reference_video` 和 `reference_audio`，对应素材对象名为 `video` 和 `audio`。大文件可使用公开 HTTPS 地址，网关单次上传请求上限为 64 MiB。每项可填十进制字符串 `assetId` 或公开 HTTPS 地址 `url`。同一请求可组合多种参考素材。

```bash title="cURL"
curl https://tokendance.space/gateway/sandai/v2/generations \
  -H "Authorization: Bearer YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"MODEL_ID","parts":[{"type":"text","text":"让图中的海浪缓缓涌动"},{"type":"reference_image","image":{"assetId":"ASSET_ID"}}],"duration":5,"aspectRatio":"16:9","resolution":"1080p","generateAudio":true}'
```

### 查询任务

使用创建响应的字符串 `id` 替换 `TASK_ID`。建议每 10 秒查询一次。创建请求超时后直接重发可能重复计费。

```bash title="cURL"
curl https://tokendance.space/gateway/sandai/v2/generations/TASK_ID \
  -H "Authorization: Bearer YOUR_KEY"
```

`queued` 与 `processing` 表示任务仍在执行。`failed` 和 `canceled` 为终态。成功时检查 `output.videoUrl` 是否非空，再下载视频。官方链接有效期为 60 分钟，以 `output.urlExpiresAt` 为准；过期可重新查询。

### 下载视频

```bash title="cURL"
curl -L "VIDEO_URL" -o video.mp4
```

[Sand 国内原生接口文档](https://platform.sandai.cn/docs/create-generation/)

<!-- model-detail-quickstart:end -->
