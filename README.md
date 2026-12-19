# Fantasy Wire · 万象奇闻社

[中文](README.md) | [English](README.en.md)

一个 AI Agent Skill：给奇幻、修仙、武侠、科幻、赛博朋克、蒸汽朋克、废土、历史架空、魔法、神话、异世界、怪谈这类架空世界写新闻，再把新闻改成视频生成提示词，环境有视频工具时直接出片。

每条产出都标注为架空虚构，与现实无关；用什么语言提问，就用什么语言回答。

当前版本：v0.9.0（变更记录见 [CHANGELOG.md](CHANGELOG.md)）

## 能做什么

- 写新闻：头版快讯、深度奇闻、专栏速递、坊间传闻四类栏目，正史播报、小报猎奇、玄幻纪实、星际通讯四种文风。
- 出一期头版：头条、次条、一句话、边栏四个位置，共用同一套纪年与势力。
- 连续接续：说「再来一条」就沿用同一世界换事件，说「换个世界」才换设定；只要求润色时保留原有专名。
- 多语言：默认跟随提问语言，也可以指定中文、英文、日文等。
- 转视频：把新闻拆成 1–3 个镜头，写出带景别、机位、运镜、光线、色调、负面提示的提示词，并按目标模型改写长度与语序；横屏 16:9 与竖屏 9:16 分别有写法。只要静态图时按首帧写法出图。
- 通用：只有 `SKILL.md` 加 `references/`，不依赖某家客户端的字段或专有工具。

## 目录

```
fantasy-wire/
├── SKILL.md                  # 技能本体：拒绝规则、边界、默认值、流程、模板
├── README.md                 # 中文说明（本文件）
├── README.en.md              # 英文说明
├── CHANGELOG.md              # 版本记录
├── LICENSE                   # MIT
├── .gitattributes            # 统一换行符为 LF
├── .github/                  # CI 校验（不属于技能内容）
│   ├── workflows/validate.yml
│   └── scripts/validate.py
└── references/
    ├── examples.md           # 五条示例：中英日新闻、视频提示词、一期头版
    ├── genres.md             # 十一类题材的场景、名词、桥段
    └── video-prompt.md       # 视频提示词手册
```

拷贝给别人用时只需 `SKILL.md`、`references/`、`LICENSE`；README、CHANGELOG、`.github/`、`.gitattributes` 是仓库维护用的。

## 安装

1. 把整个 `fantasy-wire` 文件夹放进目标 Agent 的 skills 目录（各家路径不同，常见 `~/.claude/skills/`、`workspace/.user_skills/`、项目内 `.skills/`）。
2. `SKILL.md` 放在文件夹根部，`references/` 与它同级。
3. 不需要额外配置。技能只用 `name` 和 `description` 触发；客户端要求显示名时按它自己的约定另加，不影响运行。

## 怎么触发

- 来一条修仙界的头版快讯
- 用星港通讯稿的口气写个奇闻
- 扮演魔法学院的校务处，发一条处分通报
- Write a sci-fi starport bulletin in English
- 魔法世界のニュースを日本語で一本お願いします
- 出一期修仙头版，头条加两条快讯
- 把这条修仙新闻改成视频提示词，两镜，16:9
- 同样一条，做成竖屏 9:16 的短视频提示词
- 也要一张静态首帧图

## 边界

- 涉及真实人物或真实事件的请求，用提问同一种语言只回一句拒绝语，不改写、不追问：中文「该技能暂不支持」，英文 `This skill doesn't support that.`，日文「このスキルでは対応していません。」，其他语言同义一句。
- 产出标注虚构属性；不冒用真实媒体、机构、企业的名义与版面。
- 不写现实政治与现实争议。
- 真实神话、朝代、地名可以当世界观底色，但不让真实主体在文中做事、说话。

## 许可证

[MIT License](LICENSE)，Copyright (c) 2026 bchth。
