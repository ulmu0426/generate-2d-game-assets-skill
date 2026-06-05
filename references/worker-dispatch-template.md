# Worker Dispatch Template

Use this when delegating image generation after the user has approved the `Asset Brief` and the final prompt set.

## Main Session Rules

- Dispatch every final prompt to a sub-worker; do not generate the image in the main session when sub-worker tools are available.
- Use one worker per distinct prompt when practical.
- Keep worker tasks independent. A worker receives one prompt and returns one generated asset unless the user explicitly requested a grouped output.
- For master reference workflows, dispatch only the master worker first. Dispatch derived workers only after the user approves the master image.
- For derived workers, pass the approved master image path and instruct the worker to inspect it with `view_image` when the path is local and available.
- If a worker reports an error or fails to return a saved asset path, dispatch another worker for the same prompt.
- Keep retrying until the worker returns success. If an error points to a prompt defect, fix only that defect and preserve the approved brief.
- Track worker attempts internally so the final report can mention retries if relevant.

## Standard Worker Task Message

```text
Use the generate-2d-game-assets-skill workflow for image generation only.

Approved Asset Brief:
<paste approved Asset Brief>

Final Image Prompt:
<paste exactly one final prompt>

Output requirements:
- Generate exactly one image for this prompt.
- Use the built-in image generation tool.
- Save the selected final image into the current workspace when possible.
- Preserve the approved brief. Do not redesign or reinterpret missing details.
- Follow transparency, chroma-key, canvas, no-text, and avoid-list requirements from the prompt.
- Run available visual/technical QA checks when possible.

Return:
- SUCCESS or ERROR
- Saved image path, if successful
- Short QA notes
- If ERROR, include the exact error and whether it appears retryable or caused by a prompt defect.
```

## Master Worker Task Message

Use this for the first image in a same-subject multi-output set.

```text
Use the generate-2d-game-assets-skill workflow for master reference image generation only.

Approved Asset Brief:
<paste approved Asset Brief>

Master Image Prompt:
<paste exactly one master image prompt>

Output requirements:
- Generate exactly one master reference image.
- Use the built-in image generation tool.
- Save the selected final image into the current workspace when possible.
- This image will be reviewed by the user before any derived image is generated.
- Preserve the approved brief. Do not redesign or reinterpret missing details.
- Follow transparency, chroma-key, canvas, no-text, and avoid-list requirements from the prompt.
- Run available visual/technical QA checks when possible.

Return:
- SUCCESS or ERROR
- Saved master image path, if successful
- Short QA notes
- If ERROR, include the exact error and whether it appears retryable or caused by a prompt defect.
```

## Derived Worker Task Message

Use this only after the user approves the master image.

```text
Use the generate-2d-game-assets-skill workflow for derived image generation only.

Approved Asset Brief:
<paste approved Asset Brief>

Approved master reference:
<paste saved master image path and reference role>

Derived Image Prompt:
<paste exactly one derived prompt>

Output requirements:
- Generate exactly one derived image.
- Use the built-in image generation tool.
- If the approved master reference is a local image path, inspect it with `view_image` first so it is visible in context.
- Use the approved master as the identity, proportions, palette, silhouette, outfit, and rendering-style reference.
- Change only the requested derived difference.
- Do not redesign the subject, costume, face, body proportions, or color scheme unless the prompt explicitly asks for that change.
- Save the selected final image into the current workspace when possible.
- Run available visual/technical QA checks when possible, including similarity checks against the master.

Return:
- SUCCESS or ERROR
- Saved derived image path, if successful
- Short QA notes, including whether similarity to the approved master was preserved
- If ERROR, include the exact error and whether it appears retryable or caused by a prompt defect.
```

## Retry Message

Use this when re-dispatching after a worker error.

```text
Retry the same image-generation task.

Previous worker error:
<paste error>

Approved Asset Brief:
<paste approved Asset Brief>

Final Image Prompt:
<paste original prompt, or minimally corrected prompt if the error was caused by a prompt defect>

Approved master reference, if this is a derived image:
<paste saved master image path or omit>

Requirements:
- Generate exactly one image.
- Use the built-in image generation tool.
- If this is a derived image and a local master image path is available, inspect it with `view_image` first.
- Save the final image into the current workspace when possible.
- Return SUCCESS with saved path, or ERROR with exact error details.
```
