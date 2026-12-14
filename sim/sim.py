import math, random, copy

BASE = dict(
    hpGrowth=1.12, atkGrowth=1.08, baseCount=8, countPerWave=2, goldStep=3,
    bossEvery=5, spawnInterval=0.8, waveDelay=2, grace=8, range0=250,
    coinPerWave=1.0, coinMilestone={}, epClearCoin=0, armorUnlock=999,
)

def stats_table(P):
    # id: base, inc, max, cost, mult, unlock
    return {
        'atk':  [10, 2, 1e9, 10, 1.15, 0],
        'spd':  [1.0, .05, 5, 15, 1.18, 0],
        'crit': [0, .01, .5, 10, 1.20, 5],
        'critM':[1.5, .1, 1e9, 10, 1.20, 13],
        'multC':[0, .02, .8, 25, 1.25, P.get('multCUnlock', 20)],
        'multN':[2, 1, 6, 100, 2.0, P.get('multNUnlock', 30)],
        'hp':   [100, 20, 300, 20, 1.25, 0],
        'regen':[0, .5, 5, 25, 1.30, 0],
        'dr':   [0, .03, .45, 30, 1.35, 10],
        'armor':[0, P.get('armorInc', .5), P.get('armorMax', 10), P.get('armorCost', 25), 1.25, P['armorUnlock']],
        'goldR':[0, .05, .5, 20, 1.20, 8],
        'range':[0, 12, 120, 20, 1.22, 16],
        'fireC':[0, .02, .3, 15, 1.2, 7],
        'fireM':[.3, .05, 1, 20, 1.22, 7],
    }

SHOP = {  # perm: inc, cost, mult
    'atk': (1, 10, 1.5), 'spd': (.02, 15, 1.5), 'hp': (10, 20, 1.6), 'gold': (5, 25, 1.7),
}

ENEMY = {
    'normal': dict(hp=20, atk=2, spd=40, iv=1, gold=2, red=0, w=21, frm=1),
    'fly':    dict(hp=12, atk=2, spd=56, iv=1.5, gold=2, red=0, w=12, frm=2),
    'shield': dict(hp=20, atk=2, spd=28, iv=1, gold=2, red=.3, w=7, frm=3),
    'healer': dict(hp=20, atk=0, spd=34, iv=1, gold=3, red=0, frm=4),
    'boss':   dict(hp=200, atk=6, spd=24, iv=1, gold=20, red=.4),
}

class Run:
    def __init__(s, P, perm, rng, epMul=1.0):
        s.P, s.perm, s.rng, s.epMul = P, perm, rng, epMul
        s.T = stats_table(P)
        for k,v in P.get('ov',{}).items(): s.T[k]=v
        s.lv = {k: 0 for k in s.T}
        s.gold = perm['gold'] * SHOP['gold'][0]

    def unlocked(s, k, best):
        return max(best, s.wave) >= s.T[k][5]

    def stat(s, k):
        b, inc, mx, *_ = s.T[k]
        v = b + s.lv[k] * inc
        pb = s.perm[k] * SHOP[k][0] if k in ('atk','spd','hp') else 0
        return min(v + pb, mx + pb)

    def cost(s, k):
        return math.ceil(s.T[k][3] * s.T[k][4] ** s.lv[k])

    def score(s):
        crit = 1 + s.stat('crit') * (s.stat('critM') - 1)
        multi = 1 + s.stat('multC') * (s.stat('multN') - 1) * .6
        fire = 1 + s.stat('fireC') * s.stat('fireM') * 1.0
        dps = s.stat('atk') * s.stat('spd') * crit * multi * fire
        ehp = (s.stat('hp') + s.stat('regen') * 25) / (1 - s.stat('dr')) * (1 + s.stat('armor') * .25)
        return math.log(dps) + .6 * math.log(ehp) + .3 * math.log(1 + s.stat('goldR'))

    def shop(s, best):
        while True:
            base = s.score(); bestk = None; bv = 0
            for k in s.T:
                if not s.unlocked(k, best): continue
                b, inc, mx, *_ = s.T[k]
                if b + (s.lv[k] + 1) * inc > mx + 1e-9: continue
                c = s.cost(k)
                if c > s.gold: continue
                s.lv[k] += 1; d = s.score() - base; s.lv[k] -= 1
                if k == 'range': d = .02
                if d / c > bv: bv, bestk = d / c, k
            if not bestk: return
            s.gold -= s.cost(bestk); s.lv[bestk] += 1

    def play(s, best, maxWave=20, dt=.05):
        P, rng = s.P, s.rng
        hp = s.stat('hp'); s.wave = 0; t = 0; enemies = []; atkT = 0
        while True:
            s.wave += 1
            w = s.wave
            if w > maxWave: return maxWave, t, True
            hm = P['hpGrowth'] ** (w - 1) * s.epMul * P.get('eHp',1)
            am = P['atkGrowth'] ** (w - 1) * s.epMul * P.get('eAtk',1)
            pool = [k for k in ('normal', 'fly', 'shield') if ENEMY[k]['frm'] <= w]
            q = []
            for _ in range(P['baseCount'] + P['countPerWave'] * w):
                r = rng.random() * sum(ENEMY[k]['w'] for k in pool)
                for k in pool:
                    r -= ENEMY[k]['w']
                    if r <= 0: q.append(k); break
            if w >= 4: q.append('healer')
            if w % P['bossEvery'] == 0: q.append('boss')
            spawnT = P['grace'] if w == 1 else 0
            while q or enemies:
                s.shop(best)
                spawnT -= dt
                if q and spawnT <= 0:
                    k = q.pop(0); E = ENEMY[k]
                    enemies.append(dict(k=k, hp=E['hp'] * hm, atk=E['atk'] * am, d=rng.uniform(420, 560),
                                        spd=E['spd'], iv=E['iv'], cd=.6, red=E['red'],
                                        gold=(E['gold'] + w // P['goldStep'])*P.get('gMul',1), smash=8))
                    spawnT = P['spawnInterval']
                rng_ = P['range0'] + s.stat('range')
                for e in enemies:
                    if e['d'] > 50: e['d'] -= e['spd'] * dt
                    else:
                        e['cd'] -= dt
                        if e['cd'] <= 0:
                            dmg = e['atk']
                            dmg = max(dmg - s.stat('armor'), dmg * .2)
                            hp -= dmg * (1 - s.stat('dr')); e['cd'] = e['iv']
                        if e['k'] == 'boss':
                            e['smash'] -= dt
                            if e['smash'] <= 0:
                                d2 = max(e['atk'] * 5 - s.stat('armor'), e['atk']); hp -= d2 * (1 - s.stat('dr')); e['smash'] = 8
                hp = min(s.stat('hp'), hp + s.stat('regen') * dt)
                if hp <= 0: return w - 1, t, False
                atkT -= dt
                if atkT <= 0:
                    inr = sorted([e for e in enemies if e['d'] <= rng_], key=lambda e: e['d'])
                    if inr:
                        n = s.stat('multN') if rng.random() < s.stat('multC') else 1
                        for e in inr[:n]:
                            dmg = s.stat('atk') * (s.stat('critM') if rng.random() < s.stat('crit') else 1)
                            e['hp'] -= dmg * (1 - e['red'])
                            if rng.random() < s.stat('fireC'):
                                for o in inr:
                                    if o is not e and abs(o['d'] - e['d']) < 25: o['hp'] -= dmg * s.stat('fireM') * (1 - o['red'])
                        atkT = 1 / s.stat('spd')
                dead = [e for e in enemies if e['hp'] <= 0]
                for e in dead: s.gold += e['gold'] * (1 + s.stat('goldR'))
                enemies = [e for e in enemies if e['hp'] > 0]
                t += dt
            t += P['waveDelay']

def campaign(P, runs=6, seed=1, shopPolicy=None, verbose=True):
    rng = random.Random(seed)
    perm = {'atk': 0, 'spd': 0, 'hp': 0, 'gold': 0}
    coins = 0; best = 0; total = 0; log = []
    for i in range(runs):
        R = Run(P, perm, rng)
        R.wave = 0
        wv, t, clear = R.play(best)
        total += t
        earned = sum(P['coinPerWave'] * k for k in range(1, wv + 1)) if P.get('coinTri') else wv * P['coinPerWave']
        for m, c in P['coinMilestone'].items():
            if best < m <= wv: earned += c
        if clear: earned += P['epClearCoin'] if best < 20 else 0
        best = max(best, wv); coins += earned
        # spend coins: cheapest-first round robin weighted
        while True:
            opts = [(math.ceil(SHOP[k][1] * SHOP[k][2] ** perm[k]), k) for k in ('atk', 'spd', 'hp', 'gold')]
            c, k = min(opts)
            if c > coins: break
            coins -= c; perm[k] += 1
        log.append((i + 1, wv, round(t / 60, 1), round(total / 60, 1), int(earned), dict(perm), clear))
        if verbose: print(log[-1])
        if clear: break
    return log

if __name__ == '__main__':
    P = dict(BASE)
    for s in range(3):
        print('seed', s); campaign(P, runs=8, seed=s)
