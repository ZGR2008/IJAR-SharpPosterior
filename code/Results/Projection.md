# Multiple prescribed masses and the reverse matching obstruction

**Author-verified mathematics.** Outside the manuscript. All computations are **Post-hoc / Sensitivity Analysis**. Use raw mass units throughout.

## Joint domain and answer

Take $r\ge3$, $H\ge\max(3r-3,4r-7)$ and $400\le x<504$. The active masses are $x,800-x$. Prescribe $m$ of the $H$ helper masses $h_i\in(0,280]$. Require a total helper mass of $100H$, $f=H-m$ and $0\le d=\sum_{i\le m}(100-h_i)\le180 f$. Use all assignments, matched occupied cells, and both directions of record approximation as in the Online Supplement, S6.4 and S7.1. The target record on any occupancy is the set of positive integer hundreds of the correct total. In particular an occupied cell must receive at least 100 even if it contains only one very small helper. Denote the minimum two-sided raw error, or infimum if not attained, by $E$. Put $t=\mathrm{dist}(x,100\mathbb Z)$ and let $P_i$ be the sum of the $i$ largest positive prescribed deficits, padded with zeros.

**Finite formula.** For $m=2,3$ and any $r\ge3$, and also for $m=4$ and any $r\ge4$, the following maximum equals $E$ and a completion attains it. The one-helper case is covered by the [separate line audit (IsolationAudit.md)](earlier proof record; not included in this release). For four prescriptions at three cells use the qualified cases below.

1. Form the core list $C=(x,800-x,h_1,\ldots,h_m,100+d)$. Its last mass is virtual and can exceed 280.
2. Partition this labelled list into $k=\min(r,m+3)$ nonempty blocks in all possible ways. For block masses $M_i$ set $\ell_i=\max(1,\lfloor M_i/100\rfloor)$, $v_i=M_i-100\ell_i$ and $z=\sum_i v_i/100\in\mathbb Z$.
3. Sort $v_{(1)}\ge v_{(2)}\ge\cdots$. Take the maximum $F$ over the partitions of
$$
  \begin{cases}
   \sum_i(-v_i)_+,& z\le0,\\
   \sum_i(v_i)_+-\sum_{i=1}^z v_{(i)},& z>0.
  \end{cases}
$$

| Prescribed | $r=3$ | $r=4$ | $r=5$ | $r=6$ | $r\ge7$ |
|---|---:|---:|---:|---:|---:|
| 2 | 25 | 10 | 1 | 1 | 1 |
| 3 | 90 | 65 | 15 | 1 | 1 |
| 4 | 301 (lower test) | 350 | 140 | 21 | 1 |

These are Stirling numbers of the second kind, independent of $H$. Fewer blocks require no new tests because aggregating a fine grid match provides a coarse match at no larger cost.

## Forward proof and the role of the cap

The positive grid formula follows by removing $-z$ baseline units without emptying a cell when $z\le0$. Such removals are possible since the core has $m+9$ units and at most $m+3$ blocks. The unavoidable deficits occur below 100. When $z>0$, any allocation below baseline can first be raised to baseline by moving units from above-baseline cells without increasing TV. Assign the $z$ excess units to the largest positive residuals, as only the first unit on each such cell reduces excess.

In every completion put all free helpers in the virtual block. Their mass is $100f+d$. Removing $f-1$ hundreds from this block preserves its grid distance. To see this, first add a hundred to any distinguished block already of mass at least 100. A grid solution extends by the same increase. In the reverse operation, if removing a target hundred creates zero, move a unit from a target with at least two. Such a donor exists by the unit count. The distinguished excess falls by 100 and the donor excess grows by at most 100. Iteration proves $E\ge F$ for $f\ge1$. In particular $F\ge\max(P_{r-1},t)$ by isolation.

If $d\le180$, choose one free mass $100+d$ and fill with hundreds. Otherwise take $j=\lfloor d/100\rfloor$ helpers of 200, one of $100+d-100j$, and fill with hundreds. Here $f\ge j+1$ in every claimed case. Match any assignment after removing whole hundred atoms and then restore them at the same cells. Cells supported only by those atoms are restored exactly. The virtual-block argument proves that the forward cost is at most $F$. **Reverse matching still requires proof.**

## Reverse proof

Fix a reference assignment at the nearer uniform-helper anchor. Write the active changes as $\pm t$. Let $c_i$ be helper-slot counts, padding unoccupied cells by zero. They sum to $H$. Assignment of the perturbed helpers to these slots can be chosen separately for each target. Slot permutations keep occupancy because all masses are strictly positive.

For $m\le3$ the [detailed proof (Many.md)](earlier proof record; not included in this release) uses two pairs when $d\le180$. Either a four-slot cell holds all changes or at least two cells hold pairs. If actives are separated, at least one of their cells can hold a pair since $3(r-2)+2<3r-3$. Place opposite net changes $\pm s$ of magnitude at most $P_2$ so one cancels an active change. The cost is at most $\max(P_2,t)$. For $d>180$, write the top three deficits $a\ge b\ge c\ge0$. Pair the first two with $+100$ and $+\min(100,d-100)$. This cancels at least $c+t$ since $a>60$ and $c\le\min(b,100,d-100)$. Hence cost at most $P_2$. These arguments allow prescribed surpluses.

**Four prescribed helpers, $r\ge4$.** Either one cell has at least five slots, or all counts are at most four. In the latter case there are distinct cells with capacities at least three and two. Otherwise $H\le2r$ or $H\le4+(r-1)$, both impossible. In the former case five selected changes fit together, so two groups of sizes three and two also fit if shared.

* Suppose $d\le180$. The four prescribed changes and one compensator sum to zero. If possible put all five together. If the active changes cancel already, groups of sizes three and two cost at most $P_3$ since the group with negative sum contains at most three deficits. If an active cell has at least two slots, choose the two distinct cells to include it. Indeed a cell of size two can face any cell of size at least three, and a unique cell of size at least three can take the larger group. For either required group size, the smallest changes have nonpositive sum and the largest have nonnegative sum. Choose the sign opposing the active change in that cell. Before adding actives the groups cost at most $P_3$. Cancellation gives at most $\max(P_3,t)$. Finally if both separated active cells have fewer than two slots, the other $r-2$ cells hold at most $4r-8$ helpers. Thus one active cell has a slot and a nonactive cell must have four slots since $3(r-2)+2<3r-3$. Put a single nonzero change of opposing sign at the active slot and the other four together. The net magnitude is at most $P_3$ if the single change is negative. For a single positive change, choose the smallest positive. If the only positive exceeds $P_3$ it is the sole compensator of four deficits. In that case use the negative singleton instead, as justified below.

* The exceptional slot pattern requires one active cell with one slot, the other with zero, and all other cells with four slots. If the available slot carries $+t$, use a negative singleton. For the opposite sign and equal anchor masses 400, exchange active labels first. For $450<x<500$, the negative active change is on the 500 anchor. Its cell has mass 600. Place the 300 anchor instead in a former helper-only cell of mass 400 and fill it with one helper. The former 300 cell now needs three helpers. There is another four-slot cell since $r\ge4$. Thus the positive active change can meet a negative singleton. At $x=450$ use the equal anchors. At $t=0$ no cancellation is needed.
* It remains possible that $500<x<504$, so $t<4$ and the only active slot would require a positive change. A positive change larger than $P_3$ requires four positive deficits and a single compensator. Put the smallest deficit $a_4$ in that slot and all four other changes together. This costs at most $a_4+t$. If $P_3\ge a_4+t$ this suffices. Otherwise $2a_4\le P_3-a_4<t$, so $P=P_3+a_4<2t$. Grouping all four deficient helpers and the diminished active atom in one core cell gives grid distance at least $P+t$ because $P+t<12<50$. Thus the same placement is covered by $F$. This checks the only case in which an active sign could be forced. If all five changes vanish, every placement works.
* Suppose $d>180$. Write $a_1\ge\cdots\ge a_4\ge0$ for positive deficits padded by zeros. If $a_1\ge50$, pair the two largest with $+100,+\min(100,d-100)$. The second gain covers at least $a_4$, since $a_4\le d/4$ when positive and $180<d<400$. Thus cancellation is at least $t+a_4$. Otherwise all four are positive and $180<d<200$. Put $+100$ with the largest two and $+(d-100)$ with the third. These fit the three and two slots. The cancellation is $P_3>135$, exceeding $a_4+t$. In either case the total cost is at most $P_3$.

This proves both directions. The one-slot difficulty explains why an unchecked argument based solely on the existence of a three-slot cell and a two-slot cell would be incomplete. The result for four prescriptions relies on $r\ge4$.

## Larger sets and an exact method with two unknown masses

For any number of prescriptions the **lower bound** $F$ holds when $f\ge1$. If $d=100j+\delta$ with $j+1\le f$ and $0\le\delta\le180$, the preceding forward argument works with $j$ changes of 100 and one of $\delta$. Sort the positive and absolute negative helper changes as $b_i,p_i$ in decreasing order and pad by zeros. At least $L=\lfloor(H-r+1)/2\rfloor$ disjoint pairs of helper slots share cells. Therefore a sufficient certificate of exactness is
$$
 P+t-\sum_{i=1}^{L}\min(b_i,p_i)\le F .
$$
Alternatively, if $H>r(k'-1)$ where $k'$ counts nonzero helper changes, all changes can be placed together. These are sufficient tests only. See [reverse limits and a counterexample family (Reverse.md)](earlier proof record; not included in this release). At $H=6,r=3,x=500$ with five prescribed masses of 90 and the last mass 150, the reverse cost is 40 and the forward cost 50. The value $P_2=20$ misses both. This example does not refute equality to $F$.

When $f=2$, [interval intersection (TwoFree.md)](earlier proof record; not included in this release) computes the exact projection for every admissible number of prescriptions, including the case $m=4,r=3,H=6$. In a matched row and column the TV is a maximum of three affine functions of the first free mass $u$, of slopes $0,-1,1$. Take a union over possible matches, then an intersection over requirements in **both** directions. The two free masses must be strictly positive even at the boundary. The implementation handles a singleton at the upper cap. This finite method can be expensive when the number of labels grows.

**Five disjoint optimal intervals.** For $r=3,H=6,x=450$ prescribe $70,70,100,100$. Free masses are $u,260-u$. Isolating both 70s forces cost at least 60. The minimum is 60 and all optimal $u$ form
$$
 [70,90]\cup[100,110]\cup[120,140]\cup[150,160]\cup[170,190].
$$
For example $(70+u,260-u,1070)$ misses the grid at cost 60 for $90<u<100$. The first two cells would both require 200 while the third would require 1100. For $110<u<120$ use $(350+u,780-u,270)$, which would require 500, 700 and 300. Both triples exceed the total 1400. Reflect $u$ to obtain the other two gaps. Isolating $u$ and a 70 requires $u\ge70$, and reflection forces $u\le190$.

For an independently reproducible sufficiency certificate, [Five.py](Code/Five.py) enumerates all $3^8$ ordered assignments on each side. For equal totals on at most three cells TV equals the largest absolute difference. For each affine candidate row $a+cu$ and each grid column $g$ of that occupancy, intersect $|a_i+c_i u-g_i|\le60$ with $[0,260]$. Union first over matches, then intersect over rows and separately over columns. The [certificate](Results/Five.csv) has 2,430 distinct affine rows and 120 labelled columns. Its forward intersection gives precisely the five intervals, while its reverse intersection covers the closure. Restrict to $0<u<260$ at the end. This is a finite computation with integer endpoints, independent of the general implementation.

**What is unresolved.** No proof here asserts the core formula for all $m\ge5$ or all $m=4,r=3,H>6$. An exact but potentially exponential fallback is to enumerate *joint* choices of matches, one per row and one per column. For each choice impose all subset-sum inequalities for TV on the same free vector, fixed occupancy, cap and total. Minimize the common error over closed nonnegative masses. Each closed minimizer is approximable by interpolation with the equal free completion, using the same labelled assignments and their original occupancies. To test attainment at the best infimum, maximize the minimum free mass there in each tied system. Some optimum must be positive for attainment. The closure never authorizes actually emptying an occupied cell. This fallback is a mathematical construction, not a claim of scalable implementation.
