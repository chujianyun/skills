> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qoder

> 在 Qoder 中使用千问AI平台模型

Qoder 是面向软件开发的 Agentic 编码平台，支持桌面端、桌面 IDE、CLI 和 JetBrains 插件，可以通过 Token Plan 个人版、Token Plan 团队版或按量付费接入千问AI平台。

## 快速接入

选择你使用的客户端，完成配置。

<Tabs>
  <Tab title="桌面端">
    <Steps>
      <Step title="安装并登录 Qoder">
        前往 [Qoder 官网](https://qoder.com/)下载并安装 Qoder 桌面端，初次启动后完成初始配置并登录 Qoder 账号。
      </Step>

      <Step title="打开模型设置">
        打开**设置** → **模型**，点击**添加模型**。
      </Step>

      <Step title="选择供应商">
        供应商选择 **千问AI平台 - 中国**。
      </Step>

      <Step title="填写模型信息">
        选择类型和模型，按计费方案获取对应的 **API Key** 并填写：

        <Tabs>
          <Tab title="Token Plan">
            - Token Plan 个人版：[创建或查看 API Key](https://platform.qianwenai.com/home/api-keys)
            - Token Plan 团队版：[分配坐席并获取 API Key](https://platform.qianwenai.com/home/api-keys)
          </Tab>

          <Tab title="按量计费">
            [千问AI平台 API Key](https://platform.qianwenai.com/home/api-keys)
          </Tab>
        </Tabs>
      </Step>

      <Step title="校验并保存">
        点击**校验并添加模型**。显示"模型已保存"后，点击**完成**。
      </Step>

      <Step title="选择模型">
        返回对话，在模型选择器的**自定义**分组中选择已添加的模型。
      </Step>
    </Steps>
  </Tab>

  <Tab title="IDE">
    <span id="qd-ide-h" />

    <Steps>
      <Step title="安装并登录 Qoder">
        前往 [Qoder 官网](https://qoder.com/)下载并安装 Qoder IDE，初次启动后完成初始配置并登录 Qoder 账号。
      </Step>

      <Step title="打开模型设置">
        点击右上角的**用户设置**，进入 **Qoder IDE 设置 → 模型**。
      </Step>

      <Step title="选择提供商">
        点击**添加**，提供商选择 **千问AI平台 - 中国**。
      </Step>

      <Step title="填写并保存模型">
        选择类型和模型，按计费方案获取对应的 **API 密钥** 并填写：

        <Tabs>
          <Tab title="Token Plan">
            - Token Plan 个人版：[创建或查看 API Key](https://platform.qianwenai.com/home/api-keys)
            - Token Plan 团队版：[分配坐席并获取 API Key](https://platform.qianwenai.com/home/api-keys)
          </Tab>

          <Tab title="按量计费">
            [千问AI平台 API Key](https://platform.qianwenai.com/home/api-keys)
          </Tab>
        </Tabs>

        点击**添加**。
      </Step>

      <Step title="选择模型">
        校验通过后，在对话模型选择器的**自定义**分组中选择该模型。
      </Step>
    </Steps>
  </Tab>

  <Tab title="CLI">
    <span id="qd-cli-h" />

    <Steps>
      <Step title="安装并登录 Qoder CLI">
        在终端执行以下命令安装，输出版本号即安装成功：

        ```bash
        curl -fsSL https://qoder.com/install | bash
        qodercli --version
        ```

        执行 `qodercli` 进入交互界面，输入 `/login` 完成登录。非交互式环境可设置环境变量 `QODER_PERSONAL_ACCESS_TOKEN`，Token 可在[服务集成页面](https://qoder.com/account/integrations)获取。
      </Step>

      <Step title="打开自定义模型列表">
        输入 `/model`，按 Tab 键切换到 **Custom**。
      </Step>

      <Step title="选择提供商">
        选择 **Add custom model...**，在 **Platform presets** 下选择 **千问AI平台 - 中国**。
      </Step>

      <Step title="选择模型">
        在对应的 **Token Plan** 或 **按量付费** 分组下选择模型。
      </Step>

      <Step title="填写模型参数和 API Key">
        确认 **Context Window** 和 **Thinking Effort** 设置，按计费方案获取对应的 **API Key** 并填写：

        <Tabs>
          <Tab title="Token Plan">
            - Token Plan 个人版：[创建或查看 API Key](https://platform.qianwenai.com/home/api-keys)
            - Token Plan 团队版：[分配坐席并获取 API Key](https://platform.qianwenai.com/home/api-keys)
          </Tab>

          <Tab title="按量计费">
            [千问AI平台 API Key](https://platform.qianwenai.com/home/api-keys)
          </Tab>
        </Tabs>
      </Step>

      <Step title="使用模型">
        校验成功后，在模型列表中选择该模型。无需重启 CLI。
      </Step>
    </Steps>
  </Tab>

  <Tab title="JetBrains 插件">
    <span id="qd-jb-h" />

    <Steps>
      <Step title="安装插件并登录">
        在 JetBrains IDE 扩展市场中搜索 `Qoder` 并安装。点击右侧导航栏中的 Qoder，在对话面板中完成登录。
      </Step>

      <Step title="打开模型设置">
        点击插件面板右上角的账号头像，选择**插件设置**，进入**个人设置 → 模型设置**。
      </Step>

      <Step title="选择提供商">
        点击**添加模型**，提供商选择 **千问AI平台 - 中国**。
      </Step>

      <Step title="填写并保存模型">
        选择类型和模型，按计费方案获取对应的 **API 密钥** 并填写：

        <Tabs>
          <Tab title="Token Plan">
            - Token Plan 个人版：[创建或查看 API Key](https://platform.qianwenai.com/home/api-keys)
            - Token Plan 团队版：[分配坐席并获取 API Key](https://platform.qianwenai.com/home/api-keys)
          </Tab>

          <Tab title="按量计费">
            [千问AI平台 API Key](https://platform.qianwenai.com/home/api-keys)
          </Tab>
        </Tabs>

        点击**确定**。
      </Step>

      <Step title="选择模型">
        校验通过后，返回会话，在输入框下方的模型选择器中选择已添加的模型。
      </Step>
    </Steps>
  </Tab>
</Tabs>

## 常见问题 <span id="qd-faq-h" />

<AccordionGroup>
  <Accordion title="错误码">
    <span id="faq_error_h3" />

    配置过程中遇到报错，参考对应计费方案的常见问题文档：

    - Token Plan：[Token Plan 常见问题](/token-plan/token-plan-faq)
    - 按量计费：[错误码排查](/api-reference/preparation/error-messages)
  </Accordion>

  <Accordion title="为什么在 Qoder 设置中找不到模型选项？">
    可能有以下原因：

    - **未完成登录**：需要先完成登录，才能进行对话和配置模型。
    - **当前版本不支持**：建议更新至最新版本。
  </Accordion>
</AccordionGroup>
