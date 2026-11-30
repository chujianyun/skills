> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 文生视频

> 万相文生视频模型支持文本、图像、音频多模态输入生成视频。wan3.0-video 支持最长 30 秒、自适应宽高比、智能时长、480P/720P/1080P 分辨率、音频开关与参考音频。

- **核心能力**：支持整数时长（2-30 秒）、自定义视频分辨率（480P/720P/1080P）、画面比例控制、提示词改写和水印功能。
- **音频能力**：支持自动配音或自定义音频文件，实现音画同步。**（wan2.5 及以上版本支持）**
- **多镜头叙事**：生成包含多个镜头的视频，同时保持主体在镜头切换间的一致性。**（wan2.6、wan2.7 和 wan3.0 支持）**

**快速入口**：[模型体验](https://platform.qianwenai.com/home/try-ai) **|** API 参考：[wan3.0](/api-reference/video-generation/wan30-video/create-task)、[wan2.7](/api-reference/video-generation/wan27-text-to-video/create-task)、[wan2.6](/api-reference/video-generation/wan-text-to-video/create-task) **|** [提示词指南](/developer-guides/accuracy-tuning/video-generation)

## 快速开始

<div style={{display: "flex", flexWrap: "wrap", gap: "24px", alignItems: "flex-start"}}>
  <div style={{flex: "1 1 360px", minWidth: "280px"}}>
    **输入提示词**

    > <strong>第1个镜头</strong>大远景开篇，镜头从接近地面的低机位开始向前移动，镜头沿草原方向推进，同时向上移动，将视角从贴地逐渐抬升至略高位置，使猎豹从左侧进入画面并与前方逃窜的羚羊共同处于同一追逐路径中，建立清晰的前后空间关系。<strong>第2个镜头</strong>向下移动回到接近地面高度，并沿猎豹运动方向向右移动，与其保持侧向平行关系进行稳定跟随，主体始终处于画面中部偏左位置，背景产生连续横向位移效果，在这一阶段镜头运动保持稳定一段时间以强化速度感与空间连续性。 <strong>第3个镜头</strong>在维持向右移动的同时，沿猎豹运动路径内侧做小幅弧线移动，使画面产生轻微绕行变化但始终保持与主体同向。 <strong>第4个镜头</strong>逐渐减缓横向移动速度并过渡为机位相对稳定，同时执行变焦推进，将视觉焦点逐步压缩至猎豹与羚羊之间不断缩短的距离上。 <strong>第5个镜头</strong>再次向前移动并轻微向下移动，贴近地面逼近两者之间的空间，在猎豹前肢逼近羚羊后方的临界位置停住，形成强烈压迫感与张力，同时配合逐渐增强的交响配乐、持续加密的鼓点、风声与踏地声推进节奏，并在最后阶段压低音乐仅保留环境声与节奏声形成短暂停顿。
  </div>

  <div style={{flex: "1 1 360px", minWidth: "280px"}}>
    **输出视频（多镜头，有声视频）**

    <video controls style={{ width: "100%", borderRadius: "8px" }}>
      <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260415/frxmix/wan2.7-i2v-0402.mp4" type="video/mp4" />
    </video>
  </div>
</div>

调用 API 前，请先[获取 API Key](/api-reference/preparation/api-key)，然后[将 API Key 设置为环境变量](/api-reference/preparation/export-api-key-env)。如需使用 SDK，请先[安装 DashScope SDK](/api-reference/preparation/install-sdk)。

<Tabs>
  <Tab title="Python SDK">
    <Tip>
      请确保 DashScope Python SDK 版本<strong>不低于</strong>`1.25.16`，再运行以下代码。
    </Tip>

    ```python
    import os
    from http import HTTPStatus
    from dashscope import VideoSynthesis
    import dashscope

    # 千问AI平台 API 地址
    dashscope.base_http_api_url = 'https://maas.qianwenaiapi.com/api/v1'
    # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：api_key="sk-xxx"
    api_key = os.getenv("DASHSCOPE_API_KEY")

    print('please wait...')
    rsp = VideoSynthesis.call(api_key=api_key,
                 model='wan3.0-video',
                 prompt='第1个镜头 大远景开篇，镜头从接近地面的低机位开始向前移动，镜头沿草原方向推进，同时向上移动，将视角从贴地逐渐抬升至略高位置，使猎豹从左侧进入画面并与前方逃窜的羚羊共同处于同一追逐路径中，建立清晰的前后空间关系。 第2个镜头 向下移动回到接近地面高度，并沿猎豹运动方向向右移动，与其保持侧向平行关系进行稳定跟随，主体始终处于画面中部偏左位置，背景产生连续横向位移效果，在这一阶段镜头运动保持稳定一段时间以强化速度感与空间连续性。 第3个镜头 在维持向右移动的同时，沿猎豹运动路径内侧做小幅弧线移动，使画面产生轻微绕行变化但始终保持与主体同向。 第4个镜头 逐渐减缓横向移动速度并过渡为机位相对稳定，同时执行变焦推进，将视觉焦点逐步压缩至猎豹与羚羊之间不断缩短的距离上。 第5个镜头 再次向前移动并轻微向下移动，贴近地面逼近两者之间的空间，在猎豹前肢逼近羚羊后方的临界位置停住，形成强烈压迫感与张力，同时配合逐渐增强的交响配乐、持续加密的鼓点、风声与踏地声推进节奏，并在最后阶段压低音乐仅保留环境声与节奏声形成短暂停顿。',
                 resolution="720P",
                 ratio="16:9",
                 duration=15,
                 watermark=True)
    print(rsp)
    if rsp.status_code == HTTPStatus.OK:
      print("video_url:", rsp.output.video_url)
    else:
      print('Failed, status_code: %s, code: %s, message: %s' % (rsp.status_code, rsp.code, rsp.message))
    ```
  </Tab>

  <Tab title="Java SDK">
    <Tip>
      请确保 DashScope Java SDK 版本<strong>不低于</strong>`2.22.14`，再运行以下代码。

      若版本过低，可能会触发 “url error, please check url!” 等错误。请参考[安装 SDK](/api-reference/preparation/install-sdk)进行更新。
    </Tip>

    ```java expandable
    import com.alibaba.dashscope.aigc.videosynthesis.VideoSynthesis;
    import com.alibaba.dashscope.aigc.videosynthesis.VideoSynthesisParam;
    import com.alibaba.dashscope.aigc.videosynthesis.VideoSynthesisResult;
    import com.alibaba.dashscope.exception.ApiException;
    import com.alibaba.dashscope.exception.InputRequiredException;
    import com.alibaba.dashscope.exception.NoApiKeyException;
    import com.alibaba.dashscope.utils.JsonUtils;
    import com.alibaba.dashscope.utils.Constants;

    public class Text2Video {

        static {
            Constants.baseHttpApiUrl = "https://maas.qianwenaiapi.com/api/v1";
        }

        static String apiKey = System.getenv("DASHSCOPE_API_KEY");

        public static void text2video() throws ApiException, NoApiKeyException, InputRequiredException {
            VideoSynthesis vs = new VideoSynthesis();
            VideoSynthesisParam param =
                    VideoSynthesisParam.builder()
                            .apiKey(apiKey)
                            .model("wan3.0-video")
                            .prompt("第1个镜头 大远景开篇，镜头从接近地面的低机位开始向前移动，镜头沿草原方向推进，同时向上移动，将视角从贴地逐渐抬升至略高位置，使猎豹从左侧进入画面并与前方逃窜的羚羊共同处于同一追逐路径中，建立清晰的前后空间关系。 第2个镜头 向下移动回到接近地面高度，并沿猎豹运动方向向右移动，与其保持侧向平行关系进行稳定跟随，主体始终处于画面中部偏左位置，背景产生连续横向位移效果，在这一阶段镜头运动保持稳定一段时间以强化速度感与空间连续性。 第3个镜头 在维持向右移动的同时，沿猎豹运动路径内侧做小幅弧线移动，使画面产生轻微绕行变化但始终保持与主体同向。 第4个镜头 逐渐减缓横向移动速度并过渡为机位相对稳定，同时执行变焦推进，将视觉焦点逐步压缩至猎豹与羚羊之间不断缩短的距离上。 第5个镜头 再次向前移动并轻微向下移动，贴近地面逼近两者之间的空间，在猎豹前肢逼近羚羊后方的临界位置停住，形成强烈压迫感与张力，同时配合逐渐增强的交响配乐、持续加密的鼓点、风声与踏地声推进节奏，并在最后阶段压低音乐仅保留环境声与节奏声形成短暂停顿。")
                            .duration(15)
                            .resolution("720P")
                            .ratio("16:9")
                            .watermark(true)
                            .build();
            System.out.println("please wait...");
            VideoSynthesisResult result = vs.call(param);
            System.out.println(JsonUtils.toJson(result));
        }

        public static void main(String[] args) {
            try {
                text2video();
            } catch (ApiException | NoApiKeyException | InputRequiredException e) {
                System.out.println(e.getMessage());
            }
            System.exit(0);
        }
    }
    ```
  </Tab>

  <Tab title="curl">
    <strong>第 1 步：创建任务，获取 task ID</strong>

    ```bash
    curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/video-synthesis' \
        -H 'X-DashScope-Async: enable' \
        -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
        -H 'Content-Type: application/json' \
        -d '{
        "model": "wan3.0-video",
        "input": {
            "prompt": "第1个镜头 大远景开篇，镜头从接近地面的低机位开始向前移动，镜头沿草原方向推进，同时向上移动，将视角从贴地逐渐抬升至略高位置，使猎豹从左侧进入画面并与前方逃窜的羚羊共同处于同一追逐路径中，建立清晰的前后空间关系。 第2个镜头 向下移动回到接近地面高度，并沿猎豹运动方向向右移动，与其保持侧向平行关系进行稳定跟随，主体始终处于画面中部偏左位置，背景产生连续横向位移效果，在这一阶段镜头运动保持稳定一段时间以强化速度感与空间连续性。 第3个镜头 在维持向右移动的同时，沿猎豹运动路径内侧做小幅弧线移动，使画面产生轻微绕行变化但始终保持与主体同向。 第4个镜头 逐渐减缓横向移动速度并过渡为机位相对稳定，同时执行变焦推进，将视觉焦点逐步压缩至猎豹与羚羊之间不断缩短的距离上。 第5个镜头 再次向前移动并轻微向下移动，贴近地面逼近两者之间的空间，在猎豹前肢逼近羚羊后方的临界位置停住，形成强烈压迫感与张力，同时配合逐渐增强的交响配乐、持续加密的鼓点、风声与踏地声推进节奏，并在最后阶段压低音乐仅保留环境声与节奏声形成短暂停顿。"
        },
        "parameters": {
            "resolution": "720P",
            "ratio": "16:9",
            "watermark": true,
            "duration": 15
        }
    }'
    ```

    <strong>第 2 步：通过 task ID 查询结果</strong>

    将 `task_id` 替换为上一步 API 返回的 `task_id` 值。`task_id` 查询有效期为 24 小时。

    ```bash
    curl -X GET https://maas.qianwenaiapi.com/api/v1/tasks/{task_id} \
    --header "Authorization: Bearer $DASHSCOPE_API_KEY"
    ```
  </Tab>
</Tabs>

<Accordion title="示例代码：wan2.6 及早期模型">
  <Tabs>
    <Tab title="Python SDK">
      <Tip>
        请确保 DashScope Python SDK 版本<strong>不低于</strong>`1.25.16`，再运行以下代码。
      </Tip>

      ```python
      import os
      from http import HTTPStatus
      from dashscope import VideoSynthesis
      import dashscope

      # 千问AI平台 API 地址
      dashscope.base_http_api_url = 'https://maas.qianwenaiapi.com/api/v1'
      # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：api_key="sk-xxx"
      api_key = os.getenv("DASHSCOPE_API_KEY")

      print('please wait...')
      rsp = VideoSynthesis.call(api_key=api_key,
                   model='wan2.6-t2v',
                   prompt='一段紧张刺激的侦探追查故事，展现电影级叙事能力。第1个镜头[0-3秒] 全景：雨夜的纽约街头，霓虹灯闪烁，一位身穿黑色风衣的侦探快步行走。 第2个镜头[3-6秒] 中景：侦探进入一栋老旧建筑，雨水打湿了他的外套，门在他身后缓缓关闭。 第3个镜头[6-9秒] 特写：侦探的眼神坚毅专注，远处传来警笛声，他微微皱眉思考。 第4个镜头[9-12秒] 中景：侦探在昏暗走廊中小心前行，手电筒照亮前方。 第5个镜头[12-15秒] 特写：侦探发现关键线索，脸上露出恍然大悟的表情。',
                   size="1280*720",
                   duration=15,
                   shot_type="multi",
                   watermark=True)
      print(rsp)
      if rsp.status_code == HTTPStatus.OK:
        print("video_url:", rsp.output.video_url)
      else:
        print('Failed, status_code: %s, code: %s, message: %s' % (rsp.status_code, rsp.code, rsp.message))
      ```
    </Tab>

    <Tab title="Java SDK">
      <Tip>
        请确保 DashScope Java SDK 版本<strong>不低于</strong>`2.22.14`，再运行以下代码。

        若版本过低，可能会触发 “url error, please check url!” 等错误。请参考[安装 SDK](/api-reference/preparation/install-sdk)进行更新。
      </Tip>

      ```java expandable
      import com.alibaba.dashscope.aigc.videosynthesis.VideoSynthesis;
      import com.alibaba.dashscope.aigc.videosynthesis.VideoSynthesisParam;
      import com.alibaba.dashscope.aigc.videosynthesis.VideoSynthesisResult;
      import com.alibaba.dashscope.exception.ApiException;
      import com.alibaba.dashscope.exception.InputRequiredException;
      import com.alibaba.dashscope.exception.NoApiKeyException;
      import com.alibaba.dashscope.utils.JsonUtils;
      import com.alibaba.dashscope.utils.Constants;

      public class Text2Video {

          static {
              Constants.baseHttpApiUrl = "https://maas.qianwenaiapi.com/api/v1";
          }

          static String apiKey = System.getenv("DASHSCOPE_API_KEY");

          public static void text2video() throws ApiException, NoApiKeyException, InputRequiredException {
              VideoSynthesis vs = new VideoSynthesis();
              VideoSynthesisParam param =
                      VideoSynthesisParam.builder()
                              .apiKey(apiKey)
                              .model("wan2.6-t2v")
                              .prompt("一段紧张刺激的侦探追查故事，展现电影级叙事能力。第1个镜头[0-3秒] 全景：雨夜的纽约街头，霓虹灯闪烁，一位身穿黑色风衣的侦探快步行走。 第2个镜头[3-6秒] 中景：侦探进入一栋老旧建筑，雨水打湿了他的外套，门在他身后缓缓关闭。 第3个镜头[6-9秒] 特写：侦探的眼神坚毅专注，远处传来警笛声，他微微皱眉思考。 第4个镜头[9-12秒] 中景：侦探在昏暗走廊中小心前行，手电筒照亮前方。 第5个镜头[12-15秒] 特写：侦探发现关键线索，脸上露出恍然大悟的表情。")
                              .duration(15)
                              .size("1280*720")
                              .shotType("multi")
                              .watermark(true)
                              .build();
              System.out.println("please wait...");
              VideoSynthesisResult result = vs.call(param);
              System.out.println(JsonUtils.toJson(result));
          }

          public static void main(String[] args) {
              try {
                  text2video();
              } catch (ApiException | NoApiKeyException | InputRequiredException e) {
                  System.out.println(e.getMessage());
              }
              System.exit(0);
          }
      }
      ```
    </Tab>

    <Tab title="curl">
      <strong>第 1 步：创建任务，获取 task ID</strong>

      ```bash
      curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/video-synthesis' \
          -H 'X-DashScope-Async: enable' \
          -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
          -H 'Content-Type: application/json' \
          -d '{
          "model": "wan2.6-t2v",
          "input": {
              "prompt": "一段紧张刺激的侦探追查故事，展现电影级叙事能力。第1个镜头[0-3秒] 全景：雨夜的纽约街头，霓虹灯闪烁，一位身穿黑色风衣的侦探快步行走。 第2个镜头[3-6秒] 中景：侦探进入一栋老旧建筑，雨水打湿了他的外套，门在他身后缓缓关闭。 第3个镜头[6-9秒] 特写：侦探的眼神坚毅专注，远处传来警笛声，他微微皱眉思考。 第4个镜头[9-12秒] 中景：侦探在昏暗走廊中小心前行，手电筒照亮前方。 第5个镜头[12-15秒] 特写：侦探发现关键线索，脸上露出恍然大悟的表情。"
          },
          "parameters": {
              "size": "1280*720",
              "watermark": true,
              "duration": 15,
              "shot_type":"multi"
          }
      }'
      ```

      <strong>第 2 步：通过 task ID 查询结果</strong>

      将 `task_id` 替换为上一步 API 返回的 `task_id` 值。`task_id` 查询有效期为 24 小时。

      ```bash
      curl -X GET https://maas.qianwenaiapi.com/api/v1/tasks/{task_id} \
      --header "Authorization: Bearer $DASHSCOPE_API_KEY"
      ```
    </Tab>
  </Tabs>
</Accordion>

<strong>输出示例</strong>

> `video_url` 有效期 24 小时，请及时下载视频。

```json
{
    "request_id": "c1209113-8437-424f-a386-xxxxxx",
    "output": {
        "task_id": "966cebcd-dedc-4962-af88-xxxxxx",
        "task_status": "SUCCEEDED",
        "video_url": "https://dashscope-result-sh.oss-accelerate.aliyuncs.com/xxx.mp4?Expires=xxx"
    }
}
```

## 核心能力

### 制作多镜头视频

<strong>支持模型</strong>：`wan3.0、wan2.7 系列、wan2.6 系列模型`。

<strong>功能介绍</strong>：模型可自动进行分镜切换，例如从全景切换到特写，制作 MV 等场景。

<strong>参数设置</strong>：

- <strong>wan3.0</strong>：无需设置 `shot_type`，可以在 `prompt` 中用自然语言描述镜头结构（如使用时间戳分镜描述）。若 `prompt` 中未包含任何镜头结构描述，模型将分析语义内容，自行决策输出单镜头或多镜头视频。
- <strong>wan2.7</strong>：无需设置 `shot_type`，可以在 `prompt` 中用自然语言描述镜头结构（如使用时间戳分镜描述）。若 `prompt` 中未包含任何镜头结构描述，模型将分析语义内容，自行决策输出单镜头或多镜头视频。
- <strong>wan2.6</strong>：`shot_type` 必须设为 `"multi"`，且 `prompt_extend` 必须设为 `true`（开启智能改写以优化分镜描述）。

<div style={{display: "flex", flexWrap: "wrap", gap: "24px", alignItems: "flex-start"}}>
  <div style={{flex: "1 1 360px", minWidth: "280px"}}>
    **示例 1 提示词**

    > 展现未来科技与自然和谐共存的美好愿景。 第1个镜头\[0-2秒] 未来城市的空中花园全景，悬浮植物在微风中摇曳。 第2个镜头\[2-4秒] 机器人园丁正在精心修剪植物，动作精准而优雅。 第3个镜头\[4-7秒] 阳光透过透明穹顶洒下，照亮整个花园，展现科技与自然的完美融合。 第4个镜头\[7-10秒] 镜头拉远，展现整个未来城市的壮观景象，空中花园只是其中的一部分。
  </div>

  <div style={{flex: "1 1 360px", minWidth: "280px"}}>
    **示例 1 输出视频**

    <video controls style={{ width: "100%", borderRadius: "8px" }}>
      <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260123/gljfhl/wan-i2v-video-multi.mp4" type="video/mp4" />
    </video>
  </div>
</div>

<div style={{display: "flex", flexWrap: "wrap", gap: "24px", alignItems: "flex-start"}}>
  <div style={{flex: "1 1 360px", minWidth: "280px"}}>
    **示例 2 提示词**

    > 这是一段以硬核对决为核心的武侠电影片段，在正午烈日照射的石板空地上，两名男子相对冲刺。一人出掌攻击，被对手旋身以手臂硬抗，相撞的冲击力震散地面微尘。随后两人在极小空间内拳掌疾速交错，一人腾空连环重踢，迫使对手双臂交叉抵挡并向后滑行数米，在石面磨出清晰白痕。最终两人分立两端，在剧烈呼吸中死死锁定对方。画面呈现出锐利光影下的写实动作质感，营造出从强力爆发到肃杀对峙的基调。
  </div>

  <div style={{flex: "1 1 360px", minWidth: "280px"}}>
    **示例 2 输出视频**

    <video controls style={{ width: "100%", borderRadius: "8px" }}>
      <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260415/fuuwgg/wengtingyu_Wan2.7_evaluation_evaluation_results-10.mp4" type="video/mp4" />
    </video>
  </div>
</div>

<div style={{display: "flex", flexWrap: "wrap", gap: "24px", alignItems: "flex-start"}}>
  <div style={{flex: "1 1 360px", minWidth: "280px"}}>
    **示例 3 提示词**

    > 这是一段以"青春期暗恋试探"为核心的校园电影片段。夕阳斜照操场，两人并肩而立，男同学抱着篮球，目光躲闪地问："下周的联欢会，你要参加吗？"女同学摆弄着鬓角碎发，试探性地回道："如果……你也去的话，我就去。"听到回答，男同学喉结滚动，嘴角虽强行压抑却仍牵动出欣喜，只能望着远方强装镇定。画面呈现清透自然的暖色调，营造出细腻而克制的青春初恋基调。
  </div>

  <div style={{flex: "1 1 360px", minWidth: "280px"}}>
    **示例 3 输出视频**

    <video controls style={{ width: "100%", borderRadius: "8px" }}>
      <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260415/dnoian/wengtingyu_Wan2.7_evaluation_evaluation_results-11.mp4" type="video/mp4" />
    </video>
  </div>
</div>

<Tabs>
  <Tab title="Python SDK">
    > 请确保 DashScope Python SDK 版本不低于 `1.25.16`，可参考[安装 SDK](/api-reference/preparation/install-sdk)进行更新。

    ```python expandable
    import os
    from http import HTTPStatus
    from dashscope import VideoSynthesis
    import dashscope

    # 千问AI平台 API 地址
    dashscope.base_http_api_url = 'https://maas.qianwenaiapi.com/api/v1'

    # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：api_key="sk-xxx"
    # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：api_key="sk-xxx"
    api_key = os.getenv("DASHSCOPE_API_KEY")

    def sample_async_call_t2v():
      # 异步调用，返回一个task_id
      rsp = VideoSynthesis.async_call(api_key=api_key,
                      model='wan3.0-video',
                      prompt='展现未来科技与自然和谐共存的美好愿景。 第1个镜头[0-2秒] 未来城市的空中花园全景，悬浮植物在微风中摇曳。 第2个镜头[2-4秒] 机器人园丁正在精心修剪植物，动作精准而优雅。 第3个镜头[4-7秒] 阳光透过透明穹顶洒下，照亮整个花园，展现科技与自然的完美融合。 第4个镜头[7-10秒] 镜头拉远，展现整个未来城市的壮观景象，空中花园只是其中的一部分。',
                      resolution='720P',
                      ratio='16:9',
                      duration=10,
                      watermark=True,
                      seed=12345)
      print(rsp)
      if rsp.status_code == HTTPStatus.OK:
        print("task_id: %s" % rsp.output.task_id)
      else:
        print('Failed, status_code: %s, code: %s, message: %s' % (rsp.status_code, rsp.code, rsp.message))

      # 等待异步任务结束
      rsp = VideoSynthesis.wait(task=rsp, api_key=api_key)
      print(rsp)
      if rsp.status_code == HTTPStatus.OK:
        print(rsp.output.video_url)
      else:
        print('Failed, status_code: %s, code: %s, message: %s' % (rsp.status_code, rsp.code, rsp.message))

    if __name__ == '__main__':
      sample_async_call_t2v()
    ```
  </Tab>

  <Tab title="Java SDK">
    > 请确保 DashScope Java SDK 版本不低于 `2.22.14`，可参考[安装 SDK](/api-reference/preparation/install-sdk)进行更新。

    ```java expandable
    import com.alibaba.dashscope.aigc.videosynthesis.VideoSynthesis;
    import com.alibaba.dashscope.aigc.videosynthesis.VideoSynthesisParam;
    import com.alibaba.dashscope.aigc.videosynthesis.VideoSynthesisResult;
    import com.alibaba.dashscope.exception.ApiException;
    import com.alibaba.dashscope.exception.InputRequiredException;
    import com.alibaba.dashscope.exception.NoApiKeyException;
    import com.alibaba.dashscope.utils.JsonUtils;
    import com.alibaba.dashscope.utils.Constants;

    public class Text2Video {
        static {
            Constants.baseHttpApiUrl = "https://maas.qianwenaiapi.com/api/v1";
        }

        static String apiKey = System.getenv("DASHSCOPE_API_KEY");

        public static void text2video() throws ApiException, NoApiKeyException, InputRequiredException {
            VideoSynthesis vs = new VideoSynthesis();
            VideoSynthesisParam param =
                    VideoSynthesisParam.builder()
                            .apiKey(apiKey)
                            .model("wan3.0-video")
                            .prompt("展现未来科技与自然和谐共存的美好愿景。 第1个镜头[0-2秒] 未来城市的空中花园全景，悬浮植物在微风中摇曳。 第2个镜头[2-4秒] 机器人园丁正在精心修剪植物，动作精准而优雅。 第3个镜头[4-7秒] 阳光透过透明穹顶洒下，照亮整个花园，展现科技与自然的完美融合。 第4个镜头[7-10秒] 镜头拉远，展现整个未来城市的壮观景象，空中花园只是其中的一部分。")
                            .resolution("720P")
                            .ratio("16:9")
                            .duration(10)
                            .watermark(true)
                            .seed(12345)
                            .build();
            // 异步调用
            VideoSynthesisResult task = vs.asyncCall(param);
            System.out.println(JsonUtils.toJson(task));
            System.out.println("please wait...");

            // 获取结果
            VideoSynthesisResult result = vs.wait(task, apiKey);
            System.out.println(JsonUtils.toJson(result));
        }

        public static void main(String[] args) {
            try {
                text2video();
            } catch (ApiException | NoApiKeyException | InputRequiredException e) {
                System.out.println(e.getMessage());
            }
            System.exit(0);
        }
    }
    ```
  </Tab>

  <Tab title="curl">
    <strong>第 1 步：创建任务，获取 task ID</strong>

    ```bash
    curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/video-synthesis' \
        -H 'X-DashScope-Async: enable' \
        -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
        -H 'Content-Type: application/json' \
        -d '{
        "model": "wan3.0-video",
        "input": {
            "prompt": "展现未来科技与自然和谐共存的美好愿景。 第1个镜头[0-2秒] 未来城市的空中花园全景，悬浮植物在微风中摇曳。 第2个镜头[2-4秒] 机器人园丁正在精心修剪植物，动作精准而优雅。 第3个镜头[4-7秒] 阳光透过透明穹顶洒下，照亮整个花园，展现科技与自然的完美融合。 第4个镜头[7-10秒] 镜头拉远，展现整个未来城市的壮观景象，空中花园只是其中的一部分。"
        },
        "parameters": {
            "resolution": "720P",
            "ratio": "16:9",
            "watermark": true,
            "duration": 10
        }
    }'
    ```

    <strong>第 2 步：通过 task ID 查询结果</strong>

    将 `task_id` 替换为上一步 API 返回的 `task_id` 值。`task_id` 查询有效期为 24 小时。

    ```bash
    curl -X GET https://maas.qianwenaiapi.com/api/v1/tasks/{task_id} \
    --header "Authorization: Bearer $DASHSCOPE_API_KEY"
    ```
  </Tab>
</Tabs>

<Accordion title="示例代码：wan2.6 模型">
  <Tabs>
    <Tab title="Python SDK">
      > 请确保 DashScope Python SDK 版本不低于 `1.25.16`，可参考[安装 SDK](/api-reference/preparation/install-sdk)进行更新。

      ```python expandable
      import os
      from http import HTTPStatus
      from dashscope import VideoSynthesis
      import dashscope

      # 千问AI平台 API 地址
      dashscope.base_http_api_url = 'https://maas.qianwenaiapi.com/api/v1'

      # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：api_key="sk-xxx"
      # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：api_key="sk-xxx"
      api_key = os.getenv("DASHSCOPE_API_KEY")

      def sample_async_call_t2v():
        # 异步调用，返回一个task_id
        rsp = VideoSynthesis.async_call(api_key=api_key,
                        model='wan2.6-t2v',
                        prompt='展现未来科技与自然和谐共存的美好愿景。 第1个镜头[0-2秒] 未来城市的空中花园全景，悬浮植物在微风中摇曳。 第2个镜头[2-4秒] 机器人园丁正在精心修剪植物，动作精准而优雅。 第3个镜头[4-7秒] 阳光透过透明穹顶洒下，照亮整个花园，展现科技与自然的完美融合。 第4个镜头[7-10秒] 镜头拉远，展现整个未来城市的壮观景象，空中花园只是其中的一部分。',
                        size='1280*720',
                        duration=10,
                        shot_type='multi',
                             watermark=True,
                        seed=12345)
        print(rsp)
        if rsp.status_code == HTTPStatus.OK:
          print("task_id: %s" % rsp.output.task_id)
        else:
          print('Failed, status_code: %s, code: %s, message: %s' % (rsp.status_code, rsp.code, rsp.message))

        # 等待异步任务结束
        rsp = VideoSynthesis.wait(task=rsp, api_key=api_key)
        print(rsp)
        if rsp.status_code == HTTPStatus.OK:
          print(rsp.output.video_url)
        else:
          print('Failed, status_code: %s, code: %s, message: %s' % (rsp.status_code, rsp.code, rsp.message))

      if __name__ == '__main__':
        sample_async_call_t2v()
      ```
    </Tab>

    <Tab title="Java SDK">
      > 请确保 DashScope Java SDK 版本不低于 `2.22.14`，可参考[安装 SDK](/api-reference/preparation/install-sdk)进行更新。

      ```java expandable
      import com.alibaba.dashscope.aigc.videosynthesis.VideoSynthesis;
      import com.alibaba.dashscope.aigc.videosynthesis.VideoSynthesisParam;
      import com.alibaba.dashscope.aigc.videosynthesis.VideoSynthesisResult;
      import com.alibaba.dashscope.exception.ApiException;
      import com.alibaba.dashscope.exception.InputRequiredException;
      import com.alibaba.dashscope.exception.NoApiKeyException;
      import com.alibaba.dashscope.utils.JsonUtils;
      import com.alibaba.dashscope.utils.Constants;

      public class Text2Video {
          static {
              Constants.baseHttpApiUrl = "https://maas.qianwenaiapi.com/api/v1";
          }

          static String apiKey = System.getenv("DASHSCOPE_API_KEY");

          public static void text2video() throws ApiException, NoApiKeyException, InputRequiredException {
              VideoSynthesis vs = new VideoSynthesis();
              VideoSynthesisParam param =
                      VideoSynthesisParam.builder()
                              .apiKey(apiKey)
                              .model("wan2.6-t2v")
                              .prompt("展现未来科技与自然和谐共存的美好愿景。 第1个镜头[0-2秒] 未来城市的空中花园全景，悬浮植物在微风中摇曳。 第2个镜头[2-4秒] 机器人园丁正在精心修剪植物，动作精准而优雅。 第3个镜头[4-7秒] 阳光透过透明穹顶洒下，照亮整个花园，展现科技与自然的完美融合。 第4个镜头[7-10秒] 镜头拉远，展现整个未来城市的壮观景象，空中花园只是其中的一部分。")
                              .negativePrompt("")
                              .size("1280*720")
                              .duration(10)
                              .shotType("multi")
                              .watermark(true)
                              .seed(12345)
                              .build();
              // 异步调用
              VideoSynthesisResult task = vs.asyncCall(param);
              System.out.println(JsonUtils.toJson(task));
              System.out.println("please wait...");

              // 获取结果
              VideoSynthesisResult result = vs.wait(task, apiKey);
              System.out.println(JsonUtils.toJson(result));
          }

          public static void main(String[] args) {
              try {
                  text2video();
              } catch (ApiException | NoApiKeyException | InputRequiredException e) {
                  System.out.println(e.getMessage());
              }
              System.exit(0);
          }
      }
      ```
    </Tab>

    <Tab title="curl">
      <strong>第 1 步：创建任务，获取 task ID</strong>

      ```bash
      curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/video-synthesis' \
          -H 'X-DashScope-Async: enable' \
          -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
          -H 'Content-Type: application/json' \
          -d '{
          "model": "wan2.6-t2v",
          "input": {
              "prompt": "展现未来科技与自然和谐共存的美好愿景。 第1个镜头[0-2秒] 未来城市的空中花园全景，悬浮植物在微风中摇曳。 第2个镜头[2-4秒] 机器人园丁正在精心修剪植物，动作精准而优雅。 第3个镜头[4-7秒] 阳光透过透明穹顶洒下，照亮整个花园，展现科技与自然的完美融合。 第4个镜头[7-10秒] 镜头拉远，展现整个未来城市的壮观景象，空中花园只是其中的一部分。"
          },
          "parameters": {
              "size": "1280*720",
              "watermark": true,
              "duration": 10,
              "shot_type": "multi"
          }
      }'
      ```

      <strong>第 2 步：通过 task ID 查询结果</strong>

      将 `task_id` 替换为上一步 API 返回的 `task_id` 值。`task_id` 查询有效期为 24 小时。

      ```bash
      curl -X GET https://maas.qianwenaiapi.com/api/v1/tasks/{task_id} \
      --header "Authorization: Bearer $DASHSCOPE_API_KEY"
      ```
    </Tab>
  </Tabs>
</Accordion>

### 实现声画同步

<strong>支持模型</strong>：`wan3.0、wan2.7 系列、wan2.6 系列、wan2.5 系列模型`。

<strong>功能介绍</strong>：让视频画面中的人物"开口说话"或唱歌，嘴型与音频匹配。更多示例请参见[提示词指南](/developer-guides/accuracy-tuning/video-generation)。

<strong>参数设置：</strong>

- <strong>传入音频文件</strong>：传入 `audio_url`。模型会根据音频文件对齐口型。
- <strong>自动配音</strong>：默认输出有声视频，无需传入 `audio_url`。模型会根据画面自动生成背景音效、音乐或人声。

<div style={{display: "flex", flexWrap: "wrap", gap: "24px", alignItems: "flex-start"}}>
  <div style={{flex: "1 1 360px", minWidth: "280px"}}>
    **输入提示词**

    > 一幅史诗级可爱的场景。一只小巧可爱的卡通小猫将军，身穿细节精致的金色盔甲，头戴一个稍大的头盔，勇敢地站在悬崖上。他骑着一匹虽小但英勇的战马，说："青海长云暗雪山，孤城遥望玉门关。黄沙百战穿金甲，不破楼兰终不还"。悬崖下方，一支由老鼠组成的、数量庞大、无穷无尽的军队正带着临时制作的武器向前冲锋。这是一个戏剧性的、大规模的战斗场景，灵感来自中国古代的战争史诗。远处的雪山上空，天空乌云密布。整体氛围是"可爱"与"霸气"的搞笑和史诗般的融合。

    **输入音频**

    <audio controls style={{ width: "100%" }}>
      <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250923/hbiayh/%E4%BB%8E%E5%86%9B%E8%A1%8C.mp3" type="audio/mpeg" />
    </audio>
  </div>

  <div style={{flex: "1 1 360px", minWidth: "280px"}}>
    **输出视频（有声视频）**

    <video controls style={{ width: "100%", borderRadius: "8px" }}>
      <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260123/gmtbvz/wan-t2v-audio.mp4" type="video/mp4" />
    </video>
  </div>
</div>

<Tabs>
  <Tab title="Python SDK">
    > 请确保 DashScope Python SDK 版本不低于 `1.25.16`，可参考[安装 SDK](/api-reference/preparation/install-sdk)进行更新。

    ```python expandable
    import os
    from http import HTTPStatus
    from dashscope import VideoSynthesis
    import dashscope

    # 千问AI平台 API 地址
    dashscope.base_http_api_url = 'https://maas.qianwenaiapi.com/api/v1'

    # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：api_key="sk-xxx"
    # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：api_key="sk-xxx"
    api_key = os.getenv("DASHSCOPE_API_KEY")

    def sample_async_call_t2v():
      # 异步调用，返回一个task_id
      rsp = VideoSynthesis.async_call(api_key=api_key,
                      model='wan3.0-video',
                      prompt='一幅史诗级可爱的场景。一只小巧可爱的卡通小猫将军，身穿细节精致的金色盔甲，头戴一个稍大的头盔，勇敢地站在悬崖上。他骑着一匹虽小但英勇的战马，说：“青海长云暗雪山，孤城遥望玉门关。黄沙百战穿金甲，不破楼兰终不还。”。悬崖下方，一支由老鼠组成的、数量庞大、无穷无尽的军队正带着临时制作的武器向前冲锋。这是一个戏剧性的、大规模的战斗场景，灵感来自中国古代的战争史诗。远处的雪山上空，天空乌云密布。整体氛围是“可爱”与“霸气”的搞笑和史诗般的融合。',
                      audio_url='https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250923/hbiayh/%E4%BB%8E%E5%86%9B%E8%A1%8C.mp3',
                      resolution='720P',
                      ratio='16:9',
                      duration=10,
                      watermark=True,
                      negative_prompt="",
                      seed=12345)
      print(rsp)
      if rsp.status_code == HTTPStatus.OK:
        print("task_id: %s" % rsp.output.task_id)
      else:
        print('Failed, status_code: %s, code: %s, message: %s' % (rsp.status_code, rsp.code, rsp.message))

      # 等待异步任务结束
      rsp = VideoSynthesis.wait(task=rsp, api_key=api_key)
      print(rsp)
      if rsp.status_code == HTTPStatus.OK:
        print(rsp.output.video_url)
      else:
        print('Failed, status_code: %s, code: %s, message: %s' % (rsp.status_code, rsp.code, rsp.message))

    if __name__ == '__main__':
      sample_async_call_t2v()
    ```
  </Tab>

  <Tab title="Java SDK">
    > 请确保 DashScope Java SDK 版本不低于 `2.22.14`，可参考[安装 SDK](/api-reference/preparation/install-sdk)进行更新。

    ```java expandable
    import com.alibaba.dashscope.aigc.videosynthesis.VideoSynthesis;
    import com.alibaba.dashscope.aigc.videosynthesis.VideoSynthesisParam;
    import com.alibaba.dashscope.aigc.videosynthesis.VideoSynthesisResult;
    import com.alibaba.dashscope.exception.ApiException;
    import com.alibaba.dashscope.exception.InputRequiredException;
    import com.alibaba.dashscope.exception.NoApiKeyException;
    import com.alibaba.dashscope.utils.JsonUtils;
    import com.alibaba.dashscope.utils.Constants;

    public class Text2Video {
        static {
            Constants.baseHttpApiUrl = "https://maas.qianwenaiapi.com/api/v1";
        }

        static String apiKey = System.getenv("DASHSCOPE_API_KEY");

        public static void text2video() throws ApiException, NoApiKeyException, InputRequiredException {
            VideoSynthesis vs = new VideoSynthesis();
            VideoSynthesisParam param =
                    VideoSynthesisParam.builder()
                            .apiKey(apiKey)
                            .model("wan3.0-video")
                            .prompt("一幅史诗级可爱的场景。一只小巧可爱的卡通小猫将军，身穿细节精致的金色盔甲，头戴一个稍大的头盔，勇敢地站在悬崖上。他骑着一匹虽小但英勇的战马，说："青海长云暗雪山，孤城遥望玉门关。黄沙百战穿金甲，不破楼兰终不还。"。悬崖下方，一支由老鼠组成的、数量庞大、无穷无尽的军队正带着临时制作的武器向前冲锋。这是一个戏剧性的、大规模的战斗场景，灵感来自中国古代的战争史诗。远处的雪山上空，天空乌云密布。整体氛围是"可爱"与"霸气"的搞笑和史诗般的融合。")
                            .audioUrl("https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250923/hbiayh/%E4%BB%8E%E5%86%9B%E8%A1%8C.mp3")
                            .negativePrompt("")
                            .resolution("720P")
                            .ratio("16:9")
                            .duration(10)
                            .watermark(true)
                            .seed(12345)
                            .build();
            // 异步调用
            VideoSynthesisResult task = vs.asyncCall(param);
            System.out.println(JsonUtils.toJson(task));
            System.out.println("please wait...");

            // 获取结果
            VideoSynthesisResult result = vs.wait(task, apiKey);
            System.out.println(JsonUtils.toJson(result));
        }

        public static void main(String[] args) {
            try {
                text2video();
            } catch (ApiException | NoApiKeyException | InputRequiredException e) {
                System.out.println(e.getMessage());
            }
            System.exit(0);
        }
    }
    ```
  </Tab>

  <Tab title="curl">
    <strong>第 1 步：创建任务，获取 task ID</strong>

    ```bash
    curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/video-synthesis' \
        -H 'X-DashScope-Async: enable' \
        -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
        -H 'Content-Type: application/json' \
        -d '{
        "model": "wan3.0-video",
        "input": {
            "prompt": "一幅史诗级可爱的场景。一只小巧可爱的卡通小猫将军，身穿细节精致的金色盔甲，头戴一个稍大的头盔，勇敢地站在悬崖上。他骑着一匹虽小但英勇的战马，说："青海长云暗雪山，孤城遥望玉门关。黄沙百战穿金甲，不破楼兰终不还。"。悬崖下方，一支由老鼠组成的、数量庞大、无穷无尽的军队正带着临时制作的武器向前冲锋。这是一个戏剧性的、大规模的战斗场景，灵感来自中国古代的战争史诗。远处的雪山上空，天空乌云密布。整体氛围是"可爱"与"霸气"的搞笑和史诗般的融合。",
            "audio_url": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250923/hbiayh/%E4%BB%8E%E5%86%9B%E8%A1%8C.mp3"
        },
        "parameters": {
            "resolution": "720P",
            "ratio": "16:9",
            "watermark": true,
            "duration": 10
        }
    }'
    ```

    <strong>第 2 步：通过 task ID 查询结果</strong>

    将 `task_id` 替换为上一步 API 返回的 `task_id` 值。`task_id` 查询有效期为 24 小时。

    ```bash
    curl -X GET https://maas.qianwenaiapi.com/api/v1/tasks/{task_id} \
    --header "Authorization: Bearer $DASHSCOPE_API_KEY"
    ```
  </Tab>
</Tabs>

<Accordion title="示例代码：wan2.6 模型">
  <Tabs>
    <Tab title="Python SDK">
      > 请确保 DashScope Python SDK 版本不低于 `1.25.16`，可参考[安装 SDK](/api-reference/preparation/install-sdk)进行更新。

      ```python expandable
      import os
      from http import HTTPStatus
      from dashscope import VideoSynthesis
      import dashscope

      # 千问AI平台 API 地址
      dashscope.base_http_api_url = 'https://maas.qianwenaiapi.com/api/v1'

      # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：api_key="sk-xxx"
      # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：api_key="sk-xxx"
      api_key = os.getenv("DASHSCOPE_API_KEY")

      def sample_async_call_t2v():
        # 异步调用，返回一个task_id
        rsp = VideoSynthesis.async_call(api_key=api_key,
                        model='wan2.6-t2v',
                        prompt='一幅史诗级可爱的场景。一只小巧可爱的卡通小猫将军，身穿细节精致的金色盔甲，头戴一个稍大的头盔，勇敢地站在悬崖上。他骑着一匹虽小但英勇的战马，说：“青海长云暗雪山，孤城遥望玉门关。黄沙百战穿金甲，不破楼兰终不还。”。悬崖下方，一支由老鼠组成的、数量庞大、无穷无尽的军队正带着临时制作的武器向前冲锋。这是一个戏剧性的、大规模的战斗场景，灵感来自中国古代的战争史诗。远处的雪山上空，天空乌云密布。整体氛围是“可爱”与“霸气”的搞笑和史诗般的融合。',
                        audio_url='https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250923/hbiayh/%E4%BB%8E%E5%86%9B%E8%A1%8C.mp3',
                        size='1280*720',
                        duration=10,
                        watermark=True,
                        seed=12345)
        print(rsp)
        if rsp.status_code == HTTPStatus.OK:
          print("task_id: %s" % rsp.output.task_id)
        else:
          print('Failed, status_code: %s, code: %s, message: %s' % (rsp.status_code, rsp.code, rsp.message))

        # 等待异步任务结束
        rsp = VideoSynthesis.wait(task=rsp, api_key=api_key)
        print(rsp)
        if rsp.status_code == HTTPStatus.OK:
          print(rsp.output.video_url)
        else:
          print('Failed, status_code: %s, code: %s, message: %s' % (rsp.status_code, rsp.code, rsp.message))

      if __name__ == '__main__':
        sample_async_call_t2v()
      ```
    </Tab>

    <Tab title="Java SDK">
      > 请确保 DashScope Java SDK 版本不低于 `2.22.14`，可参考[安装 SDK](/api-reference/preparation/install-sdk)进行更新。

      ```java expandable
      import com.alibaba.dashscope.aigc.videosynthesis.VideoSynthesis;
      import com.alibaba.dashscope.aigc.videosynthesis.VideoSynthesisParam;
      import com.alibaba.dashscope.aigc.videosynthesis.VideoSynthesisResult;
      import com.alibaba.dashscope.exception.ApiException;
      import com.alibaba.dashscope.exception.InputRequiredException;
      import com.alibaba.dashscope.exception.NoApiKeyException;
      import com.alibaba.dashscope.utils.JsonUtils;
      import com.alibaba.dashscope.utils.Constants;

      public class Text2Video {
          static {
              Constants.baseHttpApiUrl = "https://maas.qianwenaiapi.com/api/v1";
          }

          static String apiKey = System.getenv("DASHSCOPE_API_KEY");

          public static void text2video() throws ApiException, NoApiKeyException, InputRequiredException {
              VideoSynthesis vs = new VideoSynthesis();
              VideoSynthesisParam param =
                      VideoSynthesisParam.builder()
                              .apiKey(apiKey)
                              .model("wan2.6-t2v")
                              .prompt("一幅史诗级可爱的场景。一只小巧可爱的卡通小猫将军，身穿细节精致的金色盔甲，头戴一个稍大的头盔，勇敢地站在悬崖上。他骑着一匹虽小但英勇的战马，说："青海长云暗雪山，孤城遥望玉门关。黄沙百战穿金甲，不破楼兰终不还。"。悬崖下方，一支由老鼠组成的、数量庞大、无穷无尽的军队正带着临时制作的武器向前冲锋。这是一个戏剧性的、大规模的战斗场景，灵感来自中国古代的战争史诗。远处的雪山上空，天空乌云密布。整体氛围是"可爱"与"霸气"的搞笑和史诗般的融合。")
                              .audioUrl("https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250923/hbiayh/%E4%BB%8E%E5%86%9B%E8%A1%8C.mp3")
                              .negativePrompt("")
                              .size("1280*720")
                              .duration(10)
                              .watermark(true)
                              .seed(12345)
                              .build();
              // 异步调用
              VideoSynthesisResult task = vs.asyncCall(param);
              System.out.println(JsonUtils.toJson(task));
              System.out.println("please wait...");

              // 获取结果
              VideoSynthesisResult result = vs.wait(task, apiKey);
              System.out.println(JsonUtils.toJson(result));
          }

          public static void main(String[] args) {
              try {
                  text2video();
              } catch (ApiException | NoApiKeyException | InputRequiredException e) {
                  System.out.println(e.getMessage());
              }
              System.exit(0);
          }
      }
      ```
    </Tab>

    <Tab title="curl">
      <strong>第 1 步：创建任务，获取 task ID</strong>

      ```bash
      curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/video-synthesis' \
          -H 'X-DashScope-Async: enable' \
          -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
          -H 'Content-Type: application/json' \
          -d '{
          "model": "wan2.6-t2v",
          "input": {
              "prompt": "一幅史诗级可爱的场景。一只小巧可爱的卡通小猫将军，身穿细节精致的金色盔甲，头戴一个稍大的头盔，勇敢地站在悬崖上。他骑着一匹虽小但英勇的战马，说："青海长云暗雪山，孤城遥望玉门关。黄沙百战穿金甲，不破楼兰终不还。"。悬崖下方，一支由老鼠组成的、数量庞大、无穷无尽的军队正带着临时制作的武器向前冲锋。这是一个戏剧性的、大规模的战斗场景，灵感来自中国古代的战争史诗。远处的雪山上空，天空乌云密布。整体氛围是"可爱"与"霸气"的搞笑和史诗般的融合。",
              "audio_url": "https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250923/hbiayh/%E4%BB%8E%E5%86%9B%E8%A1%8C.mp3"
          },
          "parameters": {
              "size": "1280*720",
              "watermark": true,
              "duration": 10
          }
      }'
      ```

      <strong>第 2 步：通过 task ID 查询结果</strong>

      将 `task_id` 替换为上一步 API 返回的 `task_id` 值。`task_id` 查询有效期为 24 小时。

      ```bash
      curl -X GET https://maas.qianwenaiapi.com/api/v1/tasks/{task_id} \
      --header "Authorization: Bearer $DASHSCOPE_API_KEY"
      ```
    </Tab>
  </Tabs>
</Accordion>

### 生成无声视频

<strong>支持模型</strong>：`wan2.2 系列模型`、`wanx2.1 系列模型`。

<strong>功能介绍</strong>：适用于无需音频的纯视觉展示场景，如动态海报、无声短视频等。

<strong>参数设置</strong>：wan2.2 及以下版本模型，默认生成无声视频，无需额外配置。

<div style={{display: "flex", flexWrap: "wrap", gap: "24px", alignItems: "flex-start"}}>
  <div style={{flex: "1 1 360px", minWidth: "280px"}}>
    **输入提示词**

    > 边缘光，低对比度，中近景，日光，左侧重构图，干净的单人镜头，暖色调，柔光，晴天光，侧光，白天，一个年轻的女孩坐在高草丛生的田野中，两条毛发蓬松的小毛驴站在她身后。女孩大约十一二岁，穿着简单的碎花裙子，头发扎成两条麻花辫，脸上带着纯真的笑容。她双腿交叉坐下，双手轻轻抚弄身旁的野花。小毛驴体型健壮，耳朵竖起，好奇地望着镜头方向。阳光洒在田野上，营造出温暖自然的画面感。
  </div>

  <div style={{flex: "1 1 360px", minWidth: "280px"}}>
    **输出视频（无声视频）**

    <video controls style={{ width: "100%", borderRadius: "8px" }}>
      <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260331/vpefhu/wan-t2v-no-audio-video.mp4" type="video/mp4" />
    </video>
  </div>
</div>

<Tabs>
  <Tab title="Python SDK">
    > 请确保 DashScope Python SDK 版本不低于 `1.25.16`，可参考[安装 SDK](/api-reference/preparation/install-sdk)进行更新。

    ```python expandable
    import os
    from http import HTTPStatus
    from dashscope import VideoSynthesis
    import dashscope

    # 千问AI平台 API 地址
    dashscope.base_http_api_url = 'https://maas.qianwenaiapi.com/api/v1'

    # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：api_key="sk-xxx"
    # 若没有配置环境变量，请用千问AI平台API Key将下行替换为：api_key="sk-xxx"
    api_key = os.getenv("DASHSCOPE_API_KEY")

    def sample_async_call_t2v():
      # 异步调用，返回一个task_id
      rsp = VideoSynthesis.async_call(api_key=api_key,
                      model='wan2.2-t2v-plus',
                      prompt='边缘光，低对比度，中近景，日光，左侧重构图，干净的单人镜头，暖色调，柔光，晴天光，侧光，白天，一个年轻的女孩坐在高草丛生的田野中，两条毛发蓬松的小毛驴站在她身后。女孩大约十一二岁，穿着简单的碎花裙子，头发扎成两条麻花辫，脸上带着纯真的笑容。她双腿交叉坐下，双手轻轻抚弄身旁的野花。小毛驴体型健壮，耳朵竖起，好奇地望着镜头方向。阳光洒在田野上，营造出温暖自然的画面感。',
                           size='832*480',
                      watermark=True,
                      seed=12345)
      print(rsp)
      if rsp.status_code == HTTPStatus.OK:
        print("task_id: %s" % rsp.output.task_id)
      else:
        print('Failed, status_code: %s, code: %s, message: %s' % (rsp.status_code, rsp.code, rsp.message))

      # 等待异步任务结束
      rsp = VideoSynthesis.wait(task=rsp, api_key=api_key)
      print(rsp)
      if rsp.status_code == HTTPStatus.OK:
        print(rsp.output.video_url)
      else:
        print('Failed, status_code: %s, code: %s, message: %s' % (rsp.status_code, rsp.code, rsp.message))

    if __name__ == '__main__':
      sample_async_call_t2v()
    ```
  </Tab>

  <Tab title="Java SDK">
    > 请确保 DashScope Java SDK 版本不低于 `2.22.14`，可参考[安装 SDK](/api-reference/preparation/install-sdk)进行更新。

    ```java expandable
    import com.alibaba.dashscope.aigc.videosynthesis.VideoSynthesis;
    import com.alibaba.dashscope.aigc.videosynthesis.VideoSynthesisParam;
    import com.alibaba.dashscope.aigc.videosynthesis.VideoSynthesisResult;
    import com.alibaba.dashscope.exception.ApiException;
    import com.alibaba.dashscope.exception.InputRequiredException;
    import com.alibaba.dashscope.exception.NoApiKeyException;
    import com.alibaba.dashscope.utils.JsonUtils;
    import com.alibaba.dashscope.utils.Constants;

    public class Text2Video {
        static {
            Constants.baseHttpApiUrl = "https://maas.qianwenaiapi.com/api/v1";
        }

        static String apiKey = System.getenv("DASHSCOPE_API_KEY");

        public static void text2video() throws ApiException, NoApiKeyException, InputRequiredException {
            VideoSynthesis vs = new VideoSynthesis();
            VideoSynthesisParam param =
                    VideoSynthesisParam.builder()
                            .apiKey(apiKey)
                            .model("wan2.2-t2v-plus")
                            .prompt("边缘光，低对比度，中近景，日光，左侧重构图，干净的单人镜头，暖色调，柔光，晴天光，侧光，白天，一个年轻的女孩坐在高草丛生的田野中，两条毛发蓬松的小毛驴站在她身后。女孩大约十一二岁，穿着简单的碎花裙子，头发扎成两条麻花辫，脸上带着纯真的笑容。她双腿交叉坐下，双手轻轻抚弄身旁的野花。小毛驴体型健壮，耳朵竖起，好奇地望着镜头方向。阳光洒在田野上，营造出温暖自然的画面感。")
                            .size("832*480")
                            .watermark(true)
                            .seed(12345)
                            .build();
            // 异步调用
            VideoSynthesisResult task = vs.asyncCall(param);
            System.out.println(JsonUtils.toJson(task));
            System.out.println("please wait...");

            // 获取结果
            VideoSynthesisResult result = vs.wait(task, apiKey);
            System.out.println(JsonUtils.toJson(result));
        }

        public static void main(String[] args) {
            try {
                text2video();
            } catch (ApiException | NoApiKeyException | InputRequiredException e) {
                System.out.println(e.getMessage());
            }
            System.exit(0);
        }
    }
    ```
  </Tab>

  <Tab title="curl">
    <strong>第 1 步：创建任务，获取 task ID</strong>

    ```bash
    curl --location 'https://maas.qianwenaiapi.com/api/v1/services/aigc/video-generation/video-synthesis' \
        -H 'X-DashScope-Async: enable' \
        -H "Authorization: Bearer $DASHSCOPE_API_KEY" \
        -H 'Content-Type: application/json' \
        -d '{
        "model": "wan2.2-t2v-plus",
        "input": {
            "prompt": "边缘光，低对比度，中近景，日光，左侧重构图，干净的单人镜头，暖色调，柔光，晴天光，侧光，白天，一个年轻的女孩坐在高草丛生的田野中，两条毛发蓬松的小毛驴站在她身后。女孩大约十一二岁，穿着简单的碎花裙子，头发扎成两条麻花辫，脸上带着纯真的笑容。她双腿交叉坐下，双手轻轻抚弄身旁的野花。小毛驴体型健壮，耳朵竖起，好奇地望着镜头方向。阳光洒在田野上，营造出温暖自然的画面感。"
        },
        "parameters": {
            "size": "832*480",
            "watermark": true
        }
    }'
    ```

    <strong>第 2 步：通过 task ID 查询结果</strong>

    将 `task_id` 替换为上一步 API 返回的 `task_id` 值。`task_id` 查询有效期为 24 小时。

    ```bash
    curl -X GET https://maas.qianwenaiapi.com/api/v1/tasks/{task_id} \
    --header "Authorization: Bearer $DASHSCOPE_API_KEY"
    ```
  </Tab>
</Tabs>

## 输入音频

- **文件数量**：1 个。
- **输入方式**：
  - **公网 URL**：支持 HTTP 或 HTTPS 协议。
  - **临时 URL**：支持 OSS 协议，需先[上传文件获取临时 URL](/api-reference/platform-api/file/upload-file)。

## 输出视频

- **文件数量**：1 个。
- **格式**：MP4。各模型的输出规格详见[视频生成模型](/developer-guides/getting-started/video-models#全部模型)。
- **URL 有效期**：24 小时。
- **分辨率设置**：
  - **wan3.0、wan2.7**：通过 `resolution`（分辨率档位）和 `ratio`（宽高比）指定。例如 `resolution=1080P` + `ratio=16:9` 输出 **1920x1080** 视频。
  - **wan2.6 及早期模型**：通过 `size` 参数设置。例如 `size=1280*720` 输出 **16:9** 视频。

## API 参考

- [Wan 3.0 视频生成 API 参考](/api-reference/video-generation/wan30-video/create-task)
- [Wan 2.7 文生视频 API 参考](/api-reference/video-generation/wan27-text-to-video/create-task)
- [Wan 2.6 文生视频 API 参考](/api-reference/video-generation/wan-text-to-video/create-task)

## 常见问题

### 从 wan2.7 升级到 wan3.0，代码需要改哪些地方？

- **模型名称**：将 `model` 从 `wan2.7-t2v-*` 改为 `wan3.0-video`。
- **时长上限提升**：wan3.0 支持最长 30 秒（wan2.7 为 15 秒），`duration` 可设为 2～30 之间的整数。
- **新增参考文件和网页输入**：wan3.0 支持在 `input.media` 中传入 `type: "file"`（docx、ppt、pdf 等）或 `type: "link"`（公开网页链接），模型自动理解内容生成视频。两者不可同时输入。

### 如何设置视频画面比例（例如 16:9）？

**wan3.0、wan2.7**：直接使用 `ratio` 参数（如 `"16:9"`、`"9:16"`、`"1:1"`、`"4:3"`、`"3:4"`），配合 `resolution`（`"480P"`、`"720P"` 或 `"1080P"`）使用。

**wan2.6 及更早版本**：通过 `size` 参数指定视频分辨率（像素），系统自动计算画面比例。例如 `size=1280*720` 输出 **16:9** 视频。

### SDK 报错："url error, please check url!"

请检查以下事项：

- DashScope Python SDK 版本是否不低于 `1.25.16`。
- DashScope Java SDK 版本是否不低于 `2.22.14`。

版本过低会出现 "url error, please check url!" 错误。[升级 SDK](/api-reference/preparation/install-sdk)。

### 调用失败，提示 "Model not exist"？

请排查以下问题：

- 模型名称是否拼写正确？

支持的模型列表请参阅[视频生成模型](/developer-guides/getting-started/video-models)。

### 控制台生成的视频有水印，如何去除？

- 千问AI平台控制台的**视频生成界面**不提供水印开关，无法在控制台关闭水印。
- 通过 API 调用模型时，`watermark` 默认为 `false`，不传或设为 `false` 都不添加水印。本文示例代码传入了 `watermark=true`，如需去除水印请改为 `false`。
