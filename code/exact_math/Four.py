"""Post-hoc / Sensitivity Analysis. Complete records after quotienting cell permutations."""
from Cells import projection
def records(atoms,r):
    s={()}
    for x in atoms:
        w=set()
        for u in s:
            if len(u)<r:
                w.add(tuple(sorted(u+(x,))))
            for i in range(len(u)):
                if i==0 or u[i]!=u[i-1]:
                    w.add(tuple(sorted(u[:i]+(u[i]+x,)+u[i+1:])))
        s=w
    return [[v for v in s if len(v)==k] for k in range(1,r+1)]

def directed(S,T):
    worst=0
    for X,Y in zip(S,T):
        Y=sorted(Y)
        from bisect import bisect_left
        for x in X:
            i=bisect_left(Y,x)
            best=10**9
            for indices in (range(i,len(Y)),range(i-1,-1,-1)):
                for j in indices:
                    y=Y[j]
                    if abs(x[0]-y[0])>=best:
                        break
                    if abs(x[-1]-y[-1])>=best:
                        continue
                    cost=sum(a-b for a,b in zip(x,y) if a>b)
                    if cost<best:
                        best=cost
                    if best<=worst:
                        break
                if best<=worst:
                    break
            worst=max(worst,best)
    return worst


import csv,sys
f=csv.writer(sys.stdout,lineterminator='\n')
f.writerow('r H x fixed free rows targets tests F forward reverse'.split())
cases=[(503,[99]*4),(503,[90,85,75,80]),(499,[60,90,92,94]),(450,[70,72,83,90]),(480,[160,150,20,30]),(400,[100]*4),(430,[10,10,100,100]),(430,[9,10,100,100]),(450,[54]*4),(500,[50]*4),(455,[4,6,8,9]),(503,[1,2,3,4]),(501,[140,10,10,20]),(400,[1,2,3,198])]
for r,H,tests in [(4,9,cases),(4,10,cases[:3]),(5,13,[(503,[99]*4),(450,[54]*4),(500,[10]*4)])]:
 for x,h in tests:
    F,g,n,free=projection(r,H,x,h)
    assert n=={4:350,5:140}[r] and free
    a=[int(i) for i in free];assert a==free
    S=records([x,800-x]+h+a,r);T=records([400,400]+[100]*H,r)
    L,B=directed(S,T),directed(T,S)
    assert L==F and B<=F,(x,h,F,L,B)
    f.writerow([r,H,x,' '.join(map(str,h)),' '.join(map(str,a)),sum(map(len,S)),sum(map(len,T)),n,F,L,B])
