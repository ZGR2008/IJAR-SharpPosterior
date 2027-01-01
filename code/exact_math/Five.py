"""Independent labelled certificate, Post-hoc / Sensitivity Analysis. Python 3.12."""
from itertools import product
from collections import defaultdict
from functools import reduce
import sys,csv

def union(intervals):
    out=[]
    for l,r in sorted(intervals):
        if l>r:continue
        if out and l<=out[-1][1]:out[-1]=(out[-1][0],max(r,out[-1][1]))
        else:out.append((l,r))
    return out
def inter(a,b):return union((max(l,i),min(r,j)) for l,r in a for i,j in b)
def total(X,pos):
    z=[0,0,0]
    for x,i in zip(X,pos):z[i]+=x
    return tuple(z)
def support(v):
    return tuple(i for i,x in enumerate(v)if x)
def verify():
    # Ordered cells, no sorting, no usage of the grid rounding lemma.
    pat=list(product(range(3),repeat=8))
    grid=defaultdict(set)
    for p in pat:
        g=total([400,400]+[100]*6,p)
        grid[support(g)].add(g)
    cols=defaultdict(list)
    rows={}
    for p in pat:
        a=total([450,350,70,70,100,100,0,260],p)
        c=total([0]*6+[1,-1],p)
        mask=tuple(sorted(set(p)))
        key=a,c,mask
        if key in rows:continue
        A=[]
        for g in grid[mask]:
            lo,hi=0,260
            for y,d,z in zip(a,c,g):
                if d==0:
                    if abs(y-z)>60:lo,hi=1,0
                else:
                    mid=d*(z-y)
                    lo=max(lo,mid-60);hi=min(hi,mid+60)
            if lo<=hi:
                A.append((lo,hi));cols[g].append((lo,hi))
        rows[key]=union(A)
    assert len(cols)==sum(map(len,grid.values()))
    f=reduce(inter,rows.values());b=reduce(inter,map(union,cols.values()))
    opt=inter(f,b)
    assert opt==[(70,90),(100,110),(120,140),(150,160),(170,190)]
    # Two singleton 70s and everything else in one occupied cell force error >=60.
    assert min(max(abs(a-b) for a,b in zip((70,70,1260),g)) for g in grid[(0,1,2)])==60
    yield ['side','offset_or_grid','u_slope','feasible_closure_at_60']
    for tag,val in [('both',opt),('forward',f),('reverse',b)]:
        yield [tag,'','',val]
    for (a,c,_),v in sorted(rows.items()):yield ['row',a,c,v]
    for g,v in sorted(cols.items()):yield ['column',g,'',union(v)]
if __name__=='__main__':csv.writer(sys.stdout,lineterminator='\n').writerows(verify())
