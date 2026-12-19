import itertools
from study import ncycles
NEG=-10**9
# nodes 0,1,2 ; arcs e01,e12,e20,e21 ; x0 = 0 at node 0 only
arcs=[(0,1),(1,2),(2,0),(2,1)]
lo={(0,1):2,(1,2):1,(2,0):1,(2,1):1}; w={(0,1):1,(1,2):0,(2,0):0,(2,1):1}
K=6;G=2;start=[0]
W=[]
def rec(p):
    W.append(p[:])
    if len(p)-1==K: return
    for a in arcs:
        if a[0]==p[-1]: p.append(a[1]);rec(p);p.pop()
for s in start: rec([s])
print("walks (length<=6) from node 0:",len(W))
def simple(seq): return len(set(seq))==len(seq)
def lasso_strict(p):
    # path from start to v (simple), then q>=1 complete laps of one simple cycle, nothing after
    L=len(p)-1
    for i in range(L+1):
        if not simple(p[:i+1]): break
        for c in range(2,L-i+1):
            if (L-i)%c: continue
            cyc=p[i:i+c]
            if not simple(cyc): continue
            if all(p[i+t]==p[i+(t%c)] for t in range(L-i+1)): return True
    return False
def lasso_tail(p):
    L=len(p)-1
    for i in range(L+1):
        if not simple(p[:i+1]): break
        for c in range(2,L-i+1):
            cyc=p[i:i+c]
            if not simple(cyc) or p[i+c]!=p[i]: continue
            for q in range(1,(L-i)//c+1):
                if not all(p[i+t]==p[i+(t%c)] for t in range(q*c+1)): continue
                if simple(p[i+q*c:]): return True
    return False
res={}
for r in range(G+1):
    for S in itertools.combinations(arcs,r):
        wt={a:lo[a]+(w[a] if a in S else 0) for a in arcs}
        v=lambda p:sum(wt[(p[i],p[i+1])] for i in range(len(p)-1))
        allm=max(v(p) for p in W)
        res[S]=(allm,max(v(p) for p in W if lasso_strict(p) ) if any(lasso_strict(p) for p in W) else None,
                max(v(p) for p in W if lasso_tail(p)),max(v(p) for p in W if len(ncycles(p))<=1))
for S,v in res.items(): print(S,"all/strict-lasso(no tail)/lasso+tail/stack-one-cycle:",v)
best=max(v[0] for v in res.values())
print("JTI =",best)
# optimal walks under optimal supports
for S,v in res.items():
    if v[0]==best:
        wt={a:lo[a]+(w[a] if a in S else 0) for a in arcs}
        val=lambda p:sum(wt[(p[i],p[i+1])] for i in range(len(p)-1))
        print("support",S,"optimal walks:",[(p,len(ncycles(p)),lasso_strict(p),lasso_tail(p)) for p in W if val(p)==best])
# TV value
tv=max(sum(lo[(p[i],p[i+1])] for i in range(len(p)-1))+sum(sorted([w[(p[i],p[i+1])] for i in range(len(p)-1)],reverse=True)[:G]) for p in W)
print("TV =",tv)
