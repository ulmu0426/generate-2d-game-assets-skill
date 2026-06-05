# Prompt Recipes

Build prompts from the asset brief. Keep prompts concrete, production-oriented, and free of extra story details that the user did not request.

## Shared Prompt Structure

```text
Create a game-ready 2D asset.
Asset type: <category and subtype>
Game context: <genre/use>
Subject: <main subject>
Style: <visual style>
Camera/view: <side-view/top-down/isometric/front/3-4/UI icon>
Canvas/framing: <size/aspect/framing>
Background: <transparent/chroma-key/simple/full scene>
Required details: <must include>
Animation/sheet details: <state, frames, directions, grid>
Palette/materials: <color, texture, material>
Constraints: <technical requirements>
Avoid: no text, no watermark, no logo, no extra characters, no cropped important parts, <user avoid list>
```

## Master Reference Set

Use this when the approved brief requires multiple same-subject outputs or variants with high similarity. Create one master prompt first, then derived prompts only after the master image is approved.

Master prompt:

```text
Create the master reference image for a game-ready 2D asset set.
Purpose: this image is the visual source of truth for all derived variants.
Asset type: <category and subtype>
Game context: <genre/use>
Subject: <canonical subject identity and required details>
Style: <visual style>
Camera/view: <representative view>
Pose/expression: <neutral or representative pose and expression>
Outfit/equipment: <canonical outfit, equipment, accessories>
Silhouette: <canonical silhouette keywords>
Canvas/framing: <size/aspect/framing>
Background: <transparent/chroma-key/simple/full scene>
Palette/materials: <canonical palette, materials, texture notes>
Constraints: stable proportions, clean readable silhouette, no text, no watermark, no extra characters
Avoid: <user avoid list>
```

Derived prompt:

```text
Create one derived game-ready 2D asset using the approved master image as the identity, style, proportions, silhouette, palette, and outfit reference.
Approved master reference: <path or attached image>
Change only: <requested variant difference>
Keep unchanged: subject identity, face/animal traits, body proportions, silhouette language, theme colors, key costume details, equipment design unless changed, rendering style, and avoid-list constraints.
Camera/view: <derived view, or same as master if unchanged>
Canvas/framing: <size/aspect/framing>
Background: <transparent/chroma-key/simple/full scene>
Constraints: no text, no watermark, no extra characters, no unnecessary redesign, preserve master-image consistency
Avoid: <user avoid list>
```

## Character / Playable Character

Use only details from the completed character brief. Do not add unasked role/class, height/build, outfit, equipment, colors, facial traits, or pose details just to make the prompt richer; ask the missing required character questions first unless the user explicitly delegated those fields to defaults or recommendation mode filled them and the user approved the brief.

```text
Create a game-ready 2D character asset.
Subject: <role and character description>
Style: <anime/pixel/cartoon/painterly/etc.>
Camera/view: <view>
Pose/expression: <pose and emotion>
Outfit/equipment: <clothing, weapon, accessories>
Silhouette: clear readable silhouette for gameplay use
Canvas/framing: full body with padding, centered composition
Background: <transparent or flat chroma-key>
Constraints: consistent proportions, clean edges, no text, no watermark, no extra characters
Avoid: busy background, cropped limbs, unreadable small details
```

## Pixel / Dot Character

```text
Create a pixel-art character sprite concept for a game.
Subject: <role and details>
Style: clean pixel art, limited palette, readable silhouette, crisp shapes
Camera/view: <side/top-down/3-4/front>
Canvas/framing: centered sprite with transparent or flat chroma-key background
Details: <outfit, weapon, colors>
Constraints: no anti-realistic painterly rendering, no text, no watermark, no complex background
Avoid: tiny noisy details that will not read at small size
```

## Animation Frames / Spritesheet

```text
Create a game-ready 2D spritesheet.
Subject: <character/creature/effect>
Style: <style>
Animation states: <state names>
Frame count: <frames per state>
Directions: <direction count and direction labels>
Grid: <columns x rows>, evenly spaced frames
Camera/view: <view>
Background: <transparent or flat chroma-key>
Constraints: consistent character proportions across all frames, stable camera, aligned feet/contact point, no text, no watermark
Avoid: changing costume, changing scale, cropped frames, irregular spacing
```

## Item / Weapon / Equipment Icon

```text
Create a game-ready 2D inventory icon.
Subject: <item>
Style: <style>
Rarity/power: <rarity or mood>
Materials: <metal, cloth, gem, wood, etc.>
Canvas/framing: centered object, readable at small icon size, generous padding
Background: <transparent or flat chroma-key>
Constraints: strong silhouette, clean edge, no text, no watermark
Avoid: hands holding the item, complex scenery, tiny unreadable engravings
```

## Prop / Interactive Object

```text
Create a game-ready 2D prop asset.
Subject: <object>
Use in game: <interactive/static/breakable/etc.>
Style: <style>
Camera/view: <view>
State: <closed/open/active/damaged/etc.>
Canvas/framing: centered, full object visible
Background: <transparent or flat chroma-key>
Constraints: clear gameplay silhouette, no text, no watermark
Avoid: cropped object, unnecessary environment
```

## Tileset / Terrain

```text
Create a 2D game tileset concept.
Terrain: <terrain type>
Game view: <top-down/side-view/isometric>
Tile behavior: <seamless/edge/corner/transitions/autotile>
Style: <style>
Palette: <palette>
Canvas/framing: organized tile sheet, clear separation between tile variants
Constraints: repeat-friendly shapes, consistent lighting direction, no text, no watermark
Avoid: perspective mismatch, noisy details, unique landmarks repeated in every tile
```

## Background / Parallax Layer

```text
Create a 2D game background asset.
Scene: <location>
Layer/use: <full background/foreground/midground/far layer/menu background>
Style: <style>
Camera/view: <view>
Mood/time: <mood and time of day>
Composition: leave usable gameplay/readability space where needed
Constraints: no text, no watermark, consistent perspective
Avoid: foreground clutter unless requested, overly dark unreadable areas
```

## UI / HUD / Icon / Button

```text
Create a 2D game UI asset.
Element type: <button/icon/bar/panel/etc.>
Game context: <genre and UI mood>
Style: <style>
States: <normal/hover/pressed/disabled/selected if needed>
Canvas/framing: clean centered UI element, readable at target size
Text: <exact text or "no text">
Constraints: crisp edges, strong contrast, no watermark
Avoid: illegible text, inconsistent border thickness, decorative clutter
```

## VFX / Magic / Particle Sprite

```text
Create a 2D game VFX sprite asset.
Effect: <element and effect type>
Use in game: <projectile/impact/aura/explosion/slash/loop>
Style: <style>
Frame count/grid: <if animation>
Background: transparent or flat chroma-key
Palette: <colors>
Constraints: centered effect, clean alpha-friendly edges, no text, no watermark, no character unless requested
Avoid: smoky background haze that cannot be separated, full scene composition
```

## Revision Prompt Pattern

```text
Revise the previous asset while preserving <working parts>.
Change only: <single issue to fix>.
Keep unchanged: <style, subject identity, view, colors, proportions, grid>.
Constraints: no text, no watermark, no extra elements.
```
