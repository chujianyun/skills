> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 创建微调任务

> 在工作台中创建模型微调任务的步骤指南。

本指南介绍如何使用 [工作台](https://platform.qianwenai.com/home/model-production/fine-tuning)创建微调任务。

## 前提条件

- 一个千问AI平台账号。请登录[工作台](https://platform.qianwenai.com)。
- 一个已发布的训练集。参见[创建数据集](/developer-guides/datasets/create-dataset)上传数据，以及[数据集概览](/developer-guides/datasets/overview)了解格式要求。

## 创建任务

前往工作台的[模型微调页面](https://platform.qianwenai.com/home/model-production/fine-tuning)，点击**创建微调任务**。

### 1. 训练方式

选择本次训练任务的训练方式及模型：

- **训练方式**：选择 **SFT**（监督微调）、**DPO**（直接偏好优化）或 **CPT**（持续预训练）。首次微调通常选择 SFT；需要补充领域知识时先使用 CPT，应用试运行后可根据用户反馈或低质量案例使用 DPO。详细对比参见[如何选择训练方式](/developer-guides/fine-tuning/overview#如何选择训练方式)。
- **选择模型**：首次微调时，从**官方模型**中选择基础模型。如果要继续优化已微调的模型，切换到**自定义模型**标签页选择之前发布的模型。可选模型会随训练方式和训练模式变化。
- **训练模式**：选择 **LoRA**（高效训练）或**全参训练**。CPT 仅支持全参训练。
- **任务名称**：输入名称或留空自动生成。
- **超参数**：选择模型后显示超参数配置表（批次大小、学习率、验证步数等）。建议首次训练使用默认值，建立效果基线后再根据训练指标逐项调整；点击**恢复默认**可重置。详见[超参数参考](/developer-guides/fine-tuning/hyperparameters)。

### 2. 训练数据

点击**选择训练数据集**，从您的[数据集](https://platform.qianwenai.com/home/model-production/datasets)库中选择一个已发布的训练集。

### 3. 验证

可选配置验证以监控训练质量：

- **自动拆分**：自动从训练数据中拆分一部分用于验证。验证集占比默认为 10%，可在 0–100% 范围内调整。
- **自定义数据集**：选择单独的数据集用于验证。

验证集不参与模型权重更新，用于判断模型对新数据的泛化能力。请避免训练集和验证集包含重复或高度相似的样本；数据量充足时，建议使用覆盖真实业务场景的独立验证集。

### 4. 训练产出

配置输出模型和检查点保存策略：

- **模型名称**：为微调后的模型输入名称。
- **导出数量上限**：设置最多保存的检查点数量。
- **检查点保存间隔**：按**轮次**或按**步骤**保存，并设置保存频率。

### 5. 预估费用

审核基于所选模型和数据集大小的预估费用，然后点击**创建微调任务**提交。

## 创建后

任务提交后将经历以下状态：

1. **初始化中** -- 任务已提交，正在分配资源并排队调度。
2. **运行中** -- 训练进行中。可在任务详情页监控指标。
3. **已完成** -- 训练成功完成。自定义模型已就绪。

如果训练遇到错误，状态将变为 **失败**。完整的任务状态说明请参见[管理微调任务](/developer-guides/fine-tuning/manage-fine-tuning-jobs#任务状态)。

<Tip>
  任务完成后，系统会自动发布最后一个检查点。您可以前往自定义模型列表部署该模型；如需使用其他中间检查点，请在任务详情页手动发布。详见[管理微调任务](/developer-guides/fine-tuning/manage-fine-tuning-jobs)。
</Tip>
