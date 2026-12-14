# 밸런스 근사 시뮬레이션

- `sim.py`: 한 판 전투(1차원 거리 모델, dt 0.05초)와 여러 판 반복(코인·공방 구매) 시뮬레이션
- `ep2.py`: 에피소드 2·3까지 포함, 다음 에피소드 첫 시도가 약하면(웨이브 6 미만) 이전 에피소드로 코인 파밍하는 플레이어 규칙

단순화: 탄 즉시 명중, 비행 선회·힐러 회복·얼음·마법진·사거리·감속 미반영, 플레이어는 가성비 우선 구매 규칙. 보석·연구·카드·스킬 미반영. 방어 계산은 구 순서(방어력 → 감소%).

결과와 조정 근거는 `docs/balance.md`.

채택 수치로 실행 (sim 폴더에서):
```python
import sim, ep2
sim.SHOP = {'atk': (2, 10, 1.35), 'spd': (.04, 15, 1.35), 'hp': (20, 20, 1.45), 'gold': (5, 25, 1.55)}
P = dict(sim.BASE, hpGrowth=1.10, eHp=.5, coinTri=True,
         coinMilestone={5: 10, 10: 30, 15: 50}, epClearCoin=100,
         armorUnlock=13, multCUnlock=20, multNUnlock=30)
for seed in range(3):
    print(ep2.full(P, 2, 1.5, 2, seed=seed, maxMin=140))   # (에피소드, 도달 웨이브, 누적 분, 획득 코인, 공방 총 레벨)
```
