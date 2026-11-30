> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 免费额度

> 新用户完成实名认证后可领取免费额度，了解额度有效期和用尽即停设置

<div className="for-agent-only" style={{display: "none"}}>
  新用户完成实名认证并首次开通千问AI平台后，大部分模型会自动获得独立的免费额度。该总量会随新模型上线而变化。具体哪些模型有免费额度，以权益页面显示为准。
</div>

## 规则

### 有效期

免费额度的有效期通常为 90 天，但两类额度的起算时间不同：

- **新用户免费额度**：完成实名认证并开通千问AI平台时，已发布的模型会自动获得免费额度，有效期从**账号开通之日**起计算。
- **新发布模型免费额度**：开通账号后新上线的模型，有效期从**模型发布之日**起计算。

免费额度过期后自动失效，不支持补发、延期或重置：

- 额度有效期内是否使用均不会暂停计时；
- 额度过期后，剩余部分自动作废，不会重新发放或延长；
- 同一认证主体下重新注册账号，无法再次领取新人免费额度。

额度到期或用完后，继续调用模型将产生[费用](/developer-guides/getting-started/pricing)。

### 适用范围

不同模型（含同一模型的不同快照版本）的免费额度相互独立，不互通、不共享。

- 每个模型均有独立的免费额度（通常为 100 万 Token），不能跨模型合并或转移使用。
- 带日期后缀的快照版本（如`qwen-max-2026-05-17`）与不带日期的最新版本（如`qwen-max`）视为两个独立模型，各自拥有独立额度。
- 当某个模型额度用完后，系统不会自动切换到其他有额度的模型。如需使用其他模型的免费额度，需在代码或工具配置中手动修改`model`参数。

免费额度仅抵扣模型实时推理（调用）产生的费用，不可抵扣以下场景：

- [批量调用](/developer-guides/text-generation/batch)
- [内置工具调用费用](/developer-guides/getting-started/pricing#built-in-tools)（联网搜索、图片搜索等）
- 模型微调
- 模型部署
- 自定义模型（微调后模型、已部署模型）

## 获取免费额度

新用户需先完成**实名认证**，才能开通千问AI平台、获得免费额度并进行免费试用。

1. [登录或注册](https://platform.qianwenai.com/)千问AI平台。
2. 前往[权益](https://platform.qianwenai.com/home/benefits)页面，点击**去认证**，完成实名认证。
3. 完成实名认证并开通平台后，免费额度将自动发放，无需购买产品。具体认证方式请参见[实名认证](/resources/faq-account#实名认证)。

<Note>
  未完成实名认证时，页面会提示"为保障账号安全与资源合理使用，请完成认证后领取免费额度"。此前已开通千问AI平台但未完成实名认证的用户，可继续使用已有的免费额度；额度用尽后，需完成实名认证才能继续按量付费。
</Note>

## 查看剩余额度

前往[权益](https://platform.qianwenai.com/home/benefits)页面查看和管理所有模型的免费额度。您也可以从[工作台首页](https://platform.qianwenai.com/home)的**权益**卡片点击**查看权益**进入该页面。
该页面包含**模型调用额度**、**Agent 开发额度**和**优惠券**三个页签，其中**模型调用额度**页签提供：

- **可用模型**：当前有免费额度的模型数量
- **即将过期的模型**：免费额度将在 7 天内过期的模型
- **余额偏低模型**：免费额度已消耗 80% 以上的模型
- **不可用模型**：近 180 天免费额度已过期或已用尽的模型

可通过**任务分类**下拉框筛选模型类型（多模态、文本与代码、图像、视频、音频、向量、重排），通过**状态**下拉框筛选模型状态，或直接搜索模型名称。表格展示：

- 模型、免费额度、已消耗、剩余比例、到期时间、状态
- 在**操作**列开启**免费额度用尽即停**开关，在额度用尽时自动停止

<Note>
  工作台显示的免费额度数据存在分钟级延迟，非实时数据。
</Note>

## 使用免费额度

调用模型进行实时推理时，免费额度会自动扣减。详情请参见[基于千问AI平台构建应用](/developer-guides/getting-started/introduction)。

<Warning>
  免费额度耗尽后继续调用会按量计费，费用从账户余额中扣除。可提前开启[免费额度用尽即停](#免费额度用尽即停)功能，防止产生意外费用。
</Warning>

## 免费额度用尽即停

免费额度用尽即停（安心模式）在新用户开通千问AI平台后**默认关闭**，需自行前往[权益](https://platform.qianwenai.com/home/benefits)页面开启。开启后，免费额度用尽时将无法调用模型，且不会产生计费。

#### 如何启用

前往[权益](https://platform.qianwenai.com/home/benefits)页面：

- **单个模型**：打开目标模型的**免费额度用尽即停**开关
- **批量操作**：
  - **全部模型**：点击右上角**免费额度用尽即停**旁的**全部开启**按钮
  - **指定模型**：勾选目标模型（或使用表头的**全选本页**复选框），底部弹出操作栏后点击**批量开启**；也可点击**全部选中**选中所有模型后再点击**批量开启**

如果某个模型未显示该开关，说明该模型的免费额度已用完或已过期，或该模型不提供免费额度。

#### 如何关闭

若已启用，可前往[权益](https://platform.qianwenai.com/home/benefits)页面关闭单个模型的开关，或点击右上角的**全部关闭**批量关闭；也可勾选模型后在底部操作栏点击**批量关闭**。

## 已下架的免费额度

部分模型的免费额度由平台下架。下架后，新用户不再获得该模型的免费额度；已发放给老用户的额度仍可继续使用，直至到期或耗尽。

后续新模型上线时，平台依然会发放新模型的免费额度。

<Accordion title="已下架免费额度的模型列表">
  <Tabs>
    <Tab title="2026-11-19">
      - qwen3.7-flash
      - qwen3.7-max
    </Tab>

    <Tab title="2026-11-15">
      - deepseek-v4.1-flash-1017
      - qwen3.8-max-0902
      - deepseek-v4-pro
      - kimi-k3
    </Tab>

    <Tab title="2026-11-13">
      - wan3.0-video
    </Tab>

    <Tab title="2026-10-29">
      - wan2.7-t2v
      - wan3.0-video-prime
      - wan2.7-i2v
      - wan2.7-r2v
      - wan2.7-videoedit
      - wan2.2-dancer
      - wan2.7-t2v-2026-04-25
      - wan2.7-i2v-2026-04-25
      - wan2.7-t2v-2026-06-12
      - wan2.7-r2v-2026-06-12
      - qwen3.5-omni-plus-realtime-2026-03-15
      - qwen3.5-omni-flash-realtime
      - qwen3.5-omni-flash-2026-03-15
      - qwen3.5-omni-flash
      - qwen3.5-omni-flash-realtime-2026-03-15
      - qwen3.5-omni-plus-2026-03-15
      - happyhorse-1.0-i2v
      - happyhorse-1.0-t2v
      - happyhorse-1.0-r2v
      - happyhorse-1.5-t2v
      - happyhorse-1.5-video-edit
      - happyhorse-1.5-i2v
      - happyhorse-1.5-r2v
      - qwen3-asr-flash-realtime-2026-02-10
      - qwen3-asr-flash-2026-02-10
      - qwen3-tts-instruct-flash-realtime
      - qwen3-tts-instruct-flash-realtime-2026-01-22
      - qwen3-tts-instruct-flash
      - qwen3-tts-instruct-flash-2026-01-26
      - qwen3-tts-vc-2026-01-22
      - qwen3-tts-vd-2026-01-26
      - qwen-flash-character-2026-02-26
      - qwen3.5-livetranslate-flash-realtime
      - qwen3.5-livetranslate-flash-realtime-2026-05-19
      - tongyi-embedding-vision-flash-2026-03-06
      - tongyi-embedding-vision-plus-2026-03-06
      - fun-asr-flash-8k-realtime-2026-01-28
      - fun-asr-realtime-2026-02-28
      - fun-music-preview
      - qwen-audio-3.0-asr-flash
      - qwen-audio-3.0-asr-flash-filetrans
      - qwen-audio-3.0-asr-flash-streaming
      - qwen-audio-3.0-realtime-flash
      - qwen-audio-3.0-realtime-plus
      - qwen-audio-3.0-tts-flash
      - qwen-audio-3.0-tts-plus
      - aitryon
      - aitryon-parsing-v1
      - aitryon-plus
      - aitryon-refiner
      - animate-anyone-detect-gen2
      - animate-anyone-gen2
      - animate-anyone-template-gen2
      - avatar-dialog
      - cosyvoice-clone-v1
      - cosyvoice-v1
      - cosyvoice-v2
      - cosyvoice-v3
      - cosyvoice-v3-flash
      - cosyvoice-v3-plus
      - deepseek-r1
      - deepseek-r1-0528
      - deepseek-r1-distill-qwen-14b
      - deepseek-r1-distill-qwen-32b
      - deepseek-r1-distill-qwen-7b
      - deepseek-v3
      - deepseek-v3.1
      - deepseek-v3.2
      - deepseek-v3.2-exp
      - deepseek-v4-flash
      - emo-detect-v1
      - emo-v1
      - emoji-detect-v1
      - emoji-v1
      - facechain-generation
      - fun-asr-2025-08-25
      - fun-asr-2025-11-07
      - fun-asr-mtl
      - fun-asr-mtl-2025-08-25
      - fun-asr-mtl-realtime
      - fun-asr-mtl-realtime-2025-12-10
      - fun-asr-realtime-2025-09-15
      - fun-asr-realtime-2025-11-07
      - glm-4.5
      - glm-4.5-air
      - glm-4.6
      - glm-4.7
      - glm-5
      - glm-5.1
      - glm-5.2
      - gte-rerank-v2
      - gui-plus-2026-02-26
      - gummy-chat-v1
      - gummy-realtime-v1
      - image-out-painting
      - kimi-k2-thinking
      - kimi-k2.5
      - kimi-k2.6
      - liveportrait
      - liveportrait-detect
      - MiniMax-M2.1
      - Moonshot-Kimi-K2-Instruct
      - multimodal-embedding-v1
      - opennlu-v1
      - paraformer-8k-lite-v1
      - paraformer-8k-v1
      - paraformer-mtl-v1
      - paraformer-realtime-8k-v1
      - paraformer-realtime-v1
      - paraformer-v1
      - qvq-72b-preview
      - qvq-max
      - qvq-max-2025-03-25
      - qvq-max-2025-05-15
      - qvq-max-latest
      - qvq-plus
      - qvq-plus-2025-05-15
      - qvq-plus-latest
      - qwen-coder-plus
      - qwen-coder-plus-1106
      - qwen-coder-plus-latest
      - qwen-coder-turbo
      - qwen-coder-turbo-0919
      - qwen-coder-turbo-latest
      - qwen-flash
      - qwen-flash-2025-07-28
      - qwen-image
      - qwen-image-2.0
      - qwen-image-2.0-2026-03-03
      - qwen-image-2.0-pro
      - qwen-image-2.0-pro-2026-03-03
      - qwen-image-2.0-pro-2026-04-22
      - qwen-image-2.0-pro-2026-06-22
      - qwen-image-edit-max-2026-01-16
      - qwen-image-edit-plus-2025-10-30
      - qwen-image-edit-plus-2025-12-01
      - qwen-image-edit-plus-2025-12-15
      - qwen-image-max-2025-12-30
      - qwen-image-plus-2026-01-09
      - qwen-long
      - qwen-long-2025-01-25
      - qwen-long-latest
      - qwen-math-plus
      - qwen-math-plus-0816
      - qwen-math-plus-0919
      - qwen-math-plus-latest
      - qwen-math-turbo
      - qwen-math-turbo-0919
      - qwen-math-turbo-latest
      - qwen-max
      - qwen-max-0403
      - qwen-max-0428
      - qwen-max-0919
      - qwen-max-1201
      - qwen-max-2025-01-25
      - qwen-max-latest
      - qwen-mt-turbo
      - qwen-omni-turbo
      - qwen-omni-turbo-2025-01-19
      - qwen-omni-turbo-2025-03-26
      - qwen-omni-turbo-latest
      - qwen-omni-turbo-realtime
      - qwen-omni-turbo-realtime-2025-05-08
      - qwen-omni-turbo-realtime-latest
      - qwen-plus
      - qwen-plus-0112
      - qwen-plus-0723
      - qwen-plus-0806
      - qwen-plus-0919
      - qwen-plus-1125
      - qwen-plus-1127
      - qwen-plus-1220
      - qwen-plus-2025-01-25
      - qwen-plus-2025-04-28
      - qwen-plus-2025-07-14
      - qwen-plus-2025-07-28
      - qwen-plus-2025-09-11
      - qwen-plus-2025-12-01
      - qwen-plus-latest
      - qwen-tts
      - qwen-tts-2025-04-10
      - qwen-tts-2025-05-22
      - qwen-tts-latest
      - qwen-tts-realtime
      - qwen-tts-realtime-2025-07-15
      - qwen-tts-realtime-latest
      - qwen-tts-vc-realtime-2025-08-20
      - qwen-turbo
      - qwen-turbo-0624
      - qwen-turbo-0919
      - qwen-turbo-1101
      - qwen-turbo-2025-02-11
      - qwen-turbo-2025-04-28
      - qwen-turbo-2025-07-15
      - qwen-turbo-latest
      - qwen-vl-max
      - qwen-vl-max-0809
      - qwen-vl-max-1030
      - qwen-vl-max-1119
      - qwen-vl-max-1230
      - qwen-vl-max-2025-01-25
      - qwen-vl-max-2025-04-02
      - qwen-vl-max-2025-04-08
      - qwen-vl-max-2025-08-13
      - qwen-vl-ocr-1028
      - qwen-vl-ocr-2025-04-13
      - qwen-vl-ocr-2025-08-28
      - qwen-vl-ocr-2025-11-20
      - qwen-vl-ocr-latest
      - qwen-vl-plus
      - qwen-vl-plus-0102
      - qwen-vl-plus-0809
      - qwen-vl-plus-2025-01-25
      - qwen-vl-plus-2025-05-07
      - qwen-vl-plus-2025-08-15
      - qwen-vl-plus-latest
      - qwen-voice-design
      - qwen1.5-110b-chat
      - qwen1.5-14b-chat
      - qwen1.5-32b-chat
      - qwen1.5-72b-chat
      - qwen1.5-7b-chat
      - qwen2-57b-a14b-instruct
      - qwen2-72b-instruct
      - qwen2-7b-instruct
      - qwen2-vl-72b-instruct
      - qwen2.5-14b-instruct
      - qwen2.5-14b-instruct-1m
      - qwen2.5-32b-instruct
      - qwen2.5-3b-instruct
      - qwen2.5-72b-instruct
      - qwen2.5-7b-instruct
      - qwen2.5-7b-instruct-1m
      - qwen2.5-coder-14b-instruct
      - qwen2.5-coder-32b-instruct
      - qwen2.5-coder-7b-instruct
      - qwen2.5-math-72b-instruct
      - qwen2.5-math-7b-instruct
      - qwen2.5-omni-7b
      - qwen2.5-vl-32b-instruct
      - qwen2.5-vl-3b-instruct
      - qwen2.5-vl-72b-instruct
      - qwen2.5-vl-7b-instruct
      - qwen2.5-vl-embedding
      - qwen3-0.6b
      - qwen3-1.7b
      - qwen3-14b
      - qwen3-235b-a22b
      - qwen3-235b-a22b-instruct-2507
      - qwen3-235b-a22b-thinking-2507
      - qwen3-30b-a3b
      - qwen3-30b-a3b-instruct-2507
      - qwen3-30b-a3b-thinking-2507
      - qwen3-32b
      - qwen3-4b
      - qwen3-8b
      - qwen3-asr-flash-2025-09-08
      - qwen3-asr-flash-filetrans-2025-11-17
      - qwen3-asr-flash-realtime-2025-10-27
      - qwen3-coder-30b-a3b-instruct
      - qwen3-coder-480b-a35b-instruct
      - qwen3-coder-flash
      - qwen3-coder-flash-2025-07-28
      - qwen3-coder-next
      - qwen3-coder-plus
      - qwen3-coder-plus-2025-07-22
      - qwen3-coder-plus-2025-09-23
      - qwen3-livetranslate-flash-2025-12-01
      - qwen3-livetranslate-flash-realtime
      - qwen3-livetranslate-flash-realtime-2025-09-22
      - qwen3-max
      - qwen3-max-2025-09-23
      - qwen3-max-2025-10-30
      - qwen3-max-2026-01-23
      - qwen3-max-preview
      - qwen3-next-80b-a3b-instruct
      - qwen3-next-80b-a3b-thinking
      - qwen3-omni-30b-a3b-captioner
      - qwen3-omni-flash
      - qwen3-omni-flash-2025-09-15
      - qwen3-omni-flash-2025-12-01
      - qwen3-omni-flash-realtime
      - qwen3-omni-flash-realtime-2025-09-15
      - qwen3-omni-flash-realtime-2025-12-01
      - qwen3-tts-flash-2025-09-18
      - qwen3-tts-flash-2025-11-27
      - qwen3-tts-flash-realtime-2025-09-18
      - qwen3-tts-flash-realtime-2025-11-27
      - qwen3-tts-vc-realtime-2025-11-27
      - qwen3-tts-vc-realtime-2026-01-15
      - qwen3-tts-vd-realtime-2025-12-16
      - qwen3-tts-vd-realtime-2026-01-15
      - qwen3-vl-235b-a22b-instruct
      - qwen3-vl-235b-a22b-thinking
      - qwen3-vl-30b-a3b-instruct
      - qwen3-vl-30b-a3b-thinking
      - qwen3-vl-32b-instruct
      - qwen3-vl-32b-thinking
      - qwen3-vl-8b-instruct
      - qwen3-vl-8b-thinking
      - qwen3-vl-flash
      - qwen3-vl-flash-2025-10-15
      - qwen3-vl-flash-2026-01-22
      - qwen3-vl-plus-2025-09-23
      - qwen3-vl-plus-2025-12-19
      - qwen3.5-122b-a10b
      - qwen3.5-27b
      - qwen3.5-35b-a3b
      - qwen3.5-397b-a17b
      - qwen3.5-flash
      - qwen3.5-flash-2026-02-23
      - qwen3.5-plus
      - qwen3.5-plus-2026-02-15
      - qwen3.5-plus-2026-04-20
      - qwen3.6-27b
      - qwen3.6-35b-a3b
      - qwen3.6-flash
      - qwen3.6-flash-2026-04-16
      - qwen3.6-max-preview
      - qwen3.6-plus
      - qwen3.6-plus-2026-04-02
      - qwen3.7-flash-2026-07-15
      - qwen3.7-max-2026-05-17
      - qwen3.7-max-2026-05-20
      - qwen3.7-max-2026-06-08
      - qwen3.7-max-preview
      - qwen3.7-plus-2026-05-26
      - qwq-32b
      - qwq-32b-preview
      - qwq-plus
      - qwq-plus-2025-03-05
      - qwq-plus-latest
      - sensevoice-v1
      - text-embedding-async-v1
      - text-embedding-v1
      - text-embedding-v2
      - text-embedding-v3
      - wan2.2-animate-mix
      - wan2.2-animate-move
      - wan2.2-i2v-flash
      - wan2.2-i2v-plus
      - wan2.2-kf2v-flash
      - wan2.2-s2v
      - wan2.2-s2v-detect
      - wan2.2-t2i-flash
      - wan2.2-t2i-plus
      - wan2.2-t2v-flash
      - wan2.2-t2v-plus
      - wan2.5-i2i-preview
      - wan2.5-i2v-preview
      - wan2.5-t2i-preview
      - wan2.5-t2v-preview
      - wan2.6-i2v
      - wan2.6-i2v-flash
      - wan2.6-image
      - wan2.6-r2v
      - wan2.6-r2v-flash
      - wan2.6-t2i
      - wan2.6-t2v
      - wanx-background-generation-v2
      - wanx-v1
      - wanx2.0-t2i-turbo
      - wanx2.1-i2v-plus
      - wanx2.1-i2v-turbo
      - wanx2.1-imageedit
      - wanx2.1-kf2v-plus
      - wanx2.1-t2i-plus
      - wanx2.1-t2i-turbo
      - wanx2.1-t2v-plus
      - wanx2.1-t2v-turbo
      - wanx2.1-vace-plus
      - wordart-semantic
      - wordart-texture
      - qwen-image-edit
      - qwen-image-edit-max
      - qwen-image-edit-plus
      - qwen-image-max
      - qwen-image-plus
    </Tab>
  </Tabs>
</Accordion>

## 常见问题

### 免费额度用完后会发生什么？

**此前已开通但未完成实名认证的用户**：可继续使用已有免费额度，额度用完后无法继续调用。完成实名认证并充值后可继续按量付费。新用户需先完成实名认证才能开通平台并获得免费额度。

**已认证用户**：

- 若已开启[免费额度用尽即停](#免费额度用尽即停)，免费额度用完后无法继续调用，需要关闭该功能方可继续按量付费。
- 若未开启[免费额度用尽即停](#免费额度用尽即停)，正在进行的模型调用不会中断。超出免费额度的 token 将按[模型调用计费](/developer-guides/getting-started/pricing)中的输入/输出费用计费，费用按量自动扣除，可能导致欠费。

账户欠费时，只有产生欠费的服务会被停止——即使该服务仍有免费额度也无法调用；其他服务不受影响。

调用模型前，请检查免费额度并设置[消费告警](/resources/bill-query#设置消费告警)。

### 为什么产生了费用？

**可能的原因**：

- 使用了没有免费额度的模型。例如：qwen3.7-max、qwen3.7-max-2026-06-08 和 qwen3.7-max-2026-05-20 的免费额度是分开的。
- 免费额度不可抵扣[批量调用](/developer-guides/text-generation/batch)的费用。
- 免费额度数据存在分钟级延迟。页面可能显示有剩余额度，但实际已用完，从而产生费用。稍后再次查看以获取最新数据。

可在[按量付费](/resources/bill-query)页面确认费用明细。

### 如何避免产生费用？

免费额度用完后，费用会自动从账户余额中扣除。管理费用风险的方法：

- **删除 API Key**：前往千问AI平台 [API Key](https://platform.qianwenai.com/home/api-keys) 页面删除已创建的 API Key。删除后将无法通过 API 调用模型，从而避免继续产生费用。
- **设置余额预警**：配置[余额预警](https://platform.qianwenai.com/home/billing/overview)。当余额低于预警值时，您将收到短信或邮件通知。

### 有剩余额度，为什么调用失败？

账户可能存在欠费。欠费只影响产生欠费的服务：该服务下的模型调用会被拒绝，即使仍有免费额度；其他服务不受影响。

### 为什么看不到免费额度和有效期？

如果**免费额度**列显示**无免费额度**或该区域未显示，可能是以下原因之一：

- **免费额度已到期或耗尽**：免费额度有效期为 90 天，从开通千问AI平台账号、模型发布或模型申请通过之日起计算（以较晚者为准），到期或耗尽后将不再显示，继续调用模型将产生费用。
- **该模型不提供免费额度**：部分模型不参与新人免费额度发放，具体以[权益](https://platform.qianwenai.com/home/benefits)页面显示为准。

### 使用哪种 API Key 才能消耗免费额度？

API Key 本身不绑定特定模型，同一个 API Key 可调用所有模型，无需为使用免费额度单独创建新的 API Key。

实时调用时，系统将自动优先使用免费额度抵扣，无需手动设置。按消耗优先级依次为：免费额度 > 资源包 > 按量付费。

<Note>
  使用 Token Plan 专属 API Key 调用模型，将直接消耗 Token Plan 的 Credits 额度，不消耗免费额度，也不会转为按量付费。如需使用免费额度，请改用 API Keys 页面**按量付费**区域中的 API Key。
</Note>
