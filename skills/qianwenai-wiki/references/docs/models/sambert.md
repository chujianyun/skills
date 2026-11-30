> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Sambert语音合成

> 提供SAMBERT+NSFGAN深度神经网络算法与传统领域知识深度结合的文字转语音服务，兼具读音准确，韵律自然，声音还原度高，表现力强的特点。

## 推理服务供应商 <span id="h-490b2834e6" />

`sambert-beth-v1`模型的推理服务供应商为千问AI平台。

## 模型能力 <span id="h-77230e94b5" />

<table><thead><tr><th>能力项</th><th>支持情况</th><th>能力项</th><th>支持情况</th></tr></thead><tbody><tr><td><p>输入模态</p></td><td><p><strong>Text</strong></p></td><td><p>输出模态</p></td><td><p><strong>Audio</strong></p></td></tr><tr><td><p>模型体验</p></td><td><p>不支持</p></td><td><p>Function Calling</p></td><td><p>不支持</p></td></tr><tr><td><p>结构化输出</p></td><td><p>不支持</p></td><td><p>联网搜索</p></td><td><p>不支持</p></td></tr><tr><td><p>前缀续写</p></td><td><p>不支持</p></td><td><p>上下文缓存</p></td><td><p>不支持</p></td></tr><tr><td><p>批量推理</p></td><td><p>不支持</p></td><td><p>模型调优</p></td><td><p>不支持</p></td></tr></tbody></table>

## 上下文限制 <span id="h-01b911f555" />

<table><thead><tr><th>参数</th><th>值</th><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>最大输入长度</p></td><td><p>—</p></td><td><p>最大输出长度</p></td><td><p>—</p></td></tr><tr><td><p>上下文长度</p></td><td><p>—</p></td><td /><td /></tr></tbody></table>

## 模型价格 <span id="h-ff942d4de8" />

本文仅展示模型调用原价，不包含限时优惠等活动信息，请前往[千问AI平台控制台](https://www.qianwenai.com/models)查看活动优惠。

<table><thead><tr><th>计费项</th><th>价格（元）</th><th>单位</th></tr></thead><tbody><tr><td><p>Sambert 语音合成</p></td><td><p>1</p></td><td><p>每万字符</p></td></tr></tbody></table>

## 限流 <span id="h-3d1bbb7eaf" />

<table><thead><tr><th>参数</th><th>值</th></tr></thead><tbody><tr><td><p>RPM（每分钟请求数）</p></td><td><p>1200</p></td></tr></tbody></table>

## 调用方式

- [API 参考](/api-reference/speech-synthesis/sambert/client-events)
- [WebSocket 接入](/api-reference/speech-synthesis/sambert/websocket)

## 音色列表 <span id="h-613c628275" />

<table><thead><tr><th>模型ID</th><th>音色名称</th></tr></thead><tbody><tr><td><p>sambert-betty-v1</p></td><td><p>Sambert语音合成-Betty</p></td></tr><tr><td><p>sambert-brian-v1</p></td><td><p>Sambert语音合成-Brian</p></td></tr><tr><td><p>sambert-cally-v1</p></td><td><p>Sambert语音合成-Cally</p></td></tr><tr><td><p>sambert-camila-v1</p></td><td><p>Sambert语音合成-Camila</p></td></tr><tr><td><p>sambert-cindy-v1</p></td><td><p>Sambert语音合成-Cindy</p></td></tr><tr><td><p>sambert-clara-v1</p></td><td><p>Sambert语音合成-Clara</p></td></tr><tr><td><p>sambert-donna-v1</p></td><td><p>Sambert语音合成-Donna</p></td></tr><tr><td><p>sambert-eva-v1</p></td><td><p>Sambert语音合成-Eva</p></td></tr><tr><td><p>sambert-hanna-v1</p></td><td><p>Sambert语音合成-Hanna</p></td></tr><tr><td><p>sambert-indah-v1</p></td><td><p>Sambert语音合成-Indah</p></td></tr><tr><td><p>sambert-perla-v1</p></td><td><p>Sambert语音合成-Perla</p></td></tr><tr><td><p>sambert-waan-v1</p></td><td><p>Sambert语音合成-Waan</p></td></tr><tr><td><p>sambert-zhichu-v1</p></td><td><p>Sambert语音合成-知厨</p></td></tr><tr><td><p>sambert-zhida-v1</p></td><td><p>Sambert语音合成-知达</p></td></tr><tr><td><p>sambert-zhide-v1</p></td><td><p>Sambert语音合成-知德</p></td></tr><tr><td><p>sambert-zhifei-v1</p></td><td><p>Sambert语音合成-知飞</p></td></tr><tr><td><p>sambert-zhigui-v1</p></td><td><p>Sambert语音合成-知柜</p></td></tr><tr><td><p>sambert-zhihao-v1</p></td><td><p>Sambert语音合成-知浩</p></td></tr><tr><td><p>sambert-zhijia-v1</p></td><td><p>Sambert语音合成-知佳</p></td></tr><tr><td><p>sambert-zhijing-v1</p></td><td><p>Sambert语音合成-知婧</p></td></tr><tr><td><p>sambert-zhilun-v1</p></td><td><p>Sambert语音合成-知伦</p></td></tr><tr><td><p>sambert-zhimao-v1</p></td><td><p>Sambert语音合成-知猫</p></td></tr><tr><td><p>sambert-zhimiao-emo-v1</p></td><td><p>Sambert语音合成-知妙（多情感）</p></td></tr><tr><td><p>sambert-zhiming-v1</p></td><td><p>Sambert语音合成-知茗</p></td></tr><tr><td><p>sambert-zhimo-v1</p></td><td><p>Sambert语音合成-知墨</p></td></tr><tr><td><p>sambert-zhina-v1</p></td><td><p>Sambert语音合成-知娜</p></td></tr><tr><td><p>sambert-zhinan-v1</p></td><td><p>Sambert语音合成-知楠</p></td></tr><tr><td><p>sambert-zhiqi-v1</p></td><td><p>Sambert语音合成-知琪</p></td></tr><tr><td><p>sambert-zhiqian-v1</p></td><td><p>Sambert语音合成-知倩</p></td></tr><tr><td><p>sambert-zhiru-v1</p></td><td><p>Sambert语音合成-知茹</p></td></tr><tr><td><p>sambert-zhishu-v1</p></td><td><p>Sambert语音合成-知树</p></td></tr><tr><td><p>sambert-zhishuo-v1</p></td><td><p>Sambert语音合成-知硕</p></td></tr><tr><td><p>sambert-zhistella-v1</p></td><td><p>Sambert语音合成-知莎</p></td></tr><tr><td><p>sambert-zhiting-v1</p></td><td><p>Sambert语音合成-知婷</p></td></tr><tr><td><p>sambert-zhiwei-v1</p></td><td><p>Sambert语音合成-知薇</p></td></tr><tr><td><p>sambert-zhixiang-v1</p></td><td><p>Sambert语音合成-知祥</p></td></tr><tr><td><p>sambert-zhixiao-v1</p></td><td><p>Sambert语音合成-知笑</p></td></tr><tr><td><p>sambert-zhiya-v1</p></td><td><p>Sambert语音合成-知雅</p></td></tr><tr><td><p>sambert-zhiye-v1</p></td><td><p>Sambert语音合成-知晔</p></td></tr><tr><td><p>sambert-zhiying-v1</p></td><td><p>Sambert语音合成-知颖</p></td></tr><tr><td><p>sambert-zhiyuan-v1</p></td><td><p>Sambert语音合成-知媛</p></td></tr><tr><td><p>sambert-zhiyue-v1</p></td><td><p>Sambert语音合成-知悦</p></td></tr></tbody></table>
