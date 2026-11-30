> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 非实时语音识别（Qwen-ASR）API参考：DashScope 异步调用

> DashScope 异步调用的请求参数、响应和代码示例。

完整调用流程、参数说明和示例见[非实时语音识别（Qwen-ASR）API参考](/api-reference/speech-recognition/qwen-asr/api-reference)。

## OpenAPI

````yaml post /api/v1/services/audio/asr/transcription
openapi: 3.0.3
info:
  title: 非实时语音识别（Qwen-ASR）API参考
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
security:
  - bearerAuth: []
paths:
  /api/v1/services/audio/asr/transcription:
    post:
      summary: DashScope 异步调用
      operationId: qwen_asr_api_reference_post__api_v1_services_audio_asr_transcription
      parameters:
        - name: X-DashScope-Async
          in: header
          required: true
          schema:
            type: string
            enum:
              - enable
          description: 异步处理，必须设置为 enable。
        - name: X-DashScope-SSE
          in: header
          required: false
          schema:
            type: string
            enum:
              - enable
          description: 仅流式输出时设置为 enable。
      responses:
        "200":
          description: 成功响应；异步任务的业务状态需检查 task_status。
          content:
            application/json:
              schema:
                type: object
                properties:
                  request_id:
                    type: string
                    description: 本次调用的唯一标识符。
                  output:
                    type: object
                    properties:
                      task_id:
                        type: string
                        description: 任务ID。该ID在查询语音识别任务接口中作为请求参数传入。
                      task_status:
                        type: string
                        description: |-
                          任务状态：
                          - PENDING：任务排队中
                          - RUNNING：任务处理中
                          - SUCCEEDED：任务执行成功
                          - FAILED：任务执行失败
                          - UNKNOWN：任务不存在或状态未知

                          任务状态：

                          - PENDING：任务排队中
                          - RUNNING：任务处理中
                          - SUCCEEDED：任务执行成功
                          - FAILED：任务执行失败
                          - UNKNOWN：任务不存在或状态未知
                      submit_time:
                        type: string
                        description: 任务提交时间。
                      scheduled_time:
                        type: string
                      task_metrics:
                        type: object
                        properties:
                          TOTAL:
                            type: integer
                            description: 子任务总数。
                          SUCCEEDED:
                            type: integer
                            description: 子任务成功数。
                          FAILED:
                            type: integer
                            description: 子任务失败数。
                        description: 任务指标，包含子任务状态的统计信息。
                      end_time:
                        type: string
                        description: 任务结束时间。
                      result:
                        type: object
                        properties:
                          transcription_url:
                            type: string
                            description: |-
                              识别结果文件的下载 URL，链接有效期为 24 小时。过期后无法查询任务，也无法通过先前的 URL 下载结果。
                              识别结果以 JSON 文件保存，可通过该链接下载文件，或直接使用 HTTP 请求读取文件内容。
                               详情参见[异步调用识别结果说明](/api-reference/speech-recognition/qwen-asr/api-reference#异步调用识别结果说明)。

                              识别结果文件的下载 URL，链接有效期为 24 小时。过期后无法查询任务，也无法通过先前的 URL 下载结果。
                              识别结果以 JSON 文件保存，可通过该链接下载文件，或直接使用 HTTP 请求读取文件内容。
                               详情参见[异步调用识别结果说明](/developer-guides/speech/asr)。

                              识别结果文件的下载 URL，链接有效期为 24 小时。过期后无法查询任务，也无法通过先前的 URL 下载结果。
                              识别结果以 JSON 文件保存，可通过该链接下载文件，或直接使用 HTTP 请求读取文件内容。

                              详情参见[异步调用识别结果说明](/developer-guides/speech/asr)。
                        description: 语音识别结果。
                      code:
                        type: string
                        description: 错误码，仅在任务失败时返回。
                      message:
                        type: string
                        description: 错误信息，仅任务失败时返回。
                      schedule_time:
                        type: string
                        description: 任务调度时间，即开始执行时间。
                      usage:
                        type: object
                        description: 本次请求的Token消耗信息。
                        properties:
                          seconds:
                            type: integer
                            description: 千问3-ASR-Flash音频时长（秒）。
                    description: 调用结果信息。
                  usage:
                    type: object
                    properties:
                      seconds:
                        type: integer
              examples:
                example1:
                  value:
                    request_id: 92e3decd-0c69-47a8-************
                    output:
                      task_id: 8fab76d0-0eed-4d20-************
                      task_status: PENDING
                example2:
                  value:
                    request_id: 6769df07-2768-4fb0-ad59-************
                    output:
                      task_id: 9be1700a-0f8e-4778-be74-************
                      task_status: RUNNING
                      submit_time: 2025-10-27 14:19:31.150
                      scheduled_time: 2025-10-27 14:19:31.233
                      task_metrics:
                        TOTAL: 1
                        SUCCEEDED: 0
                        FAILED: 0
                example3:
                  value:
                    request_id: 1dca6c0a-0ed1-4662-aa39-************
                    output:
                      task_id: 8fab76d0-0eed-4d20-929f-************
                      task_status: SUCCEEDED
                      submit_time: 2025-10-27 13:57:45.948
                      scheduled_time: 2025-10-27 13:57:46.018
                      end_time: 2025-10-27 13:57:47.079
                      result:
                        transcription_url: http://dashscope-result-bj.oss-cn-beijing.aliyuncs.com/pre/pre-funasr-mlt-v1/20251027/13%3A57/7a3a8236-ffd1-4099-a280-0299686ac7da.json?Expires=1761631066&OSSAccessKeyId=YOUR_ACCESS_KEY_ID&Signature=YOUR_SIGNATURE&response-content-disposition=attachment%3Bfilename%3D7a3a8236-ffd1-4099-a280-0299686ac7da.json
                    usage:
                      seconds: 3
                example4:
                  value:
                    request_id: 3d141841-858a-466a-9ff9-************
                    output:
                      task_id: c58c7951-7789-4557-9ea3-************
                      task_status: FAILED
                      submit_time: 2025-10-27 15:06:06.915
                      scheduled_time: 2025-10-27 15:06:06.967
                      end_time: 2025-10-27 15:06:07.584
                      code: FILE_403_FORBIDDEN
                      message: FILE_403_FORBIDDEN
            text/event-stream:
              schema:
                type: string
                description: SSE 流式响应。事件顺序、中间结果和最终结果见本页完整调用参考。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                model:
                  type: string
                  description: |-
                    **（必选）** [模型](/developer-guides/speech/asr)名称。仅适用于千问3-ASR-Flash-Filetrans模型。

                    **（必选）**

                    [模型](/developer-guides/speech/asr)名称。仅适用于千问3-ASR-Flash-Filetrans模型。
                input:
                  type: object
                  properties:
                    file_url:
                      type: string
                      description: |-
                        **（必选）** 待识别音频文件URL，URL必须公网可访问。 使用SDK时，若录音文件存储在阿里云OSS，不支持使用以 `oss://`为前缀的临时 URL。 使用RESTful API时，若录音文件存储在阿里云OSS，支持使用以 `oss://`为前缀的临时 URL。但需注意： **提示：** - 临时 URL 有效期48小时，过期后无法使用，**请勿用于生产环境。**
                        - 文件上传凭证接口限流为 100 QPS 且不支持扩容，**请勿用于生产环境、高并发及压测场景。**
                        - 生产环境建议使用阿里云OSS 等稳定存储，确保文件长期可用并规避限流问题。

                        **（必选）** 待识别音频文件URL，URL必须公网可访问。 使用SDK时，若录音文件存储在[阿里云OSS](https://help.aliyun.com/zh/oss/user-guide/simple-upload#a632b50f190j8)，不支持使用以 `oss://`为前缀的临时 URL。 使用RESTful API时，若录音文件存储在[阿里云OSS](https://help.aliyun.com/zh/oss/user-guide/simple-upload#a632b50f190j8)，支持使用以 `oss://`为前缀的临时 URL。但需注意： **提示：** - 临时 URL 有效期48小时，过期后无法使用，**请勿用于生产环境。**
                        - 文件上传凭证接口限流为 100 QPS 且不支持扩容，**请勿用于生产环境、高并发及压测场景。**
                        - 生产环境建议使用[阿里云OSS](https://help.aliyun.com/zh/oss/user-guide/what-is-oss) 等稳定存储，确保文件长期可用并规避限流问题。

                        **（必选）**

                        待识别音频文件URL，URL必须公网可访问。

                        使用SDK时，若录音文件存储在[阿里云OSS](https://help.aliyun.com/zh/oss/user-guide/simple-upload#a632b50f190j8)，不支持使用以 `oss://`为前缀的临时 URL。

                        使用RESTful API时，若录音文件存储在[阿里云OSS](https://help.aliyun.com/zh/oss/user-guide/simple-upload#a632b50f190j8)，支持使用以 `oss://`为前缀的临时 URL。但需注意：

                        - 临时 URL 有效期48小时，过期后无法使用，**请勿用于生产环境。**
                        - 文件上传凭证接口限流为 100 QPS 且不支持扩容，**请勿用于生产环境、高并发及压测场景。**
                        - 生产环境建议使用[阿里云OSS](https://help.aliyun.com/zh/oss/user-guide/what-is-oss) 等稳定存储，确保文件长期可用并规避限流问题。
                  description: "**（必选）**"
                  required:
                    - file_url
                parameters:
                  type: object
                  properties:
                    channel_id:
                      type: array
                      items:
                        type: integer
                      description: |-
                        （可选）默认值为`[0]` 指定在多音轨音频文件中需要识别的音轨索引，索引从 0 开始。例如，[0] 表示识别第一个音轨，[0, 1] 表示同时识别第一和第二个音轨。如果省略此参数，则默认处理第一个音轨。 **提示：** 指定的每一个音轨都将独立计费。例如，为单个文件请求 [0, 1] 会产生两笔独立的费用。

                        （可选）默认值为`[0]`

                        指定在多音轨音频文件中需要识别的音轨索引，索引从 0 开始。例如，[0] 表示识别第一个音轨，[0, 1] 表示同时识别第一和第二个音轨。如果省略此参数，则默认处理第一个音轨。

                        指定的每一个音轨都将独立计费。例如，为单个文件请求 [0, 1] 会产生两笔独立的费用。
                    enable_itn:
                      type: boolean
                      description: |-
                        （可选）默认值为`false` 是否启用ITN（Inverse Text Normalization，逆文本标准化）。该功能仅适用于中文和英文音频。 开启后，语音识别结果中的中文数字（如"一百二十三"）或英文数字（如"one hundred"）将自动转换为阿拉伯数字（如"123"）。 参数值：
                        - true：开启；
                        - false：关闭。

                        （可选）默认值为`false`

                        是否启用ITN（Inverse Text Normalization，逆文本标准化）。该功能仅适用于中文和英文音频。

                        开启后，语音识别结果中的中文数字（如"一百二十三"）或英文数字（如"one hundred"）将自动转换为阿拉伯数字（如"123"）。

                        参数值：

                        - true：开启；
                        - false：关闭。
                    language:
                      type: string
                      description: |-
                        （可选）无默认值 若已知音频的语种，可通过该参数指定待识别语种，以提升识别准确率。 只能指定一个语种。 若音频语种不确定，或包含多种语种（例如中英日韩混合），请勿指定该参数。
                        - zh：中文（普通话、四川话、闽南语、吴语）
                        - yue：粤语
                        - en：英文
                        - ja：日语
                        - de：德语
                        - ko：韩语
                        - ru：俄语
                        - fr：法语
                        - pt：葡萄牙语
                        - ar：阿拉伯语
                        - it：意大利语
                        - es：西班牙语
                        - hi：印地语
                        - id：印尼语
                        - th：泰语
                        - tr：土耳其语
                        - uk：乌克兰语
                        - vi：越南语
                        - cs：捷克语
                        - da：丹麦语
                        - fil：菲律宾语
                        - fi：芬兰语
                        - is：冰岛语
                        - ms：马来语
                        - no：挪威语
                        - pl：波兰语
                        - sv：瑞典语
                    enable_words:
                      type: boolean
                      description: |-
                        （可选）默认值为`false` 控制是否返回字级别时间戳：
                        - `false`：返回句级时间戳
                        - `true`：返回字级时间戳 字级别时间戳仅支持以下语种：中文、英语、日语、韩语、德语、法语、西班牙语、意大利语、葡萄牙语、俄语，其他语种可能无法保证准确性 同时，该参数还影响断句规则：
                        - `false`：基于 VAD（语音活动检测）断句
                        - `true`：基于 VAD + 标点符号断句

                        （可选）默认值为`false`

                        控制是否返回字级别时间戳：

                        - `false`：返回句级时间戳
                        - `true`：返回字级时间戳

                          字级别时间戳仅支持以下语种：中文、英语、日语、韩语、德语、法语、西班牙语、意大利语、葡萄牙语、俄语，其他语种可能无法保证准确性

                        同时，该参数还影响断句规则：

                        - `false`：基于 VAD（语音活动检测）断句
                        - `true`：基于 VAD + 标点符号断句
                  description: （可选）
              title: DashScope异步调用
              required:
                - model
                - input
            examples:
              example1:
                summary: URL / 请求参数 / cURL
                value:
                  model: qwen3-asr-flash-filetrans
                  input:
                    file_url: "{YOUR_AUDIO_URL}"
                  parameters:
                    channel_id:
                      - 0
                    enable_itn: false
      x-codeSamples:
        - lang: java
          label: Java
          source: |-
            import com.google.gson.Gson;
            import com.google.gson.annotations.SerializedName;
            import okhttp3.*;

            import java.io.IOException;
            import java.util.concurrent.TimeUnit;

            public class Main {
                private static final String API_URL_SUBMIT = "https://maas.qianwenaiapi.com/api/v1/services/audio/asr/transcription";
                private static final String API_URL_QUERY = "https://maas.qianwenaiapi.com/api/v1/tasks/";
                private static final Gson gson = new Gson();

                public static void main(String[] args) {
                    // 若没有配置环境变量，请用千问AI平台API Key将下行替换为：String apiKey = "sk-xxx"
                    String apiKey = System.getenv("DASHSCOPE_API_KEY");

                    OkHttpClient client = new OkHttpClient();

                    // 1. 提交任务
                    String payloadJson = """
                            {
                                "model": "qwen3-asr-flash-filetrans",
                                "input": {
                                    "file_url": "{YOUR_AUDIO_URL}"
                                },
                                "parameters": {
                                    "channel_id": [0],
                                    "enable_itn": false,
                                    "enable_words": true
                                }
                            }
                            """;

                    RequestBody body = RequestBody.create(payloadJson, MediaType.get("application/json; charset=utf-8"));
                    Request submitRequest = new Request.Builder()
                            .url(API_URL_SUBMIT)
                            .addHeader("Authorization", "Bearer " + apiKey)
                            .addHeader("Content-Type", "application/json")
                            .addHeader("X-DashScope-Async", "enable")
                            .post(body)
                            .build();

                    String taskId = null;

                    try (Response response = client.newCall(submitRequest).execute()) {
                        if (response.isSuccessful() && response.body() != null) {
                            String respBody = response.body().string();
                            ApiResponse apiResp = gson.fromJson(respBody, ApiResponse.class);
                            if (apiResp.output != null) {
                                taskId = apiResp.output.taskId;
                                System.out.println("任务已提交，task_id: " + taskId);
                            } else {
                                System.out.println("提交返回内容: " + respBody);
                                return;
                            }
                        } else {
                            System.out.println("任务提交失败! HTTP code: " + response.code());
                            if (response.body() != null) {
                                System.out.println(response.body().string());
                            }
                            return;
                        }
                    } catch (IOException e) {
                        e.printStackTrace();
                        return;
                    }

                    // 2. 轮询任务状态
                    boolean finished = false;
                    while (!finished) {
                        try {
                            TimeUnit.SECONDS.sleep(2);  // 等待 2 秒再查询
                        } catch (InterruptedException e) {
                            Thread.currentThread().interrupt();
                            return;
                        }

                        String queryUrl = API_URL_QUERY + taskId;
                        Request queryRequest = new Request.Builder()
                                .url(queryUrl)
                                .addHeader("Authorization", "Bearer " + apiKey)
                                .addHeader("Content-Type", "application/json")
                                .get()
                                .build();

                        try (Response response = client.newCall(queryRequest).execute()) {
                            if (response.body() != null) {
                                String queryResponse = response.body().string();
                                ApiResponse apiResp = gson.fromJson(queryResponse, ApiResponse.class);

                                if (apiResp.output != null && apiResp.output.taskStatus != null) {
                                    String status = apiResp.output.taskStatus;
                                    System.out.println("当前任务状态: " + status);
                                    if ("SUCCEEDED".equalsIgnoreCase(status)
                                            || "FAILED".equalsIgnoreCase(status)
                                            || "UNKNOWN".equalsIgnoreCase(status)) {
                                        finished = true;
                                        System.out.println("任务完成，最终结果: ");
                                        System.out.println(queryResponse);
                                    }
                                } else {
                                    System.out.println("查询返回内容: " + queryResponse);
                                }
                            }
                        } catch (IOException e) {
                            e.printStackTrace();
                            return;
                        }
                    }
                }

                static class ApiResponse {
                    @SerializedName("request_id")
                    String requestId;
                    Output output;
                }

                static class Output {
                    @SerializedName("task_id")
                    String taskId;
                    @SerializedName("task_status")
                    String taskStatus;
                }
            }
        - lang: python
          label: Python
          source: |-
            import os
            import time
            import requests
            import json

            API_URL_SUBMIT = "https://maas.qianwenaiapi.com/api/v1/services/audio/asr/transcription"
            API_URL_QUERY_BASE = "https://maas.qianwenaiapi.com/api/v1/tasks/"

            def main():
                # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：api_key = "sk-xxx"
                api_key = os.getenv("DASHSCOPE_API_KEY")

                headers = {
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                    "X-DashScope-Async": "enable"
                }

                # 1. 提交任务
                payload = {
                    "model": "qwen3-asr-flash-filetrans",
                    "input": {
                        "file_url": "{YOUR_AUDIO_URL}"
                    },
                    "parameters": {
                        "channel_id": [0],
                        # "language": "zh",
                        "enable_itn": False,
                        "enable_words": True
                    }
                }

                print("提交 ASR 转写任务...")
                try:
                    submit_resp = requests.post(API_URL_SUBMIT, headers=headers, data=json.dumps(payload))
                except requests.RequestException as e:
                    print(f"请求提交任务失败: {e}")
                    return

                if submit_resp.status_code != 200:
                    print(f"任务提交失败! HTTP code: {submit_resp.status_code}")
                    print(submit_resp.text)
                    return

                resp_data = submit_resp.json()
                output = resp_data.get("output")
                if not output or "task_id" not in output:
                    print("提交返回内容异常:", resp_data)
                    return

                task_id = output["task_id"]
                print(f"任务已提交，task_id: {task_id}")

                # 2. 轮询任务状态
                finished = False
                while not finished:
                    time.sleep(2)  # 等待 2 秒再查询

                    query_url = API_URL_QUERY_BASE + task_id
                    try:
                        query_resp = requests.get(query_url, headers={"Authorization": f"Bearer {api_key}"})
                    except requests.RequestException as e:
                        print(f"请求查询任务失败: {e}")
                        return

                    if query_resp.status_code != 200:
                        print(f"查询任务失败! HTTP code: {query_resp.status_code}")
                        print(query_resp.text)
                        return

                    query_data = query_resp.json()
                    output = query_data.get("output")
                    if output and "task_status" in output:
                        status = output["task_status"]
                        print(f"当前任务状态: {status}")

                        if status.upper() in ("SUCCEEDED", "FAILED", "UNKNOWN"):
                            finished = True
                            print("任务完成，最终结果如下：")
                            print(json.dumps(query_data, indent=2, ensure_ascii=False))
                    else:
                        print("查询返回内容:", query_data)

            if __name__ == "__main__":
                main()
        - lang: bash
          label: cURL
          source: |-
            curl --location --request POST 'https://maas.qianwenaiapi.com/api/v1/services/audio/asr/transcription' \
            --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
            --header "Content-Type: application/json" \
            --header "X-DashScope-Async: enable" \
            --data '{
                "model": "qwen3-asr-flash-filetrans",
                "input": {
                    "file_url": "{YOUR_AUDIO_URL}"
                },
                "parameters": {
                    "channel_id":[
                        0
                    ],
                    "enable_itn": false
                }
            }'
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
````
