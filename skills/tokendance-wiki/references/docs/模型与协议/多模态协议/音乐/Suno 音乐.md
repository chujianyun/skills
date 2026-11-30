# Suno 音乐

<!-- model-detail-quickstart:start -->

### 生成、续写并导出歌曲

在 Bash 中设置 `TOKENDANCE_API_KEY`，并安装 `curl` 和 `jq`。每次提交都会创建独立任务。提交结果不确定时先核对原任务，避免重复计费。

```bash title="cURL"
set -euo pipefail
base="https://aitokendance.com/gateway/agentuniverse/v1/suno"
auth="Authorization: Bearer ${TOKENDANCE_API_KEY:?请设置海外站 API Key}"

# 提交一次，随后只查询该任务。
run_task() {
  local task_id result
  task_id=$(curl -fsS "$base/$1" -H "$auth" --json "$2" | jq -er '.data.task_id')
  while true; do
    result=$(curl -fsS "$base/fetch/$task_id" -H "$auth")
    case "$(jq -er '.data.status' <<<"$result")" in
      SUCCESS) printf '%s\n' "$result"; return ;;
      FAILURE) jq -r '.data.fail_reason' <<<"$result" >&2; return 1 ;;
      SUBMITTED|QUEUED|IN_PROGRESS) sleep 5 ;;
      *) return 1 ;;
    esac
  done
}

song=$(run_task music '{"model":"MODEL_ID","mv":"chirp-v6","instrumental":true,"gpt_description_prompt":"An upbeat piano instrumental with a gentle bass line"}')
music_id=$(jq -er '.data.musics[0].music_id' <<<"$song")
part=$(run_task extend "$(jq -n --arg id "$music_id" '{music_id:$id,continue_at:15}')")
part_id=$(jq -er '.data.musics[0].music_id' <<<"$part")
whole=$(run_task concat "$(jq -n --arg id "$part_id" '{music_id:$id}')")
whole_id=$(jq -er '.data.musics[0].music_id' <<<"$whole")
exported=$(run_task download "$(jq -n --arg id "$whole_id" '{music_id:$id,formats:["mp3"]}')")
audio_url=$(jq -er '.data.result.files[] | select(.format=="mp3") | .file_url' <<<"$exported")
curl -fsSL "$audio_url" --output song.mp3
```

`task_id` 用于查询任务。`music_id` 对应单首曲目或片段。拼接时传续写片段的 ID。上传改编可用 `upload-cover` 提交可下载的 `audio_url`。分轨用 `stems` 或 `stems-all` 提交 `music_id`。

<!-- model-detail-quickstart:end -->
