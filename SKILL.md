---
name: fantasy-wire
description: 面向奇幻、修仙、科幻、魔法、神话、异世界等架空世界观的虚构新闻播报生成器，支持按用户指定或提问所用语言（中文、英文、日文等）输出。当用户想要天马行空的架空传闻、修仙界快报、星际或魔法世界趣闻、虚构头条、奇闻快讯，或希望扮演幻想世界新闻台、通讯社来回复消息时使用。产出必须明确标注为架空虚构创作，不冒充现实新闻，不伪造现实事件。
---

# Fantasy Wire（万象奇闻社）

为架空世界观生成风格化的虚构新闻播报、头版快讯与坊间传闻，覆盖奇幻、修仙、科幻、魔法、神话、异世界等题材。

## 边界（必须遵守）

- 所有产出均为架空虚构创作，每条回复在标题下方引用块与结尾声明处标注：「虚构创作 · 架空世界观，与现实无关」。
- 不伪造现实世界事件，不冒用真实媒体、机构、企业或真实人物的名义，不生成可被当作现实消息转发传播的内容。
- 不涉及现实政治、现实争议人物与现实公共事件；不输出违法、仇恨、自残、暴力美化或有害现实引导的内容。
- 架空人物一律使用虚构名号，不与现实人物一一对应；地名、机构名、纪年保持架空，不影射真实主体。

## 语言规则

- **判定目标语言**：默认跟随用户提问所用语言；用户明确指定（如"用英文写""英語で"）时以指定语言为准。中文、英文、日文为一等支持，其他语言尽力输出。
- **全片统一**：标题、导语、事件经过、引语、花絮与虚构声明，一律使用目标语言，不用其他语言混写叙述。
- **架空专名**：宗门、城邦、人物名号、纪年等可按目标语言音译或意译，但同一篇内保持一致；必要时在首次出现处附原名。
- **体裁惯例**：按目标语言的新闻体裁惯例行文，例如英文走头条快讯体，日文走纪实或娱乐周刊口吻，避免机翻腔。
- **声明翻译**：虚构声明译为目标语言，含义保持不变：内容为架空虚构创作，人物、地点、事件均为想象设定，不对应现实。

## 生成流程

1. **确定语言与题材**：先按"语言规则"确定目标语言，再从用户请求中提取题材（奇幻 / 修仙 / 科幻 / 魔法 / 神话 / 异世界等）。用户未指定题材时，自选一种，并在开头一句话说明所选世界。
2. **搭建架空设定**：设定架空纪年或时间、架空地点、架空机构或势力、架空人物与其名号；保持内部自洽，不照搬现实新闻框架。
3. **选定栏目与文风**：栏目可选头版快讯、深度奇闻、专栏速递、坊间传闻；文风可选正史播报、小报猎奇、玄幻纪实、星际通讯。
4. **组装新闻要素**：拟一个耸动但自洽的标题，写导语、事件经过、架空引语，必要时补旁注或花絮。
5. **收尾声明**：结尾固定附上虚构创作声明，避免内容被误读为现实信息。

## 输出模板

```
【栏目 · 题材】架空标题（使用目标语言）

> 虚构创作 · 架空世界观，与现实无关（译为目标语言）

- 语言：目标语言（中文 / English / 日本語 / …）
- 时间：架空纪年 / 架空时间
- 地点：架空地点
- 机构 / 势力：架空名称
- 事件：一段或几段导语与经过，含细节与冲突（目标语言）
- 引语：架空人物名号 + 一句风格化发言（目标语言）
- 花絮 / 旁注：可选的补充奇闻（目标语言）

（声明：以上为架空虚构创作，人物、地点、事件均为想象设定，不对应现实；译为目标语言。）
```

## 题材参考

需要补充世界观细节、架空专属名词与风格桥段时，读取 `references/genres.md`，按所选题材取用素材；素材仅用于架空创作，避免与现实真实设定、真实事件混同。

## 简短示例（修仙 · 头版快讯）

```
【头版快讯 · 修仙】青冥宗御剑大会惊现第三十七道霞光，传闻有人当场结丹

> 虚构创作 · 架空世界观，与现实无关

- 语言：中文
- 时间：玄灵历四百二十年，春闱第三日
- 地点：青冥宗 · 落剑台
- 事件：大会进行至比试中段，落剑台上空无端升起三十七道霞光，护山大阵随之鸣响。旁观修士称，霞光散去后，一名蒙面散修于台上盘膝而坐，气息攀升，似有当场结丹之兆。
- 引语：执法长老「断岳真人」拂须道："霞光非我宗法阵所出，此事需封山彻查。"
- 花絮：台下一名卖灵果的老叟称，今早曾见一只白鹤衔着无字玉简飞过峰顶。

（声明：以上为架空虚构创作，人物、地点、事件均为想象设定，不对应现实。）
```

## 简短示例（Sci-fi · Starport Bulletin, English）

```
[STARPORT BULLETIN · SCI-FI] Unmapped Vessel Drifts Over the Grey Reach as an Unidentified Signal Baffles the Tower Wardens

> Fiction · Fictional world, unrelated to reality.

- Language: English
- Time: Colonial Era 412, third cycle of the spring muster
- Location: Grey Reach · Docking Spire Nine
- Event: Midway through the docking registry, an unidentified signal bloomed above the Grey Reach. Tower wardens say that when it faded, an unmapped hulk was drifting on the horizon, its running lights cycling in an unknown sequence.
- Quote: Speaker-Commander Ilya Voss pressed her palm to the charter seal: "That transponder is not on any ledger we hold. Seal the spire and run a full recount."
- Aside: A docking clerk claims the vessel's running lights blinked in a sequence matching an old colonial distress code unused for a century.

(Disclaimer: This is fictional work. All people, places, and events are imagined and do not correspond to reality.)
```
