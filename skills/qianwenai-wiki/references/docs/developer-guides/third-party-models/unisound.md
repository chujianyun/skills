> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Unisound-云知声

> Unisound U2 是云知声推出的原生 Agent 旗舰模型，支持长文本理解、任务拆解、工具调用与多步骤执行。

**模型作者**：Unisound

**推理服务商**：Unisound

Unisound U2 是云知声最新推出的原生 Agent 旗舰模型，在代码开发、复杂推理、深度研究及一系列通用智能任务上具备出色表现。同时，Unisound U2 也是云知声面向 Agent 场景打造的高效智能模型，支持长文本理解、任务拆解、工具调用与多步骤执行，可广泛应用于智能体、软件工程、企业分析及自动化工作流等场景。

**模型体验**：您可以前往[模型市场](https://www.qianwenai.com/models)体验 Unisound U2 模型效果。

## 服务接入地址

SDK 调用配置的 `base_url`：`https://maas.qianwenaiapi.com/compatible-mode/v1`

HTTP 请求地址：`POST https://maas.qianwenaiapi.com/compatible-mode/v1/chat/completions`

**前提条件**

您需要已开通千问AI平台服务并完成 API Key 的创建。如果通过 SDK 调用，需要安装对应 SDK。

## 快速开始

模型 ID 为 `unisound/unisound-u2`，默认开启思考模式。通过 `thinking` 参数控制是否开启思考模式：传入 `{"type": "enabled"}` 开启，传入 `{"type": "disabled"}` 关闭；通过 `reasoning_effort` 控制思考强度。

<Note>
  `thinking` 非 OpenAI 标准参数，OpenAI Python SDK 通过 `extra_body` 传入，Node.js SDK 作为顶层参数传入。`reasoning_effort` 是 OpenAI 标准参数，使用 OpenAI Python SDK 时直接传入，例如 `reasoning_effort="xhigh"`。
</Note>

<Tabs>
  <Tab title="Python">
    ```python expandable
    from openai import OpenAI
    import os

    client = OpenAI(
      api_key=os.getenv("DASHSCOPE_API_KEY"),
      base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
    )

    messages = [{"role": "user", "content": "9.9和9.11哪个大？"}]
    completion = client.chat.completions.create(
      model="unisound/unisound-u2",
      messages=messages,
      stream=True,
      stream_options={
        "include_usage": True
      },
      extra_body={
            "thinking": {"type": "enabled"}
        },
        reasoning_effort="xhigh"
    )

    reasoning_content = ""
    answer_content = ""
    is_answering = False
    print("\n" + "=" * 20 + "思考过程" + "=" * 20 + "\n")

    for chunk in completion:
      if not chunk.choices:
        print("\n" + "=" * 20 + "Token 消耗" + "=" * 20 + "\n")
        print(chunk.usage)
        continue

      delta = chunk.choices[0].delta

      if hasattr(delta, "reasoning_content") and delta.reasoning_content is not None:
        if not is_answering:
          print(delta.reasoning_content, end="", flush=True)
        reasoning_content += delta.reasoning_content

      if hasattr(delta, "content") and delta.content:
        if not is_answering:
          print("\n" + "=" * 20 + "完整回复" + "=" * 20 + "\n")
          is_answering = True
        print(delta.content, end="", flush=True)
        answer_content += delta.content
    ```

    ### 返回结果

    ```plaintext
    ====================思考过程====================

    用户想比较 9.9 和 9.11 的大小。
    把两个数对齐小数位：9.9 = 9.90，9.11 = 9.11。
    比较小数部分：0.90 > 0.11，所以 9.9 更大。
    ====================完整回复====================

    9.9 更大。

    将两个数对齐小数位后比较：9.9 = 9.90，9.11 = 9.11。小数部分 0.90 > 0.11，因此 9.9 > 9.11。
    ====================Token 消耗====================

    CompletionUsage(completion_tokens=96, prompt_tokens=10, total_tokens=106, prompt_tokens_details={'cached_tokens': 0})
    ```
  </Tab>

  <Tab title="Node.js">
    ```javascript expandable
    import OpenAI from "openai";
    import process from 'process';

    const openai = new OpenAI({
      apiKey: process.env.DASHSCOPE_API_KEY,
      baseURL: 'https://maas.qianwenaiapi.com/compatible-mode/v1'
    });

    let reasoningContent = '';
    let answerContent = '';
    let isAnswering = false;

    async function main() {
      try {
        const messages = [{ role: 'user', content: '9.9和9.11哪个大？' }];

        const stream = await openai.chat.completions.create({
          model: 'unisound/unisound-u2',
          messages,
          stream: true,
          stream_options: {
            include_usage: true
          },
          thinking: { type: 'enabled' },
          reasoning_effort: 'xhigh'
        });

        console.log('\n' + '='.repeat(20) + '思考过程' + '='.repeat(20) + '\n');

        for await (const chunk of stream) {
          if (!chunk.choices?.length) {
            console.log('\n' + '='.repeat(20) + 'Token 消耗' + '='.repeat(20) + '\n');
            console.log(chunk.usage);
            continue;
          }

          const delta = chunk.choices[0].delta;

          if (delta.reasoning_content !== undefined && delta.reasoning_content !== null) {
            if (!isAnswering) {
              process.stdout.write(delta.reasoning_content);
            }
            reasoningContent += delta.reasoning_content;
          }

          if (delta.content !== undefined && delta.content) {
            if (!isAnswering) {
              console.log('\n' + '='.repeat(20) + '完整回复' + '='.repeat(20) + '\n');
              isAnswering = true;
            }
            process.stdout.write(delta.content);
            answerContent += delta.content;
          }
        }
      } catch (error) {
        console.error('Error:', error);
      }
    }

    main();
    ```

    ### 返回结果

    ```plaintext
    ====================思考过程====================

    用户想比较 9.9 和 9.11 的大小。
    把两个数对齐小数位：9.9 = 9.90，9.11 = 9.11。
    比较小数部分：0.90 > 0.11，所以 9.9 更大。
    ====================完整回复====================

    9.9 更大。

    将两个数对齐小数位后比较：9.9 = 9.90，9.11 = 9.11。小数部分 0.90 > 0.11，因此 9.9 > 9.11。
    ====================Token 消耗====================

    { prompt_tokens: 10, completion_tokens: 96, total_tokens: 106, prompt_tokens_details: { cached_tokens: 0 } }
    ```
  </Tab>

  <Tab title="HTTP">
    ```bash
    curl -X POST https://maas.qianwenaiapi.com/compatible-mode/v1/chat/completions \
    -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{
        "model": "unisound/unisound-u2",
        "messages": [
            {
                "role": "user",
                "content": "9.9和9.11哪个大？"
            }
        ],
        "stream": true,
        "stream_options": {
            "include_usage": true
        },
        "thinking": {
            "type": "enabled"
        },
        "reasoning_effort": "xhigh"
    }'
    ```
  </Tab>
</Tabs>

## 功能支持

| **功能**                                                              | **支持情况** | **备注**                                                                                |
| ------------------------------------------------------------------- | -------- | ------------------------------------------------------------------------------------- |
| [多轮对话](/developer-guides/run-and-scale/multi-turn)                  | 支持       | -                                                                                     |
| [Function Calling](/developer-guides/tool-calling/function-calling) | 支持       | 不支持通过 `tool_stream` 以流式方式返回工具入参                                                       |
| [结构化输出](/developer-guides/text-generation/structured-output)        | 支持       | `response_format` 仅支持 `{"type": "text"}` 和 `{"type": "json_object"}`，不支持 json\_schema |
| [联网搜索](/developer-guides/tool-calling/web-search)                   | 不支持      | -                                                                                     |
| 多模态输入                                                               | 不支持      | 仅支持文本输入                                                                               |

## 参数差异

unisound/unisound-u2 不支持以下参数：`n`、`stop`、`preserve_thinking`、`thinking_budget`、`tool_stream`、`enable_code_interpreter`、`enable_search`、`search_options`、`skill`。

支持的参数中，部分参数取值范围与功能存在差异：

| **参数**        | **千问AI平台**                                   | **U2**                                                                                                            |
| ------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| `temperature` | 取值范围 \[0, 2)                                 | 取值范围 \[0, 2)，默认 1.0                                                                                               |
| `top_k`       | 取值为大于或等于 0 的整数；设为 null 或大于 100 时禁用 top\_k 策略 | 取值必须为大于或等于 1 的整数，默认 40                                                                                            |
| `thinking`    | 通过 `enable_thinking` 控制是否开启思考模式              | 默认开启思考模式；通过 `thinking`（取值 `{"type": "enabled"}` 或 `{"type": "disabled"}`）控制是否开启思考模式，并通过 `reasoning_effort` 控制思考强度 |

## 错误码

如果模型调用失败并返回报错信息，请参见[错误码](/api-reference/preparation/error-messages)进行解决。
