# Unit nominal weights, widths in {0,1}, SINGLE source: instance with no stack-based one-cycle optimal walk.
from study import ncycles, NEG
arcs=[(0,1),(1,0),(1,2),(2,0),(0,3)]          # 2-cycle 0<->1, 3-cycle 0->1->2->0 (share arc (0,1)), sink arc (0,3)
lo={a:1 for a in arcs}; w={a:0 for a in arcs}; w[(0,3)]=1
K=6; G=1; n=4
def walks(starts):
    out=[]
    def rec(p):
        out.append(p[:])
        if len(p)-1==K: return
        for a in arcs:
            if a[0]==p[-1]: p.append(a[1]);rec(p);p.pop()
    for s in starts: rec([s])
    return out
for label,starts in (("single source {0}",[0]),("all nodes active",[0,1,2,3])):
    W=walks(starts); best=-1; rows=[]
    for S in [()]+[(a,) for a in arcs]:
        wt={a:lo[a]+(w[a] if a in S else 0) for a in arcs}
        v=lambda p:sum(wt[(p[i],p[i+1])] for i in range(len(p)-1))
        allm=max(v(p) for p in W); one=max(v(p) for p in W if len(ncycles(p))<=1)
        rows.append((S,allm,one)); best=max(best,allm)
    print(label,"walks:",len(W),"JTI:",best); [print("  ",r) for r in rows]
    S=((0,3),); wt={a:lo[a]+(w[a] if a in S else 0) for a in arcs}
    v=lambda p:sum(wt[(p[i],p[i+1])] for i in range(len(p)-1))
    print("   optimal walks under {(0,3)}:",[(p,sorted(ncycles(p))) for p in W if v(p)==best])
