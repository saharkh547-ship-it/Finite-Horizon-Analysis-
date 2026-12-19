import random, itertools, time, statistics, math
from study import *
def mu_K(n,arcs,K):
    best=0
    for e in arcs:
        d=[0]*n
        for _ in range(K):
            nd=[NEG]*n
            for (u,v) in arcs:
                if d[u]>NEG//2: nd[v]=max(nd[v],d[u]+(1 if (u,v)==e else 0))
            d=nd; best=max(best,max(d))
    return best
def top(vals,G): return sum(sorted(vals,reverse=True)[:G])
out=[]
def P(*a):
    s=" ".join(str(x) for x in a); print(s); out.append(s)
# E1: counterexample table
n=3; arcs=[(0,1),(2,0),(2,1),(1,2)]
lo={(0,1):2,(2,0):4,(2,1):3,(1,2):0}; w={(0,1):3,(2,0):5,(2,1):4,(1,2):1}; K=6;G=1
def walks():
    o=[]
    def rec(p):
        o.append(p[:])
        if len(p)-1==K: return
        for a in arcs:
            if a[0]==p[-1]: p.append(a[1]);rec(p);p.pop()
    for s in range(n): rec([s])
    return o
W=walks()
P("E1 supports table (support, max over all walks, max over one-cycle walks)")
for S in [()]+[(a,) for a in arcs]:
    wt={a:lo[a]+(w[a] if a in S else 0) for a in arcs}
    v=lambda p:sum(wt[(p[i],p[i+1])] for i in range(len(p)-1))
    allm=max(v(p) for p in W); one=max(v(p) for p in W if len(ncycles(p))<=1)
    P(S,allm,one)
# E2 random studies
def study(label,seed,N,nset,mfun,Kset,Gset,unit):
    rng=random.Random(seed);c=dict(N=0,gt=0,nolasso=0,multi=0,viol_sand=0,viol_add=0,gaps=[],mus=[])
    for _ in range(N):
        n=rng.choice(nset);m=mfun(rng,n);K=rng.choice(Kset);G=rng.choice(Gset)
        arcs,lo,w=gen(rng,n,m,K,G,unit)
        best,sups,_=solve(n,arcs,lo,w,K,G)
        tv=tv_value(n,arcs,lo,w,K,G); mu=mu_K(n,arcs,K)
        up=tv_value(n,arcs,lo,w,K,min(mu*G,K))
        add=tv+(mu-1)*top(list(w.values()),G)
        c['N']+=1;c['gt']+=best>tv;c['multi']+=len(sups)>1
        c['viol_sand']+= not (tv<=best<=up); c['viol_add']+= not (best<=add)
        c['gaps'].append(best-tv);c['mus'].append(mu)
        if not lasso_optimal_exists(n,arcs,lo,w,K,[0]*n,best,sups): c['nolasso']+=1
    P(label,{k:v for k,v in c.items() if k not in('gaps','mus')},"mean gap",round(statistics.mean(c['gaps']),3),"max gap",max(c['gaps']),"mean mu",round(statistics.mean(c['mus']),2))
study("general-small",7,1500,[3,4,5],lambda r,n:r.randint(n,min(9,n*(n-1))),[5,6,7,8],[1,2,3],False)
study("unit-small",7,1500,[3,4,5],lambda r,n:r.randint(n,min(9,n*(n-1))),[5,6,7,8],[1,2,3],True)
study("unit-large",11,400,[5,6],lambda r,n:r.randint(n+1,min(11,n*(n-1))),[6,8,9,10],[2,3,4],True)
study("general-large",13,400,[5,6],lambda r,n:r.randint(n+1,min(11,n*(n-1))),[6,8,9,10],[2,3,4],False)
# E3 scaling of enumeration vs TV DP
P("E3 scaling: n,m,K,G,#supports,median TI-enum (s),median TV-DP (s)")
rng=random.Random(5)
for (n,m,K,G) in [(8,12,10,1),(8,12,10,2),(8,12,10,3),(8,16,10,2),(8,16,10,3),(8,20,10,2),(8,20,10,3)]:
    ti=[];tvt=[]
    for _ in range(5):
        arcs,lo,w=gen(rng,n,m,K,G,False)
        t=time.perf_counter();_,_,cnt=solve(n,arcs,lo,w,K,G);ti.append(time.perf_counter()-t)
        t=time.perf_counter();tv_value(n,arcs,lo,w,K,G);tvt.append(time.perf_counter()-t)
    P((n,m,K,G),cnt,round(statistics.median(ti),4),round(statistics.median(tvt),5))
open('results.txt','w').write("\n".join(out))
