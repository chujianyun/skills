> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 接入 WorkBuddy

> WorkBuddy 是一款桌面 AI Agent 工作台，可以通过按量计费、Token Plan 个人版或 Token Plan 团队版接入千问AI平台。

前往 [WorkBuddy 官网](https://www.workbuddy.cn/)，点击**立即下载**，根据操作系统下载安装包并完成安装。启动后按照页面提示登录 WorkBuddy 账号，再按以下步骤配置。

## 快速开始 <span id="wb_config_h" /> <span id="wb_install_h" />

<Steps>
  <Step title="获取 API Key">
    根据计费方案获取对应的 API Key：

    - Token Plan 个人版：[创建或查看 API Key](https://platform.qianwenai.com/home/api-keys)
    - Token Plan 团队版：[分配坐席并获取 API Key](https://platform.qianwenai.com/home/api-keys)
    - 按量计费：[千问AI平台 API Key](https://platform.qianwenai.com/home/api-keys)
  </Step>

  <Step title="配置模型">
    <span id="wb_config_model_h" />

    在对话界面底部点击模型选择器，在列表底部点击**配置自定义模型**；也可以从左下角头像进入**设置**，在左侧导航的功能分组中选择**模型**。点击**添加模型**，供应商选择**自定义**，按所选方案填写：

    <Tabs>
      <Tab title="Token Plan">
        <span id="tpp_config_h" />

        <span id="tp_config_h" />

| 配置项     | 值                                                                                                                                                |
| ------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| 接口地址    | `https://token-plan.maas.qianwenaiapi.com/compatible-mode/v1`                                                                                    |
| API Key | 上一步获取的 API Key                                                                                                                                   |
| 模型名称    | 填写[个人版](/token-plan/personal/token-plan-personal-overview#tppo-h-models)或[团队版](/token-plan/team/token-plan-team-overview#tpto-h-models)支持的文本生成模型 |
      </Tab>

      <Tab title="按量计费">
        <span id="payg_config_h" />

        按实际调用量后付费。

| 配置项     | 值                                                                                                    |
| ------- | ---------------------------------------------------------------------------------------------------- |
| 接口地址    | `https://maas.qianwenaiapi.com/compatible-mode/v1`                                                   |
| API Key | 上一步获取的 API Key                                                                                       |
| 模型名称    | `qwen3.8-max` 或 `qwen3.8-flash`（[支持的模型](/api-reference/toolkitframework/openai-compatible/overview)） |
      </Tab>
    </Tabs>

    <Note>
      1. 接口地址填写 Base URL 即可，结尾无需包含 `/chat/completions`。
      2. 自定义模型仅支持 OpenAI 兼容的 Chat Completions 协议，不支持 Responses API 与 Anthropic 协议。
    </Note>

    填写后点击**保存**；可点击**测试连接**确认接口连通。
  </Step>

  <Step title="验证">
    <span id="wb_verify_h" />

    在对话界面底部的模型选择器中选择已添加的模型，输入任意问题。模型正常返回响应即表示配置成功。
  </Step>
</Steps>

## 错误码 <span id="faq_error_h3" />

配置过程中遇到报错，参考对应计费方案的常见问题文档：

- Token Plan：[Token Plan 常见问题](/token-plan/token-plan-faq)
- 按量计费：[错误码](/api-reference/preparation/error-messages)

## 常见问题 <span id="wb_faq_h" />

<AccordionGroup>
  <Accordion title="调用时返回 401 或鉴权失败">
    检查 API Key 是否与 Base URL 匹配，确认使用的是所选计费方案对应的 API Key。 <span id="wb_faq_401_h" />
  </Accordion>

  <Accordion title="调用时报错模型不存在">
    模型名称会作为请求中的 `model` 参数发送，须与千问AI平台模型名完全一致（区分大小写，不带额外前后缀）。在自定义模型设置中核对模型名称后重试。 <span id="wb_faq_model_h" />
  </Accordion>
</AccordionGroup>
