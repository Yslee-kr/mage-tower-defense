# 인계 프롬프트 — 다른 도구·새 대화에 전체 작업을 넘길 때

아래 블록 하나를 그대로 보낸다. 외부 주소를 읽을 수 있는 도구는 링크의 문서를 직접 읽고, 읽지 못하는 도구는 `prompts/universal-build.md`의 단계 프롬프트를 이어서 보낸다.

```
[인계: 마법탑 디펜스]
너는 지금부터 '마법탑 디펜스' 제작을 이어서 맡는다. 아래 내용을 기준으로 삼고, 내 확인 없이 여러 단계를 한꺼번에 진행하지 마.

1. 게임 개요
- 세로 화면 방치형 디펜스. 화면 중앙의 마법탑이 사방에서 오는 적을 자동 공격한다(The Tower - Idle Tower Defense 방식).
- 판 안: 처치 골드로 인게임 강화(공격·방어·유틸·속성 탭). 판이 끝나면 골드·인게임 레벨 초기화.
- 판 밖(로비): 코인·보석·마나석으로 영구 성장(영구 강화, 연구소, 카드, 스킬), 임무, 상점.
- 에피소드 = 20웨이브. 클리어하면 다음 에피소드(적 체력 ×2, 공격력 ×1.5, 코인 ×2). 해금은 진행도 = (에피소드-1)×20 + 웨이브 기준, 잠긴 항목은 숨김.

2. 기준 자료 (공개 저장소, 수치·규칙은 여기를 따른다)
- 개요·현재 상태: https://github.com/Yslee-kr/mage-tower-defense
- 모든 수치: https://raw.githubusercontent.com/Yslee-kr/mage-tower-defense/main/config/config.json
- 시스템 설계: https://raw.githubusercontent.com/Yslee-kr/mage-tower-defense/main/docs/design.md
- 단계별 제작 지시서(단계 1~11): https://raw.githubusercontent.com/Yslee-kr/mage-tower-defense/main/prompts/universal-build.md
- 이미지 용도·UI 규칙: https://raw.githubusercontent.com/Yslee-kr/mage-tower-defense/main/docs/ui.md
링크를 읽을 수 없으면 그렇다고 먼저 말해. 그러면 지시서 단계를 내가 직접 붙여 보낸다.

3. 코드 원칙
- 모든 조정 수치·이름·색은 CONFIG 한 곳에. 반복되는 것(적·스탯·탭·카드·연구·임무·상품·스킬·아이콘·이펙트)은 표 + 반복문.
- 계산은 정해진 함수(getStat, getCost, getEnemy 등)에서만. 기존 함수를 확장하고 같은 일을 하는 함수를 새로 만들지 않는다. 쓰이지 않게 된 코드는 삭제.
- 요청하지 않은 기능·화면을 추가하지 않는다. 불분명하면 추측하지 말고 질문한다.
- 작업마다 보고: 요청 번호별 완료/일부/미완료, 바뀐 CONFIG 값, 실측 코드 규모 변화(80줄 초과 예상 시 먼저 이유 보고 후 승인 대기), 확인하지 못한 것.

4. 진행 상황 (기존 작업을 이어받는 경우)
- 지시서 단계 1~5 완료: 전투 코어, 인게임 강화와 해금, 속성, 에피소드·코인·저장, 로비 틀과 영구 강화.
- 반영된 결정: 마법진 연쇄는 본 대상 제외 / 광고 부활 없음 / 앱을 켜면 로비가 첫 화면(타이틀 없음) / 언어 선택은 설정 팝업, 처음 실행 시 기기 언어, 기본 한국어 / 게임 이름 '마법탑 디펜스'.
- CONFIG.ICONS(아이콘 id → 이미지)와 drawIcon, CONFIG.FX(이펙트 id → 이미지)와 drawFx 구조가 있음. 빈 값이면 코드로 그린 그림을 표시.
- 다음 할 일: 단계 6(보석·임무) → 7(연구소) → 8(카드) → 9(상점) → 10(마나석·스킬) → 11(아이콘 연결 마무리). 그다음 밸런스 조정, 화면 스타일 변경.
- 새로 만드는 경우: 이 항목은 무시하고 단계 1부터.
먼저 현재 코드에 단계 1~5가 실제로 있는지 '있음/일부/없음'으로 점검해서 보고해.

5. 이미지 (모두 투명 배경 PNG, 외부 주소로 연결)
- 아이콘·배경·로고: https://raw.githubusercontent.com/Yslee-kr/mage-tower-defense/main/assets/icons/{id}.png
  id: cur_coin cur_gem cur_mana cur_gold / nav_battle nav_upgrade nav_card nav_lab nav_skill nav_quest nav_shop / st_atk st_spd st_crit st_critmul st_multic st_multin st_hp st_regen st_dr st_armor st_gold st_slow st_range st_startgold / el_fire el_ice el_arcane / card_boss lab_speed / sk_meteor sk_frost sk_gold sk_amp sk_thorn sk_leech / q_kill q_run q_upgrade q_progress / shop_gems shop_pouch shop_chest / ui_lock ui_settings ui_back ui_pause ui_speed / bg_lobby logo
- 이펙트: https://raw.githubusercontent.com/Yslee-kr/mage-tower-defense/main/assets/fx/{id}.png
  id: fx_bolt_basic fx_bolt_fire fx_bolt_ice fx_bolt_arcane fx_hit_basic fx_hit_fire fx_hit_ice fx_hit_arcane fx_lightning fx_frost_ring fx_gold_ring fx_meteor_blast fx_thorn_circle fx_heal fx_shield fx_warning
- 연결 규칙: 해당 화면·표가 있는 이미지만 연결하고, 아직 없는 기능의 이미지는 그 단계에서 연결. bg_lobby는 로비 전체 배경(비율 유지·넘침은 잘라냄)이고 배경에 탑이 있으므로 로비의 별도 탑 그림은 숨김. logo는 로비 제목 글자 대신(화면 폭 85%). 카드 등급 테두리는 코드로 그림.
- 외부 주소가 게임에서 막히면 그 사실만 보고하고 기존 그림을 유지.

6. 화면 스타일 (밸런스 조정 뒤 적용, 지금은 참고만)
- 남색 배경 #0E1230, 패널 #1B2250, 금색 #F5B544, 청록 #5CE1E6, 보라 #9B6BFF. 시안: 저장소 assets/mockups.

지금 할 일: 위 4번의 점검만 하고 보고한 뒤 멈춰.
```
