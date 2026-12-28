# L17-03 · Independent review of weighted reconstruction

25 December 2026 · [Card](L17.md) · [Manuscript](../tex/reconstruction.tex)
· [Energy](L17-01-energy.md) · [Weights](L17-02-weights.md)

I derived the coefficient and separated frequency bounds, inversion,
and a pure velocity test from the card and the allowed modules before
reading the three drafts. I then checked the drafts in full. The
calculation in (R5) below checks the time derivatives by the frame
divergence independently of differentiating the solved Hessian.

| Statement | Referee verdict |
|---|---|
| (L17.1), TeX eq:rec-coeff | Supported for the limit and every partial frame, with the stated improvement to $\delta_p$. |
| (L17.2), eq:rec-comm | Supported at both weight equalities. The gain $\delta$ is sharp uniformly over weights on every admissible plane, even on the forward and inverse graph inputs. |
| (L17.3), eq:rec-main | Supported on $J$ from any $t_0\in J$ and separately on one slice. Omitting the ball fails on a common interval. |
| (L17.4), eq:rec-failed | False on exact graphs on every admissible plane. At fixed nonzero tilt it fails for every fixed output, including zero. |
| TeX eq:rec-edge, weights (8)–(10) | Supported. At $p=0$, $\omega_j=\mu_j^{-\gamma}$, the actual inputs have sharp gain $2\delta$. General inputs have sharp gain $\delta$ even for this weight. |
| TeX eq:rec-half, energy (9)–(13), weights (11)–(16) | Supported. The loss of half a derivative relative to $\mathcal I H_{\gamma,1}$ at $p=0$ is sharp. The bound with $\int (|p|+B)B E_t\,dt$ is attained in order on all planes. |
| Short interval mass comparison, energy (12), weights §7 | Supported on $|J|\mu_j^{1-\delta}\le1$. The complementary estimate (R7) is unresolved from these inputs. |

I found no necessary mathematical revision to the TeX. For the
auxiliary time estimate in energy (9), two scaled spatial derivatives
of $\partial_t M_l$ would use four derivatives of a general $A$.
The manuscript uses one scaled spatial derivative there. This
suffices for the stated three-derivative dependence, as checked below.

## Hypotheses and spatial products

Use the fixed chart $y=C_p X=(t,x)$ of frame eq:frame-chart,
$\phi=c_0+p\cdot X+F(C_pX)$, $|p|\le A_1$, $Q_p\ge q_1>0$,
$\ell=C_p^{-T}p$, $q=dF\in C(J,H^\infty)$ on a given smooth
exact graph. Take $0<|J|\le1$ closed, $2/3\le\gamma\le3/4$,
$\delta=\gamma-1/2$, $E_t=\|q(t)\|_{H^{1+\gamma}}$,
$E=\sup_J E_t$ sufficiently small and $\delta_p=E(|p|+E)$.
Use the spatial inhomogeneous blocks of the card in $dx$,
$\mu_j=2^j$, with $P_0$ the ball. Use $dt$ and positive array
norms. The estimates allow either time direction, all those
parameters, all cutoff levels and all $0<\omega_j\le1$ with
$\omega_j/\omega_k\le 2^{\nu_+(j-k)_++\nu_-(k-j)_+}$,
$0\le\nu_+\le1-\gamma$, $0\le\nu_-\le\gamma$. Constants and the
common threshold use the plane bounds, fixed cutoff and coefficient
bounds in the common neighborhood. Examples use fixed profiles.
The fixed nonzero tilt test allows dependence on that tilt. No
upper bound on $\mathcal I$ or on higher norms enters reconstruction.

In this chart $H_v=\mathbf g_v^{-1}$, $U_v=H_v(\ell+v)$,
$\mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v$,
$a_v=Q(p+C_p^Tv)^{-1/2}$ and $\varrho_v=a_0/a_v$.
All truncated slopes satisfy $Q\ge Q_p/2$ and $-H^{00}\ge1/2$.
For $R=\partial q$, the mixed rows are $R_{0i}=R_{i0}=\partial_i
q_{\rm t}$. The remaining row satisfies
$H_q^{00}R_{00}=-2H_q^{0i}R_{i0}-H_q^{ih}R_{ih}$.
This defines the forward map on spatial derivative arrays, with
$\Theta=a_qR$ for the upward normal. At a cutoff the actual
derivative is $\partial_t s_l=\mathsf S_l\partial_t q$.

On one slice put $f_l=\mu_l^{1+\gamma}\|q_l\|_2$,
$d_l=\|q_l\|_\infty$, $S=\sum_l d_l$. Then
$d_l\lesssim\mu_l^{-\delta} f_l$ and $S+\|f\|_{\ell^2}\lesssim E_t$.
For $i\le l$, in the supremum norm with spatial derivatives through
order two scaled by $\mu_l^{-1}$ per derivative and divided by
multi-index factorials, $U_{s_i}\otimes q_i$ costs
$C(|p|+S)d_i$. The norm is submultiplicative. Expanding the actual
ordered product from $Y_{-1}=I_4$ bounds $Y_i-I_4$ by
$\exp(C(|p|+S)S)-1$. The change of the Gram matrix at step $l$ is
$-a_{s_l}^2(q_l\circ Y_{l-1})^{\otimes2}$ by tangent projection.
Thus the change of the normalizing matrix costs at most
$C d_l\|q_l\|_z$ in the corresponding scaled norm in $L^z$,
$z=2,\infty$. The change of $Y_l$ costs $C(|p|+S)\|q_l\|_z$.
This checks the increment for $e$ directly. For the other maps
use smooth inversion, $d\log a_v[h]=-h(U_v)$ and
$d H_v=-H_v(d\mathbf g_v)H_v$. The first derivative in $v$ at fixed
frame costs $O(|p|+S)$ for the listed maps. Positive scaled
spatial derivatives on a smooth factor cost $O(S)$.

Consequently for $D_A=|p|+S$ on the six geometric maps and $1$
in general, $A_l=A(s_l,e^{(l)})$, $A_{-1}=A_*$, we have
$$
 \mu_j^{1+\gamma}\|P_j(A_l-A_{l-1})\|_2
 \lesssim D_A f_l
 \min\left(2^{(1+\gamma)(j-l)},2^{-(1-\gamma)(j-l)}\right).
 \tag{R1}
$$
Use the value below the input and invert two derivatives on higher
output annuli. This also covers independently stopped arguments by
dropping each stopped increment. Young and Plancherel give convergence
in $H^{1+\gamma}$, and summing $D_A d_l\min(1,\mu_l|z|)$ gives
$C D_A E_t|z|^\delta$ for spatial differences. There is no
localization assumption on the nonlinear increments.

For $v_k=P_k v$ the near interactions use the $\delta$ moment of
the output kernel, including $j=0$. For $|j-k|\ge4$ the input
misses $P_j$ and the coefficient is forced into
$[3\mu_h/8,17\mu_h/8]$ in modulus, $h=\max(j,k)$. The restricted
coefficient costs $C D_A E_t\mu_h^{-1-\gamma}$ in $L^2$.
For $j>k$ pay $\mu_k^{3/2}$ for the input supremum. For $k>j$
use $L^1$ for the product and pay $\mu_j^{3/2}$ for the output.
After scaling by $\mu_j^{a+\delta}/\mu_k^a$ the two decay
exponents before weight ratios are
$$
 3/2-a,\qquad 1+\gamma+a . \tag{R2}
$$
For $a=\gamma$ this gives precisely L1-04 (4) with gaps at least
$1/2,1+\gamma$ after weights. For $a=\gamma-1$ the remaining
gaps are at least $3/2,\gamma$. Expand the smooth input in
$C(J,L^2)$ using its unweighted higher norms, then estimate the
supremum for each pair and take the discrete convolution.
Adding $(A-A_*)P_jv$ gives the product bound. No lower bound on
the weight or exchange of a supremum and a square sum is used.

The cycle $\partial_xq\mapsto w\mapsto\Theta\mapsto
\partial q\mapsto\partial_xq$ uses $\mathsf F$, $\mathsf T$,
$a_q^{-1}$ and restriction. Each arrow is bounded by the product
estimate. For $j\ge1$ the spatial derivative norm of $q_j$ is
comparable to $\mu_j\|q_j\|_2$. For the ball
integrate $\partial_t P_0 q$ from $t_0$, paying
$|J|\omega_0\sup_J\|P_0\partial_tq\|_2$. This proves both
directions in eq:rec-main, including $H_{\gamma,\omega}\simeq
\|q\|_{X_{1+\gamma,\omega}}$, and gives the slice versions by
retaining the undifferentiated ball on that slice.

## Exact data, sharpness and the fixed weight

For all examples use frame §3.1. Its proof uses symmetry of the
linearized rows at $q=0$ and uniform analyticity of the rational
rows on the plane family. With Fourier radius $R_0\ge1$ and
slope size $O(\alpha)$ the degree $n$ term costs
$O(\alpha 2^{-n/2}n^{-2})$ in $H^{1+\gamma}$ on
$R_0|t|\le(\log2)/2$, with support radius $nR_0$. The data
below specify $F$ and $F_t$, hence are compatible. The series
gives exact timelike graphs on either half interval, including
both faces. The extra spatial derivative costs $C R_0\alpha$,
as does $\partial_t q$ in $H^{1+\gamma}$ by the algebra bound
and the solved row. Integrate each block from zero and then use
Minkowski to obtain $H_{\gamma,1}\lesssim\alpha$.

* For $F(0)=0$, $F_t(0)=\alpha r^{3/2}\psi(rx)$, $0<r<1$,
  take $R_0=1$ with $\widehat\psi$ supported in the unit ball.
  Degree $n$ has actual radius at most $nr$. Thus
  $\sup_J\|\partial_x q\|_{H^{1+\gamma}}\lesssim\alpha r$.
  Since $\omega_j\mu_j^\gamma\le\omega_0\mu_j$, separate block
  suprema cost at most $C\omega_0\alpha r$ in $W_{\gamma,\omega}$
  by summing $\mu_j^{-2\gamma}$. The starting ball has size
  comparable to $\omega_0\alpha$ for a fixed nonzero profile.
* For data in $|\xi|\simeq\lambda=\mu_j$, the slope conservation
  bound gives $\sup_J\|q\|_2\lesssim\alpha\lambda^{-1-\gamma}$.
  Below and above $j$, the normalized weighted slope entries
  divided by $\omega_j\alpha$ cost respectively
  $(\mu_k/\lambda)^{1+\gamma-\nu_-}$ and
  $(\lambda/\mu_k)^{1-\nu_+}$ by this and the extra derivative.
  This checks weights (8). For either mixed or pure data of
  radius $C\lambda$, splitting $B^2$ at $\lambda$ gives
  $B^2\lesssim\alpha^2\lambda^{1-2\delta}$ and hence
  $\mathcal I\lesssim\alpha^2\lambda^{-2\delta}$ on this interval.
* The disjoint height bursts of weights §4 have slope amplitude
  $\alpha\mu_j^{-\delta}$ on one window of length $\mu_j^{-1}$
  at a time. They give $\mathcal I\lesssim\alpha^2\sum_j
  \mu_j^{-2\delta}$ and a factor $\sqrt m$ for $m$ separate
  suprema. This tests rearrangement of norms alone.

In TeX eq:rec-data use $d=\alpha\lambda^{-\delta}$,
$r_p=|p|+\alpha$, $q^L=\rho\,dt$ and $Z=(0,\omega)$ as there.
The sign at zero makes $|U_L(0)|\simeq r_p$. The spatial rows
of $\mathbf g_{q^L}U_L=\ell+q^L$ imply
$U_L^{\rm sp}=(1-\rho U_L^0)\ell_{\rm sp}$. Orient $Z$ so that
$|c_\omega(0)|\gtrsim r_p$. Hence for $h=q-q^L$ on this face,
$h(U_L)=c_\omega V$ exactly even for transverse Fourier width.
The low normalized frame fixes $Z$. The high Gram changes are
quadratic, so telescoping gives $eZ=Z-U_LV+O(d^2)$ and
$a_q=a_L(1-c_\omega V)+O(d^2)$ with errors also bounded by
$C d^2\lambda^{-3/2}$ in $L^2$. Since
$R(Z,U_L)=c_\omega\partial_\omega V+U_L^0\partial_\omega\rho$,
each of the two slots contributes the same leading correction as
the scalar. With $\mathcal V=P_j(V\partial_\omega V)$ the three
commutators in order $\mathsf F,\mathsf T,\mathsf G$ have $ZZ$
entries
$$
 c_\omega(0)(-3a_L(0),\,2a_L(0),\,3)\mathcal V
 +O_{L^2}(\lambda^{-\delta}r_p d^2\lambda^{-1/2}) . \tag{R3}
$$
Indeed $P_j\partial_x q=0$, the full $P_j w$ costs
$O(r_p d^2\lambda^{-1/2})$ by the forward estimate, and
$e^{-1}Z=Z+O(r_p d)$. The normalized errors from coefficient
remainders, the low derivative and freezing cost
$C(d/r_p+\alpha/(\lambda d)+\alpha/(r_p\lambda))$ by the first
moments. The multiplier equals one at unit radius, so a pair of
small reflected Fourier bumps just below half radius gives
$\|\mathcal V\|_2\simeq d^2\lambda^{-1/2}$ by differentiating
$V^2/2$. This works for nonradial cutoffs as well.

For the two single slots of $\mathsf T$ the symmetric terms agree
on $ZZ$. The quadratic product of two deviations from constant
matrices has $H^{1+\gamma}$ size $O(\delta_p^2)$ by the algebra
bound, so its commutator costs $O(\delta_p^2\alpha
\lambda^{-\gamma-\delta})$. Inversion changes the sign of the
linear deviation. Using $a_0\mathsf G=\varrho_q\mathsf T$ gives
the density coefficient $(3a_0-2a_L(0))c_\omega(0)$ to this same
accuracy. This verifies the actual single-slot tests in weights §5.
For general inputs the manuscript's $Z\partial_\omega V$ and
$\partial_\omega V$ give coefficients $-U_L,e_L^{-1}U_L$ and
$\varrho_{q^L}c_\omega$ at zero. For each weight one can also
discard the low input in (R3) and freeze the input map for $w$.
The respective costs are $O(\delta_p\alpha\lambda^{-1-\gamma})$
and $O(\delta_p^2\alpha\lambda^{-\gamma-\delta})$ by (R2) and
the product estimate. The remaining time-constant inputs cost
$O(\omega_j\alpha)$. For actual inputs on nonzero tilt take
$\rho=0$, $\alpha\le|p|$ and use weights (8).

At $p=0$, $\omega_j=\mu_j^{-\gamma}$, put
$D_0=\|\partial_xq\|_{X_{0,1}}\simeq\|w\|_{X_{0,1}}$,
$\theta=\delta/\gamma$. For $0<D_0\le E$ splitting at
$\mu_k^\gamma=E/D_0$ gives
$$
 \begin{aligned}
 \sup_J S&\lesssim\sum_k\min(\mu_k^{1/2}D_0,\mu_k^{-\delta}E)
                 \lesssim E^{1-\theta}D_0^\theta,\\
 \left\|\left(\mu_j^\delta\min(D_0,\mu_j^{-\gamma}E)\right)_j
 \right\|_{\ell^2}&\lesssim E^\theta D_0^{1-\theta}.
 \end{aligned} \tag{R4}
$$
The ball uses $|\xi|^{-1}\in L^2(|\xi|\le2)$. Combine the
weighted and unweighted slice bounds with coefficient $E\sup_J S$
to get eq:rec-edge. Here the weighted estimate may use the full
interval, while the unweighted input is estimated on each slice.
For $D_0>E$ use the latter estimate alone. For $D_0=0$ the
slope vanishes. The pure velocity triple bump at $\pm\omega/3$
gives coefficients $1,-1/2,-1$ by expanding $(1-V^2)^{-1}$,
$(1-V^2)^{-1/2}$ and the inverses on the projected mixed slot.
For one right slot the quadratic coefficients are $1/2,-1/2$
for $e,e^{-1}$ and $-1/2$ for the density. The isolated projected
cubic has norm comparable to $d^3\lambda^{-1/2}$ and the fifth
order error is $O(d^5\lambda^{-1/2})$. Weights (8) bounds
$D_0\lesssim\alpha\lambda^{-\gamma}$, proving sharpness.

## Time derivatives and the differentiated commutator

For energy (9) use $\|\partial_tq\|_{H^\gamma}\lesssim E_t$
from the slice inverse and forward estimates. Bernstein bounds
the actual $\partial_t s_i$ in the scaled supremum norm through
one spatial derivative at level $l\ge i$ by
$C\mu_i^{1-\delta}E_t$. Differentiating the ordered product
costs a summable series up to $l$ of
$C\mu_i^{1-\delta}E_t(d_i+|p|+S)$, thus at most
$C\mu_l^{1-\delta}E_t$. The differential of the segment in
energy (2) gives the same bound for $\partial_t M_l$.
Consequently the scaled $L^2$ cost of
$\mu_l^\gamma\partial_t\Delta_l A$ through one spatial
derivative is at most
$C(D_A\mu_l^\gamma\|\partial_t q_l\|_2+E_t\mu_l^{-\delta} f_l)$.
The output rates are $\gamma,1-\gamma$, both positive.
Smooth frame convergence identifies the limit at both time faces.
This proves (9), with cost $O((|p|+E_t)E_t)$ for the six maps.

In $(\partial\mathsf F)\partial_x q$ the separated costs after
passing from $\gamma$ to $\gamma-1$ are
$2^{-(j-k)}\mu_k^{-\delta}$ for $j>k$ and
$2^{-2\gamma(k-j)}\mu_j^{-\delta}$ for $k>j$ after removing
the coefficient norm in $H^\gamma$. Near the diagonal use
$L^3\cdot L^6\subset L^2$. This proves the weighted product
in energy (10) at both edges. For $\mathsf F\partial_x\partial q$
apply (R2) at $a=\gamma-1$. In particular each spatial and time
row satisfies $\|\partial w\|_{H^{\gamma-1}}\lesssim E_t$ on
a slice. The TeX alternative for $H^\gamma H^\gamma$ gives
the same result since each top input $l$ leaves the summable
$\mu_l^{-\delta}$ after summing the lower input or the returned
output.

The coefficient improvement $[e]_{C^{1/2}}\lesssim(|p|+B)B$
follows from (R1)'s increment proof by Cauchy–Schwarz on
$\sum_l d_l\min(1,\mu_l|z|)$ with $\mu_l^{1/2}d_l$.
For $k\le j+3$ use the half moment of $P_j$, for $k>j+3$
use the mean-zero coefficient projection near $k$.
Passing from $\gamma-1$ to $\gamma-1/2$ costs kernels
$2^{-(1-\gamma)(j-k)}$ and $2^{-\delta(k-j)}$.
Young on each slice and Minkowski in time give eq:rec-half
for every commuted slot. At $p=0$ its right side is at most
$C\mathcal I H_{\gamma,1}$.

### An independent velocity calculation

On the initial face take $F=0$, $F_t=W$. Put
$\kappa=\ell_0$, $r=\ell_{\rm sp}$,
$c_*=1-|r|^2=(1+|p_{\rm sp}|^2)^{-1}$ and
$D=1-2\kappa W-c_*W^2$. Each projection fixes the spatial
columns. Thus $e_i=\partial_i$, $e_0=T=D^{-1/2}(1,-Wr)$
on this face, $n^2=\varrho_q^2=D$ and $\beta_{\rm sh}=Wr$.
The solved row gives $R_{00}=2Wr\cdot\partial_x W$. The trace
and mixed slots give $w_{00}=w_{ih}=0$ and
$z_h=w_{0h}=a_0 D^{-1}\partial_h W$. In particular the exact
trace equation for scalar entries in source eq:src-slots implies
$$
 \partial_t w_{00}=\sqrt D\left(\sum_i\partial_i z_i-
                    \mathcal S_{{\rm tr},0}\right),\qquad
 \partial_t w_{0h}=Wr\cdot\partial_x z_h-\sqrt D\,
                    \mathcal S_{{\rm tr},h}. \tag{R5}
$$
Here $e_0$ acts on the spacetime entries before restriction.
In general $\partial_t e_i$ cannot be set to zero.
The frame recurrence and normalization give
$\|\mathbf D e\|_3\lesssim S\|\partial q\|_3$, since every
inhomogeneous term costs $C d_l\|\partial q\|_3$ using actual
truncated derivatives. Thus $\|\mathcal S\|_2\lesssim
S\|\partial q\|_3\|\partial_x W\|_6$, including both frame
slots. For radius $C\lambda$ and slope size $O(\alpha)$ this
is $O(\alpha^3\lambda^{1-\gamma})$. In differentiating $z$
the coefficient errors cost $O(\alpha^2\lambda^{1-\gamma})$
by $L^3\cdot L^6$. This proves weights (13) independently.

For energy (16)–(19) take $W=\rho+v$ with signed low velocity
as in the manuscript and $v=d\Psi(x/h)\cos(r_0\lambda x_i)$,
$|r_i|$ maximal, $r_0$ just below $1/2$. Put
$\tau=\delta$ or $1/2$, $d=\alpha\lambda^{-\tau}$,
$h=\lambda^{-2(1+\gamma-\tau)/3}$ and
$M=d\lambda^2h^{3/2}=\alpha\lambda^{1-\gamma}$.
Then $\lambda h\ge1$ and the fixed small Fourier radius of
$\Psi$ permits $P_jv=0$ and positive multiplier on the doubled
bands. By (R5), $(\partial_\beta w_{0b})_{\beta b}$ is
$a_0\operatorname{diag}(\Delta v,\partial_x^2v)$ up to
$O_{L^2}(\alpha+\alpha M)$. Since only $c=a=0$ contributes
to $C_j$, the sign is minus. With $s=\rho(0)$, differentiation
of the full future column gives
$$
 \mathcal E'(s)=D(s)^{-3/2}
       (\kappa+c_*s,-(1-\kappa s)r).
$$
The low commutator costs $C r_p\alpha M/\lambda$ by the first
moment. The Taylor error after freezing the high coefficient
is $O(d^2+\alpha h d)$ in supremum. The main Hessians miss
$P_j$. Thus the leading array is
$-a_0\mathcal E'(s)^\beta P_j(v\,\operatorname{diag}
(\Delta v,\partial_x^2 v)_{\beta b})$, with relative error
bounded against $r_p d M$ by
$C(\alpha+\lambda^{\gamma-1}+\alpha/(\lambda d)+d/r_p+
\alpha h/r_p)$. This is uniformly small. On the positive
doubled packet the Laplacian and selected spatial contraction
have fixed sign and sizes at least $c\lambda^2$ and
$c|r|\lambda^2$ on the contributing inputs. Use
$|\kappa+c_*s|+|r|\gtrsim r_p$ and the $L^2$ scale $h^{3/2}$
of the squared envelope. This gives
$$
 \lambda^\gamma\|C_j(0)\|_2\gtrsim
     r_p\alpha^2\lambda^{1-\tau},\qquad
 B(0)^2 H_{\gamma,1}\lesssim\alpha^3\lambda^{1-2\tau}.
 \tag{R6}
$$
For $\tau=\delta$ this reaches the loss $1-\delta$ in energy
(10). For $\tau=1/2$ the ratio is at least
$c(r_p/\alpha)\sqrt\lambda$. On each fixed graph the lower
bound and the upper bound on $B^2$ persist up to constants
on a sufficiently short interval by smoothness. Restricting
decreases $H_{\gamma,1}$. Both sides acquire the same interval
length, so no common lower bound on these lengths is needed.

For fixed $p\ne0$, $j\ge0$, set $\rho=0$ and
$v=d\psi_2(\lambda x)\cos(R_*\lambda x_i)$ as in TeX §4.3.
Now $S+\|\partial q\|_3\lesssim d$ and
$\|\partial_x W\|_6\lesssim d\sqrt\lambda$ for fixed $R_*$,
so (R5) gives errors $O_{L^2}(d^2\sqrt\lambda)$ in the Hessian
array. After commuting the errors are $O_{L^2}(d^3\sqrt\lambda)$.
The two mean terms on rescaling have leading coefficients
$-R_*^2/2$ and $-r_i R_*^2/2$ multiplying $\psi_2^2$. Its
Fourier transform is positive near the unit sphere, where
both output symbols equal one on the sphere. Doubled
modulations disappear. This yields the tilted obstruction at
fixed output as $d\downarrow0$, and also L1-04 (9) uniformly
in output with $d=\alpha\lambda^{-\delta}$. At $p=0$ the
linear term $\mathcal E'(0)$ vanishes and the ball is bounded
by eq:rec-half. The low velocity in (R6) matters.

As a sign check, $q=0$ on any reference plane gives $e=I_4$
and $w=C_j=0$. A single small plane wave $q=\xi f(\xi\cdot y)$,
$m^{-1}(\xi,\xi)=0$, solves the trace equation since
$\mathbf g_q m^{-1}\xi=(1+f\,m^{-1}(\ell,\xi))\xi$.
The linear frame change is $-(m^{-1}\ell)\otimes\xi f$,
and $w$ starts with $a_0\xi\otimes\xi f'$. The putative
quadratic commutator vanishes by $m^{ca}\xi_c\xi_a=0$.
This is a local algebra check. The wave has no transverse decay
and supplies no finite-energy lower bound.

## Boundary of propagation

With $D_j=\sum_l\min(1,\mu_l/\mu_j)b_l$ the unweighted
$\mu_j^\gamma$ square sum costs $C H_{\gamma,1}$ by the two
rates $1-\gamma,\gamma$. For weights (11), integrate the spatial
derivative on high $q_l$ onto the kernel or coefficient only.
The low input costs $\mu_l b_l$. At high input the derivative
of a coefficient in $L^3$ against $L^2$ uses the output kernel
in $L^{3/2}$ at cost $C\mu_j$. For the difference kernel the
derivative of $e$ splits at $j$ into a supremum of size
$C\delta_p\mu_j^{1-\delta}$ and an $L^3$ tail of size
$C\delta_p\mu_j^{-\delta}$ by (R1). Thus the commutator costs
$C\delta_p\mu_j^{1-\delta}D_j$, including the time row.
This also verifies L1-02 (B11)–(B13). For its flat residual
apply the same estimate to $\mathsf F-\mathsf F(0,I_4)$.
In the remaining constant map the $00$ and spatial entries
cancel by closure. The mixed residual is $a_0\partial_i
(\partial_t q_{\rm t}-\sum_h\partial_h q_{{\rm sp},h})$,
whose coefficient difference has the same smallness.

For $G_b=(P_j w_{ab})\vartheta^a$ use the dual coframe.
The trace subtracts $C_{j,b}$ and
$m^{ca}G_b(\mathbf D_{e_c}e_a)$ from $P_j\mathcal S_{{\rm tr},b}$.
The curl subtracts the antisymmetrized commutator and
$G_b([e_c,e_a])$ as in energy (11). The other terms cost
$C B^2 D_j$ by translations eq:tr-source, eq:tr-increment
and the full frame bound. They cannot cancel (R6) in absolute
norm. The signed mass uses $2\sum_b\int S[G_b](T,e_0)d\mu_g$
with $n\,d\mu_g=\varrho_q\,dx$. Its change depends on pairings.
There is no lower bound for that change from (R6).

Current eq:cur-one in both directions costs
$C(\delta_p+\mathcal I(I)+\delta_p |I|\mu_j^{1-\delta})D_j$
for the difference of projected norms on $I$. This proves
the short interval estimate. The first unsupported extension is
the following estimate for $\mathcal I(J)\le1$,
$$
 \left(\sum_{|J|\mu_j^{1-\delta}>1}
   \mu_j^{2\gamma}\sup_J\|P_jw(t)\|_2^2\right)^{1/2}
 \stackrel{?}{\lesssim} E_{t_0}
             +(\delta_p+\mathcal I(J))H_{\gamma,1}. \tag{R7}
$$
The absolute majorant has entries at least
$\mu_j^{1/2}\mu_l b_l$ for any fixed $l\le j$ before the
factor $\delta_p |J|$. Subdivision costs
$\lceil |J|\mu_j^{1-\delta}\rceil$ comparisons. A falsifiable
next test is a signed mass comparison for averages at radius
$\mu_j^{-1}$ recovering the output annulus with total cost
$C(\delta_p+\mathcal I(J))H_{\gamma,1}$ after weighting and
squaring across these indices. No such comparison, rough flow
or endpoint assertion is used here.

## Versions checked

| File | Locators | SHA-256 prefix |
|---|---|---|
| [Card](L17.md) | (L17.1)–(L17.4) | EA4E58DC4F42 |
| [Notation](../notes/notation.md) | Chart, frames, blocks | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | eq:frame-solved, eq:frame-definition, Lemma 1, eq:frame-recurrence, eq:frame-normalization, §3.1 | B24472725A08 |
| [Source](../tex/source.tex) | eq:src-slots, eq:src-form | 002E316EA05A |
| [Translations](../tex/translations.tex) | eq:tr-source, eq:tr-increment, eq:tr-output, eq:tr-weighted for unit weights | 1738BD775796 |
| [Current](../tex/current.tex) | eq:cur-div, eq:cur-one, eq:cur-slope, sec:cur-ball | 726E074326D3 |
| [Earlier spatial argument](L1-02-reconstruction.md) | (B1)–(B15) retested | 3A8E1E07937E |
| [Earlier result](L1-04-result.md) | (2), (4)–(11) retested | C6F2E0B6C6CA |
| [Energy](L17-01-energy.md) | §§1–6, (1)–(19) | 4E01B389CC5F |
| [Weights](L17-02-weights.md) | §§1–7, (1)–(16) | 363D11CA53B8 |
| [Manuscript](../tex/reconstruction.tex) | §§1–4 in full | A3C6ECB7473C |
| [Shared style](../../tex/krs.sty) | Commands and theorem declarations | 96D39B73944D |
| [Review copy](../review/2026-12-25-reconstruction.html) | Labels, references and formula annotations | 3E5A35016597 |

The subproject check `python -B tools/check.py` passed. I also ran
its `manuscript_tex` check directly on reconstruction for 25 December.
The 23 numbered equations and 36 references passed, and 436
formula annotations and 36 labels matched the review copy.
No native TeX engine was available for a layout check.
