# L37-03 · Review of concentration at a fixed spatial point

26 December 2026 · [Card](L37.md) · [Traces](L37-01-trace.md)
· [Centers](L37-02-center.md)

**Assessment.** Under the stated L31, L33 and L35 inputs I find
(L37.1) supported at either finite maximal end. This includes
the exact radius, the displaced centers in L37-02 (1), and
the intrinsic norms in L37-01 (3)–(4). The weighted supremum
counterexample in L37-01 (12) passes. I derived the exact
radius argument and tested the trace costs before reading
the two calculations. This review concerns those calculations.
It takes the upstream flow estimates as inputs.

## 1. Quantifiers and the decisive step

Use the original coordinates $X=(\tau,z)$ and write
$P=d_X\phi=(v,w)$, $Q(P)=1-v^2+|w|^2$,
$\mathbf g=m+P\otimes P$. Take the maximal L35 Lemma 1
solution with real $H^s\times H^{s-1}$ data, positive uniform
initial margin, $8/3\le s<\infty$, and the additional weight
at equality. For $a=s-1$, $r=\min(a,7/4)$ set
$\gamma=r-1$, $\rho=r-3/2$, $\Delta=r-5/3$. Use
$\epsilon=\sqrt\Delta$ for $\Delta>0$ and $\epsilon=1$ at
equality. All norms use positive components and Lebesgue
measure. With L35 spatial blocks, including zero, put
$$
 d_j^r(V)=2^{rj}\|P_jV\|_2,\quad
 Z(V)=\|(\sqrt{1+j}\,d_j^{5/3}(V))_j\|_{\ell^6},\quad
 A_r(V)=\|V\|_{H^r}+\mathbf1_{\{\Delta=0\}}Z(V).
$$
At a trace $G=P(\tau)$ let $D_h^b(G;x)$ be the infimum of
$A_r(V)$ over ambient rows agreeing with $G(x+h\,\cdot)-p'$
on $B_b$, with $p'$ any constant. Thus $b=8$ gives
$\mathcal A_h$ and $b=1$ gives $\mathcal C_h$ in L37-01.
The weight in the rescaled variable has zero shift.

For each finite end $\tau_*$ the set of points lacking a
regular neighborhood in the sense of L37-01 §4 is nonempty
and compact. Every $x_*$ in this set works simultaneously
for all $A\ge0$ finite, $q_0>0$, all times of existence with
$0<d=|\tau_*-\tau|<1/8$, all real $h\ge d$ and all $x$ with
$$
 |x-x_*|\le h-d,\qquad |G(x)|\le A,\qquad Q(G(x))\ge q_0.
$$
Then $D_h^1(G;x)\ge c(A,q_0)\epsilon$, with only the fixed
profiles allowed in addition. Taking $h=d$ forces $x=x_*$.
Taking $h=R$ dyadic in $(2d,4d]$, $x=x_*$, and using
$D_R^8\ge D_R^1$ gives the card. A common pointwise bound and
margin just at $x_*$ near the end suffice to apply the bound
at every sufficiently late time in the chosen direction.

The first invalid step in a direct argument at $h=d$ would
be to fit an open ball about $x_*$ in all the sections
$B_{d-e}(x_*)$, $0\le e<d$. Their intersection is a single
point. For a fixed trace and any $h>0$ one has instead
$$
 |D_{h'}^b(G;x)-D_h^b(G;x)|
 \le A_r\big(G(x+h'\,\cdot)-G(x+h\,\cdot)\big)\to0
 \quad(h'\to h).                                                  \tag{1}
$$
Add the global difference to any competitor and interchange
the scales. Each fixed dilation is bounded in $A_r$, with
constants uniform for ratios in $[1/2,2]$ by annular overlap
and the finitely many low bands. Truncate the fixed input in
frequency. Both sequence exponents are finite so the tail
is small. On the truncated input use strong continuity of
dilation in $L^2$ and bounded frequency support. Thus a strict
inequality at $h$ persists at some $h'>h$. This also resolves
the boundary $|x-x_*|=h-d$. No rate of convergence of moving
centers to $x_*$ would follow from compactness alone, as the
sequence in L37-02 §7 shows.

## 2. Full-ball data and the intrinsic norms

Here $B=B_b$ with $b=1,8$, $W(y)=G(x+hy)$ and $p=W(0)$.
For each competitor,
$$
 W-p=V-V(0)\ \text{on }B,\qquad
 H=h^{-1}\big(\phi(\tau,x+hy)-\phi(\tau,x)\big)-p_{\rm sp}\cdot y,
 \qquad \partial_y H=W_{\rm sp}-p_{\rm sp}.
$$
The Fourier sample estimate costs
$C\sum_j 2^{-\rho j}d_j^r(V)\le C\|V\|_{H^r}$. In particular
$|V(0)|+\|H\|_{H^2(B)}\lesssim\|V\|_{H^r}$ by integration from
zero and the first derivative of $V$. The same sample power
results if the annulus is partitioned into angle $\theta$
sectors. Each gives $C2^{3j/2}\theta$ by Fourier volume and
the sector sum costs $C\theta^{-1}$ by Cauchy–Schwarz.

A linear operator bounded on $L^2,H^2$ has matrix bound
$$
 2^{rl}\|P_l \mathscr T P_j f\|_2
 \lesssim
 2^{-(2-r)(l-j)_+-r(j-l)_+}d_j^r(f).                             \tag{2}
$$
Use its $L^2$ bound below the input and two derivatives above.
The kernel sums on $\ell^2$ and on weighted $\ell^6$ since
$2-r\ge1/4$ and the weight ratio costs at most
$\sqrt{1+|l-j|}$. This applies to smooth multipliers with
bounded derivatives through order two. The commutator in
L37-02 (2) also passes. For output $l\le j+3$ integration by
parts costs $\|K_l\|_1+\||y|\partial K_l\|_1$ times the
Lipschitz norm, with $K_l$ the projection kernel. For
$l>j+3$ the multiplier must have frequency above $2^{l-4}$
and its tail costs $C2^{-m_0 l}$ in supremum norm for
$W^{m_0,\infty}$ multipliers. The factor $2^j$ on the
input is absorbed by $2^{m_0 j}$.

In particular L36-03 (1) at any center has
$$
 E=\eta(V-V(0))+(0,H\partial_y\eta),\qquad
 A_r(E)+\|\eta H\|_{H^{r+1}}\lesssim D_h^8(G;x).
$$
The second term costs the interior $H^2$ bound, enough
also for $Z$ by the gap $2-5/3$. For the height use $L^2$
at the ball and the estimated gradient on annuli.

To keep the entire ball, let $F_i((b+t)\omega)=(b-it)\omega$
for $0<t<1/6$, $i=1,2,3$. The coefficients $c=(6,-8,3)$
give moments $\sum_i c_i(1,i,i^2)=(1,-1,1)$. Hence
$\sum_i c_i F_i=y$ and, with $J_i=DF_i$,
$$
 \sum_i c_i J_i=I,\qquad
 \sum_i c_i J_i^T M J_i=M,\qquad \sum_i c_i D^2 F_i=0             \tag{3}
$$
for every matrix $M$, since the maps are affine in $i$.
Use the smaller collar when taking the cutoff of L37-02.
The absolute Jacobian $i((b-it)/(b+t))^2$ is uniformly
bounded above and below. An ambient operator taking a row
$(v',w')$ inside to the collar sum of
$(v'\circ F_i,J_i^T w'\circ F_i)$ with coefficients
$\psi(t)c_i$ matches values and first derivatives at $t=0$
by (3) for smooth data. Here $\psi$ equals one near zero
and vanishes near the outer boundary. Keep the inside and
extend by zero beyond the collar. Piecewise differentiation
and density now give both bounds required in (2).
Apply this operator to $V-\zeta V(0)$ with $\zeta=1$ near
$\overline B$, smooth and compactly supported.
For compatibility add the spatial row
$(\partial_y\psi)\sum_i c_i H\circ F_i$ in the collar.
This has the same $H^2$ bound as the cutoff error above.
The result is the gradient of the extended height in its
spatial slots, since the two heights agree at the seam.
This proves L37-01 (6) and L37-02 (6), including the height
ball, without imposing any exterior curl on $V$. Only
the lower slope order is needed for the reflected data.

For the intrinsic test use $\delta_j$ of L37-01 §2, the
square root of $2^{3j}$ times the double integral of squared
differences at separations $\le2^{-j}$. Write
$(p_*,w_j)=(2,1)$ at strict order and
$(p_*,w_j)=(6,\sqrt{1+j})$ at equality. I obtain
$$
 D_h^b(G;x)\simeq \|\partial_y W\|_{L^2(B)}
   +\|(w_j2^{\gamma j}\delta_j(\partial_y W;B))_j\|_{\ell^{p_*}}. \tag{4}
$$
On the whole space with $\|V\|_2$ added, the right side
is equivalent to $A_r(V)$. Indeed input $k$ costs
$C2^k\min(1,2^{k-j})\|P_kV\|_2$ before weights. After
weighting, the two decays away from $j=k$ have rates
$1-\gamma$ and $\gamma$, both at least $1/4$. Conversely
the difference multiplier squared on the $j$th annulus is
$\int_{|y|\le1}|e^{\mathrm i2^{-j}\xi\cdot y}-1|^2\,dy$,
uniformly positive there. The ball uses the added $L^2$ term.
At equality apply $\ell^6\cdot\ell^3\subset\ell^2$ to remove
the weight. Restriction gives one side of (4).

For the reverse bound subtract the mean, putting $f=W-W_B$.
On a convex ball the integrated squared translation difference
at displacement $v'$ costs $|v'|^2\|\partial f\|_2^2$ by
integration along segments. Integrating over all
$|v'|\le2b$ gives $\|f\|_2\lesssim\|\partial f\|_2$. Extend
each component as a scalar by the collar of L37-01 §3.
For $j\ge5$ its gradient differences across the seam involve
only $\partial f(F_i y)-\partial f(y')$ with bounded
coefficients by (3), since $t\le2^{-j}<1/24$. The new
separation is at most $5\cdot2^{-j}$. For two collar points
it is at most $3\cdot2^{-j}$ for each common $F_i$.
Coefficient differences and differences of $f$ itself then
cost $C2^{-j}\|f\|_{H^1(B)}$. The support stops more than
$2^{-5}$ short of the outer boundary. Thus the global
gradient difference is bounded by
$$
 C\big(\delta_{j-3}(\partial f;B)+2^{-j}\|f\|_{H^1(B)}\big).
$$
The normalization loss is only $2^{9/2}$ from the index
shift. The same argument for a reflected primitive uses
the last two cancellations in (3), with its $L^2$ norm
added for cutoff terms. Approximation in $H^1(B)$ for the
row and $H^2(B)$ for the primitive suffices at each fixed
$j$. Sum after passing to individual differences. The five
low outputs use $H^1$ of the extension. This verifies the
weighted converse as well as the ordinary one.

At strict order sum the squared kernels over
$2^{-j}\ge |y-y'|$ for separations at most one. They give
$|y-y'|^{-3-2\gamma}$ up to uniform factors. Longer
separations cost the gradient norm. The physical squared
factors are $h^{-1}$ for that norm and
$h^{2-6+3+2\gamma}=h^{2\rho}$ for the double integral,
as in the card. At equality the weight still uses $j$ at
physical separation $h2^{-j}$. No logarithm of $1/h$ is
inserted into the trace criterion.

## 3. One launch, exterior comparison and continuation

Let $\iota=\pm1$ with $\tau_*=\tau+\iota d$. Assume the
point bounds of §1 at $x$ and $D_h^1<c(A,q_0)\epsilon$.
Use (1) to choose $h'>h$ with $D_{h'}^1<2c(A,q_0)\epsilon$.
For $p=G(x)$ use the compatible extension in §2 on that
scale. In $\sigma=(\tau'-\tau)/h'$, $y=(z-x)/h'$ the
chart is
$$
 (t,\widetilde x)=C_p(\sigma,y)
 =(n_p\sigma,D_p(y+\beta_p\sigma)),\qquad
 D_p^2=I+p_{\rm sp}p_{\rm sp}^T,\quad
 n_p=\sqrt{Q_p}/\det D_p,\quad
 \beta_p=p_{\rm t}D_p^{-2}p_{\rm sp}.
$$
The perturbation row goes to $C_p^{-T}E\circ D_p^{-1}$.
Its velocity before composition is
$n_p^{-1}(E_{\rm t}-\beta_p\cdot E_{\rm sp})$ in **both**
directions. The chart cost in $A_r$ is uniform by bounded
matrices and inverses, bounded frequency overlap and
$d\widetilde x=\det D_p\,dy$. On the enlarged plane family
in L37-02 §5, $0<c_1\le n_p\le1$. Thus the choice of $c$
there keeps this row within L31 eq:lim-small at order $r$.
The resulting $q=dF$ on $|t|\le1$ gives a physical height
$\phi(\tau,x)+h'(p\cdot(\sigma,y)+F(C_p(\sigma,y)))$
through $|\tau'-\tau|\le h'$, with $Q\ge3Q_p/4$.

The physical weak equation uses the flux $Q^{-1/2}m^{-1}P$.
Changing variables gives the flux multiplied by $C_p$ and
the factor $(h')^3/\det C_p$ on the integral. The volume
before overall dilation in the chart is
$\sqrt{Q/Q_p}\,dt\,d\widetilde x$. In physical coordinates
$T=-n\mathbf g^{-1}d\tau'$, $n^2=Q/(1+|w|^2)$,
$\partial_{\tau'}=nT+vw/(1+|w|^2)$ and
$n\,d\tau'\,d\mu_g=\sqrt Q\,d\tau'\,dz$. This keeps the
original foliation. The mixed derivatives in the solved
time row in L37-02 §5 have coefficient
$-2\mathbf g^{0i}/\mathbf g^{00}$ as in L33 Lemma 1.

The launched solution furnishes the L33 Lemma 7 reference.
Localizing the affine slope and the rescaled perturbation
costs a finite constant by (2) at fixed $h'$ and L31
eq:lim-regularity. Use the sixth-power bound at equality,
or $\sup_j\sqrt{1+j}\,2^{-\Delta j}<\infty$ for fixed
$\Delta>0$. The latter constant need not enter $c(A,q_0)$.
The old solution has the margin and local $H^{5/3}$ bounds
on every compact truncation up to elapsed time $e<d$ by
L35. Compare on the cone from $B_{h'}(x)$ in direction
$\iota$ on each such truncation. The agreement of the
whole slope and initial height gives agreement of the
heights. This uses no estimate uniform in $e$ for the old
solution. The new solution now supplies uniform local
bounds on $B_{h'-d}(x)$, an open neighborhood of $x_*$.
For the original dyadic test the cutoff alone gives base
$4R$, duration at least $R/2>d$ and neighborhood $B_{3R}(x)$.

The exclusion of escape to infinity works independently.
Fix the L35 half lifetime for $M=1$, margin $1/2$ and
the given $r$. Choose a time $\tau_{\rm e}$ with remaining
duration $d_{\rm e}$ shorter than this lifetime. Then choose
the spatial cutoff size $L$. For $\zeta_L=1-\chi_1(z/L)$
as in L37-01 §4 the exterior slope is
$$
 \zeta_L P(\tau_{\rm e})+
       (0,\phi(\tau_{\rm e})\partial_z\zeta_L)\to0
                       \quad\text{in }A_r .
$$
For the first term truncate in frequency using (2) uniformly
for $L\ge1$, then apply the product rule in $H^2$ to the
fixed truncated input and use its spatial tails. The other
term costs $CL^{-1}\|\phi(\tau_{\rm e})\|_{H^2}$ in $H^2$.
The same multiplier proof with any even integer above $s$
gives the full state convergence in L37-02 §6. Thus L35
applies with margin at least $1/2$ initially and $3/8$
thereafter. For $|z|>2L+d_{\rm e}$ the base radius about
$z$ can be chosen in $(d_{\rm e},|z|-2L)$. L33 identifies
one common exterior solution there through every truncation.

The set of regular points is open and contains this exterior.
If it were all space, finitely many regular neighborhoods
would cover the compact complement of the exterior. Take a smooth partition
with compact interior cutoffs and a single exterior cutoff
supported strictly in the exterior and equal to one far out.
On the shortest common final interval use the triangle
inequality for the finitely many cutoff slopes in $A_r$.
Take the minimum of the actual margins on the regions of
agreement. This gives a uniform upper bound on $A_r(P)$
and a strictly positive common margin, contradicting L35
eq:fl-restart. There is no need for upper-order continuation
of the reflected graph. Thus the asserted nonempty compact set
exists independently of every test. The local argument above
proves the §1 bound by contradiction at any of its points.

For the global consequence translate L34 eq:asm-square to
$x_*$ at $2d<R\le4d$. The cutoff $E((d/R)\,\cdot)$ is a
competitor in $D_d^1$ with cost $\lesssim R^\rho A_r(G)$,
so $d^\rho A_r(G)\gtrsim_{A,q_0}\epsilon$ whenever the
center bounds hold at $x_*$. This also follows directly
from the next scale check.

## 4. Additional tests and first failures

**Nested balls.** When $|x-x_*|\le h-d$, put $\lambda=d/h$
and $y_0=(x_*-x)/h$. Each ambient competitor $V$ on the
larger ball restricts to $V(y_0+\lambda y)$ on $B_1$ modulo
a constant. For $2^j\le1/\lambda$, subtract the value at
$y_0$ and multiply by a fixed cutoff equal to one on $B_1$.
By Bernstein, the mean value bound and two derivatives the
cost in $H^2$ per block is at most
$C\lambda 2^{(1-\rho)j}d_j^r(V)$. Their sum is bounded by
$C\lambda^\rho A_r(V)$ by Cauchy–Schwarz. For the remaining
blocks use global dilation without the cutoff. Their output
indices are within a bounded distance of $j+\log_2\lambda$,
including the ball, with $L^2$ cost $\lambda^{-3/2}$ and
weight ratio bounded above. This proves
$$
 D_d^1(G;x_*)\lesssim (d/h)^\rho D_h^1(G;x).
$$
Thus with the pointwise hypotheses at $x_*$ one even gets
growth of the larger quotient by $(h/d)^\rho$. The displaced
test in §1 takes the pointwise hypotheses at $x$ instead.

**Uniform enlargement.** Let $\ell=2^{-m}$, $m\ge3$, and
take a smooth $\psi$ supported in $B_{1/8}$ with nonconstant
gradient. Use zero initial height and velocity
$$
 \delta w_m^{-1}\ell^\rho
      \psi\big((y-(1+2\ell)e_1)/\ell\big)
$$
in unit variables, with $w_m$ from (4). This is timelike
with $Q\ge1/2$ for small fixed $\delta$ and gives smooth
L35 traces. The $L^2$ and two-derivative bounds give
$A_r\lesssim\delta$ by (2)'s geometric kernel with input
scale $m$. The quotient on $B_1$ is zero. On enlarging
the physical radius by a factor $1+3\ell$ the entire bump
lies inside. Pairs within its rescaled supporting ball
in the $m$th term of (4) alone give a lower bound
$c\delta$, since the rescaled radius is comparable to $\ell$.
Fixed dilation puts this test at any fixed $d<1/8$.
Thus the trace continuity used in (1) has no uniform
modulus of this kind on bounded trace balls.

**Slope and cutoff.** In L37-01 §5,
$m^{-1}(\kappa,\kappa)=m^{-1}(p,\kappa)=0$ yields constant
$Q=1+\alpha^2$ and vanishing divergence. The cutoff
velocity has modulus below $1/2$, and L33 compares on the
physical cone from $B_{8R}$ in either direction within the
common lifetime. The derivative of the affine slope is
constant, leaving precisely the first term of (4).
In the general tilted-plane test of L37-02 §4 the velocity
support is inside $B_{16h}$ where the height cutoff equals
one. There $Q\ge Q_p-32|p_{\rm sp}||\alpha|$ and outside
the velocity support $Q\ge1$. These tests also check the
differentiated height cutoff. Omitting it leaves transverse
curl terms proportional to $y_1\partial_i\eta$, $i=2,3$.
A velocity bump where $\eta=0$ inside $B_8$ defeats the
reverse estimate from the cutoff to $D_h^8$.

**Weight.** For the train in L37-01 (12) write $k$ for the
number of bumps, $k\le m<2k$. Adjacent centers have distance
$2^{-m}/2$ and the sum of their support radii is
$3\cdot2^{-m}/16$. With $a_m=\delta/\sqrt{1+m}$ the
individual $L^2$ cost is $C a_m 2^{-5m/3}$ and the second
derivative costs $C a_m2^{m/3}$. Hence
$$
 d_j^{5/3}(g_m)\lesssim a_m
       2^{-5(m-j)_+/3-(j-m)_+/3}.
$$
Young's inequality and $\sum_{m=k}^{2k-1}(1+m)^{-1}\le1$
give $H^{5/3}+Z_\infty$ cost $O(\delta)$, with the weight
ratio paid as in (2). Within the $m$th support ball
$\delta_m(\partial_y W;B_1)^2$ receives at least
$c\,2^{3m-6m+5m/3}a_m^2=c\,2^{-4m/3}a_m^2$. Thus (4)
gives a quotient at least $c\delta k^{1/6}$, matched by
the upper bound from the same kernel in weighted $\ell^6$.
The data have zero height and uniformly small velocity.
Even $\delta=k^{-1/12}$ works, making the weaker input
vanish while the quotient grows. A single fixed nonzero
velocity bump away from zero inside $B_1$ also verifies
the shifted-weight failure in L37-01 §5, since its unit
cost is fixed and a nonzero output acquires weight
$\gtrsim\sqrt{k}$ under shift $k$.

These examples disprove the corresponding trace implications.
They leave open whether concentration of the ordinary
unweighted expression at $r=5/3$ is necessary for actual
singular solutions. A launch from that input would first
need a replacement for L31 eq:lim-small at equality and
a check of L33's weighted reference condition.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L37.md) | (L37.1), tests 1–3 | 9A25198C5524 |
| [Traces](L37-01-trace.md) | §§1–5, (1)–(12) | FF2F8846065D |
| [Centers](L37-02-center.md) | §§1–7, (1)–(8) | 1CA474542C66 |
| [Completion](../tex/completion.tex) | §1, Lemma 1, eq:lim-chart, eq:lim-flux, eq:lim-small, eq:lim-regularity, eq:lim-height | 7E3A111AEA50 |
| [Physical cones](../tex/local.tex) | Lemmas 1 and 7, eq:loc-solved, lem:loc-unique | 3336B178A42D |
| [Assembly](../tex/assembly.tex) | §2 Lemma 2, eq:asm-height, eq:asm-square, §4 eq:asm-chart, eq:asm-pull | A0A8C1491A0F |
| [Flow](../tex/flow.tex) | §1 Lemma 1, eq:fl-geometry, eq:fl-norms, eq:fl-data, eq:fl-restart, §7 | 7D2DE3FFE08C |
| [One scale](L36-03-restart.md) | (1)–(4) | 0D0AB56EA4CB |
| [Composition](L36-05-result.md) | One-scale consequence (4)–(5) | 896141FDB35D |
