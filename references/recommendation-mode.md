# Recommendation Mode

Use this when the user asks for `추천모드`, `추천대로`, `알아서 추천`, `대략적인 얘기만`, `recommend it`, `use recommended defaults`, or similar.

## Goal

Turn a rough asset request into a complete `Asset Brief` without asking non-blocking questionnaire questions. Recommendation mode is explicit user delegation for missing production and subject details.

## Minimum Seed

Proceed without questions when the request provides at least one usable creative seed:

- asset category or subtype
- subject, character, creature, item, prop, scene, UI element, or VFX idea
- game genre/context
- a user-provided brief, prompt draft, or reference role

If none of these exists, ask one compact seed question before recommending the rest.

## Fill Policy

- Fill every missing non-blocking field with a concrete recommendation.
- For required character fields, recommendation mode counts as user-approved default delegation.
- Prefer game-ready defaults already used by this skill: 2D anime fantasy RPG for character art, full-body three-quarter front view, 1024x1024 or 1024x1536 canvas, transparent/removable chroma-key background, no text, no watermark, no extra characters.
- Make recommendations specific to the user's seed. For example, a strong lion beastman should get a role, build, silhouette, eyes, palette, outfit, equipment, pose, and avoid list that fit that subject.
- Record every material recommended field under `Defaults applied` or `Defaults/Inferences`.
- Still show the completed `Asset Brief` for user approval before final prompts or image generation.

## True Blockers

Ask only when no safe recommendation exists:

- no usable subject/category/context seed at all
- user says a specific reference image is required but does not provide it
- exact engine import constraints are required but absent, such as mandatory sprite frame size or grid for a known pipeline
- destructive overwrite or replacement of existing project assets is requested without confirmation
- paid, credentialed, network, CLI fallback, or true native transparency path is required
- a choice is explicitly marked by the user as not to be inferred

## Character Recommendation Defaults

Use these as starting points and adapt them to the user's subject:

- `game_context`: fantasy action RPG or mobile collectible RPG, whichever better fits the request
- `use_in_game`: full-body character concept unless the user mentions sprite, portrait, bust, dialogue, cut-in, or animation
- `visual_style`: 2D anime fantasy RPG for stylized character assets; semi-realistic painted fantasy for grounded high-detail briefs
- `camera_view`: full-body three-quarter front view for concepts; side-view for platform/action sprites; bust for portraits
- `canvas_size`: 1024x1536 for full-body character concepts, 1024x1024 for icons or busts
- `background`: transparent or removable chroma-key unless the user asks for a scene
- `output_count`: one per distinct asset unless variants are requested
- `role_class`: choose a role that matches the subject's adjectives and game context
- `age_impression`: adult unless the user states otherwise
- `height_build_proportions`: choose clear proportions that support the silhouette and role
- `silhouette_keywords`: choose 2-4 readable shape keywords
- `head_face_fur_traits`: include mandatory species traits and one or two identity anchors
- `eyes_expression`: choose eye color/expression that supports personality and palette
- `personality_read`: choose one readable first-impression phrase
- `theme_colors`: choose 3-5 colors/materials with contrast
- `outfit_armor`: choose clothing/armor that communicates role and power level
- `weapons_equipment`: choose one signature weapon/tool when role implies it; otherwise use `none`
- `pose_action`: neutral character-sheet pose for concepts, battle-ready stance for combat-ready briefs
- `must_include`: full body, species traits, key outfit/equipment, tail/ears/wings/etc. when relevant
- `must_avoid`: no text, no watermark, no cropped limbs, no extra characters, no busy background

## Brief Confirmation Template

```text
추천모드로 누락된 설정을 채워 Asset Brief를 완성했습니다. 추천값은 `Defaults applied`에 표시했습니다.

Asset Brief
...

수정할 점이 있나요? 수정 내용을 적어주시거나, 없으면 "진행"이라고 답해주세요.
```
