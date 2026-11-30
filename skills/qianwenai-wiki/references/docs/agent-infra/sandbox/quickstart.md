> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 快速开始

> 通过控制台创建模版、生成 API Key 并发起首次调用，几分钟内启动第一个沙箱。

## 前置准备

- 已开通[千问AI平台](https://platform.qianwenai.com/home)。

## 步骤 1：创建模版

模版定义沙箱的运行环境。进入 [Sandbox > 我的模版](https://platform.qianwenai.com/agent-infra/sandbox/my-template)，点击**创建模版**，配置以下字段：

| **字段** | **说明**                                                         |
| ------ | -------------------------------------------------------------- |
| 选择镜像   | 七选一：代码解释器、浏览器、全能型、DeepSeek Harness、OpenClaw、Codex、Hermes Agent |
| 模版名称   | 必填，自定义                                                         |
| 资源配置   | 必选。1 Core｜2 GB（推荐）、2 Core｜4 GB 或 4 Core｜8 GB                   |

如需文件挂载、网络白/黑名单、环境变量或生命周期控制，展开**高级配置**按需设置。填写完成后点击**创建**。创建成功后模版出现在列表中，记录其 `templateCode` 用于后续调用。

<Note>
  生命周期控制中，空闲超时与最大存活时间二选一，最长保持 1 天。
</Note>

## 步骤 2：获取 API Key

调用沙箱需使用千问AI平台 API Key 进行鉴权。在 [API Key 页面](https://platform.qianwenai.com/home/api-keys)创建或复制一个 API Key（格式 `sk-...`）。

## 步骤 3：发起首次调用

Sandbox 兼容 E2B SDK。安装 SDK 后，使用千问AI平台沙箱接入地址与 API Key 创建实例并执行代码。

安装 SDK：

```bash
pip install "e2b==2.31.0"
# 如需 run_code 等 Code Interpreter 能力
pip install "e2b-code-interpreter==2.8.1"
```

创建实例并执行：

```python
from e2b import Sandbox

ALIYUN_UID = "your aliyunUid"       # 阿里云 UID
DASHSCOPE_API_KEY = "sk-..."            # 千问AI平台 API Key

sbx = Sandbox.create(
    api_url="https://maas.qianwenaiapi.com/api/v1/agentstudio/sandbox",
    api_key=f"e2b_{ALIYUN_UID}",      # 占位参数，满足 E2B SDK 格式即可
    headers={"Authorization": f"Bearer {DASHSCOPE_API_KEY}"},  # 千问AI平台 API Key，用于鉴权
    template="你的模版 code",
)

# 执行命令
result = sbx.commands.run("python --version")
print(result.stdout)

# 写入并读取文件
sbx.files.write("/home/user/workspace/hello.md", "hello sandbox")
print(sbx.files.read("/home/user/workspace/hello.md"))
```

<Note>
  `api_key` 是 E2B SDK 的必填参数，只需满足 `e2b_` 后跟十六进制字符的格式即可，推荐填写 `e2b_${ALIYUN_UID}`。千问AI平台侧的真实鉴权使用 `Authorization: Bearer <千问AI平台 API Key>`，不使用 `api_key`。
</Note>

## 下一步

<CardGroup cols={3}>
  <Card title="模版管理" href="/agent-infra/sandbox/templates">
    配置镜像、资源规格与生命周期
  </Card>

  <Card title="实例管理与使用" href="/agent-infra/sandbox/sdk">
    实例生命周期与数据面操作
  </Card>

  <Card title="Sandbox API" href="/api-reference/agent-infra/sandbox/introduction">
    兼容 E2B 协议的 REST API
  </Card>
</CardGroup>
