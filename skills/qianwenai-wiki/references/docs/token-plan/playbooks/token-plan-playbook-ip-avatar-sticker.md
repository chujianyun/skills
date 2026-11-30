> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 个人 IP 头像 / 表情包

> 一句话描述形象，文生图出头像，再用参考图编辑出角色一致的表情包。

<Note>**免责声明**：本页展示内容均为 AI 模型生成，仅供参考，不构成任何效果承诺；实际产出效果与 Credits 消耗以平台用量统计为准。</Note>

本篇以「圆脸橘猫」形象跑通两步：先文生图出一张统一风格的 IP 头像，再把这张头像当参考图编辑，产出一组角色保持一致的四宫格微信表情包。

调用链：`wan2.7-image` 文生图（头像）→ `wan2.7-image` 参考图编辑（表情包，保持角色一致）。

## 实测产出

以「圆脸橘猫」形象设定跑通全链路，输出的 IP 头像与四宫格表情包：

<table>
  <tbody>
    <tr>
      <td>
        <p>
          <Image src="https://g-adoc.alcasset.com/media/maas_docs/sfm/zh/images/6a4b3c2d1e0f9e29.png" alt="IP 头像" />
        </p>
      </td>

      <td>
        <p>
          <Image src="https://g-adoc.alcasset.com/media/maas_docs/sfm/zh/images/6a4b3c2d1e0f9e28.png" alt="四宫格表情包" />
        </p>
      </td>
    </tr>
  </tbody>
</table>

## 步骤一：文生图出头像

先用一句话定下形象（模板：物种 + 性格 + 配色 + 画风）：

```plaintext
一只圆脸橘猫，戴圆框眼镜，慵懒治愈，扁平矢量插画风，暖橘+奶白配色
```

再把提示词发给 `wan2.7-image`，尺寸 1024\*1024：

```plaintext
一只圆脸橘猫IP形象，戴圆框眼镜，慵懒治愈表情，扁平矢量插画风格，
暖橘与奶白配色，纯色背景，居中构图，微信头像1:1
```

## 步骤二：参考图编辑出表情包

把上一步的头像作为参考图传入 `wan2.7-image`，生成四宫格表情包：

```plaintext
保持这只橘猫角色一致，生成一张四宫格微信表情包：
开心比心、大哭流泪、疑惑歪头、睡觉打呼，每格配简短中文手写字，白底
```

## 说明

- **消耗**：本玩法涉及图像生成（`wan2.7-image`）共 2 次，一次纯文生图，一次带参考图编辑。
- **成本差异**：带参考图编辑时参考图输入是消耗大头，为保持角色一致，这一步比纯文生图明显更贵。
