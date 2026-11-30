> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 权限与使用规范

> Token Plan 的购买与订阅权限、使用范围、API Key 规范和数据使用政策。

## 购买与订阅 <span id="tppu-h-purchase" />

- 千问AI平台账号可直接购买 Token Plan。
- 同一实名认证主体限购一份个人版和一份团队版，可同时购买；团队版可购买多个席位，最多 1,000 个席位。

## 套餐使用范围 <span id="tppu-h-scope" />

Token Plan <strong>仅限在编程工具和智能体工具</strong>（如 Claude Code、Cursor、Qwen Code、Qoder、OpenClaw 等）中<strong>交互式使用</strong>，<strong>不可用于自动化脚本、自定义应用程序后端或任何非交互式批量调用场景</strong>。

模型通过工具的扩展机制（Skill、Slash Command 或 Agent）接入，工具内交互式发起的调用属于正常使用。<strong>将 Token Plan 套餐 API Key 用于允许范围之外的调用可能被视为违规或滥用，可能会导致订阅被暂停或 API Key 被封禁。</strong>

## API Key 使用规范 <span id="tppu-h-key" />

- **Token Plan 套餐 API Key**：以 `sk-sp-` 开头，仅用于 Token Plan 模型调用，只在生成时完整显示一次。
- **个人版设备**：同一个 API Key 可配置到本人的多台设备（如家庭电脑和公司电脑），但仅限本人使用。
- **不可共享**：API Key 仅限订阅人本人使用，不可共享或公开泄露。将 API Key 共享给他人使用可能被判定为违规并导致封禁。

## 数据使用政策 <span id="tppu-h-data" />

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "20%" }} />

    <col style={{ width: "80%" }} />
  </colgroup>

  <thead>
    <tr>
      <th>版本</th>
      <th>数据使用规则</th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td>个人版</td>
      <td>使用期间，模型输入以及模型生成的内容将用于服务改进与模型优化。停止使用个人版服务可终止后续数据授权，但不涵盖已授权使用的数据。详细条款见千问AI平台产品服务协议特别约定第 2.2 条。</td>
    </tr>

    <tr>
      <td>团队版</td>
      <td>不会使用对话数据训练模型。</td>
    </tr>
  </tbody>
</table>

## 常见问题 <span id="tppu-h-faq" />

<AccordionGroup>
  <Accordion title="个人版和团队版可以同时购买吗">
    可以。同一千问AI平台账号可同时持有个人版和团队版，各自独立计费，额度不共享。
  </Accordion>

  <Accordion title="团队版最多可以购买多少个席位">
    团队版最多可购买 1,000 个席位。
  </Accordion>

  <Accordion title="API Key 可以共享给他人使用吗">
    不可以。API Key 仅限订阅人本人使用，共享可能导致订阅暂停或 API Key 被封禁。
  </Accordion>
</AccordionGroup>
