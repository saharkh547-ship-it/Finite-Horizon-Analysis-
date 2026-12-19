import random
from study import *
def run(label,seed,N,nset,mfun,Kset,Gset,unit):
    rng=random.Random(seed);allm=0;minm=0
    for _ in range(N):
        n=rng.choice(nset);m=mfun(rng,n);K=rng.choice(Kset);G=rng.choice(Gset)
        arcs,lo,w=gen(rng,n,m,K,G,unit)
        best,sups,_=solve(n,arcs,lo,w,K,G)
        tv=tv_value(n,arcs,lo,w,K,G); mu=None
        sets=[frozenset(S) for S in sups]
        minimal=[S for S in sets if not any(T<S for T in sets)]
        allm+=len(sets)>1; minm+=len(minimal)>1
    print(label,N,"all maximizing:",allm,"inclusion-minimal:",minm)
run("general-small",7,1500,[3,4,5],lambda r,n:r.randint(n,min(9,n*(n-1))),[5,6,7,8],[1,2,3],False)
run("general-large",13,400,[5,6],lambda r,n:r.randint(n+1,min(11,n*(n-1))),[6,8,9,10],[2,3,4],False)
run("unit-small",7,1500,[3,4,5],lambda r,n:r.randint(n,min(9,n*(n-1))),[5,6,7,8],[1,2,3],True)
run("unit-large",11,400,[5,6],lambda r,n:r.randint(n+1,min(11,n*(n-1))),[6,8,9,10],[2,3,4],True)
