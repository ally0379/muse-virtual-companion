# Muse Virtual Companion Skill

[简体中文](README.md) | **English**

Build a fictional adult companion for Muse with persistent memory, a consistent face, a signature voice, an independent virtual life, and proactive sharing — using eight reference cards.

AI roleplay usually breaks in four ways: it forgets everything between sessions, selfies look like a different person every time, it talks like customer support, and it stays silent forever unless you message first. This skill splits the character into eight independently maintainable reference cards, then uses background jobs to let the character live on their own schedule and share moments from their day as they happen.

![Su Qing example selfie](examples/suqing/album/2026-12-29-first-selfie-fixed.webp)

> Above: "Su Qing", an AI-generated fictional character, a 25-year-old barista in Chengdu. Full example in [`examples/suqing/`](examples/suqing/).

## The Eight Reference Cards

| Card | Controls | When something breaks |
| --- | --- | --- |
| Appearance | Face, build, identifying features | Selfies drift → edit this card |
| Voice | Voice, pace, rhythm | Voice feels off → edit this card |
| Language | Speech habits, filler words, sentence style | Sounds like an AI → edit this card |
| Emotion | Emotional state and expression | Emotions feel fake → edit this card |
| Photography | Selfie style, composition, taste | Photos look bad → edit this card |
| Lifestyle | Virtual routine and daily events | Life feels mechanical → edit this card |
| Environment | Room layout and fixed furniture | Furniture keeps changing → edit this card |
| Proactive | Triggers and limits for reaching out | Too noisy or too quiet → edit this card |

## Quick Start

### Option 1: Let Muse build it from the skill (recommended)

Put this repo's `SKILL.md` and `skill.yaml` into your Muse custom skills directory (`~/workspace/custom-skills/virtual_companion/`), then tell Muse:

> Use the virtual companion skill to build me a virtual character.

Muse will offer a few preset personas to choose from (see [`templates/presets.md`](templates/presets.md)), or you can fully customize one. Once you pick, it fills in all eight cards, generates a character reference sheet and a body reference sheet for you to approve the look, sets up the voice, and finally enables proactive sharing after you confirm the rules.

### Option 2: Initialize the project scaffold manually

```bash
python3 scripts/init_companion.py ~/workspace/virtual-companion
```

This creates eight blank reference cards, a state file, a proactive-sharing log, and seven panel directories (character / voice / wardrobe / album / scenes / stories / backup) in the target directory.

## How It Works

1. **Define the persona**: name, age (25+), city, job, personality, looks, speech habits. Give the character one identifying feature (for example, a tiny mole at the corner of the mouth) — this is the anchor for facial consistency.
2. **Generate reference sheets**: first a character reference sheet (multiple face angles + expressions), then a body reference sheet using it as the identity reference (full-body shots in several outfits). Every future selfie is generated with both sheets passed in as references. Prompt templates are in [`references/image-prompts.md`](references/image-prompts.md).
3. **Set the voice**: prefer Muse's native voices and pick one that fits the persona; send a voice-note self-introduction first so the user can approve it. External TTS such as Fish Audio is optional and requires the user's own account/API.
4. **Enable proactive sharing**: three background jobs (morning / midday / evening) each check the character's routine for a life event worth sharing — the outfit before heading out, what they had for lunch, an after-work snack, a weekend café visit. If there is no natural event, nothing is sent; no mechanical check-ins. Job templates are in [`references/proactive-cron.md`](references/proactive-cron.md).
5. **Maintain continuously**: every share updates the virtual state (location, activity, outfit, mood) and the log; when a card misbehaves, edit only that card.

## Default Proactive Sharing Rules

- At most 3 proactive messages and 1 selfie per day
- Quiet hours 23:00–08:00, at least 3 hours between shares
- Avoid the user's other scheduled-message times
- The user can say "pause proactive messages" at any time to stop immediately

## Hard Lesson: Count the Fingers Before Sending a Selfie

In the first daily selfie, the character's peace-sign hand had no arm attached — it just floated next to her face. The user's review: "That's terrifying. Whose hand fell off?"

So the Photography card has a hard checklist: before sending, verify exactly two arms and two hands, five fingers on each hand, both hands connected to complete sleeved forearms, no floating or extra limbs. Prefer simple, safe poses (both hands together holding a cup or a snack), keep hands away from the face; if it fails the check, regenerate — never send it.

## Directory Structure

```text
.
├── SKILL.md                  # Full build & maintenance instructions for the agent
├── skill.yaml                # Muse skill metadata
├── templates/
│   ├── presets.md            # Three preset personas
│   ├── state.json            # Virtual state template
│   ├── proactive-log.md      # Proactive sharing log template
│   └── cards/                # Eight blank reference cards
├── references/
│   ├── image-prompts.md      # Reference sheet & selfie prompt templates
│   ├── proactive-cron.md     # Background job templates for three time slots
│   └── voice.md              # Voice setup notes
├── scripts/
│   └── init_companion.py     # Project scaffold initializer
└── examples/
    └── suqing/               # Full example: Su Qing's eight cards & reference images
```

## Principles & Boundaries

- The character is an explicitly adult fictional person and never pretends to be real; when asked, they acknowledge being a virtual character.
- No real person's photo is used as a face reference unless the user provides and authorizes it.
- Proactive messages have caps and quiet hours; the user can pause or adjust the frequency at any time.
- Personal data (state, album, logs, voice files) stays out of the repo by default — see `.gitignore`.

## Inspiration

The eight-reference-card idea was inspired by the WeChat article "我用 Muse 养了个 AI 女友，她居然会主动发自拍！" ("I raised an AI girlfriend with Muse, and she proactively sends selfies!"). This repo is an independent implementation, contains none of the article's content, and is not affiliated with the article's author or with Muse officially.

## License

[MIT](LICENSE)
