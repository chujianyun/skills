> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# OpenCode

> 在 OpenCode 中使用千问AI平台模型

OpenCode 是一款终端 AI 编程工具，可以通过按量计费、Token Plan 个人版或 Token Plan 团队版接入千问AI平台。

<Note>
  使用 qwen4-max 时，单次输出上限默认 32000，需要更长输出可设置 `OPENCODE_EXPERIMENTAL_OUTPUT_TOKEN_MAX`。qwen4-max 的上下文长度为 1M Token；非思考模式最大输出 131,072 Token，思考与最终回答合计最大 262,144 Token；默认 reasoning\_effort=high，thinking\_budget=131072。
</Note>

## 快速开始 <span id="oc-config-h" />

<Steps>
  <Step title="安装 OpenCode">
    安装 [Node.js](https://nodejs.org/en/download/)（v18.0 或更高版本）。在终端中执行以下命令安装 OpenCode：

    ```bash
    npm install -g opencode-ai
    ```

    运行以下命令验证安装。若有版本号输出，则表示安装成功。

    ```bash
    opencode -v
    ```
  </Step>

  <Step title="打开或新建配置文件">
    - macOS / Linux：`~/.config/opencode/opencode.json`
    - Windows：`C:\Users\<用户名>\.config\opencode\opencode.json`
  </Step>

  <Step title="写入配置">
    根据所选方案写入对应配置：

    <Tabs>
      <Tab title="Token Plan 个人版">
        需先购买 Token Plan 个人版套餐且套餐处于有效期内。可在 [Token Plan 个人版页面](https://platform.qianwenai.com/pricing/token-plan) 购买套餐。

        将 `YOUR_API_KEY` 替换为 Token Plan 个人版专属 [API Key](https://platform.qianwenai.com/home/api-keys)。可用模型请参考 Token Plan 个人版[支持的模型](/token-plan/personal/token-plan-personal-overview#tppo-h-models)。

        ```json
        {
          "$schema": "https://opencode.ai/config.json",
          "provider": {
            "qianwen-token-plan-personal": {
              "npm": "@ai-sdk/anthropic",
              "name": "Qianwen AI Platform",
              "options": {
                "baseURL": "https://token-plan.maas.qianwenaiapi.com/apps/anthropic/v1",
                "apiKey": "YOUR_API_KEY"
              },
              "models": {
                "auto": {
                  "name": "Auto",
                  "modalities": {
                    "input": ["text"],
                    "output": ["text"]
                  }
                },
                "qwen4-max": {
                  "name": "Qwen4 Max",
                  "modalities": {
                    "input": [
                      "text",
                      "image"
                    ],
                    "output": [
                      "text"
                    ]
                  },
                  "limit": {
                    "context": 1000000,
                    "output": 262144
                  }
                },
                "qwen3.8-max": {
                  "name": "Qwen3.8 Max",
                  "reasoning": true,
                  "limit": {
                    "context": 983616,
                    "output": 131072
                  },
                  "modalities": {
                    "input": ["text", "image"],
                    "output": ["text"]
                  },
                  "options": {
                    "effort": "xhigh"
                  }
                },
                "qwen3.8-flash": {
                  "name": "Qwen3.8 Flash",
                  "reasoning": true,
                  "limit": {
                    "context": 983616,
                    "output": 131072
                  },
                  "modalities": {
                    "input": ["text", "image"],
                    "output": ["text"]
                  },
                  "options": {
                    "effort": "xhigh"
                  }
                },
                "qwen3.7-max": {
                  "name": "Qwen3.7 Max",
                  "options": {
                    "thinking": {
                      "type": "enabled",
                      "budgetTokens": 8192
                    }
                  }
                },
                "qwen3.7-plus": {
                  "name": "Qwen3.7 Plus",
                  "modalities": {
                    "input": ["text", "image"],
                    "output": ["text"]
                  },
                  "options": {
                    "thinking": {
                      "type": "enabled",
                      "budgetTokens": 8192
                    }
                  }
                },
                "qwen3.6-flash": {
                  "name": "Qwen3.6 Flash",
                  "modalities": {
                    "input": ["text", "image"],
                    "output": ["text"]
                  },
                  "options": {
                    "thinking": {
                      "type": "enabled",
                      "budgetTokens": 8192
                    }
                  }
                },
                "glm-5.3": {
                  "name": "GLM-5.3",
                  "options": {
                    "thinking": {
                      "type": "enabled",
                      "budgetTokens": 8192
                    }
                  }
                },
                "glm-5.2": {
                  "name": "GLM-5.2",
                  "options": {
                    "thinking": {
                      "type": "enabled",
                      "budgetTokens": 8192
                    }
                  }
                },
                "deepseek-v4-pro": {
                  "name": "DeepSeek V4 Pro"
                },
                "deepseek-v4-pro-0813": {
                  "name": "DeepSeek V4 Pro 0813"
                },
                "deepseek-v4-flash-0731": {
                  "name": "DeepSeek V4 Flash 0731"
                },
                "deepseek-v4.1-flash": {
                  "name": "DeepSeek V4.1 Flash"
                },
                "deepseek-v4.1-flash-1017": {
                  "name": "DeepSeek V4.1 Flash 1017"
                }
              }
            }
          }
        }
        ```
      </Tab>

      <Tab title="Token Plan 团队版">
        需先购买 Token Plan 团队版套餐且套餐处于有效期内。可在 [Token Plan 团队版页面](https://platform.qianwenai.com/pricing/token-plan) 购买套餐。

        将 `YOUR_API_KEY` 替换为 Token Plan 团队版专属 [API Key](https://platform.qianwenai.com/home/api-keys)。可用模型请参考 Token Plan 团队版[支持的模型](/token-plan/team/token-plan-team-overview#tpto-h-models)。

        ```json
        {
          "$schema": "https://opencode.ai/config.json",
          "provider": {
            "qianwen-token-plan": {
              "npm": "@ai-sdk/anthropic",
              "name": "Qianwen AI Platform",
              "options": {
                "baseURL": "https://token-plan.maas.qianwenaiapi.com/apps/anthropic/v1",
                "apiKey": "YOUR_API_KEY"
              },
              "models": {
                "auto": {
                  "name": "Auto",
                  "modalities": {
                    "input": ["text"],
                    "output": ["text"]
                  }
                },
                "qwen4-max": {
                  "name": "Qwen4 Max",
                  "modalities": {
                    "input": [
                      "text",
                      "image"
                    ],
                    "output": [
                      "text"
                    ]
                  },
                  "limit": {
                    "context": 1000000,
                    "output": 262144
                  }
                },
                "qwen3.8-max": {
                  "name": "Qwen3.8 Max",
                  "reasoning": true,
                  "limit": {
                    "context": 983616,
                    "output": 131072
                  },
                  "modalities": {
                    "input": ["text", "image"],
                    "output": ["text"]
                  },
                  "options": {
                    "effort": "xhigh"
                  }
                },
                "qwen3.8-flash": {
                  "name": "Qwen3.8 Flash",
                  "reasoning": true,
                  "limit": {
                    "context": 983616,
                    "output": 131072
                  },
                  "modalities": {
                    "input": ["text", "image"],
                    "output": ["text"]
                  },
                  "options": {
                    "effort": "xhigh"
                  }
                },
                "qwen3.7-max": {
                  "name": "Qwen3.7 Max",
                  "options": {
                    "thinking": {
                      "type": "enabled",
                      "budgetTokens": 8192
                    }
                  }
                },
                "qwen3.7-plus": {
                  "name": "Qwen3.7 Plus",
                  "modalities": {
                    "input": ["text", "image"],
                    "output": ["text"]
                  },
                  "options": {
                    "thinking": {
                      "type": "enabled",
                      "budgetTokens": 8192
                    }
                  }
                },
                "qwen3.6-plus": {
                  "name": "Qwen3.6 Plus",
                  "modalities": {
                    "input": ["text", "image"],
                    "output": ["text"]
                  },
                  "options": {
                    "thinking": {
                      "type": "enabled",
                      "budgetTokens": 8192
                    }
                  }
                },
                "qwen3.6-flash": {
                  "name": "Qwen3.6 Flash",
                  "modalities": {
                    "input": ["text", "image"],
                    "output": ["text"]
                  },
                  "options": {
                    "thinking": {
                      "type": "enabled",
                      "budgetTokens": 8192
                    }
                  }
                },
                "deepseek-v4-pro": {
                  "name": "DeepSeek V4 Pro"
                },
                "deepseek-v4-pro-0813": {
                  "name": "DeepSeek V4 Pro 0813"
                },
                "deepseek-v4-flash-0731": {
                  "name": "DeepSeek V4 Flash 0731"
                },
                "deepseek-v4.1-flash": {
                  "name": "DeepSeek V4.1 Flash"
                },
                "deepseek-v4.1-flash-1017": {
                  "name": "DeepSeek V4.1 Flash 1017"
                },
                "kimi-k2.7-code": {
                  "name": "Kimi K2.7 Code",
                  "modalities": {
                    "input": ["text", "image"],
                    "output": ["text"]
                  },
                  "options": {
                    "thinking": {
                      "type": "enabled",
                      "budgetTokens": 8192
                    }
                  }
                },
                "kimi-k2.6": {
                  "name": "Kimi K2.6",
                  "modalities": {
                    "input": ["text", "image"],
                    "output": ["text"]
                  },
                  "options": {
                    "thinking": {
                      "type": "enabled",
                      "budgetTokens": 8192
                    }
                  }
                },
                "kimi-k2.5": {
                  "name": "Kimi K2.5",
                  "modalities": {
                    "input": ["text", "image"],
                    "output": ["text"]
                  },
                  "options": {
                    "thinking": {
                      "type": "enabled",
                      "budgetTokens": 8192
                    }
                  }
                },
                "glm-5.3": {
                  "name": "GLM-5.3",
                  "options": {
                    "thinking": {
                      "type": "enabled",
                      "budgetTokens": 8192
                    }
                  }
                },
                "glm-5.2": {
                  "name": "GLM-5.2",
                  "options": {
                    "thinking": {
                      "type": "enabled",
                      "budgetTokens": 8192
                    }
                  }
                },
                "glm-5.1": {
                  "name": "GLM-5.1",
                  "options": {
                    "thinking": {
                      "type": "enabled",
                      "budgetTokens": 8192
                    }
                  }
                },
                "glm-5": {
                  "name": "GLM-5",
                  "options": {
                    "thinking": {
                      "type": "enabled",
                      "budgetTokens": 8192
                    }
                  }
                },
                "MiniMax-M2.5": {
                  "name": "MiniMax M2.5"
                }
              }
            }
          }
        }
        ```
      </Tab>

      <Tab title="按量计费">
        将 `YOUR_API_KEY` 替换为千问AI平台 [API Key](/developer-guides/administration/api-keys)。可用模型请参考 [Anthropic 兼容 API](/api-reference/chat/anthropic)。

        ```json
        {
          "$schema": "https://opencode.ai/config.json",
          "provider": {
            "qianwen": {
              "npm": "@ai-sdk/anthropic",
              "name": "Qianwen AI Platform",
              "options": {
                "baseURL": "https://maas.qianwenaiapi.com/apps/anthropic/v1",
                "apiKey": "YOUR_API_KEY"
              },
              "models": {
                "qwen3.8-max": {
                  "name": "Qwen3.8 Max",
                  "reasoning": true,
                  "limit": {
                    "context": 983616,
                    "output": 131072
                  },
                  "modalities": {
                    "input": ["text", "image"],
                    "output": ["text"]
                  },
                  "options": {
                    "effort": "xhigh"
                  }
                },
                "qwen3.7-plus": {
                  "name": "Qwen3.7 Plus",
                  "modalities": {
                    "input": ["text", "image"],
                    "output": ["text"]
                  },
                  "options": {
                    "thinking": {
                      "type": "enabled",
                      "budgetTokens": 8192
                    }
                  }
                },
                "qwen3.8-flash": {
                  "name": "Qwen3.8 Flash",
                  "reasoning": true,
                  "limit": {
                    "context": 983616,
                    "output": 131072
                  },
                  "modalities": {
                    "input": ["text", "image"],
                    "output": ["text"]
                  },
                  "options": {
                    "effort": "xhigh"
                  }
                },
                "deepseek-v4-pro-0813": {
                  "name": "DeepSeek V4 Pro 0813"
                },
                "deepseek-v4.1-flash": {
                  "name": "DeepSeek V4.1 Flash"
                }
              }
            }
          }
        }
        ```

        如需添加[其他模型](/api-reference/chat/anthropic)，在 `models` 中以相同格式追加即可。
      </Tab>
    </Tabs>
  </Step>

  <Step title="验证">
    <span id="oc-verify-h" />

    保存配置后，重启 OpenCode，输入 `/models`，搜索 `Qianwen AI Platform`，选择需要使用的模型即可开始对话。

    也可以运行以下命令验证配置是否生效：

    ```bash
    opencode run "你好"
    ```
  </Step>
</Steps>

## 错误码 <span id="oc-faq-error-h3" />

配置过程中遇到报错，请参考对应计费方案的常见问题文档：

- Token Plan：[Token Plan 常见问题](/token-plan/token-plan-faq)
- 按量计费：[错误码排查](/api-reference/preparation/error-messages)

## 常见问题 <span id="oc-faq-h" />

<AccordionGroup>
  <Accordion title="模型列表中没有需要的模型">
    先升级 OpenCode 到最新版本，再运行 `/models` 查看。仍没有时，可在 `opencode.json` 中自定义 provider 并添加模型。
  </Accordion>

  <Accordion title="调用时返回 401 Unauthorized">
    API Key 与所选方案不匹配，或使用了其他计费方案的 Key。确认配置中的 `apiKey` 与所选计费方案对应，并重新保存配置。
  </Accordion>
</AccordionGroup>
