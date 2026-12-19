# Exhaustive check of Proposition (three-node instance): all walks of length <=6, five supports.
from study import ncycles
arcs=[(0,1),(2,0),(2,1),(1,2)]            # e1,e2,e3,e4
lo={(0,1):2,(2,0):4,(2,1):3,(1,2):0}; w={(0,1):3,(2,0):5,(2,1):4,(1,2):1}; K=6
W=[]
def rec(p):
    W.append(p[:])
    if len(p)-1==K: return
    for a in arcs:
        if a[0]==p[-1]: p.append(a[1]); rec(p); p.pop()
for s in range(3): rec([s])
print("walks:",len(W))
for S in [()]+[(a,) for a in arcs]:
    wt={a:lo[a]+(w[a] if a in S else 0) for a in arcs}
    v=lambda p:sum(wt[(p[i],p[i+1])] for i in range(len(p)-1))
    print(S,max(v(p) for p in W),max(v(p) for p in W if len(ncycles(p))<=1))
print("TV:",max(sum(lo[(p[i],p[i+1])] for i in range(len(p)-1))+max([0]+[w[(p[i],p[i+1])] for i in range(len(p)-1)]) for p in W))
