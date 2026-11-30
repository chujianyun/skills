> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 管理部署

> 在千问AI平台上监控和管理模型部署的生命周期。

## 部署列表

前往工作台的[部署页面](https://platform.qianwenai.com/home/model-production/deployments)查看工作区中的所有部署。

- 按名称**搜索**。

每条记录显示：

| 字段   | 说明                               |
| ---- | -------------------------------- |
| 任务   | 部署服务的名称                          |
| 模型   | 部署使用的模型                          |
| 计费方式 | Token 计费 / 按模型单元（MU）/ 按预置吞吐（PTU） |
| 状态   | 当前部署状态                           |
| 更新时间 | 最近一次状态变更时间                       |
| 操作   | 可执行的操作按钮                         |

## 部署详情

点击**详情**打开详情页，包含两个标签页。

### 概览

展示部署的配置和计费信息：

- **基础信息** -- 服务名称、状态、创建/更新时间戳和基础模型。
- **计费信息** -- 计费方式和付费类型。
- **部署配置** -- 模型代码和服务限流（RPM 和 TPM）。

### 监控

提供实时和历史性能指标：

- **摘要统计** -- 模型总数、总调用次数、失败次数、平均 TTFT（首 Token 时间）和平均延迟。
- **RPM / TPM 图表** -- 每分钟请求数和每分钟 Token 数随时间变化。
- **TTFT / 延迟图表** -- 首 Token 时间和端到端延迟随时间变化。

## 部署状态

| 状态      | 说明                                   |
| ------- | ------------------------------------ |
| **部署中** | 资源正在配置中。部署尚未就绪，无法推理。                 |
| **运行中** | 部署运行中，正在接受推理请求。计费生效。                 |
| **已停止** | 部署已手动停止。不计费。                         |
| **异常**  | 部署在配置或运行时遇到错误。请检查模型和计费配置，必要时删除并重新创建。 |

## 操作

部署列表的操作列提供以下操作：

- **详情** -- 查看部署的配置、计费信息和监控指标。
- **删除** -- 永久移除部署。此操作不可撤销。

<Warning>
  删除部署不可逆。服务将立即关闭，所有关联资源将被释放。
</Warning>

## 欠费与到期

**后付费欠费**：账户欠费后，部署资源保留并继续计费 24 小时，期间服务正常可用。超过 24 小时后停止计费，部署进入欠费状态，底层资源释放，但部署任务记录保留。

**预付费到期**：订单到期后延后 2 小时停止服务，停止后资源保留 14 小时，之后释放。预付费订单无法提前终止。

<Note>
  MU 预付费在首月内提前退订时，日单价按 1.2 倍计算。
</Note>

## 更多功能

以下能力当前需在百炼平台使用，可先前往百炼控制台体验。

<CardGroup cols={2}>
  <Card title="吞吐预留" icon="gauge" href="https://bailian.console.aliyun.com/cn-beijing/model/tpm-reservation">
    为指定模型锁定专属推理容量（按 kTPM 预付费），预留额度内的调用不受公共限流影响。适合流量可预估、不能接受限流的业务；支持自动溢出按量或仅使用预留容量两种超额策略，无需改代码，仅需替换 `model` 参数。
  </Card>

  <Card title="DTU 独占算力部署" icon="cpu" href="https://bailian.console.aliyun.com/cn-beijing/model/deploy">
    Dedicated Throughput Unit：为指定模型提供独占 GPU 资源与吞吐保障，按输入 / 输出 TPM 分别计费。适合需要资源物理隔离、微调模型部署、低延迟高并发的生产场景；同族方案 MU（Model Unit）按模型单元数量 × 时长计费，用于已有模型。
  </Card>

  <Card title="模型压缩" icon="minimize-2" href="https://bailian.console.aliyun.com/cn-beijing/model/compress">
    通过量化、剪枝等技术在保留模型效果的前提下减小体积、降低推理成本，适合对时延和成本敏感的部署场景。
  </Card>

  <Card title="机密推理" icon="shield-check" href="https://bailian.console.aliyun.com/cn-beijing/model/confidential-inference">
    对请求体中的 `input` 字段进行 AES 对称加密、AES 密钥再由平台 RSA 公钥加密后传输，实现推理链路中的内容加密。适合请求包含敏感信息、需通过公网传输的场景；DashScope Java / Python SDK 可开箱开启加密开关。
  </Card>
</CardGroup>
