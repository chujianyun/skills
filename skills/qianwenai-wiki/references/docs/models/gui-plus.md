> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# gui-plus

> GUI系列图形界面交互基础模型，针对手机端与电脑端图形界面理解与交互任务，性能优于开源版同类GUI模型。全面升级跨平台界面理解与多步任务规划，支持跨应用复杂任务；具备精细化动作执行与多角色多智能体协作能力，胜任真实复杂交互场景。

## 推理服务供应商 <span id="h-490b2834e6" />

`gui-plus`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-77230e94b5" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong> <strong>Image</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>不支持</p></td><td><p>Function Calling</p></td><td><p>不支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>不支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-01b911f555" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>254976</p></td><td><p>最大输出长度</p></td><td><p>32768</p></td></tr><tr><td><p>上下文长度</p></td><td><p>256000</p></td><td /><td /></tr></tbody></table>

## 模型价格 <span id="h-5f88a82697" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>1.5</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>4.5</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

## 限流 <span id="h-a2e8283158" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>80</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>540,000</p></td></tr></tbody></table>

## 快照版本 <span id="h-95e56f713c" />

### gui-plus-2026-02-26 <span id="h-9b622cc345" />

GUI系列模型，相较于GUI-Plus的模型，支持思考模式与非思考模式，模型在处理跨平台、多app任务的理解和执行等效果得到了全方位的大幅度提升。支持工具调用。此版本为2026年2月26日快照。

#### 推理服务供应商 <span id="h-494c067e2d" />

`gui-plus-2026-02-26`模型的推理服务供应商为千问AI平台。

#### 模型能力 <span id="h-0f94835301" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong> <strong>Image</strong></p></td><td><p>输出模态</p></td><td><p><strong>Text</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>不支持</p></td><td><p>Function Calling</p></td><td><p>支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>不支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

#### 上下文限制 <span id="h-d358c96fef" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>253952</p></td><td><p>最大输出长度</p></td><td><p>32768</p></td></tr><tr><td><p>上下文长度</p></td><td><p>256000</p></td><td><p>最大输入长度（思考模式下）</p></td><td><p>5209</p></td></tr><tr><td><p>最大输出长度（思考模式下）</p></td><td><p>32768</p></td><td><p>最大思维链长度</p></td><td><p>80896</p></td></tr></tbody></table>

#### 模型价格 <span id="h-90c6b41800" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>输入</p></td><td><p>1.5</p></td><td><p>每百万tokens</p></td></tr><tr><td><p>输出</p></td><td><p>4.5</p></td><td><p>每百万tokens</p></td></tr></tbody></table>

#### 限流 <span id="h-93103ff937" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>100</p></td></tr><tr><td><p>TPM（每分钟tokens）</p></td><td><p>540,000</p></td></tr></tbody></table>
