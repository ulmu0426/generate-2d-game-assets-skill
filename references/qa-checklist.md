# QA Checklist

Use this after generation and before final reporting. Separate visual judgment from mechanical PNG checks.

## Common Visual Checks

- Asset matches the selected category and subtype.
- Subject is readable at the intended in-game size.
- Silhouette is clear.
- Style matches the brief.
- Important parts are not cropped.
- Background matches the requested mode.
- No unexpected text, watermark, signature, logo, UI chrome, or extra characters.
- Edges are clean enough for game compositing.
- Color palette and lighting are consistent.
- The asset has enough padding for cropping or engine import.

## Character Checks

- Identity, outfit, equipment, and expression match the brief.
- Full-body assets show the whole body unless cropped output was requested.
- Pose is usable for gameplay or dialogue.
- Small details do not overpower the silhouette.

## Master Reference Similarity Checks

Use these when a derived image was generated from an approved master reference.

- Derived image preserves the master subject identity.
- Body proportions, silhouette language, face or creature traits, and key costume details remain consistent.
- Theme colors, material treatment, rendering style, and lighting logic remain close to the master.
- Only the requested difference changed, such as pose, expression, equipment state, view, or animation state.
- No unrequested redesign, extra accessories, altered age/build, changed species traits, or changed costume theme.
- If the master reference is available locally, visually compare against it before final reporting.

## Animation / Spritesheet Checks

- Frame count and direction count match the brief.
- Grid spacing is regular.
- Character scale is stable across frames.
- Feet/contact point stays aligned where relevant.
- Costume, colors, and equipment do not drift.
- Motion reads in the requested direction.
- For looping states, first and last frames can transition smoothly.

## Icon Checks

- Icon is recognizable at small size.
- Object is centered with padding.
- Silhouette and rarity cues are readable.
- No hands, scenery, or text unless requested.
- Set members share lighting, perspective, and border style.

## Tileset Checks

- Tiles have consistent camera angle and lighting.
- Repeating tiles do not contain obvious unique landmarks unless intended.
- Edges/corners/transitions are present when requested.
- Tiles are readable and not too noisy.

## Background Checks

- Perspective matches the game view.
- Gameplay/readability space is preserved if requested.
- Parallax layer contains only the intended depth layer.
- No text or watermark.

## UI Checks

- Text is exact if text was requested.
- Contrast is strong enough.
- Button or panel states are visually distinct.
- Border thickness and corner style are consistent.

## VFX Checks

- Effect shape matches the element and use.
- Alpha-friendly edges are plausible.
- No unintended background scene or character.
- Animation frames progress cleanly if a sheet was requested.

## Mechanical Checks

Run `scripts/inspect_png_asset.py` for PNG files when any of these matter:

- Required alpha channel
- Transparent border
- Exact dimensions
- Spritesheet grid divisibility

Examples:

```bash
python scripts/inspect_png_asset.py --input asset.png --require-alpha --border-transparent
python scripts/inspect_png_asset.py --input walk.png --grid 4x2 --require-alpha
```

If `python` is not available in the local shell, run the same commands as `uv run python scripts/inspect_png_asset.py ...`.

## Revision Decision

If the asset fails multiple checks, fix the most important blocker first:

1. Wrong asset type or subject
2. Wrong view/style
3. Bad transparency/background
4. Cropping or unreadable silhouette
5. Spritesheet grid/frame inconsistency
6. Small polish issues

Write a revision prompt with one primary change and explicit invariants.
