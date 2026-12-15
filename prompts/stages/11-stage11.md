[공통 규칙]
게임: '마법탑 디펜스' — 화면 중앙의 마법탑(성) 하나가 사방에서 몰려오는 적을 자동 공격하는 방치형 디펜스. 판 안에서는 골드로 강화하고, 판이 끝나면 로비에서 영구 성장한 뒤 다시 출전하는 구조.

코드 원칙
- 조정 가능한 모든 수치·이름·색은 맨 위 설정 블록(CONFIG) 한 곳에만 둔다. 다른 곳에 숫자를 직접 쓰지 않는다. 항목마다 한 줄 한국어 설명을 단다.
- 같은 종류가 반복되는 것(적, 스탯, 탭, 카드, 연구, 임무, 상품, 스킬, 아이콘)은 데이터 표 + 반복문으로 처리한다. 새 항목 추가는 표에 한 줄 넣는 것으로 끝나야 한다.
- 계산식은 정해진 함수에서만 계산하고 화면·전투 코드는 그 함수만 호출한다.
- 기존 함수를 확장한다. 같은 일을 하는 함수를 새로 만들지 않는다. 덮어쓰기·감싸기 대신 기존 코드를 고치거나 지운다.
- 쓰이지 않게 된 코드와 변경 이력 주석은 삭제한다.
- 요청하지 않은 기능·화면을 추가하지 않는다. 불분명하면 추측하지 말고 질문한다.

보고 형식 (작업이 끝날 때마다)
1. 구현한 항목을 요청 번호별로 '완료 / 일부 / 미완료'로 표시
2. 바뀐 CONFIG 항목과 값
3. 코드 규모 변화(줄 수 등 도구가 측정할 수 있는 값, 어림값 금지). 이번 단계 증가분이 80줄을 넘을 것 같으면 먼저 이유를 보고하고 승인을 기다린다.
4. 확인하지 못한 것은 확인하지 못했다고 쓴다.

[요청: 단계 11 — 아이콘 표]
1. CONFIG.ICONS: 키 = 아이콘 id, 값 = 이미지(도구가 지원하는 방식). 값이 비면 지금 아이콘을 그대로 표시.
   id: cur_coin cur_gem cur_mana cur_gold / nav_battle nav_upgrade nav_card nav_lab nav_skill nav_quest nav_shop / st_atk st_spd st_crit st_critmul st_multic st_multin st_hp st_regen st_dr st_armor st_gold st_slow st_range st_startgold / el_fire el_ice el_arcane / card_boss lab_speed / sk_meteor sk_frost sk_gold sk_amp sk_thorn sk_leech / q_kill q_run q_upgrade q_progress / shop_gems shop_pouch shop_chest / ui_lock ui_settings ui_back ui_pause ui_speed / bg_lobby logo
2. 아이콘 그리는 함수 하나(지정 크기, 비율 유지). 모든 데이터 표에 icon 열을 추가해 연결:
   - 재화 → cur_*, NAV → nav_*, STATS → st_*·el_*, SKILLS → sk_*, STORE → shop_*, 버튼 → ui_*
   - 카드: cAtk→st_atk, cSpd→st_spd, cHp→st_hp, cCoin→cur_coin, cCrit→st_crit, cRegen→st_regen, cBoss→card_boss
   - 연구: rAtk→st_atk, rHp→st_hp, rGold→st_gold, rCoin→cur_coin, rSpeed→lab_speed
   - 임무: dKill·aKill→q_kill, dRun→q_run, dUp→q_upgrade, aBoss→card_boss, aProg→q_progress
3. bg_lobby가 있으면 로비 배경, logo가 있으면 로비 제목 대신 사용.
4. 카드 등급 테두리는 아이콘이 아니라 코드로 그림.
