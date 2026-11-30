> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Qwen-Audio 与 CosyVoice 音色复刻 Python SDK 参考

> 使用 DashScope Python SDK 创建和管理 Qwen-Audio 与 CosyVoice 复刻音色。

<meta property="og:title" content="Qwen-Audio 与 CosyVoice 音色复刻 Python SDK 参考" />

**用户指南：**[声音复刻](/developer-guides/speech/voice-cloning)。

## 接口地址

SDK 的接口地址在创建 Client 时通过 `base_url` 指定：

`https://maas.qianwenaiapi.com/api/v1`

<Note>
  - 接口地址为 Client 级设置，影响该 Client 的所有 DashScope SDK API 调用。
  - 使用前需安装 DashScope Python SDK 2.0.1 及以上版本。
</Note>

## 核心资源（`client.audio.voices`）

**功能**：管理 Qwen-Audio-TTS、Qwen-Audio-Realtime 和 CosyVoice 复刻音色的生命周期（创建、查询、更新、删除）。

### Client 构造（鉴权）

```python
import os
import dashscope

client = dashscope.Client(
  # 若没有将API Key配置到环境变量中，请将下行替换为自己的API Key：api_key="sk-xxx"
  api_key=os.getenv("DASHSCOPE_API_KEY"),
  base_url="https://maas.qianwenaiapi.com/api/v1",
)
```

### create() - 创建音色

**方法签名**：

```python
def create(self, *, target_model: str, prefix: str, url: str,
           language_hints: List[str] = None,
           max_prompt_audio_length: float = None,
           extra_input: Dict = None,
           parameters: Dict = None, ...) -> Voice
```

**参数说明**：

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "22%" }} />

    <col style={{ width: "12%" }} />

    <col style={{ width: "8%" }} />

    <col style={{ width: "58%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}><strong>参数</strong></th>
      <th style={{ verticalAlign: "top" }}><strong>类型</strong></th>
      <th style={{ verticalAlign: "top" }}><strong>必填</strong></th>
      <th style={{ verticalAlign: "top" }}><strong>说明</strong></th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>target\_model</td>
      <td style={{ verticalAlign: "top" }}>str</td>
      <td style={{ verticalAlign: "top" }}>是</td>
      <td style={{ verticalAlign: "top" }}>驱动音色的目标模型。必须与后续使用该音色的模型一致，否则调用失败。</td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>prefix</td>
      <td style={{ verticalAlign: "top" }}>str</td>
      <td style={{ verticalAlign: "top" }}>是</td>
      <td style={{ verticalAlign: "top" }}>音色名称前缀，仅允许数字和英文字母，不超过10个字符。生成的音色名格式：`{target_model}-{prefix}-{唯一标识}`。</td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>url</td>
      <td style={{ verticalAlign: "top" }}>str</td>
      <td style={{ verticalAlign: "top" }}>是</td>
      <td style={{ verticalAlign: "top" }}>用于复刻音色的参考音频，支持公网可访问的 URL 或 Base64 Data URI，例如 `data:audio/wav;base64,...`。</td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>language\_hints</td>
      <td style={{ verticalAlign: "top" }}>List\[str]</td>
      <td style={{ verticalAlign: "top" }}>否</td>

      <td style={{ verticalAlign: "top" }}>
        辅助模型识别样本音频的语种，从而更准确地提取音色特征，提升复刻效果。若设置的语种与实际音频语种不符（例如为中文音频设置 `en`），系统将忽略该设置并自动检测语种。

        此参数为数组，长度必须为 1。

        <Note>
          适用于 qwen-audio-3.1-tts-plus、qwen-audio-3.1-tts-flash、qwen-audio-3.0-tts-plus、qwen-audio-3.0-tts-flash、qwen-audio-3.1-realtime-plus、qwen-audio-3.1-realtime-flash、qwen-audio-3.0-realtime-plus、qwen-audio-3.0-realtime-flash、cosyvoice-v3.5-plus、cosyvoice-v3.5-flash、cosyvoice-v3-plus、cosyvoice-v3-flash。
        </Note>

        <Accordion title="点击查看各模型支持的语言">
          - qwen-audio-3.1-tts-plus、qwen-audio-3.1-tts-flash、qwen-audio-3.0-tts-plus、qwen-audio-3.0-tts-flash、qwen-audio-3.1-realtime-plus、qwen-audio-3.1-realtime-flash、qwen-audio-3.0-realtime-plus、qwen-audio-3.0-realtime-flash：
            - zh：中文
            - en：英语
            - fr：法语
            - de：德语
            - ja：日语
            - ko：韩语
            - ru：俄语
            - pt：葡萄牙语
            - th：泰语
            - id：印尼语
            - vi：越南语
            - it：意大利语
            - es：西班牙语
            - ms：马来西亚语
            - fil：菲律宾语
            - ar：阿拉伯语
          - cosyvoice-v3-plus：
            - zh：中文
            - en：英文
            - fr：法语
            - de：德语
            - ja：日语
            - ko：韩语
            - ru：俄语
          - cosyvoice-v3.5-plus、cosyvoice-v3.5-flash、cosyvoice-v3-flash：
            - zh：中文
            - en：英文
            - fr：法语
            - de：德语
            - ja：日语
            - ko：韩语
            - ru：俄语
            - pt：葡萄牙语
            - th：泰语
            - id：印尼语
            - vi：越南语
        </Accordion>

        默认值：\["zh"]。
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>max\_prompt\_audio\_length</td>
      <td style={{ verticalAlign: "top" }}>float</td>
      <td style={{ verticalAlign: "top" }}>否</td>

      <td style={{ verticalAlign: "top" }}>
        音频预处理后用于声音复刻的参考音频最大时长（秒）。取值范围：\[3.0, 30.0]。

        默认值：10.0。

        <Note>
          适用于 qwen-audio-3.1-tts-plus、qwen-audio-3.1-tts-flash、qwen-audio-3.0-tts-plus、qwen-audio-3.0-tts-flash、qwen-audio-3.1-realtime-plus、qwen-audio-3.1-realtime-flash、qwen-audio-3.0-realtime-plus、qwen-audio-3.0-realtime-flash、cosyvoice-v3.5-plus、cosyvoice-v3.5-flash、cosyvoice-v3-flash。
        </Note>
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>enable\_preprocess</td>
      <td style={{ verticalAlign: "top" }}>bool</td>
      <td style={{ verticalAlign: "top" }}>否</td>

      <td style={{ verticalAlign: "top" }}>
        是否开启音频预处理（降噪、音频增强、音量规整）。有背景噪音时建议开启；安静环境建议关闭以最大程度还原音色。

        默认值：false。

        <Note>
          适用于 qwen-audio-3.1-tts-plus、qwen-audio-3.1-tts-flash、qwen-audio-3.0-tts-plus、qwen-audio-3.0-tts-flash、qwen-audio-3.1-realtime-plus、qwen-audio-3.1-realtime-flash、qwen-audio-3.0-realtime-plus、qwen-audio-3.0-realtime-flash、cosyvoice-v3.5-plus、cosyvoice-v3.5-flash、cosyvoice-v3-flash。
        </Note>
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>enable\_volume\_normalization</td>
      <td style={{ verticalAlign: "top" }}>bool</td>
      <td style={{ verticalAlign: "top" }}>否</td>

      <td style={{ verticalAlign: "top" }}>
        是否对用于声音复刻的样本音频进行音量归一化。通过 `extra_input` 字典传入。默认值为`False`。设置为`True`后，使用所创建音色合成的音频，其音量可能与关闭该参数时创建的音色不同。
      </td>
    </tr>
  </tbody>
</table>

**返回值**：`Voice` 对象，其 `voice_id` 为音色ID，`request_id` 为请求ID。

### list() - 查询音色列表

**方法签名**：

```python
def list(self, *, prefix: str = None, page_index: int = 0, page_size: int = 10, ...) -> VoiceList
```

**参数说明**：

| **参数**      | **类型** | **必填** | **说明**     |
| ----------- | ------ | ------ | ---------- |
| prefix      | str    | 否      | 按音色名称前缀筛选。 |
| page\_index | int    | 否      | 页码索引，默认0。  |
| page\_size  | int    | 否      | 每页条数，默认10。 |

**返回值**：`VoiceList` 对象，其 `voices` 为音色列表，`request_id` 为请求ID。列表项为字典，通过 `voice.get("target_model")` 获取目标模型 ID。

### get() - 查询音色详情

**方法签名**：

```python
def get(self, voice_id: str, ...) -> Voice
```

**参数说明**：

| **参数**    | **类型** | **必填** | **说明**    |
| --------- | ------ | ------ | --------- |
| voice\_id | str    | 是      | 要查询的音色ID。 |

**返回值**：`Voice` 对象，音色详情。通过 `voice.target_model` 获取目标模型 ID。

### update() - 更新音色

**方法签名**：

```python
def update(self, voice_id: str, *, url: str, ...) -> JobStatus
```

**参数说明**：

| **参数**    | **类型** | **必填** | **说明**                                                                |
| --------- | ------ | ------ | --------------------------------------------------------------------- |
| voice\_id | str    | 是      | 要更新的音色ID。                                                             |
| url       | str    | 是      | 新的参考音频，支持公网可访问的 URL 或 Base64 Data URI，例如 `data:audio/wav;base64,...`。 |

### delete() - 删除音色

**方法签名**：

```python
def delete(self, voice_id: str, ...) -> JobStatus
```

**参数说明**：

| **参数**    | **类型** | **必填** | **说明**    |
| --------- | ------ | ------ | --------- |
| voice\_id | str    | 是      | 要删除的音色ID。 |

## 示例代码

### 创建音色

```python
import os
import dashscope

client = dashscope.Client(
  # 若没有将API Key配置到环境变量中，请将下行替换为自己的API Key：api_key="sk-xxx"
  api_key=os.getenv("DASHSCOPE_API_KEY"),
  base_url="https://maas.qianwenaiapi.com/api/v1",
)

TARGET_MODEL = 'qwen-audio-3.1-tts-plus'
voice_prefix = 'myvoice'
url = 'https://your-audio-file-url'

# 避免频繁调用。每次调用都会创建新音色，达到配额上限后将无法创建。
voice = client.audio.voices.create(
    target_model=TARGET_MODEL,
    prefix=voice_prefix,
    url=url,
    max_prompt_audio_length=10,
    # extra_input={'enable_preprocess': False, 'enable_volume_normalization': True}
)

print(f"Request ID: {voice.request_id}")
print(f"Voice ID: {voice.voice_id}")
```

使用本地 WAV 音频时，将上述 `url` 赋值替换为以下代码，再调用 `create`。更新音色时，也通过 `update` 的 `url` 参数传入 Data URI。将 `sample.wav` 替换为本地音频路径。

```python
import base64
from pathlib import Path

url = "data:audio/wav;base64," + base64.b64encode(
  Path("sample.wav").read_bytes()
).decode("ascii")
```

### 查询音色列表

```python
import os
import dashscope

client = dashscope.Client(
  # 若没有将API Key配置到环境变量中，请将下行替换为自己的API Key：api_key="sk-xxx"
  api_key=os.getenv("DASHSCOPE_API_KEY"),
  base_url="https://maas.qianwenaiapi.com/api/v1",
)

# 按前缀筛选，或设为None查询所有
voices = client.audio.voices.list(prefix='myvoice', page_index=0, page_size=10)

print(f"Request ID: {voices.request_id}")
print(f"Found voices: {voices.voices}")
for voice in voices.voices:
    print(f"Target model: {voice.get('target_model')}")
```

### 查询特定音色

```python
import os
import dashscope

client = dashscope.Client(
  # 若没有将API Key配置到环境变量中，请将下行替换为自己的API Key：api_key="sk-xxx"
  api_key=os.getenv("DASHSCOPE_API_KEY"),
  base_url="https://maas.qianwenaiapi.com/api/v1",
)

voice_id = 'qwen-audio-3.0-tts-flash-myvoice-xxxxxxxx'

voice_details = client.audio.voices.get(voice_id=voice_id)

print(f"Request ID: {voice_details.request_id}")
print(f"Voice Details: {voice_details}")
print(f"Target model: {voice_details.target_model}")
```

### 更新音色

```python
import os
import dashscope

client = dashscope.Client(
  # 若没有将API Key配置到环境变量中，请将下行替换为自己的API Key：api_key="sk-xxx"
  api_key=os.getenv("DASHSCOPE_API_KEY"),
  base_url="https://maas.qianwenaiapi.com/api/v1",
)

result = client.audio.voices.update(
    voice_id='qwen-audio-3.0-tts-flash-myvoice-xxxxxxxx',
    url='https://your-new-audio-file-url'
)
print(f"Update submitted. Request ID: {result.request_id}")
```

### 删除音色

```python
import os
import dashscope

client = dashscope.Client(
  # 若没有将API Key配置到环境变量中，请将下行替换为自己的API Key：api_key="sk-xxx"
  api_key=os.getenv("DASHSCOPE_API_KEY"),
  base_url="https://maas.qianwenaiapi.com/api/v1",
)

result = client.audio.voices.delete(voice_id='qwen-audio-3.0-tts-flash-myvoice-xxxxxxxx')
print(f"Deletion submitted. Request ID: {result.request_id}")
```
