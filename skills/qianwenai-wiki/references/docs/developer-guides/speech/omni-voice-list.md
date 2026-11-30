> ## Documentation Index
> Fetch the complete documentation index at: https://platform.qianwenai.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 音色列表

> Qwen-Omni 和 Qwen-LiveTranslate 模型支持的音色、试听、voice 参数值及语言范围。

## Omni 音色

### 模型与默认音色

- <a id="qwen38-voices" />**Qwen3.8-Omni 系列**：`qwen3.8-omni-flash-realtime`；默认音色：`Tina`。

- <a id="afe9cac84a4q0" />**Qwen3.5-Omni 系列**：Qwen3.5-Omni、Qwen3.5-Omni-Realtime 系列（`qwen3.5-omni-plus`、`qwen3.5-omni-flash`、`qwen3.5-omni-plus-realtime`、`qwen3.5-omni-flash-realtime`）；默认音色：`Tina`。

- <a id="773cc75ab7j98" />**Qwen3-Omni 系列**：`qwen3-omni-flash`、`qwen3-omni-flash-realtime-2025-09-15`；默认音色：`Cherry`。

Qwen3.8-Omni-Flash-Realtime 支持 36 种语种和方言的语音生成，与 Qwen3.5-Omni-Realtime 一致；模型整体范围见[语音生成语言](/developer-guides/speech/multimodal-speech#支持的语言)。各音色的具体范围见下表。

通过 `session.audio.output.voice` 设置 Qwen3.8-Omni-Flash-Realtime 音色，详见[音色配置](/api-reference/real-time-multimodal/client-events#session-audio-voice)；自定义音色参见[声音复刻](/developer-guides/speech/omni-voice-cloning)。

系统音色与声音复刻支持的方言范围不同。复刻前请查看[声音复刻的音频要求](/developer-guides/speech/omni-voice-cloning#音频要求)。

### 共用语言范围

以下清单只列外语；各音色的中文口音或方言在表格中单独注明。

<a id="omni-foreign-28-1" />**28 种外语**：英语、法语、德语、俄语、意大利语、西班牙语、葡萄牙语、日语、韩语、泰语、印度尼西亚语、阿拉伯语、越南语、土耳其语、芬兰语、波兰语、印地语、荷兰语、捷克语、乌尔都语、他加禄语、瑞典语、丹麦语、希伯来语、冰岛语、马来语、挪威语、波斯语。

<a id="omni-foreign-9-2" />**9 种外语**：英语、法语、德语、俄语、意大利语、西班牙语、葡萄牙语、日语、韩语。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "17%" }} />

    <col style={{ width: "43%" }} />

    <col style={{ width: "19%" }} />

    <col style={{ width: "21%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>音色及 <code>voice</code> 值</th>
      <th style={{ verticalAlign: "top" }}>描述与试听</th>
      <th style={{ verticalAlign: "top" }}>适用模型</th>
      <th style={{ verticalAlign: "top" }}>支持语言</th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        甜甜

        `Tina`
      </td>

      <td style={{ verticalAlign: "top" }}>
        我的声音像温热的奶茶，甜甜的、暖暖的，但解决问题可一点都不含糊哦！

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9f79.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        林欣宜

        `Cindy`
      </td>

      <td style={{ verticalAlign: "top" }}>
        台湾说话嗲嗲的小姐姐

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9f78.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（台湾口音） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        清欢

        `Liora Mira`
      </td>

      <td style={{ verticalAlign: "top" }}>
        用声音织就烟火人间的温柔

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9f7f.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        林川野

        `Raymond`
      </td>

      <td style={{ verticalAlign: "top" }}>
        声音清亮，爱吃外卖的宅男

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9f7e.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        泽恩

        `Zane`
      </td>

      <td style={{ verticalAlign: "top" }}>
        磁性迷人

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9f7d.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        卡捷琳娜

        `Katerina`
      </td>

      <td style={{ verticalAlign: "top" }}>
        御姐音色，韵律回味十足

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9f7c.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列

        Qwen3-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        **Qwen3.8-Omni 系列 / Qwen3.5-Omni 系列**：中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)

        **Qwen3-Omni 系列**：中文 ＋ [9 种外语](#omni-foreign-9-2)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        甜茶

        `Ryan`
      </td>

      <td style={{ verticalAlign: "top" }}>
        节奏拉满，戏感炸裂，真实与张力共舞

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9f73.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列

        Qwen3-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        **Qwen3.8-Omni 系列 / Qwen3.5-Omni 系列**：中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)

        **Qwen3-Omni 系列**：中文 ＋ [9 种外语](#omni-foreign-9-2)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        温柔生活博主-舒然

        `Mia`
      </td>

      <td style={{ verticalAlign: "top" }}>
        以细腻声音，传递慢生活美学与日常治愈力量的生活艺术家

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9f72.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        绵绵

        `Cici`
      </td>

      <td style={{ verticalAlign: "top" }}>
        邻家妹妹，活泼可爱，声线软糯

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9f71.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        予安

        `Theo Calm`
      </td>

      <td style={{ verticalAlign: "top" }}>
        在静默处传递理解，在言语间疗愈人心。

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9f70.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        苏瑶

        `Serena`
      </td>

      <td style={{ verticalAlign: "top" }}>
        温柔小姐姐

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9f77.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        四月

        `Maia`
      </td>

      <td style={{ verticalAlign: "top" }}>
        知性与温柔的碰撞

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9f76.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        江晨

        `Evan`
      </td>

      <td style={{ verticalAlign: "top" }}>
        男大学生，年下奶狗

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9f75.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        小乔妹

        `Qiao`
      </td>

      <td style={{ verticalAlign: "top" }}>
        超关键！她不是普通可爱，而是'表面甜妹，个性十足'

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9f74.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（台湾口音） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        茉兔

        `Momo`
      </td>

      <td style={{ verticalAlign: "top" }}>
        撒娇搞怪，逗你开心

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c8b.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        伟伦

        `Wil`
      </td>

      <td style={{ verticalAlign: "top" }}>
        在深圳长大的港台腔小哥哥

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c8a.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        台普-安琪

        `Angel`
      </td>

      <td style={{ verticalAlign: "top" }}>
        略带台式口音，她超甜的哦！

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c89.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        东厂-李公公

        `Li Cassian`
      </td>

      <td style={{ verticalAlign: "top" }}>
        话中三分留白、七分察言观色

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c88.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        喜剧担当-阿逗

        `Joyner`
      </td>

      <td style={{ verticalAlign: "top" }}>
        搞笑、夸张、接地气

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c8f.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        金爷

        `Gold`
      </td>

      <td style={{ verticalAlign: "top" }}>
        西海岸黑人 Rapper

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c8e.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        詹妮弗

        `Jennifer`
      </td>

      <td style={{ verticalAlign: "top" }}>
        品牌级、电影质感般美语女声

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c8d.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列

        Qwen3-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        **Qwen3.8-Omni 系列 / Qwen3.5-Omni 系列**：中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)

        **Qwen3-Omni 系列**：中文 ＋ [9 种外语](#omni-foreign-9-2)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        艾登

        `Aiden`
      </td>

      <td style={{ verticalAlign: "top" }}>
        精通厨艺的美语大男孩

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c8c.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        敏儿

        `Mione`
      </td>

      <td style={{ verticalAlign: "top" }}>
        成熟，知性英国邻家妹妹

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c83.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        四川-晴儿

        `Sunny`
      </td>

      <td style={{ verticalAlign: "top" }}>
        甜到你心里的川妹子

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c82.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列

        Qwen3-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        **Qwen3.8-Omni 系列 / Qwen3.5-Omni 系列**：中文（四川话） ＋ [28 种外语](#omni-foreign-28-1)

        **Qwen3-Omni 系列**：中文（四川话） ＋ [9 种外语](#omni-foreign-9-2)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        北京-晓东

        `Dylan`
      </td>

      <td style={{ verticalAlign: "top" }}>
        北京胡同里长大的少年

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c81.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列

        Qwen3-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        **Qwen3.8-Omni 系列 / Qwen3.5-Omni 系列**：中文（北京话） ＋ [28 种外语](#omni-foreign-28-1)

        **Qwen3-Omni 系列**：中文（北京话） ＋ [9 种外语](#omni-foreign-9-2)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        四川-程川

        `Eric`
      </td>

      <td style={{ verticalAlign: "top" }}>
        一个跳脱市井的四川成都男子

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c80.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列

        Qwen3-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        **Qwen3.8-Omni 系列 / Qwen3.5-Omni 系列**：中文（四川话） ＋ [28 种外语](#omni-foreign-28-1)

        **Qwen3-Omni 系列**：中文（四川话） ＋ [9 种外语](#omni-foreign-9-2)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        天津-李彼得

        `Peter`
      </td>

      <td style={{ verticalAlign: "top" }}>
        天津相声，专业捧哏

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c87.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列

        Qwen3-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        **Qwen3.8-Omni 系列 / Qwen3.5-Omni 系列**：中文（天津话） ＋ [28 种外语](#omni-foreign-28-1)

        **Qwen3-Omni 系列**：中文（天津话） ＋ [9 种外语](#omni-foreign-9-2)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        阿樸伯

        `Joseph Chen`
      </td>

      <td style={{ verticalAlign: "top" }}>
        我是阿樸伯，本名陳志樸，南洋老華僑。

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c86.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（闽南话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        陕西-秦川

        `Marcus`
      </td>

      <td style={{ verticalAlign: "top" }}>
        面宽话短，心实声沉——老陕的味道。

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c85.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列

        Qwen3-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        **Qwen3.8-Omni 系列 / Qwen3.5-Omni 系列**：中文（陕西话） ＋ [28 种外语](#omni-foreign-28-1)

        **Qwen3-Omni 系列**：中文（陕西话） ＋ [9 种外语](#omni-foreign-9-2)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        南京-老李

        `Li`
      </td>

      <td style={{ verticalAlign: "top" }}>
        **Qwen3.8-Omni 系列 / Qwen3.5-Omni 系列**：骂骂咧咧的伯伯

        **Qwen3-Omni 系列**：耐心的瑜伽老师

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c84.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列

        Qwen3-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        **Qwen3.8-Omni 系列 / Qwen3.5-Omni 系列**：中文（南京话） ＋ [28 种外语](#omni-foreign-28-1)

        **Qwen3-Omni 系列**：中文（南京话） ＋ [9 种外语](#omni-foreign-9-2)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        粤语-阿强

        `Rocky`
      </td>

      <td style={{ verticalAlign: "top" }}>
        幽默风趣的阿强，在线陪聊

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c9b.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列

        Qwen3-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        **Qwen3.8-Omni 系列 / Qwen3.5-Omni 系列**：中文（广东话） ＋ [28 种外语](#omni-foreign-28-1)

        **Qwen3-Omni 系列**：中文（粤语） ＋ [9 种外语](#omni-foreign-9-2)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        粤语-阿清

        `Kiki`
      </td>

      <td style={{ verticalAlign: "top" }}>
        甜美的港妹闺蜜

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c9a.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列

        Qwen3-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        **Qwen3.8-Omni 系列 / Qwen3.5-Omni 系列**：中文（粤语） ＋ [28 种外语](#omni-foreign-28-1)

        **Qwen3-Omni 系列**：中文（粤语） ＋ [9 种外语](#omni-foreign-9-2)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        素熙

        `Sohee`
      </td>

      <td style={{ verticalAlign: "top" }}>
        温柔开朗，情绪丰富的韩国欧尼

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c99.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        艾莉卡

        `Eliška`
      </td>

      <td style={{ verticalAlign: "top" }}>
        每个单词都传递中欧的匠心与温度

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c98.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        阿列克

        `Alek`
      </td>

      <td style={{ verticalAlign: "top" }}>
        一开口，是战斗民族的冷，也是毛呢大衣下的暖

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c9f.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        阿尔达

        `Arda`
      </td>

      <td style={{ verticalAlign: "top" }}>
        不高亢，也不低沉，干净利落中带着温润的气质

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c9e.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        多尔切

        `Dolce`
      </td>

      <td style={{ verticalAlign: "top" }}>
        慵懒的意大利大叔

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c9d.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        莱恩

        `Lenn`
      </td>

      <td style={{ verticalAlign: "top" }}>
        理性是底色，叛逆藏在细节里——穿西装也听后朋克的德国青年。

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c9c.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        小野杏

        `Ono Anna`
      </td>

      <td style={{ verticalAlign: "top" }}>
        鬼灵精怪的青梅竹马

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c93.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        索尼莎

        `Sonrisa`
      </td>

      <td style={{ verticalAlign: "top" }}>
        热情开朗的拉美大姐

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c92.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        博德加

        `Bodega`
      </td>

      <td style={{ verticalAlign: "top" }}>
        热情的西班牙大叔

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c91.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        安德雷

        `Andre`
      </td>

      <td style={{ verticalAlign: "top" }}>
        声音磁性，自然舒服、沉稳男生

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c90.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        拉迪奥·戈尔

        `Radio Gol`
      </td>

      <td style={{ verticalAlign: "top" }}>
        足球诗人 Rádio Gol！今天我要用名字为你们解说足球。

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c97.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        阿力

        `Rizky`
      </td>

      <td style={{ verticalAlign: "top" }}>
        印尼的青年小伙，声线个性

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c96.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        萝雅

        `Roya`
      </td>

      <td style={{ verticalAlign: "top" }}>
        热爱运动的女孩，拥有一颗自由的心。

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c95.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        阿幸

        `Hana`
      </td>

      <td style={{ verticalAlign: "top" }}>
        爱狗狗的越南成熟姐姐

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9c94.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        雅克

        `Jakub`
      </td>

      <td style={{ verticalAlign: "top" }}>
        波兰小镇文艺青年，声线磁性性感

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9cab.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        海娜

        `Griet`
      </td>

      <td style={{ verticalAlign: "top" }}>
        荷兰成熟又文艺的女性

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9caa.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        玛丽娜

        `Marina`
      </td>

      <td style={{ verticalAlign: "top" }}>
        一个在多元文化城市中长大的女孩。

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9ca9.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        西芮

        `Siiri`
      </td>

      <td style={{ verticalAlign: "top" }}>
        内敛温柔，语速舒缓如湖面微澜

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9ca8.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        林恩

        `Ingrid`
      </td>

      <td style={{ verticalAlign: "top" }}>
        挪威乡村姑娘

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9caf.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        海娜

        `Sigga`
      </td>

      <td style={{ verticalAlign: "top" }}>
        冰岛小镇的知性女青年

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9cae.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        雅娜

        `Bea`
      </td>

      <td style={{ verticalAlign: "top" }}>
        爱喝咖啡的菲律宾甜甜小姐姐

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9cad.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        思怡

        `Chloe`
      </td>

      <td style={{ verticalAlign: "top" }}>
        马来西亚白领女生

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9cac.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        埃米尔安

        `Emilien`
      </td>

      <td style={{ verticalAlign: "top" }}>
        浪漫的法国大哥哥

        <audio style={{ width: "100%" }} controls src="https://g-adoc.alcasset.com/media/maas_docs/sfm-cn/common/audios/6a4b3c2d1e0f9ca3.mp3" />
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列

        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        龙安灵心

        `longanlingxin`
      </td>

      <td style={{ verticalAlign: "top" }}>
        知心温暖音

        暂无试听。
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.8-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        知芝

        `Sunnybobi`
      </td>

      <td style={{ verticalAlign: "top" }}>
        大大咧咧的社恐邻家姑娘

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/flkiue/czr-f1818_%E7%9F%A5%E8%8A%9D_Sunnybobi.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        晨煦

        `Ethan`
      </td>

      <td style={{ verticalAlign: "top" }}>
        标准普通话，带部分北方口音。阳光 温暖 活力 朝气

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/mharwp/m02_%E6%99%A8%E7%85%A6_Ethan.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.5-Omni 系列

        Qwen3-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        **Qwen3.5-Omni 系列**：中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)

        **Qwen3-Omni 系列**：中文 ＋ [9 种外语](#omni-foreign-9-2)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        厚

        `Harvey`
      </td>

      <td style={{ verticalAlign: "top" }}>
        我的声音来自岁月沉淀——低沉、温和，带着一点咖啡与旧书的气息。

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/hwrbqc/m905_%E5%8E%9A_Harvey.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3.5-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#omni-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        芊悦

        `Cherry`
      </td>

      <td style={{ verticalAlign: "top" }}>
        阳光积极、亲切自然小姐姐

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250211/tixcef/cherry.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文 ＋ [9 种外语](#omni-foreign-9-2)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        不吃鱼

        `Nofish`
      </td>

      <td style={{ verticalAlign: "top" }}>
        不会翘舌音的设计师

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250915/dqpkml/Nofish.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文 ＋ [9 种外语](#omni-foreign-9-2)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        墨讲师

        `Elias`
      </td>

      <td style={{ verticalAlign: "top" }}>
        既保持学科严谨性，又通过叙事技巧将复杂知识转化为可消化的认知模块

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250910/rcpalp/Elias.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文 ＋ [9 种外语](#omni-foreign-9-2)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        上海-阿珍

        `Jada`
      </td>

      <td style={{ verticalAlign: "top" }}>
        风风火火的沪上阿姐

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250910/qjfmmi/Jada.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（上海话） ＋ [9 种外语](#omni-foreign-9-2)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        闽南-阿杰

        `Roy`
      </td>

      <td style={{ verticalAlign: "top" }}>
        诙谐直爽、市井活泼的台湾哥仔形象

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250910/stsfsz/Roy.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        Qwen3-Omni 系列
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（闽南语） ＋ [9 种外语](#omni-foreign-9-2)
      </td>
    </tr>
  </tbody>
</table>

## LiveTranslate 音色

### 模型与默认音色

- <a id="b9e4d3f2a1c5y" />**3.8 / 3.5 实时**：`qwen3.8-livetranslate-flash-realtime`、Qwen3.5-LiveTranslate-Flash-Realtime 系列；默认音色：`Tina`。

- <a id="0a5bde7593gdk" />**3 非实时**：`qwen3-livetranslate-flash`；无默认音色。

### 共用语言范围

以下清单只列外语；各音色的中文口音或方言在表格中单独注明。

<a id="livetranslate-foreign-28-1" />**28 种外语**：英语、法语、德语、俄语、意大利语、西班牙语、葡萄牙语、日语、韩语、泰语、印度尼西亚语、阿拉伯语、越南语、土耳其语、芬兰语、波兰语、印地语、荷兰语、捷克语、乌尔都语、菲律宾语、瑞典语、丹麦语、希伯来语、冰岛语、马来语、挪威语、波斯语。

<a id="livetranslate-foreign-9-2" />**9 种外语**：英语、法语、德语、俄语、意大利语、西班牙语、葡萄牙语、日语、韩语。

<table style={{ display: "table", tableLayout: "fixed", width: "100%", overflowWrap: "anywhere" }}>
  <colgroup>
    <col style={{ width: "17%" }} />

    <col style={{ width: "43%" }} />

    <col style={{ width: "19%" }} />

    <col style={{ width: "21%" }} />
  </colgroup>

  <thead>
    <tr>
      <th style={{ verticalAlign: "top" }}>音色及 <code>voice</code> 值</th>
      <th style={{ verticalAlign: "top" }}>描述与试听</th>
      <th style={{ verticalAlign: "top" }}>适用模型</th>
      <th style={{ verticalAlign: "top" }}>支持语言</th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td style={{ verticalAlign: "top" }}>
        甜甜

        `Tina`
      </td>

      <td style={{ verticalAlign: "top" }}>
        我的声音像温热的奶茶，甜甜的、暖暖的，但解决问题可一点都不含糊哦！

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/qxmfgt/f6009_%E7%94%9C%E7%94%9C_Tina.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        林欣宜

        `Cindy`
      </td>

      <td style={{ verticalAlign: "top" }}>
        台湾说话嗲嗲的小姐姐

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/qjtgkt/f1003_b_%E6%9E%97%E6%AC%A3%E5%AE%9C_Cindy.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（台湾口音） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        清欢

        `Liora Mira`
      </td>

      <td style={{ verticalAlign: "top" }}>
        用声音织就烟火人间的温柔

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/ltpizj/czr-f2810_%E6%B8%85%E6%AC%A2_LioraMira.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        知芝

        `Sunnybobi`
      </td>

      <td style={{ verticalAlign: "top" }}>
        大大咧咧的社恐邻家姑娘

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/flkiue/czr-f1818_%E7%9F%A5%E8%8A%9D_Sunnybobi.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        林川野

        `Raymond`
      </td>

      <td style={{ verticalAlign: "top" }}>
        声音清亮，爱吃外卖的宅男

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/jitmby/czr-m2831_%E6%9E%97%E5%B7%9D%E9%87%8E_Raymond.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        晨煦

        `Ethan`
      </td>

      <td style={{ verticalAlign: "top" }}>
        标准普通话，带部分北方口音。阳光 温暖 活力 朝气

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/mharwp/m02_%E6%99%A8%E7%85%A6_Ethan.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        予安

        `Theo Calm`
      </td>

      <td style={{ verticalAlign: "top" }}>
        在静默处传递理解，在言语间疗愈人心。

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/gnzkxr/m789_%E4%BA%88%E5%AE%89_TheoCalm.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        苏瑶

        `Serena`
      </td>

      <td style={{ verticalAlign: "top" }}>
        温柔小姐姐

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/xflwmm/f05_%E8%8B%8F%E7%91%B6_Serena.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        厚

        `Harvey`
      </td>

      <td style={{ verticalAlign: "top" }}>
        我的声音来自岁月沉淀——低沉、温和，带着一点咖啡与旧书的气息。

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/hwrbqc/m905_%E5%8E%9A_Harvey.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        四月

        `Maia`
      </td>

      <td style={{ verticalAlign: "top" }}>
        知性与温柔的碰撞

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/slktbw/f20_%E5%9B%9B%E6%9C%88_Maia.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        江晨

        `Evan`
      </td>

      <td style={{ verticalAlign: "top" }}>
        男大学生，年下奶狗

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/aolcny/m6005_%E6%B1%9F%E6%99%A8_Evan.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        小乔妹

        `Qiao`
      </td>

      <td style={{ verticalAlign: "top" }}>
        超关键！她不是普通可爱，而是'表面甜妹，个性十足'

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/ztylhk/f666_%E5%B0%8F%E4%B9%94%E5%A6%B9_Qiao.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（台湾口音） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        茉兔

        `Momo`
      </td>

      <td style={{ verticalAlign: "top" }}>
        撒娇搞怪，逗你开心

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260322/lptahb/f30_%E8%8C%89%E5%85%94_Momo.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        伟伦

        `Wil`
      </td>

      <td style={{ verticalAlign: "top" }}>
        在深圳长大的港台腔小哥哥

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/qxvooz/m1012_%E4%BC%9F%E4%BC%A6_Wil.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        台普-安琪

        `Angel`
      </td>

      <td style={{ verticalAlign: "top" }}>
        略带台式口音，她超甜的哦！

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/uzaese/br_f027_%E5%8F%B0%E6%99%AE%E5%AE%89%E7%90%AA_Angel.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        东厂-李公公

        `Li Cassian`
      </td>

      <td style={{ verticalAlign: "top" }}>
        话中三分留白、七分察言观色

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/sysvzh/br_m028_%E4%B8%9C%E5%8E%82%E6%9D%8E%E5%85%AC%E5%85%AC_LiCassian.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        温柔生活博主-舒然

        `Mia`
      </td>

      <td style={{ verticalAlign: "top" }}>
        以细腻声音，传递慢生活美学与日常治愈力量的生活艺术家

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/kqoghz/br_f094_%E6%B8%A9%E6%9F%94%E7%94%9F%E6%B4%BB%E5%8D%9A%E4%B8%BB%E8%88%92%E7%84%B6_Mia.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        喜剧担当-阿逗

        `Joyner`
      </td>

      <td style={{ verticalAlign: "top" }}>
        搞笑、夸张、接地气

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/mfvkpp/br_m079_%E5%96%9C%E5%89%A7%E6%8B%85%E5%BD%93%E9%98%BF%E9%80%97_Joyner.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        金爷

        `Gold`
      </td>

      <td style={{ verticalAlign: "top" }}>
        西海岸黑人 Rapper

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/yapcqz/m1005_%E9%87%91%E7%88%B7_Gold.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        卡捷琳娜

        `Katerina`
      </td>

      <td style={{ verticalAlign: "top" }}>
        御姐音色，韵律回味十足

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260322/rvasao/f37_%E5%8D%A1%E6%8D%B7%E7%90%B3%E5%A8%9C_Katerina.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        甜茶

        `Ryan`
      </td>

      <td style={{ verticalAlign: "top" }}>
        节奏拉满，戏感炸裂，真实与张力共舞

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/wuppzb/m36_%E7%94%9C%E8%8C%B6_Ryan.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        詹妮弗

        `Jennifer`
      </td>

      <td style={{ verticalAlign: "top" }}>
        品牌级、电影质感般美语女声

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260322/lwwmrc/f04_%E8%A9%B9%E5%A6%AE%E5%BC%97_Jennifer.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        艾登

        `Aiden`
      </td>

      <td style={{ verticalAlign: "top" }}>
        精通厨艺的美语大男孩

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/aenkkl/m11_%E8%89%BE%E7%99%BB_Aiden.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        敏儿

        `Mione`
      </td>

      <td style={{ verticalAlign: "top" }}>
        成熟，知性英国邻家妹妹

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260322/msnpho/f1015_%E6%95%8F%E5%84%BF_Mione.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        素熙

        `Sohee`
      </td>

      <td style={{ verticalAlign: "top" }}>
        温柔开朗，情绪丰富的韩国欧尼

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260322/ajhcpe/f02_%E7%B4%A0%E7%86%99_Sohee.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        莱恩

        `Lenn`
      </td>

      <td style={{ verticalAlign: "top" }}>
        理性是底色，叛逆藏在细节里——穿西装也听后朋克的德国青年。

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/ibmjbb/m06_%E8%8E%B1%E6%81%A9_Lenn.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        小野杏

        `Ono Anna`
      </td>

      <td style={{ verticalAlign: "top" }}>
        鬼灵精怪的青梅竹马

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260322/kgomea/f3001_%E5%B0%8F%E9%87%8E%E6%9D%8F_OnoAnna.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        索尼莎

        `Sonrisa`
      </td>

      <td style={{ verticalAlign: "top" }}>
        热情开朗的拉美大姐

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260322/swdgee/f3002_%E7%B4%A2%E5%B0%BC%E8%8E%8E_Sonrisa.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        博德加

        `Bodega`
      </td>

      <td style={{ verticalAlign: "top" }}>
        热情的西班牙大叔

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/wvknzm/m10_%E5%8D%9A%E5%BE%B7%E5%8A%A0_Bodega.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        埃米尔安

        `Emilien`
      </td>

      <td style={{ verticalAlign: "top" }}>
        浪漫的法国大哥哥

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/hwemvh/m1001_%E5%9F%83%E7%B1%B3%E5%B0%94%E5%AE%89_Emilien.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        安德雷

        `Andre`
      </td>

      <td style={{ verticalAlign: "top" }}>
        声音磁性，自然舒服、沉稳男生

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/fkuxjd/m40_%E5%AE%89%E5%BE%B7%E9%9B%B7_Andre.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        拉迪奥·戈尔

        `Radio Gol`
      </td>

      <td style={{ verticalAlign: "top" }}>
        足球诗人 Rádio Gol！今天我要用名字为你们解说足球。

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/hysmcw/m034_23_%E6%8B%89%E8%BF%AA%E5%A5%A5%E6%88%88%E5%B0%94_RadioGol.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        阿列克

        `Alek`
      </td>

      <td style={{ verticalAlign: "top" }}>
        一开口，是战斗民族的冷，也是毛呢大衣下的暖

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/hwhyng/m03_%E9%98%BF%E5%88%97%E5%85%8B_Alek.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        阿力

        `Rizky`
      </td>

      <td style={{ verticalAlign: "top" }}>
        印尼的青年小伙，声线个性

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/lgcvnt/m102_%E9%98%BF%E5%8A%9B_Rizky.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        萝雅

        `Roya`
      </td>

      <td style={{ verticalAlign: "top" }}>
        热爱运动的女孩，拥有一颗自由的心

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260322/tvbxhr/f2008_%E8%90%9D%E9%9B%85_Roya.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        阿尔达

        `Arda`
      </td>

      <td style={{ verticalAlign: "top" }}>
        不高亢，也不低沉，干净利落中带着温润的气质

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/eufhfw/m6010_%E9%98%BF%E5%B0%94%E8%BE%BE_Arda.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        阿幸

        `Hana`
      </td>

      <td style={{ verticalAlign: "top" }}>
        爱狗狗的越南成熟姐姐

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260322/mwuxtf/f1001_%E9%98%BF%E5%B9%B8_Hana.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        多尔切

        `Dolce`
      </td>

      <td style={{ verticalAlign: "top" }}>
        慵懒的意大利大叔

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/nxfhdw/m04_%E5%A4%9A%E5%B0%94%E5%88%87_Dolce.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        雅克

        `Jakub`
      </td>

      <td style={{ verticalAlign: "top" }}>
        波兰小镇文艺青年，声线磁性性感

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260323/tsqolb/m109_%E9%9B%85%E5%85%8B_Jakub.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        海娜

        `Griet`
      </td>

      <td style={{ verticalAlign: "top" }}>
        荷兰成熟又文艺的女性

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260322/apntqc/f36_%E6%B5%B7%E5%A8%9C_Griet.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        艾莉卡

        `Eliška`
      </td>

      <td style={{ verticalAlign: "top" }}>
        每个单词都传递中欧的匠心与温度

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260322/odtwlo/f2001_%E8%89%BE%E8%8E%89%E5%8D%A1_Elika.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        玛丽娜

        `Marina`
      </td>

      <td style={{ verticalAlign: "top" }}>
        一个在多元文化城市中长大的女孩。

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260322/vopxld/f2003_%E7%8E%9B%E4%B8%BD%E5%A8%9C_Marina.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        西芮

        `Siiri`
      </td>

      <td style={{ verticalAlign: "top" }}>
        内敛温柔，语速舒缓如湖面微澜

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260322/amptis/f6001_%E8%A5%BF%E8%8A%AE_Siiri.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        林恩

        `Ingrid`
      </td>

      <td style={{ verticalAlign: "top" }}>
        挪威乡村姑娘

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260322/cxovmu/f1002_%E6%9E%97%E6%81%A9_Ingrid.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        海娜

        `Sigga`
      </td>

      <td style={{ verticalAlign: "top" }}>
        冰岛小镇的知性女青年

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260322/vbrpnv/f1006_%E6%B5%B7%E5%A8%9C_Sigga.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        雅娜

        `Bea`
      </td>

      <td style={{ verticalAlign: "top" }}>
        爱喝咖啡的菲律宾甜甜小姐姐

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260322/tynesj/f01_%E9%9B%85%E5%A8%9C_Bea.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        思怡

        `Chloe`
      </td>

      <td style={{ verticalAlign: "top" }}>
        马来西亚白领女生

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20260322/ikcrfq/f07_msa_%E6%80%9D%E6%80%A1_Chloe.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3.8 / 3.5 实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [28 种外语](#livetranslate-foreign-28-1)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        芊悦

        `Cherry`
      </td>

      <td style={{ verticalAlign: "top" }}>
        阳光积极、亲切自然小姐姐

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250211/tixcef/cherry.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3 非实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [9 种外语](#livetranslate-foreign-9-2)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        不吃鱼

        `Nofish`
      </td>

      <td style={{ verticalAlign: "top" }}>
        不会翘舌音的设计师

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250915/dqpkml/Nofish.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3 非实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（普通话） ＋ [9 种外语](#livetranslate-foreign-9-2)
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        上海-阿珍

        `Jada`
      </td>

      <td style={{ verticalAlign: "top" }}>
        风风火火的沪上阿姐

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250910/qjfmmi/Jada.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3 非实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（上海话）
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        北京-晓东

        `Dylan`
      </td>

      <td style={{ verticalAlign: "top" }}>
        北京胡同里长大的少年

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250910/ultaxm/Dylan.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3 非实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（北京话）
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        四川-晴儿

        `Sunny`
      </td>

      <td style={{ verticalAlign: "top" }}>
        甜到你心里的川妹子

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250910/jtrktt/Sunny.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3 非实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（四川话）
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        天津-李彼得

        `Peter`
      </td>

      <td style={{ verticalAlign: "top" }}>
        天津相声，专业捧哏

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250910/twvnsp/Peter.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3 非实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（天津话）
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        粤语-阿清

        `Kiki`
      </td>

      <td style={{ verticalAlign: "top" }}>
        甜美的港妹闺蜜

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250910/qwinef/KiKi.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3 非实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（粤语）
      </td>
    </tr>

    <tr>
      <td style={{ verticalAlign: "top" }}>
        四川-程川

        `Eric`
      </td>

      <td style={{ verticalAlign: "top" }}>
        一个跳脱市井的四川成都男子

        <audio style={{ width: "100%" }} controls>
          <source src="https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250910/qhbznw/Eric.wav" type="audio/x-wav" />
        </audio>
      </td>

      <td style={{ verticalAlign: "top" }}>
        3 非实时
      </td>

      <td style={{ verticalAlign: "top" }}>
        中文（四川话）
      </td>
    </tr>
  </tbody>
</table>
