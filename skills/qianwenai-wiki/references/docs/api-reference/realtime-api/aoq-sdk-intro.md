> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# AOQ SDK 简介

> AOQ SDK 面向实时多模态场景，帮助开发者基于千问 Realtime API 快速搭建实时交互应用。

以下实时模型的媒体类型和配置请参见对应的 AOQ 接入文档：

- [Qwen-Omni-Realtime](/api-reference/real-time-multimodal/aoq-access)
- [Qwen-Audio-Realtime](/api-reference/qwen-audio-realtime/aoq-access)
- [Qwen-LiveTranslate-Realtime](/api-reference/speech-translation/livetranslate-realtime/aoq-access)

Qwen-Audio-Realtime 不支持视频输入或输出。

## 各平台 API

- [Windows](/api-reference/realtime-api/windows-sdk)
- [macOS](/api-reference/realtime-api/macos-sdk)
- [Electron](/api-reference/realtime-api/electron-sdk)
- [Linux C++](/api-reference/realtime-api/linux-cpp-sdk)
- [Linux Python](/api-reference/realtime-api/linux-python-sdk)
- [Android](/api-reference/realtime-api/android-sdk)
- [iOS](/api-reference/realtime-api/ios-sdk)
- [HarmonyOS](/api-reference/realtime-api/harmonyos-sdk)
- [Web](/api-reference/realtime-api/web-sdk)

其他能力说明请参见[功能参考](/api-reference/realtime-api/aoq-sdk-function)。

## API设计与回调机制

AOQ SDK 采用声明式 API 设计：您只需通过 API 设置期望的目标状态，SDK 会自动判断当前状态并在适当时机完成切换，同时通过回调实时反馈执行进度。无需关心具体的调用时机，也无需重复调用。

## 异常处理机制

AOQ SDK 在遇到异常时会自动尝试恢复，仅在无法自行恢复时才通过回调通知开发者介入处理。无法恢复的错误主要分为两类：物理限制（如网络中断、音视频设备故障、CPU 或内存不足）和外部因素（如 Token 无效）。

## 下载指南

AOQ SDK 由千问AI平台提供，请通过官网下载，详情请参见[SDK下载](/api-reference/realtime-api/sdk-download)。
