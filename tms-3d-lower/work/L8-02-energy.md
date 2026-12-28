# L8-02 · Projected lower field and the higher current

24 December 2026 · Independent derivation for [L8.B–C](L8.md)

**Result.** On the graph in the card, (L8.2)–(L8.4) hold for
$m=2,3$. In fact (L8.2)–(L8.3) hold with $W=\mathbf D^{m-2}\Theta$
for each integer $m\ge2$. The current gives (L8.4) at every such
order by a separate slice estimate. Its key bound is
$$
 \left\|\prod_{\iota=1}^3|\mathbf D^{i_\iota}\Theta(t)|\right\|_2
 \lesssim_m B(t)^2\|q(t)\|_{\dot H^m},
 \qquad i_\iota\ge0,\quad \sum_\iota i_\iota=m-2 .               \tag{E1}
$$
The pointwise frequency split of the [two-dimensional comparison](../../tms-2d/tex/higher.tex)
works here. We verify it with three spatial variables, homogeneous
low frequencies and a uniformly coercive energy. No $L^1_tL^3_x$
estimate for the potential is needed.

## Hypotheses and fields

Work in the [plane chart](../notes/notation.md) $y=C_pX$ renamed
$(t,x)$, on the original slices. Thus $|p|\le A_1$,
$Q_p\ge q_1>0$, $P=p+C_p^Tq=d\phi$, $q=d_yF\in C(J,H^\infty)$
on a given smooth exact graph, $J$ closed, $0<|J|\le1$,
$Q(P)\ge Q_p/2$. Assume
$$
 2/3\le\gamma\le3/4,\qquad E=\sup_J\|q(t)\|_{H^{1+\gamma}}\le
 \varepsilon,\qquad B^2=\sum_{j\ge0}2^j\|P_j q(t)\|_\infty^2 .
$$
Use $\mathcal I(K)=\int_K B^2dt$ and $\mathcal I(J)\le1$ for the
spacetime estimates. The slice bound and exponential current below
work for arbitrary finite mass. Constants depend on plane bounds,
cutoffs, fixed observation profiles and the indicated order. One
slope threshold works for all the orders. These assertions are
uniform through both equalities in $\gamma$, for either time
direction, all intervals, higher norms, frequency cutoffs and
smooth exact approximants meeting these hypotheses. Positive
component norms use $dx$ and $dt$. Only contractions displayed with
the metric are signed.

Use $H=H_q=\mathbf g^{-1}$, $a_q=Q(P)^{-1/2}$, $U=H(\ell+q)$,
$\varrho=\sqrt{Q(P)/Q_p}$. The original equation is
$\partial_{X^\alpha}(Q(P)^{-1/2}m^{\alpha\beta}P_\beta)=0$
with $m^{\alpha\beta}$ the flat inverse. In the chart,
$H^{\alpha\beta}\partial_\alpha q_\beta=0$,
$\Theta_{\alpha\beta}=a_q\partial_\alpha q_\beta$ and
$\mathbf\Gamma^\rho_{\alpha\beta}=U^\rho\partial_\alpha q_\beta$.
Write
$$
 V_j=\mathbf D^{j-1}\Theta,\quad W=V_{m-1},\quad
 w_A=W(e_{a_1},\ldots,e_{a_m}),\qquad
 (G_A)_\nu=(V_m)_{\nu\,\cdot}(e_{a_1},\ldots,e_{a_m}) .
$$
Every ordered $A$ is used. The outer derivative stays free. The
frame and inverse of [L0-01 (G6)–(G10)](L0-01-geometry.md) give
$|w|\simeq_m|W|$ and $|G|\simeq_m|V_m|$. Put
$\mathcal L G=(\mathbf D^\nu G_\nu,dG)$ componentwise and
$\mathcal E_K(G)=\sup_K\|G\|_2+\|\mathcal LG\|_{L^1_KL^2_x}$.
These quantities are finite before estimating by smooth Sobolev
regularity, (E2) below and the smooth frame convergence in L0.
We use tensor covariant derivatives before evaluating on the frame.
The one-forms generally have curl. We use no scalar Jacobi equation
for $w$ and no regularized evolution.

## Translating every slot

Write $q_{\rm t}$ for the time component and $q^{\rm sp}_i$ for the
spatial ones. By exactness and the trace,
$$
 \partial_t q^{\rm sp}_i=\partial_i q_{\rm t},\qquad
 \partial_t q_{\rm t}=
 -\frac{2H^{0i}\partial_i q_{\rm t}+H^{ij}\partial_i q^{\rm sp}_j}{H^{00}},
 \qquad \partial_t q=\mathsf A^i(q)\partial_i q .                \tag{E2}
$$
Here $-H^{00}$ stays bounded below. Derivatives of the coefficients
on the small slope ball are uniformly bounded at each fixed order.
In particular
$$
 \partial_t^2q=
 d\mathsf A^i_q[\mathsf A^j\partial_jq]\partial_i q
 +\mathsf A^i d\mathsf A^j_q[\partial_i q]\partial_j q
 +\mathsf A^i\mathsf A^j\partial_{ij}q .
$$
For higher or mixed time rows apply
$\partial_t\partial_x^\beta q=\partial_x^\beta(\mathsf A^i\partial_i q)$
to the spatial factors, including the derivative of each coefficient
by (E2). This acts on the full slope before spatial projection and
holds up to both faces by one-sided differentiation. Thus each
coordinate entry of $V_j$ is a finite sum
$$
 A(q)\prod_{\iota=1}^s \partial_x^{\beta_\iota}q_{\nu_\iota},
 \qquad d_\iota=|\beta_\iota|\ge1,\quad \sum_\iota d_\iota=j .    \tag{E3}
$$
Indeed an ordinary derivative increases total order by one. A
connection term in any slot inserts one first derivative by (E2).
For the rows with only the final slot allowed to be temporal,
$$
 (V_j)_{i_1\ldots i_j\nu}
 =a_q\partial_{i_1}\cdots\partial_{i_j}q_\nu+\mathfrak r_{i_1\ldots i_j\nu}.
                                                                    \tag{E4}
$$
Write $\mathfrak r_j$ for the array of these remainders.
Every remainder has $s\ge2$. For $s=2$ its coefficient is
$O_j(|p|+|q|)$, since differentiating $a_q$ or inserting one
connection supplies $U=O(|p|+|q|)$, and differentiating that
coefficient adds a factor.

Explicitly let $h_{\alpha\beta}=\partial_\alpha q_\beta$,
$z_\lambda=h_{\lambda\rho}U^\rho=-\partial_\lambda\log a_q$.
Then
$$
 \begin{aligned}
 R_{\lambda\alpha\beta}
   &=\partial_\lambda h_{\alpha\beta}
       -z_\lambda h_{\alpha\beta}-z_\alpha h_{\lambda\beta}
       -z_\beta h_{\lambda\alpha},\qquad V_2=a_q R,\\
 (V_3)_{\mu\lambda\alpha\beta}
   &=a_q\big(\partial_\mu R_{\lambda\alpha\beta}
       -z_\mu R_{\lambda\alpha\beta}
       -U^\rho(h_{\mu\lambda}R_{\rho\alpha\beta}
          +h_{\mu\alpha}R_{\lambda\rho\beta}
          +h_{\mu\beta}R_{\lambda\alpha\rho})\big).
 \end{aligned}
$$
The first connection in the second row acts on a derivative index.
In $\partial_\mu z_\lambda$ keep both
$U^\rho\partial_\mu h_{\lambda\rho}$ and
$h_{\lambda\rho}\partial_\mu U^\rho$.
After (E2) the absolute errors in (E4) at $j=2,3$ are respectively
bounded by
$$
 C (|p|+|q|)|\partial_xq|^2,\qquad
 C\big((|p|+|q|)|\partial_xq||\partial_x^2 q|+|\partial_x q|^3\big).
$$
This includes the terms linear in the tilt.

## A pointwise frequency split

Use $D_x=-\mathrm i\partial_x$, $\mu_l=2^l$ and the smooth even
cutoff $\chi$ of the card. Here only extend the spatial annuli to
all $l\in\mathbb Z$ by
$\dot P_l=\chi(D_x/\mu_l)-\chi(2D_x/\mu_l)$.
The ordinary ball is $P_0=\chi(D_x)$ and $\dot P_l=P_l$
for $l\ge1$. Let
$$
 M_d=\sup_{l\in\mathbb Z}\mu_l^d\|\dot P_l q(t)\|_\infty .
$$
Then $M_0\lesssim\|q\|_\infty\lesssim E$ and $M_{1/2}\lesssim B$.
In fact for $l<0$ one has $\dot P_l=\dot P_l P_0$, while
$\dot P_0=(1-\chi(2D_x))P_0$. The scaled cutoff kernels have bounded
$L^1_x$ norm. This comparison includes every negative annulus
without applying a derivative inverse to the ball.

For $s\ge2$ spatial factors in (E3), take $0\le d<1$ and
$\tau=\sum_\iota d_\iota-(s-1)d$. Then $d<d_\iota<\tau$. At a fixed
time set
$$
 Z(x)^2=\sum_{\iota,l}\mu_l^{2(\tau-d_\iota)}
         |\partial_x^{\beta_\iota}\dot P_l q(x)|^2,\qquad
 \|Z\|_2\lesssim_{s,\beta}\|q\|_{\dot H^\tau}
$$
by Plancherel and bounded overlap. For each $\iota$ split the
absolute sum at $\mu_l=R>0$. Bernstein below the split and
Cauchy–Schwarz above give
$$
 \begin{aligned}
 \sum_l |\partial_x^{\beta_\iota}\dot P_l q(x)|
 &\lesssim
 M_d\sum_{\mu_l\le R}\mu_l^{d_\iota-d}
 + Z(x)\left(\sum_{\mu_l>R}\mu_l^{2(d_\iota-\tau)}\right)^{1/2}\\
 &\lesssim M_d R^{d_\iota-d}+Z(x)R^{d_\iota-\tau}.
 \end{aligned}
$$
Take $R^{\tau-d}=Z(x)/M_d$, with limiting values at zero.
The right side becomes $C M_d^{1-\theta_\iota} Z^{\theta_\iota}$
where $\theta_\iota=(d_\iota-d)/(\tau-d)$, $\sum_\iota\theta_\iota=1$.
Thus
$$
 \left\|\prod_\iota\sum_l
      |\partial_x^{\beta_\iota}\dot P_l q|\right\|_2
 \lesssim M_d^{s-1}\|q\|_{\dot H^\tau}.                          \tag{E5}
$$
The assertion for infinite sums follows from the finite bounds and
monotone convergence. Reconstruction agrees with the spatial
derivatives by $L^2$ convergence. No output support was restricted,
so arbitrarily high tied inputs returning to the ball are included.
The square function used in (E5) is on one slice.

For (E1) each expanded product has $s\ge3$ and total $m+1$.
Choose $d=1/(s-1)$, giving $\tau=m$,
$M_d^{s-1}\le M_{1/2}^2 M_0^{s-3}$. Bounded coefficients and
(E5) give (E1), including the first mixed cubic
$|\Theta||\mathbf D\Theta|^2$ at $m=4$.
For its three linear factors the orders are $(1,2,2)$ and the
powers of $Z$ are $(1/7,3/7,3/7)$.
At total $m$ take $d=0$ to get, with $D_m=\|q(t)\|_{\dot H^m}$,
$$
 \|V_m\|_2+\|\partial_x V_{m-1}\|_2\lesssim_m D_m,\qquad
 \|\mathfrak r_m\|_2\lesssim_m (|p|+E)E D_m .                   \tag{E6}
$$
Use Plancherel for a single factor. The second estimate uses
$M_0^{s-1}\lesssim_m E^2$ for $s\ge3$. All ordered spatial
derivatives in (E4) without $a_q$ have joint $L^2$ norm $D_m$.
Since $a_q$ is bounded below, absorb the last bound for $m=2,3$
on one fixed small ball. This proves $D_m\simeq_m\|G(t)\|_2$ at
these orders. Direct absorption for every $m$ would introduce an
order-dependent slope threshold.

For an inhomogeneous converse at arbitrary order, put
$\delta=\gamma-1/2$. Three-dimensional Bernstein gives
$M_\delta\lesssim E$ at $l\ge1$ by $3/2+\delta=1+\gamma$
and at $l\le0$ by the ball. Take $d=\delta/(s-1)$ in (E5) on
each remainder. Then $M_d^{s-1}\le M_\delta M_0^{s-2}$ and
$\tau=m-\delta$. Fourier splitting gives
$\|\mathfrak r_m\|_2\lesssim_m E(\eta D_m+C_{m,\eta}\|q\|_2)$
for any $0<\eta<1$, with constants uniform for $\delta\ge1/6$
in this range. Absorb by choosing $\eta$ after $m$. This already
gives $\|q\|_{H^m}\simeq_m\|q\|_2+\|G\|_2$ on one slope ball.

## Uniform converse at higher orders

Here is a check of the spatial ray argument from the
[parent comparison](../../tex/evolution.tex) at the lower regularity.
For $D_m>0$, rescale on the slice by $q(x)\mapsto q(\lambda x)$,
$V_j(x)\mapsto\lambda^j V_j(\lambda x)$,
$\lambda=D_m^{-1/(m-3/2)}$. The expansions above respect this scaling,
and now $D_m=1$. Use only the following scale invariant bounds
on the rescaled slope,
$$
 \|q\|_\infty+\|q\|_{\dot H^{3/2}}
 +\sup_x\int_{\mathbb R^3}\frac{|\partial_y q(y)|}{|y-x|^2}\,dy
 \lesssim 1 .                                                     \tag{E7}
$$
In the integral $y$ is a spatial integration variable. Before scaling
use $L^{10/3}$ on the first derivative inside the unit ball, $L^2$
outside. The corresponding kernel powers $10/7,2$ are integrable on
those respective regions. The first norm costs
$\sum_{l\ge0}\mu_l^{8/5}\|P_l q\|_2\lesssim E$, since
$1+\gamma-8/5\ge1/15$. At $D_m=0$ the upper estimate suffices.

Set $p_j=2m/j$ for $1\le j\le m$ and $b'_j=(2m-1/2)/j$ for
$j<m$. Then $3/2<j+3/2-3/b'_j<m$. Indeed the middle expression
increases with $j$ and its gap to $m$ at $j=m-1$ is
$3(m-1)/(2m-1/2)-1/2>0$. Bernstein on homogeneous annuli hence
gives $\|\partial_x^j q\|_{b'_j}\lesssim_m1$ by summing below
scale one with $\dot H^{3/2}$ and above it with $\dot H^m$.
The reciprocals $1/b'_j$ are additive in derivative order, so (E3)
gives $\|V_j\|_{b'_j}\lesssim_m1$.

By polar coordinates in (E7), for every center $x$ at least
half the directions $\omega\in\mathbb S^2$ have uniformly bounded
$\int_0^\infty |\partial_x q(x+r\omega)|\,dr$.
On such rays integrate the identity for $\partial_i V_j$ from
$\mathbf D_i V_j=(V_{j+1})_{i\,\cdot}$, with each connection
bounded by $C|\partial_xq|$. Backward Gronwall bounds $|V_j(x)|$ by
$C_m(|V_j(x+r\omega)|+\int_0^r|V_{j+1}(x+v\omega)|\,dv)$.
Average over these directions and $R<r<2R$. Enlarge the integrals
of absolute values to all directions. The two convolution kernels
are bounded by $C_m R^{-3}$ and $C_m |z|^{-2}$ on $|z|\le2R$,
respectively, and vanish outside. Thus $Z_j=\|V_j\|_{p_j}$ obeys
$$
 Z_j\lesssim_m R^{-3(1/b'_j-1/p_j)}
       + R^{1-3/(2m)} Z_{j+1} \qquad (1\le j<m) .               \tag{E8}
$$
The second kernel uses $1/b'=1-1/(2m)$ in Young's inequality,
so $2b'<3$. If a sequence of normalized slices had $Z_m\to0$,
(E8) at fixed $R$ and then $R\to\infty$ would give successively
$Z_j\to0$ down to $j=1$. Differentiate
$\partial_i q_\nu=a_q^{-1}(V_1)_{i\nu}$ another $m-1$ spatial
times. A derivative raises one $V_j$ to $V_{j+1}$ or inserts a
$V_1$ from the coefficient or the connection. Hölder would give
$1=D_m\lesssim_m\sum_{j_1+\cdots+j_s=m}\prod_\iota Z_{j_\iota}\to0$
over positive parts. This contradiction and scaling back establish
$$
 \|G(t)\|_2\simeq_m\|V_m(t)\|_2\simeq_m D_m,\qquad
 \|q(t)\|_{H^m}\simeq_m\|q(t)\|_2+\|G(t)\|_2                    \tag{E9}
$$
on the original slope ball, at every fixed order. None of the
rescaled slices is used as a small graph in a spacetime estimate.

## Full connection and spatial inversion

The L0 frame is an ordered product. From $Y_{-1}=I_4$ set
$s_l=\mathsf S_l q$, $s_{-1}=0$,
$Y_l=(I_4-U_{s_l}\otimes q_l)Y_{l-1}$, $q_l=P_l q$. Normalize by
the smooth Lorentzian Gram factor of (G9), then take the limit.
Let $C_\alpha$ act on the index list of $w$ by
$$
 (C_\alpha w)_A=\sum_{v=1}^m\sum_{b=0}^3
   (e^{-1}\mathbf D_\alpha e)^b{}_{a_v}\,w_{A[v\to b]},
 \qquad \partial_\alpha w=G_\alpha+C_\alpha w .                 \tag{E10}
$$
Differentiation in time uses $\partial_t s_l=\mathsf S_l\partial_tq$
with (E2) applied before the cutoff. In all slots the error at
step $l$ of (G7), before normalization, is
$$
 \big[a_{s_{l-1}}^2(H_{s_l}q_l)\otimes\partial_\alpha s_{l-1}
   -a_{s_l}^2(H_{s_l}\partial_\alpha s_l)\otimes q_l\big]Y_{l-1}.
$$
The ordered transition products have norm $\le\exp(C\sum_l d_l)$,
$d_l=\|q_l(t)\|_\infty$. Metricity makes the derivative of the
Gram matrix linear in the unnormalized covariant derivative. Thus
with $\Lambda_l=\sum_k\min(\mu_l,\mu_k)d_k$,
$$
 \begin{aligned}
 \|C_\alpha(t)\|_\infty &\lesssim_m\sum_l d_l\Lambda_l
  =\sum_{k,l}(\sqrt{\mu_l}d_l)2^{-|k-l|/2}(\sqrt{\mu_k}d_k)
  \lesssim B(t)^2,\\
 \|C_\alpha(t)\|_3 &\lesssim_m
    \sum_l d_l\sup_{k\ge-1}\|\partial_\alpha s_k\|_3
    \lesssim_m E^2 .
 \end{aligned}                                                    \tag{E11}
$$
Here (G3)–(G4) give $\|\partial_\alpha s_l\|_\infty\lesssim\Lambda_l$.
In particular at input $k>l$ in $\mathsf S_l(A(q)\partial_i q_k)$,
put $\partial_i$ on the output and subtract
$\mathsf S_l((\partial_i A(q))q_k)$. The latter costs
$C\mu_l\|\partial_i A(q)\|_3 d_k$ by the $L^{3/2}$ kernel.
The time estimate thus includes high inputs returning to low output.
For the second line use (E2), the $L^3$ cutoff bound and
$\sum_l(d_l+\|\partial_x q_l\|_3)\lesssim E$ by Bernstein with
power $\mu_l^{-(\gamma-1/2)}$ on the $H^{1+\gamma}$ blocks.
Independently, differentiating each transition in space costs at
most $C(\|\partial_xq_l\|_3+d_l\|\partial_x s_l\|_3)$ in $L^3$,
as in [L6-04 (18)](L6-04-result.md). The smooth normalization and
$\|\mathbf\Gamma_i\|_3\lesssim (|p|+E)E$ recover the weaker $O_m(E)$
bound directly. The current multiplier needs the deformation of
$e_0$ only. Equation (E10) and the curl require the whole connection,
including its skew entries and the time row.

Since $w\in H^1$ on each smooth slice, spatial Sobolev and (E10)
give $\|w\|_6\lesssim\|G\|_2+C_m E^2\|w\|_6$. Absorb for $m=2,3$.
For all orders on the same ball use
$\|w\|_6\lesssim_m\|V_{m-1}\|_6\lesssim_m
\|\partial_x V_{m-1}\|_2\lesssim_m\|G\|_2$ by (E6), (E9).
The slice Sobolev inequality follows by the three coordinate-line
bounds on the fourth power and Cauchy–Schwarz as in
[M0-09 after (2)](M0-09-result.md), or by approximation there.

Take $K\subseteq J$ closed of length $h>0$, $\mathcal I(K)\le1$.
Write $Y(a)=L^{1/a}_K L^z_x$, $1/z=1/2-a$,
$L_j(a)=h^{a/3}\min(1,(\lambda h)^{2a/3})\lambda^{7a/3}$,
$\lambda=2^j$. Let $b_l(K)=\mu_l\sup_K\|P_lq\|_2+
\sum_{\alpha=0}^3\sup_K\|P_l\partial_\alpha q\|_2$,
$c_j=\lambda^\gamma \sum_l\min(1,\mu_l/\lambda)b_l(K)$ and
$H_\gamma(K)=\|(\mu_l^\gamma b_l(K))\|_{\ell^2}$. The geometric
kernels on this sequence for $c_j$ decay with powers $1-\gamma$
and $\gamma$, so $\|c\|_2\lesssim H_\gamma(K)$.

At the finite list of exponents used below, [L7-04 (3)–(6)](L7-04-result.md)
with $\sigma=1/2$ and [L6-04 (1)–(2)](L6-04-result.md) give
$$
 \|P_j G\|_{Y(a)}\lesssim_m L_j(a)\mathcal E_K(G),\qquad
 \|P_j\Theta\|_{Y(a)}\lesssim L_j(a)\lambda^{-\gamma}c_j .       \tag{E12}
$$
For $\lambda h\ge1$ choose $M$ the dyadic floor of
$(\lambda^2/h)^{1/3}$, otherwise $M=\lambda$. Cut by small increments
of $(M^2/\lambda)dt+(\lambda/M)(\Lambda_{\log_2 M}^2/M)dt+B^2dt$.
The convolution in (E11) gives
$\int_K\Lambda_{\log_2 M}^2/M\lesssim\mathcal I(K)$ by the same
kernel on $\ell^2$. Thus there are
$N_j\lesssim 1+(\lambda h)^{1/3}$ pieces. Both signs share each
L6 anchor. For $j\ge1$, adding ordinary $1/a$ powers of the observed
outputs costs $\lambda^{2a}\min(N_j,\lambda h)^a$ times the
respective global input. The ball uses spatial Bernstein and
$L_0(a)=h^a$. The supremum defining $b_l(K)$ remains inside its
square sum.

For $a=11/28,12/28,13/28$ one has $z=28/3,14,28$, respectively.
Invert the spatial derivative **after** projecting (E10), using
the sum over $i$ of $\lambda^{-1}(-\mathrm i\zeta_i/|\zeta|^2)$
at $\zeta=\xi/\lambda$ times a smooth cutoff equal to one on the
output annulus. Denote the resulting multiplier on an already
projected vector by $R_j$. It has kernel $L^1$ cost $C\lambda^{-1}$.
Then $P_j w=R_j P_j G_{\rm sp}+R_j P_j(C_{\rm sp}w)$.
The first term has the desired bound by (E12). The second term
$A_j$ satisfies, with $S=\sup_K\|G\|_2$,
$$
 \|A_j\|_{L^\infty_K L^z}\lesssim_m\lambda^{3a-1}E^2 S,\qquad
 \|A_j\|_{L^1_K L^z}\lesssim_m\lambda^{3a-2}\mathcal I(K) S .
$$
Indeed (E11) puts the entire unprojected product in spatial $L^2$
or $L^6$, respectively. The first bound costs
$h^a\lambda^{3a-1}$ in $Y(a)$ per unit $S$ if $\lambda h\le1$.
Otherwise interpolate with time weights $1-a,a$. The power is
$2a-1$ and $\lambda^{2a-1}\le h^{a/3}\lambda^{7a/3-1}$.
Using the first bound alone on a long interval would cost an
extra $(\lambda h)^{2a/3}$. At $j=0$ use
$\|P_0 w\|_z\lesssim\|w\|_6$. Consequently
$$
 \|P_j w\|_{Y(a)}\lesssim_m \lambda^{-1}L_j(a)\mathcal E_K(G)
 \quad (j\ge0).                                                   \tag{E13}
$$
No commutator with a projected wave operator occurs here.

## Three spatial inputs

For input indices $j,l,k$ of $\Theta,\Theta,w$, begin with
reciprocal times $(2/7,2/7,3/7)$ and move $1/28$ from a largest
index to a smallest one. Use a fixed ordering for ties and no
move when all coincide. The reciprocals of time sum to one,
those of space to $1/2$. Set $\epsilon=\gamma-2/3\in[0,1/12]$.
On the two $\Theta$ factors we have
$\mu_j^{-\epsilon}\min(1,(\mu_j h)^{2a/3})\le h^\epsilon$
since their $a\ge1/4$. Drop the last minimum. The remaining powers
$7a/3-2/3,7a/3-2/3,7a/3-1$ were all zero before the move, so
Hölder first in space then over the whole $K$ yields
$$
 \|(P_j\Theta)(P_l\Theta)(P_k w)\|_{L^1_KL^2_x}
 \lesssim_m h^{2\gamma-1}
   2^{-(\max(j,l,k)-\min(j,l,k))/12}c_j c_l\,\mathcal E_K(G) .
$$
Each input has already summed its own comparison intervals.
Summing in $k$ costs $C(1+|j-l|)2^{-|j-l|/12}$ including the two
geometric tails. Young and Cauchy–Schwarz on $c$ now give
$$
 \||\Theta|^2 |W|\|_{L^1_KL^2_x}
 \lesssim_m h^{2\gamma-1}H_\gamma(K)^2\mathcal E_K(G).            \tag{E14}
$$
Here $|W|\lesssim_m|w|$ by frame invertibility. Absolute summation
of these three-input bounds and smooth convergence identify the
product, including high inputs returning to any lower output.
The use of [M0-09 (2)–(3)](M0-09-result.md) is the exponent
calculation with (E13) in the third position.

## The worst commutator and the current

For $m=2,3$ take the geometric estimate (L8.1) as in the card.
To identify the higher-order terms, let $\square^{\mathbf D}$ be
the covariant wave operator on tensors and define
$$
 (\mathscr R_{\mu\alpha}Z)_A
  =-\sum_v\mathbf R^\rho{}_{a_v\mu\alpha} Z_{A[v\to\rho]} .
$$
Here $A$ lists coordinate indices before frame contraction. By
metricity and two interchanges of covariant derivatives,
$$
 \begin{aligned}
 (\square^{\mathbf D}\mathbf D Z)_{\alpha A}
   -(\mathbf D_\alpha\square^{\mathbf D} Z)_A
 &=H^{\mu\nu}\left(
   (\mathbf D_\mu(\mathscr R_{\nu\alpha}Z))_A
       +(\mathscr R_{\mu\alpha}(\mathbf D Z))_{\nu A}\right)\\
 &=\mathbf{Ric}^{\rho}{}_\alpha(\mathbf D_\rho Z)_A
 +H^{\mu\nu}\big((\mathbf D_\mu\mathscr R_{\nu\alpha})Z
                  +2\mathscr R_{\nu\alpha}\mathbf D_\mu Z\big)_A .
 \end{aligned}                                                    \tag{E15}
$$
The last $\mathscr R$ acts on $A$ only. The earlier derivative slot
has coefficient $-H^{\mu\nu}\mathbf R^\rho{}_{\nu\mu\alpha}
=\mathbf{Ric}^\rho{}_\alpha$. From Codazzi and minimality,
$\square^{\mathbf D}\Theta_{\alpha\beta}
=H^{\mu\nu}(\mathscr R_{\mu\alpha}\Theta)_{\nu\beta}$.
Gauss gives $-(\Theta H\Theta H\Theta)_{\alpha\beta}$ on the first
slot and $(\Theta H\Theta H\Theta)_{\alpha\beta}
-(\Theta_{\rho\sigma}\Theta^{\rho\sigma})\Theta_{\alpha\beta}$
on the second. This fixes the signed starting term.
The derivative of curvature in (E15) keeps both differentiated
factors of Gauss. By induction $\square^{\mathbf D}W$ consists
of cubic contractions with $\sum i_\iota=m-2$. Indeed a derivative
of a previous contraction increments one $i_\iota$, and the new
terms are $\mathbf R\,\mathbf D Z$ or $(\mathbf D\mathbf R)Z$.
The curl on the free derivative gives $\mathscr R_{\mu\nu}W$.
In both rows there are also terms with one $\mathbf D e$ replacing
one contracted column. Those cost $C_mB^2|G|$ by (E11). Therefore
$$
 |\mathcal LG|\lesssim_m B^2|G|+
   \sum_{i_1+i_2+i_3=m-2}\prod_{\iota=1}^3|\mathbf D^{i_\iota}\Theta|,
 \qquad
 \|\mathcal LG(t)\|_2\lesssim_m B(t)^2\|G(t)\|_2                 \tag{E16}
$$
by (E1), (E9). This uses the derivative ordering of the card.
The comparison manuscripts leave a Hessian slot free.

For each one-form $G_\star=G_A$ put $(f,\Omega)=\mathcal L G_\star$,
$Y=e_0$, $S=G_\star\otimes G_\star-\tfrac12\mathbf g H(G_\star,G_\star)$,
$\mathfrak j^\alpha=-S^\alpha{}_\beta Y^\beta$. Then
$$
 \partial_\alpha(\varrho\mathfrak j^\alpha)=
 -\varrho\big(fG_\star(Y)+G_\star^\alpha\Omega_{\alpha\beta}Y^\beta
          +\tfrac12 S^{\alpha\beta}{}^{(Y)}\pi_{\alpha\beta}\big),
 \qquad
 \varrho\mathfrak j^0 dx=S(T,Y)d\mu_g .
$$
Here $T=-nHdt$, $\partial_t=nT+\beta_{\rm sh}$ and
$dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$.
For $Y=\tau T+V$ with $V$ spatial, $\tau-|V|_g=(\tau+|V|_g)^{-1}$
is uniformly positive. This gives coercivity of the time face
including the shift. By [L1-01 (C1)–(C5)](L1-01-current.md)
the sum $\mathcal H_m=\sum_A\int_{\Sigma_t} S[G_A] (T,Y)d\mu_g$
satisfies
$$
 \mathcal H_m\simeq_m\|G\|_2^2,\qquad
 |\partial_t\mathcal H_m|\lesssim_m B^2\mathcal H_m+
            \sqrt{\mathcal H_m}\|\mathcal LG\|_2
       \lesssim_m B^2\mathcal H_m .                             \tag{E17}
$$
The cutoff flux at radius $R$ vanishes with cost
$C_m R^{-1}\int_K\|G\|_2^2dt$. Gronwall in either direction,
integration of (E16), and conservation for the slope in L1-01
(C8)–(C10) give, from any $s_0\in K$,
$$
 \begin{aligned}
 \sup_K D_m+\mathcal E_K(G)&\lesssim_m
                   e^{C_m\mathcal I(K)}D_m(s_0),\\
 \sup_K\|q\|_{H^m}&\lesssim_m
                   e^{C_m\mathcal I(K)}\|q(s_0)\|_{H^m}.
 \end{aligned}                                                    \tag{E18}
$$
The first line uses $1+\mathcal I\le e^{\mathcal I}$ after
integration. The second keeps $\|q\|_2$. A low initial profile
$q(0)=(0,\eta r^{3/2}(\nabla f)(rx))$ with $f$ Schwartz of unit
annular support and $0<r\ll1$ has $P_0q=q$ there and ratio
$D_m/\|q\|_2\simeq_f r^m$. This slice test explains the ball.

Alternatively, at $m=2,3$ only, all cubic terms in (E16) are
bounded by $C|\Theta|^2|W|$. Put $S_*=\sup_K\|G\|_2$,
$F_*=\|\mathcal LG\|_{L^1_K L^2_x}$, $\kappa=h^{2\gamma-1}H_\gamma(K)^2$.
Without (E1), (E14) and [L6-04 (10)](L6-04-result.md) give
$$
 F_*\le C_m(\mathcal I(K)S_*+\kappa(S_*+F_*)),\qquad
 S_*\le C_m(\|G(s_0)\|_2+F_*) .
$$
By [L2-04 (1)](L2-04-result.md), $\kappa\lesssim\varepsilon^2$
on each piece of mass at most one. Enlarge $C_m$ to a common
$C\ge1$ for these two orders. Choose a mass cap $\eta$ and slope
threshold with $C^2(\eta+\kappa)\le1/4$ and $C\kappa\le1/4$.
Substitution absorbs at least half the $F_*$ inequality. A single
partition for all frequencies with at most $1+\mathcal I(J)/\eta$
pieces gives (E18) from either face. At $m=4$ the term
$|\Theta||\mathbf D\Theta|^2$ lies outside this last use of
(E14), and (E5) gives its needed bound directly.

## Concentrated exact graphs and a tilted check

Here is a test of the time power in (E14), the scale in (E13)
when $\lambda h$ is fixed, and (E1). Fix any admissible plane.
Take a real flat wave $f$ with zero initial velocity and nonzero
real even, nonnegative smooth displacement transform supported
in a pair of small balls about opposite points of the unit
sphere with $\xi_1\ne0$. Choose these balls so the annular symbol
$\chi(\xi)-\chi(2\xi)$ is positive there. Then
$\partial_1^2 f$ and $\partial_1^m f$ are simultaneously nonzero
on a small open set at the initial time. For odd $m$ use a point
near zero on the first axis, since $\partial_1^{m+1}f(0,0)\ne0$.
Both signs of propagation occur.

For clarity we verify the special smooth construction used in
this test. Take slope data $\alpha\,df(0)$, $0<\alpha\ll1$.
Use the spatial Fourier algebra norm
$\|v\|_{\mathscr A}=(2\pi)^{-3/2}\|\widehat v\|_1+\|v\|_2$.
Products cost the product of norms by convolution. At $q=0$
the constant matrices of (E2) are symmetric, hence the linear
propagator preserves the Euclidean Fourier norm and support.
The nonlinear terms are analytic with coefficients of degree
$s\ge2$, counting the differentiated factor, of total size
$\le C_0^s$ by geometric expansion of the rational coefficients.
Starting with $q^{(1)}=\alpha\,df$, integrate the degree-$k$
nonlinear forcing of the previous terms from zero with that
propagator, obtaining $q^{(k)}$ for $k\ge2$. Set
$A=\alpha\|df(0)\|_{\mathscr A}$. Then
$$
 \operatorname{supp}\widehat q^{(k)}\subset\{|\xi|\le2k\},\qquad
 \|q^{(k)}(t)\|_{\mathscr A}
 \le A\,2^{1-k} k^{-2}\exp(C_1 Ak t)
 \quad (0\le t\le1).
$$
Indeed support adds and the derivative costs at most $2k$.
Summing $\prod k_i^{-2}$ over $s$ positive parts of $k$ costs
$C_2^{s-1}k^{-2}$ by splitting the two-part convolution at half
and iterating. Time integration gains $1/(C_1Ak)$ against the
final exponential. The induction ratio is bounded by
$(2/C_1)\sum_{s\ge2} C_0^s(2C_2)^{s-1}A^{s-2}$.
Choose $C_1$ large and then $A$ small. The series converges at
every fixed spatial order. Before time integration the nonlinear
forcing at degree $k$ costs $O(A^2 2^{-k/2})$ after decreasing
$A$. Thus the sum solves (E2) with
$q_\alpha=\alpha\,df+O(\alpha^2)$ in every fixed $C_t H^j_x$.
Time derivatives follow by (E2), and integrating the first
component recovers the height since the spatial rows preserve
exactness. This is the unit-frequency calculation compared with
[M0-03 (6)–(7)](M0-03-result.md). It constructs only the test
family.

For dyadic $\lambda=2^j\to\infty$, take $\alpha=\lambda^{-1}$,
$K=J=[0,c/\lambda]$ for small fixed $c>0$, and
$q(t,x)=q_\alpha(\lambda t,\lambda x)$, scaling the perturbation
height by $\lambda^{-1}$. Then
$$
 E\lesssim \alpha\lambda^{\gamma-1/2}=o(1),\qquad
 \mathcal I(K)\lesssim\alpha^2,\qquad
 H_\gamma(K)\simeq\alpha\lambda^{\gamma-1/2},\qquad
 \mathcal E_K(G)\simeq_m\alpha\lambda^{m-3/2}.
$$
For the mass sum the block bounds $C\alpha$ up through $\lambda$
and $C\alpha(\mu_l/\lambda)^{-5/2}$ above it by the unscaled $H^4$
estimate and Bernstein. Use the initial norm and L2 for $H_\gamma$,
(E9), (E18) for the last estimate. The timelike margin follows
by smallness. In unscaled variables $V_k/(\alpha\lambda^k)$ tends
to $Q_p^{-1/2}\partial^{k+1} f$ at every fixed spatial Sobolev
order by (E2)–(E3). Also $e=I_4+o(1)$ uniformly. Thus in those
variables the corresponding frame contractions converge in $L^2$
and $L^\infty$, and projecting the $j$th block amounts to the fixed
annular symbol above. Its output on $\partial_1^m f$ is nonzero.
Changing variables in the norms now gives
$$
 \begin{aligned}
 \|P_j w\|_{Y(a)} &\simeq_{m,f,c}
   \alpha\lambda^{m-1-3/2+2a},\\
 \||\Theta|^2|W|\|_{L^1_K L^2_x}&\simeq_{m,f,c}
   \alpha^3\lambda^{m-3/2}.
 \end{aligned}
$$
These match (E13)–(E14). At the initial slice the product in the
second line has $L^2$ size $\simeq\alpha^3\lambda^{m-1/2}$,
also matching (E1). The plane may have both time and spatial tilt.

A local check of the linear tilt terms uses $\xi=dx^1-dt$,
$q=\kappa(x^1-t)\xi$, $c_0=m^{-1}(\ell,\xi)$,
$c_1=c_0/(1+c_0\kappa)$. Then
$H\xi=m^{-1}\xi/(1+c_0\kappa)$, $\xi(U)=c_1$, so this solves
the trace equation. Direct differentiation on all slots gives
$$
 V_2=a_q(\kappa''-3c_1(\kappa')^2)\xi^{\otimes3},\qquad
 V_3=a_q(\kappa'''-10c_1\kappa'\kappa''
                   +15c_1^2(\kappa')^3)\xi^{\otimes4}.
$$
This uses $dc_1/d\kappa=-c_1^2$. At $\kappa=0$ the mixed term
survives for $c_0\ne0$. The plane wave is a local identity check
outside the decaying data class.

## Continuation boundary

On every existing normalized interval of length at most one from
the data face, [L7-04 (1), (7)–(8)](L7-04-result.md) supplies
the required slope bound, $\mathcal I\le1$ and $Q(P)\ge3Q_p/4$
for small $e_{\rm in}=\|q(t_0)\|_{H^{1+\gamma}}$ when
$2/3<\gamma\le3/4$. Its threshold can depend on the positive gap.
At $\gamma=2/3$ this implication also requires small
$\|(\sqrt{1+l}\,\mu_l^{5/3}\|P_l q(t_0)\|_2)_l\|_{\ell^6}$,
or one retains the separate mass and slope hypotheses.
By (E18) $\sup\|q\|_{H^3}\le C\|q(t_0)\|_{H^3}$ throughout.

Assume a smooth local theory giving uniqueness on overlaps and a
positive restart time uniform for compatible smooth data of bounded
slope $H^3$ norm in this small coefficient ball with fixed timelike
margin, in either direction. If the maximal smooth interval ended
at or before normalized distance one, restart at a slice closer
than half that uniform time to the end. The preceding bounds hold
on every closed portion through that slice. This extends past the
end. Thus under the local theory hypothesis the normalized unit
interval is common even when approximating data have unbounded
$H^3$ norms across the family. The restart time used in this
contradiction can depend on the individual $H^3$ norm.
In physical variables $P-p=C_p^Tq\circ C_p$ has comparable
spatial $H^m$ norms by the bounded invertible spatial map $D_p$
and translation by $D_p\beta_p t$ at each time. The time length
corresponds to $1/n_p$ on each side. The height perturbation,
if initially in $L^2$, has its $L^2$ norm controlled by integrating
the time component.

This calculation leaves the smooth local construction and restart
hypothesis to be proved. A specific next estimate for regularization
is a lifespan bounded below by $c/(1+\|q(t_0)\|_{H^3})$ uniformly
in the regularization on the stated small coefficient ball, with
the shift retained. The power series above handles only one special
class of inputs. The unweighted assertion
$\mathcal I(J)\lesssim H_{2/3}(J)^2$ at equality, comparison of
different metrics, rough uniqueness and continuity remain separate.
No external theorem on this Cauchy problem was imported.

## Versions and scope of review

Independent derivation and self-check of (L8.B–C), with (L8.1)
allowed for $m=2,3$. The ordering and higher commutators are
checked in (E15)–(E16). Fresh review is separate.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L8.md) | Setting and A–C | 01B82C2B63A6 |
| [Chart and blocks](../notes/notation.md) | Physical and normalized slopes, frames, spatial blocks | F19C3033D2F3 |
| [Parent conventions](../../notes/notation.md) | Graph, slice and curvature | CC6E497A2751 |
| [Parent energy notes](../../notes/energy.md) | F0–F1, full connection and current | A666B27E3CDD |
| [Frame](L0-01-geometry.md) | (G1)–(G10), before (G16) | C4F7A45D3F07 |
| [Current](L1-01-current.md) | (C1)–(C5), (C8)–(C10) | 5E965E162F25 |
| [Propagation](L2-04-result.md) | (1) | D13B131FD99B |
| [Observation](L6-04-result.md) | (1)–(2), (10), (18) | 314073B00788 |
| [Count](L7-04-result.md) | (1), (3)–(8) | 8BC8E2A85622 |
| [Jacobi sum](M0-09-result.md) | (2)–(3), Sobolev bound | 7400816B4E6F |
| [Comparison sum](M0-07-forcing.md) | (F1)–(F3), scaling test | 08701EE1F897 |
| [Special solutions](M0-03-result.md) | (6)–(7) | 10908E1049C2 |
| [Jacobi test](M0-08-audit.md) | A short exact example for the time power | 90B65BC4559E |
| [Parent comparison](../../tex/evolution.tex) | ev:jets, ev:ray, ev:lowerexponents, ev:lowerinduction, ev:commute, ev:cubic, ev:frame, ev:current, ev:energy | 8E3D0C10B86B |
| [Two-dimensional comparison](../../tms-2d/tex/higher.tex) | eq:hecomm, eq:hetrace, eq:hecubic, eq:heforms, eq:heerror, eq:heorders, eq:herows, eq:heproduct, eq:hesource | FA1A0EAC016B |
