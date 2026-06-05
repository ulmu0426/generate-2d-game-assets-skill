---
name: generate-2d-game-assets-skill
description: Create game-ready 2D raster assets through a guided asset-selection interview, asset brief, image prompt, generation, and QA loop. Use when Codex needs to generate or refine 2D game images such as characters, sprites, animation frames, spritesheets, monsters, items, weapons, props, tilesets, backgrounds, UI/HUD icons, VFX sprites, portraits, emotes, transparent PNGs, or prompt-only briefs for game art production.
---

# Generate 2D Game Assets

Guide users from a broad game-art request to a production-ready asset brief, final image prompt, generated image, and focused revision prompt. Optimize for getting usable 2D game assets in few attempts.

## Core Rules

- Use the user's language for menus, questions, briefs, and final reports.
- If the request is broad, present a compact `A`-`D` asset menu before generating anything.
- If the user provides an asset brief, character sheet, spec sheet, prompt draft, or structured requirements, parse that first and skip menus/questions for fields already covered by the brief.
- If the user asks for recommendation mode (`추천모드`, `추천대로`, `알아서 추천`, `대략적인 얘기만`, `recommend it`, or equivalent), fill missing production and subject fields with concrete recommended defaults instead of asking non-blocking questions.
- Treat a request as generation-ready only when the asset type, production use, output constraints, and all required subject details for that asset type are known.
- For character assets, never treat species, gender, and a few adjectives as enough detail. Before generating, read `references/character-questionnaire.json` and collect every `required_for_generation` field for each distinct character unless the user already provided it.
- Do not invent required character details such as role/class, height/build, silhouette, eyes, theme colors, outfit, equipment, pose, or personality unless recommendation mode is active or the user explicitly delegates defaults. Record every recommended or delegated required field in the brief.
- Ask at most 4 answer fields in one assistant turn. Keep those questions within the same topic group whenever possible, and continue the questionnaire over multiple turns.
- Before asking grouped questions, read `references/question-turn-templates.md` and follow its `Q1`-`Q4` question format.
- For multiple-choice questions, show at most 4 visible choices including `Custom`. Use option letters (`A`, `B`, `C`, `D`) instead of numbered options.
- Do not number choices as if they are more questions. Never produce mixed numbering like `1. question`, `2. option`, `3. option`.
- Do not bypass the 4-question limit by combining many unrelated required fields into one compound question.
- Always include a `Custom` option in every menu.
- Prefer multiple-choice options for style, asset type, camera/view, and output format; use short free-form questions for story, must-have details, and custom choices.
- Do not force every optional field. Use sensible defaults and state them in the brief when the user leaves fields blank.
- Always produce an `Asset Brief` before the final prompt, then ask the user whether anything should be changed.
- Do not write the `Final Image Prompt` until the user approves the `Asset Brief` and explicitly says to proceed.
- Always produce a `Final Image Prompt` before using image generation.
- If the user asks for prompt-only output, stop after the prompt and do not generate.
- If the user asks to create the asset, or the request naturally implies generation, delegate image generation to one or more sub-workers after prompt approval. The main session should not call `image_gen` directly when sub-worker tools are available.
- For multi-output requests that need high similarity for the same subject, use the master reference flow: generate one main image first, get user approval, then generate derived images from that approved master reference.
- Do not ask the user to choose the master flow style by default. The default is single-master regeneration: one master image is regenerated or revised until approved, then derived images are generated.
- For transparent assets, follow the installed `imagegen` skill's built-in-first chroma-key workflow when available; otherwise prompt for a flat removable chroma-key background and validate transparency after local removal.
- For spritesheets, ask for or choose a grid before generation and validate dimensions with `scripts/inspect_png_asset.py` when a PNG file is available.
- Iterate with one targeted change at a time: diagnose the most important defect, write a revision prompt that preserves working parts, then re-check.

## Workflow

1. Classify the request.
   - Read `references/asset-taxonomy.md` when the asset category or subtype is unclear.
   - Use the top-level menu for broad requests such as "make a game asset" or "create a character."
   - If the user provided a brief/spec instead of a broad request, read `references/brief-intake-template.md`, parse it into the `Asset Brief` format, and skip category/subtype menus unless the brief itself is ambiguous.
2. Collect production data.
   - Read `references/questionnaire.md`.
   - Read `references/question-turn-templates.md` before asking any grouped questionnaire turn.
   - For character assets, also read `references/character-questionnaire.json` and use it as the source of truth for required questions.
   - If recommendation mode is active, read `references/recommendation-mode.md`, fill all missing non-blocking fields with recommended defaults, and skip the questionnaire turn unless a true blocker remains.
   - For user-provided briefs, ask only missing critical fields that block prompt generation. Do not ask intermediate choice questions for fields already stated or clearly implied by the brief.
   - Ask the questionnaire in compact groups of at most 4 answer fields per turn. Use the batching and display policy from `character-questionnaire.json` when present.
   - For multiple characters, ask shared production questions once, then ask per-character questions separately without exceeding 4 total questions in the turn.
   - After each user reply, update the known fields, skip anything the user already answered incidentally, then ask the next missing same-topic batch.
   - Do not advance to the `Asset Brief`, final prompt, or image generation while any required generation field is missing.
   - Use defaults only for unanswered non-critical fields, for required fields the user explicitly delegates to defaults, or for missing fields filled through recommendation mode.
3. Create and approve the `Asset Brief`.
   - Include the selected category, subtype, game context, view, style, size, background, content requirements, avoid list, and output count.
   - For animation, include state names, direction count, frame count, loop behavior, and sheet grid.
   - For characters, include one completed character sheet per distinct character and list any user-approved defaults.
   - Show the `Asset Brief` to the user before writing any final prompt.
   - Ask whether anything should be changed. If the user requests changes, update the brief, show the revised brief, and ask again. Repeat until the user confirms no changes and says to proceed.
4. Create the `Final Image Prompt` only after brief approval.
   - Read `references/prompt-recipes.md` for the selected asset type.
   - Write one prompt per distinct asset or variant. Do not merge unrelated assets into one crowded prompt.
   - If the request contains multiple outputs for the same subject, read `references/master-reference-workflow.md` and create a master prompt plus derived prompt plan instead of independent prompts.
   - Show the written prompt set before dispatching generation workers.
5. Generate or return prompt-only output.
   - If prompt-only output was requested, stop after the approved prompt set.
   - If the master reference flow applies, complete the master image approval loop before dispatching any derived image workers.
   - Read `references/worker-dispatch-template.md` before dispatching sub-workers.
   - Otherwise, dispatch every final prompt to a sub-worker. Use one worker per prompt when practical, or a bounded worker batch when many variants exist.
   - Each worker must use the built-in `image_gen` tool to generate its assigned image and save project-bound assets into the current workspace instead of leaving them only under a default generated-images location.
   - If a worker returns an error, re-dispatch that prompt to a worker and continue until the prompt succeeds. If the error identifies a prompt defect, correct only that defect while preserving the approved brief before re-dispatching.
   - Do not silently switch to main-session generation unless sub-worker tools are unavailable; if they are unavailable, report the blocker and ask how to proceed.
6. QA the result.
   - Read `references/qa-checklist.md`.
   - Inspect visually for game-readiness and run `scripts/inspect_png_asset.py` for mechanical PNG checks when possible.
7. Report results.
   - Include the chosen asset type, short brief, final prompt, saved path, and next revision prompt if improvement is needed.

## Asset Brief Format

```text
Asset Brief
- Category:
- Subtype:
- Game context:
- Use in game:
- Camera/view:
- Style:
- Canvas/size:
- Background:
- Required content:
- Animation/sheet details:
- Master/reference plan:
- Palette/materials:
- Avoid:
- References:
- Output count:
- Defaults applied:
```

Omit fields that do not apply, but keep `Category`, `Subtype`, `Use in game`, `Style`, `Canvas/size`, `Background`, and `Avoid` unless truly unknown.

## Asset Brief Approval Loop

After all required questionnaire fields are filled, present the `Asset Brief` and stop for confirmation.

- Ask a concise confirmation question such as: `수정할 점이 있나요? 수정 내용을 적어주시거나, 없으면 "진행"이라고 답해주세요.`
- If the user asks for changes, update only the affected fields, regenerate the complete brief, and ask for confirmation again.
- Repeat the loop until the user approves the brief and clearly asks to proceed.
- Do not create the final prompt, dispatch workers, or generate images while the brief is still under review.

## User-Provided Brief Intake

When the user supplies a brief, character sheet, spec, or detailed requirements:

- Read `references/brief-intake-template.md`.
- Parse the provided text into the normal `Asset Brief` fields instead of restarting the full questionnaire.
- Classify the brief as one of:
  - `Ready`: required prompt fields are present or explicitly delegated to defaults.
  - `Needs small clarification`: 1-4 critical fields are missing.
  - `Incomplete`: more than 4 critical fields are missing or the asset type/use is unclear.
- For `Ready`, show the interpreted `Asset Brief` and ask whether to generate prompts from that brief or revise it.
- For `Needs small clarification`, ask only the missing critical fields using `Q1`-`Q4`, then show the interpreted brief for approval.
- For `Incomplete`, explain that the provided brief is not enough for prompt generation and continue with the normal compact questionnaire from the most relevant missing group.
- Do not ask style, view, size, background, role, outfit, color, pose, or avoid-list questions again if the user already supplied those details in the brief.
- If the user says the brief is final and asks to proceed, still show the interpreted `Asset Brief` once for approval unless they explicitly requested prompt-only conversion without review.

## Recommendation Mode

Recommendation mode lets a user provide only rough creative direction and have the skill choose the remaining production details.

- Activate it when the user says `추천모드`, `추천대로`, `알아서 추천`, `대략적인 얘기만`, `recommend it`, `use recommended defaults`, or equivalent.
- Read `references/recommendation-mode.md`.
- Treat recommendation mode as explicit delegation for every missing `required_for_generation` field that can be safely chosen.
- Fill missing fields with concrete, production-ready recommendations; do not leave vague placeholders such as "fantasy style" or "cool outfit".
- Ask the user only for a true blocker: no usable subject/category seed at all, required reference image not supplied, explicit engine-import values that cannot be safely chosen, credentialed/paid/CLI fallback paths, destructive overwrite, or a user-marked non-inferable choice.
- Produce the completed `Asset Brief` and mark recommended fields in `Defaults applied` or `Defaults/Inferences`.
- Stop at the normal `Asset Brief` approval loop. Do not generate prompts or images until the user approves the recommended brief.

## Prompt Dispatch Worker Flow

After the approved brief is converted into final prompts:

- Treat each distinct prompt as a worker task with a single output image unless the user requested a different batching plan.
- If `references/master-reference-workflow.md` applies, dispatch only the master prompt first. Do not dispatch derived prompt workers until the user approves the generated master image.
- Use the available multi-agent/sub-agent tool to spawn workers. If a tool is named `spawn_agent`, use it for each worker task.
- Give each worker the approved brief, exactly one final prompt, output path/name guidance, transparency/background requirements, and QA expectations.
- Use `references/worker-dispatch-template.md` for the worker task message.
- Instruct each worker to use `image_gen`, save the generated asset into the workspace when possible, run available QA checks, and return the saved path plus any errors.
- If a worker returns an error instead of a usable image, invoke a worker again for the same prompt. Retry until the worker returns success.
- If repeated errors are caused by a correctable prompt issue, adjust only the minimal prompt detail needed to remove the error, keep the approved brief intact, and re-dispatch.
- Final reporting is done by the main session after all workers succeed.

## Master Reference Flow

Use this for multi-output requests where the same subject must remain highly similar across variants, poses, frames, equipment states, expression sets, or related sprites.

- Read `references/master-reference-workflow.md`.
- Apply only to same-subject multi-output sets. Do not share one master across unrelated characters, items, or monsters.
- For unrelated subjects with their own variants, run one master approval loop per subject.
- Generate exactly one master image first by worker dispatch.
- Show the generated master image or saved path to the user for review.
- If the user requests changes, regenerate or revise only the master image. Do not generate derived images yet.
- When the user approves the master image, record it as the approved master reference and dispatch derived prompts with that image path/reference role.

## Character Specificity Gate

Character requests often sound specific while still leaving too much room for arbitrary generation. A request like "strong lion beastman male and beautiful cat beastwoman female" identifies two subjects, but it is not generation-ready because it omits role/class, build, silhouette, facial traits, eyes, theme colors, costume, equipment, pose, and output constraints.

For each distinct character:

- Use `references/character-questionnaire.json` to determine which fields are already answered and which are still missing.
- Ask all missing `required_for_generation` fields before writing the final prompt, but collect them through multiple turns when more than 4 fields are missing.
- In recommendation mode, missing required character fields are filled from `references/recommendation-mode.md` instead of being asked one by one, unless a true blocker remains.
- In each question turn, ask only the next missing same-topic batch. Do not dump the full remaining questionnaire.
- Format each question turn with `references/question-turn-templates.md`. Use `Q1`-`Q4` for answer fields and `A`-`D` for choices.
- Allow the user to answer "default" or "you choose" for any required field, but treat that as explicit delegation and show the chosen default in `Defaults applied`.
- Do not merge multiple characters into one generated image unless the user explicitly requests a duo/group composition. Generate or prompt one asset per character by default.

## Menu Behavior

- For broad requests, use top-level categories from `references/asset-taxonomy.md`, but do not dump a long menu. Show up to 3 likely choices plus `Custom`, and let the user type an unseen category if needed.
- After the user chooses a category, show that category's subtype choices with the same compact rule: up to 3 likely choices plus `Custom`.
- If the user chooses `Custom`, ask for a one-sentence description and map it to the closest workflow while preserving the custom label in the brief.
- If the user gives an option letter or a direct value, confirm the selected label in the next brief instead of asking them to restate it.
- If the UI provides a structured multiple-choice input tool, use it; otherwise use the `Q1`-`Q4` and `A`-`D` format from `references/question-turn-templates.md`.

## Resource Map

- `references/asset-taxonomy.md`: category and subtype menus.
- `references/brief-intake-template.md`: parse and confirm user-provided briefs before prompt generation.
- `references/recommendation-mode.md`: fill missing asset and character fields with recommended defaults when the user requests recommendation mode.
- `references/questionnaire.md`: common and asset-specific advanced questions.
- `references/question-turn-templates.md`: compact user-facing templates for questionnaire turns.
- `references/character-questionnaire.json`: required character-generation questionnaire and generation gate.
- `references/prompt-recipes.md`: prompt scaffolds and generation recipes.
- `references/master-reference-workflow.md`: approved master image workflow for high-similarity multi-output asset sets.
- `references/worker-dispatch-template.md`: sub-worker prompt and retry reporting template for image generation.
- `references/qa-checklist.md`: visual and technical acceptance checks.
- `scripts/inspect_png_asset.py`: PNG dimension, alpha, transparent-border, and spritesheet-grid checks.

Run scripts with `python` in normal Python environments. If `python` resolves to a Windows Store stub or is unavailable, use `uv run python` instead.
