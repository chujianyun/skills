> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-MT-Image — 同步调用

> 同步模式调用 qwen-mt-image-2.0 图像翻译，直接返回翻译后的图像 URL

同步模式下，请求会等待处理完成后直接返回翻译后的图像 URL，无需轮询任务状态。`qwen-mt-image-2.0` 和 `qwen-mt-image` 均支持同步调用。

与[异步调用](/api-reference/image-translation/qwen-mt-image/create-task)的区别：同步调用不需要设置 `X-DashScope-Async` 请求头，响应直接包含翻译后的图像地址。

## 请求

`POST https://maas.qianwenaiapi.com/api/v1/services/aigc/image2image/image-synthesis`

### 请求头

| 参数            | 类型     | 必选 | 说明                                                                              |
| ------------- | ------ | -- | ------------------------------------------------------------------------------- |
| Content-Type  | string | 是  | 固定为 `application/json`                                                          |
| Authorization | string | 是  | [获取 API Key](/api-reference/preparation/api-key)，格式：`Bearer $DASHSCOPE_API_KEY` |

<Warning>
  同步调用时**不要**设置 `X-DashScope-Async: enable` 请求头。设置该请求头将切换为异步模式。
</Warning>

### 请求体

| 参数                            | 类型      | 必选 | 说明                                                                                                     |
| ----------------------------- | ------- | -- | ------------------------------------------------------------------------------------------------------ |
| model                         | string  | 是  | 模型名称。设置为 `qwen-mt-image-2.0` 或 `qwen-mt-image`                                                         |
| input                         | object  | 是  | 输入参数                                                                                                   |
| input.image\_url              | string  | 是  | 图像的公网 URL。支持 JPG/JPEG/PNG/BMP/PNM/PPM/TIFF/WEBP 格式，宽高 15-8192px，宽高比 1:10 至 10:1，不超过 100MB；URL 不能包含中文字符 |
| input.source\_lang            | string  | 是  | 源语种。支持语种全称、语种编码或 `auto`（自动检测），大小写不敏感；须与目标语种不同，旧模型要求源或目标为中文或英文                                          |
| input.target\_lang            | string  | 是  | 目标语种。支持语种全称或语种编码，大小写不敏感；须与源语种不同                                                                        |
| input.ext                     | object  | 否  | 扩展参数                                                                                                   |
| input.ext.domainHint          | string  | 否  | 领域提示，用英文描述翻译场景和风格需求，建议不超过 200 个英文单词                                                                    |
| input.ext.sensitives          | array   | 否  | 敏感词列表，完全匹配、大小写敏感；支持任意已支持语种，建议单次不超过 50 个                                                                |
| input.ext.terminologies       | array   | 否  | 术语干预列表，每项必填 `src`（源语种文本）和 `tgt`（目标语种文本）                                                                |
| input.ext.config.imageSegment | boolean | 否  | 是否开启图像主体分割。开启后跳过图像主体（人物、商品、Logo）上文字的翻译。默认 `false`；旧参数 `skipImgSegment` 仍兼容                             |

### 请求示例

<CodeGroup>
  ```bash cURL
  curl -X POST https://maas.qianwenaiapi.com/api/v1/services/aigc/image2image/image-synthesis \
    -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{
      "model": "qwen-mt-image-2.0",
      "input": {
        "image_url": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250916/ordhsk/1.webp",
        "source_lang": "zh",
        "target_lang": "en"
      }
    }'
  ```

  ```python Python
  import requests
  import os

  url = "https://maas.qianwenaiapi.com/api/v1/services/aigc/image2image/image-synthesis"

  headers = {
    "Authorization": f"Bearer {os.getenv('DASHSCOPE_API_KEY')}",
    "Content-Type": "application/json"
  }

  payload = {
    "model": "qwen-mt-image-2.0",
    "input": {
      "image_url": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250916/ordhsk/1.webp",
      "source_lang": "zh",
      "target_lang": "en"
    }
  }

  response = requests.post(url, headers=headers, json=payload)
  result = response.json()
  print(f"翻译完成: {result['output']['image_url']}")
  ```

  ```java Java
  import java.net.URI;
  import java.net.http.*;
  import java.net.http.HttpRequest.BodyPublishers;
  import java.net.http.HttpResponse.BodyHandlers;

  public class ImageTranslationSync {
    public static void main(String[] args) throws Exception {
      String apiKey = System.getenv("DASHSCOPE_API_KEY");
      String body = """
        {
          "model": "qwen-mt-image-2.0",
          "input": {
            "image_url": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250916/ordhsk/1.webp",
            "source_lang": "zh",
            "target_lang": "en"
          }
        }""";

      HttpRequest request = HttpRequest.newBuilder()
        .uri(URI.create("https://maas.qianwenaiapi.com/api/v1/services/aigc/image2image/image-synthesis"))
        .header("Authorization", "Bearer " + apiKey)
        .header("Content-Type", "application/json")
        .POST(BodyPublishers.ofString(body))
        .build();

      HttpClient client = HttpClient.newHttpClient();
      HttpResponse<String> response = client.send(request, BodyHandlers.ofString());
      System.out.println(response.body());
    }
  }
  ```
</CodeGroup>

## 响应

### 响应参数

| 参数                 | 类型      | 说明                                          |
| ------------------ | ------- | ------------------------------------------- |
| output.image\_url  | string  | 翻译后的图像 URL，与原图尺寸相同，JPG 格式。有效期 24 小时，请及时下载保存 |
| usage.image\_count | integer | 生成图像数量，固定为 1。无可翻译文字时仍成功并计费；调用失败不计费          |
| request\_id        | string  | 请求唯一标识，用于问题排查                               |

### 成功响应

```json
{
  "output": {
    "image_url": "http://dashscope-result-bj.oss-cn-beijing.aliyuncs.com/xxx.jpg?Expires=xxx"
  },
  "usage": {
    "image_count": 1
  },
  "request_id": "b60d747a-adee-940a-aa3e-ac55b957189a"
}
```

### 错误响应

```json
{
  "code": "InvalidApiKey",
  "message": "No API-key provided.",
  "request_id": "7438d53d-6eb8-4596-8835-xxxxxx"
}
```

## 支持的语种

`qwen-mt-image-2.0` 支持以下 55 种语言的任意组合互译，无需源语种或目标语种为中文或英文。所有语种均可同时作为源语种和目标语种。

若不确定源语种，可将 `source_lang` 设置为 `auto` 进行自动检测。

<Accordion title="完整语种列表">
| 语种     | English             | 编码    |
| ------ | ------------------- | ----- |
| 简体中文   | Simplified Chinese  | zh    |
| 繁体中文   | Traditional Chinese | zh-tw |
| 英语     | English             | en    |
| 日语     | Japanese            | ja    |
| 韩语     | Korean              | ko    |
| 德语     | German              | de    |
| 西班牙语   | Spanish             | es    |
| 俄语     | Russian             | ru    |
| 法语     | French              | fr    |
| 葡萄牙语   | Portuguese          | pt    |
| 意大利语   | Italian             | it    |
| 越南语    | Vietnamese          | vi    |
| 印度尼西亚语 | Indonesian          | id    |
| 马来语    | Malay               | ms    |
| 泰语     | Thai                | th    |
| 阿拉伯语   | Arabic              | ar    |
| 荷兰语    | Dutch               | nl    |
| 波兰语    | Polish              | pl    |
| 土耳其语   | Turkish             | tr    |
| 乌克兰语   | Ukrainian           | uk    |
| 希腊语    | Greek               | el    |
| 匈牙利语   | Hungarian           | hu    |
| 罗马尼亚语  | Romanian            | ro    |
| 捷克语    | Czech               | cs    |
| 瑞典语    | Swedish             | sv    |
| 丹麦语    | Danish              | da    |
| 芬兰语    | Finnish             | fi    |
| 挪威语    | Norwegian           | no    |
| 印地语    | Hindi               | hi    |
| 泰米尔语   | Tamil               | ta    |
| 泰卢固语   | Telugu              | te    |
| 尼泊尔语   | Nepali              | ne    |
| 波斯语    | Persian             | fa    |
| 阿塞拜疆语  | Azerbaijani         | az    |
| 哈萨克语   | Kazakh              | kk    |
| 乌兹别克语  | Uzbek               | uz    |
| 蒙古语    | Mongolian           | mn    |
| 维吾尔语   | Uyghur              | ug    |
| 白俄罗斯语  | Belarusian          | be    |
| 保加利亚语  | Bulgarian           | bg    |
| 塞尔维亚语  | Serbian             | sr    |
| 克罗地亚语  | Croatian            | hr    |
| 波斯尼亚语  | Bosnian             | bs    |
| 斯洛文尼亚语 | Slovenian           | sl    |
| 斯洛伐克语  | Slovak              | sk    |
| 马其顿语   | Macedonian          | mk    |
| 拉脱维亚语  | Latvian             | lv    |
| 立陶宛语   | Lithuanian          | lt    |
| 爱尔兰语   | Irish               | ga    |
| 卢森堡语   | Luxembourgish       | lb    |
| 南非荷兰语  | Afrikaans           | af    |
| 拉丁语    | Latin               | la    |
| 车臣语    | Chechen             | ce    |
| 印古什语   | Ingush              | inh   |
| 马里语    | Mari                | chm   |
</Accordion>

## 扩展参数示例

使用领域提示和术语干预提高翻译质量：

```bash
curl -X POST https://maas.qianwenaiapi.com/api/v1/services/aigc/image2image/image-synthesis \
  -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen-mt-image-2.0",
    "input": {
      "image_url": "https://example.com/product-image.jpg",
      "source_lang": "zh",
      "target_lang": "en",
      "ext": {
        "domainHint": "These are product descriptions on a B2C ecommerce platform. Use clear and engaging marketing language.",
        "sensitives": ["全场9折", "七天无理由退换"],
        "terminologies": [
          {"src": "应用程序接口", "tgt": "API"},
          {"src": "机器学习", "tgt": "ML"}
        ],
        "config": {
          "imageSegment": true
        }
      }
    }
  }'
```
