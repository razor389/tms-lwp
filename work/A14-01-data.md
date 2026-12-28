# A14-01 · Consecutive cutoffs in the original graph coordinates

21 December 2026 · [Card](A14.md) · [Variation](A14-01-variation.md) · [Cell proof](A14-01-cells.md) · [Tail](A14-01-tail.md) · [Result](A14-01.md)

## Admissibility before differentiation

Use $s=7/4$, $\mathcal H^l=H^{l+1}\times H^l$ on $\mathbb R^3$,
$D=(\phi_0,\phi_1)$ real, $g_{\rm in}=q[D]=(\phi_1,\partial_x\phi_0)$.
Take $\|D\|_{\mathcal H^s}\le A<\infty$, $Q(g_{\rm in})\ge q_*>0$.
Use $g_{\rm in}$ only for this initial covector and $g$ for
the slice metric. We can assume $0<q_*\le1$ since $g_{\rm in}$
vanishes at spatial infinity. Fix the [A13 (C1)–(C4)](A13-01-charts.md)
parameters $P=C_{\rm emb}A$, $M=A$, $A_1=P+1$, $q_1=3q_*/4$,
and the **same** dyadic radius $R$ there. Thus $I=[-R,R]$.
Take $b_*,d_0,\epsilon,\delta$ from that choice and
[A13 (B1)–(B2)](A13-01-balls.md). All constants allow $A,q_*$
and the fixed profiles.

Let $\rho,S_j,P_j$ be as in [A14](A14.md). In particular $0\le\rho\le1$.
Fourier Cauchy–Schwarz on $|\xi|>2^j$ gives
$$
 \|(1-S_j)g_{\rm in}\|_\infty+\|P_{j+1}g_{\rm in}\|_\infty
   \le C A2^{-j/4}
 \tag{D1}
$$
by integrating $|\xi|^{-2s}$ there. Fix $J_0\ge\max(1,\log_2(1/R))$
large enough that $C A2^{-J_0/4}<\min(1,b_*,d_0)/4$.
A further increase at the single order $s$ will be specified for
[the reverse second-form estimate](A14-01-recovery.md). No choice
depends on a higher order or on a higher data norm.

For $i>J_0$ write
$$
 D^\theta=(S_{i-1}+\theta P_i)D,\quad
 G_i=P_i g_{\rm in},\quad h_i=\|G_i\|_2,\qquad 0\le\theta\le1 .
$$
Every such datum has slope in the Fourier ball $|\xi|\le2^{i+1}$.
The multiplier lies in $[0,1]$ by convex combination, including
on the transition, so $\|D^\theta\|_{\mathcal H^s}\le A$.
The slope differs uniformly from $g_{\rm in}$ by at most $b_*/4$
by convexity and (D1). Since $(2A_1+1)b_*\le q_*/4$, we have
$$
 Q(q[D^\theta])\ge 3q_*/4 .
$$
In particular the full segment lies in the enlarged class of
A13 (C1). The original data bound on the margin need not be
preserved by $S_i$ itself. A13 (C4), (E1)–(E6) apply on $I$
with $Q(d\phi^\theta)\ge q_*/2$ for all solutions, since those
estimates were proved for the enlarged class. This step uses
the room in the original choice of $R$.

## Scaled estimates for a smooth family

Let $q^{(j)}$ denote the physical solution slope for $S_jD$,
$\Delta_i$ the value at label $i$ minus that at $i-1$, and
$W_i=\Delta_i q$. For every integer $m\ge1$ we have
$$
 \boxed{\displaystyle
 \sum_{a=0}^m 2^{-ai}\|\partial_{t,x}^a W_i\|_{C_I L^2}
      \lesssim_m h_i .} \tag{D2}
$$
Take $p=c=0$, $\Lambda=2^i$ and $H=200(m+1)$ in
[the background calculation](A14-01-background.md). These
solutions are smooth by persistence in A13. The low line of
(B2) follows from A13 (2) at $s$, $\sigma=11/18$, $\gamma=1/696$.
The high line follows at $l=H$ since
$$
 \|q[D^\theta]\|_{H^H}\lesssim_H A\Lambda^{H-s}.
$$
Only this last bound uses the support of the initial background.
The uniform margin and the slope embedding give the compact
coefficient bounds. At step $h$ of the segment, exhaustion
in [A13 (S1)](A13-01-stability.md) gives
$\|d\phi^{\theta+h}-d\phi^\theta\|_{C_I L^2}\lesssim h h_i$,
which is (V4). The scaled difference datum in [V5](A14-01-variation.md)
costs
$$
 J_m(G_i)=\sum_{a=0}^m2^{-ai}\|\partial_x^a G_i\|_2
       \lesssim_m h_i
$$
by Plancherel on the initial frequency ball. This proves (D2).
The case $h_i=0$ gives equality of slopes by the low comparison.
In particular (A14) holds for every integer $m>l$, also when
only the base order is used for admissibility.

For the field tuple $\mathscr F=(\partial q,\Theta,\mathbf\Gamma,k)$,
$$
 \boxed{\displaystyle
 \sum_{a=0}^{m-1}2^{-(a+1)i}
        \|\partial_{t,x}^a\Delta_i\mathscr F\|_{C_I L^2}
         \lesssim_m h_i .} \tag{D3}
$$
In (B1) and $k_{ab}=-n(q)\mathbf\Gamma^0_{ab}$ each entry is
a smooth coefficient of $q$ times a slot of $\partial q$.
Extend the coefficients smoothly off the compact timelike
range by a cutoff supported in the open timelike region before
taking differences. Each term after $a$ derivatives has total
positive jet order $a+1$. Difference the products one factor at
a time. A differenced jet of order $b$ costs $C_m 2^{bi}h_i$
in $C_I L^2$ by (D2), with $b=0$ for a coefficient difference
by the bounded derivative of the extension. All remaining jets
cost $C_m2^{(a+1-b)i}$ together in $L^\infty$ by (B6).
This proves (D3) with every time slot included.

## Comparing two inputs at the same cutoff

Let $D^0,D^1$ now denote any two original data in the bounded
family. For $j\ge J_0$ put
$h=\|S_j(q[D^1]-q[D^0])\|_2$. The same (D2)–(D3) bounds hold
for the difference of their two solutions at label $j$, with
$i,h_i$ replaced by $j,h$. Indeed the two truncated initial
margins are at least $q_*-q_*/16$ by the stronger choice in (D1).
If $h$ is small depending only on $A,q_*$, their slopes are
uniformly close since
$$
 \|S_j(q[D^1]-q[D^0])\|_\infty\lesssim (2A)^{6/7}h^{1/7}.
$$
For $h>0$ split the Fourier integral at $(2A/h)^{1/s}$,
using $L^2$ below and $\dot H^s$ above. For $h=0$ use (S1).
Thus for small $h$ the segment stays in the enlarged class
and the same proof applies. For $h$ above that fixed positive
threshold, the separate bounds in (B2), (B6) give the estimates
by the triangle inequality, allowing a factor inverse to that
threshold. This avoids any interpolation through distant slopes.
