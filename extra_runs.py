# Additional runs: stack-based one-cycle property at optimality (single source / all nodes active).
import random
from study import *
def run(label,seed,N,gen_fn,all_active):
    rng=random.Random(seed);fail=0;ex=None
    for _ in range(N):
        n,m,K,G,arcs,lo,w=gen_fn(rng)
        x0=[0]*n if all_active else [NEG]*n
        if not all_active: x0[0]=0
        best,sups,_=solve(n,arcs,lo,w,K,G,x0)
        if not lasso_optimal_exists(n,arcs,lo,w,K,x0,best,sups):
            fail+=1; ex=ex or (n,m,K,G)
    print(label,"| instances:",N,"| no one-cycle optimum:",fail,"| first (n,m,K,Gamma):",ex)
def g_unit_small(rng):
    n=rng.choice([3,4,5]);m=rng.randint(n,min(9,n*(n-1)));K=rng.choice([5,6,7,8]);G=rng.choice([1,2,3])
    a,l,w=gen(rng,n,m,K,G,True);return n,m,K,G,a,l,w
def g_small_int(rng):
    n=rng.choice([3,4]);m=rng.randint(n,min(7,n*(n-1)));K=rng.choice([5,6,7]);G=rng.choice([1,2,3])
    allp=[(u,v) for u in range(n) for v in range(n) if u!=v]
    a=rng.sample(allp,m);l={x:rng.randint(1,2) for x in a};w={x:rng.randint(0,1) for x in a};return n,m,K,G,a,l,w
def g_unit_large(rng):
    n=rng.choice([5,6]);m=rng.randint(n+1,min(12,n*(n-1)));K=rng.choice([7,9,10,11]);G=rng.choice([1,2,3])
    a,l,w=gen(rng,n,m,K,G,True);return n,m,K,G,a,l,w
run("unit weights, single source (seed 21)",21,3000,g_unit_small,False)
run("a in {1,2}, w in {0,1}, single source (seed 22)",22,3000,g_small_int,False)
run("unit weights, all nodes active, larger (seed 31)",31,2500,g_unit_large,True)
