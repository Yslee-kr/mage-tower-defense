import sim, math, random
def full(P, epHp, epAtk, epCoin, seed=0, maxMin=180):
    rng=random.Random(seed); perm={'atk':0,'spd':0,'hp':0,'gold':0}
    coins=0; total=0; best={1:0,2:0,3:0}; rows=[]; topEp=1
    while total<maxMin*60:
        # policy: try highest open episode; if last try there was weak (<6 waves) farm lower once
        ep = topEp
        if topEp>1 and rows and rows[-1][0]==topEp and rows[-1][1] < 6: ep = topEp-1
        R=sim.Run(P,perm,rng); R.wave=0
        R.P=dict(P,eHp=P['eHp']*epHp**(ep-1),eAtk=epAtk**(ep-1))
        R.T={k:(v[:5]+[v[5]-(ep-1)*20]) for k,v in R.T.items()}
        bprog = max(best[e]+(e-1)*20 for e in best if best[e])  if any(best.values()) else 0
        wv,t,clear=R.play(bprog-(ep-1)*20 if bprog else 0)
        total+=t
        earned=sum(range(1,wv+1))*epCoin**(ep-1)
        for m,c in P['coinMilestone'].items():
            if best[ep]<m<=wv: earned+=c*epCoin**(ep-1)
        if clear and best[ep]<20: earned+=P['epClearCoin']*epCoin**(ep-1)
        best[ep]=max(best[ep],wv); coins+=earned
        while True:
            c,k=min((math.ceil(sim.SHOP[k][1]*sim.SHOP[k][2]**perm[k]),k) for k in ('atk','spd','hp','gold'))
            if c>coins: break
            coins-=c; perm[k]+=1
        rows.append((ep,wv,round(total/60,1),int(earned),sum(perm.values())))
        if clear and ep==topEp: topEp+=1
        if topEp>3: break
    return rows
