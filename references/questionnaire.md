# Questionnaire

Use this to collect enough production data for a strong first generation. Ask only for fields that are missing or ambiguous, except when an asset-specific structured questionnaire marks a field as required for generation.

## Ask Strategy

- For broad requests, ask in this order: category, subtype, style/view, then output constraints.
- If the user provides a brief, spec sheet, character sheet, or prompt draft, parse it with `references/brief-intake-template.md` before asking menus or questionnaire questions.
- If the user requests recommendation mode (`추천모드`, `추천대로`, `알아서 추천`, `대략적인 얘기만`, or equivalent), read `references/recommendation-mode.md` and fill missing non-blocking fields with recommended defaults instead of asking questionnaire questions.
- For specific requests, skip known fields and ask only for missing critical details.
- For character assets, `references/character-questionnaire.json` is the source of truth. All fields with `required_for_generation: true` must be answered, clearly inferable from the user's request, or explicitly delegated to defaults before any `Asset Brief`, final prompt, or image generation.
- Keep each turn compact: ask at most 4 answer fields, group related questions, and provide defaults only where defaults are allowed.
- Use `references/question-turn-templates.md` for user-facing questionnaire turns.
- For choice questions, use `Q1`-`Q4` for answer fields and `A`-`D` for options. Do not number choices as separate questions.
- Show at most 4 visible choices per question, including `Custom`. If a menu has more choices, show the 3 most likely choices plus `Custom`.
- Do not list the entire remaining questionnaire when many fields are missing. Ask the next same-topic batch, wait for the user's answer, update filled fields, then continue.
- Do not combine unrelated required fields into one oversized question to bypass the 4-question limit.
- Do not ask intermediate choices for style, view, output, subject, palette, pose, or avoid-list fields already supplied by a user-provided brief.
- If the user says "custom," ask for a one-sentence custom description and continue with the closest matching category.
- If the user wants speed, ask only required fields and apply defaults.
- If the user wants recommendation mode, do not ask required fields one by one; treat missing required fields as delegated to recommended defaults unless `recommendation-mode.md` marks them as true blockers.
- If the user wants control, ask the advanced fields below.

## Universal Fields

Required unless already known:

- Asset category and subtype
- Game genre or context
- Where the asset will be used in the game
- Camera/view: side-view, top-down, isometric, front, 3/4, UI icon, full scene
- Visual style: anime, pixel art, painterly, cartoon, semi-realistic, realistic, dark fantasy, cute/chibi, custom
- Canvas or target size
- Background: transparent, chroma-key, simple backdrop, full background
- Must include
- Must avoid

Advanced:

- Color palette or mood
- Silhouette keywords
- Material/texture notes
- Rarity or power level
- Outline style
- Lighting/shadow policy
- Exact output count
- Reference image role: style reference, character identity reference, pose reference, item reference
- File/use constraints: PNG, square icon, spritesheet grid, no text, no watermark

## Useful Defaults

- Character concept: 1024x1024, transparent/chroma-key background, 3/4 view, full-body, no text, no watermark.
- Pixel character: 64x64 preview target, simple readable silhouette, limited palette, transparent/chroma-key background.
- Icon: 1024x1024 generation target, centered object, transparent/chroma-key background, readable at 64x64.
- Tileset: 1024x1024 concept sheet unless a tile size/grid is specified.
- Spritesheet: ask for frame count and grid; do not guess if exact engine import matters.
- VFX: transparent/chroma-key background, centered effect, no character unless requested.

## Character Questions

Use `character-questionnaire.json` for the complete required question set. The short list below is only a human-readable summary.

Do not treat a character request as generation-ready when it only provides species, gender, role-adjacent adjectives, or broad attractiveness/power terms. For example, "strong lion beastman male" and "beautiful cat beastwoman female" still require role/class, height/build, silhouette, facial traits, eyes/expression, personality, theme colors, outfit, equipment, pose, required inclusions, avoid list, and production constraints.

Ask, per character:

- Character role: hero, mage, warrior, rogue, healer, villager, boss, custom
- Species/anatomy traits and gender presentation
- Height, build, body proportions, and age impression
- Silhouette keywords
- Head, face, fur, ears, mane, tail, or other animal traits
- Eye color, eye shape, and expression
- Outfit and equipment
- Personality or expression
- Pose
- View direction
- Full body, bust, portrait, or sprite
- Weapons, accessories, props, theme colors, mandatory details, and avoid list

Avoid unless user asks:

- Complex background
- Multiple characters in one asset
- In-image text
- Cropped limbs for full-body sprites

## Animation / Spritesheet Questions

Ask:

- Base subject or reference
- Animation state names
- Frame count per state
- Direction count: 1, 2, 4, 8, custom
- Grid: columns x rows
- Looping or non-looping
- Sprite size per frame if known
- Whether each frame should be equally spaced

Default guidance:

- For walk cycles, prefer 4 or 8 frames per direction.
- For idle, prefer 4 frames.
- For attack, prefer 4 to 6 frames.
- For VFX, prefer 6 to 12 frames.

## Item / Equipment Questions

Ask:

- Item type
- Rarity/power level
- Material
- Shape language
- Magic or ordinary
- Icon size/use
- Border/frame needed or no frame
- Set consistency if generating multiple icons

## Tileset / Terrain Questions

Ask:

- Game view: top-down, side-view platformer, isometric
- Tile size if known
- Terrain type
- Need seamless repeat?
- Need corners/edges/transitions?
- Need props included or tiles only?
- Palette and lighting
- Engine constraints if any

## Background / Parallax Questions

Ask:

- Scene location
- View/camera
- Time of day
- Mood
- Layer type: foreground, midground, far background, full background
- Need empty gameplay space?
- Target aspect ratio

## UI / HUD Questions

Ask:

- UI element type
- Game genre and UI mood
- Size or aspect ratio
- States: normal, hover, pressed, disabled, selected
- Text or no text
- Frame/border style
- Color-coding rules

## VFX Questions

Ask:

- Element: fire, ice, lightning, poison, heal, holy, dark, custom
- Effect type: projectile, impact, aura, explosion, slash, particle loop
- Frame count
- Looping or one-shot
- Direction
- Transparency requirement
- Intensity and color palette
