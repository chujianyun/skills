> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen — OpenAI 兼容图像生成

> 通过 OpenAI Images 兼容协议调用千问图像生成与编辑模型进行文生图与图生图/图像编辑

<Note>
  先[获取 API Key](/api-reference/preparation/api-key) 并[配置环境变量](/api-reference/preparation/export-api-key-env)。如果使用 SDK，还需[安装 SDK](/api-reference/preparation/install-sdk)。
</Note>

<Tip>
  图像生成耗时较长，请显式设置足够大的客户端超时时间。多图输出（较大的 `n`）或并发场景建议从 600 秒起配置，避免客户端提前断开连接。
</Tip>

## OpenAPI

````yaml post /compatible-mode/v1/images/generations
openapi: 3.1.0
info:
  title: 千问-图像生成与编辑 OpenAI 兼容 API
  description: 通过 OpenAI Images 兼容协议调用千问-图像生成与编辑模型，支持文生图（T2I）与图生图/图像编辑（I2I）。
  version: 1.0.0
servers:
  - url: https://maas.qianwenaiapi.com
    description: DashScope API 服务器
security:
  - bearer: []
paths:
  /compatible-mode/v1/images/generations:
    post:
      operationId: createQwenImageOpenAICompatible
      summary: OpenAI 兼容图像生成与编辑
      description: |-
        如果您的应用已基于 OpenAI Images 协议或 OpenAI SDK 开发，可通过 OpenAI 兼容模式调用千问-图像生成与编辑模型，无需改造请求结构。文生图（T2I）与图生图/图像编辑（I2I）共用同一个接口：**不传** `image` 为文生图，**传** `image` 为图生图。

        该模式为**同步、非流式**接口，图生图通过 `image` 扩展字段实现，**不使用** OpenAI 官方 `/images/edits` 的 multipart 上传形式。暂不支持：异步调用、流式输出、partial image、`/images/edits`、multipart 与 mask。如需异步调用，请使用 DashScope 异步调用。

        `image`、`negative_prompt`、`seed`、`prompt_extend`、`prompt_extend_mode`、`enable_thinking`、`watermark` 为千问AI平台扩展字段，非 OpenAI 官方参数：直接发送 HTTP 请求时放在请求体顶层；使用 OpenAI SDK 时通过 `extra_body` 传入。
      security:
        - bearer: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required:
                - model
                - prompt
              properties:
                model:
                  type: string
                  enum:
                    - qwen-image-3.0-pro
                    - qwen-image-3.0
                    - qwen-image-2.1-pro
                  description: 模型名称。
                  example: qwen-image-3.0-pro
                response_format:
                  type: string
                  enum:
                    - url
                    - b64_json
                  default: url
                  description: |-
                    输出图像的返回格式。默认值为 `url`，可选值：

                    - `url`：通过 `data[].url` 返回图像临时签名 URL。
                    - `b64_json`：通过 `data[].b64_json` 返回图像的 Base64 编码数据，不返回图像临时签名 URL。

                    `b64_json` 仅支持 `qwen-image-3.0` 和 `qwen-image-3.0-pro` 的同步调用。
                prompt:
                  type: string
                  description: 正向提示词，描述期望生成或编辑的图像内容、风格和构图。支持中英文，推荐不超过 4500 Token，不能为空字符串。
                  example: 画面是一张竖幅户外人像摄影，整体从上到下呈现温暖的午后街景氛围。顶部左侧到上方大面积被深绿色藤蔓和橙色小花覆盖，花叶从建筑檐口自然垂落，受阳光照射的叶片呈黄绿色高光，阴影处则偏深绿，形成浓密而柔和的背景层次。左上至中上区域是一块深蓝色横向招牌，招牌表面较暗、略带磨砂质感，上面以白色哥特体大字写着 Il Messaggero，文字位于画面左侧偏上，部分被前景花叶轻微遮挡，字体高对比、带装饰性尖角和粗细变化。招牌下方是报刊亭或书报摊的玻璃展示窗，黑色金属框架将橱窗分隔成多个矩形区域，内部陈列着许多报纸、杂志和书刊封面，但大多因景深虚化和光线反射而难以辨读，形成浅色纸张与深色边框交错的背景纹理。画面右上方是强烈的逆光区域，阳光从街道尽头照入，背景建筑被虚化成米灰色块面，边缘柔和，呈现明显的浅景深效果。画面中部偏右是一名年轻成年女性的半身至膝上人像，她回头面向镜头微笑，身体略向右转，肩背朝向观者，姿态自然放松。她有长而浓密的黑色波浪卷发，发丝被逆光勾勒出金色轮廓光，发梢在右侧向外散开，显得轻盈蓬松。她肤色白皙，脸型柔和偏鹅蛋形，眉形细致，眼睛明亮，眼妆清透，睫毛明显，面部带有自然高光，唇部为柔和珊瑚红色，笑容露齿，表情亲切明朗。她佩戴小巧耳饰，身穿黑色细肩带露背连衣裙，面料颜色深黑、轮廓简洁，细肩带从肩部向背部延伸，背部线条清晰。画面下部偏左到中部，她双手抱着一束玫瑰花，花束体积较大，主要由橙色、杏色、粉色和浅桃色玫瑰组成，花瓣层层卷曲，边缘被阳光照亮，绿色叶片和长花茎从花束下方垂出，花束与黑色裙装形成鲜明色彩对比。右侧背景是一条被阳光照亮的城市街道，地面呈暖灰与金黄色调，远处建筑、街边设施和一个模糊的红色圆形交通标志位于右下远景，均因焦外虚化而只保留色块和轮廓。整张照片采用暖色胶片感处理，带有细腻颗粒、柔和对比和明显逆光边缘光，人物位于视觉焦点，背景报刊亭、花藤、街道和阳光共同营造出浪漫、明亮、都市漫步式的氛围。
                image:
                  anyOf:
                    - type: string
                    - type: array
                      items:
                        type: string
                  description: |-
                    输入图像的 URL 或 Base64 编码数据。不传为文生图（T2I）；传入为图生图（I2I），qwen-image-3.0 系列支持 1-3 张，qwen-image-2.1-pro 支持 1-10 张。单张可传字符串，多张传字符串数组（数组顺序即图像顺序）。不能传 `null` 或空数组，否则返回 400。格式支持 JPG/JPEG/PNG/BMP/TIFF/WEBP/GIF，宽高建议 384-2048 像素，大小不超过 10MB。

                    支持的输入格式：
                    1. 公网 URL：支持 HTTP 和 HTTPS 协议。
                    2. Base64 编码：格式为 `data:{MIME_type};base64,{base64_data}`。
                n:
                  type: integer
                  minimum: 1
                  maximum: 6
                  default: 1
                  description: 输出图像数量。字符串形式（如 `"1"`）会返回 400，必须传整数。
                size:
                  type: string
                  default: auto
                  description: 输出分辨率，格式 `宽x高`（**字母 x 分隔**）。也可传 `auto` 由模型自动推荐。像素面积 512x512 至 2048x2048，宽高比 1:8 至 8:1。注意与 DashScope 协议的 `*` 分隔符不同，迁移时请修改。
                  example: 1024x1024
                negative_prompt:
                  type: string
                  description: 反向提示词，描述不希望在画面中出现的内容。仅 qwen-image-3.0 系列模型支持，qwen-image-2.1-pro 不支持该参数。
                seed:
                  type: integer
                  minimum: 0
                  maximum: 2147483647
                  description: 随机数种子。未传入时服务随机选择；固定种子可使结果相对稳定。
                prompt_extend:
                  type: boolean
                  default: true
                  description: 是否开启提示词智能改写（建议开启）。开启后按 `prompt_extend_mode` 优化正向提示词。
                prompt_extend_mode:
                  type: string
                  enum:
                    - direct
                    - agent
                  default: direct
                  description: 提示词改写方式。`direct`：直接提示词增强（DPE），T2I/I2I 均支持；`agent`：智能体提示词增强（APE），仅 T2I，I2I 传入返回 400。
                enable_thinking:
                  type: boolean
                  default: true
                  description: 是否开启思考模式。开启时增强推理以提升出图质量，但增加耗时。仅在 `prompt_extend=true` 时生效，I2I Agent 暂不支持。
                watermark:
                  type: boolean
                  default: false
                  description: 是否添加水印。
            examples:
              文生图（T2I）:
                summary: 文生图（T2I）
                value:
                  model: qwen-image-3.0-pro
                  prompt: 画面是一张竖幅户外人像摄影，整体从上到下呈现温暖的午后街景氛围。顶部左侧到上方大面积被深绿色藤蔓和橙色小花覆盖，花叶从建筑檐口自然垂落，受阳光照射的叶片呈黄绿色高光，阴影处则偏深绿，形成浓密而柔和的背景层次。左上至中上区域是一块深蓝色横向招牌，招牌表面较暗、略带磨砂质感，上面以白色哥特体大字写着 Il Messaggero，文字位于画面左侧偏上，部分被前景花叶轻微遮挡，字体高对比、带装饰性尖角和粗细变化。招牌下方是报刊亭或书报摊的玻璃展示窗，黑色金属框架将橱窗分隔成多个矩形区域，内部陈列着许多报纸、杂志和书刊封面，但大多因景深虚化和光线反射而难以辨读，形成浅色纸张与深色边框交错的背景纹理。画面右上方是强烈的逆光区域，阳光从街道尽头照入，背景建筑被虚化成米灰色块面，边缘柔和，呈现明显的浅景深效果。画面中部偏右是一名年轻成年女性的半身至膝上人像，她回头面向镜头微笑，身体略向右转，肩背朝向观者，姿态自然放松。她有长而浓密的黑色波浪卷发，发丝被逆光勾勒出金色轮廓光，发梢在右侧向外散开，显得轻盈蓬松。她肤色白皙，脸型柔和偏鹅蛋形，眉形细致，眼睛明亮，眼妆清透，睫毛明显，面部带有自然高光，唇部为柔和珊瑚红色，笑容露齿，表情亲切明朗。她佩戴小巧耳饰，身穿黑色细肩带露背连衣裙，面料颜色深黑、轮廓简洁，细肩带从肩部向背部延伸，背部线条清晰。画面下部偏左到中部，她双手抱着一束玫瑰花，花束体积较大，主要由橙色、杏色、粉色和浅桃色玫瑰组成，花瓣层层卷曲，边缘被阳光照亮，绿色叶片和长花茎从花束下方垂出，花束与黑色裙装形成鲜明色彩对比。右侧背景是一条被阳光照亮的城市街道，地面呈暖灰与金黄色调，远处建筑、街边设施和一个模糊的红色圆形交通标志位于右下远景，均因焦外虚化而只保留色块和轮廓。整张照片采用暖色胶片感处理，带有细腻颗粒、柔和对比和明显逆光边缘光，人物位于视觉焦点，背景报刊亭、花藤、街道和阳光共同营造出浪漫、明亮、都市漫步式的氛围。
                  size: 1024x1024
                  n: 1
                  prompt_extend: true
              图生图/图像编辑（I2I）:
                summary: 图生图/图像编辑（I2I）
                value:
                  model: qwen-image-3.0-pro
                  prompt: 帮我生成一张充满高级感的都市风格女性写真，画面中人物完美保留输入图片中这位年轻女性的面部特征与一头柔顺的黑色长发。人物脱下原本的米色针织上衣，换上一套彰显高雅气质的都市职场穿搭，身穿一件质感垂顺的香槟色真丝衬衫，外搭一件剪裁利落的深灰色休闲西装外套，下身搭配同色系的高腰阔腿裤，整体造型既干练又富有女人味。场景设定在一家装修现代简约的高端咖啡店内，背景是通透的落地玻璃窗，窗外隐约可见繁华的城市街景，室内摆放着深色实木长桌和舒适的皮质座椅，桌面上放置着一台打开的银色笔记本电脑、一份文件和一杯热气腾腾的美式咖啡。人物呈现出慵懒而放松的办公姿态，身体微微后仰倚靠在椅背上，一只手臂自然搭在扶手上，另一只手轻轻握着咖啡杯置于桌边，头部微侧，眼神清澈从容且带有一丝慵懒地直视镜头，嘴角挂着一抹优雅自信的微笑。人物化着精致得体的正式场合妆容，底妆清透干净，眉眼线条清晰利落，唇部涂抹着显气色的豆沙色口红，展现出成熟知性的魅力。光线采用午后柔和的自然光，从侧面透过落地窗洒入，在人物的面部轮廓和衣物褶皱上留下细腻的光影过渡，背景呈现自然的景深虚化效果，色彩以大地色、灰色和暖白色为主调，营造出宁静、高级且充满故事感的都市办公氛围，构图采用经典的竖幅七分身人像视角，人物位于画面视觉中心略偏右，比例协调，画质清晰细腻。
                  image: https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/yBRq1ZPYEaXdyOdv/img/33a80a19-7ac7-4c64-b0fa-7d685b7046a0.png
                  size: 1024x1024
                  n: 1
                  prompt_extend: true
      responses:
        "200":
          description: 成功响应
          content:
            application/json:
              schema:
                type: object
                properties:
                  created:
                    type: integer
                    description: 响应创建时间的 Unix 时间戳（秒）。
                  data:
                    type: array
                    description: 生成结果列表。`n` 大于 1 时包含多个元素。
                    items:
                      type: object
                      properties:
                        url:
                          type: string
                          description: "`response_format=url` 时返回：生成图像的 URL（PNG 格式）。**链接有效期为 24 小时**，请及时下载并保存。"
                        b64_json:
                          type: string
                          description: "`response_format=b64_json` 时返回：纯 Base64，不带 `data:image/...;base64,` 前缀，可直接解码。"
                  usage:
                    type: object
                    description: 本次调用的资源使用情况，仅调用成功时返回。此处为**图片输入/输出计量信息，不是 Token 用量**。字段随模型系列不同：qwen-image-3.0 系列返回 `output_*` / `input_*` 字段，qwen-image-2.1-pro 返回 `image_count` / `width` / `height`。
                    properties:
                      output_width:
                        type: integer
                        description: 最终输出图片的宽度（像素）。仅 qwen-image-3.0 系列返回。
                      output_height:
                        type: integer
                        description: 最终输出图片的高度（像素）。仅 qwen-image-3.0 系列返回。
                      input_image_count:
                        type: integer
                        description: 输入图片数量。T2I 时为 0，I2I 按实际输入图片数返回。仅 qwen-image-3.0 系列返回。
                      input_image_type:
                        type: string
                        description: 输入图片计量档位。面积≤2,250,000 为 `qima_input_1k`，否则为 `qima_input_2k`。仅 qwen-image-3.0 系列返回。
                      output_image_count:
                        type: integer
                        description: 实际返回的输出图片数量。仅 qwen-image-3.0 系列返回。
                      output_image_type:
                        type: string
                        description: 输出图片计量档位。面积≤2,250,000 为 `qima_output_1k`，否则为 `qima_output_2k`。仅 qwen-image-3.0 系列返回。
                      image_count:
                        type: integer
                        description: 已生成的图像数量。qwen-image-3.0 系列不返回此字段，改用 `output_image_count`。
                      width:
                        type: integer
                        description: 生成图像的宽度（像素）。qwen-image-3.0 系列不返回此字段，改用 `output_width`。
                      height:
                        type: integer
                        description: 生成图像的高度（像素）。qwen-image-3.0 系列不返回此字段，改用 `output_height`。
                  error:
                    type: object
                    description: 错误信息，仅调用失败时返回。OpenAI 兼容模式不在响应体返回 `request_id`，请求唯一标识通过 HTTP 响应头 `x-request-id` 返回。使用 OpenAI Python SDK 时，成功可读 `response._request_id`，失败可从 `APIStatusError.request_id` 读取。
                    properties:
                      message:
                        type: string
                        description: 请求失败的详细信息。
                      type:
                        type: string
                        description: 错误类型，如 `invalid_request_error`。
                      param:
                        type:
                          - string
                          - "null"
                        description: 出错的参数名，无法定位时为 `null`。
                      code:
                        type: string
                        description: 请求失败的错误码。详情请参见[错误码](/api-reference/preparation/error-messages)。
              examples:
                任务执行成功:
                  summary: 任务执行成功
                  value:
                    created: 1788339600
                    data:
                      - url: https://dashscope-result-sz.oss-cn-shenzhen.aliyuncs.com/xxx.png?Expires=xxx
                    usage:
                      output_height: 1024
                      output_width: 1024
                      input_image_count: 0
                      input_image_type: qima_input_1k
                      output_image_count: 1
                      output_image_type: qima_output_1k
                任务执行异常:
                  summary: 任务执行异常
                  value:
                    error:
                      message: Field 'prompt' is required
                      type: invalid_request_error
                      param: null
                      code: InvalidParameter
      x-codeSamples:
        - lang: bash
          label: 文生图（T2I）
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/compatible-mode/v1/images/generations' \
            --header 'Content-Type: application/json' \
            --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
            --data '{
              "model": "qwen-image-3.0-pro",
              "prompt": "画面是一张竖幅户外人像摄影，整体从上到下呈现温暖的午后街景氛围。顶部左侧到上方大面积被深绿色藤蔓和橙色小花覆盖，花叶从建筑檐口自然垂落，受阳光照射的叶片呈黄绿色高光，阴影处则偏深绿，形成浓密而柔和的背景层次。左上至中上区域是一块深蓝色横向招牌，招牌表面较暗、略带磨砂质感，上面以白色哥特体大字写着 Il Messaggero，文字位于画面左侧偏上，部分被前景花叶轻微遮挡，字体高对比、带装饰性尖角和粗细变化。招牌下方是报刊亭或书报摊的玻璃展示窗，黑色金属框架将橱窗分隔成多个矩形区域，内部陈列着许多报纸、杂志和书刊封面，但大多因景深虚化和光线反射而难以辨读，形成浅色纸张与深色边框交错的背景纹理。画面右上方是强烈的逆光区域，阳光从街道尽头照入，背景建筑被虚化成米灰色块面，边缘柔和，呈现明显的浅景深效果。画面中部偏右是一名年轻成年女性的半身至膝上人像，她回头面向镜头微笑，身体略向右转，肩背朝向观者，姿态自然放松。她有长而浓密的黑色波浪卷发，发丝被逆光勾勒出金色轮廓光，发梢在右侧向外散开，显得轻盈蓬松。她肤色白皙，脸型柔和偏鹅蛋形，眉形细致，眼睛明亮，眼妆清透，睫毛明显，面部带有自然高光，唇部为柔和珊瑚红色，笑容露齿，表情亲切明朗。她佩戴小巧耳饰，身穿黑色细肩带露背连衣裙，面料颜色深黑、轮廓简洁，细肩带从肩部向背部延伸，背部线条清晰。画面下部偏左到中部，她双手抱着一束玫瑰花，花束体积较大，主要由橙色、杏色、粉色和浅桃色玫瑰组成，花瓣层层卷曲，边缘被阳光照亮，绿色叶片和长花茎从花束下方垂出，花束与黑色裙装形成鲜明色彩对比。右侧背景是一条被阳光照亮的城市街道，地面呈暖灰与金黄色调，远处建筑、街边设施和一个模糊的红色圆形交通标志位于右下远景，均因焦外虚化而只保留色块和轮廓。整张照片采用暖色胶片感处理，带有细腻颗粒、柔和对比和明显逆光边缘光，人物位于视觉焦点，背景报刊亭、花藤、街道和阳光共同营造出浪漫、明亮、都市漫步式的氛围。",
              "size": "1024x1024",
              "n": 1,
              "prompt_extend": true
            }'
        - lang: bash
          label: 图生图/图像编辑（I2I）
          source: |-
            curl --location 'https://maas.qianwenaiapi.com/compatible-mode/v1/images/generations' \
            --header 'Content-Type: application/json' \
            --header "Authorization: Bearer $DASHSCOPE_API_KEY" \
            --data '{
              "model": "qwen-image-3.0-pro",
              "prompt": "帮我生成一张充满高级感的都市风格女性写真，画面中人物完美保留输入图片中这位年轻女性的面部特征与一头柔顺的黑色长发。人物脱下原本的米色针织上衣，换上一套彰显高雅气质的都市职场穿搭，身穿一件质感垂顺的香槟色真丝衬衫，外搭一件剪裁利落的深灰色休闲西装外套，下身搭配同色系的高腰阔腿裤，整体造型既干练又富有女人味。场景设定在一家装修现代简约的高端咖啡店内，背景是通透的落地玻璃窗，窗外隐约可见繁华的城市街景，室内摆放着深色实木长桌和舒适的皮质座椅，桌面上放置着一台打开的银色笔记本电脑、一份文件和一杯热气腾腾的美式咖啡。人物呈现出慵懒而放松的办公姿态，身体微微后仰倚靠在椅背上，一只手臂自然搭在扶手上，另一只手轻轻握着咖啡杯置于桌边，头部微侧，眼神清澈从容且带有一丝慵懒地直视镜头，嘴角挂着一抹优雅自信的微笑。人物化着精致得体的正式场合妆容，底妆清透干净，眉眼线条清晰利落，唇部涂抹着显气色的豆沙色口红，展现出成熟知性的魅力。光线采用午后柔和的自然光，从侧面透过落地窗洒入，在人物的面部轮廓和衣物褶皱上留下细腻的光影过渡，背景呈现自然的景深虚化效果，色彩以大地色、灰色和暖白色为主调，营造出宁静、高级且充满故事感的都市办公氛围，构图采用经典的竖幅七分身人像视角，人物位于画面视觉中心略偏右，比例协调，画质清晰细腻。",
              "image": "https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/yBRq1ZPYEaXdyOdv/img/33a80a19-7ac7-4c64-b0fa-7d685b7046a0.png",
              "size": "1024x1024",
              "n": 1,
              "prompt_extend": true
            }'
        - lang: python
          label: 文生图（T2I）
          source: |-
            import os
            from openai import OpenAI

            client = OpenAI(
              api_key=os.getenv("DASHSCOPE_API_KEY"),
              base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
              timeout=600.0,
            )

            response = client.images.generate(
              model="qwen-image-3.0-pro",
              prompt="画面是一张竖幅户外人像摄影，整体从上到下呈现温暖的午后街景氛围。顶部左侧到上方大面积被深绿色藤蔓和橙色小花覆盖，花叶从建筑檐口自然垂落，受阳光照射的叶片呈黄绿色高光，阴影处则偏深绿，形成浓密而柔和的背景层次。左上至中上区域是一块深蓝色横向招牌，招牌表面较暗、略带磨砂质感，上面以白色哥特体大字写着 Il Messaggero，文字位于画面左侧偏上，部分被前景花叶轻微遮挡，字体高对比、带装饰性尖角和粗细变化。招牌下方是报刊亭或书报摊的玻璃展示窗，黑色金属框架将橱窗分隔成多个矩形区域，内部陈列着许多报纸、杂志和书刊封面，但大多因景深虚化和光线反射而难以辨读，形成浅色纸张与深色边框交错的背景纹理。画面右上方是强烈的逆光区域，阳光从街道尽头照入，背景建筑被虚化成米灰色块面，边缘柔和，呈现明显的浅景深效果。画面中部偏右是一名年轻成年女性的半身至膝上人像，她回头面向镜头微笑，身体略向右转，肩背朝向观者，姿态自然放松。她有长而浓密的黑色波浪卷发，发丝被逆光勾勒出金色轮廓光，发梢在右侧向外散开，显得轻盈蓬松。她肤色白皙，脸型柔和偏鹅蛋形，眉形细致，眼睛明亮，眼妆清透，睫毛明显，面部带有自然高光，唇部为柔和珊瑚红色，笑容露齿，表情亲切明朗。她佩戴小巧耳饰，身穿黑色细肩带露背连衣裙，面料颜色深黑、轮廓简洁，细肩带从肩部向背部延伸，背部线条清晰。画面下部偏左到中部，她双手抱着一束玫瑰花，花束体积较大，主要由橙色、杏色、粉色和浅桃色玫瑰组成，花瓣层层卷曲，边缘被阳光照亮，绿色叶片和长花茎从花束下方垂出，花束与黑色裙装形成鲜明色彩对比。右侧背景是一条被阳光照亮的城市街道，地面呈暖灰与金黄色调，远处建筑、街边设施和一个模糊的红色圆形交通标志位于右下远景，均因焦外虚化而只保留色块和轮廓。整张照片采用暖色胶片感处理，带有细腻颗粒、柔和对比和明显逆光边缘光，人物位于视觉焦点，背景报刊亭、花藤、街道和阳光共同营造出浪漫、明亮、都市漫步式的氛围。",
              size="1024x1024",
              n=1,
              # 以上均为 OpenAI 官方参数。image、prompt_extend 等扩展字段需通过 extra_body 传入，参见图生图示例
            )

            for item in response.data:
              print(item.url)
            print(f"request_id: {response._request_id}")
        - lang: python
          label: 图生图/图像编辑（I2I）
          source: |-
            import os
            from openai import OpenAI

            client = OpenAI(
              api_key=os.getenv("DASHSCOPE_API_KEY"),
              base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
              timeout=600.0,
            )

            response = client.images.generate(
              model="qwen-image-3.0-pro",
              prompt="帮我生成一张充满高级感的都市风格女性写真，画面中人物完美保留输入图片中这位年轻女性的面部特征与一头柔顺的黑色长发。人物换上一套彰显高雅气质的都市职场穿搭，场景设定在一家装修现代简约的高端咖啡店内。",
              size="1024x1024",
              n=1,
              extra_body={
                # 单张图像也可直接传字符串；也支持 Base64：data:{MIME_type};base64,{base64_data}
                "image": [
                  "https://alidocs.oss-cn-zhangjiakou.aliyuncs.com/res/yBRq1ZPYEaXdyOdv/img/33a80a19-7ac7-4c64-b0fa-7d685b7046a0.png",
                ],
                "prompt_extend": True,
              },
            )

            for item in response.data:
              print(item.url)
            print(f"request_id: {response._request_id}")
        - lang: python
          label: 读取失败请求的 request_id
          source: |-
            import os
            from openai import OpenAI, APIStatusError

            client = OpenAI(
              api_key=os.getenv("DASHSCOPE_API_KEY"),
              base_url="https://maas.qianwenaiapi.com/compatible-mode/v1",
              timeout=600.0,
            )

            try:
              response = client.images.generate(
                model="qwen-image-3.0-pro",
                prompt="画面是一张竖幅户外人像摄影，整体从上到下呈现温暖的午后街景氛围。",
              )
              print(response.data[0].url)
            except APIStatusError as exc:
              print(f"status_code: {exc.status_code}")
              print(f"request_id: {exc.request_id}")
              print(exc)
components:
  securitySchemes:
    bearer:
      type: http
      scheme: bearer
      description: 千问AI平台 API Key。详见[获取 API Key](/api-reference/preparation/api-key)。
````
