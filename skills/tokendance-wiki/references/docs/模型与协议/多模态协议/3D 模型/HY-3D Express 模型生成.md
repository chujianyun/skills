# HY-3D Express 模型生成

选择一种输入提交任务，保存返回的 `id`。提交结果不确定时请勿重复提交。

### 文字生成 3D 模型

```bash title="cURL"
curl --fail-with-body https://tokendance.space/gateway/tencent/v1/3d/hy-3d-express/submit \
  -H "Authorization: Bearer YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"MODEL_ID","prompt":"一只坐着的小狗"}' \
  -o task.json && jq -er '.id' task.json
```

### 单张图片生成 3D 模型

将 `image_url` 替换为可公开访问的参考图地址。

```bash title="cURL"
curl --fail-with-body https://tokendance.space/gateway/tencent/v1/3d/hy-3d-express/submit \
  -H "Authorization: Bearer YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"MODEL_ID","image_url":"https://example.com/reference.png"}' \
  -o task.json && jq -er '.id' task.json
```

### 查询任务并获取模型文件

使用上一步的 `task.json` 查询同一任务。`queued` 或 `in_progress` 时稍后再查，`failed` 时查看错误并停止。`completed` 时从各项的 `url` 下载模型文件，`preview_image_url` 是预览图地址。

```bash title="cURL"
jq -e '{model:"MODEL_ID", id:(.id | strings | select(length > 0))}' task.json > query.json &&
curl --fail-with-body https://tokendance.space/gateway/tencent/v1/3d/hy-3d-express/query \
  -H "Authorization: Bearer YOUR_KEY" \
  -H "Content-Type: application/json" \
  --data-binary @query.json -o result.json &&
jq 'if .status == "completed" then .data[] | {type, url, preview_image_url} else . end' result.json
```

[HY-3D Express 调用指南](https://cloud.tencent.com/document/product/1823/137175)
