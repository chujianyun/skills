# 可灵Omni V2

<!-- model-detail-quickstart:start -->

可灵 Omni V2 适用于 Kling 4.0，采用异步生成：提交任务后，使用返回的任务 ID 查询结果。

Kling 4.0 支持 `720p`、`1080p`、`4k`，输出时长为 3–30 整数秒。1080p 和 4K 可设置 `settings.dynamic_range="hdr"` 启用 10-bit HDR，省略时为 SDR。HDR 在基础生成费用上按输出计费秒数加收。

### 提交任务

```bash title="cURL"
curl https://tokendance.space/gateway/kling/v2/omni-video \
  -H "Authorization: Bearer YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model_name": "MODEL_ID",
    "contents": [
      {"type": "prompt", "text": "一名舞者站在雨后的街道上，镜头缓慢向前推进"}
    ],
    "settings": {
      "resolution": "720p",
      "aspect_ratio": "16:9",
      "duration": 7
    }
  }'
```

### 查询任务

将 `TASK_ID` 替换为提交响应中的 `data.id`：

```bash title="cURL"
curl https://tokendance.space/gateway/kling/v2/omni-video/TASK_ID \
  -H "Authorization: Bearer YOUR_KEY"
```

任务成功后，视频地址位于 `data[0].outputs[]` 中 `type` 为 `video` 的结果的 `url`。请及时下载或转存。

使用已创建的主体时，在 `contents` 中加入 `{"type":"element","element_id":"主体查询返回的平台 ID","id":"actor"}`，提示词通过 `@actor` 引用。创建、查询及预设选择步骤见[Kling Custom Elements（可灵主体库）](../../%E5%8E%82%E5%95%86%E4%B8%8E%E6%A8%A1%E5%9E%8B%E5%AE%9E%E8%B7%B5/%E5%8F%AF%E7%81%B5/Kling%20%E4%BD%BF%E7%94%A8%E6%8C%87%E5%8D%97.md#主体库)。

[可灵 Omni Video 官方文档](https://klingai.com/document-api/api/video/4-0/video-omni)

<!-- model-detail-quickstart:end -->
