> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 联网搜索

> 让模型响应基于实时网络数据——查询天气、股票价格、近期新闻等训练数据截止日期后的内容。

由于训练数据的时效性限制，大模型无法准确回答股票价格、明日天气等实时问题，启用联网搜索后，模型将基于实时检索数据回复。

<Note>
  调用 API 前，请先[获取 API Key](/api-reference/preparation/api-key) 并[将其设置为环境变量](/api-reference/preparation/export-api-key-env)。
</Note>

## 使用方式

联网搜索支持以下四种 API 调用方式，启用参数各有不同：

| 调用方式                                 | 启用方式                                                                             |
| ------------------------------------ | -------------------------------------------------------------------------------- |
| DashScope、OpenAI 兼容 Chat Completions | 设置 `enable_search: true`，通过 `search_options` 配置 turbo、max、agent 或 agent\_max 策略。 |
| OpenAI 兼容 Responses、Anthropic 兼容     | 在 `tools` 中添加 `web_search` 工具。                                                   |

<Note>
  qwen3.7-max 等模型的联网搜索请使用[快速开始](#快速开始)中的 Responses API 或 DashScope API。
</Note>

## 快速开始

<Tabs>
  <Tab title="OpenAI 兼容 - Chat Completions">
    通过 `enable_search: true` 参数启用联网搜索。Python SDK 通过 `extra_body` 传入，Node.js SDK 作为顶层参数传入。

    <CodeGroup>
      ```python Python
      import os
      from openai import OpenAI

      client = OpenAI(
        api_key=os.getenv("DASHSCOPE_API_KEY"),
        base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
      )
      completion = client.chat.completions.create(
        model="qwen3.7-max",
        messages=[{"role": "user", "content": "杭州明天天气如何"}],
        extra_body={"enable_search": True}
      )
      print(completion.choices[0].message.content)
      ```

      ```javascript Node.js
      import OpenAI from "openai";

      const openai = new OpenAI({
        apiKey: process.env.DASHSCOPE_API_KEY,
        baseURL: "https://maas.qianwenaiapi.com/compatible-mode/v1"
      });

      async function main() {
        const completion = await openai.chat.completions.create({
          model: "qwen3.7-max",
          messages: [{ role: "user", content: "杭州明天天气如何" }],
          enable_search: true
        });
        console.log(completion.choices[0].message.content);
      }
      main();
      ```

      ```bash curl
      curl -X POST https://maas.qianwenaiapi.com/compatible-mode/v1/chat/completions \
      -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
      -H "Content-Type: application/json" \
      -d '{
        "model": "qwen3.7-max",
        "messages": [{"role": "user", "content": "杭州明天天气如何"}],
        "enable_search": true
      }'
      ```
    </CodeGroup>
  </Tab>

  <Tab title="OpenAI 兼容 - Responses API">
    在 `tools` 数组中添加 `web_search`。

    <Note>
      Responses API 支持以下模型：Qwen3.8 Max、Flash 与开源系列及 `qwen3.8-omni-flash`；Qwen3.7、Qwen3.5 系列模型（含开源模型，不含 Omni）、Qwen3.6-Plus、Qwen3.6-Flash 系列及 qwen3.6-35b-a3b；deepseek-v4.1-flash、deepseek-v4.1-flash-1017、deepseek-v4-flash-0731、deepseek-v4-pro、deepseek-v4-pro-0813；glm-5.2；kimi-k3；kimi-k3.1-pro。`qwen3.8-omni-flash` 的内置工具仅支持 `web_search`。
    </Note>

    <Note>
      通过 `web_search` 工具启用时，模型以 **agent 式多轮检索** 运行：根据问题自主发起多次 `web_search_call`，最终整合结果作答。

      **Qwen4.0 / Qwen3.8 系列的 agent 式检索**：Qwen4-Max（qwen4-max）与 Qwen3.8 系列（qwen3.8-max、qwen3.8-max-0902、qwen3.8-flash、qwen3.8-2.4t-a95b、qwen3.8-27b）在 Chat Completions/DashScope 协议下不支持 `search_strategy: agent`，但通过 Responses API 的 `web_search` 工具即可实现同等的 agent 式多轮检索能力。

      **Responses API 不使用 `search_strategy` 参数**：是否发起联网搜索、以及是否进行多轮检索，均由是否挂载 `web_search` 工具及模型自主决策决定；传入 `search_options.search_strategy` 会被静默忽略，不会触发搜索。
    </Note>

    <CodeGroup>
      ```python Python
      import os
      from openai import OpenAI

      client = OpenAI(
        api_key=os.getenv("DASHSCOPE_API_KEY"),
        base_url="https://maas.qianwenaiapi.com/compatible-mode/v1"
      )
      response = client.responses.create(
        model="qwen3.7-max",
        input="杭州天气",
        tools=[
          {"type": "web_search"}
        ],
        extra_body={"enable_thinking": True}
      )
      print(response.output_text)
      ```

      ```javascript Node.js
      import OpenAI from "openai";

      const openai = new OpenAI({
        apiKey: process.env.DASHSCOPE_API_KEY,
        baseURL: "https://maas.qianwenaiapi.com/compatible-mode/v1"
      });

      async function main() {
        const response = await openai.responses.create({
          model: "qwen3.7-max",
          input: "杭州天气",
          tools: [
            { type: "web_search" }
          ],
          enable_thinking: true
        });
        console.log(response.output_text);
      }
      main();
      ```

      ```bash curl
      curl -X POST https://maas.qianwenaiapi.com/compatible-mode/v1/responses \
      -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
      -H "Content-Type: application/json" \
      -d '{
        "model": "qwen3.7-max",
        "input": "杭州天气",
        "tools": [{"type": "web_search"}],
        "enable_thinking": true
      }'
      ```
    </CodeGroup>

    `qwen4-max` 的 Responses API 从响应顶层 `tool_usage.web_search.num_requests` 读取计费搜索次数。流式请求从 `response.completed.response.tool_usage` 读取。计数不按 `output` 项数计算。

    以 qwen4-max 请求 `杭州明天天气怎么样？` 为例，`output` 数组通常包含多次 `web_search_call`，可通过这些工具输出项观察 agent 式多轮检索；`qwen4-max` 不返回旧版 `usage.x_tools`，工具输出项数量不是计费次数：

    ```json
    {
      "output": [
        { "type": "reasoning" },
        { "type": "web_search_call", "action": { "sources": [ "..." ] } },
        { "type": "reasoning" },
        { "type": "web_search_call", "action": { "sources": [ "..." ] } },
        { "type": "message", "content": [ "..." ] }
      ]
      }
    }
    ```

    执行联网搜索后，搜索来源会在响应的 `output` 数组中 `type` 为 `web_search_call` 的元素内返回，其 `action.sources` 字段为搜索来源链接列表。可在上述示例的 `response` 基础上按如下方式提取：

    <Note>
      Responses API 暂不支持 `enable_source`、`enable_citation`、`citation_format` 参数，不会在回复内容中自动插入 `[1]` 角标。
    </Note>

    ```python Python
    # 在上述 response 的基础上提取搜索来源
    print("=" * 20 + "搜索来源" + "=" * 20)
    for item in response.output:
        if item.type == "web_search_call":
            for i, source in enumerate(item.action.sources, start=1):
                print(f"[{i}] {source.url}")
    ```
  </Tab>

  <Tab title="DashScope">
    通过 `enable_search=True` 参数启用联网搜索。

    <CodeGroup>
      ```python Python
      import os
      import dashscope

      client = dashscope.Client(
        api_key=os.getenv("DASHSCOPE_API_KEY"),
        base_url="https://maas.qianwenaiapi.com/api/v1",
      )

      response = client.chat.completions.create(
        model="qwen3.7-max",
        messages=[{"role": "user", "content": "杭州明天天气如何"}],
        enable_search=True
      )
      print(response.choices[0].message.content)
      ```

      ```java Java
      import java.util.Arrays;
      import com.alibaba.dashscope.aigc.generation.Generation;
      import com.alibaba.dashscope.aigc.generation.GenerationParam;
      import com.alibaba.dashscope.aigc.generation.GenerationResult;
      import com.alibaba.dashscope.common.Message;
      import com.alibaba.dashscope.common.Role;
      import com.alibaba.dashscope.utils.Constants;

      public class Main {
        static { Constants.baseHttpApiUrl = "https://maas.qianwenaiapi.com/api/v1"; }
        public static void main(String[] args) throws Exception {
          Generation gen = new Generation();
          Message userMsg = Message.builder()
            .role(Role.USER.getValue())
            .content("明天杭州什么天气？")
            .build();
          GenerationParam param = GenerationParam.builder()
            .apiKey(System.getenv("DASHSCOPE_API_KEY"))
            .model("qwen3.7-max")
            .messages(Arrays.asList(userMsg))
            .resultFormat(GenerationParam.ResultFormat.MESSAGE)
            .enableSearch(true)
            .build();
          GenerationResult result = gen.call(param);
          System.out.println(result.getOutput().getChoices().get(0).getMessage().getContent());
        }
      }
      ```

      ```bash curl
      curl -X POST https://maas.qianwenaiapi.com/api/v1/services/aigc/text-generation/generation \
      -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
      -H "Content-Type: application/json" \
      -d '{
        "model": "qwen3.7-max",
        "input": {
          "messages": [{"role": "user", "content": "明天杭州天气如何？"}]
        },
        "parameters": {
          "enable_search": true,
          "result_format": "message"
        }
      }'
      ```
    </CodeGroup>
  </Tab>

  <Tab title="Anthropic 兼容">
    在 `tools` 参数中添加 Anthropic 服务端的联网搜索工具（`name` 为 `web_search`）即可启用联网搜索。请求地址为 `https://maas.qianwenaiapi.com/apps/anthropic`。

    > 该方式面向 Claude Code 等 Anthropic 官方客户端。在客户端中直接用自然语言提问即可触发联网搜索，无需额外配置。

    > 使用 Anthropic SDK 或 HTTP 直接调用时，需在 `system` 中传入客户端标识 `x-anthropic-billing-header: cc_entrypoint=cli;`，否则联网搜索不生效。

    > <strong>关于工具版本号</strong>：`type` 中的日期后缀（例如 `web_search_20250305`）由 Anthropic 官方客户端的版本决定，客户端升级后可能改用其他日期的版本号。千问AI平台按工具类别识别该工具，不校验具体的日期后缀，因此无需将 `type` 固定为某一版本，与客户端实际发送的值保持一致即可。

    ```python
    # 导入依赖与创建客户端...
    message = client.messages.create(
        model="qwen4-max",
        max_tokens=2048,
        # 传入客户端标识
        system=[{"type": "text", "text": "x-anthropic-billing-header: cc_entrypoint=cli;"}],
        messages=[{"role": "user", "content": "杭州明天天气如何"}],
        tools=[
            {
                # 日期后缀由客户端版本决定，此处以 Claude Code 当前使用的版本为例
                "type": "web_search_20250305",
                "name": "web_search",
                # 可选，单次请求最多检索次数
                "max_uses": 8
            }
        ]
    )
    ```

    模型的检索过程通过 `server_tool_use`（检索请求）和 `web_search_tool_result`（检索结果）内容块返回，检索次数记录在 `usage.server_tool_use.web_search_requests` 中。
  </Tab>
</Tabs>

## 多模态模型的联网搜索

Qwen3.8 Max、Flash 与开源系列、Qwen3.7-Flash、Qwen3.7-Plus、Qwen3.6 系列、Qwen3.5 系列（含 qwen3.5-plus、qwen3.5-flash、qwen3.5-omni 系列与千问开源模型）等模型支持图片、视频等多模态输入，属于多模态模型。这类模型需通过**多模态接口**（`multimodal-generation` 端点）调用：Python SDK 2.0 使用 `client.multimodal.chat.create`，Java 使用 `MultiModalConversation`，而不能使用面向纯文本模型的 `Generation`（`text-generation` 端点）。多模态模型的基础调用方式可参见[视觉推理](/developer-guides/multimodal/vision)、[图像与视频理解](/developer-guides/getting-started/text-generation-models#图像与视频理解)。

搜索策略因系列而异：qwen3.5-omni 系列仅支持 `agent` 策略；`qwen4-max`、`qwen3.8-max`、`qwen3.8-max-0902`、`qwen3.8-flash`、`qwen3.8-2.4t-a95b` 和 `qwen3.8-27b` 在多模态接口下不支持 `agent` 策略（使用默认的 `turbo` 或 `max`），如需对 Qwen4.0、Qwen3.8 使用 agent 检索，请改用 [Responses API 的联网搜索](#快速开始)；本节列出的其余模型支持 `turbo`、`max`、`agent` 策略。

<Note>
  若通过 `text-generation` 端点调用上述多模态模型，会返回 `400 url error, please check url`，请改用多模态接口（`multimodal-generation` 端点，Python 为 `client.multimodal.chat.create`，Java 为 `MultiModalConversation`）。

  Java SDK 的 `MultiModalConversationParam` 提供 `enableSearch(true)` 用于开启联网搜索，但未提供 `searchOptions()` 方法，需通过通用参数 `parameter("search_options", ...)` 注入搜索策略等配置；Python 的 `client.multimodal.chat.create` 可直接传入 `search_options`。

  多模态模型开启联网搜索时需使用**流式调用**（Java 使用 `streamCall`，Python 设置 `stream=True`），否则会返回 `Non-streaming mode does not support Web Search` 报错。
</Note>

<CodeGroup>
  ```python Python
  import os
  import dashscope

  client = dashscope.Client(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://maas.qianwenaiapi.com/api/v1",
  )

  stream = client.multimodal.chat.create(
    model="qwen3.5-plus",
    messages=[{"role": "user", "content": [{"text": "杭州今天天气如何"}]}],
    enable_search=True,
    search_options={
      # qwen3.5-omni 系列需设为 agent；Qwen3.8 系列在多模态接口下不支持 agent，保持默认即可
      "search_strategy": "agent",
      "enable_source": True,
    },
    stream=True,
  )
  for chunk in stream:
    content = chunk.choices[0].delta.content or ""
    print(content)
  ```

  ```java Java
  // dashscope SDK >= 2.19.0
  import java.util.Arrays;
  import java.util.Collections;
  import io.reactivex.Flowable;
  import com.alibaba.dashscope.aigc.multimodalconversation.MultiModalConversation;
  import com.alibaba.dashscope.aigc.multimodalconversation.MultiModalConversationParam;
  import com.alibaba.dashscope.aigc.multimodalconversation.MultiModalConversationResult;
  import com.alibaba.dashscope.aigc.generation.SearchOptions;
  import com.alibaba.dashscope.common.MultiModalMessage;
  import com.alibaba.dashscope.common.Role;

  public class Main {
    public static void main(String[] args) throws Exception {
      MultiModalConversation conv = new MultiModalConversation();
      MultiModalMessage userMsg = MultiModalMessage.builder()
        .role(Role.USER.getValue())
        .content(Arrays.asList(Collections.singletonMap("text", "杭州今天天气如何")))
        .build();
      SearchOptions searchOptions = SearchOptions.builder()
        // qwen3.5-omni 系列需设为 agent；Qwen3.8 系列在多模态接口下不支持 agent，保持默认即可
        .searchStrategy("agent")
        .enableSource(true)
        .build();
      MultiModalConversationParam param = MultiModalConversationParam.builder()
        .apiKey(System.getenv("DASHSCOPE_API_KEY"))
        .model("qwen3.5-plus")
        .messages(Arrays.asList(userMsg))
        .enableSearch(true)
        .parameter("search_options", searchOptions)
        .incrementalOutput(true)
        .build();
      Flowable<MultiModalConversationResult> result = conv.streamCall(param);
      result.blockingForEach(message ->
        System.out.print(message.getOutput().getChoices().get(0).getMessage().getContent()));
    }
  }
  ```
</CodeGroup>

## 支持的模型

支持联网搜索的模型如下。支持多模态输入的模型（Qwen3.8 Max、Flash 与开源系列、Qwen3.7-Flash/Plus、Qwen3.6 系列、Qwen3.5 系列及千问开源模型等）需通过多模态接口调用，参见[多模态模型的联网搜索](#多模态模型的联网搜索)。

**千问系列**

| 模型系列                  | 可用模型                                                                                                                                                                             |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Qwen4.0 / Qwen3.8 Max | qwen4-max、qwen3.8-max、qwen3.8-max-0902（`search_strategy` 不支持 `agent`；如需 agent 检索，请通过 [Responses API](#快速开始) 使用 `web_search` 工具）                                                  |
| Qwen3.8 Flash         | qwen3.8-flash（`search_strategy` 不支持 `agent`；如需 agent 检索，请通过 [Responses API](#快速开始) 使用 `web_search` 工具）                                                                           |
| Qwen3.8 开源            | qwen3.8-2.4t-a95b、qwen3.8-27b（`search_strategy` 不支持 `agent`；如需 agent 检索，请通过 [Responses API](#快速开始) 使用 `web_search` 工具）                                                           |
| Qwen3.6 开源            | qwen3.6-27b、qwen3.6-35b-a3b                                                                                                                                                      |
| Qwen3.5 开源            | qwen3.5-27b、qwen3.5-35b-a3b、qwen3.5-122b-a10b、qwen3.5-397b-a17b                                                                                                                  |
| Qwen3.7 Max           | qwen3.7-max、qwen3.7-max-preview、qwen3.7-max-2026-05-17 及之后版本                                                                                                                     |
| Qwen3.7 Plus          | qwen3.7-plus、qwen3.7-plus-2026-05-26 及之后版本                                                                                                                                       |
| Qwen3.6 Plus          | qwen3.6-plus、qwen3.6-plus-2026-04-02 及之后版本                                                                                                                                       |
| Qwen3.5 Plus          | qwen3.5-plus、qwen3.5-plus-2026-02-15 及之后版本                                                                                                                                       |
| Qwen3.7 Flash         | qwen3.7-flash、qwen3.7-flash-2026-07-15 及之后版本                                                                                                                                     |
| Qwen3.6 Flash         | qwen3.6-flash、qwen3.6-flash-2026-04-16 及之后版本                                                                                                                                     |
| Qwen3.5 Flash         | qwen3.5-flash、qwen3.5-flash-2026-02-23 及之后版本                                                                                                                                     |
| Qwen Max              | qwen-max 及之后的快照版本（不支持 `agent` 策略，也不支持 Responses、Anthropic 协议的 `web_search`）                                                                                                      |
| Qwen Plus             | qwen-plus、qwen-plus-latest、qwen-plus-2025-07-14 及之后版本（Responses 协议支持，不含 qwen-plus-2025-01-25；Anthropic 协议不支持）                                                                    |
| Qwen Flash            | qwen-flash、qwen-flash-2025-07-28 及之后版本（Responses 协议支持；Anthropic 协议不支持）                                                                                                           |
| Qwen Omni             | qwen3.8-omni-flash、qwen3.5-omni-plus、qwen3.5-omni-plus-2026-03-15、qwen3.5-omni-flash、qwen3.5-omni-flash-2026-03-15（搜索策略需设为 `agent`）                                              |
| Qwen Omni Realtime    | qwen3.8-omni-flash-realtime、qwen3.5-omni-plus-realtime、qwen3.5-omni-plus-realtime-2026-03-15、qwen3.5-omni-flash-realtime、qwen3.5-omni-flash-realtime-2026-03-15（搜索策略需设为 `agent`） |
| 角色扮演                  | qwen-plus-character、qwen-flash-character、qwen-flash-character-2026-02-26（不支持 `agent` 策略）                                                                                         |

2025 年 7 月后发布的 Qwen Max、Qwen Plus、Qwen Flash 模型自动支持联网搜索。

**第三方模型**

| 提供商      | 可用模型                                                                                                                                                                                       |
| -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| DeepSeek | deepseek-v4.1-flash、deepseek-v4.1-flash-1017、deepseek-v4-pro-0813、deepseek-v4-pro、deepseek-v4-flash-0731（均支持 `agent` / `agent_max` 策略，以及 Responses、Anthropic 协议的 `web_search`）             |
| GLM      | glm-5.2（通过 Responses、Anthropic 协议的 `web_search` 联网搜索）                                                                                                                                      |
| Kimi     | kimi-k3.1-pro（支持 Responses `web_search` 和 Anthropic `web_search`，不支持 Chat Completions `enable_search`）；kimi-k3（支持 Responses、Anthropic 的 `web_search`，不支持 Chat Completions `enable_search`） |

## 核心能力

除基础搜索外，联网搜索还支持以下高级功能。DashScope 协议支持所有功能；OpenAI 兼容协议（Chat Completions）不支持返回搜索来源、角标标注等功能。

| 功能         | DashScope | OpenAI 兼容-Chat | OpenAI 兼容-Responses |
| ---------- | :-------: | :------------: | :-----------------: |
| 基础联网搜索     | 支持        | 支持             | 支持                  |
| 强制联网搜索     | 支持        | 支持             | 不支持                 |
| 设置搜索量级策略   | 支持        | 支持             | 不支持                 |
| 垂域搜索       | 支持        | 支持             | 不支持                 |
| 搜索时效性      | 支持        | 支持             | 不支持                 |
| 限定来源站点     | 支持        | 支持             | 不支持                 |
| 自然语言控制检索范围 | 支持        | 支持             | 不支持                 |
| 返回搜索来源     | 支持        | 不支持            | 不支持                 |
| 角标引用标注     | 支持        | 不支持            | 不支持                 |
| 提前返回搜索来源   | 支持        | 不支持            | 不支持                 |
| 图文混合输出     | 支持        | 支持             | 不支持                 |

## 搜索量级策略

通过 `search_options` 中的 `search_strategy` 字段控制搜索行为：

- **`turbo`**（默认）：兼顾响应速度与搜索效果，适用于大多数场景。
- **`max`**：调用多源搜索引擎，结果更详尽，响应时间更长。
- **`agent`**：多轮信息检索与整合，模型自主决定搜索时机和频次，适合复杂查询和英文场景。启用时仅支持 `enable_source`，其他联网搜索功能不可用，每次调用额外收费。该策略适用于 Qwen3.5 系列（含开源模型与 Omni 系列）、Qwen3.6 系列、Qwen3.7 系列、DeepSeek V4/V4.1 系列模型，通过 text 端点调用时需使用流式调用。`qwen4-max`、`qwen3.8-max`、`qwen3.8-max-0902`、`qwen3.8-flash`、`qwen3.8-2.4t-a95b` 和 `qwen3.8-27b` 在 Chat Completions/DashScope 协议下不支持 `search_strategy: agent`，但可通过 [Responses API 的联网搜索](#快速开始) 使用 `web_search` 工具实现 agent 式多轮检索。角色扮演模型不支持 `agent` 策略。

<Note>
  不同模型处理时效性数据的能力存在差异。`qwen3.7-max` 具备日期推理能力，能识别非交易日并提示无数据；`qwen-max` 不具备该能力，会直接返回搜索获取的股价数据。股票等强时效性查询建议使用 `qwen3.7-max` 或更新版本的模型。
</Note>

<Tabs>
  <Tab title="OpenAI 兼容">
    ```python Python {5}
    extra_body={
      "enable_search": True,
      "search_options": {
        "search_strategy": "max"  # turbo（默认）/ max / agent
      }
    }
    ```
  </Tab>

  <Tab title="DashScope">
    ```python Python {4-5}
    search_options={
      "search_strategy": "max",
      "enable_source": True
    }
    ```
  </Tab>
</Tabs>

## 强制联网搜索

默认情况下，模型会自行判断是否联网。设置 `forced_search: true` 可强制执行搜索，适用于强依赖实时信息的场景。

<Tabs>
  <Tab title="OpenAI 兼容">
    ```python Python {3}
    extra_body={
      "enable_search": True,
      "search_options": {"forced_search": True}
    }
    ```
  </Tab>

  <Tab title="DashScope">
    ```python Python {2}
    search_options={
      "forced_search": True
    }
    ```
  </Tab>
</Tabs>

## 获取搜索来源与引用标注

以上 `enable_source`、`enable_citation`、`citation_format` 参数仅支持 DashScope 调用方式。Responses API 暂不支持上述 `enable_citation` 角标标注（不会在回复内容中自动插入 `[1]` 角标），但搜索来源会在响应中自动返回。

1. **返回搜索来源**：设置 `enable_source: true`，响应的 `search_info.search_results` 包含来源列表，每项含 `index`、`title`、`url`。
2. **角标标注**：在 `enable_source: true` 的前提下，设置 `enable_citation: true`，回复正文中出现 `[1]` 等角标。
3. **角标样式**：通过 `citation_format` 设置，可选 `"[<number>]"`（默认）或 `"[ref_<number>]"`。

<CodeGroup>
  ```python Python
  import os
  import dashscope

  client = dashscope.Client(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://maas.qianwenaiapi.com/api/v1",
  )

  response = client.chat.completions.create(
    model="qwen-plus",
    messages=[{"role": "user", "content": "杭州明天天气是什么？"}],
    enable_search=True,
    search_options={
      "enable_source": True,
      "enable_citation": True,
      "citation_format": "[ref_<number>]"
    }
  )
  for web in response.search_info.search_results:
    print(f"[{web.index}]: [{web.title}]({web.url})")
  print(response.choices[0].message.content)
  ```

  ```java Java
  SearchOptions searchOptions = SearchOptions.builder()
    .enableSource(true)
    .enableCitation(true)
    .citationFormat("[ref_<number>]")
    .build();
  ```

  ```bash curl
  curl -X POST https://maas.qianwenaiapi.com/api/v1/services/aigc/text-generation/generation \
  -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen-plus",
    "input": {"messages": [{"role": "user", "content": "杭州明天天气是什么？"}]},
    "parameters": {
      "enable_search": true,
      "search_options": {
        "enable_source": true,
        "enable_citation": true,
        "citation_format": "[ref_<number>]"
      },
      "result_format": "message"
    }
  }'
  ```
</CodeGroup>

## 垂域搜索

设置 `enable_search_extension: true` 可为天气、股票等结构化查询检索垂直领域数据，比通用搜索结果更精准。DashScope Java SDK 不支持此参数。

| 领域       | 说明               | 示例                 |
| -------- | ---------------- | ------------------ |
| 天气       | 实时、未来及历史天气       | 杭州天气               |
| 股票       | A 股、港股、美股实时/历史行情 | 沪指昨天收盘点数           |
| 汇率       | 多币种最新汇率          | 人民币与美元的汇率          |
| 油价       | 全国各地最新汽柴油价格      | 杭州油价               |
| 万年历      | 农历、节气、吉凶宜忌       | 今天是农历几号            |
| 金价 / 银价  | 最新及历史行情          | 金价多少钱了             |
| 彩票       | 双色球、大乐透等开奖结果     | 最新一期双色球开奖结果        |
| 电视剧 / 电影 | 主流平台最新资讯         | 近期热播电视剧            |
| 车牌限行     | 根据车牌号查询当日限行      | 浙Axxxxxx，今天是否在杭州限行 |
| 足球赛事     | 英超、西甲等赛程与积分榜     | 英超现在哪支球队排名第一       |

<Tabs>
  <Tab title="OpenAI 兼容">
    ```python Python {3}
    extra_body={
      "enable_search": True,
      "search_options": {"enable_search_extension": True}
    }
    ```
  </Tab>

  <Tab title="DashScope">
    ```python Python {3-4}
    search_options={
      "enable_search_extension": True,
      "enable_source": True  # 垂域数据在 search_info["extra_tool_info"] 中返回
    }
    ```
  </Tab>
</Tabs>

## 搜索时效性

通过 `freshness` 参数限制搜索来源的时间范围，过滤超出范围的历史网页。仅对 `search_strategy: turbo` 生效。

**可选值**：`7`、`30`、`180`、`365`（天数）；不设置则不限制时间范围。

**支持的模型**：qwen3.7-max、qwen-plus、qwen-flash、qwen-plus-character、qwen-flash-character、qwen-flash-character-2026-02-26

<Tabs>
  <Tab title="OpenAI 兼容">
    ```python Python {4-5}
    extra_body={
      "enable_search": True,
      "search_options": {
        "search_strategy": "turbo",
        "freshness": 7  # 仅检索最近 7 天内的内容
      }
    }
    ```
  </Tab>

  <Tab title="DashScope">
    ```python Python {3-4}
    search_options={
      "search_strategy": "turbo",
      "freshness": 7,
      "enable_source": True
    }
    ```
  </Tab>
</Tabs>

## 限定来源站点

通过 `assigned_site_list` 将搜索限定在指定网站列表，最多配置 25 个站点。仅对 `search_strategy: turbo` 生效。当指定站点内无相关内容时，模型将使用自身知识回答。

<Note>
  DashScope Java SDK 不支持此参数。
</Note>

**支持的模型**：qwen3.7-max、qwen-plus、qwen-flash、qwen-plus-character、qwen-flash-character、qwen-flash-character-2026-02-26

<Tabs>
  <Tab title="OpenAI 兼容">
    ```python Python {4-5}
    extra_body={
      "enable_search": True,
      "search_options": {
        "search_strategy": "turbo",
        "assigned_site_list": ["baidu.com", "sina.cn"]
      }
    }
    ```
  </Tab>

  <Tab title="DashScope">
    ```python Python {3-5}
    search_options={
      "search_strategy": "turbo",
      "enable_source": True,
      "assigned_site_list": ["baidu.com", "sina.cn"]
    }
    ```
  </Tab>
</Tabs>

## 自然语言控制检索范围

通过 `prompt_intervene` 参数用自然语言引导搜索方向，适用于限定主题或地域的场景。

**支持的模型**：qwen3.7-max、qwen-plus、qwen-flash、qwen-plus-character、qwen-flash-character、qwen-flash-character-2026-02-26。DashScope Java SDK 不支持此参数。

<Tabs>
  <Tab title="OpenAI 兼容">
    ```python Python {4-7}
    extra_body={
      "enable_search": True,
      "search_options": {
        "search_strategy": "turbo",
        "intention_options": {
          "prompt_intervene": "仅检索AI技术相关内容"
        }
      }
    }
    ```
  </Tab>

  <Tab title="DashScope">
    ```python Python {3-7}
    search_options={
      "search_strategy": "turbo",
      "enable_source": True,
      "intention_options": {
        "prompt_intervene": "仅检索AI技术相关内容"
      }
    }
    ```
  </Tab>
</Tabs>

## 提前返回搜索来源

仅支持 DashScope 流式调用（不支持 OpenAI 兼容协议和 Java SDK）。在流式场景下，从获取搜索结果到生成首个 token 通常有 0.5 秒以上的延迟。设置 `prepend_search_result: true` 可在获取到搜索结果后立刻将其作为首个数据包返回，降低首包延时。

```python Python
import os
import dashscope

client = dashscope.Client(
  api_key=os.getenv("DASHSCOPE_API_KEY"),
  base_url="https://maas.qianwenaiapi.com/api/v1",
)

stream = client.chat.completions.create(
  model="qwen-plus",
  messages=[{"role": "user", "content": "杭州明天天气是什么？"}],
  enable_search=True,
  search_options={
    "enable_source": True,
    "prepend_search_result": True  # 首包仅包含搜索来源
  },
  stream=True
)

first_chunk = True
for chunk in stream:
  if first_chunk:
    search_info = chunk.search_info
    if search_info and search_info.search_results:
      print(f"已阅读 {len(search_info.search_results)} 个页面")
      for web in search_info.search_results:
        print(f"[{web.index}]: [{web.title}]({web.url})")
      first_chunk = False
  content = chunk.choices[0].delta.content or ""
  print(content, end="")
```

## 图文混合输出

设置 `enable_text_image_mixed: true` 可让模型在回复中嵌入相关图片（以 HTML `<img>` 标签形式）。此参数与 `enable_search` 相互独立，无需同时启用。DashScope Java SDK 不支持此参数。

**支持的模型**：qwen-max、qwen-plus-latest、qwen-flash

<Tabs>
  <Tab title="OpenAI 兼容">
    ```python Python {4}
    completion = client.chat.completions.create(
      model="qwen-plus-latest",
      messages=[{"role": "user", "content": "介绍一下杭州西湖"}],
      extra_body={"enable_text_image_mixed": True}
    )
    ```
  </Tab>

  <Tab title="DashScope">
    ```python Python {5}
    response = client.chat.completions.create(
      model="qwen-plus-latest",
      messages=[{"role": "user", "content": "介绍一下杭州西湖"}],
      # 启用图文混合输出（非签名参数统一通过 parameters 传入）
      parameters={"enable_text_image_mixed": True},
    )
    ```
  </Tab>
</Tabs>

## 深度思考 + 联网搜索

联网搜索可与深度思考模式结合使用，适合行业趋势分析、多源信息整合等复杂任务。模型获取检索内容后先推理再生成回复，用户可观察推理路径。

**支持联网搜索的深度思考模型**

- **千问Max**：qwen3.7-max
- **千问开源**：qwen3.8-2.4t-a95b、qwen3.8-27b
- **千问Plus**：qwen-plus、qwen-plus-latest、qwen-plus-2025-07-14 及之后的快照版本
- **千问Flash**：qwen-flash、qwen-flash-2025-07-28 及之后的快照版本
- **DeepSeek**：deepseek-v4.1-flash、deepseek-v4.1-flash-1017、deepseek-v4-pro-0813、deepseek-v4-pro、deepseek-v4-flash-0731（其中 deepseek-v4.1-flash、deepseek-v4.1-flash-1017、deepseek-v4-pro-0813、deepseek-v4-flash-0731 同时支持 Responses API）

<CodeGroup>
  ```python Python (OpenAI 兼容)
  import os
  from openai import OpenAI

  client = OpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
  )
  completion = client.chat.completions.create(
    model="qwen-plus",
    messages=[{"role": "user", "content": "结合近期AI热点新闻，预测AI的发展趋势"}],
    extra_body={
      "enable_thinking": True,
      "enable_search": True,
      "search_options": {
        "forced_search": True,
        "search_strategy": "max"
      }
    },
    stream=True,
    stream_options={"include_usage": True}
  )

  is_answering = False
  for chunk in completion:
    if not chunk.choices:
      print(chunk.usage)
      continue
    delta = chunk.choices[0].delta
    if hasattr(delta, "reasoning_content") and delta.reasoning_content:
      print(delta.reasoning_content, end="", flush=True)
    elif delta.content:
      if not is_answering:
        print("\n--- 回复 ---")
        is_answering = True
      print(delta.content, end="", flush=True)
  ```

  ```python Python (DashScope)
  import os
  import dashscope

  client = dashscope.Client(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://maas.qianwenaiapi.com/api/v1",
  )

  stream = client.chat.completions.create(
    model="qwen-plus",
    messages=[{"role": "user", "content": "结合近期AI热点新闻，预测AI的发展趋势"}],
    enable_thinking=True,
    enable_search=True,
    search_options={
      "forced_search": True,
      "enable_source": True,
      "enable_citation": True,
      "citation_format": "[ref_<number>]",
      "search_strategy": "max"
    },
    stream=True
  )

  is_answering, is_first = False, True
  for chunk in stream:
    if is_first:
      search_info = chunk.search_info
      if search_info and search_info.search_results:
        for web in search_info.search_results:
          print(f"[{web.index}]: [{web.title}]({web.url})")
        is_first = False
    delta = chunk.choices[0].delta
    rc = delta.reasoning_content or ""
    content = delta.content or ""
    if rc:
      print(rc, end="", flush=True)
    elif content:
      if not is_answering:
        print("\n--- 回复 ---")
        is_answering = True
      print(content, end="", flush=True)
  ```
</CodeGroup>

## 限流说明

联网搜索限流为 15 RPS（每秒请求数），按千问AI平台账号维度计算（所有 API Key 的联网搜索请求总和，不区分模型）。超出限制时 API 不会报错，但搜索链路不会触发。

<Warning>
  **触发限流**：账号的请求频率超过了 15 RPS。API 不会报错，但会跳过搜索步骤，请控制请求频率。
</Warning>

## 常见问题

> 名称为 `count` 的字段在意图判定阶段即被置位，不代表检索已实际完成，不作为计费或对账依据。Qwen4 和 Anthropic 返回的计次字段分别为 `num_requests` 和 `web_search_requests`，详见[账单次数与 API 返回次数不一致](#faq-search-billing-count-mismatch-title)。

### Q：如何判断是否执行了搜索？

A：分两层判断：

- **是否触发了搜索**

  - DashScope：响应包含 `search_info` 字段，`usage` 中包含 `plugins` 字段。
  - Chat Completions：设置 `include_tool_usage: true`，通过 `usage.x_tools.search.count` 查看搜索计数。
  - Responses：根据响应结构，通过 `usage.x_tools.web_search.count` 或顶层 `tool_usage.web_search.num_requests` 查看搜索次数。
  - Anthropic：通过 `usage.server_tool_use.web_search_requests` 查看搜索次数。
  - 未触发搜索时，上述字段均不返回。
- **是否检索到内容**

  - DashScope：查看 `search_info.search_results`。触发限流等情况下，`search_info` 仍可能返回，但 `search_results` 为空。
  - Responses：查看 `web_search_call.action.sources`。
  - Anthropic：查看 `web_search_tool_result.content` 中的来源 URL。
  - 输入 Token 数量：对比是否增加，判断是否注入了网页内容。

  例如：提问"杭州天气"，未联网时输入 Token 为 10，联网搜索后输入 Token 变为 1953。

### Q：账单的联网搜索次数与 API 返回的搜索次数不一致，如何对账？ <span id="faq-search-billing-count-mismatch-title" />

A：不同协议和模型返回的搜索计次字段不同：

- DashScope：`usage.plugins.search.count`。
- Chat Completions：`usage.x_tools.search.count`。
- Responses：根据响应结构，通过 `usage.x_tools.web_search.count` 或顶层 `tool_usage.web_search.num_requests` 查看。
- Anthropic：`usage.server_tool_use.web_search_requests`。

其中，名称为 `count` 的字段表示本轮对话经意图判定需要联网搜索，不代表检索已实际完成。即使触发限流或检索未返回结果，仍可能返回计数；`num_requests` 和 `web_search_requests` 表示 API 返回的搜索请求次数。

账单以搜索服务实际完成检索并正常返回结果为计费依据。API 返回的计次字段用于观察调用情况，<strong>对账请以账单出账数据为准</strong>。

### Q：为何输入英文无法执行联网搜索？

平台正在持续优化联网的判定流程对于英文的支持。当前建议使用中文提问，或在输入英文时[强制联网搜索](#强制联网搜索)。

## 计费

计费涉及两个方面：

- **模型调用费用**：联网搜索获取的网页内容会追加到 prompt 中，增加输入 token 数量，按模型标准价格计费。详见[计费说明](/developer-guides/getting-started/pricing)。

- **搜索调用费用**（每 1,000 次）：

  <Note>
    使用 Responses API 方式时，联网搜索工具的计费与 `agent` 策略相同。
  </Note>

  <Note>
    以下价格为目录价。具体优惠活动及折扣价格请前往[模型市场](https://www.qianwenai.com/models)查看。
  </Note>

  同一千问AI平台账号的前 2000 次联网搜索调用免费。每个账号仅享受一次，不按月刷新，额度用尽后按现行规则计费。适用范围包括联网搜索 `enable_search`（`search_strategy` 为 `turbo` 或 `max` 策略）和联网搜索 MCP。

| 策略（`search_strategy`） | 功能          | 费用               |
| --------------------- | ----------- | ---------------- |
| `turbo`（默认）           | 兼顾速度与效果     | 3元               |
| `max`                 | 多源搜索，结果更全面  | 4元               |
| `agent`               | 多轮检索与信息整合   | 4元               |
| `agent_max`（限时优惠）     | 包含联网搜索与网页抓取 | 联网搜索 4元；网页抓取限时免费 |

  `standard`、`pro` 按 `turbo` 策略计费，`pro_max`、`pro_ultra` 按 `max` 策略计费。这些取值已不推荐使用。

## 错误码

如果调用失败，请参阅[错误码](/api-reference/preparation/error-messages)。
