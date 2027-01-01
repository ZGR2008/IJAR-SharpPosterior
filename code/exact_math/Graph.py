"""Post-hoc / Sensitivity Analysis. Exact independent halfspace checks, Python 3.12."""
from itertools import combinations,permutations
from fractions import Fraction as F
from math import lcm
from collections import Counter
from functools import lru_cache
from sys import stdout
import csv

def graphs():
    edges=list(combinations(range(4),2))
    for n in range(2,7):
        for g in combinations(edges,n):
            if any(len(set(i+j))==4 for i,j in combinations(g,2)):
                yield g
def category(g):
    return 'leaf' if min(sum(i in e for e in g) for i in range(4))==1 else ('clique' if len(g)==6 else 'cycle')
def dot(a,b):return sum(i*j for i,j in zip(a,b))
def cross(a,b):return tuple(a[i]*b[j]-a[j]*b[i] for i,j in ((1,2),(2,0),(0,1)))
@lru_cache(None)
def lp(g,A,c):
    # Unequally oriented scores. The last coordinate is minus the first three.
    n=lcm(A.denominator,c.denominator)
    rows=[]
    for e in g:
        for i,j in permutations(e):
            q=[0]*4
            q[i],q[j]=int(n*(c-2*A)),int(n*(-c-2*A))
            rows.append(tuple(u-q[3] for u in q[:3]))
    vertices=set()
    for a,b,z in combinations(rows,3):
        h=cross(b,z);det=dot(a,h)
        if not det:continue
        v=tuple(sum(t) for t in zip(h,cross(z,a),cross(a,b)))
        if det<0:det=-det;v=tuple(-x for x in v)
        if all(dot(r,v)<=det for r in rows):
            vertices.add(tuple(F(n*u,det) for u in (*v,-sum(v))))
    M=max(sum(abs(u) for u in v)/2 for v in vertices)
    return len(vertices),1/M

def direction(g,A,c):
    # z = twice the shift of the first named label.
    tag=category(g);u=[F(0)]*4
    if tag=='leaf':
        i=next(i for i in range(4) if sum(i in e for e in g)==1)
        j=next(sum(e)-i for e in g if i in e)
        u=[-F(1,4)]*4
        u[i],u[j]=F(1,4)-A/c,F(1,4)+A/c
    if tag=='cycle':
        pair=next(e for e in combinations(range(4),2) if e not in g)
        u=[F(-1 if i in pair else 1,2)for i in range(4)]
    return F(tag=='clique'),u
def verify(g,H,t0,xi,full):
    tau=F(100,3);e=tau+t0;J=5*(3270+200*H)+490;n=H-2
    b=170+(e-4)/2+xi
    h=lambda t:(F(4)-t)*(2*J+3520)/(888*(J-4*t))
    U=lambda t:(170+e-t-b)/h(t)
    ep=sorted({F(0),t0})
    alpha=max(ep,key=lambda t:(U(t),t))
    if xi==F(50,3)-(4-t0)/2-16*(4-t0)/(J-16):assert U(F(0))==U(t0)
    A,c=300+e-alpha,200+2*alpha
    count,incident=lp(g,A,c)
    K=min(228,incident)
    assert K=={'leaf':4*A*c/(4*A+c),'cycle':c,'clique':228}[category(g)]
    Y=110/(b+U(alpha))
    d,u=direction(g,A,c)
    B=300-(1+F(4,n))*(e-alpha)
    o=F(full and B<K)
    if o:
        d=F(0);u=[F(0)]*4;K=B
    T=d+sum(map(abs,u))/2+o
    price=K*T
    lam=min(F(1,100),xi/(2016*T))
    for t in ep:
        if U(t)<U(alpha):
            lam=min(lam,h(t)*(U(alpha)-U(t))/(2016*T))
    y=Y/(1+lam*Y*price/(110*h(alpha)))
    rho=lam*y;m=o*rho
    w=[(1-y)/2+rho*d,(1-y)/2-rho*d]+[(y-m)/4+rho*r for r in u]+[m/n]*n
    assert sum(w)==1 and min(w)>=0 and min(w[:6])>0 and max(w[2:])*2<max(w[:2])
    assert y<1/2 and 2*rho*d<y and y>m*(1+F(4,n))
    ray=[(1-y)/2]*2+[y/4]*4+[0]*n
    assert sum(abs(a-bb) for a,bb in zip(w,ray))/2==rho*T
    def test(t):
        p=e-t
        r=[200-2*p]*4
        # Direct scores, both named transfers and all directed edges.
        low=F(1000)
        for i,j in g:
            for a,b1 in ((i,j),(j,i)):
                r[a]=1000+2*t;r[b1]=600-2*t
                total=dot(r,w[2:6])+m*(200+4*p/n)
                val=total+min(dot(w[:2],pair)for pair in ((556,784),(786,554)))-560
                low=min(val-(1-h(t))*(110-b*y),low)
                r[a]=r[b1]=200-2*p
        return low
    assert min(test(t)for t in ep)>=0 and test(alpha)==0
    assert 110*h(alpha)*(1-y/Y)==K*rho*T
    assert xi*y-1008*rho*T>0
    return [category(g),''.join(str(i)+str(j)+'.' for i,j in g),H,t0,xi,'full cap' if full else 'six',alpha,len(set(U(t) for t in ep))<len(ep),count,incident,K,y,rho*T]
if __name__=='__main__':
    f=csv.writer(stdout,lineterminator='\n')
    f.writerow('class graph H t0 slack budget rightmost tied vertices incident optimal y deviation'.split())
    G=list(graphs())
    assert Counter(map(category,G))=={'leaf':27,'cycle':9,'clique':1}
    for g in G:
        for H in (3,4,5,7,10):
            J=5*(3270+200*H)+490
            for t in [F(0),F(1,100),F(5,3),F(399,100),4-F(1,10**12)]:
                tie=F(50,3)-(4-t)/2-16*(4-t)/(J-16)
                for xi in (F(1,10**15),tie,(tie+F(50,3))/2,F(50,3)):
                    for full in (False,True):
                        f.writerow(verify(g,H,t,xi,full))

