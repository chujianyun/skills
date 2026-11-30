> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 定制热词HTTP API参考

> 通过HTTP API管理定制热词列表，包括创建、查询、更新和删除热词列表。

**用户指南：**[提升识别准确率](/developer-guides/speech/improve-recognition-accuracy)。热词列表数量上限等使用限制详见[热词限制与计费](/developer-guides/speech/improve-recognition-accuracy#hw10_limit_h2)。

## 接口地址

`POST https://maas.qianwenaiapi.com/api/v1/services/audio/asr/customization`

## 请求头

| **参数**        | **类型** | **是否必选** | **说明**                                                                        |
| ------------- | ------ | -------- | ----------------------------------------------------------------------------- |
| Authorization | string | 是        | 鉴权令牌，格式为`Bearer $DASHSCOPE_API_KEY`，使用时，将“`$DASHSCOPE_API_KEY`”替换为实际的API Key。 |
| Content-Type  | string | 是        | 请求体的媒体类型，固定为`application/json`。                                               |

## 创建热词列表

### 请求体

```bash
curl -X POST https://maas.qianwenaiapi.com/api/v1/services/audio/asr/customization \
-H "Authorization: Bearer $DASHSCOPE_API_KEY" \
-H "Content-Type: application/json" \
-d '{
    "model": "speech-biasing",
    "input": {
        "action": "create_vocabulary",
        "target_model": "fun-asr",
        "prefix": "testpfx",
        "vocabulary": [
          {"text": "赛德克巴莱", "weight": 4}
        ]
    }
}'
```

| **参数**                  | **类型**         | **说明**                                                                                                                                                                                                                                                                                                             |
| ----------------------- | -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| model                   | string         | **（必选）** 定制热词模型，固定为`speech-biasing`。                                                                                                                                                                                                                                                                               |
| input                   | object         | **（必选）** 输入参数对象。                                                                                                                                                                                                                                                                                                   |
| input.action            | string         | **（必选）** 操作类型，固定为`create_vocabulary`。                                                                                                                                                                                                                                                                              |
| input.target\_model     | string         | **（必选）** 使用热词列表的语音识别模型，必须与后续调用语音识别接口时使用的模型一致。                                                                                                                                                                                                                                                                      |
| input.prefix            | string         | **（必选）** 热词列表自定义前缀，仅允许数字和小写字母，长度不超过10个字符。                                                                                                                                                                                                                                                                          |
| input.vocabulary        | array\[object] | **（必选）** 热词列表数组。                                                                                                                                                                                                                                                                                                   |
| input.vocabulary.text   | string         | **（必选）** 热词文本。 热词文本的语言必须在所选模型的支持范围内，不同模型支持的语言各不相同。 热词用于提升识别的准确率，请使用实际词语而非任意字符组合。 长度限制：含非 ASCII 字符时不超过 15 个字符；纯 ASCII 时空格分隔片段不超过 7 个。                                                                                                                                                                               |
| input.vocabulary.weight | integer        | **（必选）** 热词权重。常用值：4。 取值范围：\[1, 5]。 如果效果不明显，可以适当增加权重，但权重过大可能产生负面效果，导致其他词语识别不准确。                                                                                                                                                                                                                                     |
| input.vocabulary.lang   | string         | （可选） 待识别音频的语言代码。设置后，系统将对指定语种进行热词识别增强。如果无法提前确定语种，可不设置，模型会自动识别语种。 取值范围（因模型而异）： <ul><li>Paraformer：</li></ul> <ul><li>zh: 中文</li><li>en: 英文</li><li>ja: 日语</li><li>yue: 粤语</li><li>ko: 韩语</li><li>de：德语</li><li>fr：法语</li><li>ru：俄语</li><li>Fun-ASR：</li></ul> <ul><li>zh: 中文</li><li>en: 英文</li><li>ja: 日语</li></ul> |

### 返回体

```json
{
    "output": {
        "vocabulary_id": "vocab-testpfx-5112c3de3705486baxxxxxxx"
    },
    "usage": {
        "count": 1
    },
    "request_id": "aee47022-2352-40fe-acfa-xxxx"
}
```

| **参数**                | **类型**  | **说明**          |
| --------------------- | ------- | --------------- |
| request\_id           | string  | 本次调用的唯一标识符。     |
| output                | object  | 模型返回的数据。        |
| output.vocabulary\_id | string  | 创建的热词列表ID。      |
| usage                 | object  | 本次请求用量信息。       |
| usage.count           | integer | 创建的热词列表数量，固定为1。 |

## 批量查询热词列表

### 请求体

```bash
curl -X POST https://maas.qianwenaiapi.com/api/v1/services/audio/asr/customization \
-H "Authorization: Bearer $DASHSCOPE_API_KEY" \
-H "Content-Type: application/json" \
-d '{
    "model": "speech-biasing",
    "input": {
        "action": "list_vocabulary",
        "prefix": "testpfx",
        "page_index": 0,
        "page_size": 10
    }
}'
```

| **参数**            | **类型**  | **说明**                               |
| ----------------- | ------- | ------------------------------------ |
| model             | string  | **（必选）** 定制热词模型，固定为`speech-biasing`。 |
| input             | object  | **（必选）** 输入参数对象。                     |
| input.action      | string  | **（必选）** 操作类型，固定为`list_vocabulary`。  |
| input.prefix      | string  | （可选） 热词列表自定义前缀，如果设定则只返回指定前缀的热词列表。    |
| input.page\_index | integer | 页码索引，从0开始计数。 默认值：0。                  |
| input.page\_size  | integer | 每页包含数据条数。 默认值：10。                    |

### 返回体

```json
{
    "output": {
        "vocabulary_list": [
            {
                "gmt_create": "2026-03-02 18:07:38",
                "gmt_modified": "2026-03-02 18:07:38",
                "status": "OK",
                "vocabulary_id": "vocab-ciotest-8e74bef2accf4xxxxxxxx"
            },
            {
                "gmt_create": "2026-02-27 19:04:48",
                "gmt_modified": "2026-02-28 13:40:40",
                "status": "OK",
                "vocabulary_id": "vocab-sifasr-f483ad46e1844fxxxxxxxx"
            }
        ]
    },
    "usage": {
        "count": 1
    },
    "request_id": "81d51a05-8cdd-45c0-973f-xxxxxxxx"
}
```

| **参数**                                 | **类型**         | **说明**                                                |
| -------------------------------------- | -------------- | ----------------------------------------------------- |
| request\_id                            | string         | 本次调用的唯一标识符。                                           |
| output                                 | object         | 模型返回的数据。                                              |
| output.vocabulary\_list                | array\[object] | 查询到的热词列表。                                             |
| output.vocabulary\_list.vocabulary\_id | string         | 热词列表ID。                                               |
| output.vocabulary\_list.gmt\_create    | string         | 创建时间。                                                 |
| output.vocabulary\_list.gmt\_modified  | string         | 修改时间。                                                 |
| output.vocabulary\_list.status         | string         | 状态： <ul><li>OK：可调用</li><li>UNDEPLOYED：不可调用。</li></ul> |
| usage                                  | object         | 本次请求用量信息。                                             |
| usage.count                            | integer        | 固定为1。                                                 |

## 查询热词列表

### 请求体

```bash
curl -X POST https://maas.qianwenaiapi.com/api/v1/services/audio/asr/customization \
-H "Authorization: Bearer $DASHSCOPE_API_KEY" \
-H "Content-Type: application/json" \
-d '{
    "model": "speech-biasing",
    "input": {
        "action": "query_vocabulary",
        "vocabulary_id": "vocab-testpfx-xxxx"
    }
}'
```

| **参数**               | **类型** | **说明**                               |
| -------------------- | ------ | ------------------------------------ |
| model                | string | **（必选）** 定制热词模型，固定为`speech-biasing`。 |
| input                | object | **（必选）** 输入参数对象。                     |
| input.action         | string | **（必选）** 操作类型，固定为`query_vocabulary`。 |
| input.vocabulary\_id | string | **（必选）** 需要查询的热词列表ID。                |

### 返回体

```json
{
  "output": {
    "gmt_create": "2025-12-19 11:47:11",
    "gmt_modified": "2025-12-19 11:47:11",
    "status": "OK",
    "target_model": "fun-asr",
    "vocabulary": [
      {
        "lang": "zh",
        "text": "赛德克巴莱",
        "weight": 4
      }
    ]
  },
  "usage": {
    "count": 1
  },
  "request_id": "3d461d3f-b2c4-4de5-xxxx"
}
```

| **参数**                   | **类型**         | **说明**                                                |
| ------------------------ | -------------- | ----------------------------------------------------- |
| request\_id              | string         | 本次调用的唯一标识符。                                           |
| output                   | object         | 模型返回的数据。                                              |
| output.gmt\_create       | string         | 创建时间。                                                 |
| output.gmt\_modified     | string         | 修改时间。                                                 |
| output.status            | string         | 状态： <ul><li>OK：可调用</li><li>UNDEPLOYED：不可调用。</li></ul> |
| output.target\_model     | string         | 使用热词列表的语音识别模型，必须与后续调用语音识别接口时使用的模型一致。                  |
| output.vocabulary        | array\[object] | 查询到的热词列表。                                             |
| output.vocabulary.text   | string         | 热词文本。                                                 |
| output.vocabulary.weight | integer        | 热词权重。                                                 |
| output.vocabulary.lang   | string         | 待识别音频语种。                                              |
| usage                    | object         | 本次请求用量信息。                                             |
| usage.count              | integer        | 固定为1。                                                 |

## 更新热词列表

### 请求体

```bash
curl -X POST https://maas.qianwenaiapi.com/api/v1/services/audio/asr/customization \
-H "Authorization: Bearer $DASHSCOPE_API_KEY" \
-H "Content-Type: application/json" \
-d '{
    "model": "speech-biasing",
    "input": {
        "action": "update_vocabulary",
        "vocabulary_id": "vocab-testpfx-xxx",
        "vocabulary": [
          {"text": "赛德克巴莱", "weight": 4, "lang": "zh"}
        ]
    }
}'
```

| **参数**                  | **类型**         | **说明**                                                                                                                                                                                                                                                                                                             |
| ----------------------- | -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| model                   | string         | **（必选）** 定制热词模型，固定为`speech-biasing`。                                                                                                                                                                                                                                                                               |
| input                   | object         | **（必选）** 输入参数对象。                                                                                                                                                                                                                                                                                                   |
| input.action            | string         | **（必选）** 操作类型，固定为`update_vocabulary`。                                                                                                                                                                                                                                                                              |
| input.vocabulary\_id    | string         | **（必选）** 需要更新的热词列表ID。                                                                                                                                                                                                                                                                                              |
| input.vocabulary        | array\[object] | **（必选）** 新的热词列表，将完全替换原有内容。                                                                                                                                                                                                                                                                                         |
| input.vocabulary.text   | string         | **（必选）** 热词文本。 热词文本的语言必须在所选模型的支持范围内，不同模型支持的语言各不相同。 热词用于提升识别的准确率，请使用实际词语而非任意字符组合。 长度限制：含非 ASCII 字符时不超过 15 个字符；纯 ASCII 时空格分隔片段不超过 7 个。                                                                                                                                                                               |
| input.vocabulary.weight | integer        | **（必选）** 热词权重。常用值：4。 取值范围：\[1, 5]。 如果效果不明显，可以适当增加权重，但权重过大可能产生负面效果，导致其他词语识别不准确。                                                                                                                                                                                                                                     |
| input.vocabulary.lang   | string         | （可选） 待识别音频的语言代码。设置后，系统将对指定语种进行热词识别增强。如果无法提前确定语种，可不设置，模型会自动识别语种。 取值范围（因模型而异）： <ul><li>Paraformer：</li></ul> <ul><li>zh: 中文</li><li>en: 英文</li><li>ja: 日语</li><li>yue: 粤语</li><li>ko: 韩语</li><li>de：德语</li><li>fr：法语</li><li>ru：俄语</li><li>Fun-ASR：</li></ul> <ul><li>zh: 中文</li><li>en: 英文</li><li>ja: 日语</li></ul> |

### 返回体

```json
{
  "output": {},
  "usage": {
    "count": 1
  },
  "request_id": "aee47022-2352-40fe-acfa-xxxx"
}
```

| **参数**      | **类型**  | **说明**          |
| ----------- | ------- | --------------- |
| request\_id | string  | 本次调用的唯一标识符。     |
| output      | object  | 模型返回的数据，固定为空。   |
| usage       | object  | 本次请求用量信息。       |
| usage.count | integer | 更新的热词列表数量，固定为1。 |

## 删除热词列表

### 请求体

```bash
curl -X POST https://maas.qianwenaiapi.com/api/v1/services/audio/asr/customization \
-H "Authorization: Bearer $DASHSCOPE_API_KEY" \
-H "Content-Type: application/json" \
-d '{
    "model": "speech-biasing",
    "input": {
        "action": "delete_vocabulary",
        "vocabulary_id": "vocab-testpfx-xxx"
    }
}'
```

| **参数**               | **类型** | **说明**                                |
| -------------------- | ------ | ------------------------------------- |
| model                | string | **（必选）** 定制热词模型，固定为`speech-biasing`。  |
| input                | object | **（必选）** 输入参数对象。                      |
| input.action         | string | **（必选）** 操作类型，固定为`delete_vocabulary`。 |
| input.vocabulary\_id | string | **（必选）** 需要删除的热词列表ID。                 |

### 返回体

```json
{
  "output": {},
  "usage": {
    "count": 1
  },
  "request_id": "aee47022-2352-40fe-acfa-xxxx"
}
```

| **参数**      | **类型**  | **说明**          |
| ----------- | ------- | --------------- |
| request\_id | string  | 本次调用的唯一标识符。     |
| output      | object  | 模型返回的数据，固定为空。   |
| usage       | object  | 本次请求用量信息。       |
| usage.count | integer | 删除的热词列表数量，固定为1。 |
