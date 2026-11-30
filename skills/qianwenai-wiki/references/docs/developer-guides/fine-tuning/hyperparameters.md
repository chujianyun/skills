> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 超参数参考

> 千问AI平台微调超参数的参考说明与调参建议。

超参数控制模型在微调中的学习方式。创建微调任务时，选择模型后自动显示超参数配置表（参数 / 值 / 范围 / 说明），各参数已设置为优化后的默认值。您可以根据需要调整，点击**恢复默认**可随时重置。

<Note>
  超参数的默认值和取值范围因所选模型与训练模式不同而变化，部分参数仅在特定模型或训练方式下显示。下表为通用说明，实际参数、默认值与范围以工作台显示为准。
</Note>

## 通用参数

以下是常见的训练参数。实际显示的参数取决于所选模型、训练方式和训练模式。

| 工作台名称                        | 默认值 / 范围                         | 推荐设置                             | 说明                                                          |
| ---------------------------- | -------------------------------- | -------------------------------- | ----------------------------------------------------------- |
| 批次大小（batch\_size）            | 模型相关（如 16，范围 \[8, 1024] step 8）  | 使用默认值                            | 每步处理的训练样本数。值越大稳定性越好，但需要更多内存。                                |
| 学习率（learning\_rate）          | 模型 / 模式相关（高效训练约 3e-4，全参训练约 1e-5） | 高效训练 1e-4 量级；全参 / CPT 1e-5 量级    | 控制权重更新的幅度。过大导致不稳定，过小导致收敛过慢。                                 |
| 循环次数（n\_epochs）              | 常见范围 \[1, 200]，常见默认值 3           | 数据量 \< 1 万循环 3–5 次；> 1 万循环 1–2 次 | 完整遍历训练数据集的次数。次数越多，训练时间和成本越高。                                |
| 验证步数（eval\_steps）            | 常见默认值 50                         | 使用默认值                            | 两次验证评估之间的训练步数。值越低指标越频繁，但会拖慢训练。                              |
| 学习率调整策略（lr\_scheduler\_type） | 常见默认值 Linear                     | Linear 或 Inverse\_sqrt           | 训练期间动态调整学习率的策略。各策略详见[学习率调整策略](#学习率调整策略)。                    |
| 序列长度（max\_length）            | 模型相关                             | 优先使用默认值；仅在样本长度确有需要时调整            | 单个训练样本的最大 Token 长度。SFT 中超长样本直接丢弃；DPO 会自动截断超出部分，截短后的数据仍参与训练。 |
| 学习率预热比例（warmup\_ratio）       | 常见范围 (0, 1)，常见默认值 0.05           | 使用默认值                            | 用于学习率预热的训练步数比例。预热有助于稳定早期训练。                                 |
| 权重衰减（weight\_decay）          | 常见范围 (0, 0.2)，常见默认值 0.01         | 使用默认值                            | L2 正则化强度。有助于防止过拟合，维持泛化能力。                                   |

## LoRA 专属参数

以下参数仅在 LoRA 训练模式下显示。选择全参训练时不显示。

| 工作台名称                   | 默认值 / 范围        | 推荐设置       | 说明                               |
| ----------------------- | --------------- | ---------- | -------------------------------- |
| LoRa 秩值（lora\_rank）     | 默认 8（可选值以控制台为准） | 设为模型支持的最大值 | LoRA 适配器矩阵的秩。值越高容量越大，但计算成本也越高。   |
| LoRa 阿尔法（lora\_alpha）   | 默认 16           | 使用默认值      | LoRA 更新的缩放因子。控制适配器相对于基础模型的影响程度。  |
| LoRa 丢弃率（lora\_dropout） | (0, 0.2)，默认 0.1 | 使用默认值      | LoRA 层的 Dropout 率。有助于防止适配器权重过拟合。 |

## 模型相关参数（按模型显示）

以下参数是否显示、以及默认值，取决于所选模型的架构，并非所有模型都会出现。例如带视觉编码器的 VL / omni 模型会显示冻结与视觉相关参数；`loss_scale`、`save_steps` 等也仅在部分模型上显示。是否出现及取值均以工作台显示为准。

| 工作台名称                         | 默认值 / 范围                             | 推荐设置    | 说明                                                                                                                 |
| ----------------------------- | ------------------------------------ | ------- | ------------------------------------------------------------------------------------------------------------------ |
| 是否冻结 VIT（freeze\_vit）         | true / false，默认 true                 | 使用默认值   | 是否冻结视觉编码器参数。冻结可加速训练、降低显存，适合仅优化语言理解部分的场景。冻结 VIT 后视觉模型可按 Token 用量计费，详见[部署概览](/developer-guides/deployment/overview)。 |
| VIT 学习率（vit\_lr）              | 模型相关（如 3e-4）                         | 使用默认值   | 视觉编码器的学习率。仅在未冻结 VIT 时生效，通常与语言部分学习率保持一致或更低。                                                                         |
| 是否冻结 Aligner（freeze\_aligner） | true / false，默认 false                | 使用默认值   | 是否冻结 Aligner（视觉与语言之间的对齐层）参数。冻结可减少可训练参数、降低显存。                                                                       |
| 是否冻结 LLM（freeze\_llm）         | true / false，默认 false                | 使用默认值   | 是否冻结 LLM（语言模型主体）参数。冻结 LLM 时仅训练其余部分，适合保留语言能力、只更新视觉等模块的场景。                                                           |
| 损失计算策略（loss\_scale）           | default / last\_round / per\_message | 使用默认值   | 损失的计算方式。`default` 使用模型默认策略；`last_round` 仅在最后一轮计算损失；`per_message` 对每条消息都计算损失。                                       |
| 保存步数（save\_steps）             | \[1, 2147483647]，默认 100              | 使用默认值   | 训练过程中保存模型检查点的间隔步长。值越小保存越频繁、占用存储越多。                                                                                 |
| 训练数据模态（modality）              | text / vision                        | 按训练数据选择 | 选择训练数据的模态。仅在部分模型和训练模式下显示。                                                                                          |
| 思考模式（reasoning\_mode）         | instruct / thinking                  | 按业务场景选择 | 选择是否启用思考模式训练。仅在部分模型和训练模式下显示。                                                                                       |

## 学习率调整策略

`lr_scheduler_type` 控制训练过程中学习率的变化曲线。常见策略如下，具体可选项以控制台显示为准。

| 策略                      | 说明                                   |
| ----------------------- | ------------------------------------ |
| Linear                  | 学习率线性递减。适合训练过程较短的任务。                 |
| Polynomial              | 按多项式函数递减。内置系数为 1，效果同 Linear，不推荐。     |
| Cosine                  | 按余弦曲线变化。适合精细调整、训练较长的任务。              |
| Cosine\_with\_restarts  | 余弦周期性“重启”至预设值。用于跳出局部最优，但实测重启不稳定，不推荐。 |
| Constant                | 学习率不变，`warmup_ratio` 无效。适合初步探索。      |
| Constant\_with\_warmup  | 学习率不变，但 `warmup_ratio` 有效。适合初步探索。    |
| Inverse\_sqrt           | 与迭代次数平方根的倒数正相关。适合 SFT，能平衡学习效率与收敛。    |
| reduce\_lr\_on\_plateau | 验证指标连续多轮无改进时自动降低学习率。适合难以提升性能时。       |

### 学习率曲线示意

<Tabs>
  <Tab title="Linear">
    <Image src="https://help-static-aliyun-doc.aliyuncs.com/assets/img/zh-CN/1007176271/p846167.png" alt="Linear 学习率变化曲线" width={400} height={300} />
  </Tab>

  <Tab title="Cosine">
    <Image src="https://help-static-aliyun-doc.aliyuncs.com/assets/img/zh-CN/1007176271/p847202.png" alt="Cosine 学习率变化曲线" width={400} height={300} />
  </Tab>

  <Tab title="Constant">
    <Image src="https://help-static-aliyun-doc.aliyuncs.com/assets/img/zh-CN/1007176271/p846163.png" alt="Constant 学习率变化曲线" width={400} height={300} />
  </Tab>

  <Tab title="Constant with warmup">
    <Image src="https://help-static-aliyun-doc.aliyuncs.com/assets/img/zh-CN/1007176271/p846196.png" alt="Constant with warmup 学习率变化曲线" width={400} height={300} />
  </Tab>

  <Tab title="Inverse sqrt">
    <Image src="https://help-static-aliyun-doc.aliyuncs.com/assets/img/zh-CN/1007176271/p846497.png" alt="Inverse sqrt 学习率变化曲线" width={400} height={300} />
  </Tab>

  <Tab title="Reduce LR on plateau">
    <Image src="https://help-static-aliyun-doc.aliyuncs.com/assets/img/zh-CN/1007176271/p846471.png" alt="Reduce LR on plateau 学习率变化曲线" width={400} height={300} />
  </Tab>
</Tabs>

<Note>
  学习率下限梯度、最小值均为示意，实际以训练过程为准。
</Note>

## 参数适用范围

不同模型支持的参数组合不同，请以工作台实际显示为准。通常遵循以下规则：

- LoRA 专属参数仅在 LoRA 训练模式下显示。
- CPT 仅支持全参训练，因此不显示 LoRA 专属参数。
- `modality`、`reasoning_mode`、冻结参数、`vit_lr`、`loss_scale` 和 `save_steps` 等模型相关参数只在部分模型或训练模式下显示。
- 参数的默认值与取值范围可能随模型和训练模式变化。切换模型或训练模式后，请重新核对参数配置。

## 调参建议

<Tip>
  - **从默认值开始。** 默认值适用于大多数场景。仅在初始结果不理想时才调整参数。
  - **谨慎调整学习率。** 如果训练 loss 不下降，尝试增大学习率。如果 loss 不稳定或剧烈波动，则降低学习率。
  - **监控验证指标。** 使用任务详情页的指标标签页观察过拟合——当验证 loss 上升而训练 loss 持续下降时即为过拟合。
  - **小数据集增加 epoch。** 训练样本较少时，更多 epoch 可以让模型有更多机会学习规律。
  - **大学习率使用预热。** 将 `warmup_ratio` 设为 0.05 -- 0.1 有助于避免早期训练的不稳定。
</Tip>

## 相关文档

- [创建微调任务](/developer-guides/fine-tuning/create-fine-tuning-job) -- 创建任务时配置超参数
- [模型微调概览](/developer-guides/fine-tuning/overview) -- 训练方式、训练模式与模型选择
- [管理微调任务](/developer-guides/fine-tuning/manage-fine-tuning-jobs) -- 监控训练指标与调参效果
