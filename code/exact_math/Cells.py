"""Exact projection, raw units. Post-hoc / Sensitivity Analysis. Python 3.12."""
from fractions import Fraction as Q
from itertools import combinations
from functools import lru_cache
from math import comb

def partitions(v,k,g=()):
    if not v:
        if len(g)==k:yield g
        return
    if len(g)+len(v)<k:return
    x,*w=v
    if len(g)<k:yield from partitions(w,k,g+(x,))
    for i in range(len(g)):
        yield from partitions(w,k,g[:i]+(g[i]+x,)+g[i+1:])
def round_cost(g):
    base=[max(1,x//100) for x in g]
    w=sorted([x-100*l for x,l in zip(g,base)],reverse=True)
    z=sum(w)//100
    assert sum(w)==100*z and sum(g)>=100*len(g)
    return sum(max(0,t) for t in w[z:]) if z>0 else sum(max(0,-t) for t in w)
def projection(r,H,x,h):
    if not isinstance(r,int) or not isinstance(H,int) or r<3 or H<max(3*r-3,4*r-7):raise ValueError("r,H")
    if any(isinstance(a,float)for a in [x,*h]):raise ValueError("use fractions, integer values or strings")
    x=Q(x);h=list(map(Q,h))
    m=len(h);f=H-m;d=100*m-sum(h)
    if not (1<=m and f>=1 and 400<=x<504 and all(0<a<=280 for a in h) and 0<=d<=180*f):raise ValueError("domain")
    C=[x,800-x,*h,100+d];k=min(r,len(C));F=Q(-1);count=0
    for g in partitions(C,k):
        count+=1;a=round_cost(g)
        if a>F:F=a;witness=g
    t=min(x-400,abs(x-500))
    for j in range(f):
        if not 0<=d-100*j<=180:continue
        free=[200]*j+[100+d-100*j]+[100]*(f-j-1)
        changes=[a-100 for a in h+free]
        p=sorted([-a for a in changes if a<0],reverse=True)
        b=sorted([a for a in changes if a>0],reverse=True)
        L=(H-r+1)//2
        R=sum(p)+t-sum(min(a,b1)for a,b1 in zip(p[:L],b))
        if H>r*(len(p)+len(b)-1):R=min(R,t)
        if (m<=3 or (m==4 and r>=4)) and (j==0 or d>180 and j==d//100):R=min(R,F)
        if R<=F:return F,witness,count,free
    return F,witness,count,None # lower bound only when no reverse certificate

def sorted_records(v,r):
    S={()}
    for x in v:
        A=set()
        for g in S:
            if len(g)<r:A.add(tuple(sorted(g+(x,))))
            for i in range(len(g)):
                A.add(tuple(sorted(g[:i]+(g[i]+x,)+g[i+1:])))
        S=A
    return S
def directed(S,T):
    return max(min(sum(max(u-v,0)for u,v in zip(a,b))for b in T if len(a)==len(b))for a in S)
if __name__=='__main__':
    import csv,sys
    f=csv.writer(sys.stdout,lineterminator='\n')
    f.writerow('r H x prescribed F obstruction partitions free forward reverse'.split())
    for r,H,x,h in [(3,6,430,[20,120]),(3,6,450,[70,70,100,100]),(4,9,450,[70,70]),(4,9,450,[50,90]),
                    (3,6,503,[5,6,7]),(3,6,Q(9001,20),[Q(1,4),Q(105,2),103]),
                    (3,6,500,[50,60,80,90]),(3,6,500,[90]*5),
                    (3,6,500,[99]*5),(3,6,500,[10,10,10,10])]:
        F,g,count,free=projection(r,H,x,h)
        if free is None:free=[Q(100*H-sum(h),H-len(h))]*(H-len(h));status='test'
        else:status='certificate'
        S=sorted_records([x,800-x,*h,*free],r);T=sorted_records([400,400]+[100]*H,r)
        a,b=directed(S,T),directed(T,S)
        assert a>=F
        if status=='certificate':assert F==a and b<=F
        if len(h)==5:assert (a,b)==(5*(100-h[0]),4*(100-h[0]))
        f.writerow([r,H,x,' '.join(map(str,h)),F,' '.join(map(str,g)),count,status+' '+' '.join(map(str,free)),a,b])
    for m,ns in [(2,[25,10,1]),(3,[90,65,15,1])]:
        for i,k in enumerate(ns):
            F,g,n,free=projection(i+3,30,450,[85]*m)
            assert n==k and free

