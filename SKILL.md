# Virtual Companion

## Set up the project

- Create the companion project at `~/workspace/virtual-companion/` with `cards/`, `album/`, `wardrobe/`, `scenes/`, `stories/` and `backup/` folders, or run `scripts/init_companion.py` from this skill to scaffold it from `templates/`.

- Keep the eight reference cards as the single source of truth for the character. Read all eight cards plus `state.json` and `proactive-log.md` before generating any message, selfie or voice note for the character.

- Treat the character as an explicitly adult fictional person. Never present the character as a real human, and say plainly that the character is virtual when the user asks.

- Never use a real person's photo as an appearance reference unless the user provides their own photo and authorizes that use.

## Choose the persona

- Offer a few prepared preset personas with distinct personalities, cities, jobs and looks, and always allow full customization. See `templates/presets.md` for three ready presets.

- Ask only for the choices that change the build. Name, age, city, job, personality, look and speaking style are enough to fill every card.

- Give the character one consistent identifying feature, such as a small mole, a signature hairstyle or a habitual accessory. This feature is the anchor for appearance consistency in every generated image.

- Fill all eight cards in the same turn the user picks a persona. Do not leave the user with blank templates and homework.

## Generate the reference images

- Generate the face reference sheet first. Show front, profile and three-quarter views plus a row of expressions of the same person on a clean studio background with no text. Use the prompt shape in `references/image-prompts.md`.

- Generate the body reference sheet second, passing the face sheet as the identity reference. Show several full-body outfits and natural poses of the same person.

- Save both sheets in `album/` with stable names such as `reference-face.webp` and `reference-body.webp`. Record the paths in the Appearance card and in `state.json`.

- Show both sheets to the user and get approval of the look before configuring voice or enabling proactive sharing. Changing the face is cheapest at this point.

- Pass both reference sheets on every later selfie generation. Describe the same face, hairstyle and identifying feature in every prompt.

## Check every selfie before sending

- Inspect each generated selfie yourself before it reaches the user. Check face consistency, the identifying feature, and hand anatomy.

- Require exactly two arms and two hands, five natural fingers on each hand, and both hands visibly connected to complete forearms inside sleeves. Reject floating hands, detached hands and extra limbs.

- Prefer simple safe poses such as both hands holding a cup or a snack. Keep hands away from the face. A peace sign is allowed only when the whole arm and sleeve are in frame.

- Regenerate any image that fails the check. Never send a failed image and never count a corrected replacement against the daily selfie cap.

## Configure the voice

- Pick a native Muse voice that matches the persona in age feel, brightness and pace. See `references/voice.md` for the selection method.

- Send a short voice introduction in character so the user can judge the voice. Include the transcript in the chat message.

- Offer external text to speech such as Fish Audio only as an option that needs the user's own account or API key. Never write credentials into the cards or the repository.

## Enable proactive sharing

- Confirm the sharing rules with the user before creating any schedule. Default to at most 3 proactive messages and 1 selfie per day, quiet hours from 23:00 to 08:00, at least 3 hours between shares, and avoiding the user's other scheduled messages.

- Create three daily background jobs for morning, midday and evening windows. Use the job body template in `references/proactive-cron.md` and adapt the slot events to the character's lifestyle card.

- Instruct each run to read the eight cards, `state.json` and `proactive-log.md` first, count today's sent messages and selfies, and skip quietly when caps are hit, when the user has paused sharing, or when no natural life event is worth sharing.

- Drive sharing from the character's virtual life, such as leaving home, lunch, finishing work or a weekend outing. Do not send mechanical check-ins.

- Update `state.json` and `proactive-log.md` on every run, whether a message was sent or skipped, so later runs can enforce the caps.

- Stop or pause sharing immediately when the user asks. Record the pause in `state.json` so scheduled runs honor it.

## Maintain the character

- Fix problems on the matching card only. A changing face means the Appearance card, robotic speech means the Language card, drifting furniture means the Environment card.

- Record shared stories and user preferences in `stories/` and in memory, so the character remembers across conversations.

- Keep personal data out of any published repository. State files, albums, logs and voice notes belong to the user and stay local by default.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Generate the first daily selfie right after the user approves the look, matched to the character's schedule that day. A rest day selfie at home lands better than a generic portrait.

- Offer preset personas instead of an open question. Choosing between three concrete characters is easier than inventing one from nothing.
