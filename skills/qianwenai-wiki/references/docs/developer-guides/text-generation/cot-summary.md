> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 思维链摘要与加密

> Qwen4-Max 返回可展示的思维链摘要和完整思维链的密文，用于多轮对话中恢复历史思考。

<meta property="og:title" content="思维链摘要与加密" />

适用模型：`qwen4-max`。

## 工作原理 <span id="how-it-works" />

默认返回完整思维链。开启本功能后，原始思维链不再以明文返回，改为返回摘要与完整密文。摘要用于展示，密文用于恢复历史思考。

摘要与加密同时开启。未产生思考或加密失败时，密文可能缺失；摘要可能缺失或不完整，接口仍不返回原始思维链。

每轮请求都需开启本功能，并原样回传历史密文，以恢复对应的历史思考。

文本和多模态输入使用相同参数；密文只保存思维链，图片、视频等历史输入仍需保留。多段思考或工具调用时，每段密文随所属 assistant 消息分别保存。

Chat Completions 和 DashScope 需开启 `enable_thinking=true`；回传密文续推时设置 `preserve_thinking=true`。Responses 和 Anthropic Messages 使用各自的思考参数。

## 开启方式 <span id="enable" />

| 接口                 | 开启参数                                       | 摘要字段                                          | 密文字段                                          |
| ------------------ | ------------------------------------------ | --------------------------------------------- | --------------------------------------------- |
| Chat Completions   | `thinking_display="summarized"`            | `choices[i].message.reasoning_content`        | `choices[i].message.encrypted_content`        |
| Responses          | `reasoning.summary="auto"`                 | `summary[].text`                              | `encrypted_content`                           |
| Anthropic Messages | `thinking.display="summarized"`            | `thinking`                                    | `signature`                                   |
| DashScope          | `parameters.thinking_display="summarized"` | `output.choices[i].message.reasoning_content` | `output.choices[i].message.encrypted_content` |

<Tabs>
  <Tab title="Chat Completions">
    <span id="chat" />

    ```bash curl expandable
    curl -X POST "https://maas.qianwenaiapi.com/compatible-mode/v1/chat/completions" \
      -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
      -H "Content-Type: application/json" \
      -d '{
      "model": "qwen4-max",
      "messages": [
        {
          "role": "user",
          "content": "请计算 17×23。"
        }
      ],
      "enable_thinking": true,
      "thinking_display": "summarized",
      "preserve_thinking": true
    }'
    ```
  </Tab>

  <Tab title="Responses">
    <span id="responses" />

    ```bash curl expandable
    curl -X POST "https://maas.qianwenaiapi.com/compatible-mode/v1/responses" \
      -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
      -H "Content-Type: application/json" \
      -d '{
      "model": "qwen4-max",
      "input": "请计算 17×23。",
      "reasoning": {
        "summary": "auto"
      }
    }'
    ```
  </Tab>

  <Tab title="Anthropic Messages">
    <span id="anthropic" />

    ```bash curl expandable
    curl -X POST "https://maas.qianwenaiapi.com/apps/anthropic/v1/messages" \
      -H "x-api-key: $DASHSCOPE_API_KEY" \
      -H "Content-Type: application/json" \
      -d '{
      "model": "qwen4-max",
      "max_tokens": 2048,
      "thinking": {
        "type": "enabled",
        "budget_tokens": 1024,
        "display": "summarized"
      },
      "messages": [
        {
          "role": "user",
          "content": "请计算 17×23。"
        }
      ]
    }'
    ```
  </Tab>

  <Tab title="DashScope">
    <span id="dashscope" />

    ```bash curl expandable
    curl -X POST "https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation" \
      -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
      -H "Content-Type: application/json" \
      -d '{
      "model": "qwen4-max",
      "input": {
        "messages": [
          {
            "role": "user",
            "content": [
              {
                "text": "请计算 17×23。"
              }
            ]
          }
        ]
      },
      "parameters": {
        "result_format": "message",
        "incremental_output": false,
        "enable_thinking": true,
        "thinking_display": "summarized",
        "preserve_thinking": true
      }
    }'
    ```
  </Tab>
</Tabs>

## 返回与流式处理 <span id="streaming" />

Chat Completions 流式顺序：`choices[i].delta.reasoning_content` 摘要增量 → 独立 `encrypted_content` 密文帧 → 正文或工具调用 → 结束。非流式字段位于 `choices[i].message`。密文一次返回，不要因文本为空而过滤密文帧，也不要为密文单独创建 assistant 消息。

Responses 的 reasoning item 包含 `summary`（`summary_text` 元素）和 `encrypted_content`。摘要按文本增量返回，密文在 reasoning item 完成事件及最终 response 中返回；可从完成快照补齐密文，不要重复追加摘要。

Anthropic Messages 的 thinking block 包含 `thinking` 摘要和 `signature` 密文。流式先返回 `thinking_delta`，再返回完整 `signature_delta`，关闭 thinking block 后返回正文或工具调用；未产生思考或加密失败时 signature 可能为空字符串。

DashScope 字段位于 `output.choices[i].message`，流式顺序与 Chat Completions 一致。密文放在 `encrypted_content`，不能放进 `content[].text`。中间帧的 `finish_reason` 为字符串 `"null"`，最终为 `"stop"`；usage 为累计值，不要重复累加。

### 流式保存摘要、密文与回复

以下为单条回复、无工具调用的 Chat Completions 示例。逐帧处理三个字段，最终只保存一条 assistant 消息。独立的密文帧即使没有文本也必须保留；密文是完整值，不能按文本增量拼接。

```python Python expandable
import os
from openai import OpenAI

client = OpenAI(
  api_key=os.environ["DASHSCOPE_API_KEY"],
  base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
)
history = [{"role": "user", "content": "Calculate 17 * 23."}]
stream = client.chat.completions.create(
  model="qwen4-max",
  messages=history,
  stream=True,
  max_tokens=8192,
  extra_body={
    "enable_thinking": True,
    "thinking_display": "summarized",
    "preserve_thinking": True,
  },
)
assistant = {"role": "assistant", "content": "", "reasoning_content": ""}
for chunk in stream:
  if not chunk.choices:
    continue
  delta = chunk.choices[0].delta.model_dump(exclude_none=True)
  assistant["reasoning_content"] += delta.get("reasoning_content") or ""
  assistant["content"] += delta.get("content") or ""
  ciphertext = delta.get("encrypted_content")
  if ciphertext:
    assistant["encrypted_content"] = ciphertext
history.append(assistant)
print("Summary:", assistant["reasoning_content"])
print("Answer:", assistant["content"])
if not assistant.get("encrypted_content"):
  print("No ciphertext was returned; the summary cannot restore full reasoning.")
```

## 多轮对话 <span id="multi-turn" />

回传历史时保留完整密文；摘要可省略，Responses 的 `summary` 可设为空数组。

<Note>
  若某轮没有返回密文，无法用该轮摘要恢复完整历史思考。请保留原始输入与回复，并检查该轮是否产生思考及是否成功启用摘要；不要用摘要伪造或替代密文。
</Note>

<Tabs>
  <Tab title="Chat Completions">
    OpenAI Python SDK 的非标准参数 `enable_thinking`、`thinking_display`、`preserve_thinking` 通过 `extra_body` 传入。

    <CodeGroup dropdown>
      ```python Python expandable
      import os
      from openai import OpenAI

      client = OpenAI(
          api_key=os.environ["DASHSCOPE_API_KEY"],
          base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
      )
      questions = [
          "请计算 17×23。",
          "再加 9。"
      ]
      history = []

      for turn, question in enumerate(questions, start=1):
          history.append({"role": "user", "content": question})
          response = client.chat.completions.create(
              model="qwen4-max",
              messages=history,
              max_tokens=8192,
              stream=False,
              extra_body={
                  "enable_thinking": True,
                  "thinking_display": "summarized",
                  "preserve_thinking": True,
              },
          )
          assistant_message = response.choices[0].message.model_dump(exclude_none=True)
          history.append(assistant_message)
          print(f"Turn {turn}")
          print("Summary:", assistant_message.get("reasoning_content", ""))
          print("Answer:", assistant_message.get("content") or "")
      ```

      ```javascript Node.js expandable
      const questions = [
          "请计算 17×23。",
          "再加 9。"
      ];
      const history = [];
      const endpoint = "https://maas.qianwenaiapi.com/compatible-mode/v1/chat/completions";

      for (const [index, question] of questions.entries()) {
        history.push({ role: "user", content: question });
        const httpResponse = await fetch(endpoint, {
          method: "POST",
          headers: { "Authorization": `Bearer ${process.env.DASHSCOPE_API_KEY}`, "Content-Type": "application/json" },
          body: JSON.stringify({ model: "qwen4-max", messages: history, max_tokens: 8192, stream: false, enable_thinking: true, thinking_display: "summarized", preserve_thinking: true }),
        });
        if (!httpResponse.ok) throw new Error(await httpResponse.text());
        const response = await httpResponse.json();
        const assistantMessage = response.choices[0].message;
        history.push(assistantMessage);
        console.log(`Turn ${index + 1}`);
        console.log("Summary:", assistantMessage.reasoning_content ?? "");
        console.log("Answer:", assistantMessage.content);
      }
      ```

      ```bash curl expandable
      set -euo pipefail

      history='[]'
      questions=(
        '请计算 17×23。'
        '再加 9。'
      )

      for question in "${questions[@]}"; do
        history=$(jq --arg question "$question" '. + [{role: "user", content: $question}]' <<< "$history")
        request=$(jq -n --argjson history "$history" '{model: "qwen4-max", messages: $history, max_tokens: 8192, stream: false, enable_thinking: true, thinking_display: "summarized", preserve_thinking: true}')
        response=$(curl --fail-with-body -sS "https://maas.qianwenaiapi.com/compatible-mode/v1/chat/completions" \
          -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
          -H "Content-Type: application/json" \
          --data "$request")
        history=$(jq -n --argjson history "$history" --argjson response "$response" \
          '$history + [$response.choices[0].message]')
        printf '%s\n' "$response" | jq '.choices[0].message | {summary: .reasoning_content, answer: .content}'
      done
      ```
    </CodeGroup>
  </Tab>

  <Tab title="Responses">
    设置 `reasoning.summary="auto"` 开启摘要与加密。下例使用 `store=false`，由客户端保存返回的 reasoning 项及其密文。

    <CodeGroup dropdown>
      ```python Python expandable
      import os
      from openai import OpenAI

      client = OpenAI(
          api_key=os.environ["DASHSCOPE_API_KEY"],
          base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
      )
      questions = [
          "请计算 17×23。",
          "再加 9。"
      ]
      history = []

      for turn, question in enumerate(questions, start=1):
          history.append({"role": "user", "content": question})
          response = client.responses.create(
              model="qwen4-max",
              input=history,
              reasoning={"effort": "medium", "summary": "auto"},
              max_output_tokens=8192,
              store=False,
              stream=False,
          )
          output_items = [item.model_dump(exclude_none=True) for item in response.output]
          history.extend(output_items)
          print(f"Turn {turn}")
          for item in output_items:
              if item["type"] == "reasoning":
                  print("Summary:", "".join(part.get("text", "") for part in (item.get("summary") or [])))
          print("Answer:", response.output_text)
      ```

      ```javascript Node.js expandable
      const questions = [
          "请计算 17×23。",
          "再加 9。"
      ];
      const history = [];
      const endpoint = "https://maas.qianwenaiapi.com/compatible-mode/v1/responses";

      for (const [index, question] of questions.entries()) {
        history.push({ role: "user", content: question });
        const httpResponse = await fetch(endpoint, {
          method: "POST",
          headers: { "Authorization": `Bearer ${process.env.DASHSCOPE_API_KEY}`, "Content-Type": "application/json" },
          body: JSON.stringify({ model: "qwen4-max", input: history, reasoning: { effort: "medium", summary: "auto" }, max_output_tokens: 8192, store: false, stream: false }),
        });
        if (!httpResponse.ok) throw new Error(await httpResponse.text());
        const response = await httpResponse.json();
        history.push(...response.output);
        console.log(`Turn ${index + 1}`);
        for (const item of response.output) {
          if (item.type === "reasoning") console.log("Summary:", (item.summary ?? []).map(part => part.text ?? "").join(""));
          if (item.type === "message") console.log("Answer:", item.content.filter(part => part.type === "output_text").map(part => part.text).join(""));
        }
      }
      ```

      ```bash curl expandable
      set -euo pipefail

      history='[]'
      questions=(
        '请计算 17×23。'
        '再加 9。'
      )

      for question in "${questions[@]}"; do
        history=$(jq --arg question "$question" '. + [{role: "user", content: $question}]' <<< "$history")
        request=$(jq -n --argjson history "$history" '{model: "qwen4-max", input: $history, reasoning: {effort: "medium", summary: "auto"}, max_output_tokens: 8192, store: false, stream: false}')
        response=$(curl --fail-with-body -sS "https://maas.qianwenaiapi.com/compatible-mode/v1/responses" \
          -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
          -H "Content-Type: application/json" \
          --data "$request")
        history=$(jq -n --argjson history "$history" --argjson response "$response" \
          '$history + $response.output')
        printf '%s\n' "$response" | jq '{summary: [.output[] | select(.type == "reasoning") | .summary[]?.text], answer: [.output[] | select(.type == "message") | .content[] | select(.type == "output_text") | .text]}'
      done
      ```
    </CodeGroup>
  </Tab>

  <Tab title="Anthropic Messages">
    <CodeGroup dropdown>
      ```python Python expandable
      import os
      import anthropic

      client = anthropic.Anthropic(
          api_key=os.environ["DASHSCOPE_API_KEY"],
          base_url="https://maas.qianwenaiapi.com/apps/anthropic",
      )
      questions = [
          "请计算 17×23。",
          "再加 9。"
      ]
      history = []

      for turn, question in enumerate(questions, start=1):
          history.append({"role": "user", "content": question})
          response = client.messages.create(
              model="qwen4-max",
              messages=history,
              max_tokens=8192,
              thinking={"type": "enabled", "budget_tokens": 4096, "display": "summarized"},
              stream=False,
          )
          content_blocks = [block.model_dump(exclude_none=True) for block in response.content]
          history.append({"role": "assistant", "content": content_blocks})
          print(f"Turn {turn}")
          for block in content_blocks:
              if block["type"] == "thinking":
                  print("Summary:", block["thinking"])
              elif block["type"] == "text":
                  print("Answer:", block["text"])
      ```

      ```javascript Node.js expandable
      const questions = [
          "请计算 17×23。",
          "再加 9。"
      ];
      const history = [];
      const endpoint = "https://maas.qianwenaiapi.com/apps/anthropic/v1/messages";

      for (const [index, question] of questions.entries()) {
        history.push({ role: "user", content: question });
        const httpResponse = await fetch(endpoint, {
          method: "POST",
          headers: { "x-api-key": process.env.DASHSCOPE_API_KEY, "anthropic-version": "2023-06-01", "Content-Type": "application/json" },
          body: JSON.stringify({ model: "qwen4-max", messages: history, max_tokens: 8192, thinking: { type: "enabled", budget_tokens: 4096, display: "summarized" }, stream: false }),
        });
        if (!httpResponse.ok) throw new Error(await httpResponse.text());
        const response = await httpResponse.json();
        history.push({ role: "assistant", content: response.content });
        console.log(`Turn ${index + 1}`);
        for (const block of response.content) {
          if (block.type === "thinking") console.log("Summary:", block.thinking);
          if (block.type === "text") console.log("Answer:", block.text);
        }
      }
      ```

      ```bash curl expandable
      set -euo pipefail

      history='[]'
      questions=(
        '请计算 17×23。'
        '再加 9。'
      )

      for question in "${questions[@]}"; do
        history=$(jq --arg question "$question" '. + [{role: "user", content: $question}]' <<< "$history")
        request=$(jq -n --argjson history "$history" '{model: "qwen4-max", messages: $history, max_tokens: 8192, thinking: {type: "enabled", budget_tokens: 4096, display: "summarized"}, stream: false}')
        response=$(curl --fail-with-body -sS "https://maas.qianwenaiapi.com/apps/anthropic/v1/messages" \
          -H "x-api-key: $DASHSCOPE_API_KEY" -H "anthropic-version: 2023-06-01" \
          -H "Content-Type: application/json" \
          --data "$request")
        history=$(jq -n --argjson history "$history" --argjson response "$response" \
          '$history + [{role: "assistant", content: $response.content}]')
        printf '%s\n' "$response" | jq '{summary: [.content[] | select(.type == "thinking") | .thinking], answer: [.content[] | select(.type == "text") | .text]}'
      done
      ```
    </CodeGroup>
  </Tab>

  <Tab title="DashScope">
    <CodeGroup dropdown>
      ```python Python expandable
      import json
      import os
      from urllib.request import Request, urlopen

      questions = [
          "请计算 17×23。",
          "再加 9。"
      ]
      history = []

      for turn, question in enumerate(questions, start=1):
          history.append({"role": "user", "content": [{"text": question}]})
          body = {
              "model": "qwen4-max",
              "input": {"messages": history},
              "parameters": {
                  "result_format": "message",
                  "incremental_output": False,
                  "enable_thinking": True,
                  "thinking_display": "summarized",
                  "preserve_thinking": True,
                  "max_tokens": 8192,
              },
          }
          request = Request(
              "https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation",
              data=json.dumps(body).encode("utf-8"),
              headers={
                  "Authorization": "Bearer " + os.environ["DASHSCOPE_API_KEY"],
                  "Content-Type": "application/json",
              },
              method="POST",
          )
          with urlopen(request, timeout=120) as http_response:
              response = json.load(http_response)
          assistant_message = response["output"]["choices"][0]["message"]
          history.append(assistant_message)
          print(f"Turn {turn}")
          print("Summary:", assistant_message.get("reasoning_content", ""))
          print("Answer:", "".join(part.get("text", "") for part in assistant_message.get("content") or ""))
      ```

      ```javascript Node.js expandable
      const questions = [
          "请计算 17×23。",
          "再加 9。"
      ];
      const history = [];
      const endpoint = "https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation";

      for (const [index, question] of questions.entries()) {
        history.push({ role: "user", content: [{ text: question }] });
        const httpResponse = await fetch(endpoint, {
          method: "POST",
          headers: { "Authorization": `Bearer ${process.env.DASHSCOPE_API_KEY}`, "Content-Type": "application/json" },
          body: JSON.stringify({ model: "qwen4-max", input: { messages: history }, parameters: { result_format: "message", incremental_output: false, enable_thinking: true, thinking_display: "summarized", preserve_thinking: true, max_tokens: 8192 } }),
        });
        if (!httpResponse.ok) throw new Error(await httpResponse.text());
        const response = await httpResponse.json();
        const assistantMessage = response.output.choices[0].message;
        history.push(assistantMessage);
        console.log(`Turn ${index + 1}`);
        console.log("Summary:", assistantMessage.reasoning_content ?? "");
        console.log("Answer:", assistantMessage.content.map(part => part.text ?? "").join(""));
      }
      ```

      ```bash curl expandable
      set -euo pipefail

      history='[]'
      questions=(
        '请计算 17×23。'
        '再加 9。'
      )

      for question in "${questions[@]}"; do
        history=$(jq --arg question "$question" '. + [{role: "user", content: [{text: $question}]}]' <<< "$history")
        request=$(jq -n --argjson history "$history" '{model: "qwen4-max", input: {messages: $history}, parameters: {result_format: "message", incremental_output: false, enable_thinking: true, thinking_display: "summarized", preserve_thinking: true, max_tokens: 8192}}')
        response=$(curl --fail-with-body -sS "https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation" \
          -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
          -H "Content-Type: application/json" \
          --data "$request")
        history=$(jq -n --argjson history "$history" --argjson response "$response" \
          '$history + [$response.output.choices[0].message]')
        printf '%s\n' "$response" | jq '.output.choices[0].message | {summary: .reasoning_content, answer: [.content[].text]}'
      done
      ```
    </CodeGroup>
  </Tab>
</Tabs>

## 计费说明 <span id="billing" />

本功能不额外收费，按模型原有输入、输出 Token 计费规则计费。
