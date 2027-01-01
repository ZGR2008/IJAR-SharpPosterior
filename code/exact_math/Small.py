"""Post-hoc / Sensitivity Analysis. Reproduce Many.md."""

# Post-hoc / Sensitivity Analysis
def parts(n,k,p=(0,)):
    if len(p)==n:
        if max(p)==k-1:
            yield p
        return
    for i in range(min(k,max(p)+2)):
        yield from parts(n,k,p+(i,))

def err(v):
    w=[x-max(1,x//100)*100 for x in v]
    d=sum(w)//100
    if d<=0:
        return sum(max(0,-x) for x in w)
    return sum(max(0,x) for x in sorted(w,reverse=True)[d:])

def f(a,b,t,r):
    p=a+max(b,0)
    d=a+b
    if b<=0:
        u=min(-b,d)
        v=max(-b,d)
        if r==3:
            return max(a,min(a+t,100-t),min(t+v,100-t+u))
        if r==4:
            return min(a+t,100+min(u,max(0,v-t)))
        return min(a+t,100+u)
    if r==3:
        return max(p,min(a+t,100-t),min(p+t,100-max(p,t)),
                   min(a+t,100-max(t-b,p)),min(p+t,100-t-b))
    if r==4:
        return max(p,min(a+t,100),min(p+t,a+100-max(p,t)),
                   min(p+t,100-abs(p-t)),min(p+t,100-t))
    return max(p,min(p+t,100))

pp={r:list(parts(5,r)) for r in [3,4,5]}
n=0
counts={r:0 for r in [3,4,5]}
for a in range(100):
    for b in range(-a,a+1):
        for t in range(51):
            v=[400-t,400+t,100-a,100-b,100+a+b]
            n+=1
            for r in [3,4,5]:
                vals=[]
                for p in pp[r]:
                    g=[0]*r
                    for x,i in zip(v,p):
                        g[i]+=x
                    vals.append(err(g))
                if max(vals)!=f(a,b,t,r):
                    counts[r]+=1
assert not any(counts.values())
print(n,counts)

# Post-hoc / Sensitivity Analysis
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

for r,H,x,h in [(3,6,430,[20,120]),(3,6,400,[3,4]),
                (3,6,503,[5,6,7]),(3,6,450,[10,140,60]),
                (4,9,450,[70,70]),(4,9,450,[50,90]),
                (4,9,470,[10,12,95]),(5,13,450,[10,145]),
                (6,17,449,[25,40,55])]:
    d=100*len(h)-sum(h)
    j=0 if d<=180 else d//100
    full=[x,800-x]+h+[200]*j+[100+d-100*j]+[100]*(H-len(h)-j-1)
    V=records(full,r)
    G=records([400,400]+[100]*H,r)
    C=records([x,800-x]+h+[100+d],r)
    F=max(err(v) for blocks in C for v in blocks)
    L=directed(V,G)
    B=directed(G,V)
    print(r,H,x,h,sum(map(len,V)),sum(map(len,G)),F,L,B,flush=True)
    assert F==L and B<=F
