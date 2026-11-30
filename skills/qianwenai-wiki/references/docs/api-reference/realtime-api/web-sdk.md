> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# AOQ Web SDK API 参考

> AOQ Web SDK 支持在浏览器中进行实时音视频和数据交互。本文介绍引擎管理、音视频采集与播放、数据消息和事件回调等 API。

## 安装 SDK

AOQ Web SDK 通过 WebTransport（HTTP/3 / QUIC）连接服务端，并在 Worker 中收发音频、视频和数据消息。使用 SDK 需要支持 WebTransport 的浏览器及 HTTPS 安全上下文，可通过 `AoqClientEngine.isAoqSupported()` 检查浏览器的基础能力。

通过 npm 安装 SDK：

```bash
npm install aoq-web-sdk@1.0.1-60040320
```

也可以在[SDK 下载](/api-reference/realtime-api/sdk-download#sdkdl-h2-aoq-web)页面下载安装包，并在项目目录中执行以下命令。将安装包路径替换为实际路径。

```bash
npm install ./aoq-web-sdk-1.0.1-60040320.tgz
```

## 接口目录

### 引擎生命周期

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "32%" }} />

    <col style={{ width: "68%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        接口
      </th>

      <th style={{ verticalAlign: "top" }}>
        简介
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        [createEngine](#createengine)
      </td>

      <td style={{ verticalAlign: "top" }}>
        创建引擎实例（单例）
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [createAoqClientEngine](#createaoqclientengine)
      </td>

      <td style={{ verticalAlign: "top" }}>
        等价的具名便捷工厂
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [destroy](#destroy)
      </td>

      <td style={{ verticalAlign: "top" }}>
        销毁引擎实例
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [getVersion](#getversion)
      </td>

      <td style={{ verticalAlign: "top" }}>
        获取 SDK 版本号
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [isAoqSupported](#isaoqsupported)
      </td>

      <td style={{ verticalAlign: "top" }}>
        检查浏览器能力
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [connect](#connect)
      </td>

      <td style={{ verticalAlign: "top" }}>
        发起连接
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [disconnect](#disconnect)
      </td>

      <td style={{ verticalAlign: "top" }}>
        断开连接
      </td>
    </tr>
  </tbody>
</table>

### 音频设备管理

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "32%" }} />

    <col style={{ width: "68%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        接口
      </th>

      <th style={{ verticalAlign: "top" }}>
        简介
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        [startAudioCapture](#startaudiocapture)
      </td>

      <td style={{ verticalAlign: "top" }}>
        启动音频采集
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [stopAudioCapture](#stopaudiocapture)
      </td>

      <td style={{ verticalAlign: "top" }}>
        停止音频采集
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [muteAudioCapture](#muteaudiocapture)
      </td>

      <td style={{ verticalAlign: "top" }}>
        采集静音
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [startAudioPlayer](#startaudioplayer)
      </td>

      <td style={{ verticalAlign: "top" }}>
        启动音频播放
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [stopAudioPlayer](#stopaudioplayer)
      </td>

      <td style={{ verticalAlign: "top" }}>
        停止音频播放
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [pauseAudioPlayer](#pauseaudioplayer)
      </td>

      <td style={{ verticalAlign: "top" }}>
        暂停播放（带淡出）
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [resumeAudioPlayer](#resumeaudioplayer)
      </td>

      <td style={{ verticalAlign: "top" }}>
        恢复播放（默认淡入）
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [interruptAudioPlayer](#interruptaudioplayer)
      </td>

      <td style={{ verticalAlign: "top" }}>
        打断播放
      </td>
    </tr>
  </tbody>
</table>

### 音频编码配置

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "32%" }} />

    <col style={{ width: "68%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        接口
      </th>

      <th style={{ verticalAlign: "top" }}>
        简介
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        [setAudioEncoderConfig](#setaudioencoderconfig)
      </td>

      <td style={{ verticalAlign: "top" }}>
        设置音频编码配置
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [setAudioDecoderConfig](#setaudiodecoderconfig)
      </td>

      <td style={{ verticalAlign: "top" }}>
        设置音频解码配置
      </td>
    </tr>
  </tbody>
</table>

### 本地音量提示

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "32%" }} />

    <col style={{ width: "68%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        接口
      </th>

      <th style={{ verticalAlign: "top" }}>
        简介
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        [enableLocalAudioVolumeIndication](#enablelocalaudiovolumeindication)
      </td>

      <td style={{ verticalAlign: "top" }}>
        开启本地音量提示
      </td>
    </tr>
  </tbody>
</table>

### 视频设备管理

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "32%" }} />

    <col style={{ width: "68%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        接口
      </th>

      <th style={{ verticalAlign: "top" }}>
        简介
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        [startVideoCapture](#startvideocapture)
      </td>

      <td style={{ verticalAlign: "top" }}>
        启动视频采集
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [getCameras](#getcameras)
      </td>

      <td style={{ verticalAlign: "top" }}>
        枚举摄像头
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [switchCamera](#switchcamera)
      </td>

      <td style={{ verticalAlign: "top" }}>
        按方向偏好或设备 ID 切换摄像头
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [stopVideoCapture](#stopvideocapture)
      </td>

      <td style={{ verticalAlign: "top" }}>
        停止视频采集
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [setLocalView](#setlocalview)
      </td>

      <td style={{ verticalAlign: "top" }}>
        设置本地视频渲染容器
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [setRemoteView](#setremoteview)
      </td>

      <td style={{ verticalAlign: "top" }}>
        设置远端视频渲染容器
      </td>
    </tr>
  </tbody>
</table>

### 视频编码配置

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "32%" }} />

    <col style={{ width: "68%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        接口
      </th>

      <th style={{ verticalAlign: "top" }}>
        简介
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        [setVideoEncoderConfig](#setvideoencoderconfig)
      </td>

      <td style={{ verticalAlign: "top" }}>
        设置视频编码配置
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [setVideoDecoderConfig](#setvideodecoderconfig)
      </td>

      <td style={{ verticalAlign: "top" }}>
        设置视频解码配置
      </td>
    </tr>
  </tbody>
</table>

### 媒体流发送控制

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "32%" }} />

    <col style={{ width: "68%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        接口
      </th>

      <th style={{ verticalAlign: "top" }}>
        简介
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        [enableSendMediaStream](#enablesendmediastream)
      </td>

      <td style={{ verticalAlign: "top" }}>
        启用/禁用媒体流发送
      </td>
    </tr>
  </tbody>
</table>

### 实时消息

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "32%" }} />

    <col style={{ width: "68%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        接口
      </th>

      <th style={{ verticalAlign: "top" }}>
        简介
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        [sendDataMsg](#senddatamsg)
      </td>

      <td style={{ verticalAlign: "top" }}>
        发送数据消息
      </td>
    </tr>
  </tbody>
</table>

### 事件回调

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "32%" }} />

    <col style={{ width: "68%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        接口
      </th>

      <th style={{ verticalAlign: "top" }}>
        简介
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        [onError](#onerror)
      </td>

      <td style={{ verticalAlign: "top" }}>
        错误回调
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [onWarning](#onwarning)
      </td>

      <td style={{ verticalAlign: "top" }}>
        警告回调
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [onConnectionStatusChange](#onconnectionstatuschange)
      </td>

      <td style={{ verticalAlign: "top" }}>
        连接状态变化
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [onStats](#onstats)
      </td>

      <td style={{ verticalAlign: "top" }}>
        统计信息
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [onAudioDeviceStateChanged](#onaudiodevicestatechanged)
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频设备状态变化
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [onAudioDeviceRouteChanged](#onaudiodeviceroutechanged)
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频路由变化
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [onAudioFileState](#onaudiofilestate)
      </td>

      <td style={{ verticalAlign: "top" }}>
        预留音频文件状态，当前不触发
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [onLocalAudioVolumeIndication](#onlocalaudiovolumeindication)
      </td>

      <td style={{ verticalAlign: "top" }}>
        本地音量提示
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [onVideoDeviceStateChanged](#onvideodevicestatechanged)
      </td>

      <td style={{ verticalAlign: "top" }}>
        视频设备状态变化
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        [onDataMsg](#ondatamsg)
      </td>

      <td style={{ verticalAlign: "top" }}>
        数据消息
      </td>
    </tr>
  </tbody>
</table>

---

## 接口详情

### 引擎生命周期

#### createEngine

创建引擎实例。采用单例模式，重复调用返回已有实例。

```typescript
static createEngine(config: AoqCreateConfig): AoqClientEngine | null
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `config`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqCreateConfig`
      </td>

      <td style={{ verticalAlign: "top" }}>
        引擎创建配置
      </td>
    </tr>
  </tbody>
</table>

返回值：成功返回 `AoqClientEngine` 实例，失败返回 `null`。

引擎为单例，若已存在已初始化的实例则直接返回该实例，不会重新应用配置。销毁后可重新创建。

#### createAoqClientEngine

从包入口具名导入的便捷工厂，等价于 `AoqClientEngine.createEngine(config)`，不是实例方法，也不需要二次初始化。

```typescript
function createAoqClientEngine(config: AoqCreateConfig): AoqClientEngine | null
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `config`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqCreateConfig`
      </td>

      <td style={{ verticalAlign: "top" }}>
        必传，可传 `{}`；重复创建不重新应用配置
      </td>
    </tr>
  </tbody>
</table>

返回值：成功返回单例引擎，失败返回 `null`。

```typescript
import { createAoqClientEngine } from 'aoq-web-sdk';

const engine = createAoqClientEngine({});
if (!engine) throw new Error('创建引擎失败');
```

#### destroy

销毁引擎实例，发起资源释放并移除全部事件监听。

```typescript
static destroy(): number
```

返回值：`0` 表示成功，`AoqECStateInvalid(2)` 表示当前无实例。

销毁接口同步返回；日志保存、可选 dump 导出等异步收尾在后台执行，不代表返回时所有任务已完成。销毁后需重新调用 `createEngine` 才能继续使用 SDK，旧实例不可继续调用。

#### getVersion

获取 SDK 版本号。

```typescript
static getVersion(): string
```

返回值：当前安装包的版本号字符串，与该包的版本一致；不返回文档修订号或源码提交号。

#### isAoqSupported

检查当前浏览器环境是否具备使用 AOQ 连接的基础能力。

```typescript
static isAoqSupported(): Promise<AoqSupportResult>
```

返回值：`Promise<AoqSupportResult>`，包含是否支持及缺失能力列表。

返回 `supported: true` 不代表连接或音视频通话一定成功；不检查网络可达性、服务端配置、鉴权、设备授权及具体媒体配置的可用性。检测在 Worker 内执行 WebTransport 能力探测，超时为 5 秒。

#### connect

发起与服务端的连接。

```typescript
connect(config: AoqConnectConfig): number
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `config`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqConnectConfig`
      </td>

      <td style={{ verticalAlign: "top" }}>
        连接鉴权配置，包含 token、会话 ID、接入点等
      </td>
    </tr>
  </tbody>
</table>

返回值：`0` 表示调用成功。

在创建引擎、注册事件及编解码配置完成后调用，正常从 `Disconnected` 发起；`Failed` 状态允许重新发起，其他状态返回 `AoqECStateInvalid(2)`。不合法的 Track/媒体配置、连接参数，或选用 Opus 但缺少所需 WebCodecs 能力，均可返回 `AoqECParamInvalid(1)`；Network Worker 不可用返回 `AoqECStateInvalid(2)`。

返回 0 仅表示连接请求已受理。连接结果通过 `onConnectionStatusChange` 异步通知，`Connected` 表示 MEDIA\_SETUP 完成且媒体轨道已绑定，不等于模型业务就绪；业务侧仍需按模型数据协议配置会话并确认就绪，再启用音视频发送。

#### disconnect

断开与服务端的连接。

```typescript
disconnect(): number
```

返回值：`0` 表示调用成功。

断开结果通过 `onConnectionStatusChange` 事件通知，等待 `AoqConnectionStatusDisconnected` 后再修改编解码配置并重新连接。已断开时调用返回 `AoqECStateInvalid(2)`。断开不替代设备停止，结束通话还应调用对应采集/播放停止接口。

---

### 音频设备管理

#### startAudioCapture

启动音频采集（麦克风），异步请求设备权限。

```typescript
startAudioCapture(config: AoqAudioCaptureConfig): Promise<number>
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `config`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqAudioCaptureConfig`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频采集配置
      </td>
    </tr>
  </tbody>
</table>

返回值：`Promise<number>`，`0` 表示成功。

首次使用或权限未授予时可能触发浏览器麦克风授权弹窗。采集状态变化通过 `onAudioDeviceStateChanged` 事件通知。

网络拥塞时，上行音频在发送队列中等待达到约 100 ms 即被丢弃，以避免延迟累积；已开始发送的音频不撤回，该值不代表端到端延迟上限。

#### stopAudioCapture

停止音频采集。

```typescript
stopAudioCapture(): number
```

返回值：`0` 表示成功。

设备尚未启动或已停止时返回 `AoqECStateInvalid(2)`。

#### muteAudioCapture

静音或取消静音音频采集。静音后继续采集但发送静音帧。

```typescript
muteAudioCapture(mute: boolean): number
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `mute`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `boolean`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `true` 静音，`false` 取消静音
      </td>
    </tr>
  </tbody>
</table>

返回值：`0` 表示成功。

#### startAudioPlayer

启动音频播放器，异步初始化音频输出设备。

```typescript
startAudioPlayer(config: AoqAudioPlaybackConfig): Promise<number>
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `config`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqAudioPlaybackConfig`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频播放配置
      </td>
    </tr>
  </tbody>
</table>

返回值：`Promise<number>`，`0` 表示成功。

播放状态变化通过 `onAudioDeviceStateChanged` 事件通知。

应从用户点击事件调用并处理自动播放限制；播放器正在启动或已启动时重复调用返回 `AoqECStateInvalid(2)`。

Realtime 模式（音频下行 `trackMode` 为 Stream）下，播放器启动前收到的音频会被持续消费而不积压；每次启动（含首次）都会清除此前的音频，从之后收到的新音频开始播放，不补播启动前的语音。Segment 模式保留尚未播放的内容。

#### stopAudioPlayer

停止音频播放器。

```typescript
stopAudioPlayer(): number
```

返回值：`0` 表示成功。

设备尚未启动或已停止时返回 `AoqECStateInvalid(2)`。

Realtime 模式停止设备输出后，SDK 仍持续消费收到的音频，视频继续播放；再次启动只播放新音频。已有的暂停或打断状态在重新启动后仍然保留。Segment 模式保留尚未播放的内容。

#### pauseAudioPlayer

暂停音频播放，淡出完成后停止输出，后续可调用 `resumeAudioPlayer` 恢复。

```typescript
pauseAudioPlayer(fadeMs: number): number
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `fadeMs`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        淡出时长（ms），按实际设备采样率四舍五入到样本数；0 不执行淡出，负数或非有限值使用 100 ms
      </td>
    </tr>
  </tbody>
</table>

返回值：`0` 表示控制请求已受理，不证明播放器正在播放或淡出已经完成。

Segment 模式冻结未播放内容及读取位置，恢复后从暂停处接续。Realtime 模式丢弃待播音频，暂停期间继续消费收到的音频，恢复后从当前实时位置播放，不补播暂停期间的内容。

#### resumeAudioPlayer

恢复暂停或打断的音频播放，使用默认淡入：Segment 为 2 ms，Realtime 为 100 ms。

```typescript
resumeAudioPlayer(fadeMs: number): number
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `fadeMs`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        保留参数，当前忽略传入时长；恢复使用默认淡入，不能通过传 0 取消
      </td>
    </tr>
  </tbody>
</table>

返回值：`0` 表示控制请求已受理，不证明恢复已经完成。

#### interruptAudioPlayer

打断当前音频播放，淡出完成后丢弃被打断的未播放余量；与 Segment 模式保留余量的暂停不同，之后恢复也不会重新播放已丢弃的部分。

```typescript
interruptAudioPlayer(trackType: AoqTrackType, fadeMs: number): number
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `trackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqTrackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        兼容性参数，建议传 Audio；当前未按此参数区分播放流
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `fadeMs`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        淡出时长（ms），按实际设备采样率四舍五入到样本数；0 不执行淡出，负数或非有限值使用 100 ms
      </td>
    </tr>
  </tbody>
</table>

返回值：`0` 表示控制请求已受理，不证明播放器正在播放或打断已经完成。

打断后，服务端下发新一轮音频时自动恢复播放，也可调用 `resumeAudioPlayer` 恢复。

暂停状态下的打断请求会被忽略，仍可能返回 0；Segment 模式恢复后会继续播放暂停前的余量。不要将“暂停 → 打断”的调用序列当作清空播放队列。

---

### 音频编码配置

#### setAudioEncoderConfig

设置音频编码参数。

```typescript
setAudioEncoderConfig(config: AoqAudioCodecConfig): number
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `config`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqAudioCodecConfig`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频编码配置
      </td>
    </tr>
  </tbody>
</table>

返回值：`0` 表示成功。

必须在 `connect()` 前、引擎处于 `Disconnected` 时调用。连接中或已连接时修改返回 `AoqECStateInvalid(2)`；需先断开并等待 `Disconnected`，再配置及重新连接。

返回 0 表示配置请求已受理；音频格式在建连时再次校验，Opus 还依赖浏览器 WebCodecs 能力。

#### setAudioDecoderConfig

设置音频解码参数。

```typescript
setAudioDecoderConfig(config: AoqAudioCodecConfig): number
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `config`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqAudioCodecConfig`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频解码配置
      </td>
    </tr>
  </tbody>
</table>

返回值：`0` 表示成功。

必须在 `connect()` 前、引擎处于 `Disconnected` 时调用。连接中或已连接时修改返回 `AoqECStateInvalid(2)`。

---

### 本地音量提示

#### enableLocalAudioVolumeIndication

开启或关闭本地采集音量提示。开启后通过 `onLocalAudioVolumeIndication` 事件周期性回调音量信息。

```typescript
enableLocalAudioVolumeIndication(config: AoqAudioVolumeIndicationConfig): number
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `config`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqAudioVolumeIndicationConfig`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音量提示配置
      </td>
    </tr>
  </tbody>
</table>

返回值：`0` 表示成功。

`interval` 设置为 `0` 或负值表示关闭回调。

---

### 视频设备管理

#### startVideoCapture

启动视频采集（摄像头）。

```typescript
startVideoCapture(config: AoqVideoCaptureConfig): number
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `config`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqVideoCaptureConfig`
      </td>

      <td style={{ verticalAlign: "top" }}>
        视频采集配置
      </td>
    </tr>
  </tbody>
</table>

返回值：`0` 表示成功。

返回 0 仅表示异步采集请求已受理，不能据此判定摄像头已开启。实际成功/失败通过 `onVideoDeviceStateChanged` 事件通知。

`cameraPreference` 为摄像头选择偏好，可传方向枚举或设备 ID；省略时由浏览器选择。方向或设备 ID 无法满足时，均允许浏览器选择其他可用摄像头。

#### getCameras

```typescript
getCameras(): Promise<MediaDeviceInfo[]>
```

枚举浏览器可见的 `videoinput`，不打开摄像头或主动申请权限。未授权时设备名称或 ID 可能不完整，授权或设备插拔后可重新枚举；引擎未初始化或枚举失败时 Promise 拒绝。

#### switchCamera

```typescript
switchCamera(cameraPreference?: AoqCameraDirection | string): number
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "22%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "43%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        必填
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `cameraPreference`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqCameraDirection | string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        方向或设备 ID 偏好；省略时清除先前偏好，重新由浏览器选择
      </td>
    </tr>
  </tbody>
</table>

方向和设备 ID 使用 ideal 约束，无法满足时允许回退到其他可用摄像头。返回 0 只表示受理，状态通过 `onVideoDeviceStateChanged` 通知，失败原因通过 `onError` 报告。未采集、正在启动或正在切换时返回 `AoqECStateInvalid(2)`；非法方向或空白 ID 返回 `AoqECParamInvalid(1)`。

切换先释放旧设备，再打开目标并等待首帧，若旧采集向 Worker 转移过摄像头轨道（包括随后回退到主线程的情况），打开设备前会等待释放确认，最多等待 2 秒；确认超时则报告失败，不继续打开目标或恢复设备。每次尝试最多 15 秒。失败后尝试以原设备为偏好恢复采集一次，恢复成功仍报告本次切换失败。成功通知 `CaptureStarted(reason=0)`；失败但已恢复采集通知 `CaptureStarted(reason=失败码)`；无法恢复通知 `CaptureFail(reason=失败码)`。显式目标已满足时异步通知 `CaptureStarted`，不重开设备。状态回调不提供实际设备 ID，不能把请求偏好当作实际设备。切换不改变发送开关、编码配置和预览绑定；停止采集可取消切换，销毁后不再回调。

切换可能短暂中断画面；采集时间线保持连续，但不保证硬件级音画同步。实际设备由浏览器选择，业务 UI 不应将请求偏好直接显示为已选设备。

#### stopVideoCapture

停止视频采集。

```typescript
stopVideoCapture(): number
```

返回值：`0` 表示成功。

设备尚未启动或已停止时返回 `AoqECStateInvalid(2)`。

#### setLocalView

设置本地视频渲染容器。SDK 会在指定容器内创建渲染元素。

```typescript
setLocalView(trackType: AoqTrackType, canvas: AoqVideoCanvas | null): number
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `trackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqTrackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        仅支持 AoqTrackTypeVideo，其他类型返回 AoqECUnSupport(3)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `canvas`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqVideoCanvas | null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        渲染容器配置，传 `null` 解除绑定
      </td>
    </tr>
  </tbody>
</table>

返回值：`0` 表示成功。

容器元素应具有明确尺寸，SDK 在容器内部创建实际渲染元素。

使用尺寸明确的普通 DOM 容器（例如 div），不能直接传入 video、audio、canvas、img 或空元素。容器无效、id 不存在或 renderMode 非法时返回 AoqECParamInvalid(1)，保留原绑定；返回 0 仅表示绑定受理，不保证已经渲染首帧。

#### setRemoteView

设置远端视频渲染容器。SDK 会在指定容器内创建渲染元素。

```typescript
setRemoteView(trackType: AoqTrackType, canvas: AoqVideoCanvas | null): number
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `trackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqTrackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        仅支持 AoqTrackTypeVideo，其他类型返回 AoqECUnSupport(3)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `canvas`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqVideoCanvas | null`
      </td>

      <td style={{ verticalAlign: "top" }}>
        渲染容器配置，传 `null` 解除绑定
      </td>
    </tr>
  </tbody>
</table>

返回值：`0` 表示成功。

使用尺寸明确的普通 DOM 容器（例如 div），不能直接传入 video、audio、canvas、img 或空元素。容器无效、id 不存在或 renderMode 非法时返回 AoqECParamInvalid(1)，保留原绑定；返回 0 仅表示绑定受理，不保证已经渲染首帧。

---

### 视频编码配置

#### setVideoEncoderConfig

设置视频编码参数。

```typescript
setVideoEncoderConfig(config: AoqVideoCodecConfig): number
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `config`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqVideoCodecConfig`
      </td>

      <td style={{ verticalAlign: "top" }}>
        视频编码配置
      </td>
    </tr>
  </tbody>
</table>

返回值：`0` 表示成功。

必须在引擎处于 `Disconnected` 时调用，连接中或已连接时返回 `AoqECStateInvalid(2)`。建议在首次连接及视频采集前完成配置；配置合并缓存用于后续建流，不立即重配已有采集或编码器。

#### setVideoDecoderConfig

设置视频解码参数。

```typescript
setVideoDecoderConfig(config: AoqVideoCodecConfig): number
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `config`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqVideoCodecConfig`
      </td>

      <td style={{ verticalAlign: "top" }}>
        视频解码配置
      </td>
    </tr>
  </tbody>
</table>

返回值：`0` 表示成功。

必须在 `connect()` 前、引擎处于 `Disconnected` 时调用。连接中或已连接时修改返回 `AoqECStateInvalid(2)`。

---

### 媒体流发送控制

#### enableSendMediaStream

启用或禁用音频或视频 Track 的媒体流发送。

```typescript
enableSendMediaStream(trackType: AoqTrackType, enable: boolean): number
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `trackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqTrackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        媒体 track 类型
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `enable`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `boolean`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `true` 启用发送，`false` 禁用发送
      </td>
    </tr>
  </tbody>
</table>

返回值：`0` 表示成功。

当前仅控制 Audio / Video，不能控制 Data 发送；其他 Track 值即使返回 0 也不代表生效。停发不关闭采集设备；需要关闭设备时调用相应 `stop...Capture()`。

---

### 实时消息

#### sendDataMsg

发送以 `Uint8Array` 承载的 UTF-8 文本消息到远端，可用于业务 JSON。当前 WT 通路不支持任意二进制载荷，也不能用此接口发送 SDK 内部控制消息。

```typescript
sendDataMsg(msg: AoqDataMsg): number
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `msg`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqDataMsg`
      </td>

      <td style={{ verticalAlign: "top" }}>
        消息对象，`msg.data` 为非空 UTF-8 编码字节
      </td>
    </tr>
  </tbody>
</table>

返回值：`0` 表示成功。

需已连接且媒体轨道就绪、`publishTracks` 包含 Data，消息不能为空。缺少消息对象或 `msg.data` 不是 `Uint8Array` 时返回 `AoqECParamInvalid(1)`；未就绪返回 `AoqECStateInvalid(2)`；发送流未激活或消息为空时当前实现返回 `-1`。返回 0 仅表示本地受理，UTF-8 校验或后续发送仍可能通过 `onError` 报告失败，不代表远端确认收到。

`msg.data` 的底层 `ArrayBuffer` 可能被转移并失效，包括共享该缓冲区的其他视图；需要保留原数据时传入 `data.slice()` 的副本。不要在前端消息或日志中发送 API Key、临时凭证等敏感信息。

```typescript
const data = new TextEncoder().encode(JSON.stringify({ type: 'user_message', text: '你好' }));
const code = engine.sendDataMsg({ data });
if (code !== 0) console.error('消息未受理', code);
```

示例 JSON 仅用于展示编码方式，实际字段和业务就绪流程应遵循所用模型的数据消息协议。

---

### 事件回调 <span id="web-events" />

事件通过 `engine.on('eventName', callback)` 订阅，`engine.once(...)` 仅监听一次，`engine.off('eventName', callback)` 取消相同函数引用的监听；销毁引擎会移除全部监听。应在连接或启动设备前注册，并保持回调轻量。

```typescript
import { AoqConnectionStatus } from 'aoq-web-sdk';

const handleStatus = (status: AoqConnectionStatus) => console.log('连接状态', status);
engine.on('onConnectionStatusChange', handleStatus);
engine.off('onConnectionStatusChange', handleStatus);
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        事件名
      </th>

      <th style={{ verticalAlign: "top" }}>
        回调签名
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `onError`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `(code: number, message: string) => void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        错误回调
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `onWarning`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `(code: number, message: string) => void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        警告回调
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `onConnectionStatusChange`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `(status: AoqConnectionStatus) => void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        连接状态变化
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `onStats`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `(stats: AoqStats) => void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        统计信息
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `onAudioDeviceStateChanged`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `(state: AoqAudioDeviceState) => void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频设备状态变化
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `onAudioDeviceRouteChanged`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `(routeType: AoqAudioDeviceRouteType) => void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频路由变化
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `onAudioFileState`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `(state: AoqAudioFileState) => void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        预留，当前门面未触发
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `onLocalAudioVolumeIndication`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `(volume: AoqAudioVolume) => void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        本地音量提示
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `onVideoDeviceStateChanged`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `(state: AoqVideoDeviceState) => void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        视频设备状态变化
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `onDataMsg`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `(msg: AoqDataMsg) => void`
      </td>

      <td style={{ verticalAlign: "top" }}>
        数据消息
      </td>
    </tr>
  </tbody>
</table>

#### onError

报告同步返回值之外的异步错误或运行错误。`code` 与 `message` 用于排查问题；收到错误不等于整个连接已终结，应结合连接和设备状态判断。网络错误可能使用通用状态错误码，不应仅按数字推断错误阶段。

```typescript
engine.on('onError', (code: number, message: string) => { /* 在此处理回调 */ });
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `code`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        错误码，参见 `AoqErrorCode` 枚举
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `message`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        错误描述信息
      </td>
    </tr>
  </tbody>
</table>

#### onWarning

引擎警告回调，通知可忽略但需关注的异常情况。

```typescript
engine.on('onWarning', (code: number, message: string) => { /* 在此处理回调 */ });
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `code`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        警告码，参见 `AoqWarningCode` 枚举
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `message`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        警告描述信息
      </td>
    </tr>
  </tbody>
</table>

#### onConnectionStatusChange

连接状态变化回调。

```typescript
engine.on('onConnectionStatusChange', (status: AoqConnectionStatus) => { /* 在此处理回调 */ });
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `status`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqConnectionStatus`
      </td>

      <td style={{ verticalAlign: "top" }}>
        当前连接状态
      </td>
    </tr>
  </tbody>
</table>

#### onStats

连接成功期间约每秒回调一次统计信息；离开 Connected 状态后停止。字段可用性见 [AoqStats](#aoqstats)，不能把占位值当成真实测量。

```typescript
engine.on('onStats', (stats: AoqStats) => { /* 在此处理回调 */ });
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `stats`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqStats`
      </td>

      <td style={{ verticalAlign: "top" }}>
        统计信息对象
      </td>
    </tr>
  </tbody>
</table>

#### onAudioDeviceStateChanged

音频设备（采集/播放）操作状态变化回调。

```typescript
engine.on('onAudioDeviceStateChanged', (state: AoqAudioDeviceState) => { /* 在此处理回调 */ });
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `state`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqAudioDeviceState`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频设备状态
      </td>
    </tr>
  </tbody>
</table>

#### onAudioDeviceRouteChanged

输出设备列表变化时，SDK 根据浏览器设备标签尽力推断路由类型并回调。该事件不是实际输出路由的确认，可能误判或漏报；授权前或设备信息不完整时可能返回默认类型。

```typescript
engine.on('onAudioDeviceRouteChanged', (routeType: AoqAudioDeviceRouteType) => { /* 在此处理回调 */ });
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `routeType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqAudioDeviceRouteType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        根据设备标签推断的路由类型，不能据此确认实际输出设备
      </td>
    </tr>
  </tbody>
</table>

#### onAudioFileState

预留的音频文件状态回调。当前 AoqClientEngine 门面没有文件播放控制方法，也未触发此事件。

```typescript
engine.on('onAudioFileState', (state: AoqAudioFileState) => { /* 在此处理回调 */ });
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `state`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqAudioFileState`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频文件状态
      </td>
    </tr>
  </tbody>
</table>

#### onLocalAudioVolumeIndication

本地采集音量提示回调。需先调用 `enableLocalAudioVolumeIndication` 开启。

```typescript
engine.on('onLocalAudioVolumeIndication', (volume: AoqAudioVolume) => { /* 在此处理回调 */ });
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `volume`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqAudioVolume`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音量信息
      </td>
    </tr>
  </tbody>
</table>

#### onVideoDeviceStateChanged

视频设备采集操作状态变化回调。

```typescript
engine.on('onVideoDeviceStateChanged', (state: AoqVideoDeviceState) => { /* 在此处理回调 */ });
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `state`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqVideoDeviceState`
      </td>

      <td style={{ verticalAlign: "top" }}>
        视频设备状态
      </td>
    </tr>
  </tbody>
</table>

#### onDataMsg

接收远端数据消息回调。

```typescript
engine.on('onDataMsg', (msg: AoqDataMsg) => { /* 使用 msg.data 读取消息数据 */ });
```

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        参数
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `msg`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqDataMsg`
      </td>

      <td style={{ verticalAlign: "top" }}>
        接收的消息对象，使用 `TextDecoder` 读取 `msg.data` 中的 UTF-8 文本
      </td>
    </tr>
  </tbody>
</table>

接收数据消息需在 `subscribeTracks` 中配置 Data；回调参数是对象，不是直接的 `Uint8Array`。业务 JSON 的解析和校验由业务侧完成。

---

## 数据类型与枚举

### 通用类型

#### AoqCreateConfig

引擎创建配置。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "20%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "10%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "35%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        必填
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `workDir`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        保留字段，当前 Web 实现不使用此配置指定存储目录
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `enableDumpAudio`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `boolean`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `false`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是否保存音频调试数据；涉及用户音频，应取得授权并控制访问
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `enableDumpExport`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `boolean`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `false`
      </td>

      <td style={{ verticalAlign: "top" }}>
        仅在 enableDumpAudio=true 时生效；销毁时异步导出 dump ZIP 并清理相应 OPFS 文件
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `maxEncodedVideoFrameBytes`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `194560`（190×1024）
      </td>

      <td style={{ verticalAlign: "top" }}>
        JPEG 单帧目标上限（byte），`0` 关闭；超限自动降质，非法值使用默认值
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `enableDropOversizedVideoFrame`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `boolean`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `false`
      </td>

      <td style={{ verticalAlign: "top" }}>
        最低 JPEG 质量仍超限时是否丢帧；false 时仍可能发送超限帧，上限为 0 时不因此丢帧
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `extras`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        JSON 对象字符串；非法 JSON、非对象或非法远端渲染策略导致 createEngine 返回 null
      </td>
    </tr>
  </tbody>
</table>

可使用的 `extras` 配置：

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "22%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "43%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        JSON 字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `remoteVideoRenderer`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `'auto' | 'video' | 'canvas'`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `'auto'`
      </td>

      <td style={{ verticalAlign: "top" }}>
        远端渲染策略；auto 优先 video，必要时回退 canvas
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `user_specified_enable_av_sync`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `boolean`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `true`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是否启用音画同步；建议使用 JSON 布尔值
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `user_specified_audio_playback_transport`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `'message-port'`
      </td>

      <td style={{ verticalAlign: "top" }}>
        自动选择
      </td>

      <td style={{ verticalAlign: "top" }}>
        指定 MessagePort 播放；省略时按环境自动选择共享内存或 MessagePort
      </td>
    </tr>
  </tbody>
</table>

这些字段不用于修改 HTTP 响应头或开启公共诊断 API。

#### AoqConnectConfig

连接鉴权配置。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "20%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "10%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "35%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        必填
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `token`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        非空客户端临时 token，对应 aoqTokenForClient，不是 API Key
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `sid`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        非空会话 ID，当前取鉴权响应的完整 sid 字符串
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `wtBaseUrl`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        根据 Relay 构造
      </td>

      <td style={{ verticalAlign: "top" }}>
        单路由时优先使用的 HTTPS WT URL，多路由时忽略并按各自主机、端口连接 /aoq
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `signedSid`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是（运行时）
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        完整签名 SID，通常使用鉴权响应的完整 sid；TypeScript 标为可选，当前 WT 仍要求有效值
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `certFingerprint`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string | string[]`
      </td>

      <td style={{ verticalAlign: "top" }}>
        条件必填
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        公共 WT 证书 SHA-256 指纹；未提供独立指纹的路由必须能使用此值
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `workspaceIdHash`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        对应 extraInfo.workspaceIdHash，不能用原始 Workspace ID 代替
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `relayEndpoints`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqRelayEndpoint[]`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        完整接入点列表，至少一项
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `publishTracks`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqTrackParam[]`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        上行 Track 列表，可为空；与 subscribeTracks 不能同时为空
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `subscribeTracks`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqTrackParam[]`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        下行 Track 列表，可为空；同一方向不能重复 Track，当前不支持 Screen
      </td>
    </tr>
  </tbody>
</table>

业务后端应返回完整有效的连接材料，适配层将 `clientRelayEndpoints[].route_index` 映射为 `routeIndex`，不要自行补造 SID、接入地址、路由索引或指纹。

WT 指纹必须对应实际 WebTransport 入口证书。若后端使用 `sha256/<hex>` 格式，适配层需去掉前缀并校验为 64 位十六进制。公共和路由指纹均可为单个字符串或字符串数组；数组每项均须有效，浏览器匹配任一项即可通过。路由非空指纹覆盖公共指纹，空数组视为未配置。SDK 不内置通用指纹，也不提供跳过校验选项。

缺少 `signedSid` 或有效指纹可能在异步连接阶段失败，即使 `connect()` 已返回 0，也应处理状态事件及 `onError`。

#### AoqRelayEndpoint

Relay 接入点。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "20%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "10%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "35%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        必填
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `routeIndex`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是（运行时）
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        唯一的 0..2147483647 整数，初连选择最小索引；TypeScript 标为可选
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `certFingerprint`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string | string[]`
      </td>

      <td style={{ verticalAlign: "top" }}>
        条件必填
      </td>

      <td style={{ verticalAlign: "top" }}>
        公共指纹
      </td>

      <td style={{ verticalAlign: "top" }}>
        当前路由指纹，非空值覆盖公共配置；无公共指纹时必须提供
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `endpoint`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        WT 主机名/IP，不含协议、路径、空白、用户信息或查询串；支持 IPv6
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `port`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        WT 端口，1..65535 的整数
      </td>
    </tr>
  </tbody>
</table>

#### AoqTrackParam

track 属性。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "20%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "10%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "35%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        必填
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `trackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqTrackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        Audio、Video 或 Data；同一方向不可重复，Screen 当前不支持
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `trackMode`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqTrackMode`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频下行为 Segment
      </td>

      <td style={{ verticalAlign: "top" }}>
        仅控制音频下行：PCM / Opus 默认 Segment，显式 Stream 选择 Realtime；音频上行固定 Realtime，上行及视频/数据忽略此字段
      </td>
    </tr>
  </tbody>
</table>

#### AoqSupportResult

浏览器能力检测结果。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "22%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "43%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `supported`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `boolean`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        当前环境是否具备使用 AOQ 连接的基础能力
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `missingFeatures`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqMissingFeature[]`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        已观察到的预检失败项列表，可能包含 `'secure-context'`、`'worker'`、`'web-transport'`
      </td>
    </tr>
  </tbody>
</table>

#### AoqMissingFeature

基础能力预检失败项：`'secure-context' | 'worker' | 'web-transport'`。worker 也可能表示部署策略阻止、启动/执行失败或探测超时，不一定是浏览器缺少 Worker API；失败列表不是全部媒体能力的检测结果。

---

### 音频类型

#### AoqAudioCaptureConfig

音频采集配置。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "20%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "10%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "35%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        必填
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `channel`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `1`
      </td>

      <td style={{ verticalAlign: "top" }}>
        请求采集通道数，支持 1（单声道）/ 2（立体声）；实际可能由设备轨道设置决定
      </td>
    </tr>
  </tbody>
</table>

#### AoqAudioPlaybackConfig

音频播放配置。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "20%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "10%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "35%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        必填
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `channel`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `1`
      </td>

      <td style={{ verticalAlign: "top" }}>
        请求播放通道数，支持 1 / 2；输出采样率使用实际 AudioContext 采样率
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `playOnlyAndIgnoreMute`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `boolean`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `false`
      </td>

      <td style={{ verticalAlign: "top" }}>
        仅播放场景使用；浏览器支持 audioSession 时设为 playback，以避免 iOS 静音开关影响。需要采集麦克风时保持 false；不支持时无法保证忽略静音开关
      </td>
    </tr>
  </tbody>
</table>

#### AoqAudioCodecConfig

音频编解码配置。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "20%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "10%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "35%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        必填
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `trackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqTrackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        保留字段，当前不用于选择音频流
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `codecType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqEncoderType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqEncoderTypeAudioPCM`
      </td>

      <td style={{ verticalAlign: "top" }}>
        支持 PCM / Opus，需与对端协商一致
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `sampleRate`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `48000`
      </td>

      <td style={{ verticalAlign: "top" }}>
        采样率（Hz）；协商支持 8000、12000、16000、24000、32000、44100、48000，具体编码仍需浏览器支持
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `channel`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `1`
      </td>

      <td style={{ verticalAlign: "top" }}>
        声道数，1 或 2
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `bitrate`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `32000`（Opus 编码）
      </td>

      <td style={{ verticalAlign: "top" }}>
        单位 bps，仅 Opus 编码使用；PCM 码率由采样率、声道和位深决定，解码不使用
      </td>
    </tr>
  </tbody>
</table>

#### AoqAudioVolumeIndicationConfig

本地音量提示配置。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "20%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "10%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "35%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        必填
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `interval`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `0`
      </td>

      <td style={{ verticalAlign: "top" }}>
        回调间隔（ms）；\<=0 关闭，正数小于 10 时按 10 处理
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `smooth`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `3`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音量平滑系数，范围 0..10，越大越平滑
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `reportSpeech`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `boolean`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `false`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是否上报语音活动状态（VAD）
      </td>
    </tr>
  </tbody>
</table>

#### AoqAudioVolume

本地音量信息。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "22%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "43%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `volume`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        平滑后的瞬时音量，取值范围 \[0-255]
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `isSpeech`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `boolean`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        可选，语音活动标志，仅 reportSpeech=true 时有意义，调用方应处理缺省值
      </td>
    </tr>
  </tbody>
</table>

#### AoqAudioDeviceState

音频设备状态回调数据。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "22%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "43%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `state`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqAudioDeviceStateCode`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频设备状态码
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `reason`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        原因码，参见 `AoqErrorCode`
      </td>
    </tr>
  </tbody>
</table>

#### AoqAudioFileState

预留的音频文件播放状态结构；当前 Web 不触发对应事件。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "22%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "43%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `fileId`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频文件标识
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `stateCode`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqAudioFileStateCode`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        文件播放状态码
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `errorCode`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        错误码
      </td>
    </tr>
  </tbody>
</table>

---

### 视频类型

#### AoqVideoCaptureConfig

视频采集配置。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "20%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "10%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "35%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        必填
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `width`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `1280`
      </td>

      <td style={{ verticalAlign: "top" }}>
        请求采集宽度（像素，ideal 约束），实际由浏览器/设备决定
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `height`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `720`
      </td>

      <td style={{ verticalAlign: "top" }}>
        请求采集高度（像素，ideal 约束），实际由浏览器/设备决定
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `fps`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `15`
      </td>

      <td style={{ verticalAlign: "top" }}>
        请求采集帧率（ideal 和 max 约束）
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `cameraPreference`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqCameraDirection | string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        浏览器选择
      </td>

      <td style={{ verticalAlign: "top" }}>
        摄像头方向/设备 ID 偏好，使用 ideal 约束，无法满足时允许回退；空白字符串无效
      </td>
    </tr>
  </tbody>
</table>

#### AoqVideoCodecConfig

视频编解码配置。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "20%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "10%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "35%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        必填
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `trackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqTrackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        保留字段，当前不用于选择视频流
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `codecType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqEncoderType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqEncoderTypeVideoH264`
      </td>

      <td style={{ verticalAlign: "top" }}>
        支持 H.264 / JPEG，需与对端协商一致
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `width`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `540`
      </td>

      <td style={{ verticalAlign: "top" }}>
        编码目标宽度/下行协商声明宽度（像素），连接时要求正整数
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `height`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `960`
      </td>

      <td style={{ verticalAlign: "top" }}>
        编码目标高度/下行协商声明高度（像素），连接时要求正整数
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `fps`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `5`
      </td>

      <td style={{ verticalAlign: "top" }}>
        编码帧率/下行协商声明帧率，连接时要求正整数
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `bitrate`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `500000`（编码）
      </td>

      <td style={{ verticalAlign: "top" }}>
        编码目标码率（bps），需为正数，解码不使用
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `minBitrate`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `128000`
      </td>

      <td style={{ verticalAlign: "top" }}>
        编码最低目标码率（bps）；缺省或 0 使用 128000，且不超过用户目标；H.264 不因 BWE 预算归零而暂停编码；解码不使用
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `keyframeInterval`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `2`
      </td>

      <td style={{ verticalAlign: "top" }}>
        H.264 关键帧间隔（秒），编码时至少按 1 秒处理；JPEG/解码不使用
      </td>
    </tr>
  </tbody>
</table>

#### AoqVideoCanvas

视频渲染容器配置。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "20%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "10%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "35%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        必填
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `view`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `HTMLElement | string`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        普通容器元素或其 DOM id（不带 `#`）；不能直接使用 video、audio、canvas、img 或空元素
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `renderMode`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqRenderMode`
      </td>

      <td style={{ verticalAlign: "top" }}>
        否
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqRenderModeAuto(0)`
      </td>

      <td style={{ verticalAlign: "top" }}>
        画面适配方式
      </td>
    </tr>
  </tbody>
</table>

本地预览根据实际采集轨道的前置方向自动进行 CSS 镜像，方向未知时不镜像；这不改变编码像素。当前没有独立的镜像或方向配置项。非法替换保留原绑定；传 null 解绑仅移除 SDK 自有渲染节点，保留业务节点。

#### AoqVideoDeviceState

视频设备状态回调数据。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "22%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "43%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `state`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqVideoDeviceStateCode`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        视频设备状态码
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `reason`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        原因码；主动停止为 `0`，Web 轨道非主动结束为 `AoqECVideoDevice(220)`
      </td>
    </tr>
  </tbody>
</table>

---

### 数据消息类型

#### AoqDataMsg

公共 `sendDataMsg` / `onDataMsg` 统一使用的消息结构，不接收直接的字符串或 `Uint8Array` 参数。当前 WT 通路以字节数组承载 UTF-8 文本。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "20%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "10%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "35%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        必填
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `data`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `Uint8Array`
      </td>

      <td style={{ verticalAlign: "top" }}>
        是
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        发送时必须非空且为有效 UTF-8；接收时使用 `msg.data` 读取
      </td>
    </tr>
  </tbody>
</table>

---

### 统计信息类型

#### AoqStats

引擎统计信息汇总。以下字段在类型定义中均为可选，读取时应处理缺省情况。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "22%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "43%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `audioPublishStats`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqAudioPublishStats[]`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频推流统计列表
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `audioSubscribeStats`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqAudioSubscribeStats[]`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频拉流统计列表
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `videoPublishStats`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqVideoPublishStats[]`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        视频推流统计列表
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `videoSubscribeStats`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqVideoSubscribeStats[]`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        视频拉流统计列表
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `dataMsgPublishStats`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqDataMsgPublishStats[]`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        数据消息推流统计列表
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `dataMsgSubscribeStats`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqDataMsgSubscribeStats[]`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        数据消息拉流统计列表
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `networkStats`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqNetworkStats`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        网络统计
      </td>
    </tr>
  </tbody>
</table>

当前 onStats 未填充 dataMsgPublishStats / dataMsgSubscribeStats。音频数组的 bitrate / bytes 使用连接总量，尚非独立音频流量；encodeVolume / playVolume 固定为 0。视频数组的 bitrate / bytes 也固定为 0，仅帧率由视频引擎提供。总流量请读 networkStats，采集音量请使用 onLocalAudioVolumeIndication。

#### AoqAudioPublishStats

音频推流统计。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "22%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "43%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `trackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqTrackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        track 类型
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `bitrate`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        当前取连接总上行业务码率（bps），不是独立音频码率
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `bytes`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        当前取连接总上行业务字节数，不是独立音频累计量
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `encodeVolume`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `0`
      </td>

      <td style={{ verticalAlign: "top" }}>
        当前为占位值，采集音量请使用 onLocalAudioVolumeIndication
      </td>
    </tr>
  </tbody>
</table>

#### AoqAudioSubscribeStats

音频拉流统计。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "22%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "43%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `trackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqTrackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        track 类型
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `bitrate`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        当前取连接总下行业务码率（bps），不是独立音频码率
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `bytes`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        当前取连接总下行业务字节数，不是独立音频累计量
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `playVolume`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `0`
      </td>

      <td style={{ verticalAlign: "top" }}>
        当前为占位值，不能据此判断播放是否静音
      </td>
    </tr>
  </tbody>
</table>

#### AoqVideoPublishStats

视频推流统计。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "22%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "43%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `trackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqTrackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        track 类型
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `bitrate`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `0`
      </td>

      <td style={{ verticalAlign: "top" }}>
        当前未提供分视频码率统计，此值为占位
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `bytes`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `0`
      </td>

      <td style={{ verticalAlign: "top" }}>
        当前未提供分视频字节统计，此值为占位
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `encodeFps`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        编码帧率
      </td>
    </tr>
  </tbody>
</table>

#### AoqVideoSubscribeStats

视频拉流统计。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "22%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "43%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `trackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqTrackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        track 类型
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `bitrate`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `0`
      </td>

      <td style={{ verticalAlign: "top" }}>
        当前未提供分视频码率统计，此值为占位
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `bytes`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `0`
      </td>

      <td style={{ verticalAlign: "top" }}>
        当前未提供分视频字节统计，此值为占位
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `decodeFps`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        解码帧率
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `renderFps`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        渲染帧率
      </td>
    </tr>
  </tbody>
</table>

#### AoqDataMsgPublishStats

数据消息推流统计。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "22%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "43%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `trackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqTrackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        track 类型
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `bitrate`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        当前码率（bps）
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `bytes`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        累计发送字节数
      </td>
    </tr>
  </tbody>
</table>

类型已定义，但当前 onStats 不填充此统计数组。

#### AoqDataMsgSubscribeStats

数据消息拉流统计。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "22%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "43%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `trackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqTrackType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        track 类型
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `bitrate`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        当前码率（bps）
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `bytes`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        累计接收字节数
      </td>
    </tr>
  </tbody>
</table>

类型已定义，但当前 onStats 不填充此统计数组。

#### AoqNetworkStats

网络统计信息。码率为业务载荷 bit/s，累计量为同口径字节，不含探测和传输协议开销。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "22%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "15%" }} />

    <col style={{ width: "43%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        字段
      </th>

      <th style={{ verticalAlign: "top" }}>
        类型
      </th>

      <th style={{ verticalAlign: "top" }}>
        默认值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `sendBitrate`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        上行码率（bps）
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `sendBytes`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        累计上行字节数
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `recvBitrate`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        下行码率（bps）
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `recvBytes`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        累计下行字节数
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `loss`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        可选；上行丢失比例（0–1），优先浏览器 QUIC 观测，否则使用 Relay Datagram 估计；未知时缺省
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `rtt`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        可选；往返时延（ms），未知时缺省
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `bwe`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        可选；Client→Relay 有效应用发送预算（bps），未知或过期时缺省
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `audioReserveBps`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `number`
      </td>

      <td style={{ verticalAlign: "top" }}>
        —
      </td>

      <td style={{ verticalAlign: "top" }}>
        可选；当前编码音频的净载荷预留码率（bps），不包含 RED 冗余和传输协议开销，不等于实际音频流量
      </td>
    </tr>
  </tbody>
</table>

---

### 枚举类型

#### AoqTrackType

track 媒体类型。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        枚举值
      </th>

      <th style={{ verticalAlign: "top" }}>
        值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqTrackTypeAudio`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `0`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqTrackTypeVideo`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `1`
      </td>

      <td style={{ verticalAlign: "top" }}>
        视频
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqTrackTypeData`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `2`
      </td>

      <td style={{ verticalAlign: "top" }}>
        数据消息
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqTrackTypeScreen`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `3`
      </td>

      <td style={{ verticalAlign: "top" }}>
        保留枚举，当前连接流程不支持
      </td>
    </tr>
  </tbody>
</table>

#### AoqTrackMode

音频传输模式。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        枚举值
      </th>

      <th style={{ verticalAlign: "top" }}>
        值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqTrackModeSegment`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `0`
      </td>

      <td style={{ verticalAlign: "top" }}>
        分段模式
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqTrackModeStream`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `1`
      </td>

      <td style={{ verticalAlign: "top" }}>
        实时流模式（realtime）
      </td>
    </tr>
  </tbody>
</table>

#### AoqEncoderType

track 媒体格式。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        枚举值
      </th>

      <th style={{ verticalAlign: "top" }}>
        值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqEncoderTypeUnknown`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `0`
      </td>

      <td style={{ verticalAlign: "top" }}>
        未知
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqEncoderTypeAudioPCM`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `1`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频 PCM
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqEncoderTypeAudioOpus`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `2`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频 Opus
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqEncoderTypeVideoH264`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `3`
      </td>

      <td style={{ verticalAlign: "top" }}>
        视频 H.264
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqEncoderTypeVideoJpeg`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `4`
      </td>

      <td style={{ verticalAlign: "top" }}>
        视频 JPEG
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqEncoderTypeDataText`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `5`
      </td>

      <td style={{ verticalAlign: "top" }}>
        文本数据
      </td>
    </tr>
  </tbody>
</table>

#### AoqConnectionStatus

引擎连接状态。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        枚举值
      </th>

      <th style={{ verticalAlign: "top" }}>
        值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqConnectionStatusDisconnected`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `0`
      </td>

      <td style={{ verticalAlign: "top" }}>
        已断开
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqConnectionStatusConnecting`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `1`
      </td>

      <td style={{ verticalAlign: "top" }}>
        连接中
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqConnectionStatusConnected`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `2`
      </td>

      <td style={{ verticalAlign: "top" }}>
        已连接
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqConnectionStatusFailed`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `3`
      </td>

      <td style={{ verticalAlign: "top" }}>
        连接失败
      </td>
    </tr>
  </tbody>
</table>

#### AoqErrorCode

错误码。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        枚举值
      </th>

      <th style={{ verticalAlign: "top" }}>
        值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECOK`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `0`
      </td>

      <td style={{ verticalAlign: "top" }}>
        成功
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECParamInvalid`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `1`
      </td>

      <td style={{ verticalAlign: "top" }}>
        参数无效
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECStateInvalid`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `2`
      </td>

      <td style={{ verticalAlign: "top" }}>
        状态无效
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECUnSupport`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `3`
      </td>

      <td style={{ verticalAlign: "top" }}>
        当前平台/模式未实现
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECAudio`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `100`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频通用错误
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECAudioExternalBufferFull`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `110`
      </td>

      <td style={{ verticalAlign: "top" }}>
        外部音频缓冲区已满
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECAudioDevice`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `120`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频设备通用错误
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECAudioDeviceRecordingAuthFailed`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `121`
      </td>

      <td style={{ verticalAlign: "top" }}>
        麦克风授权失败
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECAudioDeviceRecordingOccupied`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `122`
      </td>

      <td style={{ verticalAlign: "top" }}>
        麦克风被占用
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECAudioDeviceRecordingBackgroundStart`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `123`
      </td>

      <td style={{ verticalAlign: "top" }}>
        后台启动采集
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECAudioDeviceRecordingStartFail`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `124`
      </td>

      <td style={{ verticalAlign: "top" }}>
        采集启动失败
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECAudioDevicePlayoutOccupied`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `125`
      </td>

      <td style={{ verticalAlign: "top" }}>
        播放设备被占用
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECAudioDevicePlayoutBackgroundStart`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `126`
      </td>

      <td style={{ verticalAlign: "top" }}>
        后台启动播放
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECAudioDevicePlayoutStartFail`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `127`
      </td>

      <td style={{ verticalAlign: "top" }}>
        播放启动失败
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECAudioDeviceEarpieceRequiresVoipMode`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `128`
      </td>

      <td style={{ verticalAlign: "top" }}>
        听筒需要 VoIP 模式
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECVideo`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `200`
      </td>

      <td style={{ verticalAlign: "top" }}>
        视频通用错误
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECVideoExternalBufferFull`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `210`
      </td>

      <td style={{ verticalAlign: "top" }}>
        外部视频缓冲区已满
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECVideoExternalCaptureNotEnabled`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `211`
      </td>

      <td style={{ verticalAlign: "top" }}>
        外部视频采集未启用
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECVideoExternalEncoderNotEnabled`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `212`
      </td>

      <td style={{ verticalAlign: "top" }}>
        外部视频编码器未启用
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECVideoDevice`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `220`
      </td>

      <td style={{ verticalAlign: "top" }}>
        视频设备通用错误
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECVideoDeviceCameraOpenFail`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `221`
      </td>

      <td style={{ verticalAlign: "top" }}>
        摄像头打开失败
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECVideoDeviceCameraAuthFailed`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `222`
      </td>

      <td style={{ verticalAlign: "top" }}>
        摄像头授权失败
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECVideoDeviceCameraOccupied`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `223`
      </td>

      <td style={{ verticalAlign: "top" }}>
        摄像头被占用
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECVideoDeviceCameraRunningError`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `224`
      </td>

      <td style={{ verticalAlign: "top" }}>
        摄像头运行错误
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECVideoCodec`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `230`
      </td>

      <td style={{ verticalAlign: "top" }}>
        视频编解码通用错误
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECVideoCodecEncoderInitFail`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `231`
      </td>

      <td style={{ verticalAlign: "top" }}>
        视频编码器初始化失败
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECVideoRender`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `240`
      </td>

      <td style={{ verticalAlign: "top" }}>
        视频渲染通用错误
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECVideoRenderCreateFail`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `241`
      </td>

      <td style={{ verticalAlign: "top" }}>
        渲染器创建失败
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqECVideoRenderDrawError`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `242`
      </td>

      <td style={{ verticalAlign: "top" }}>
        渲染绘制错误
      </td>
    </tr>
  </tbody>
</table>

#### AoqWarningCode

警告码。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        枚举值
      </th>

      <th style={{ verticalAlign: "top" }}>
        值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqWCOK`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `0`
      </td>

      <td style={{ verticalAlign: "top" }}>
        正常
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqWCAudio`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `100`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频通用警告
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqWCAudioHowling`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `101`
      </td>

      <td style={{ verticalAlign: "top" }}>
        检测到啸叫
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqWCAudioDevice`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `120`
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频设备通用警告
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqWCAudioDeviceMicEnumerateError`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `121`
      </td>

      <td style={{ verticalAlign: "top" }}>
        麦克风枚举错误
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqWCAudioDeviceMicStartTimeout`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `122`
      </td>

      <td style={{ verticalAlign: "top" }}>
        麦克风启动超时
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqWCAudioDeviceRecordingError`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `123`
      </td>

      <td style={{ verticalAlign: "top" }}>
        采集异常
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqWCAudioDeviceSpeakerEnumerateError`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `124`
      </td>

      <td style={{ verticalAlign: "top" }}>
        扬声器枚举错误
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqWCAudioDeviceSpeakerStartTimeout`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `125`
      </td>

      <td style={{ verticalAlign: "top" }}>
        扬声器启动超时
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqWCAudioDevicePlayoutError`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `126`
      </td>

      <td style={{ verticalAlign: "top" }}>
        播放异常
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqWCAudioDeviceSilentMode`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `127`
      </td>

      <td style={{ verticalAlign: "top" }}>
        设备处于静音模式
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqWCVideo`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `200`
      </td>

      <td style={{ verticalAlign: "top" }}>
        视频通用警告
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqWCVideoCameraEnumerateError`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `201`
      </td>

      <td style={{ verticalAlign: "top" }}>
        摄像头枚举错误
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqWCVideoEncoderSwitched`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `202`
      </td>

      <td style={{ verticalAlign: "top" }}>
        视频编码器已切换
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqWCVideoRenderDowngrade`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `203`
      </td>

      <td style={{ verticalAlign: "top" }}>
        渲染降级
      </td>
    </tr>
  </tbody>
</table>

#### AoqAudioDeviceStateCode

音频设备状态码。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        枚举值
      </th>

      <th style={{ verticalAlign: "top" }}>
        值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioDeviceNone`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `0`
      </td>

      <td style={{ verticalAlign: "top" }}>
        无状态
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioDeviceRecordStarting`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `1`
      </td>

      <td style={{ verticalAlign: "top" }}>
        采集启动中
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioDeviceRecordStarted`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `2`
      </td>

      <td style={{ verticalAlign: "top" }}>
        采集已启动
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioDeviceRecordStopping`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `3`
      </td>

      <td style={{ verticalAlign: "top" }}>
        采集停止中
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioDeviceRecordStopped`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `4`
      </td>

      <td style={{ verticalAlign: "top" }}>
        采集已停止
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioDeviceRecordFail`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `5`
      </td>

      <td style={{ verticalAlign: "top" }}>
        采集失败
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioDevicePlayStarting`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `6`
      </td>

      <td style={{ verticalAlign: "top" }}>
        播放启动中
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioDevicePlayStarted`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `7`
      </td>

      <td style={{ verticalAlign: "top" }}>
        播放已启动
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioDevicePlayStopping`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `8`
      </td>

      <td style={{ verticalAlign: "top" }}>
        播放停止中
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioDevicePlayStopped`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `9`
      </td>

      <td style={{ verticalAlign: "top" }}>
        播放已停止
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioDevicePlayFail`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `10`
      </td>

      <td style={{ verticalAlign: "top" }}>
        播放失败
      </td>
    </tr>
  </tbody>
</table>

#### AoqAudioDeviceRouteType

音频设备路由类型。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        枚举值
      </th>

      <th style={{ verticalAlign: "top" }}>
        值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioDeviceRouteDefault`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `0`
      </td>

      <td style={{ verticalAlign: "top" }}>
        默认路由
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioDeviceRouteHeadset`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `1`
      </td>

      <td style={{ verticalAlign: "top" }}>
        耳机
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioDeviceRouteSpeakerPhone`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `4`
      </td>

      <td style={{ verticalAlign: "top" }}>
        内置扬声器
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioDeviceRouteUsb`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `5`
      </td>

      <td style={{ verticalAlign: "top" }}>
        USB 设备
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioDeviceRouteBluetooth`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `6`
      </td>

      <td style={{ verticalAlign: "top" }}>
        蓝牙设备
      </td>
    </tr>
  </tbody>
</table>

#### AoqAudioFileStateCode

音频文件播放状态码。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        枚举值
      </th>

      <th style={{ verticalAlign: "top" }}>
        值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioFileNone`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `0`
      </td>

      <td style={{ verticalAlign: "top" }}>
        无状态
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioFileStarted`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `1`
      </td>

      <td style={{ verticalAlign: "top" }}>
        播放已开始
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioFileStopped`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `2`
      </td>

      <td style={{ verticalAlign: "top" }}>
        播放已停止
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioFilePaused`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `3`
      </td>

      <td style={{ verticalAlign: "top" }}>
        播放已暂停
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioFileResumed`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `4`
      </td>

      <td style={{ verticalAlign: "top" }}>
        播放已恢复
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioFileEnded`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `5`
      </td>

      <td style={{ verticalAlign: "top" }}>
        播放已结束
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioFileBuffering`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `6`
      </td>

      <td style={{ verticalAlign: "top" }}>
        缓冲中
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioFileBufferingEnd`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `7`
      </td>

      <td style={{ verticalAlign: "top" }}>
        缓冲结束
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqAudioFileFailed`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `8`
      </td>

      <td style={{ verticalAlign: "top" }}>
        播放失败
      </td>
    </tr>
  </tbody>
</table>

#### AoqCameraDirection

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        枚举值
      </th>

      <th style={{ verticalAlign: "top" }}>
        值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqCameraDirectionFront`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `0`
      </td>

      <td style={{ verticalAlign: "top" }}>
        优先前置
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqCameraDirectionBack`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `1`
      </td>

      <td style={{ verticalAlign: "top" }}>
        优先后置
      </td>
    </tr>
  </tbody>
</table>

#### AoqVideoDeviceStateCode

视频设备状态码。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        枚举值
      </th>

      <th style={{ verticalAlign: "top" }}>
        值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqVideoDeviceNone`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `0`
      </td>

      <td style={{ verticalAlign: "top" }}>
        无状态
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqVideoDeviceCaptureStarting`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `1`
      </td>

      <td style={{ verticalAlign: "top" }}>
        采集启动中
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqVideoDeviceCaptureStarted`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `2`
      </td>

      <td style={{ verticalAlign: "top" }}>
        采集已启动
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqVideoDeviceCaptureStopping`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `3`
      </td>

      <td style={{ verticalAlign: "top" }}>
        采集停止中
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqVideoDeviceCaptureStopped`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `4`
      </td>

      <td style={{ verticalAlign: "top" }}>
        采集已停止
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqVideoDeviceCaptureFail`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `5`
      </td>

      <td style={{ verticalAlign: "top" }}>
        采集失败
      </td>
    </tr>
  </tbody>
</table>

#### AoqMirrorMode

预留镜像模式枚举；当前 Web 没有使用该枚举的配置项或接口。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        枚举值
      </th>

      <th style={{ verticalAlign: "top" }}>
        值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqMirrorModeDisabled`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `0`
      </td>

      <td style={{ verticalAlign: "top" }}>
        关闭镜像
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqMirrorModeEnabled`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `1`
      </td>

      <td style={{ verticalAlign: "top" }}>
        开启镜像
      </td>
    </tr>
  </tbody>
</table>

#### AoqOrientationMode

预留方向模式枚举；当前 Web 没有使用该枚举的配置项或接口。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        枚举值
      </th>

      <th style={{ verticalAlign: "top" }}>
        值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqOrientationModeAuto`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `0`
      </td>

      <td style={{ verticalAlign: "top" }}>
        自动
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqOrientationModePortrait`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `1`
      </td>

      <td style={{ verticalAlign: "top" }}>
        竖屏
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqOrientationModeLandscape`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `2`
      </td>

      <td style={{ verticalAlign: "top" }}>
        横屏
      </td>
    </tr>
  </tbody>
</table>

#### AoqRenderMode

视频画面适配方式。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        枚举值
      </th>

      <th style={{ verticalAlign: "top" }}>
        值
      </th>

      <th style={{ verticalAlign: "top" }}>
        说明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqRenderModeAuto`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `0`
      </td>

      <td style={{ verticalAlign: "top" }}>
        默认等比完整显示
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqRenderModeStretch`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `1`
      </td>

      <td style={{ verticalAlign: "top" }}>
        拉伸铺满容器
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqRenderModeFill`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `2`
      </td>

      <td style={{ verticalAlign: "top" }}>
        等比完整显示，允许留黑边
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `AoqRenderModeCrop`
      </td>

      <td style={{ verticalAlign: "top" }}>
        `3`
      </td>

      <td style={{ verticalAlign: "top" }}>
        等比铺满，裁剪超出部分
      </td>
    </tr>
  </tbody>
</table>

### 其他公开声明

`IAoqEngineEvents` 定义了 [事件回调](#web-events) 中的 10 个回调签名，其中 `onAudioFileState` 为预留事件。使用事件名订阅时可直接获得 TypeScript 参数推导。

以下类型或枚举虽由包入口导出，但当前 Web 门面没有对应控制/观察接口，不能按其他平台同名声明推断能力：

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "25%" }} />

    <col style={{ width: "23%" }} />

    <col style={{ width: "52%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>
        类别
      </th>

      <th style={{ verticalAlign: "top" }}>
        公开声明
      </th>

      <th style={{ verticalAlign: "top" }}>
        当前边界
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        音频文件混音
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqAudioFileMixConfig`、`AoqAudioFileState`、`AoqAudioFileStateCode`
      </td>

      <td style={{ verticalAlign: "top" }}>
        无文件播放/混音控制方法，文件状态事件不触发
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        外部音频与观察
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqAudioExternalStreamConfig`、`AoqAudioExternalFrameMeta`、`AoqAudioObserverParams`、`AoqAudioSource`、`AoqAudioStreamDirection`
      </td>

      <td style={{ verticalAlign: "top" }}>
        无外部音频输入或音频帧观察者注册方法
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        外部视频与观察
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqExternalVideoFrameMeta`、`AoqExternalVideoEncodedFrameMeta`、`AoqVideoObserverParams`、`AoqVideoSource`、`AoqVideoPixelFormat`、`AoqVideoObserverAlignment`、`AoqVideoCodecType`
      </td>

      <td style={{ verticalAlign: "top" }}>
        无外部视频帧输入或视频帧观察者注册方法；实际编解码配置使用 `AoqEncoderType`
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        镜像与方向
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqMirrorMode`、`AoqOrientationMode`
      </td>

      <td style={{ verticalAlign: "top" }}>
        无对应配置字段或方法；本地预览镜像由 SDK 自动处理
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        底层音频设备
      </td>

      <td style={{ verticalAlign: "top" }}>
        `AoqAudioDeviceEvent`、`AudioDeviceApiError`、`AudioDeviceErrorCode`
      </td>

      <td style={{ verticalAlign: "top" }}>
        底层设备声明，不是引擎新增事件或完整的门面返回码契约
      </td>
    </tr>
  </tbody>
</table>

`AOQ_TRACK_AUDIO` 和 `AOQ_TRACK_DATA` 分别为字符串常量 `'aoq_track_audio'`、`'aoq_track_data'`；不是传给连接或视图方法的 Track 选择参数，业务接口应使用 `AoqTrackType`。

错误和警告枚举保留了跨平台值，不保证所有值都会由当前 Web 实现产生。具体接口是否可用，以本文方法和其调用条件为准。
