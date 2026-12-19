# Random search for instances with no optimal one-cycle (stack-based) walk; seed 3, 60000 trials.
import random
from study import *
rng=random.Random(3); found={}
for _ in range(60000):
    n=rng.choice([2,3]); m=rng.randint(2,min(5,n*(n-1))); K=rng.randint(3,7); G=rng.choice([1,2])
    arcs,lo,w=gen(rng,n,m,K,G,False)
    best,sups,_=solve(n,arcs,lo,w,K,G)
    if not lasso_optimal_exists(n,arcs,lo,w,K,[0]*n,best,sups):
        key=(n,m,K,G)
        if key not in found: found[key]=(arcs,lo,w,best)
print("smallest keys (n,m,K,Gamma):",sorted(found)[:5])
print("minimum over all counterexample keys found: n =",min(k[0] for k in found),", m =",min(k[1] for k in found),", K =",min(k[2] for k in found),", Gamma =",min(k[3] for k in found),"; number of distinct keys:",len(found))
