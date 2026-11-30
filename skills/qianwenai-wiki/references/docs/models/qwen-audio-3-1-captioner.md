> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# qwen-audio-3.1-captioner

> Qwen-Audio-3.1-Captioner 是面向音频全信息理解、复杂声学场景分析与大规模数据处理优化的音频全要素转写与分离模型。该模型在传统语音转写的基础上，重点增强了对说话人，时间戳，环境音、音效、音乐等多维音频信息的感知与摘要能力，并具备强劲的说话人与背景音频分离能力。

## 推理服务供应商

qwen-audio-3.1-captioner 模型的推理服务供应商为千问AI平台。

## 模型能力

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "30%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "30%" }} />

    <col style={{ width: "20%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}><strong>能力项</strong></th>
      <th style={{ verticalAlign: "top" }}><strong>支持情况</strong></th>
      <th style={{ verticalAlign: "top" }}><strong>能力项</strong></th>
      <th style={{ verticalAlign: "top" }}><strong>支持情况</strong></th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        输入模态
      </td>

      <td style={{ verticalAlign: "top" }}>
        音频
      </td>

      <td style={{ verticalAlign: "top" }}>
        输出模态
      </td>

      <td style={{ verticalAlign: "top" }}>
        文本、音频
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        模型体验
      </td>

      <td style={{ verticalAlign: "top" }}>
        不支持
      </td>

      <td style={{ verticalAlign: "top" }}>
        Function Calling
      </td>

      <td style={{ verticalAlign: "top" }}>
        不支持
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        结构化输出（JSON Mode）
      </td>

      <td style={{ verticalAlign: "top" }}>
        不支持
      </td>

      <td style={{ verticalAlign: "top" }}>
        联网搜索
      </td>

      <td style={{ verticalAlign: "top" }}>
        不支持
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        前缀续写
      </td>

      <td style={{ verticalAlign: "top" }}>
        不支持
      </td>

      <td style={{ verticalAlign: "top" }}>
        上下文缓存
      </td>

      <td style={{ verticalAlign: "top" }}>
        不支持
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        批量推理
      </td>

      <td style={{ verticalAlign: "top" }}>
        不支持
      </td>

      <td style={{ verticalAlign: "top" }}>
        模型调优
      </td>

      <td style={{ verticalAlign: "top" }}>
        不支持
      </td>
    </tr>
  </tbody>
</table>

## 上下文限制

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "30%" }} />

    <col style={{ width: "20%" }} />

    <col style={{ width: "30%" }} />

    <col style={{ width: "20%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}><strong>参数</strong></th>
      <th style={{ verticalAlign: "top" }}><strong>值</strong></th>
      <th style={{ verticalAlign: "top" }}><strong>参数</strong></th>
      <th style={{ verticalAlign: "top" }}><strong>值</strong></th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        最大输入长度
      </td>

      <td style={{ verticalAlign: "top" }}>
        -
      </td>

      <td style={{ verticalAlign: "top" }}>
        最大输出长度
      </td>

      <td style={{ verticalAlign: "top" }}>
        -
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        上下文长度
      </td>

      <td style={{ verticalAlign: "top" }}>
        -
      </td>

      <td style={{ verticalAlign: "top" }}>
        -
      </td>

      <td style={{ verticalAlign: "top" }}>
        -
      </td>
    </tr>
  </tbody>
</table>

## 模型价格

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "42%" }} />

    <col style={{ width: "25%" }} />

    <col style={{ width: "33%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}><strong>计费项</strong></th>
      <th style={{ verticalAlign: "top" }}><strong>价格（元）</strong></th>
      <th style={{ verticalAlign: "top" }}><strong>单位</strong></th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        输入
      </td>

      <td style={{ verticalAlign: "top" }}>
        0.8
      </td>

      <td style={{ verticalAlign: "top" }}>
        每百万 Token
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        输出
      </td>

      <td style={{ verticalAlign: "top" }}>
        2.7
      </td>

      <td style={{ verticalAlign: "top" }}>
        每百万 Token
      </td>
    </tr>
  </tbody>
</table>

## 限流

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "65%" }} />

    <col style={{ width: "35%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}><strong>参数</strong></th>
      <th style={{ verticalAlign: "top" }}><strong>值</strong></th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        每分钟调用次数（RPM）
      </td>

      <td style={{ verticalAlign: "top" }}>
        600
      </td>
    </tr>
  </tbody>
</table>

## 调用方式

- [HTTP API](/api-reference/audio-tagging/http-api)
