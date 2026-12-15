# 마법탑 디펜스 (mage-tower-defense)

성 하나를 지키는 방치형 디펜스 게임. The Tower(Idle Tower Defense) 방식의 구조를 참고한다.
판마다 골드로 인게임 강화 → 성이 무너지면 로비에서 코인·보석·마나석으로 영구 성장 → 다시 출전.

현재 Tapit(노코드 AI 게임 제작 앱)으로 제작 중이며, 다른 도구로 옮길 수 있도록 설계와 수치를 이 저장소에 도구와 무관하게 정리한다.

## 문서 안내

| 경로 | 내용 |
|---|---|
| `config/config.json` | 모든 수치의 기준 파일 (적, 웨이브, 에피소드, 스탯, 공방, 연구, 카드, 스킬, 임무, 상점, 해금 진행도) |
| `docs/design.md` | 시스템 설계: 화면 구성, 재화 흐름, 해금 순서, 각 시스템 규칙 |
| `docs/balance.md` | 밸런스 목표, 시뮬레이션 결과, 테스트 기록 양식 |
| `docs/ui.md` | 색상, 화면별 배치, 시안 오류 목록 |
| `docs/decisions.md` | 지금까지의 결정과 이유 |
| `docs/reference.md` | 참고 자료 요약과 출처 |
| `prompts/stages/` | **복사해서 바로 보내는 단계별 프롬프트** (목록과 주소: prompts/stages/README.md) |
| `prompts/sent/` | 대화 중 작성한 일회성 프롬프트 기록 |
| `prompts/handoff.md` | 다른 도구·새 대화로 전체 작업을 넘기는 인계 프롬프트 |
| `prompts/universal-build.md` | 어느 도구에서나 쓰는 단계별 제작 프롬프트 (단계 1~11, 수치 변경·점검 양식) |
| `prompts/tapit-common-rule.md` | Tapit 요청 공통 규칙 |
| `prompts/image-prompts.md` | 화면 시안·아이콘·배경 이미지 생성 프롬프트 |
| `assets/mockups/` | AI 생성 화면 시안 8장 (배치·색 참고용, 일부 내용 오류는 `docs/ui.md` 참고) |
| `assets/icons/` | 아이콘 (생성 예정) |
| `sim/` | 밸런스 근사 시뮬레이션 코드 (Python) |

## 현재 상태 (2026-12-15)

새 도구에서 `prompts/universal-build.md` 단계 1~5 완료(전투, 인게임 강화·해금, 속성, 에피소드·코인·저장, 로비·영구 강화). 다음은 단계 6. 아래 표는 Tapit 버전 기준 기록.


| 시스템 | 상태 |
|---|---|
| 인게임 코어 (웨이브, 적 5종, 공격·방어·유틸·속성 탭) | Tapit 반영 |
| 에피소드 (20웨이브 단위), 진행도 기준 해금 | Tapit 반영 |
| 로비·영구 강화 (공방 4종) | Tapit 반영 |
| 보석, 임무·업적 | Tapit 반영 |
| 연구소 | Tapit 반영 |
| 카드 | Tapit 반영 |
| 상점 | Tapit 반영 |
| 모든 화면 공통 틀·[←] 버튼 | 프롬프트 작성, 반영 미확인 |
| 마나석·스킬 (A: 패시브, B: 액티브) | 프롬프트 작성, 반영 미확인 |
| 아이콘 표(CONFIG.ICONS) | 프롬프트 작성, 반영 미확인 |
| 아이콘 이미지 48종 | 생성·정리 완료 (assets/icons), Tapit 반영 전 |
| 로비 배경·로고 | 생성·정리 완료 (assets/icons), Tapit 반영 전 |
| 1배속 처음부터 밸런스 테스트 | 미실시 |

`config/config.json`은 대화에서 확정한 설계값이다. Tapit 코드의 실제 값과 아직 대조하지 않았다.
