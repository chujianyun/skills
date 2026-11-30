> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen — 同步图像生成

> 同步图像生成

<Note>
  先[获取 API Key](/api-reference/preparation/api-key) 并[配置环境变量](/api-reference/preparation/export-api-key-env)。如果使用 SDK，还需[安装 SDK](/api-reference/preparation/install-sdk)。
</Note>

## OpenAPI

````yaml post /services/aigc/multimodal-generation/generation
openapi: 3.1.0
info:
  title: qwen-image-3.0 API
  description: qwen-image-3.0 文生图 API，支持所有模型的同步调用，以及旧版模型的异步调用。
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com/api/v1
    description: DashScope
security:
  - BearerAuth: []
paths:
  /services/aigc/multimodal-generation/generation:
    post:
      operationId: createQwenImageSync
      summary: 同步生成图像
      description: 使用 qwen-image-3.0 同步生成图像。
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/QwenImageSyncRequest"
      responses:
        "200":
          description: 图像生成成功
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/QwenImageSyncResponse"
        "400":
          description: 请求参数无效
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/DashScopeErrorResponse"
      x-codeSamples:
        - lang: curl
          label: cURL
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/multimodal-generation/generation' \
            --header 'Content-Type: application/json' \
            --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
            --data '{
              "model": "qwen-image-3.0-pro",
              "input": {
                "messages": [
                  {
                    "role": "user",
                    "content": [
                      {
                        "text": "画面是一张竖幅户外人像摄影，整体从上到下呈现温暖的午后街景氛围。顶部左侧到上方大面积被深绿色藤蔓和橙色小花覆盖，花叶从建筑檐口自然垂落，受阳光照射的叶片呈黄绿色高光，阴影处则偏深绿，形成浓密而柔和的背景层次。左上至中上区域是一块深蓝色横向招牌，招牌表面较暗、略带磨砂质感，上面以白色哥特体大字写着 Il Messaggero，文字位于画面左侧偏上，部分被前景花叶轻微遮挡，字体高对比、带装饰性尖角和粗细变化。招牌下方是报刊亭或书报摊的玻璃展示窗，黑色金属框架将橱窗分隔成多个矩形区域，内部陈列着许多报纸、杂志和书刊封面，但大多因景深虚化和光线反射而难以辨读，形成浅色纸张与深色边框交错的背景纹理。画面右上方是强烈的逆光区域，阳光从街道尽头照入，背景建筑被虚化成米灰色块面，边缘柔和，呈现明显的浅景深效果。画面中部偏右是一名年轻成年女性的半身至膝上人像，她回头面向镜头微笑，身体略向右转，肩背朝向观者，姿态自然放松。她有长而浓密的黑色波浪卷发，发丝被逆光勾勒出金色轮廓光，发梢在右侧向外散开，显得轻盈蓬松。她肤色白皙，脸型柔和偏鹅蛋形，眉形细致，眼睛明亮，眼妆清透，睫毛明显，面部带有自然高光，唇部为柔和珊瑚红色，笑容露齿，表情亲切明朗。她佩戴小巧耳饰，身穿黑色细肩带露背连衣裙，面料颜色深黑、轮廓简洁，细肩带从肩部向背部延伸，背部线条清晰。画面下部偏左到中部，她双手抱着一束玫瑰花，花束体积较大，主要由橙色、杏色、粉色和浅桃色玫瑰组成，花瓣层层卷曲，边缘被阳光照亮，绿色叶片和长花茎从花束下方垂出，花束与黑色裙装形成鲜明色彩对比。右侧背景是一条被阳光照亮的城市街道，地面呈暖灰与金黄色调，远处建筑、街边设施和一个模糊的红色圆形交通标志位于右下远景，均因焦外虚化而只保留色块和轮廓。整张照片采用暖色胶片感处理，带有细腻颗粒、柔和对比和明显逆光边缘光，人物位于视觉焦点，背景报刊亭、花藤、街道和阳光共同营造出浪漫、明亮、都市漫步式的氛围。"
                      }
                    ]
                  }
                ]
              },
              "parameters": {
                "negative_prompt": "",
                "prompt_extend": true,
                "watermark": false,
                "size": "2048*2048"
              }
            }'
        - lang: python
          label: Python (DashScope SDK)
          source: |-
            from http import HTTPStatus
            from urllib.parse import urlparse, unquote
            from pathlib import PurePosixPath
            import requests
            import os
            import dashscope
            from dashscope import MultiModalConversation

            dashscope.base_http_api_url = 'https://maas.qianwenaiapi.com/api/v1'

            prompt = ("画面是一张竖幅户外人像摄影，整体从上到下呈现温暖的午后街景氛围。顶部左侧到上方大面积被深绿色藤蔓和橙色小花覆盖，花叶从建筑檐口自然垂落，"
                      "受阳光照射的叶片呈黄绿色高光，阴影处则偏深绿，形成浓密而柔和的背景层次。左上至中上区域是一块深蓝色横向招牌，招牌表面较暗、略带磨砂质感，"
                      "上面以白色哥特体大字写着 Il Messaggero，文字位于画面左侧偏上，部分被前景花叶轻微遮挡，字体高对比、带装饰性尖角和粗细变化。"
                      "招牌下方是报刊亭或书报摊的玻璃展示窗，黑色金属框架将橱窗分隔成多个矩形区域，内部陈列着许多报纸、杂志和书刊封面，但大多因景深虚化和光线反射而难以辨读，"
                      "形成浅色纸张与深色边框交错的背景纹理。画面右上方是强烈的逆光区域，阳光从街道尽头照入，背景建筑被虚化成米灰色块面，边缘柔和，呈现明显的浅景深效果。"
                      "画面中部偏右是一名年轻成年女性的半身至膝上人像，她回头面向镜头微笑，身体略向右转，肩背朝向观者，姿态自然放松。她有长而浓密的黑色波浪卷发，"
                      "发丝被逆光勾勒出金色轮廓光，发梢在右侧向外散开，显得轻盈蓬松。她肤色白皙，脸型柔和偏鹅蛋形，眉形细致，眼睛明亮，眼妆清透，睫毛明显，面部带有自然高光，"
                      "唇部为柔和珊瑚红色，笑容露齿，表情亲切明朗。她佩戴小巧耳饰，身穿黑色细肩带露背连衣裙，面料颜色深黑、轮廓简洁，细肩带从肩部向背部延伸，背部线条清晰。"
                      "画面下部偏左到中部，她双手抱着一束玫瑰花，花束体积较大，主要由橙色、杏色、粉色和浅桃色玫瑰组成，花瓣层层卷曲，边缘被阳光照亮，绿色叶片和长花茎从花束下方垂出，"
                      "花束与黑色裙装形成鲜明色彩对比。右侧背景是一条被阳光照亮的城市街道，地面呈暖灰与金黄色调，远处建筑、街边设施和一个模糊的红色圆形交通标志位于右下远景，"
                      "均因焦外虚化而只保留色块和轮廓。整张照片采用暖色胶片感处理，带有细腻颗粒、柔和对比和明显逆光边缘光，人物位于视觉焦点，背景报刊亭、花藤、街道和阳光共同营造出浪漫、明亮、都市漫步式的氛围。")

            api_key = os.getenv("DASHSCOPE_API_KEY")

            messages = [
              {
                "role": "user",
                "content": [{"text": prompt}]
              }
            ]

            response = MultiModalConversation.call(
              api_key=api_key,
              model="qwen-image-3.0-pro",
              messages=messages,
              result_format='message',
              stream=False,
              watermark=False,
              prompt_extend=True,
              negative_prompt="",
              size='2048*2048'
            )

            if response.status_code == HTTPStatus.OK:
              content = response.output.choices[0].message.content
              for item in content:
                if 'image' in item:
                  image_url = item['image']
                  file_name = PurePosixPath(
                    unquote(urlparse(image_url).path)
                  ).parts[-1]
                  with open(f'./{file_name}', 'wb+') as f:
                    f.write(requests.get(image_url).content)
                  print(f"Image saved: {file_name}")
            else:
              print(f"Failed: {response.code}, {response.message}")
        - lang: java
          label: Java (DashScope SDK)
          source: |-
            import com.alibaba.dashscope.aigc.multimodalconversation.MultiModalConversation;
            import com.alibaba.dashscope.aigc.multimodalconversation.MultiModalConversationParam;
            import com.alibaba.dashscope.aigc.multimodalconversation.MultiModalConversationResult;
            import com.alibaba.dashscope.common.MultiModalMessage;
            import com.alibaba.dashscope.common.Role;
            import com.alibaba.dashscope.utils.Constants;
            import com.alibaba.dashscope.utils.JsonUtils;

            import java.util.*;

            public class QwenImageSync {
              static {
                Constants.baseHttpApiUrl = "https://maas.qianwenaiapi.com/api/v1";
              }

              static String apiKey = System.getenv("DASHSCOPE_API_KEY");

              public static void main(String[] args) throws Exception {
                String prompt = "画面是一张竖幅户外人像摄影，整体从上到下呈现温暖的午后街景氛围。顶部左侧到上方大面积被深绿色藤蔓和橙色小花覆盖，花叶从建筑檐口自然垂落，"
                  + "受阳光照射的叶片呈黄绿色高光，阴影处则偏深绿，形成浓密而柔和的背景层次。左上至中上区域是一块深蓝色横向招牌，招牌表面较暗、略带磨砂质感，"
                  + "上面以白色哥特体大字写着 Il Messaggero，文字位于画面左侧偏上，部分被前景花叶轻微遮挡，字体高对比、带装饰性尖角和粗细变化。"
                  + "招牌下方是报刊亭或书报摊的玻璃展示窗，黑色金属框架将橱窗分隔成多个矩形区域，内部陈列着许多报纸、杂志和书刊封面，但大多因景深虚化和光线反射而难以辨读，"
                  + "形成浅色纸张与深色边框交错的背景纹理。画面右上方是强烈的逆光区域，阳光从街道尽头照入，背景建筑被虚化成米灰色块面，边缘柔和，呈现明显的浅景深效果。"
                  + "画面中部偏右是一名年轻成年女性的半身至膝上人像，她回头面向镜头微笑，身体略向右转，肩背朝向观者，姿态自然放松。她有长而浓密的黑色波浪卷发，"
                  + "发丝被逆光勾勒出金色轮廓光，发梢在右侧向外散开，显得轻盈蓬松。她肤色白皙，脸型柔和偏鹅蛋形，眉形细致，眼睛明亮，眼妆清透，睫毛明显，面部带有自然高光，"
                  + "唇部为柔和珊瑚红色，笑容露齿，表情亲切明朗。她佩戴小巧耳饰，身穿黑色细肩带露背连衣裙，面料颜色深黑、轮廓简洁，细肩带从肩部向背部延伸，背部线条清晰。"
                  + "画面下部偏左到中部，她双手抱着一束玫瑰花，花束体积较大，主要由橙色、杏色、粉色和浅桃色玫瑰组成，花瓣层层卷曲，边缘被阳光照亮，绿色叶片和长花茎从花束下方垂出，"
                  + "花束与黑色裙装形成鲜明色彩对比。右侧背景是一条被阳光照亮的城市街道，地面呈暖灰与金黄色调，远处建筑、街边设施和一个模糊的红色圆形交通标志位于右下远景，"
                  + "均因焦外虚化而只保留色块和轮廓。整张照片采用暖色胶片感处理，带有细腻颗粒、柔和对比和明显逆光边缘光，人物位于视觉焦点，背景报刊亭、花藤、街道和阳光共同营造出浪漫、明亮、都市漫步式的氛围。";

                MultiModalMessage userMessage = MultiModalMessage.builder()
                  .role(Role.USER.getValue())
                  .content(List.of(Map.of("text", prompt)))
                  .build();

                Map<String, Object> parameters = new HashMap<>();
                parameters.put("watermark", false);
                parameters.put("prompt_extend", true);
                parameters.put("negative_prompt", "");
                parameters.put("size", "2048*2048");

                MultiModalConversationParam param = MultiModalConversationParam.builder()
                  .apiKey(apiKey)
                  .model("qwen-image-3.0-pro")
                  .messages(List.of(userMessage))
                  .parameters(parameters)
                  .build();

                MultiModalConversation conversation = new MultiModalConversation();
                MultiModalConversationResult result = conversation.call(param);
                System.out.println(JsonUtils.toJson(result));
              }
            }
        - lang: python
          label: Python (OpenAI Agents SDK)
          source: |-
            import os
            import asyncio
            import dashscope
            from openai import AsyncOpenAI
            from dashscope import MultiModalConversation
            from agents import Agent, Runner, function_tool, OpenAIChatCompletionsModel

            API_KEY = os.getenv("DASHSCOPE_API_KEY")
            dashscope.base_http_api_url = "https://maas.qianwenaiapi.com/api/v1"
            client = AsyncOpenAI(api_key=API_KEY, base_url="https://maas.qianwenaiapi.com/compatible-mode/v1")

            @function_tool
            def generate_image(prompt: str) -> str:
              """根据文本描述生成一张图片并返回图片 URL。prompt：图片内容的文字描述。"""
              rsp = MultiModalConversation.call(
                api_key=API_KEY,
                model="qwen-image-3.0",
                messages=[{"role": "user", "content": [{"text": prompt}]}],
                result_format="message",
              )
              if rsp.status_code != 200:
                return f"生成失败：{rsp.code} {rsp.message}"
              return rsp.output.choices[0].message.content[0]["image"]

            agent = Agent(
              name="图像生成助手",
              instructions="你是图像生成助手。当用户想要图片时，调用 generate_image 工具，并把返回的图片 URL 告诉用户。",
              model=OpenAIChatCompletionsModel(model="qwen-plus", openai_client=client),
              tools=[generate_image],
            )

            async def main():
              result = await Runner.run(agent, "帮我画一只在草地上奔跑的柯基犬")
              print(result.final_output)

            if __name__ == "__main__":
              asyncio.run(main())
components:
  securitySchemes:
    BearerAuth:
      type: http
      scheme: bearer
      description: 千问AI平台 API Key。详见[获取 API Key](/api-reference/preparation/api-key)。
  schemas:
    QwenImageSyncRequest:
      type: object
      required:
        - model
        - input
      properties:
        model:
          type: string
          description: 模型名称。
          enum:
            - qwen-image-3.0-pro
            - qwen-image-3.0
            - qwen-image-2.1-pro
            - qwen-image-2.1-turbo
            - qwen-image-2.0-pro
            - qwen-image-2.0-pro-2026-06-22
            - qwen-image-2.0-pro-2026-04-22
            - qwen-image-2.0-pro-2026-03-03
            - qwen-image-2.0
            - qwen-image-2.0-2026-03-03
          example: qwen-image-3.0-pro
        input:
          type: object
          required:
            - messages
          description: 包含消息数组的输入数据。
          properties:
            messages:
              type: array
              description: 仅支持单轮对话。必须包含且只包含一条角色为 `user` 的消息。
              minItems: 1
              maxItems: 1
              items:
                $ref: "#/components/schemas/QwenImageMessage"
        parameters:
          $ref: "#/components/schemas/QwenImageSyncParameters"
    QwenImageMessage:
      type: object
      required:
        - role
        - content
      properties:
        role:
          type: string
          enum:
            - user
          description: 必须为 `user`。
        content:
          type: array
          description: 消息内容数组，必须且只包含一个文本对象。
          minItems: 1
          maxItems: 1
          items:
            $ref: "#/components/schemas/QwenImageContentPart"
    QwenImageContentPart:
      type: object
      required:
        - text
      properties:
        text:
          type: string
          description: 描述目标内容、风格和构图的正向提示词。支持中英文。qwen-image-3.0 和 qwen-image-2.1 系列推荐不超过 4500 Token；qwen-image-2.0 系列上限为 1300 Token；其他模型为 800 Token。超出部分将自动截断。
          example: 画面是一张竖幅户外人像摄影，左上方深蓝色招牌上以白色哥特体大字写着 Il Messaggero，招牌下方是报刊亭的玻璃展示窗，内部陈列着许多报纸与杂志封面。
    QwenImageSyncParameters:
      type: object
      description: 图像生成参数。
      properties:
        response_format:
          type: string
          enum:
            - url
            - b64_json
          default: url
          description: |-
            输出图像的返回格式。默认值为 `url`，可选值：

            - `url`：通过 `output.choices[].message.content[].image` 返回图像临时签名 URL。
            - `b64_json`：通过 `output.choices[].message.content[].image` 返回图像的 Data URL，包含 MIME 类型和 Base64 编码数据，不返回图像临时签名 URL。

            `b64_json` 仅支持 `qwen-image-3.0` 和 `qwen-image-3.0-pro` 的同步调用。异步调用设置 `parameters.response_format="b64_json"` 时，任务失败，错误码为 `InvalidParameter`。
        negative_prompt:
          type: string
          description: 描述不希望在图像中出现的内容。最多 500 个字符，超出部分自动截断。qwen-image-2.1 系列模型不支持该参数。
          maxLength: 500
        size:
          type: string
          description: |-
            输出分辨率，格式为 `宽*高`。

            - **qwen-image-3.0、qwen-image-2.1 系列**：总像素在 512\*512 到 2048\*2048 之间，宽高比在 1:8 到 8:1 之间；不指定时由模型根据提示词自动推荐分辨率。
            - **qwen-image-2.0 系列**：总像素在 512\*512 到 2048\*2048 之间；默认 `2048*2048`。
          example: 2048*2048
        n:
          type: integer
          description: 生成图像数量。此操作支持的所有模型均可生成 1-6 张，默认值为 1。
          minimum: 1
          maximum: 6
          default: 1
        prompt_extend:
          type: boolean
          description: 启用提示词改写。`true`（默认）：模型先优化提示词再生成；qwen-image-3.0 和 qwen-image-2.1 系列按 `prompt_extend_mode` 指定的方式改写。`false`：直接使用原始提示词。
          default: true
        prompt_extend_mode:
          type: string
          description: |-
            提示词改写方式。仅 qwen-image-3.0 和 qwen-image-2.1 系列支持。

            - `direct`（默认）：直接提示词增强（DPE），适用于大多数场景。
            - `agent`：智能体提示词增强（APE），改写更精细，仅文生图支持。
          enum:
            - direct
            - agent
          default: direct
        watermark:
          type: boolean
          description: 在图像右下角添加 "Qwen-Image" 水印。默认值：`false`。
          default: false
        enable_thinking:
          type: boolean
          description: 是否开启思考模式，默认值为 `true`。开启时，模型将增强推理能力以提升出图质量，但会增加生成耗时。仅在 `prompt_extend=true` 时生效，适用于 Direct T2I、Direct I2I 和 Agent T2I，I2I Agent 暂不支持。
          default: true
        seed:
          type: integer
          description: 随机数种子，范围为 [0, 2147483647]，未传入时服务会随机选择种子。相同种子可产生更一致（但不完全相同）的结果。
          minimum: 0
          maximum: 2147483647
    QwenImage30AsyncParameters:
      type: object
      description: 图像生成参数。
      properties:
        negative_prompt:
          type: string
          description: 描述不希望在图像中出现的内容。最多 500 个字符，超出部分自动截断。仅 qwen-image-3.0 系列模型支持，qwen-image-2.1 系列不支持该参数。
          maxLength: 500
        size:
          type: string
          description: 输出分辨率，格式为 `宽*高`。qwen-image-3.0 和 qwen-image-2.1 系列支持的总像素在 512\*512 到 2048\*2048 之间，宽高比在 1:8 到 8:1 之间；不指定时由模型根据提示词自动推荐分辨率。
          example: 2048*2048
        n:
          type: integer
          description: 生成图像数量。此操作支持的所有模型均可生成 1-6 张，默认值为 1。
          minimum: 1
          maximum: 6
          default: 1
        prompt_extend:
          type: boolean
          description: 启用提示词改写。`true`（默认）：模型先优化提示词再生成；qwen-image-3.0 和 qwen-image-2.1 系列按 `prompt_extend_mode` 指定的方式改写。`false`：直接使用原始提示词。
          default: true
        prompt_extend_mode:
          type: string
          description: |-
            提示词改写方式。仅 qwen-image-3.0 和 qwen-image-2.1 系列支持。

            - `direct`（默认）：直接提示词增强（DPE），适用于大多数场景。
            - `agent`：智能体提示词增强（APE），改写更精细，仅文生图支持。
          enum:
            - direct
            - agent
          default: direct
        watermark:
          type: boolean
          description: 在图像右下角添加 "Qwen-Image" 水印。默认值：`false`。
          default: false
        enable_thinking:
          type: boolean
          description: 是否开启思考模式，默认值为 `true`。开启时，模型将增强推理能力以提升出图质量，但会增加生成耗时。仅在 `prompt_extend=true` 时生效，适用于 Direct T2I、Direct I2I 和 Agent T2I，I2I Agent 暂不支持。
          default: true
        seed:
          type: integer
          description: 随机数种子，范围为 [0, 2147483647]，未传入时服务会随机选择种子。相同种子可产生更一致（但不完全相同）的结果。
          minimum: 0
          maximum: 2147483647
    QwenImage30AsyncRequest:
      type: object
      required:
        - model
        - input
      properties:
        model:
          type: string
          description: 模型名称。
          enum:
            - qwen-image-3.0-pro
            - qwen-image-3.0
            - qwen-image-2.1-pro
            - qwen-image-2.1-turbo
          example: qwen-image-3.0-pro
        input:
          type: object
          required:
            - messages
          description: 包含消息数组的输入数据。
          properties:
            messages:
              type: array
              description: 请求内容数组。当前仅支持单轮对话，数组内有且只有一个对象。
              items:
                $ref: "#/components/schemas/QwenImageMessage"
        parameters:
          $ref: "#/components/schemas/QwenImage30AsyncParameters"
    QwenImageSyncResponse:
      type: object
      description: qwen-image-3.0 同步生成的响应结果。
      example:
        output:
          choices:
            - finish_reason: stop
              message:
                content:
                  - image: https://dashscope-result-sh.oss-cn-shanghai.aliyuncs.com/xxx.png?Expires=xxx
                role: assistant
        usage:
          output_height: 2048
          output_width: 2048
          input_image_count: 0
          input_image_type: qima_input_2k
          output_image_count: 1
          output_image_type: qima_output_2k
        request_id: d0250a3d-b07f-49e1-bdc8-6793f4929xxx
      properties:
        output:
          type: object
          properties:
            choices:
              type: array
              description: 生成结果列表，每张生成图像对应一个元素。
              items:
                $ref: "#/components/schemas/QwenImageChoice"
            rewrite_status:
              type: string
              description: 提示词改写状态，具体取值由请求是否开启改写以及改写执行结果决定。仅 qwen-image-3.0 系列返回此字段。
            task_metric:
              type: object
              description: 任务结果统计信息。qwen-image-2.0 和 qwen-image-3.0 系列不返回此字段。
              properties:
                TOTAL:
                  type: integer
                  description: 任务总数。
                SUCCEEDED:
                  type: integer
                  description: 成功任务数。
                FAILED:
                  type: integer
                  description: 失败任务数。
        usage:
          type: object
          description: 用量统计（仅统计成功结果）。字段随模型系列不同：qwen-image-3.0 系列返回 `output_*` / `input_*` 字段，其他系列返回 `image_count` / `width` / `height`。
          properties:
            output_width:
              type: integer
              description: 最终输出图片的宽度（像素）。仅 qwen-image-3.0 系列返回。
            output_height:
              type: integer
              description: 最终输出图片的高度（像素）。仅 qwen-image-3.0 系列返回。
            input_image_count:
              type: integer
              description: 请求中输入图片的数量。文生图为 0，图像编辑按实际输入图片数返回。仅 qwen-image-3.0 系列返回。
            input_image_type:
              type: string
              description: 输入图片计量档位，按输出分辨率像素面积判断：面积不大于 2,250,000 为 `qima_input_1k`，大于 2,250,000 为 `qima_input_2k`。仅 qwen-image-3.0 系列返回。
            output_image_count:
              type: integer
              description: 实际返回的输出图片数量。仅 qwen-image-3.0 系列返回。
            output_image_type:
              type: string
              description: 输出图片计量档位，按输出分辨率像素面积判断：面积不大于 2,250,000 为 `qima_output_1k`，大于 2,250,000 为 `qima_output_2k`。仅 qwen-image-3.0 系列返回。
            image_count:
              type: integer
              description: 已生成的图像数量。qwen-image-3.0 系列不返回此字段，改用 `output_image_count`。
            width:
              type: integer
              description: 生成图像的宽度（像素）。qwen-image-3.0 系列不返回此字段，改用 `output_width`。
            height:
              type: integer
              description: 生成图像的高度（像素）。qwen-image-3.0 系列不返回此字段，改用 `output_height`。
        request_id:
          type: string
          description: 唯一请求标识符，用于追踪和排查问题。
          example: abf1645b-b630-433a-92f6-xxxxxx
    QwenImageChoice:
      type: object
      properties:
        finish_reason:
          type: string
          description: "`stop` 表示正常结束。"
          example: stop
        message:
          type: object
          properties:
            role:
              type: string
              description: 始终为 `assistant`。
              enum:
                - assistant
            content:
              type: array
              description: 响应内容数组。
              items:
                $ref: "#/components/schemas/QwenImageResponseContentPart"
    QwenImageResponseContentPart:
      type: object
      properties:
        image:
          type: string
          description: "`response_format=url` 时返回生成图像的 URL（PNG 格式），**有效期 24 小时**，请及时下载。`response_format=b64_json` 时返回图像的 Data URL，格式为 `data:{MIME_type};base64,{base64_data}`，例如 `data:image/png;base64,...`，MIME 类型取决于实际图像格式；解码时提取第一个逗号后的 Base64 编码数据。"
    AsyncTaskSubmitResponse:
      type: object
      description: 异步任务提交后的响应结果。
      example:
        output:
          task_status: PENDING
          task_id: 0385dc79-5ff8-4d82-bcb6-xxxxxx
        request_id: 4909100c-7b5a-9f92-bfe5-xxxxxx
      properties:
        request_id:
          type: string
          description: 唯一请求标识符。
        output:
          type: object
          properties:
            task_id:
              type: string
              description: 任务 ID，用于轮询状态。配合 `GET /tasks/{task_id}` 使用。
            task_status:
              type: string
              description: 任务初始状态，通常为 `PENDING`。
              enum:
                - PENDING
                - RUNNING
                - SUCCEEDED
                - FAILED
                - CANCELED
                - UNKNOWN
    AsyncTaskStatusResponse:
      type: object
      description: 异步任务状态及结果。
      example:
        request_id: 7434edb2-3cba-44e6-a772-xxxxxx
        output:
          task_id: 878f591e-ebdf-4e45-97eb-xxxxxx
          task_status: SUCCEEDED
          submit_time: 2025-09-09 11:38:54.741
          scheduled_time: 2025-09-09 11:38:54.781
          end_time: 2025-09-09 11:39:19.484
          results:
            - orig_prompt: Healing-style hand-drawn poster...
              actual_prompt: Childhood-inspired hand-drawn poster design...
              url: https://dashscope-result-sz.oss-cn-shenzhen.aliyuncs.com/7d/xxx.png?Expires=xxxx
        usage:
          image_count: 1
      properties:
        request_id:
          type: string
          description: 唯一请求标识符。
        output:
          type: object
          properties:
            task_id:
              type: string
              description: 任务 ID。
            task_status:
              type: string
              description: |-
                当前任务状态。

                - `PENDING`：任务排队中
                - `RUNNING`：任务处理中
                - `SUCCEEDED`：任务执行成功
                - `FAILED`：任务执行失败
                - `CANCELED`：任务已取消
                - `UNKNOWN`：任务不存在或状态未知
              enum:
                - PENDING
                - RUNNING
                - SUCCEEDED
                - FAILED
                - CANCELED
                - UNKNOWN
            submit_time:
              type: string
              description: 任务提交时间。
            scheduled_time:
              type: string
              description: 任务调度执行时间。
            end_time:
              type: string
              description: 任务完成时间。
            code:
              type: string
              description: 错误码。仅当 `task_status` 为 `FAILED` 时返回。
            message:
              type: string
              description: 错误信息。仅当 `task_status` 为 `FAILED` 时返回。
            results:
              type: array
              description: 生成的图像结果。仅当 `task_status` 为 `SUCCEEDED` 时返回。
              items:
                $ref: "#/components/schemas/AsyncTaskResult"
            task_metrics:
              $ref: "#/components/schemas/TaskMetrics"
        usage:
          type: object
          description: 用量统计。
          properties:
            image_count:
              type: integer
              description: 成功生成的图像数量。
    AsyncTaskResult:
      type: object
      description: 异步任务中的单条生成结果。
      properties:
        orig_prompt:
          type: string
          description: 用户提交的原始提示词。
        actual_prompt:
          type: string
          description: 实际用于生成的提示词（启用 `prompt_extend` 时可能与原始提示词不同）。
        url:
          type: string
          description: 生成图像的 URL。**有效期 24 小时。**
    TaskMetrics:
      type: object
      description: 任务完成度统计。
      properties:
        TOTAL:
          type: integer
          description: 请求生成的图像总数。
        SUCCEEDED:
          type: integer
          description: 成功生成的图像数量。
        FAILED:
          type: integer
          description: 生成失败的图像数量。
    DashScopeErrorResponse:
      type: object
      description: DashScope API 错误响应。
      properties:
        request_id:
          type: string
          description: 唯一请求标识符。
        code:
          type: string
          description: 错误码（如 `InvalidParameter`、`Throttling`、`Unauthorized`）。
          example: InvalidParameter
        message:
          type: string
          description: 人类可读的错误信息。
          example: num_images_per_prompt must be 1
````
