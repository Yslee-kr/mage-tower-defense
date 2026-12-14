# 이미지 생성 프롬프트

- 시안(assets/mockups) 중 한 장을 참고 이미지로 함께 첨부하면 그림체가 맞춰진다
- 한글이 깨지면 `TEXT:` 줄을 `TEXT: Leave all labels as blank placeholder bars, no text.`로 바꾼다
- 투명 배경이 안 되면 단색 배경으로 받고 후처리한다

## 1. 개별 아이콘 (실제 적용용)

`[SUBJECT]`만 바꿔서 한 장씩 생성.

```
Single game icon: [SUBJECT].
Centered, filling about 80% of a square 1024x1024 canvas. Transparent background; if transparency is not supported, use a plain flat solid #0E1230 background with nothing else.
No text, no frame, no border, no card background, no cast shadow outside the icon.
Style: match the attached reference image — dark fantasy arcane mobile game, bold readable silhouette, soft inner glow, accents in gold #F5B544, cyan #5CE1E6, violet #9B6BFF.
Original design, no watermark.
```

| id | SUBJECT |
|---|---|
| cur_coin | gold coin with a star emblem |
| cur_gem | faceted blue gem |
| cur_mana | glowing purple mana crystal |
| cur_gold | shiny gold nugget bar |
| nav_battle | crossed swords |
| nav_upgrade | forge hammer |
| nav_card | two fanned magic cards |
| nav_lab | bubbling blue flask |
| nav_skill | purple spell book with rune |
| nav_quest | scroll with a checkmark seal |
| nav_shop | tied coin pouch |
| st_atk | glowing sword |
| st_spd | winged boot |
| st_crit | bright eight-point star burst |
| st_critmul | red explosive burst |
| st_multic | three chevron arrows |
| st_multin | three arrows fanning out |
| st_hp | castle heart |
| st_regen | green heart with a plus |
| st_dr | blue shield |
| st_armor | heavy iron armor plate |
| st_gold | stack of gold coins |
| st_slow | snowflake |
| st_range | concentric range circle |
| st_startgold | small chest with coins |
| el_fire | fireball |
| el_ice | ice shard cluster |
| el_arcane | violet chain lightning |
| card_boss | horned demon head with red eyes |
| lab_speed | clock with speed lines |
| sk_meteor | flaming meteor |
| sk_frost | frost nova crystal burst |
| sk_gold | golden aura around coins |
| sk_amp | glowing hexagram rune |
| sk_thorn | thorned magic circle |
| sk_leech | red-and-cyan life spiral |
| q_kill | skull with purple flames |
| q_run | hourglass |
| q_upgrade | double up chevrons |
| q_progress | golden trophy |
| shop_gems | pile of blue gems |
| shop_pouch | large sack overflowing with gold coins |
| shop_chest | open treasure chest full of coins |
| ui_lock | padlock |
| ui_settings | gear |
| ui_back | left arrow |
| ui_pause | pause symbol |
| ui_speed | fast-forward symbol |

## 1-1. 시트 방식 (ChatGPT 사용 시 권장)
4×4 격자 시트로 받아 잘라 쓴다. 배경은 투명 대신 단색 #0E1230으로 받는다(ChatGPT 투명 배경은 체크무늬가 그려지는 경우가 있음).
- 시트 1 (완료): 재화 4, 메뉴 7, ui_lock, ui_settings, ui_back, ui_pause, ui_speed
- 시트 2 (완료): st_atk st_spd st_crit st_critmul / st_multic st_multin st_hp st_regen / st_dr st_armor st_gold st_slow / st_range st_startgold el_fire el_ice
- 시트 3 (완료): el_arcane card_boss lab_speed sk_meteor / sk_frost sk_gold sk_amp sk_thorn / sk_leech q_kill q_run q_upgrade / q_progress shop_gems shop_pouch shop_chest

## 2. 로비 배경

```
Vertical background illustration 1080x1920 for a mobile game lobby. No UI, no text, no buttons.
Night sky with floating ruined castle islands and arcane bridges; a tall stone magic tower in the center with a glowing blue crystal orb on top and swirling cyan magic rings; a hooded mage on its balcony.
Keep the top 12% and bottom 35% darker and less detailed so UI panels can be placed over them.
Style: match the attached reference image, dark fantasy arcane, deep indigo and violet with cyan glow. Original design, no watermark.
```

## 3. 로고

```
Game title logo text "마법탑 디펜스" in ornate glowing gold lettering with small star sparkles, horizontal layout, transparent background (or plain flat #0E1230 if not supported). Render the Korean text exactly. Style: match the attached reference image. No other text, no watermark.
```

## 4. 화면 시안 (배치·색 참고용)

아래 STYLE 블록을 각 SCREEN 앞에 붙인다.

```
Mobile game UI mockup for a mage-tower idle defense game, portrait 9:16 (1080x1920), full screen, front view of the phone screen only (no device frame, no hands).
Theme: dark fantasy arcane magic. Clean, readable, modern 2D game UI with soft glow accents, rounded panels with thin luminous borders, subtle magical particles in the background.
Palette: deep indigo background (#0E1230), panel fill (#1B2250), gold accents for primary actions and currency (#F5B544), arcane cyan for magic and highlights (#5CE1E6), violet for rare/special elements (#9B6BFF), white text with high contrast.
Consistent icon style: simple bold silhouettes with a soft inner glow. Consistent font: rounded bold sans-serif.
Original design. Do not copy the UI of any existing game. No brand logos, no watermark, no photorealism.
```

공통 상단: `Full-width currency bar (gold coin "12,450", blue gem "85", purple mana stone "14"); row below with a back arrow on the left, title "<화면 이름>", gear on the right.`
공통 하단: `Bottom navigation bar with 7 icon tabs and short labels: 전투, 강화, 카드, 연구, 스킬, 임무, 상점 (<현재 탭> highlighted).`

| 화면 | SCREEN 내용 요약 (생성된 시안: assets/mockups) |
|---|---|
| 로비 | 재화 띠 → '전투'·톱니 → 로고 → 탑 일러스트 → 코인 보너스 ×2.00 → ‹ 에피소드 2 › 최고 웨이브 12/20 → 전투 시작 → 하단 메뉴 (01_lobby.png) |
| 전투 | 원형 경기장 중앙 탑과 사거리 원, 적 5종, 색별 탄, 상단 웨이브 7·검 4.2·하트 28.5, 체력 85/140, 골드·일시정지·×1.5, 스킬 버튼 3개 + 자동, 하단 공격/방어/유틸/속성 탭과 3×2 강화 칸 (02_battle.png) |
| 카드 | 장착 슬롯 4 → 1회/10회 뽑기 → 등급색 카드 목록 (03_cards.png) |
| 영구 강화 | 공격/방어/유틸 탭 → 강화 카드 격자 (04_workshop.png) |
| 연구소 | 진행 중·빈·잠긴 슬롯 → 연구 목록 (05_lab.png) |
| 스킬 | 액티브 3 → 패시브 3 (06_skills.png) |
| 임무 | 일일 3 → 업적 3 (07_missions.png) |
| 상점 | 무료 보석, 코인 꾸러미, 코인 상자 (08_shop.png) |

시안 내용 오류는 `docs/ui.md` 참고.
