# D18a · Stability for two smooth solutions

23 December 2026 · [Question](D18.md) · [Common lifespan](D14-energy.md) · [Linearized estimate](D17-geometry.md)

## 1. Statement

Fix an affine plane with $|p|\le A_1$, $Q_p\ge q_1>0$.
Use one normalized harmonic graph chart as in the
conventions at the end. Write $I=[-1,1]$,
$F[t]=(F(t),\partial_t F(t))$ and
$\mathcal H^b=H^b_x\times H^{b-1}_x$. For data
$D=(D_0,D_1)$ write $q[D]=(D_1,\partial_x D_0)$.
Take $D,\widetilde D$ in every $\mathcal H^m$,
$m$ a positive integer. Put
$$
 E_\sigma=\max_{D'\in\{D,\widetilde D\}}
                  \|q[D']\|_{H^{1+\sigma}},\qquad
 E_{1/3}\le c .
$$
Only the perturbation slopes must be small. Let $F,\widetilde F$
be the solutions of D14a on $I$ from these data at zero.
Set $\Delta F=F-\widetilde F$, $D_* =D-\widetilde D$.
For a closed subinterval $K\subset I$ of length $0<h\le1$ use
$$
 S(K)=L^{20/3}_K L^5_x,\qquad S_0(K)=L^8_K L^{14/3}_x .
$$
Norms use $dt,dx$ with time outermost on the full spatial plane.

**Proposition.** For $c$ sufficiently small,
$$
\begin{aligned}
 \sup_{t\in I}\|\Delta F[t]\|_{\mathcal H^{1/2}}
   &+h^{-1/20}\|\Delta F\|_{S(K)}
    +h^{-3/56}\|\Delta F\|_{S_0(K)}\\
   &\lesssim\|D_*\|_{\mathcal H^{1/2}} .
\end{aligned} \tag{1}
$$
For $1/6<b<5/6$, with $\mu_j=2^j$,
$$
 \left(\sum_{j\ge0}
  \left[\sup_{t\in I}\|P_j\Delta F[t]\|_{\mathcal H^b}
   +h^{-1/12}\mu_j^{b-5/6}
       \|P_j\Delta F\|_{L^4_K L^\infty_x}\right]^2
                       \right)^{1/2}
      \lesssim_b\|D_*\|_{\mathcal H^b}. \tag{2}
$$
The projections are spatial and act on both ordinary
trace entries. Constants depend only on the plane bounds
and fixed cutoffs, also on $b$ in (2). They are independent
of the higher norms, frequency truncations in the data,
$K$ and its position relative to zero.

D18b–c prove the proposition. D18d gives sharp examples.
D18e–f refine the frequency estimate at and beyond the
two boundary orders. D18g separates the limits of the
product argument from obstructions for actual solutions.
In particular D18g §§6–7 give failure of uniform continuity
and Fréchet differentiability in the top norm at $p=0$.

## 2. An ordinary derivative along smooth data

Put $D_\theta=\widetilde D+\theta D_*$, $0\le\theta\le1$,
and let $F_\theta$ have these data at zero. Use
$q_\theta=dF_\theta$ and $a_\theta=a_{q_\theta}$.
Thus $\theta$ labels solutions, never a change of chart.
Let $v_\theta$ solve
$$
 \partial_\alpha(\varrho_\theta a_\theta^2
              H_{q_\theta}^{\alpha\beta}\partial_\beta v_\theta)=0,
         \qquad v_\theta[0]=D_* . \tag{3}
$$
These are the vertical fields of D17a. The data for the
normal fields $w_\theta=a_\theta v_\theta$ depend on $\theta$.

**Lemma.** For $m\ge1$ an integer, set $r=m-1$ and
$$
 M=1+\max_{D'\in\{D,\widetilde D\}}\|q[D']\|_{H^{r+5}} .
$$
For $0<|\eta|\le1$ with $\theta,\theta+\eta\in[0,1]$,
$$
 \sup_{t\in I}
 \left\|\frac{F_{\theta+\eta}[t]-F_\theta[t]}{\eta}
                     -v_\theta[t]\right\|_{\mathcal H^m}
       \lesssim_{m,M} |\eta|\,\|q[D_*]\|_{H^{r+2}}^2 . \tag{4}
$$
Consequently $v_\theta[\cdot]$ is the derivative of the
ordinary trace path in $C(I,\mathcal H^m)$, one-sided
at the two ends. The constant in (4) may be large. We
pass to the limit in this fixed path before estimating
the difference by D17.

Indeed $\|q[D_\theta]\|_{H^{1+\sigma}}\le E_\sigma$
by convexity. D14a (1)–(2) gives a common smooth lifespan,
$Q(p+C^T q_\theta)\ge Q_p/2$ and
$\sup_I\|q_\theta\|_{H^{4/3}}\lesssim c$. Take $c$ so
that all slopes lie in the smaller ball of D14a §2 and
all thresholds of D17 hold. D14c (1), (10) gives
$$
 \sup_{\theta,t}\|q_\theta(t)\|_{H^{r+5}}\lesssim_m M . \tag{5}
$$
The estimates apply separately on both closed halves.
Integrating the velocity controls the $L^2$ height for
each path. D17d §2 gives the unique smooth Sobolev
solution of (3) on the same halves.

## 3. Exact remainder equations

For this calculation write $q=q_\theta$, $q'=q_{\theta+\eta}$,
$G=(F_{\theta+\eta}-F_\theta)/\eta$, $W=dG$ and
$q_s=q+s\eta W$ for $0\le s\le1$. The intermediate slopes
$q_s$ are convex combinations of $q,q'$ and stay in the
coefficient ball. They need not be exact solutions. For
$A^i=\mathsf A^i$ of D14a (4) define the multilinear maps
$$
 A_1^i=\int_0^1 DA^i(q_s)\,ds,\qquad
 A_2^i=\int_0^1(1-s)D^2 A^i(q_s)\,ds .
$$
Subtracting the two solved systems gives
$$
 \partial_t W=A^i(q')\partial_i W+A_1^i[W]\partial_i q,
              \qquad W(0)=q[D_*]. \tag{6}
$$
In particular $\partial_t W_i=\partial_i W_{\rm t}$
since the lower rows of $A^i$ are constant. Put
$$
 \mathcal L_q Z=\partial_t Z-A^i(q)\partial_i Z
                        -DA^i(q)[Z]\partial_i q .
$$
For a height $v$ the lower entries of $\mathcal L_q dv$
vanish and
$$
 P_{V,q}v=\varrho a^2 H^{00}(\mathcal L_q dv)_{\rm t}.
 \tag{7}
$$
Indeed by D17a (2) the graph divergence on a gradient equals
$\varrho a^2 H^{00}$ times the first solved residual.
Its derivative at an exact solution differentiates only
the residual. The factor $H^{00}$ is negative.

Set $R=G-v_\theta$. Using (3), (6) and (7) gives exactly
$$
 \mathcal L_q dR=\eta\left(
   A_1^i[W]\partial_i W+A_2^i[W,W]\partial_i q\right),
                 \qquad R[0]=0 . \tag{8}
$$
There is also a divergence check. With $\mathcal J=\varrho U_q$
viewed as a function of the slope, Taylor expansion gives
$$
 P_{V,q}R=-\eta\partial_\alpha\int_0^1(1-s)
                D^2\mathcal J^\alpha(q_s)[W,W]\,ds .
$$
By D17a (2), at any slope,
$D^2\mathcal J[W,W]=-\varrho a^2(2W(U)HW+U H(W,W))$.
Equations (7)–(8) do not require any Jacobi equation
on an interpolated metric.
