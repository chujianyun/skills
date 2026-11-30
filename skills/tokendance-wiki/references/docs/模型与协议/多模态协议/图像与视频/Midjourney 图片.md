# Midjourney 图片

<!-- model-detail-quickstart:start -->

### 生成父任务

在 Bash 中设置 `TD_API_KEY` 并安装 jq。若示例显示 `MODEL_ID`，请填 `midjourney`。

```bash title="cURL"
base=https://aitokendance.com/gateway/agentuniverse/v1/midjourney
auth="Authorization: Bearer ${TD_API_KEY:?请设置 TD_API_KEY}"
parent=$(curl -fsS "$base/imagine" -H "$auth" -H 'Content-Type: application/json' \
  -d '{"model":"MODEL_ID","prompt":"a blue ceramic cup on a wooden table"}' | jq -er '.task_id')
```

### 查询图片并加工

查询到 `success` 后可从 `images` 取图，从 `actions` 查看可执行动作。`index` 从 1 开始，空图片保留原序号。

```bash title="cURL"
wait_image() {
  local result
  for ((i=0; i<120; i++)); do
    result=$(curl -fsS "$base/task/$1" -H "$auth") || return 1
    case "$(jq -r '.status' <<<"$result")" in
      success) jq -er '.images[] | select(length > 0)' <<<"$result"; return ;;
      failure) jq -r '.fail_reason' <<<"$result" >&2; return 1 ;;
      submitted|in_progress) sleep 5 ;;
      *) return 1 ;;
    esac
  done
  return 1
}
wait_image "$parent"
```

```bash title="cURL"
child=$(curl -fsS "$base/action" -H "$auth" -H 'Content-Type: application/json' \
  -d "$(jq -nc --arg id "$parent" '{task_id:$id,action:"variation",index:1}')" | jq -er '.task_id') &&
  wait_image "$child"
```

<!-- model-detail-quickstart:end -->
