> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 决策模型 API 参考

> 调用 POST /compatible-mode/v1/systemone 接口使用千问AI平台决策模型（decision-model / decision-model-preview），一次前向返回分类、评分、是非判断及其概率分布与置信度，不生成文本。

## 前提条件

已创建 API Key 并配置为环境变量 `DASHSCOPE_API_KEY`。配置方法请参见[配置 API Key 到环境变量](/api-reference/preparation/export-api-key-env)。

## 请求说明

<strong>协议</strong>：TypeSafe System One（`POST /compatible-mode/v1/systemone`）

一次请求携带业务 `state` 与若干 typed 问题（`choice` / `noul` / `score`），模型一次前向返回每个问题的判定结果与概率分布，其中 `choice` 与 `score` 额外返回置信度，**不生成文本**，因此延迟与成本与输出长度无关。

<Note>
  `decision-model` 与 `decision-model-preview` 均不支持流式输出、Function Calling、联网搜索和结构化输出。模型输出为结构化决策结果（概率分布与置信度），不生成文本。
</Note>

`decision-model` 与 `decision-model-preview` 的模型能力、上下文与价格，详见 [decision-model 模型信息](/models/decision-model-stable) 和 [decision-model-preview 模型信息](/models/decision-model-preview)。

DashScope SDK 已支持决策模型：Python SDK 2.0.1 及以上版本提供 `client.decision.create` 接口，Java SDK 2.23.3 及以上版本提供 `com.alibaba.dashscope.decision` 包。

## OpenAPI

````yaml post /compatible-mode/v1/systemone
openapi: 3.1.0
info:
  title: 决策模型 API
  description: 调用 POST /compatible-mode/v1/systemone 接口使用千问AI平台决策模型（decision-model / decision-model-preview），一次前向完成分类、是非判断与评分，并返回概率分布与置信度，不生成文本。适用于工单分流、内容审核、智能体路由与结果校验等高频结构化决策场景。
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
    description: 中国
security:
  - BearerAuth: []
paths:
  /compatible-mode/v1/systemone:
    post:
      summary: 决策模型推理
      description: |-
        一次请求携带业务 `state` 与若干 typed 问题（`choice` / `noul` / `score`），模型一次前向返回每个问题的判定结果与概率分布，其中 `choice` 与 `score` 额外返回置信度，**不生成文本**，因此延迟与成本与输出长度无关。

        **接口限制与建议**

        - 问题数上限 16（延迟随问题数近线性增长）。
        - `choice` 选项 ≤ 255。
        - `score` 等级 2–255（建议 3–7 级）。
        - 上下文上限 `decision-model` 为 268,288 Token；`decision-model-preview` 为 65,536 Token，超长 `state` 会被拒绝。
      operationId: decisionModelSystemOne
      tags:
        - 决策模型
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/DecisionModelRequest"
      responses:
        "200":
          description: 成功返回决策结果
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DecisionModelResponse"
              examples:
                工单分流示例:
                  value:
                    model: decision-model
                    request_id: 7b986c65-b223-9341-b5f0-b988e27ecaac
                    answers:
                      department:
                        type: choice
                        choice: billing
                        confidence: 0.88
                        probabilities:
                          billing: 0.94
                          technical: 0.06
                      escalate:
                        type: noul
                        noul: 0.99
                      severity:
                        type: score
                        score: 2.25
                        confidence: 0.91
                        legend:
                          "0": 轻微问题，不影响功能
                          "1": 部分功能受影响，但存在替代方案
                          "2": 核心功能不可用，没有替代方案
                          "3": 造成严重业务或安全影响
                        probabilities:
                          "0": 0
                          "1": 0.01
                          "2": 0.73
                          "3": 0.26
                    usage:
                      input_tokens: 125
                    latency_ms: 52.9
        "400":
          description: 请求参数错误
      x-codeSamples:
        - lang: curl
          label: 图像输入（图片 URL）
          source: |-
            curl -sS -X POST https://maas.qianwenaiapi.com/compatible-mode/v1/systemone \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H 'Content-Type: application/json' \
              -d '{
                "model": "decision-model",
                "state": "请看图片内容做判断。",
                "image": {"url": "https://dashscope.oss-cn-beijing.aliyuncs.com/images/dog_and_girl.jpeg"},
                "questions": {
                  "animal": {
                    "type": "choice",
                    "instructions": "图中有什么？",
                    "criteria": {"dog": "狗", "cat": "猫", "other": "其他"}
                  }
                }
              }'
        - lang: python
          label: 图像输入（Base64）
          source: |-
            import base64
            import json
            import os
            import urllib.request

            with open("/path/to/screenshot.png", "rb") as image_file:
                img_b64 = base64.b64encode(image_file.read()).decode()

            body = {
                "model": "decision-model",
                "state": "请根据工单截图判断用户遇到的问题。",
                "image": {"url": f"data:image/png;base64,{img_b64}"},
                "questions": {
                    "error_code": {
                        "type": "choice",
                        "instructions": "截图中显示的错误码是什么？",
                        "criteria": {"E-7788": "磁盘空间不足", "500": "HTTP 500", "other": "其他或未出现"},
                    },
                    "escalate": {"type": "noul", "instructions": "是否需要立即通知值班人员？"},
                    "severity": {
                        "type": "score",
                        "instructions": "问题严重程度？",
                        "criteria": ["轻微", "部分功能受影响", "核心功能不可用", "严重业务/安全影响"],
                    },
                },
            }
            request = urllib.request.Request(
                "https://maas.qianwenaiapi.com/compatible-mode/v1/systemone",
                data=json.dumps(body).encode(),
                headers={
                    "Authorization": f"Bearer {os.environ['DASHSCOPE_API_KEY']}",
                    "Content-Type": "application/json",
                },
            )
            with urllib.request.urlopen(request) as response:
                print(json.dumps(json.load(response), ensure_ascii=False, indent=2))
        - lang: curl
          label: cURL
          source: |-
            curl -sS -X POST https://maas.qianwenaiapi.com/compatible-mode/v1/systemone \
              -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
              -H 'Content-Type: application/json' \
              -d '{
                "model": "decision-model",
                "state": {"ticket_id": "T-1001", "content": "订单支付后超过 24 小时仍未到账，用户无法继续使用核心服务，要求立即处理。"},
                "questions": {
                  "department": {"type": "choice", "instructions": "应该由哪个团队处理？",
                                 "criteria": {"billing": "支付、退款和账单问题", "technical": "产品故障和集成问题"}},
                  "escalate":   {"type": "noul",  "instructions": "是否需要立即通知值班人员？"},
                  "severity":   {"type": "score", "instructions": "这个问题有多严重？",
                                 "criteria": ["轻微问题，不影响功能", "部分功能受影响，但存在替代方案",
                                              "核心功能不可用，没有替代方案", "造成严重业务或安全影响"]}
                }
              }'
        - lang: python
          label: Python
          source: |-
            import os
            from typesafe_sdk import TypeSafeClient

            client = TypeSafeClient(
                api_key=os.environ["DASHSCOPE_API_KEY"],
                base_url="https://maas.qianwenaiapi.com/compatible-mode",
            )

            result = client.system_one(
                model="decision-model",
                state={"ticket_id": "T-1001", "content": "订单支付后超过 24 小时仍未到账，用户无法继续使用核心服务。"},
                questions={
                    "department": {"type": "choice", "instructions": "应该由哪个团队处理？",
                                   "criteria": {"billing": "支付、退款和账单问题", "technical": "产品故障和集成问题"}},
                    "escalate": {"type": "noul", "instructions": "是否需要立即通知值班人员？"},
                    "severity": {"type": "score", "instructions": "这个问题有多严重？",
                                 "criteria": ["轻微问题，不影响功能", "部分功能受影响，但存在替代方案",
                                              "核心功能不可用，没有替代方案", "造成严重业务或安全影响"]},
                },
            )

            print(result.answers["department"])   # choice, confidence, probabilities
            print(result.answers["escalate"])     # noul P(yes)
            print(result.answers["severity"])     # score, legend, probabilities
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: 千问AI平台 API Key，格式：`Bearer $DASHSCOPE_API_KEY`。详见[获取 API Key](/api-reference/preparation/api-key)。
  schemas:
    DecisionModelRequest:
      type: object
      required:
        - model
        - state
        - questions
      properties:
        model:
          type: string
          description: 模型名，取值：`decision-model`（正式版）或 `decision-model-preview`（预览版）。
          enum:
            - decision-model
            - decision-model-preview
        state:
          oneOf:
            - title: 文本
              type: string
              description: 直接传入业务文本，如工单内容、评论或一段对话。
            - title: 结构化对象
              type: object
              description: 传入结构化业务对象，对象会被序列化后送模型。
            - title: 数组
              type: array
              description: 传入数组（如多轮对话的消息列表），会被序列化后送模型。
          description: 待决策的业务状态：工单文本、对话或结构化对象（对象会被序列化后送模型）。
        image:
          type: object
          description: 单图输入，与 `state` 文本一起用于决策。`url` 为可公开访问的图像 URL，或 `data:image/png;base64,...` 格式的 Base64 Data URL（MIME 类型应与图像文件一致）。
          properties:
            url:
              type: string
              description: 可公开访问的图像 URL，或 `data:image/png;base64,...` 格式的 Base64 Data URL。
        images:
          type: array
          description: 多图输入，每个元素使用与 `image` 相同的对象格式。每个问题最多 4 张图，每个请求最多 16 张图。图像输入请使用 HTTP 调用；DashScope Python SDK 2.0.1 的 `client.decision.create` 尚无 `images` 参数。
          items:
            type: object
            properties:
              url:
                type: string
                description: 可公开访问的图像 URL，或 Base64 Data URL。
        questions:
          type: object
          description: 问题表。key 为调用方自定义的问题 id；value 为问题对象，字段如下。
          properties:
            type:
              type: string
              description: |-
                问题类型，取值：
                - `choice`：多选一
                - `noul`：是否判断
                - `score`：有序量表
              enum:
                - choice
                - noul
                - score
            instructions:
              type: string
              description: 问题描述或评判标准。
            criteria:
              description: |-
                - `choice`：选项名 → 选项描述 的映射（1–255 项，建议给全量选项并补 `other` 兜底）。
                - `noul`：可选 `{"true":…, "false":…}` 描述。
                - `score`：从低到高的等级描述数组（2–255 级，建议 3–7 级且每级可清晰区分）。
              oneOf:
                - type: object
                  title: choice 选项映射
                  description: "`choice` 类型：选项名 → 选项描述 的映射。"
                  additionalProperties:
                    type: string
                    description: 选项描述。
                - type: array
                  title: score 等级数组
                  description: "`score` 类型：从低到高的等级描述数组。"
                  items:
                    type: string
                    description: 等级描述，从低到高。
                - type: object
                  title: noul 描述
                  description: "`noul` 类型：可选的「是 / 否」描述。"
                  properties:
                    "true":
                      type: string
                      description: 「是」的描述。
                    "false":
                      type: string
                      description: 「否」的描述。
    DecisionModelResponse:
      type: object
      properties:
        model:
          type: string
          description: 模型名回显。
        request_id:
          type: string
          description: 请求 ID，用于问题排查。
        answers:
          type: object
          description: 答案表，key 与请求中的问题 id 一一对应，value 为答案对象，字段如下。
          properties:
            type:
              type: string
              description: 与问题类型一致（`choice` / `noul` / `score`）。
              enum:
                - choice
                - noul
                - score
            choice:
              type: string
              description: "`choice` 类型：选中的选项名。"
            noul:
              type: number
              description: "`noul` 类型：P(yes)，0=否 1=是。"
            score:
              type: number
              description: "`score` 类型：等级索引的概率加权期望，可落在两级之间（如 `1.43`）。"
            probabilities:
              type: object
              description: 每个选项 / 等级的概率（和为 1）。
              additionalProperties:
                type: number
                description: 概率值。
            confidence:
              type: number
              description: 该答案的置信度（`choice` / `score` 类型返回）。
            legend:
              type: object
              description: "`score` 类型：等级索引 → 等级描述。"
              additionalProperties:
                type: string
                description: 等级描述。
        usage:
          type: object
          description: 计量信息。
          properties:
            input_tokens:
              type: integer
              description: 输入 token 数。
        latency_ms:
          type: number
          description: 服务端耗时（毫秒）。
````
