# Brief Intake Template

Use this when the user provides an asset brief, character sheet, spec sheet, structured requirements, or prompt draft.

## Intake Rules

- Treat the provided brief as the primary source of truth.
- Do not restart menus or questionnaires for fields already present in the brief.
- Extract every usable detail into the standard `Asset Brief` format.
- Preserve user wording for identity, costume, palette, pose, constraints, and avoid-list details.
- If a field is not stated but is clearly implied, record it as `Inferred from brief`.
- If a required field is missing and not clearly implied, ask only that missing field.
- If recommendation mode is active, fill missing non-blocking fields from `recommendation-mode.md` instead of asking, then show the interpreted brief for approval.
- Ask at most 4 missing critical fields at a time using the `Q1`-`Q4` format from `question-turn-templates.md`.

## Readiness Decision

Classify the parsed brief before asking questions:

- `Ready`: asset type/use, subject, style, view/framing, output/background constraints, required content, and avoid-list are present or explicitly delegated to defaults.
- `Needs small clarification`: 1-4 critical fields are missing, but the brief is otherwise usable.
- `Incomplete`: more than 4 critical fields are missing, or the asset category/use is unclear.

For character briefs, required character details can be satisfied by the user's supplied prose. Do not require the user to re-answer the JSON questionnaire field-by-field when the brief already covers the same information.

## Confirmation Template

```text
제공해주신 브리프를 아래처럼 해석했습니다.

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
- Master/reference plan:
- Palette/materials:
- Avoid:
- References:
- Output count:
- Defaults/Inferences:

이 브리프로 프롬프트를 작성할까요?
- 진행: 이 브리프로 프롬프트 작성
- 수정: 바꿀 내용을 적어주세요
```

## Small Clarification Template

```text
브리프는 대부분 충분합니다. 프롬프트 작성 전에 빠진 핵심 정보만 확인하겠습니다.

Q1. <missing critical field>: <free input or A-D choices>
Q2. <missing critical field>: <free input or A-D choices>
Q3. <missing critical field>: <free input or A-D choices>
Q4. <missing critical field>: <free input or A-D choices>
```

Omit unused question labels when fewer than 4 fields are missing.
