> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 老照片修复上色 / 证件照换装

> 用参考图编辑去划痕、上色、换装，人物长相保持不变。

<Note>**免责声明**：本页展示内容均为 AI 模型生成，仅供参考，不构成任何效果承诺；实际产出效果与 Credits 消耗以平台用量统计为准。</Note>

上传老照片或证件照，万相修复上色、换背景换装、改尺寸，生活与求职双刚需。本篇用一张老照片跑通：把原图作参考图传给 `wan2.7-image`，一条指令去划痕、自然上色，人物五官神态完全不变；证件照换装换底同理，一张生活照就能改出标准证件照。

调用链：`wan2.7-image` 参考图编辑（上传原照片作参考图）。

## 实测产出

同一张输入照片、仅执行一条修复指令，修复上色前后对比：

<table><tbody><tr><td style={{ verticalAlign: "top" }}><p>修复前（老照片）</p><p><Image src="https://g-adoc.alcasset.com/media/maas_docs/sfm/zh/images/6a4b3c2d1e0f9e27.png" alt="修复前老照片" /></p></td><td style={{ verticalAlign: "top" }}><p>修复上色后</p><p><Image src="https://g-adoc.alcasset.com/media/maas_docs/sfm/zh/images/6a4b3c2d1e0f9e26.png" alt="修复上色后" /></p></td></tr></tbody></table>

## 步骤：参考图编辑修复上色

把原照片作为参考图传入 `wan2.7-image`，发送修复指令：

```plaintext
（附老照片作为参考图）
修复这张老照片：去除划痕、褶皱与噪点，提升清晰度，
按真实历史色彩自然上色，保持人物五官与神态完全不变，不要过度美颜
```

证件照换装换底同理，把生活照作参考图：

```plaintext
（附生活照作为参考图）
将人物处理为标准证件照：正装白衬衫深色西装，纯蓝色背景，
正面免冠构图，光线均匀，保持人物长相完全一致，输出竖版比例
```

## 说明

- **消耗**：本玩法涉及图像编辑（`wan2.7-image` 带参考图），修复上色 1 次。
- **边界**：参考图输入是消耗大头，原图分辨率越高越贵。
