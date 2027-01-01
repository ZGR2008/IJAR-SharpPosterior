# Sharp constants with the graph, dimension and slack held fixed

**Author-verified mathematical note.** This note is outside the article. The uniform result in [N7](Sensitivity.pdf#page=12) only needs matching edges and one exceptional dimension. The finer classification here uses every admissible edge. All computer checks are **Post-hoc / Sensitivity Analysis**.

## Domain and normalization

Use N5–N6 in full. In particular, there are two observed cells, $H\ge3$, a final support cap $6\le s\le H+4$, no abstention and no clipping. The graph $G$ of possible active pairs spans four vertices with a perfect matching. Both orientations of each edge and all compatible assignments are permitted. Require
$$
\tau=100/3,\quad 0\le t_0=e-\tau<4,\quad 0<\xi\le50/3,\quad b=170+(e-4)/2+\xi .
$$
With $J=5(3270+200H)+490$ set
$$
 h(t)=\frac{(4-t)(2J+3520)}{888(J-4t)},\qquad U(t)=\frac{170+e-t-b}{h(t)}.
$$
Write $U_*=\max(U(0),U(t_0))$, $Y=110/(b+U_*)$. Let $\alpha$ be the rightmost maximizing endpoint. For $t_*$ either maximizing endpoint, consider the largest $C$ such that
$$
 C\,\mathrm{TV}(w,w(W))\le110h(t_*)(1-W/Y)
$$
whenever $W=\mathrm{TV}(w,w^0)>0$ and $\ell_R(w)\le b$. Here $w^0$ splits weight equally on the two named rivals. The action $w(y)$ shares $1-y$ equally on the named pair and $y$ equally on the four vertices.

## Result

Set $A=300+e-t$, $c=200+2t$, $n=H-2$. Define
$$
 K_G(t)=\begin{cases}
 4Ac/(4A+c)&G\text{ has a leaf},\\
 c&G\text{ has no leaf and is incomplete},\\
 228&G=K_4 .
 \end{cases}\qquad
 B_s(t)=\begin{cases}
 +\infty &s<H+4,\\
 300-(1+4/n)(e-t)&s=H+4 .
 \end{cases}
$$
Then
$$
 \boxed{C=\frac{h(t_*)}{h(\alpha)}\min\{K_G(\alpha),B_s(\alpha)\}.}
$$
The infinity convention drops a dominated term, even when outside weights are permitted. For either choice of endpoint the optimum is attained at positive TV. If the coefficient has to work at both endpoints, omit the ratio. At $\xi=0$ every passing action has zero deviation from symmetry by the limiting test in N6. There is no finite largest coefficient on this slice alone.

## Necessity of the endpoint tests

N6 forces $W=y$, where $y$ denotes total unnamed weight. Both named coordinates and all four vertices are positive. Let $m$ be total weight on the other $n$ labels, $z$ the named difference and $u_i=w_i-(y-m)/4$ on the vertices. Define $T=\sum|u_i|/2$. By the triangle inequality the deviation is at most $|z|/2+m+T$.

Write $p=e-t$. At either endpoint assign both idle masses $100-p$ and compensate on a least-weight outside label. The latter has score $200+4p$, all remaining outside scores are 200. Their total weighted score is at most $200m+4pm/n$. When $s<H+4$ at least one outside weight vanishes, so the aggregate is exactly $200m$. The incident mean is $500-p$. Relative to symmetric weights the outside charge is thus at least $B_s(t)m$ under full budget, and $(300-p)m$ otherwise. The latter coefficient exceeds 228.

Testing both named transfers on every oriented edge gives
$$
 G_t(y)=110-(170+e-t)y-(1-h(t))(110-by)
 \ \ge\ \max(114z,-116z)+B'm+P_t(u),
$$
where $B'$ is the applicable finite charge and
$$
 P_t(u)=\max_{ij\in G}\big\{-2A(u_i+u_j)+c|u_i-u_j|\big\}.
$$
Indeed the active scores are $800\pm c$, the idle scores $200-2p$. The named score pairs after transfer are $(556,784)$ and $(786,554)$. The choice of compensator is common across attacks. The named charge is at least $228|z|/2$.

* For any perfect matching, let the two residual sums be $a/2,-a/2$ with $a\ge0$, and the absolute differences $d_+,d_-$. Then $L=\max(cd_+-Aa,cd_-+Aa)\le P_t(u)$ and $Aa\le L$. Consequently $2T=\max(a/2,d_+)+\max(a/2,d_-)\le2L/c+a/2$. This yields the leaf bound.
* Without a leaf the missing edges form a matching. There are two parts of size two with all cross edges. Write their residuals as $q/2\pm u,-q/2\pm v$ with $u,v\ge0$. The two minima give $P_t\ge2A(u+v)+c|q-u+v|$. Since $T\le|q|+u+v\le|q-u+v|+2(u+v)$ and $A>c$, this is at least $cT$.
* In a clique the two lowest residuals sum to at most $-2T/3$. With one negative residual the next smallest is at most $T/3$. With two or three negative residuals the claim follows by summing the two largest magnitudes among them. Thus $P_t\ge4AT/3\ge228T$.

At $\alpha$, $G_\alpha(y)=110h(\alpha)(1-y/Y)$. This proves validity including the stated change of normalization.

## Sharpness under all inputs

For the three graph directions take the explicit constructions in [Six, §4 (Six.md)](earlier proof record; not included in this release). In the table $A=A_\alpha$, $c=c_\alpha$. Perturb $w(y)$ by $\rho$ times the chosen zero-sum direction. Denote its TV norm by $T_*$ and its charge by $P(t)$. Choose the direction giving the smaller coefficient.

| Direction | Changes before multiplication by $\rho$ | $T_*$ | $P(t)$ |
|---|---|---|---|
| Leaf | leaf $1/4-A/c$, its neighbour $1/4+A/c$, others $-1/4$ | $1/4+A/c$ | $\max(2c_t A/c-A_t,A_t)$ |
| Incomplete without leaf | a nonedge $-1/2,-1/2$, remaining two $1/2,1/2$ | $1$ | $c_t$ |
| Clique | named pair $(1,-1)$ | $1$ | 228 |
| Outside, full budget only | each outside $1/n$, each incident $-1/4$ | $1$ | $300-(1+4/n)(e-t)$ |

Any extra edge in the leaf case connects its neighbour to a vertex of residual $-1/4$. Replacing the smaller leaf residual by $-1/4$ cannot increase the charge since $2A_t>c_t$. In the clique the opposite named tilt costs 232 per TV unit. Equal outside weights remove the compensator's identity. Thus $P(\alpha)/T_*=\min(K_G(\alpha),B_s(\alpha))$.

Choose a positive $\lambda$ no larger than $1/100$, $\xi/(2016T_*)$, and $h(t)(U_*-U(t))/(2016T_*)$ at each **nonbinding** endpoint. Put
$$
 y=\frac{Y}{1+\lambda YP(\alpha)/(110h(\alpha))},\qquad \rho=\lambda y .
$$
All six required weights are positive, $W=y$ and the TV deviation is $\rho T_*$. Indeed $Y<0.29$ by N6 and each incident direction has magnitude below 2. Dividing $G_t(y)$ by $y$ gives $h(t)(U_*-U(t))+\lambda P(\alpha)h(t)/h(\alpha)$. This covers nonbinding endpoints since $P(t)\le1008T_*$. At $\alpha$ there is equality. At a nontrivial tie, $P(0)/P(\alpha)\le1+t_0/A_\alpha$ but
$$
 h(0)/h(t_0)-1=t_0(1-16/J)/(4-t_0)>t_0/A_\alpha .
$$
The left test therefore passes as well.

For the target $q=(110-by)\Gamma_s(v)/(\Lambda F(504))>0$, the largest adjusted coefficient belongs to a named rival. Its value is at least $(1-y)/2-q$, whereas the other group is bounded by $0.54y-2q$. The candidate is cheapest. Transferring 230 realizes the worst adjusted payoff. For $x\le500$ use the active half-spread bound 200, idle lower bound $100-e$ and benchmark ratio at most $1-h(0)$. In the outside construction only the sum of outside scores matters. Lower idle scores are worse since both idle weights exceed each outside weight. From 500 to $500+t_0$ the idle lower bound becomes $100-e+t$. Each oriented lower margin using that bound is concave by convexity of $1-h(t)$. Endpoints suffice.

On the upper piece the symmetric lower margin on the closed extension is $110-[170+(e-t)/2]y-(1-h(t))(110-by)$. It is concave and at least $\xi y$ at both ends. The left end gains $(\tau/2)y$ over the closed lower branch and the right value is $\xi y$. The perturbed charge costs at most $1008\rho T_*\le\xi y/2$ since all rival scores after either transfer lie in $[0,1008]$. The action passes every test and attains the required ratio. The limit 504 is never added to the state space.

## Consequences and falsification attempts

Both finite terms in the minimum are nondecreasing in $t$. At $\xi=50/3$ the binding endpoint is zero. A matching alone achieves the least graph bound. Unless $H=3,s=7$, either a zero outside coordinate exists or $n\ge2$ and $B_s(0)\ge300-3e>188$. In contrast the matching coefficient at zero is below 175. The exceptional pair is unique after minimizing over graphs and slack. Raising the cap to seven at $H=4$ does not recover the old constant.

For $e=100/3$ and positive slack, a six-support matching gives $4000/23$, a four-cycle gives 200 and a clique gives 228. The [exact computation](Code/Graph.py) enumerates vertices of the three-dimensional body $P_t(u)\le1$ and checks both endpoint tests using raw transfer scores. This finite check is separate from the continuous proof.
