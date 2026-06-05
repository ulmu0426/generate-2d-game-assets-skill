# Master Reference Workflow

Use this when the user wants multiple outputs for the same subject and similarity matters. Examples: pose variants, outfit variants, expression sets, combat state images, reference sheets, and same-character sprite source images.

## Apply When

- The request asks for multiple images or variants of the same subject.
- The user mentions consistency, similarity, reference image, same character, same item, derived images, variants, poses, expressions, or small shape differences.
- A spritesheet or animation request needs a stable character design before frame generation.

## Do Not Apply When

- The request is for one final image only.
- The request is for unrelated subjects that each need only one image.
- The user explicitly asks for independent visual exploration rather than consistency.

If there are multiple unrelated subjects and each subject has variants, run one independent master flow per subject.

## Flow

1. After `Asset Brief` approval, create a `Master Image Prompt`.
2. Create a derived prompt plan, but do not dispatch derived workers yet.
3. Dispatch one worker for the master prompt.
4. Show the resulting master image path to the user and ask for review:
   `메인 이미지가 기준으로 적합한가요? 수정할 점을 적어주시거나, 승인하려면 "진행"이라고 답해주세요.`
5. If the user requests changes, write a focused master revision prompt and dispatch the master worker again.
6. Repeat until the user approves the master image.
7. Record the approved image path as `Approved master reference`.
8. Dispatch derived image workers. Each derived prompt must reference the approved master and change only the requested difference.

## Master Image Prompt Pattern

```text
Create the master reference image for a game-ready 2D asset set.
Purpose: this image will be used as the visual source of truth for all derived variants.
Asset type: <category/subtype>
Subject: <identity and required subject details>
Style: <style>
Camera/view: <default view/framing for the set>
Pose/expression: <neutral or most representative pose>
Outfit/equipment: <canonical outfit/equipment>
Palette/materials: <canonical palette/materials>
Canvas/framing: <size/aspect/framing>
Background: <transparent/chroma-key/simple background>
Constraints: clean readable silhouette, stable proportions, no text, no watermark, no extra characters
Avoid: <avoid list>
```

## Derived Prompt Pattern

```text
Create one derived game-ready 2D asset using the approved master image as the identity, style, palette, silhouette, outfit, and proportion reference.
Approved master reference: <path or attached local image>
Change only: <pose/expression/equipment/view/state/etc.>
Keep unchanged: subject identity, body proportions, silhouette language, face/animal traits, key costume details, theme colors, rendering style, camera logic, and avoid-list constraints.
Output: <single image output requirement>
Background: <transparent/chroma-key/simple background>
Constraints: no text, no watermark, no extra characters, no unnecessary redesign
```

## Master Review Loop

- User approval words such as `진행`, `승인`, `좋음`, `이걸로`, or clear equivalent approval end the master loop.
- User change requests keep the workflow in the master loop.
- When revising, preserve accepted parts and change only the requested issue.
- Do not dispatch any derived image worker until the master image is approved.

## Records To Carry Forward

Include these fields in derived worker dispatches and final reports:

- `Approved master reference`: saved image path
- `Master prompt`: final prompt used for the approved master
- `Master attempts`: number of master worker attempts
- `Derived changes`: per-output change list
