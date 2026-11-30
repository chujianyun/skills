# Tripo 3.1 模型生成

Tripo 3.1 通过腾讯云 TokenHub 生成三维模型。保存提交返回的字符串 `id`，提交结果不确定时请勿重发。

### 文字生成模型

```bash title="cURL"
curl --fail-with-body https://tokendance.space/gateway/tencent/v1/3d/tripo-3d-3.1/submit \
  -H "Authorization: Bearer YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"MODEL_ID","prompt":"一只坐着的小狗"}' \
  -o task.json && jq -er '.id' task.json
```

### 单图生成模型

将示例地址替换为可公开访问的参考图。

```bash title="cURL"
curl --fail-with-body https://tokendance.space/gateway/tencent/v1/3d/tripo-3d-3.1/submit \
  -H "Authorization: Bearer YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"MODEL_ID","input":"https://example.com/reference.png"}' \
  -o task.json && jq -er '.id' task.json
```

### 查询与下载

使用上一步的 `task.json` 查询。任务执行中可稍后再查，`success` 或 `completed` 时从返回的模型文件地址下载，`failed` 时查看错误。

```bash title="cURL"
jq -e '{model:"MODEL_ID", id:(.id | strings | select(length > 0))}' task.json > query.json &&
curl --fail-with-body https://tokendance.space/gateway/tencent/v1/3d/tripo-3d-3.1/query \
  -H "Authorization: Bearer YOUR_KEY" \
  -H "Content-Type: application/json" \
  --data-binary @query.json -o result.json &&
jq 'if .status == "success" or .status == "completed" then .output | {model_url, rendered_image_url, generated_image_url} else . end' result.json
```

[腾讯云 Tripo 3.1 调用指南](https://cloud.tencent.com/document/product/1823/137074)
