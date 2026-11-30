> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 微调训练计费

> 千问AI平台模型微调的训练计费规则、公式与各模型训练单价。

微调训练按训练消耗的 Token 数计费。不同模型类型的计费公式和单价不同：文本生成与视觉理解模型按训练数据 Token 计费；图像与视频生成模型按训练步数或视频时长折算的 Token 计费。

创建微调任务时，工作台底部显示预估训练费用，点击**计算详情**可查看训练 Token 总数、循环次数和训练单价明细。

## 文本生成模型

按训练 Token 计费：

```
训练费用 = 训练数据 Token 总数 × 循环次数 × 训练单价（最小计费单位：1 Token）
```

| 模型服务                         | 模型代码                           | 训练单价              |
| ---------------------------- | ------------------------------ | ----------------- |
| Qwen3.8-27B                  | qwen3.8-27b                    | ¥0.05 / 千 Token   |
| Qwen3.7-Plus-2026-05-26      | qwen3.7-plus-2026-05-26        | ¥0.35 / 千 Token   |
| Qwen3.6-27B                  | qwen3.6-27b                    | ¥0.05 / 千 Token   |
| Qwen3.6-Flash-2026-04-16     | qwen3.6-flash-2026-04-16       | ¥0.05 / 千 Token   |
| Qwen3.6-Plus-2026-04-02      | qwen3.6-plus-2026-04-02        | ¥0.3 / 千 Token    |
| Qwen3.5-27B                  | qwen3.5-27b                    | ¥0.05 / 千 Token   |
| Qwen3.6-Flash                | qwen3.6-flash                  | ¥0.02 / 千 Token   |
| Qwen3.5-4B                   | qwen3.5-4b                     | ¥0.015 / 千 Token  |
| Qwen3.5-Flash-2026-02-23     | qwen3.5-flash-2026-02-23       | ¥0.05 / 千 Token   |
| Qwen3.5-Plus-2026-02-15      | qwen3.5-plus-2026-02-15        | ¥0.3 / 千 Token    |
| Qwen3-4B-Instruct-2507       | qwen3-4b-instruct-2507         | ¥0.006 / 千 Token  |
| Qwen3-1.7B                   | qwen3-1.7b                     | ¥0.0045 / 千 Token |
| Qwen3-0.6B                   | qwen3-0.6b                     | ¥0.003 / 千 Token  |
| Qwen2.5-72B-Instruct         | qwen2.5-72b-instruct           | ¥0.15 / 千 Token   |
| Qwen2.5-32B-Instruct         | qwen2.5-32b-instruct           | ¥0.03 / 千 Token   |
| Qwen2.5-14B-Instruct         | qwen2.5-14b-instruct           | ¥0.03 / 千 Token   |
| Qwen2.5-7B-Instruct          | qwen2.5-7b-instruct            | ¥0.006 / 千 Token  |
| 千问-Plus-Character-2025-11-06 | qwen-plus-character-2025-11-06 | ¥0.15 / 千 Token   |

## 视觉理解模型

视觉理解（VL）模型与文本生成模型共用同一计费公式：

```
训练费用 = 训练数据 Token 总数 × 循环次数 × 训练单价（最小计费单位：1 Token）
```

| 模型服务                    | 模型代码                    | 训练单价             |
| ----------------------- | ----------------------- | ---------------- |
| Qwen3-VL-4B-Instruct    | qwen3-vl-4b-instruct    | ¥0.006 / 千 Token |
| Qwen2.5-VL-72B-Instruct | qwen2.5-vl-72b-instruct | ¥0.05 / 千 Token  |
| Qwen2.5-VL-32B-Instruct | qwen2.5-vl-32b-instruct | ¥0.02 / 千 Token  |
| Qwen2.5-VL-7B-Instruct  | qwen2.5-vl-7b-instruct  | ¥0.01 / 千 Token  |

<Note>
  VL 模型的图像/视频 Token 按以下公式估算，用于估算训练数据 Token 数：

  ```
  图像 Token = h_bar × w_bar / token_pixels + 2
  ```

  - `h_bar`、`w_bar`：缩放后的图像长宽（模型预处理将图像缩至特定像素上限内，上限与 `max_pixels` 和 `vl_high_resolution_images` 参数有关）
  - `token_pixels`（每个视觉 Token 对应的像素值）：
    - Qwen3-VL 系列：每个 Token 对应 32×32 像素
    - Qwen2.5-VL 系列：每个 Token 对应 28×28 像素
  - 视频文件先抽帧，再计算所有视频帧的总 Token 数
</Note>

## 图像生成模型

### Wan 系列

Wan 系列图像生成模型按训练 Token 计费：

```
训练费用 = 训练 Token 总量 × 训练单价（计费单位：每千 Token）
训练 Token 总量 ≈ max_steps × Lstep
```

- `max_steps`：最大训练步数（创建微调任务时配置的超参数）
- `Lstep`：每步的 Token 消耗量，近似等于 `Lmax`，由 `max_token_length` 和 `generation_type` 共同决定。

| generation\_type | max\_token\_length | Lmax   |
| ---------------- | ------------------ | ------ |
| t2i（文生图）         | 1k                 | 12,800 |
| t2i（文生图）         | 2k                 | 23,220 |
| i2i（图生图）         | 1k                 | 23,220 |
| i2i（图生图）         | 2k                 | 32,000 |

| 模型名称             | 训练单价            |
| ---------------- | --------------- |
| wan2.7-image-pro | ¥0.08 / 千 Token |
| wan2.7-image     | ¥0.08 / 千 Token |

计费示例：使用 wan2.7-image-pro 进行 t2i 微调，`max_steps = 200`，`max_token_length = "1k"`，训练单价 ¥0.08 / 千 Token：

- 查表得 `Lmax = 12,800`（t2i，1k），`Lstep ≈ Lmax = 12,800`
- 训练 Token 总量 ≈ 200 × 12,800 = 2,560,000 = 2,560 千 Token
- 训练费用 ≈ 2,560 × 0.08 = ¥204.8

### 千问系列

Qwen 系列图像生成模型按训练 Token 计费：

```
训练费用 = 训练 Token 总量 × 训练单价（计费单位：每千 Token）
训练 Token 总量 = n_epochs × N × (max_pixels / 压缩率) × GPU系数
```

- `n_epochs`：循环次数（创建微调任务时配置的超参数）
- `N`：训练集中的图片总数
- `max_pixels`：图片的最大像素数（创建微调任务时配置的超参数），取值为 `1k`（即 1024×1024）或 `2k`（即 2048×2048）
- `压缩率`：VAE 固定压缩比例，值为 1024（即 32×32）
- `GPU系数`：资源调度系数，根据任务调度情况动态调整

| 模型名称           | 训练单价            |
| -------------- | --------------- |
| qwen-image-2.0 | ¥0.02 / 千 Token |

计费示例：使用 qwen-image-2.0 微调，训练集含 1 张图片，`n_epochs = 1000`，`max_pixels = "1k"`，训练单价 ¥0.02 / 千 Token，GPU系数按 8 计算：

- 单张图片的 Token 量 = max\_pixels / 压缩率 = 1024 × 1024 / 1024 = 1024
- 训练 Token 总量 = 1000 × 1 × 1024 × 8 = 8,192,000 = 8,192 千 Token
- 训练费用 = 8,192 × 0.02 = ¥163.84

下表为 GPU系数按 8 计算时，**每 1 张训练图片**的 Token 消耗与费用预估。训练集包含 N 张图片时，将表中数值乘以 N 即可。

| max\_pixels | n\_epochs | Token 消耗预估 | 费用预估（元） |
| ----------- | --------- | ---------- | ------- |
| 1k          | 800       | 6,553,600  | 131.07  |
| 1k          | 1,000     | 8,192,000  | 163.84  |
| 1k          | 2,000     | 16,384,000 | 327.68  |
| 2k          | 800       | 26,214,400 | 524.29  |
| 2k          | 1,000     | 32,768,000 | 655.36  |
| 2k          | 2,000     | 65,536,000 | 1310.72 |

<Note>
  - GPU系数随任务调度情况动态调整，上述示例与预估表取 8 仅用于演示计算过程。实际训练消耗的 Token 数请以查询微调任务状态接口返回的 `usage` 字段为准，费用以账单为准。
  - `batch_size` 不参与计费，不影响训练 Token 总量。
</Note>

## 视频生成模型

Wan 系列视频生成模型按训练 Token 计费：

```
训练费用 = 训练 Token 总量 × 训练单价（计费单位：每千 Token）
训练 Token 总量 = ( Σ 视频计费时长 ) × ( max_pixels / 1024 ) × n_epochs
```

- `Σ 视频计费时长`：训练集中所有视频的计费时长之和（秒）
- `max_pixels`：视频最大像素数（创建微调任务时配置的超参数）
- `n_epochs`：循环次数（创建微调任务时配置的超参数）
  - `n_epochs` 与 `steps` 的换算关系：`steps = n_epochs × ⌈数据集大小 / batch_size⌉`。当数据集仅含 1 条数据且 `batch_size = 1` 时，`n_epochs = steps`，建议总步数 ≥ 800。
- 单个视频计费时长：先将原始时长（秒）四舍五入取整，再按模型上限取值。
  - wan2.7、wan2.5 模型：计费时长 = min(10, 四舍五入后时长)，单条最多按 10 秒。
  - wan2.2 模型：计费时长 = min(5, 四舍五入后时长)，单条最多按 5 秒。

| 模型服务       | 模型名称               | 训练单价            |
| ---------- | ------------------ | --------------- |
| 图生视频-基于首帧  | wan2.7-i2v         | ¥2 / 千 Token    |
| 图生视频-基于首帧  | wan2.5-i2v-preview | ¥0.32 / 千 Token |
| 图生视频-基于首帧  | wan2.2-i2v-flash   | ¥0.06 / 千 Token |
| 图生视频-基于首尾帧 | wan2.7-i2v         | ¥2 / 千 Token    |
| 图生视频-基于首尾帧 | wan2.2-kf2v-flash  | ¥0.06 / 千 Token |

计费示例 1：训练集含 2 条视频，时长 3.4 秒和 6.5 秒，`max_pixels = 262144`，`n_epochs = 400`，训练单价 ¥0.06 / 千 Token（wan2.2）：

- 视频 1：3.4 → 四舍五入 3 秒 → min(5, 3) = 3 秒
- 视频 2：6.5 → 四舍五入 7 秒 → min(5, 7) = 5 秒
- 总计费时长 = 3 + 5 = 8 秒
- 训练 Token 总量 = 8 × (262144 / 1024) × 400 = 819,200 = 819.2 千 Token
- 训练费用 = 819.2 × 0.06 = ¥49.15

计费示例 2：使用 wan2.7-i2v，训练集含 1 条 10 秒视频，`batch_size = 1`（此时 `n_epochs = steps`），`max_pixels = 36864`，`n_epochs = 800`，训练单价 ¥2 / 千 Token：

- 训练 Token 总量 = 10 × (36864 / 1024) × 800 = 288,000 = 288 千 Token
- 训练费用 = 288 × 2 = ¥576

## 下一步

- [微调概览](/developer-guides/fine-tuning/overview) -- 训练方式、训练模式与支持模型总览
- [创建微调任务](/developer-guides/fine-tuning/create-fine-tuning-job) -- 在工作台创建训练任务
- [超参数参考](/developer-guides/fine-tuning/hyperparameters) -- `max_steps`、`n_epochs`、`max_pixels` 等参数说明
