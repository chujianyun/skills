> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Wan 系列模型开通、使用与退订说明

> Wan 系列视频与图像生成模型需要单独开通。本文说明受影响模型、开通与关闭服务的方法、调用时的余额要求，以及开通期间的余额预留与提现限制。

## 适用范围 <span id="wan-activation-scope" />

本说明适用于千问AI平台按量付费的 Wan 系列模型服务，不影响通过 Token Plan 使用 Wan 系列模型。

Wan 系列模型采用独立的开通管理。开通千问AI平台服务后，系统不会默认开通下表中的 Wan 系列模型，您需要在模型市场的模型详情页开通 Wan 系列模型服务，也可以随时关闭。

- 未开通时，无法通过 API 或千问AI平台的模型体验页面调用这些模型。
- 开通状态按千问AI平台账号管理，开通与关闭操作对下表中的 Wan 系列模型统一生效，无需逐个模型操作。

<Note>
  如果页面提示 Wan 系列模型服务尚未开通，请前往模型市场的模型详情页开通服务。开通千问AI平台服务不代表已开通 Wan 系列模型服务。
</Note>

## 受影响模型 <span id="wan-activation-models" />

以下模型受本说明中的开通、余额和关闭规则约束。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "24%" }} />

    <col style={{ width: "76%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>模型类型</th>
      <th style={{ verticalAlign: "top" }}>模型 ID</th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td rowSpan={10} style={{ verticalAlign: "top" }}>
        视频生成
      </td>

      <td style={{ verticalAlign: "top" }}>
        `wan3.0-video-prime`
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `wan3.0-video`
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `wan2.7-r2v-2026-06-12`
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `wan2.7-t2v-2026-06-12`
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `wan2.7-t2v-2026-04-25`
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `wan2.7-i2v-2026-04-25`
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `wan2.7-videoedit`
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `wan2.7-r2v`
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `wan2.7-i2v`
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `wan2.7-t2v`
      </td>
    </tr>

    <tr>
      <td rowSpan={3} style={{ verticalAlign: "top" }}>
        图像生成
      </td>

      <td style={{ verticalAlign: "top" }}>
        `wan2.7-image-pro`
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `wan2.7-image`
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        `image-instance-segmentation`
      </td>
    </tr>
  </tbody>
</table>

## 开通服务 <span id="wan-activation-open" />

1. 登录千问AI平台，进入[模型市场](https://www.qianwenai.com/models)。
2. 搜索并打开目标 Wan 系列模型的详情页。未登录时，页面的开通按钮不可用。
3. 在详情页单击<strong>开通服务</strong>，阅读并确认开通提示。账户余额不足时，请先[充值](/resources/billing-overview)后重试。
4. 确认开通后，模型状态变为已开通。

## 调用服务 <span id="wan-activation-call" />

1. 确认 Wan 系列模型已开通。
2. [获取并配置 API Key](/api-reference/preparation/api-key)。
3. 接口说明见[Wan3.0 视频生成 API 参考](/api-reference/video-generation/wan30-video/create-task)。
4. 调用时请保证账号余额充足，避免因欠费停机影响调用。

[模型体验](https://platform.qianwenai.com/try-ai)页面的调用同样需要先开通对应的 Wan 系列模型。

## 关闭服务 <span id="wan-activation-close" />

1. 进入已开通的 Wan 系列模型详情页。
2. 单击<strong>关闭服务</strong>，阅读关闭提示并确认。关闭前，请确认业务已停止使用相关模型。

关闭后，<strong>该千问AI平台账号下按量付费的 Wan 系列模型服务都会停止</strong>，无法继续通过按量付费 API 或模型体验页面调用。如需继续使用，可重新开通。通过 Token Plan 使用 Wan 系列模型不受影响。

## 余额与提现 <span id="wan-activation-balance" />

开通 Wan 系列模型期间，系统会从账号余额中预留一部分金额作为运行保障。该部分余额在服务开通期间不可提现，超出预留额度的余额可正常提现。

如需提现被预留的余额，请先关闭 Wan 系列模型服务，再前往[费用与成本](https://billing-cost.console.aliyun.com/home)查看可提现金额，并按页面提示提交提现。预留余额的释放及提现条件以账户页面提示为准。
