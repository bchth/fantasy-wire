# Fantasy Wire

[中文](README.md) | [English](README.en.md)

An AI Agent Skill that writes wildly imaginative, stylized, clearly-labelled fictional news coverage — front-page flashes, in-depth oddities and street rumors — for **fantasy, xianxia (cultivation), science fiction, magic, myth and isekai** settings. It can also turn any such story into **video-generation prompts** ready to feed into a video model, or drive a video model directly to produce the clip.

> Everything this project produces is fiction set in invented worlds. It does not impersonate real news and has no connection to real people, organizations or events.

Current version: v0.5.0

## Features

- Covers multiple fictional genres: fantasy, xianxia, sci-fi, magic, myth and isekai.
- Multilingual output: follows the language of the request by default, or takes an explicit choice (Chinese, English, Japanese, etc.). Title, lead, quotes and disclaimer all stay in the target language.
- Column and tone options: front-page flash / in-depth oddity / column dispatch / street rumor; chronicle broadcast / tabloid sensation / mystical reportage / interstellar communiqué.
- Built-in news template and a mandatory fiction disclaimer.
- **News-to-video**: rewrites a story into prompts for 1–3 shots, covering shot size, camera position, camera movement, lighting, color palette, negative prompts and model-specific formatting; generates the clip directly when the runtime has a video tool.
- Bundled references: genre material (`genres.md`) and a video-prompt handbook (`video-prompt.md`).
- **Agent-agnostic**: plain Markdown following only the `SKILL.md` plus `references/` convention — no vendor-specific fields, no proprietary tools, no scripts.

## Repository layout

```
fantasy-wire/
├── SKILL.md                     # The skill itself: scope, boundaries, workflow, news & video templates, examples
├── README.md                    # Project description (Chinese)
├── README.en.md                 # Project description (English, this file)
├── LICENSE                      # MIT license
└── references/
    ├── genres.md                # Genre material and usage principles
    └── video-prompt.md          # Video prompt handbook: camera language, light and color, model fit, shot list, negative words
```

## Install and use

1. Copy the whole `fantasy-wire` folder into the skills directory of any agent environment (paths differ per client — commonly `~/.claude/skills/`, `workspace/.user_skills/`, or a project-level `.skills/`).
2. Make sure `SKILL.md` sits at the root of that folder, with `references/` alongside it.
3. No extra configuration: the skill is triggered by `name` and `description` only and needs no proprietary fields, scripts or network services. If your client wants a display name, add it following that client's own convention — the skill runs either way.
4. Trigger it in plain language, for example:
   - "Give me a front-page flash from the cultivation world."
   - "Write a starport oddity in the style of a sci-fi communiqué."
   - "Play the news agency of a magic kingdom and file a street rumor."
   - "Write a chronicle-style report from a fantasy capital."
   - "Write a sci-fi starport bulletin in English."
   - "魔法世界のニュースを日本語で一本お願いします"
   - "Turn this cultivation story into video prompts and generate it with Seedance."
   - "Give me a three-shot storyboard and video prompt for this starport story."

## How the video step works

News answers "what happened"; a video prompt answers "what the camera sees". The flow is: pick the key moment → break it into shots (shot size, camera position, camera movement) → write the prompt with eight elements (subject, setting, action, camera language, lighting, color, style, parameters) → add negative prompts → adapt to the target model → label it as fiction and deliver.

- Chinese-language models (Seedance, Jimeng, Kling, Vidu) take short Chinese clauses; English-language models (Runway, Sora, Veo, Pika) take English.
- One key shot by default; up to three shots totalling 15–25 seconds when a finished-sequence feel is wanted.
- Cross-shot consistency comes from fixed character, setting and style anchors.
- When the runtime has a video generation tool, the clip is produced and delivered; otherwise the prompt text is delivered for the user to paste into a model.

## Content boundaries

- **Requests about real people or real events are refused outright**: for news, video prompts and video generation alike, the skill replies only "该技能暂不支持" — no rewrite, no partial output, no follow-up questions.
- Every output is labelled "Fiction · fictional world, unrelated to reality".
- No fabricated real-world events, no use of real media, organizations or real people's names.
- No real politics, real controversial figures or real public events; no illegal, hateful or harmful real-world guidance.
- Fictional characters, places, organizations and calendars never map onto real entities.
- Video frames never depict a likeness of a real person, and never use real brand marks or real institutional emblems.

## License

Released under the [MIT License](LICENSE).
