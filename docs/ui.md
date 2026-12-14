# UI

## 색상 (시안 제안값)
| 용도 | 값 |
|---|---|
| 배경 | #0E1230 |
| 패널 | #1B2250 |
| 주요 버튼·재화 강조 (금색) | #F5B544 |
| 마법·하이라이트 (청록) | #5CE1E6 |
| 희귀·특수 (보라) | #9B6BFF |
| 글자 | 흰색, 높은 대비 |

현재 Tapit 버전은 남색·금색 기반. 시안 스타일로 바꿀지는 미정.

## 구현 방식
- 패널·버튼·탭·진행 막대·글자·테두리 빛: 코드(CSS)로 그림. 시안의 색·모서리·빛을 수치로 옮김
- 아이콘·로비 배경·로고: 개별 이미지 (`prompts/image-prompts.md`)
- 카드 등급 테두리: 코드로 칠함 (아이콘에 테두리 넣지 않음)
- Tapit에서는 대화창에 PNG 첨부 → 코드에 번호로 배치. 외부 주소·로컬 경로 불가. 투명 PNG 지원. 권장 크기 아이콘 128~256px, 배경 긴 변 1024px
- 아이콘은 CONFIG.ICONS 표 하나로 관리, 값이 비면 기존 아이콘 표시

## 시안 (assets/mockups) 오류 목록
시안은 배치·색 참고용. 아래 내용은 따르지 않는다.

| 화면 | 시안 | 실제 설계 |
|---|---|---|
| 임무, 카드 잠긴 슬롯 | 보석에 보라색 마나석 아이콘 | 보석은 파란 보석 아이콘 |
| 스킬: 빙결 파동 | 피해 배율 ×6 | 정지 시간 (피해 없음) |
| 스킬: 황금 마력 | 빛 속성 추가 피해 | 골드·코인 획득 증가 |
| 스킬: 가시 마법진 | 범위에 들어올 때마다 피해 | 성을 공격한 적에게 반사 피해 |
| 영구 강화 | 6개 항목 | 현재 4개 (공격력, 공격 속도, 체력, 시작 골드) |
| 카드 4번째 슬롯 | 보석 100 | 보석 200 |

## 아이콘 id 목록 (53 + 배경·로고)
```
cur_coin cur_gem cur_mana cur_gold
nav_battle nav_upgrade nav_card nav_lab nav_skill nav_quest nav_shop
st_atk st_spd st_crit st_critmul st_multic st_multin st_hp st_regen st_dr st_armor st_gold st_slow st_range st_startgold
el_fire el_ice el_arcane
card_boss lab_speed
sk_meteor sk_frost sk_gold sk_amp sk_thorn sk_leech
q_kill q_run q_upgrade q_progress
shop_gems shop_pouch shop_chest
ui_lock ui_settings ui_back ui_pause ui_speed
bg_lobby logo
```
재사용: 카드 cAtk→st_atk, cSpd→st_spd, cHp→st_hp, cCoin→cur_coin, cCrit→st_crit, cRegen→st_regen, cBoss→card_boss / 연구 rAtk→st_atk, rHp→st_hp, rGold→st_gold, rCoin→cur_coin, rSpeed→lab_speed / 임무 dKill·aKill→q_kill, dRun→q_run, dUp→q_upgrade, aBoss→card_boss, aProg→q_progress

## 이펙트 그림 (assets/fx, 256px 투명 PNG)
원본 검은 배경 시트: `assets/icon-sheets/sheet4_fx_black.png` (더하기 합성용)

| id | 용도 |
|---|---|
| fx_bolt_basic / fire / ice / arcane | 탑 탄 4종 |
| fx_hit_basic / fire / ice / arcane | 명중 4종 |
| fx_lightning | 마법진 연쇄 번개 (늘려서 사용) |
| fx_frost_ring | 빙결 파동 |
| fx_gold_ring | 황금 마력 (보라색으로 바꿔 마력 증폭에도 사용) |
| fx_meteor_blast | 운석 낙하 폭발 (떨어지는 운석은 fx_bolt_fire 또는 sk_meteor) |
| fx_thorn_circle | 가시 마법진 바닥 문양 |
| fx_heal | 힐러 회복 |
| fx_shield | 방어막 적 보호막 |
| fx_warning | 보스 일격 경고 |

고리 4종(frost_ring, gold_ring, thorn_circle, warning)은 비스듬한 시점의 타원으로 그려짐. 정면 위 2D 시점이면 세로로 늘려 원으로 맞춘다.
코드로 그리는 것: 생명 흡수 입자, 탑 피격 섬광, 적 처치 소멸, 피해 숫자, 해금 알림, 얼어붙은 적 색.
