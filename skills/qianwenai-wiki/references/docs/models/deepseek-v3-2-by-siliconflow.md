> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# siliconflow/deepseek-v3.2

> DeepSeek-V3.2 是一款兼具高计算效率与推理和 Agent 性能的模型。其方法建立在三大关键技术突破之上：DeepSeek 稀疏注意力（DSA），一种高效的注意力机制，在保持模型性能的同时显著降低了计算复杂性，并特别针对长上下文场景进行了优化；可扩展的强化学习框架，通过该框架，模型性能可与 GPT-5 相媲美，其高算力版本在推理能力上可与 Gemini-3.0-Pro 匹敌；以及大规模 Agent 任务合成管线，旨在将推理能力整合到工具使用场景中，从而提高在复杂交互环境中的指令遵循和泛化能力。该模型在 2025 年国际数学奥林匹克（IMO）和国际信息学奥林匹克（IOI）中取得了金牌表现

## 推理服务供应商 <span id="h-490b2834e6" />

`siliconflow/deepseek-v3.2`模型的推理服务供应商为硅基流动。

## 模型能力 <span id="h-77230e94b5" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>不支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>不支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-cc185df703" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>163840</p></td><td><p>最大输出长度</p></td><td><p>65536</p></td></tr><tr><td><p>上下文长度</p></td><td><p>163840</p></td><td><p>最大输入长度（思考模式下）</p></td><td><p>163840</p></td></tr><tr><td><p>最大输出长度（思考模式下）</p></td><td><p>65536</p></td><td><p>最大思维链长度</p></td><td><p>65536</p></td></tr></tbody></table>

## 模型价格 <span id="h-3d1bbb7eaf" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>2</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>3</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

## 限流 <span id="h-1742581931" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>500</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>500,000</p></td></tr></tbody></table>
