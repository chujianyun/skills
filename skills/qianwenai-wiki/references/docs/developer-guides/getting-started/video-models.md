> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 视频生成模型

> 选择文生视频、图生视频、视频编辑等场景的模型。

## 从闭源模型迁移到千问AI平台？

如果你正在使用 Sora、Veo、Kling 或 Runway，可参考下表选择对应的千问AI平台模型。

| 模型能力                | 闭源模型代表                    | 千问AI平台推荐                                                                      |
| ------------------- | ------------------------- | ----------------------------------------------------------------------------- |
| 文生视频（t2v）、图生视频（i2v） | Sora 2、Veo 3.1、Kling 3.0  | `happyhorse-1.1-t2v`、`happyhorse-1.1-i2v`、`wan3.0-video`、`wan3.0-video-prime` |
| 参考生视频（r2v）          | Seedance 2.0、Runway Gen-4 | `happyhorse-1.1-r2v`、`wan3.0-video`、`wan3.0-video-prime`                      |

## 文生视频

通过文本提示词生成有声视频，推荐使用 `happyhorse-1.1-t2v`。支持 1080P 分辨率，单片段最长 15 秒。

Wan 系列推荐使用 `wan3.0-video`，支持更长视频（最长 30 秒）、自适应长宽比、智能时长、声音开关、参考音频等能力。支持 480P/720P/1080P 分辨率。`wan3.0-video-prime` 支持相同的视频生成能力。资源紧张时，个别任务可能以标准速率完成推理；系统将自动识别此类任务，并按标准速率的模型计费。

## 图生视频

将静态图片转化为动态视频。首帧生视频推荐使用 `happyhorse-1.1-i2v`，Wan 系列推荐使用 `wan3.0-video` 或 `wan3.0-video-prime`，支持首帧和首尾帧生视频。

### 首帧生视频

基于单张图片生成视频，推荐使用 `happyhorse-1.1-i2v`（支持音频、1080P、3 至 15 秒）。Wan 系列推荐使用 `wan3.0-video`。

### 首尾帧生视频，构建长视频

使用首尾帧模型（推荐 `wan3.0-video`）可以串联多个片段：将上一片段的末帧作为下一片段的首帧，实现无缝过渡，适用于叙事、产品演示或教程等场景。

## 参考生视频

基于参考图片在不同场景中保持角色一致性，推荐使用 `happyhorse-1.1-r2v`。Wan 系列推荐使用 `wan3.0-video` 或 `wan3.0-video-prime`，支持多参考图片、视频、音频的全能参考能力，还支持传入文件（docx、ppt、pdf 等）和网页链接作为参考。

## 视频编辑

通过文本指令对已有视频进行风格转换、元素替换等编辑操作，推荐使用 `happyhorse-1.0-video-edit`。如果需要进行特效复刻、运镜复刻，推荐使用 `wan2.7-videoedit`。

## 角色动画

### 基于动作参考驱动人物动画

将参考视频中的动作迁移到静态图片中的人物上，推荐使用 `wan2.2-animate-move`。背景保持不变。专业模式（wan-pro）更接近真实拍摄效果，标准模式（wan-std）速度更快、成本更低。

### 视频中替换人物

将视频中的人物替换为图片中的人物，推荐使用 `wan2.2-animate-mix`。同样支持 pro 和 std 两种模式。

## 推荐模型

| 模型                          | 适用场景                   | 最大分辨率             | 最大时长   |
| --------------------------- | ---------------------- | ----------------- | ------ |
| `wan3.0-video`              | 文生视频、首帧/首尾帧生视频、全能参考生视频 | 480P, 720P, 1080P | 2-30 秒 |
| `wan3.0-video-prime`        | 文生视频、首帧/首尾帧生视频、全能参考生视频 | 480P, 720P, 1080P | 2-30 秒 |
| `happyhorse-1.1-t2v`        | 文生视频                   | 480P, 720P, 1080P | 3-15 秒 |
| `happyhorse-1.1-i2v`        | 首帧生视频                  | 480P, 720P, 1080P | 3-15 秒 |
| `happyhorse-1.1-r2v`        | 参考图像生视频                | 480P, 720P, 1080P | 3-15 秒 |
| `happyhorse-1.0-video-edit` | 视频编辑                   | 720P, 1080P       | 3-15 秒 |
| `wan2.7-videoedit`          | 视频编辑、特效复刻、运镜复刻         | 720P, 1080P       | 2-10 秒 |
| `wan2.2-animate-move`       | 动作迁移到静态人物              | 720P              | 2-30 秒 |
| `wan2.2-animate-mix`        | 视频中替换人物                | 720P              | 2-30 秒 |

## 全部模型

<AccordionGroup>
  <Accordion title="HappyHorse 1.1">
| 模型                   | 能力    | 特性   | 输出                                   |
| -------------------- | ----- | ---- | ------------------------------------ |
| `happyhorse-1.1-t2v` | 文生视频  | 有声视频 | 480P, 720P, 1080P。3-15 秒。24 fps, MP4 |
| `happyhorse-1.1-i2v` | 首帧生视频 | 有声视频 | 480P, 720P, 1080P。3-15 秒。24 fps, MP4 |
| `happyhorse-1.1-r2v` | 参考生视频 | 有声视频 | 480P, 720P, 1080P。3-15 秒。24 fps, MP4 |
  </Accordion>

  <Accordion title="HappyHorse 1.0">
| 模型                          | 能力    | 特性   | 输出                             |
| --------------------------- | ----- | ---- | ------------------------------ |
| `happyhorse-1.0-t2v`        | 文生视频  | 有声视频 | 720P, 1080P。3-15 秒。24 fps, MP4 |
| `happyhorse-1.0-i2v`        | 首帧生视频 | 有声视频 | 720P, 1080P。3-15 秒。24 fps, MP4 |
| `happyhorse-1.0-r2v`        | 参考生视频 | 有声视频 | 720P, 1080P。3-15 秒。24 fps, MP4 |
| `happyhorse-1.0-video-edit` | 视频编辑  | 有声视频 | 720P, 1080P。3-15 秒。24 fps, MP4 |
  </Accordion>

  <Accordion title="Wan 3.0">
| 模型                   | 能力               | 特性                                     | 输出                                   |
| -------------------- | ---------------- | -------------------------------------- | ------------------------------------ |
| `wan3.0-video`       | 全能参考（All-in-One） | 文生视频、首帧/首尾帧、全能参考、有声视频、声音开关、智能时长、自适应长宽比 | 480P, 720P, 1080P。2-30 秒。30 fps, MP4 |
| `wan3.0-video-prime` | 全能参考（All-in-One） | 文生视频、首帧/首尾帧、全能参考、有声视频、声音开关、智能时长、自适应长宽比 | 480P, 720P, 1080P。2-30 秒。30 fps, MP4 |
  </Accordion>

  <Accordion title="Wan 2.7">
| 模型                      | 能力       | 特性                | 输出                              |
| ----------------------- | -------- | ----------------- | ------------------------------- |
| `wan2.7-t2v`            | 文生视频     | 音频同步、多镜头叙事        | 720P, 1080P。2-15 秒。30 fps, MP4  |
| `wan2.7-t2v-2026-06-12` | 文生视频（快照） | 音频同步、多镜头叙事        | 720P, 1080P。2-15 秒。30 fps, MP4  |
| `wan2.7-t2v-2026-04-25` | 文生视频（快照） | 音频同步、多镜头叙事        | 720P, 1080P。2-15 秒。30 fps, MP4  |
| `wan2.7-i2v`            | 图生视频     | 首帧、首尾帧、视频续写、音频驱动  | 720P, 1080P。2-15 秒。30 fps, MP4  |
| `wan2.7-i2v-2026-04-25` | 图生视频（快照） | 首帧、首尾帧、视频续写、音频驱动  | 720P, 1080P。2-15 秒。30 fps, MP4  |
| `wan2.7-r2v-2026-06-12` | 视频引用     | 多角色、图 N/视频 N 引用格式 | 720P, 1080P。2-10 秒。30 fps, MP4  |
| `wan2.7-videoedit`      | 视频编辑     | 指令编辑、视频迁移         | 720P, 1080P。最长 10 秒。30 fps, MP4 |
  </Accordion>

  <Accordion title="Wan 2.6">
| 模型                 | 能力   | 特性          | 输出                             |
| ------------------ | ---- | ----------- | ------------------------------ |
| `wan2.6-t2v`       | 文生视频 | 音频同步、多镜头叙事  | 720P, 1080P。2-15 秒。30 fps, MP4 |
| `wan2.6-i2v`       | 图生视频 | 音频同步、多镜头叙事  | 720P, 1080P。2-15 秒。30 fps, MP4 |
| `wan2.6-i2v-flash` | 图生视频 | 音频、多镜头、快速生成 | 720P, 1080P。2-15 秒。30 fps, MP4 |
| `wan2.6-r2v`       | 视频引用 | 音频同步、多角色、叙事 | 720P, 1080P。2-10 秒。30 fps, MP4 |
| `wan2.6-r2v-flash` | 视频引用 | 多角色、快速生成    | 720P, 1080P。2-10 秒。30 fps, MP4 |
  </Accordion>

  <Accordion title="Wan 2.5">
| 模型                   | 能力   | 特性   | 输出                                      |
| -------------------- | ---- | ---- | --------------------------------------- |
| `wan2.5-t2v-preview` | 文生视频 | 音频同步 | 480P, 720P, 1080P。5 秒, 10 秒。30 fps, MP4 |
| `wan2.5-i2v-preview` | 图生视频 | 音频同步 | 480P, 720P, 1080P。5 秒, 10 秒。30 fps, MP4 |
  </Accordion>

  <Accordion title="Wan 2.2">
| 模型                    | 能力   | 特性                     | 输出                                |
| --------------------- | ---- | ---------------------- | --------------------------------- |
| `wan2.2-t2v-plus`     | 文生视频 | 无音频                    | 480P, 1080P。5 秒。30 fps, MP4       |
| `wan2.2-i2v-plus`     | 图生视频 | 无音频                    | 480P, 1080P。5 秒。30 fps, MP4       |
| `wan2.2-i2v-flash`    | 图生视频 | 无音频，速度比 2.1 快 50%      | 480P, 720P, 1080P。5 秒。30 fps, MP4 |
| `wan2.2-kf2v-flash`   | 首尾帧  | 无音频                    | 480P, 720P, 1080P。5 秒。30 fps, MP4 |
| `wan2.2-animate-move` | 角色动画 | wan-std / wan-pro 两种模式 | 720P。2-30 秒。15/25 fps。MP4         |
| `wan2.2-animate-mix`  | 角色替换 | wan-std / wan-pro 两种模式 | 720P。2-30 秒。15/25 fps。MP4         |
  </Accordion>

  <Accordion title="Wan 2.1（推荐使用 Wan 2.7）">
| 模型                  | 能力   | 特性  | 输出                           |
| ------------------- | ---- | --- | ---------------------------- |
| `wanx2.1-t2v-plus`  | 文生视频 | 无音频 | 720P。5 秒。30 fps, MP4         |
| `wanx2.1-t2v-turbo` | 文生视频 | 无音频 | 480P, 720P。5 秒。30 fps, MP4   |
| `wanx2.1-i2v-plus`  | 图生视频 | 无音频 | 720P。5 秒。30 fps, MP4         |
| `wanx2.1-i2v-turbo` | 图生视频 | 无音频 | 480P, 720P。3-5 秒。30 fps, MP4 |
| `wanx2.1-kf2v-plus` | 首尾帧  | 无音频 | 720P。5 秒。30 fps, MP4         |
| `wanx2.1-vace-plus` | 视频编辑 | 无音频 | 720P。最长 5 秒。30 fps, MP4      |
  </Accordion>
</AccordionGroup>

---

## 了解更多

<CardGroup cols={2}>
  <Card title="文生视频" icon="MovieOutlined" href="/developer-guides/video-generation/text-to-video">
    通过文本提示词生成视频。
  </Card>

  <Card title="图生视频：首帧驱动" icon="PhotoVideoOutlined" href="/developer-guides/video-generation/image-to-video">
    从单张图片生成动态视频。
  </Card>

  <Card title="首尾帧生成" icon="PhotoVideoOutlined" href="/developer-guides/video-generation/image-to-video-first-last">
    在两帧之间生成过渡动画。
  </Card>

  <Card title="参考视频生成" icon="UserCodeOutlined" href="/developer-guides/video-generation/reference-video">
    生成角色一致的视频。
  </Card>

  <Card title="视频编辑" icon="VideoPlusOutlined" href="/developer-guides/video-generation/video-editing">
    编辑、续写和重绘视频。
  </Card>
</CardGroup>
