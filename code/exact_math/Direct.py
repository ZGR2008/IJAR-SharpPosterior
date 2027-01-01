# Post-hoc / Sensitivity Analysis. Independent exact natural-grid checks.
from TwoFree import TwoFree, Q
def record(v,r):
    s={(0,)*r}
    for x in v:
        s={tuple(sorted(y[:i]+(y[i]+x,)+y[i+1:])) for y in s for i in range(r)}
    return [[x for x in s if x.count(0)==j] for j in range(r)]
def directed(S,T):
    return max(min(max(abs(a-b) for a,b in zip(x,y)) for y in B) for A,B in zip(S,T) for x in A)
for x,h,r in [(430,(20,120,100,100),3),(450,(70,70,100,100),3),(503,(5,6,19,20),3),(400,(10,10,10,10),3),(Q(9001,20),(31,56,141,99),3),(450,(65,95),2)]:
    z=TwoFree(x,h,r)
    n=z.scale*4
    G=record([400*n,400*n]+[100*n]*(len(h)+2),r)
    vals={z.witness,Q(z.s,2*z.scale)}
    for j in z.optimal:
        for t in [j.lo,j.hi]:
            vals.update([t-Q(1,n),t,t+Q(1,n)])
    checks=0
    for u in sorted(vals):
        if not z.lo<=u*z.scale<=z.hi or not 0<u*z.scale<z.s:continue
        V=record([int(x*n),int((800-x)*n)]+[int(a*n) for a in h]+[int(u*n),int(z.s*4-u*n)],r)
        f,b=Q(directed(V,G),n),Q(directed(G,V),n)
        assert (f,b)==z.directed(u)
        assert (max(f,b)==z.infimum)==any(t.lo<=u<=t.hi for t in z.optimal)
        checks+=1
    print(x,h,z.witness,z.directed(z.witness),checks,','.join(map(str,z.feasible(10000))))
