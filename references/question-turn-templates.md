# Question Turn Templates

Use these templates whenever asking questionnaire questions. Keep the user's language.

## Hard Display Rules

- Ask at most 4 answer fields per assistant turn.
- Label answer fields only as `Q1`, `Q2`, `Q3`, and `Q4`.
- For choices, use letters only: `A`, `B`, `C`, `D`.
- Show at most 4 visible choices for one question, including `Custom` when choices are shown.
- Do not number choices as separate list items. Never use one numbered list that mixes questions and options.
- If the source questionnaire has more than 4 choices, show the 3 most likely choices for the current request plus `D. Custom / direct input`.
- Users may answer with option letters, direct text, or a compact form such as `Q1: dark fantasy, Q2: A, Q3: B`.
- If the user answer fills fields that were not explicitly asked, record them and skip those fields later.

## Shared Production Template

```text
공통 제작 설정부터 정하겠습니다. 답은 `Q1: ... / Q2: A / Q3: B / Q4: A`처럼 주시면 됩니다.

Q1. 게임 장르/세계관: 자유 입력
예: 다크 판타지 액션 RPG, 모바일 수집형 RPG, 횡스크롤 액션

Q2. 게임 내 사용처: A. 전신 캐릭터 컨셉 / B. 대화용 스탠딩 스프라이트 / C. 전투 유닛 참고용 / D. Custom

Q3. 시각 스타일: A. 2D 애니 판타지 RPG / B. 세미 리얼 페인팅 / C. 다크 판타지 일러스트 / D. Custom

Q4. 카메라/구도: A. 전신 3/4 정면 / B. 전신 정면 / C. 사이드뷰 스프라이트 / D. Custom
```

## Shared Output Template

Use this after the first shared production batch if these fields are still missing.

```text
출력 조건을 정하겠습니다. 답은 `Q1: A / Q2: B / Q3: 각각 1장`처럼 주시면 됩니다.

Q1. 캔버스 크기: A. 1024x1024 / B. 1536x1536 / C. 1024x1536 / D. Custom

Q2. 배경: A. 투명 또는 제거용 크로마키 / B. 단색 중립 배경 / C. 캐릭터 시트용 단순 배경 / D. Custom

Q3. 최종 이미지 수: 자유 입력
예: 캐릭터별 1장, 캐릭터별 3가지 변형, 앞/뒤 각 1장
```

## Per-Character Identity Template

```text
`<character_label>`의 정체성과 체형을 정하겠습니다. 답은 `Q1: ... / Q2: A / Q3: ...`처럼 주시면 됩니다.

Q1. 종족/성별/수인 정도: 자유 입력
예: 사자 머리와 인간형 몸통의 남성 수인, 고양이 귀와 꼬리가 있는 여성 수인

Q2. 역할/직업: A. 전사 / B. 가디언 또는 탱커 / C. 로그 또는 암살자 / D. Custom

Q3. 나이 인상: A. 청년 / B. 성인 / C. 중년 이상 / D. Custom

Q4. 키/체형/비율: 자유 입력
예: 210cm, 넓은 어깨, 큰 골격, 두꺼운 팔
```

## Per-Character Shape Template

```text
`<character_label>`의 외형 인상을 정하겠습니다.

Q1. 실루엣 키워드: A. 거대하고 넓음 / B. 날렵하고 예리함 / C. 우아하고 흐름 있음 / D. Custom

Q2. 얼굴/털/귀/갈기/꼬리 특징: 자유 입력

Q3. 눈 색/눈매/표정: 자유 입력

Q4. 첫인상 성격: 자유 입력
예: 노련한 보호자, 자신감 있는 결투가
```

## Per-Character Costume Template

```text
`<character_label>`의 의상과 장비를 정하겠습니다.

Q1. 테마 컬러: 자유 입력
예: 금색, 진홍, 어두운 가죽, 청동

Q2. 의상/갑옷: 자유 입력

Q3. 무기/장비/소품: 자유 입력
없으면 `없음`이라고 적어주세요.

Q4. 포즈: A. 중립 캐릭터 시트 자세 / B. 전투 준비 자세 / C. 무기 든 공격 자세 / D. Custom
```

## Per-Character Must-Haves Template

```text
`<character_label>`의 필수/금지 조건을 정하겠습니다.

Q1. 반드시 포함할 요소: 자유 입력
예: 전신, 갈기, 중갑, 도끼, 꼬리

Q2. 반드시 피할 요소: 자유 입력
예: 글자, 워터마크, 잘린 팔다리, 복잡한 배경
```
