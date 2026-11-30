> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# kling/kling-v4-omni-reference-video-generation

> 支持文生视频、关键帧生视频、参考生视频和视频编辑，固定生成有声视频。

## 推理服务供应商 <span id="h-490b2834e6" />

`kling/kling-v4-omni-reference-video-generation` 模型的推理服务供应商为可灵AI。

## 模型能力 <span id="h-77230e94b5" />

| 输入模态             | 输出模态  | 支持能力                   |
| ---------------- | ----- | ---------------------- |
| Image、Text、Video | Video | 文生视频、关键帧生视频、参考生视频、视频编辑 |

模型固定生成有声视频，支持 `std`（720P）和 `pro`（1080P），视频时长为3～30秒，输出格式为 MP4（H.264）。调用方式见可灵-视频生成 API。

## 模型价格 <span id="h-737956cb9b" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

| 计费项               | 价格（元） | 单位 |
| ----------------- | ----: | -- |
| 视频生成（720P 无参考视频）  | 1.0   | 每秒 |
| 视频生成（1080P 无参考视频） | 1.5   | 每秒 |
| 视频生成（720P 有参考视频）  | 0.6   | 每秒 |
| 视频生成（1080P 有参考视频） | 0.9   | 每秒 |

无视频输入时，计费时长等于生成视频时长；有视频输入时，计费时长等于 max（输入视频总时长，生成视频时长）+ 生成视频时长。免费额度：无。请求失败不产生费用。

## 限流 <span id="h-1742581931" />

| 参数             | 值      |
| -------------- | -----: |
| 每秒钟调用次数（RPS）   | 5      |
| 同时处理中任务数量（并发数） | 10（共享） |

同一千问AI平台 API Key 下，可灵系列的 7 个图像及视频模型共享 10 个并发数，详见[模型限流](/developer-guides/administration/rate-limits)。
