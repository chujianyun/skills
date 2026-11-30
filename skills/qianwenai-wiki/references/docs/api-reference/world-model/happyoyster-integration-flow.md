> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 接入流程

> 服务端调用 HappyOyster Open API 准备世界与产物导出，客户端 SDK 完成 RTC 建连与实时互动。

HappyOyster 采用<strong>服务端 + 客户端</strong>分离的接入方式：服务端通过 Open API 管理世界与产物，客户端 SDK 完成实时体验。开始前请先完成[获取鉴权凭证](/api-reference/world-model/happyoyster-auth-setup)。

## 一、准备世界（服务端 Open API） <span id="ho-flow-phase-prepare" />

1. <strong>创建世界</strong>：定义一个可复用的 World。[HappyOyster-Adventure-创建世界](/api-reference/world-model/adventure/create-world)，`perspective`、`prompt`、`firstFrameImage` 必填。
2. <strong>轮询构建状态</strong>（建议 3\~5 秒间隔），直到状态为 `ready`：[HappyOyster-Adventure-查询世界构建状态](/api-reference/world-model/adventure/query-world-build-status)。
3. <strong>下发凭证给客户端</strong>：按[获取鉴权凭证](/api-reference/world-model/happyoyster-auth-setup#ho-auth-get)所述，获取[临时 API Key](/api-reference/world-model/happyoyster-auth-setup#ho-auth-temp-key)与[ticket](/api-reference/world-model/happyoyster-auth-setup#ho-auth-ticket)，一并下发给客户端。

## 二、实时体验（客户端 SDK） <span id="ho-flow-phase-experience" />

客户端 SDK 使用服务端下发的临时 API Key 和 `ticket` 完成实时体验。SDK 封装了 RTC 建连、视频播放、状态轮询与交互指令，无需直接对接底层实时通信协议。Travel（体验会话）通常经历「初始化 → 准备 → 运行 → 结束」几个阶段，各端具体状态取值请以对应 SDK API 参考为准。

以下步骤描述通用动作。Web / Android / iOS 三端 API 名略有差异，具体方法签名与调用时序请查阅对应 SDK 参考。

1. <strong>初始化 SDK</strong>：注入 API Host 与 `model`（`happyoyster-1.0-adventure`），再通过 `updateToken` 注入临时 API Key。
2. <strong>启动会话</strong>：用 `ticket` 启动 Travel，SDK 自动进房并建立 RTC 实时连接。可选设 `maxExperienceTimeSec`（`60` / `90` / `120` 秒，默认 `60`）。
3. <strong>挂载视频</strong>：获取 SDK 提供的视频视图并加入页面布局。
4. <strong>实时互动</strong>：通过 `sendCommand` 发送方向 / 视角 / 动作控制指令与世界交互。
5. <strong>结束体验</strong>：结束 Travel，SDK 自动断开 RTC 并释放资源；通过状态与错误事件监听感知会话终态。

<Note>
  Adventure 模式不支持暂停 / 恢复与回溯，相关调用会被 SDK 以 `103003` 拒绝。
</Note>

## 三、获取产物（服务端 Open API） <span id="ho-flow-phase-artifact" />

体验结束后，服务端调用 HappyOyster Open API 获取合成视频。

1. <strong>查询产物</strong>：使用主 API Key 轮询，直至 `composeStatus` 为 `ready`：[HappyOyster-Adventure-查询Travel产物](/api-reference/world-model/adventure/query-travel-artifacts)。
2. <strong>获取视频</strong>：建议对外交付 `video.withInstructionAndWatermark`（指令 + 水印合成版）。

## 下一步 <span id="ho-flow-next" />

- [下载 SDK 与 Demo](/api-reference/world-model/happyoyster-sdk-and-demo)：各端 SDK 包、接入指南、API 参考与开源 Demo。
