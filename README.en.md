# Fantasy Wire

[中文](README.md) | [English](README.en.md)

An AI Agent Skill that writes news for invented worlds — fantasy, xianxia, wuxia, sci-fi, cyberpunk, steampunk, wasteland, alternate history, magic, myth, isekai and weird tales — and turns that news into video-generation prompts, or drives a video tool directly when the environment has one.

Everything it produces is marked as fiction and has no connection to reality. It answers in the language it was asked in.

Version history: see [CHANGELOG.md](CHANGELOG.md). The current version is stated in [README.md](README.md).

## What it does

- **News**: four columns (front-page flash, in-depth oddity, column dispatch, street rumor) and four tones (chronicle, tabloid, mystical reportage, interstellar communiqué).
- **Front-page edition**: headline, second lead, one-liners and a sidebar sharing one calendar and one set of factions.
- **Continuity**: "another one" keeps the same world and changes the event; "a different world" resets the setting; a polish request leaves existing names alone.
- **Languages**: follows the language of the request, or takes an explicit one — Chinese, English, Japanese, and others on a best-effort basis.
- **Video**: defaults to two shots (one or three on request), each delivered in the same field set with a negative prompt and reshaped for the target model. Landscape 16:9 and vertical 9:16 each have their own guidance; a still frame uses the first-frame recipe.
- **Portable**: just `SKILL.md` plus `references/`. No client-specific fields, no proprietary tools.

## Layout

```
fantasy-wire/
├── SKILL.md                  # The skill: refusal rule, boundaries, defaults, workflow, template
├── README.md                 # Chinese description
├── README.en.md              # English description (this file)
├── CHANGELOG.md              # Version history
├── LICENSE                   # MIT
├── .gitattributes            # Normalize line endings to LF
├── .github/                  # CI checks (not part of the skill payload)
│   ├── workflows/validate.yml
│   └── scripts/validate.py
└── references/
    ├── examples.md           # Five examples: Chinese, English and Japanese news, a video prompt, a front page
    ├── genres.md             # Scenes, nouns and tropes for eleven genres
    └── video-prompt.md       # Video prompt handbook
```

Copying the skill elsewhere only needs `SKILL.md`, `references/` and `LICENSE`. README, CHANGELOG, `.github/` and `.gitattributes` are for maintaining the repository.

## Install

1. Copy the whole `fantasy-wire` folder into the skills directory of your agent client (paths vary — commonly `~/.claude/skills/`, `workspace/.user_skills/`, or a project-level `.skills/`).
2. Keep `SKILL.md` at the root of that folder, with `references/` beside it.
3. No extra configuration. The skill is triggered by `name` and `description` alone; if your client needs a display name, add it per that client's own convention.

## Try it

- Give me a front-page flash from a cultivation sect.
- Write an alternate-history gazette item about an omen.
- Put out a cyberpunk corporate-city front page.
- Write a starport oddity in the tone of a colonial communiqué.
- Play the registrar's office of a magic academy and file a disciplinary notice.
- 来一条修仙界的头版快讯
- 魔法世界のニュースを日本語で一本お願いします
- 出一期修仙头版，头条加两条快讯
- Turn this cultivation story into a two-shot video prompt, 16:9.
- Same story, but vertical 9:16 for shorts.

## Boundaries

- Requests about real people or real events get one line in the language of the request — "该技能暂不支持" in Chinese, `This skill doesn't support that.` in English, 「このスキルでは対応していません。」 in Japanese, an equivalent single line elsewhere — with no rewrite and no follow-up.
- Output is labelled as fiction; no real media, organizations or companies are impersonated.
- No real politics or real-world disputes.
- Real mythologies, dynasties and places may serve as background texture, but real subjects never act or speak in the text.

## License

[MIT License](LICENSE), Copyright (c) 2026 bchth.
