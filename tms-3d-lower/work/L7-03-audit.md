# L7-03 · Independent audit of the interval count

24 December 2026 · [L7.A–C](L7.md) · [M0.B](M0.md) · [Conventions](../notes/notation.md)

**Verdicts.** (L7.1)–(L7.2) and the mixed bounds are supported.
The two bootstrap improvements hold on a given smooth exact graph
for $\gamma>\gamma_\sigma=\sigma+\alpha/2$. At equality the
weighted conclusions in [L7-04 (1)](L7-04-result.md) are supported.
The unweighted (L7.3) at equality and (L7.4) remain open on graphs.
Both implications fail for the scalar inputs in L7.C.
I first derived the count, mixed norms, weighted return to a face
and dense test, then checked L7-01, L7-02 and L7-04. See
[the separate audit](M0-08-audit.md) for the Jacobi pairing.

## Quantifiers and the two cut costs

Use the original slices in $y=C_p X$, renamed $(t,x)$,
$|p|\le A_1$, $Q_p\ge q_1>0$, $Q(p+C_p^Tq)\ge Q_p/2$,
$q=dF\in C(J,H^\infty)$ a smooth exact solution, $J$ closed,
$0<|J|\le1$, $2/3\le\gamma\le3/4$ and
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$.
Fix $1/2\le\sigma<1$, $\beta=1/(1+\sigma)$,
$\alpha=2\beta-1$ and $C_0\ge2$.
Write $K\subseteq J$ for any closed interval of length $h>0$,
$X=\mathcal I_\sigma(K)$, $H=H_\gamma(K)$,
$a_l=\mu_l^\gamma b_l(K)$ and $c_j=\lambda^\gamma D_j(K)$
using [L6-04 (2)](L6-04-result.md), $\lambda=\mu_j=2^j$.
Use positive component norms, $dt,dx$ and either time direction.

Constants can depend on the plane bounds, fixed exponents,
profiles, $C_0$ and positive gaps used. All are uniform in
intervals, higher norms, planes, time directions and truncations.

Put $M=2^k$, $x_l=\mu_l^\sigma\|P_lq(t)\|_\infty$ and
$A_k=M^{2\sigma-1}\mathcal J_k(K)$. Then
$$
 \begin{aligned}
 M^{\sigma-1}\Lambda_k&=\sum_l
  2^{-(1-\sigma)(k-l)_+-\sigma(l-k)_+} x_l,\\
 c_j&=\sum_l 2^{-(1-\gamma)(j-l)_+-\gamma(l-j)_+} a_l .
 \end{aligned}                                                     \tag{R1}
$$
These identities follow by splitting each minimum into both
orders, including $l=0$. Thus $\sum_k A_k\lesssim_\sigma X$
and $\|c\|_2\lesssim H$ by Young, with the time suprema already
inside $b_l$. At $\sigma=1/2$ recover
$\sum_k\mathcal J_k(K)\lesssim\mathcal I(K)$.
The first kernel loses summability as $\sigma\uparrow1$.

At $0\le k\le j$, $j\ge1$, write
$U(I)=M^2|I|/\lambda$, $V(I)=\lambda\mathcal J_k(I)/M$.
Then $D^2=UV$ exactly. Cut in increments $\tau\le\min(1,\eta_0)$
of $U+V+\mathcal I$ for the fixed $k$, retaining the shorter
last piece if positive. This gives
$$
 N_{j,k}\le1+\tau^{-1}(U(K)+V(K)+\mathcal I(K)).
$$
Continuous strictly increasing accumulation works from either
face even for arbitrarily many bursts. Each cell has
$M(1+M|I|)\le 2\lambda$, $D,V,\mathcal I(I)\le\tau$.

For each cell fix an interior $t_*$ by
$|I|\Lambda_k(t_*)^2\le2M\mathcal J_k(I)$ using continuity.
The same anchor serves both signs and all restrictions in L6.
No trace of a comparison wave is matched across cuts.
At $k=\lfloor\beta j\rfloor$,
$U+V+\mathcal I\lesssim_\sigma\lambda^\alpha(|I|+\mathcal I_\sigma(I))$
since $1-2\sigma\beta=\alpha$. Hence (L7.1) and the count
$N_j\le1+c^{-1}\lambda^\alpha(h+X)$ follow by cutting the latter
measure at $c\lambda^{-\alpha}$, with $c$ fixed sufficiently small.

For $X\le1$ we also have a choice with
$$
 N_j\lesssim 1+\lambda^\alpha R_j,\qquad
 \|R\|_{\ell^{1/\beta}}\lesssim_\sigma h^{1-\beta}X^\beta .
                                                                    \tag{R2}
$$
Indeed for $X>0$ the ratio
$F=U(K)/V(K)=h2^{2(1+\sigma)k-2j}/A_k$
grows by factors from four to sixteen as $k$ increases, since
$1\le \Lambda_{k+1}/\Lambda_k\le2$ where nonzero.
Choose the last $k\le j$ with $F\le1$.
If there is none, use $k=0$ and both costs are $\le h/\lambda$.
If $k=j$, both are $\le\mathcal J_j(K)\lesssim1$.
Charge these to the constant as well as $\mathcal I(K)$.
Take $k=0$ also if $X=0$. Otherwise $1/16<F\le1$ gives at most
two $j$ per selected $k$ and
$$
 U(K)+V(K)\lesssim U(K)^{1-\beta}V(K)^\beta
   =\lambda^\alpha h^{1-\beta}A_k^\beta .
$$
Use $R_j=h^{1-\beta}A_k^\beta$ on these indices, zero elsewhere.

Sum by (R1). As $1-\beta\ge\alpha$,
$N_j\lesssim1+(\lambda h)^\alpha$. This proves
[L7-04 (4)–(6)](L7-04-result.md) for the count.
Both upper bounds also balance in the explicit choice of L7-01 after
(13), namely $M\simeq\lambda^\beta h^{-\beta/2}$ for
$\lambda h\ge1$, permitted by $3\beta/2\le1$.

## Mixed norms and the positive sum

Let $p_t=p_*>2$ be finite with $1/p_*+1/p_x=1/2$.
For any admissible count $N_j$ set $m_*=\min(N_j,\lambda h)$.
Sum L6-04 (1)–(2), (18)–(19) over disjoint interiors,
dividing the row $\lambda q$ by $\lambda$ before squaring.
For ordinary time this gives
$$
 \begin{aligned}
 \int_K x_j^2\,dt
 &\lesssim\lambda^{2(\sigma-\gamma)}
   \sum_I\log(1+\lambda|I|)c_j(I)^2\\
 &\le\lambda^{2(\sigma-\gamma)}
    N_j\log(1+\lambda h/N_j)c_j^2,\\
 \|P_j V_j\|_{L^{p_*}_K L^{p_x}_x}
 &\lesssim \lambda^{2/p_*} m_*^{1/p_*}D_j(K).
 \end{aligned}                                                     \tag{R3}
$$
The second line is concavity, giving (L7.2). The third uses
$\sum_I\min(1,\lambda|I|)\le m_*$. The same third line holds
for a one-form with $\mathcal E_K(G)$ in place of $D_j(K)$.
Only spatial outputs are projected. At $\lambda h\le N_j$,
$N_j\log(1+\lambda h/N_j)\simeq\lambda h$.
On the ball use Bernstein, costing $h^{1/p_*} D_0(K)$
or $\int_K x_0^2\lesssim h b_0(K)^2$.

For $L^{p_*,2}_K$ the third line admits the factor
$$
 \min\{N_j,1+\log_+(\lambda h/N_j)\}^{1/2-1/p_*}.
$$
Indeed split $\int_0^h (t^{1/p_*}f^*(t))^2 dt/t$
for the spatial norm $f$ at $t=m_*/\lambda$.
Below use $\|f\|_\infty\lesssim\lambda^{3/p_*}D_j(K)$
by L6-04 (18), above apply Hölder and (R3).
Alternatively add local Lorentz squares by subadditivity of the
distribution raised to $2/p_*$. This checks L7-01 (8).
Its flat lower test has volume $s_i/\lambda^2$ on each spatial
box and amplitude $\lambda/\sqrt{s_i}$ on time length $s_i$.
Together these give $(\lambda^2/s_i)^{1/p_*}$ in $L^{p_x}$.
The separate level ranges for durations with ratio $4^{p_*}$
therefore cost the claimed power after adding squares.
Allowing independent restarts is essential to that test.

Suppose $X\le1$, $\Delta=\gamma-\gamma_\sigma\ge0$ and
$r=2/(1-\beta)$. Combine (R2)–(R3). The constant in (R2) costs
$\lambda^{-2(\gamma-\sigma)}\log(1+\lambda h)\lesssim
 h^{2(\gamma-\sigma)}$ before $c_j^2$ since
$0<2(\gamma-\sigma)<1$. Set
$z_j=\sqrt{1+j}\lambda^{-\Delta}c_j$.
The other term costs $\sum_j R_j z_j^2$ since
$\alpha-2(\gamma-\sigma)=-2\Delta$. Thus
$$
 X\lesssim h^{2(\gamma-\sigma)}H^2+h^{1-\beta}X^\beta\|z\|_r^2,
 \qquad X\lesssim h^{2(\gamma-\sigma)}H^2+h\|z\|_r^r .
                                                                    \tag{R4}
$$

Here Hölder uses $\beta+2/r=1$, then Young absorbs $X/2$.
For $\Delta>0$ bound the sum instead by
$C_\sigma\sup_j[(1+j)2^{-2\Delta j}]\|c\|_2^2$ to prove
(L7.3) under its exact assumptions, with cost $O_\sigma(1+\Delta^{-1})$.

For the return to either face $t_0$ of $J$ assume
$\mathcal I_\sigma(J)\le\eta\le1$ and set
$e_{\rm in}=\|q(t_0)\|_{H^{1+\gamma}}$.
L2-04 (1), (9)–(10) give $E\lesssim H_\gamma(J)\lesssim e_{\rm in}$,
using $\mathcal I(J)\le\eta$. The first inequality uses only
finite overlap and the slope terms. L2 also applies at
$\gamma_\sigma\in[2/3,\gamma]$. With weights
$2^{-\nu|l-i|}$ for fixed $0<\nu<1/4$ the L2 gap is
$\ge1/4-\nu$. Retaining the $i$th output gives
$$
 \mu_i^{\gamma_\sigma} b_i(J)
 \lesssim \sum_l 2^{-\nu|l-i|}
     \mu_l^{1+\gamma_\sigma}\|q_l(t_0)\|_2.
$$
Apply (R1) at $\gamma_\sigma$ to obtain
$\|z\|_r\lesssim\|(\sqrt{1+l}\mu_l^{1+\gamma_\sigma}
\|q_l(t_0)\|_2)_l\|_r$. Multiplying each kernel by
$\sqrt{1+|i-l|}$ preserves summability and bounds the weight ratio.
This recovers L7-04 (7)–(8) and the candidate with $\gamma$ in
the weighted sequence. For $\Delta>0$ this trace bound costs
$C_\Delta e_{\rm in}$ by $\ell^2\subset\ell^r$.

Capped weights $\omega_l=((8+\min(l,L))/(8+L))^{1/2}$ have
successive ratios $\le\sqrt{9/8}<2^{1/8}$ and backward ratios
$\le1$. The L2 gap is at least $1/8$. Multiply by $\sqrt{8+L}$
then apply monotone convergence for the stronger square norm.
With that norm at equality, the original count and (R3) give
a quadratic bound. In L7-01 (12) the estimate with
$h^{2(\gamma-\sigma)}+h+X$ follows even for large $X$ by
subadditivity of $n\log(1+\lambda h/n)$, using the constant
and nonconstant parts of the original count separately.

Choose the L6 and L2 thresholds first and then decrease
$\varepsilon$ to give $Q(p+C_p^Tq)\ge3Q_p/4$ by
[L0-01 (G1)–(G3)](L0-01-geometry.md). Given $\eta\in(0,1]$,
choose the stated trace sizes small so $E\le\varepsilon/2$
and the right side of (R4) after Young at $h=1$ is $\le\eta/2$.
This uses no additional norm for $\Delta>0$.
On intervals starting at $t_0$ the running $E$ is continuous,
and uniform convergence of the sum for $B_\sigma^2$ follows from
the bounded smooth $H^4$ norm and $\mu_l^{2\sigma+3-8}$ decay.
The initial sizes are $e_{\rm in},0$. Thus no first exit can
occur through either bound or through $Q_p/2$. This is a
continuity argument on the given graph only.

## The finite time threshold

By (R2)–(R3), the ordinary mixed cost is at most
$$
 C h^{\alpha/p_*}\lambda^{(2+\alpha)/p_*-\gamma}
  \min(1,(\lambda h)^{(1-\alpha)/p_*}) c_j .
$$
For $\gamma>(2+\alpha)/p_*$ the geometric decay sums absolutely
even with the extra Lorentz factor.

At $p_*=3$ and $\gamma=(2+\alpha)/3$ the ordinary bound for
a fixed component $f$ has a direct proof.
At fixed time set $S_n=\sum_{j\le n}P_j f$, $S_{-1}=0$.
Expand $\int|S_n|^6$ and choose the two largest indices
$j\ge l$, breaking ties by slot. For a nonzero integral,
$\mu_j/2\le 10\mu_l$ when $j>0$ by support, so $j-l\le4$.
The other four sums independently become $S_l$ or $S_{l-1}$
or their conjugates, according to the tie rule.
Hölder gives, with $T_*=\max_{n\le n_*}\|S_n\|_6$,
$$
 T_*^6\lesssim T_*^4
   \sum_{0\le j-l\le4,\ j\le n_*}\|P_j f\|_6\|P_l f\|_6
 \lesssim T_*^4\sum_{j\le n_*}\|P_j f\|_6^2.
$$
Divide when nonzero and pass to the limit by smooth convergence.
Minkowski in $L^{3/2}_K$ yields
$\|f\|_{L^3_K L^6_x}\lesssim h^{\alpha/3}H$.
For all finite $p_x\ge2$ the Taylor argument of L7-01 and L7-04
gives the corresponding square bound. The derivative on the
lower cutoff in its linear term costs
$\sum_{l<j}\mu_l\|P_l f\|_{p_x}$, paid by the $1/\lambda$
from annular inversion. No inverse is used on the ball.
A row $\lambda q$ is assessed separately at each scale.

Two refinements clarify which summations are absolute.

* At $\gamma=(2+\alpha)/3>\gamma_\sigma$ choose $\sigma'>\sigma$
  sufficiently close that $\gamma>\sigma'+\alpha/2$ with the
  original $\alpha$. The old grid already gives
  $\mathcal I_{\sigma'}(K)\lesssim H^2$ by multiplying (R3)
  by $\lambda^{2(\sigma'-\sigma)}$ and summing with that gap.
  This is $\le1$ after reducing $\varepsilon$ by L2.
  The new count has $\alpha'<\alpha$, yielding strict geometric
  decay for the absolute sum.
* At the joint equality put $w_j^*=1+j$ and
  $R'_j=R_j/h^\alpha$. Then $\|R'\|_{1/\beta}\lesssim1$.
  For $\lambda h>1$, (R2)–(R3) including the Lorentz factor give
  a bound for $h^{-\alpha/3}\|P_j f\|_{L^{3,2}_K L^6_x}$ by
  $$
    C c_j\big[(\lambda h)^{-\alpha/3}
         (1+\log(\lambda h))^{1/6}
          +(w_j^*)^{1/6}(R'_j)^{1/3}\big].
  $$
  The first weight is uniformly square summable, as is
  $(\lambda h)^{(1-\alpha)/3}$ below this range.
  With the capped-weight limit $\sqrt{w^*}c\in\ell^2$, even
  the second term sums absolutely by Hölder since
  $(w^*)^{-1/3}\in\ell^{1/(1/2-\beta/3)}$.
  With only $\sqrt{w^*}c\in\ell^r$ the second term square-sums,
  since $2/r+2\beta/3+\beta/3=1$ and
  $(w^*)^{-2/3}\in\ell^{3/\beta}$.

  The squared Lorentz norm on spatial norms is subadditive on
  their squares, as proved in L7-01 after (14) by integrating
  the supremum of the integral over sets of given length.
  Thus the fixed fields have the $L^{3,2}_K L^6_x$ estimate
  at joint equality under the stronger trace in L7-04 (1).

The two thresholds agree at $6\sigma^2+\sigma-3=0$, giving
$s=(25-\sqrt{73})/6$. At $\gamma=3/4$, $\sigma=11/18$
the respective gaps are $19/1044$ and $1/348$.
At $\gamma=2/3$, $\sigma=1/2$, the mixed cost for $p_*=3$
is $\lambda^{1/9} c_j$ at unit length, giving $\lambda^{2/9}$
on squaring the estimate.

## Equality and the numerical implication

Set $\gamma=\gamma_\sigma$ in range. On $[0,1]$ take $a_l,x_l$
constant on every restriction. For $0\le l\le n$ use
$a_l=\delta(1+l)^{-1/2-1/r}$ and $x_l^2=m/(1+l)$,
$m=\delta^r$, with zero entries above $n$.
Form $\Lambda_k$ using $\mu_l^{-\sigma}x_l$. Since
$M^{2\sigma-1}\mathcal J_k(I)\ge |I|x_k^2$, at any active
$j\ge1$ and every $k\le j$ the two budgets give
$$
 d=|I|\lesssim
 \min\left(\lambda/M^2,M^{2\sigma}(1+j)/(\lambda m)\right)
 \le \lambda^{-\alpha}((1+j)/m)^\beta.
$$
Use powers $1-\beta,\beta$ on the two bounds. With $d_*$ a large
fixed multiple of the last expression,
$\log(1+\lambda d_*)\gtrsim1+j$.

By monotonicity of $d/\log(1+\lambda d)$,
$$
 \frac{d x_j^2}{\log(1+\lambda d)}
 \lesssim\lambda^{-\alpha}m^{1-\beta}(1+j)^{\beta-2}
 =\lambda^{-\alpha}a_j^2\le\lambda^{-\alpha}c_j^2.               \tag{R5}
$$
This covers every admissible interval. The ball satisfies
$x_0\le b_0$. The ratio $x_j^2/a_j^2=m^{1-2/r}(1+j)^{2/r}$
is bounded by $C\lambda^{1-\alpha}$ as required by Bernstein.
The positive-measure variant passes too, since a measure supported
on $I$ has ratio of total to maximal window mass at scale
$1/\lambda$ at most $1+\lambda d$.
Use (R5), monotonicity of $y/\log(1+y)$ and
$\log(2+y)/(1+y)\gtrsim\log(1+y)/y$ for $y>0$.

Take $\delta\downarrow0$, choosing the least $n$ for which
$\sum_l x_l^2\ge\eta/2$ for fixed small $\eta>0$.
Then $\sum_l x_l^2\le\eta$, $\log(1+n)\simeq\eta/m$ and
$\|a\|_2\lesssim\delta$. The ratio $c_n/a_n$ is bounded
by summing the exponential kernel in (R1) against
$(1+|n-l|)^{1/2+1/r}$. Thus $x_n^2/c_n^2\to\infty$.
The decreasing sequence $\sqrt{1+l}\,a_l$ has
$\ell^{r,v}$ quasi-norm comparable to
$\delta(1+\log(1+n))^{1/v}$, tending to zero for all $v>r$
including infinity. Its strong $r$-power sum stays comparable
to $\eta$. This verifies [L7-04 (9)](L7-04-result.md)
and excludes that weakening of (R4) for these numerical inputs.

## Adaptive cells and the sparse tests

I checked [L7-02 (3)](L7-02-endpoint.md) by the following more
general calculation. Start with the common small-$\mathcal I$
roots there. In a cell of length $d$ choose the largest dyadic
$M\le\min(\lambda,\sqrt{\lambda/d})$. Bisect if $V(I)>\tau$.
The roots have mass small enough that $M=\lambda$ always stops.
On a split cell $M^2 d\le\lambda<4M^2d$, hence
$$
 \lambda^{-(1-\sigma)}d^{-\sigma}
 \simeq M^{-2(1-\sigma)}/d
 \lesssim_\tau M^{2\sigma-1}\mathcal J_k(I).
$$
For fixed $k$ there are at most two $j$ at a given cell and
only finitely many since $\lambda<4M^2$. All such split cells
in each root belong to a common dyadic tree. Select those
minimal by inclusion. Ancestors cost a geometric sum in $1/d$,
and minimal cells have disjoint interiors. Thus the sum of
the displayed charges over all $(j,I)$ is $\lesssim X$ by (R1).
Each proper leaf has at most twice the charge of its parent.
The charge on a leaf equals
$\int_I(\lambda^{-\alpha}/d)^{1/\beta}\,dt$.
This gives (R2) after Hölder in time with the common root count
in the constant. At $\sigma=1/2$ the powers are $3/2$ and $3$
for the joint time and frequency Hölder step of L7-02 (4).
Every observation can keep its own $D_j(I)$ in this argument.

In L7-02 (6) the rounding gives
$\lambda^{2/3}\simeq\mu Y_i^{-1/3}$ at consecutive active
indices. Below or at $\mu$ the mass test gives
$d\lesssim\mu/(\lambda Y_i)$, above it the length test gives
$d\lesssim\lambda/\mu^2$.

Both are $O(\lambda^{-1/3}Y_i^{-2/3})$.
Monotonicity as in (R5) gives precisely (7) there since
$Y_{i+1}\le Y_i$. At $M=\mu$ summing the geometric tails
against $\sqrt{Y_r/Y_i}\le\sqrt{1+|r-i|}$ gives the matching
upper count. This also tests the failure of weighted square
norms with exponent below $1/2$ on the scalar data.
In the last example after (9), consecutive indices give
$\mu\simeq\lambda^{2/3}$ and $Y_{i+1}=2Y_i$, hence
$d\lesssim\lambda^{-1/3}/Y_i$, still sufficient there.
At the last three indices $4m,6m,9m$ the old equal lengths
at the last two outputs have $U=1$ and $V\lesssim\delta$
at their respective preceding cutoffs. Thus $D^2\lesssim\delta$,
and those counts are indeed admissible and necessary up to
fixed factors for that numerical test.

## Product powers and the open graph question

Write $\mu\le\lambda$ for the two spatial input scales.
I checked L7-02 (8)–(9) against M0-05 (R5)–(R7) and
M0-06 (1)–(4). On a single free evolution the mixed pairs
$(4,4),(12/5,12)$ give $h^{1/3}(\mu/\lambda)^{1/6}$
on Hessian energies weighted by $\lambda^{2/3},\mu^{2/3}$.
With independent equal-length restarts on the unit interval,
this upper bound is multiplied by $d_\lambda^{-1/4}d_\mu^{-5/12}$.
The lower separated test uses high and low amplitudes
$\lambda/\sqrt{d_\lambda}$ and $\mu/\sqrt{d_\mu}$ on a fixed
time proportion with volume $d_\lambda/\lambda^2$,
assuming $\lambda d_\lambda,\mu d_\mu\ge1$ and
$\mu\sqrt{d_\lambda/\lambda}\le1$.

The cube root of the volume and the two weights yield
$(\mu/\lambda)^{1/3}d_\lambda^{-1/6}d_\mu^{-1/2}$.
This agrees up to the logarithm with the bound from
$(6,3),(2,\infty)$ in L7-02 (8).
At $d_\lambda=\lambda^{-1/3}$ and $\mu=\lambda^{2/3}$,
the lower orders are $\lambda^{1/9}$ for $d_\mu=d_\lambda$,
$\lambda^{1/18}$ for $d_\mu=\mu^{-1/3}$ and
$\lambda^{-2/9}$ on one common short interval.
The diagonal lower order after independent restarts is
$\lambda^{-1/3}d_\lambda^{-1}\sqrt{\log(\lambda d_\lambda)}$
for large $\lambda d_\lambda$.

In velocity variables the signed symbol is
$(1-v\cdot w)^2=|v-w|^4/4$ for either choice of each sign.
The sheet Jacobian $1-v\cdot w$ gives the third angular power
after squaring, dividing and taking the root. The low cap area
gives one more power. At low spatial output $M\ll\lambda$
the $L^1_x\to L^3_x$ cost is $C M^2$, including the ball.
Opposite signs force $|v-w|\lesssim M/\lambda$ for comparable
inputs and gain the fourth power by the bounded partner sum.
On a genuine sheet $L'=\mathbf g^{-1}du=b^{-1}L$,
$L=T+N$, so the principal partner slot is $b^{-2}\Theta(L,L)$
and its squared weight is $nb^{-3}$ in $dt\,d\mu_\gamma\,du$.
These comparisons supply no graph flux estimate.

The first unsupported improvement in the original grid at
$\gamma=2/3$, $\sigma=1/2$ is
$\sum_j(1+j)c_j^2\lesssim H^2$, already false by concentrating
$a$ at one high index. For the optimized grid the unresolved line
on a single graph is
$$
 \mathcal I(J)\stackrel{?}{\lesssim}H_{2/3}(J)^2.
$$
The per-index test (L7.4) would suffice because its left side
is independent of the partition. A stronger falsifiable repair
would be $R_j\lesssim (1+j)^{-1}$ at each $j$ in (R2) for some
admissible graph grid. The sparse model excludes deriving this
repair from the numerical inequalities alone. The exact single
interval examples [M0-01 (B2)](M0-01-slope.md) have ratio
$\mathcal I(J)/H^2\simeq\lambda^{-1/3}(1+j)\to0$.
Independent restarts have no trace matching and the numerical
tests prescribe no graph. Neither disproves the open graph bound.
No smooth extension, construction, rough comparison or localization
is assumed in this audit.

## Checked versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Conventions](../notes/notation.md) | Chart and spatial blocks | F19C3033D2F3 |
| [L7](L7.md) | Setting and A–C | B359D4E548DC |
| [M0](M0.md) | Conditional count, A–C | BABAB7C2EDEA |
| [Geometry](L0-01-geometry.md) | (G1)–(G5) | C4F7A45D3F07 |
| [Frame](L0-04-result.md) | (1)–(3), (7)–(8) | D3AA92EC7352 |
| [Propagation](L2-04-result.md) | (1), (4)–(6), (9)–(10) | D13B131FD99B |
| [Observation](L6-04-result.md) | (1)–(2), (18)–(19), ball | 314073B00788 |
| [Slope](M0-01-slope.md) | (B1)–(B3) | B243BBADBE83 |
| [Slope review](M0-02-audit.md) | (R10) | 3EA64DD3DFEB |
| [Flat estimates](M0-04-flat.md) | (1)–(2) | 63D619FC11F0 |
| [Product review](M0-05-audit.md) | (R5)–(R7) | 3077C3DD93FF |
| [Signed product](M0-06-result.md) | (1)–(4) | 5B80C7E86235 |
| [Count](L7-01-count.md) | (1)–(14) and mixed powers | 217B497A3356 |
| [Adaptive cells](L7-02-endpoint.md) | (1)–(9), both sparse tests | 4A7842805A0A |
| [Synthesis](L7-04-result.md) | (1)–(9), mixed threshold and dense test | 8BC8E2A85622 |
