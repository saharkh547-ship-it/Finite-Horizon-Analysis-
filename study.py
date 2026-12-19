import random, itertools, sys, json, time
NEG=-10**9
def det_value(n,arcs,wt,K,x0):
    F=list(x0); best=max(x0)
    for _ in range(K):
        G=[NEG]*n
        for (u,v) in arcs:
            if F[u]>NEG//2: G[v]=max(G[v],F[u]+wt[(u,v)])
        F=G; best=max(best,max(F))
    return best
def all_opt_walks(n,arcs,wt,K,x0,target):
    # enumerate all walks (length<=K) with value==target (exact)
    out=[]
    adj={v:[a for a in arcs if a[0]==v] for v in range(n)}
    # bound: prune using optimistic DP value to go
    # reach[k][v]= max gain obtainable with k remaining steps from v
    rem=[[0]*n for _ in range(K+1)]
    for k in range(1,K+1):
        for v in range(n):
            rem[k][v]=max([0]+[wt[a]+rem[k-1][a[1]] for a in adj[v]])
    def rec(v,k,val,path):
        if val==target: out.append(path[:])
        if k==0: return
        for a in adj[v]:
            nv=val+wt[a]
            if nv+rem[k-1][a[1]]>=target:
                path.append(a[1]);rec(a[1],k-1,nv,path);path.pop()
    for s in range(n):
        if x0[s]>NEG//2:
            if x0[s]+rem[K][s]>=target: rec(s,K,x0[s],[s])
    return out
def ncycles(nodes):
    stack=[];cs=set()
    for v in nodes:
        if v in stack:
            i=stack.index(v);c=tuple(stack[i:]);m=min(range(len(c)),key=lambda j:c[j]);cs.add(c[m:]+c[:m]);stack=stack[:i+1]
        else: stack.append(v)
    return cs
def tv_value(n,arcs,lo,w,K,G):
    F=[[0]*(G+1) for _ in range(n)];best=0
    for _ in range(K):
        Fn=[[NEG]*(G+1) for _ in range(n)]
        for (u,v) in arcs:
            for g in range(G+1):
                Fn[v][g]=max(Fn[v][g],F[u][g]+lo[(u,v)])
                if g: Fn[v][g]=max(Fn[v][g],F[u][g-1]+lo[(u,v)]+w[(u,v)])
        F=Fn;best=max(best,max(max(r) for r in F))
    return best
def solve(n,arcs,lo,w,K,G,x0=None):
    x0=x0 or [0]*n
    best=-1;sups=[];cnt=0
    for r in range(G+1):
        for S in itertools.combinations(arcs,r):
            cnt+=1
            wt={a:lo[a]+(w[a] if a in S else 0) for a in arcs}
            v=det_value(n,arcs,wt,K,x0)
            if v>best: best=v;sups=[S]
            elif v==best: sups.append(S)
    return best,sups,cnt
def lasso_optimal_exists(n,arcs,lo,w,K,x0,best,sups):
    # does some optimal support admit an optimal walk with <=1 distinct simple cycle?
    # NOTE: value of walk under support S counts S-deviations; optimum value=best
    for S in sups:
        wt={a:lo[a]+(w[a] if a in S else 0) for a in arcs}
        for p in all_opt_walks(n,arcs,wt,K,x0,best):
            if len(ncycles(p))<=1: return True
    return False
def gen(rng,n,m,K,G,unit):
    allp=[(u,v) for u in range(n) for v in range(n) if u!=v]
    arcs=rng.sample(allp,m)
    if unit: lo={a:1 for a in arcs}; w={a:rng.randint(0,1) for a in arcs}
    else: lo={a:rng.randint(0,4) for a in arcs}; w={a:rng.randint(0,5) for a in arcs}
    return arcs,lo,w
if __name__=="__main__":
    rng=random.Random(7)
    res={}
    for unit in (False,True):
        N=0;fail=0;gap=0;ex=None;multi_sup=0;t0=time.time()
        for _ in range(1500):
            n=rng.choice([3,4,5]);m=rng.randint(n,min(9,n*(n-1)));K=rng.choice([5,6,7,8]);G=rng.choice([1,2,3])
            arcs,lo,w=gen(rng,n,m,K,G,unit)
            best,sups,cnt=solve(n,arcs,lo,w,K,G)
            tv=tv_value(n,arcs,lo,w,K,G)
            N+=1; gap+= best>tv; multi_sup+=len(sups)>1
            if not lasso_optimal_exists(n,arcs,lo,w,K,[0]*n,best,sups):
                fail+=1
                if ex is None or (n,m,K)<(ex[0],ex[1],ex[2]): ex=(n,m,K,G,arcs,lo,w,best)
        res['unit' if unit else 'general']=dict(N=N,TI_gt_TV=gap,no_optimal_lasso=fail,multiple_opt_supports=multi_sup,example=ex,sec=round(time.time()-t0,1))
    [print(k, {a:(b if a!="example" else repr(b)) for a,b in v.items()}) for k,v in res.items()]
