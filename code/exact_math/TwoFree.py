"""Post-hoc / Sensitivity Analysis. Author-verified exact checks.

Two free positive helpers. Exact rational arithmetic, no I/O except the demo.
Pass integers, fractions or decimal strings, never floating-point inputs.
"""
from fractions import Fraction as Q
from math import lcm
from typing import NamedTuple


def rational(x):
    if isinstance(x, float):
        raise TypeError("Use a decimal string or Fraction, not a binary float")
    return Q(x)


def extend(v, a, capacity):
    if len(v) < capacity:
        yield tuple(sorted(v + (a,)))
    for i in range(len(v)):
        if i == 0 or v[i] != v[i-1]:
            yield tuple(sorted(v[:i] + (v[i]+a,) + v[i+1:]))


def records(atoms, r):
    rows = {()}
    for a in atoms:
        rows = {w for v in rows for w in extend(v, a, r)}
    return rows


def moving(atoms, s, r):
    rows = {(0, s, ())}
    for z in atoms:
        nxt = set()
        for a, b, v in rows:
            nxt.add((a+z, b, v))
            nxt.add((a, b+z, v))
            nxt.update((a, b, w) for w in extend(v, z, r-2))
        rows = nxt
    return rows


def choices(g):
    for i, p in enumerate(g):
        rem = g[:i] + g[i+1:]
        for j, q in enumerate(rem):
            yield p, q, rem[:j]+rem[j+1:]


def tvpart(x, y):
    return sum(a-b for a, b in zip(x, y) if a > b)


def compress(triples):
    """Remove profiles dominated for all u. Keep increasing left intercept A."""
    kept = []
    for A,B,D in sorted(triples, key=lambda t:(t[0],-t[1],t[2])):
        if not any(b >= B and d <= D for _,b,d in kept):
            kept.append((A,B,D))
    return tuple(kept)


def intersect(a, b):
    out = []
    i = j = 0
    while i < len(a) and j < len(b):
        lo, hi = max(a[i][0], b[j][0]), min(a[i][1], b[j][1])
        if lo <= hi:
            out.append((lo, hi))
        if a[i][1] <= b[j][1]:
            i += 1
        else:
            j += 1
    return out


class Interval(NamedTuple):
    lo: Q
    hi: Q
    left_closed: bool
    right_closed: bool

    def __str__(self):
        return ("[" if self.left_closed else "(") + str(self.lo) + "," + str(self.hi) + ("]" if self.right_closed else ")")


class TwoFree:
    """Exact feasible-u projection and minimum or infimum for H=m+2."""
    def __init__(self, x, prescribed, r=3):
        x = rational(x)
        h = tuple(map(rational, prescribed))
        H = len(h)+2
        if not isinstance(r, int) or r < 2 or H < max(3*(r-1), 4*r-7):
            raise ValueError("Outside the assumed r,H grid regime")
        if not 400 <= x < 504 or any(not 0 < a <= 280 for a in h):
            raise ValueError("Invalid active split or prescribed helper")
        d = 100*len(h)-sum(h)
        if not 0 <= d <= 360:
            raise ValueError("Requires 0 <= d <= 360 for this two-free family")
        n = self.scale = lcm(x.denominator, *(a.denominator for a in h))
        s = self.s = int((200+d)*n)
        self.lo, self.hi = max(0, s-280*n), min(280*n, s)
        atoms = (int(x*n), int((800-x)*n)) + tuple(int(a*n) for a in h)
        grid = records((400*n,400*n)+(100*n,)*H, r)
        by_size = [[] for _ in range(r+1)]
        for g in grid:
            by_size[len(g)].append(g)
        fixed = records(atoms+(s,), r)
        # Co-located free labels are independent of u in both directions.
        rev_const = {g:10**9*n*H for g in grid}
        cf = 0
        for v in fixed:
            costs = []
            for g in by_size[len(v)]:
                t = tvpart(v, g)
                costs.append(t)
                rev_const[g] = min(rev_const[g], t)
            cf = max(cf, min(costs))
        self.fixed = cf
        self.combinatorial_lower = Q(cf, n)
        ways = {g:set(choices(g)) for g in grid}
        columns = {g:set() for g in grid}
        self.rows = []
        for a, b, v in moving(atoms, s, r):
            row = set()
            for g in by_size[len(v)+2]:
                for p, q, w in ways[g]:
                    c = tvpart(v, w)
                    l, h0 = p-a, b-q
                    triple = (h0+c, l-c, c+max(0,h0-l))
                    row.add(triple)
                    columns[g].add(triple)
            self.rows.append(compress(row))
        self.cols = [(rev_const[g], compress(columns[g])) for g in grid]
        def least(ts):
            return min((max(D,A-self.hi,self.lo-B) for A,B,D in ts),
                       default=10**9*n*H)
        low = max([cf]+[least(t) for t in self.rows]+
                  [min(c,least(ts)) for c,ts in self.cols])
        self.profile_lower = Q(low,n)
        self.tests = [(None,t) for t in self.rows]+self.cols
        self.tests.sort(key=lambda item:len(item[1]))
        # At u=s/2 both free labels are at least 100. Aligned TV <= P+t.
        upper = sum(max(0,100-a) for a in h)+min(x-400,abs(x-500))
        left, right = 2*low, int(2*n*upper)
        assert left <= right
        while left < right:
            mid = (left+right)//2
            if self._closed(mid,2):
                right = mid
            else:
                left = mid+1
        self.infimum = Q(left,2*n)
        self.closure_minimizers = tuple((Q(a,2*n),Q(b,2*n))
                                       for a,b in self._closed(left,2))
        assert self.closure_minimizers
        self.optimal = self.feasible(self.infimum)
        self.attained = bool(self.optimal)
        self.witness = None
        if self.attained:
            p = self.optimal[0]
            self.witness = (p.lo+p.hi)/2
            assert max(self.directed(self.witness)) == self.infimum

    def _closed(self, e, k):
        if self.fixed*k > e:
            return []
        valid = [(self.lo*k, self.hi*k)]
        for const, triples in self.tests:
            if const is not None and const*k <= e:
                continue
            union = []
            for A,B,D in triples:
                if D*k > e:
                    continue
                a, b = A*k-e, B*k+e
                if a > valid[-1][1]:
                    break
                if b < valid[0][0]:
                    continue
                if union and union[-1][1] >= a:
                    union[-1] = (union[-1][0],max(union[-1][1],b))
                else:
                    union.append((a,b))
            valid = intersect(valid,union)
            if not valid:
                break
        return valid

    def feasible(self, error):
        """All u allowed at the given rational tolerance, preserving open ends."""
        e = rational(error)*self.scale
        k = e.denominator
        return tuple(Interval(Q(a,k*self.scale), Q(b,k*self.scale),
                              a>0, b<self.s*k)
                     for a,b in self._closed(e.numerator,k)
                     if b>0 and a<self.s*k)

    def directed(self, u):
        z = rational(u)*self.scale
        if not (self.lo <= z <= self.hi and 0 < z < self.s):
            raise ValueError("Free helper out of range")
        k = z.denominator
        def cost(ts):
            return min(max(D*k,A*k-z.numerator,z.numerator-B*k) for A,B,D in ts)
        f = max([self.fixed*k]+[cost(t) for t in self.rows])
        b = max(min(c*k,cost(t)) if t else c*k for c,t in self.cols)
        return Q(f,k*self.scale),Q(b,k*self.scale)


if __name__ == "__main__":
    # Post-hoc / Sensitivity Analysis. Reproducible exact checks.
    print("Post-hoc / Sensitivity Analysis | reproducible exact checks")
    for x,h,r,expected in [(430,(20,120,100,100),3,90),
                  (450,(70,70,100,100),3,60),
                  (503,(5,6,19,20),3,189), (400,(10,10,10,10),3,180),
                  (Q(9001,20),(31,56,141,99),3,113), (450,(65,95),2,50),
                  (450,(100,)*7,4,50)]:
        model = TwoFree(x,h,r)
        E = model.infimum
        assert E == expected
        assert not model.feasible(E-Q(1,4*model.scale))
        assert model.feasible(E+Q(1,4*model.scale))
        print("r=%d x=%s h=%s F=%s LB=%s E=%s u=%s"%(r,x,h,
              model.combinatorial_lower,model.profile_lower,E,
              " ".join(map(str,model.optimal)) or "unattained"))
