> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# pixverse/pixverse-v6-max-it2v

> V6-max是PixVerse推出的视频生成模型，it2v（图片生成视频）模型可根据输入图片和提示词生成视频，支持15秒长视频、有声视频以及360P～1080P多种分辨率。

## 推理服务供应商 <span id="h-490b2834e6" />

`pixverse/pixverse-v6-max-it2v`模型的推理服务供应商为PixVerse。

## 模型能力 <span id="h-77230e94b5" />

| 能力项   | 支持情况               | 能力项              | 支持情况      |
| ----- | ------------------ | ---------------- | --------- |
| 输入模态  | **Image** **Text** | 输出模态             | **Video** |
| 模型体验  | 不支持                | Function Calling | 不支持       |
| 结构化输出 | 不支持                | 联网搜索             | 不支持       |
| 前缀续写  | 不支持                | 上下文缓存            | 不支持       |
| 批量推理  | 不支持                | 模型调优             | 不支持       |

## 上下文限制 <span id="h-01b911f555" />

| 参数     | 值 | 参数     | 值 |
| ------ | - | ------ | - |
| 最大输入长度 | — | 最大输出长度 | — |
| 上下文长度  | — |        |   |

## 模型价格 <span id="h-47483987b6" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

| 计费项            | 价格（元） | 单位 |
| -------------- | ----: | -- |
| 视频生成（360P）     | 0.27  | 每秒 |
| 视频生成（540P）     | 0.33  | 每秒 |
| 视频生成（720P）     | 0.44  | 每秒 |
| 视频生成（1080P）    | 0.83  | 每秒 |
| 视频生成（360P 无声）  | 0.18  | 每秒 |
| 视频生成（540P 无声）  | 0.27  | 每秒 |
| 视频生成（720P 无声）  | 0.33  | 每秒 |
| 视频生成（1080P 无声） | 0.65  | 每秒 |

## 限流 <span id="h-42cf2ced95" />

| 参数             | 值     |
| -------------- | ----- |
| RPM（每分钟请求数）    | 300   |
| 同时处理中任务数量（并发数） | 5（共享） |

共享的模型请参见[限流](/developer-guides/administration/rate-limits)。
