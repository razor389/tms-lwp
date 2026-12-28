# L2-01 · Endpoint perturbations of an affine plane

21 December 2026 · [Smooth estimates](L2-01.md) · [Stability](L2-01-stability.md) · [Zero slope](H1-01.md) · [Conventions](../notes/notation.md)

## Statement

Set $s=7/4$, $I=[0,1]$, $\mathcal H^l=H^{l+1}(\mathbb R^3)\times
H^l(\mathbb R^3)$, $D=(f_0,f_1)$ and $r[D]=(f_1,\partial_x f_0)$.
Fix $|p|\le A$, $Q_p=1+m^{-1}(p,p)\ge q_*>0$. There is
$\varepsilon_*=\varepsilon_*(A,q_*)>0$ such that for real
$D\in\mathcal H^s$ with $e_0=\|r[D]\|_{H^s}<\varepsilon_*$ the graph
$$
 \phi=p_0t+p_{\rm sp}\cdot x+f,\qquad r=df,\qquad
 Q=1+m^{-1}(p+r,p+r)
$$
with perturbation data $D$ solves
$\partial_\alpha(Q^{-1/2}m^{\alpha\beta}\partial_\beta\phi)=0$
distributionally on $I$, with $Q\ge q_*/2$. It is unique among
timelike solutions with $f\in C_I H^{s+1}\cap C_I^1 H^s$.
There is also uniqueness relative to this graph on shrinking balls
against local competitors in the corresponding class.

For every real $l\ge s$, data in $\mathcal H^l$ give
$f\in C_I H^{l+1}\cap C_I^1 H^l\cap C_I^2 H^{l-1}$ and
$$
 \boxed{\begin{aligned}
 \|r\|_{X_l}
 &:=\left(\sum_{k\ge0}2^{2lk}\sup_{t\in I}\|P_kr(t)\|_2^2\right)^{1/2}
 \lesssim_l\|r[D]\|_{H^l},\\
 \sup_I\|f(t)\|_2&\le\|f_0\|_2+C e_0,\\
 \|r\|_{L^2_I B^{11/18}_{\infty,2}}
   +\sum_{k\ge0}\|P_k\Theta\|_{L^3_I L^6_x}&\lesssim e_0 .
 \end{aligned}} \tag{R1}
$$
The perturbation and $\Theta$ depend continuously in these norms on $(p,D)$
in the relative topology of the plane set times $\mathcal H^l$.
The graph tensor $\Theta=Q^{-1/2}\partial^2 f$ is taken in original
coordinates. Use positive component norms and $dt,dx$.
The constants allow dependence on $A,q_*$ and fixed cutoffs.
[L2-01 (2)](L2-01.md) applies at the same plane, and
[(V7)](L2-01-stability.md) compares full graphs even at different
planes on all the indicated balls. A fixed vertical translation of
either graph is allowed in this last comparison, using the translated
heights on both sides.

## Exact smooth increments

We first construct a continuous flow on
$\mathcal B_\delta=\{D\in\mathcal H^s:\|r[D]\|_{H^s}<\delta\}$.
Use the final threshold $\eta_0$ of [L2-01 (1), (2)](L2-01.md)
including the reduction for (V7). For $i\ge0$ take real even spatial
cutoffs $S_i=\rho(2^{-i}D_x)$ as in [H1-01 (3)](H1-01.md),
$S_{-1}=0$, $P_i=S_i-S_{i-1}$. Choose
$\max(1,\|\rho\|_\infty)\delta<\eta_0$, allowing a further reduction
below. Truncate only $D$. Write $r^{(i)}$ for the perturbation
slope with data $S_iD$ about $p$, $r^{(-1)}=0$.

For $D\in\mathcal B_\delta\cap\mathcal H^l$ fix an integer $M>l$.
Let $c_j=2^{lj}\|P_jr[D]\|_2$ and
$a_i=\sum_{0\le j\le i}2^{-(M-l)(i-j)}c_j$.
The same-plane estimate (2) for the increment $w_i=r^{(i)}-r^{(i-1)}$
and (1) separately on both solutions give
$$
 \|w_i\|_{C_I L^2}\lesssim 2^{-li}c_i,\qquad
 \|w_i\|_{C_I H^M}\lesssim_M\sum_{j=0}^i2^{(M-l)j}c_j
       =2^{(M-l)i}a_i .
$$
Only the input is telescoped in the second bound. At each spatial
output $k\ge0$, including the ball at zero, these estimates give
$$
 2^{lk}\sup_I\|P_kw_i\|_2\lesssim_M K_{k-i}a_i,\qquad
 K_d=\begin{cases}2^{ld}&d\le0,\\ 2^{-(M-l)d}&d>0.\end{cases}
$$
Both signs of the evolution are already included on the single
interval $I$. There is no output support assumption. Sum over
increments at each output and use $\ell^1*\ell^2\to\ell^2$ to obtain
$$
 \boxed{\displaystyle
 \sup_{n>J}\|r^{(n)}-r^{(J)}\|_{X_l}
 \lesssim_{l,M}\|\mathbf1_{i>J}a_i\|_{\ell^2_i},\qquad J\ge-1 .} \tag{R2}
$$
By finite overlap and Plancherel,
$\|a\|_{\ell^2}\lesssim_{l,M}\|r[D]\|_{H^l}$ and $X_l$ controls
$C_I H^l$ on these continuous paths. Take the limit in $C_I H^l$,
then on finite output sums to retain (R2) in $X_l$. Taking $J=-1$
gives the first bound in (R1). Integrate $r_0$ from $f_0$ to recover
$f$ in $C_I L^2$ and use $\partial_x f=r_{\rm sp}$ for convergence
in $C_I H^{l+1}$. This also identifies the initial traces.

## Equations and spacetime bounds

Set $v=p_0+r_0$, $W=p_{\rm sp}+r_{\rm sp}$. In these coordinates
$n^2=Q/(1+|W|^2)$, $\beta_{\rm sh}=vW/(1+|W|^2)$.
The smooth graphs obey
$$
 \partial_t W_i=\partial_i v,\qquad
 (1+|W|^2)\partial_t v
   =Q\,\partial_i W_i-W_iW_j\partial_i W_j+2vW_i\partial_i v .
 \tag{R3}
$$
All the coefficients after solving for $\partial_t v$, the lapse,
shift, inverse metric, $Q^{-1/2}$ and the divergence flux are
analytic in $r$ on a ball of uniform radius. This follows by expanding
the denominators about $Q_p$ and $1+|p_{\rm sp}|^2$ with the
numerators bounded there. After subtracting each value at $p$,
these functions are continuous in $(p,r)$ into $H^l$ for $r\in H^l$
small in $H^s$. Indeed a monomial of degree $d\ge1$ costs at most
$C_s^d d^l\|r\|_{H^s}^{d-1}\|r\|_{H^l}$ by convolution,
$\|\widehat r\|_1\lesssim_s\|r\|_{H^s}$ and
$\langle\sum\xi_i\rangle^l\le d^{l-1}\sum\langle\xi_i\rangle^l$.
The coefficients are continuous in $p$ with total size at each
degree at most exponential in $d$ uniformly. Reduce $\delta$ once
using (1) to ensure geometric decay before the factor $d^l$.
Multiplication by $H^l$ acts on $H^{l-1}$ by interpolation between
$L^2$ and the $H^l$ algebra.

Consequently $\partial r$ and $\Theta$ converge in $C_I H^{l-1}$
by (R3), and the constant-subtracted flux converges in $C_I H^l$.
This proves the divergence equation, $C_I^2 H^{l-1}$ for the height
perturbation and $\operatorname{tr}_{\mathbf g}\Theta=0$ with
$\mathbf g=m+d\phi\otimes d\phi$. The contraction of
$\mathbf\Gamma^\gamma_{\alpha\beta}
=(\mathbf g^{-1}d\phi)^\gamma\sqrt Q\,\Theta_{\alpha\beta}$
with $\mathbf g^{\alpha\beta}$ vanishes in this regularity.
The strict timelike bound passes by uniform convergence.

At $\alpha=7/29$ in [L1-01 (11)](L1-01.md) use (1) and the finite
annular overlap under [L2-01 (3)](L2-01.md). The conversion includes
the bounded slice Jacobian, time dilation and tensor matrices.
Uniformly over the smooth approximants,
$$
 \|P_kr^{(i)}\|_{L^2_I L^\infty}
    \lesssim e_0(1+k)^{1/2}2^{-73k/116},\qquad
 \|P_k\Theta^{(i)}\|_{L^3_I L^6}
    \lesssim e_0\,2^{-k/348} . \tag{R4}
$$
The bounded frequencies use Bernstein. At fixed $k$ the blocks
converge in the indicated norms by $C_I L^2$ convergence and
Bernstein. The bounds are summable after multiplying the first by
$2^{11k/18}$ since $73/116>11/18$. This proves strong convergence
in the last line of (R1), with the Besov square sum inside $L^2_I$.
The same reasoning gives continuity there for any convergent
sequence of planes and slopes in $C_I H^s$ obeying (R3) and uniform
(R4) with a common timelike margin.

## Changing the plane in the low norm

Let $\mathcal S_t^pD=(f(t),\partial_t f(t))$ be the perturbation
state. Use this notation first for the smooth solutions.
Take $\delta$ so small that for smooth inputs of slope size at most
$\max(1,\|\rho\|_\infty)\delta$ estimate (1) keeps the slope size of
every state below $\eta_0/2$. For two such inputs $D,\widetilde D$
and admissible planes $p,\widetilde p$, set
$\widetilde e_0=\|r[\widetilde D]\|_{H^s}$. Then
$$
 \boxed{\displaystyle
 \sup_{0\le t\le\tau}\|r[\mathcal S_t^pD]-
             r[\mathcal S_t^{\widetilde p}\widetilde D]\|_2
 \lesssim \|r[D]-r[\widetilde D]\|_2+
       \tau |p-\widetilde p|\min(e_0,\widetilde e_0),
 \qquad 0\le\tau\le1 .} \tag{R5}
$$
Here the full slopes can differ by a nonzero constant at infinity.
The left side measures only perturbations. For the height difference
add $\|f_0-\widetilde f_0\|_2$ to $\tau$ times this slope bound.

Write $F_p(r)$ for the right side of (R3) divided by $1+|W|^2$.
At common perturbation $r$,
$$
 \|F_p(r)-F_{\widetilde p}(r)\|_2
 \lesssim |p-\widetilde p|\,\|\partial_x r\|_2 . \tag{R6}
$$
Indeed $F_p(r)$ is a bounded smooth matrix of $p+r$ acting on
$\partial_x r$, with bounded coefficient derivatives on the entire
bounded range, even at $Q=0$. The interpolation here concerns only
the algebraic coefficients. No solution for an intermediate plane
is needed.

For smooth data put $D_*(a)=\mathcal S_a^pD$ and consider
$G(a)=\mathcal S_{\tau-a}^{\widetilde p}D_*(a)$ for $0\le a\le\tau$.
These data are inside the larger smooth threshold for any admissible
$\widetilde p$. The path is continuous in $\mathcal H^0$ by (2) and
time continuity at each fixed input. Smooth restart at plane
$\widetilde p$ holds whenever the new state fits the threshold.
Indeed the time shift by $h$ of the full graph differs from the
graph restarted from the perturbation state by the constant
$\widetilde p_0 h$, so smooth uniqueness applies. Thus for fixed
$a<\tau$ and sufficiently small $h>0$, (2) gives
$$
 \begin{aligned}
 \|r[G(a+h)]-r[G(a)]\|_2
 &\lesssim \|r[D_*(a+h)]-
               r[\mathcal S_h^{\widetilde p}D_*(a)]\|_2\\
 &\le C h |p-\widetilde p|e_0+o_a(h).
 \end{aligned}
$$
The spatial slope tangents coincide by (R3). The time component
costs (R6) and (1). The two smooth flows used in (2) start at
$D_*(a+h)$ and $\mathcal S_h^{\widetilde p}D_*(a)$, both within
$\eta_0$ by the margin and continuity.

For any continuous path $Z$ in a normed space with
$\limsup_{h\downarrow0}\|Z(a+h)-Z(a)\|/h\le b$ at each $a<\tau$,
$\|Z(t)-Z(0)\|\le bt$. Otherwise for small $\epsilon>0$ the function
$\|Z(a)-Z(0)\|-(b+\epsilon)a$ would have a positive value at some $t$
and a minimum on $[0,t]$ strictly before $t$, contradicting the
negative upper right derivative there. Apply this to $r[G]$, then
use (2) at $\widetilde p$ to change the initial data. Exchanging
the two pairs gives the minimum in (R5).

## Continuity and local comparison

For $(p_j,D_j)\to(p,D)$ in the stated topology on
$\mathcal B_\delta\cap\mathcal H^l$, the sequences $c$ converge in
$\ell^2$ by finite overlap and the reverse triangle inequality.
Then $a$ converges in $\ell^2$, so the tails in (R2) tend to zero
uniformly in this sequence. At fixed input cutoff $J$, (R5)
gives convergence of perturbation slopes in $C_I L^2$. By (1) at
$M>l$ the corresponding weighted output differences are bounded by
$$
 C\,2^{lk}\min\{o_{j\to\infty}(1),C_{J,M}2^{-Mk}\}.
$$
This gives convergence in $X_l$ by square summability, then (R2)
removes $J$. Height recovery, (R3) and (R4) give the remaining
continuity. Smooth inputs in the open set recover their smooth
solutions by (2) against their own truncations. Thus arbitrary
smooth Sobolev approximations converging strongly in the input
topology give this same limit, also with varying planes. The tail
argument is pointwise in the limiting data. Uniformity over a ball
fails already for (R2) as a convergence statement at time zero,
by placing fixed small slope norm above any chosen cutoff.

Pass to the limit in (2), (R5) and (V7). On each finite ball a
constant slope change has finite $L^2$ norm. To allow different
vertical constants in (V7), use its first line unchanged and
integrate the time derivative from the translated heights. Thus
agreement on a ball at time zero gives agreement on the corresponding
open shrinking cone for any two constructed graphs. This conclusion
uses the estimate on the smooth approximants, which need not
themselves agree exactly after Fourier truncation.

## Restart and local uniqueness

For $D,\mathcal S_h^pD\in\mathcal B_\delta$ and $h,t\ge0$,
$h+t\le1$, smooth restart and continuity at both states give
$$
 \mathcal S_t^p(\mathcal S_h^pD)=\mathcal S_{t+h}^pD . \tag{R7}
$$
Indeed for fixed $h$ strong smooth approximations have both states
in the open set eventually. Take $\varepsilon_*$ small enough that
$\|r[\mathcal S_t^pD]\|_{H^s}<\delta/2$ throughout $I$ by (R1)
for $e_0<\varepsilon_*$. This smaller threshold is for uniqueness
against arbitrary solutions.

Let $\psi$ be any distributional solution with pointwise $Q(d\psi)>0$ and
$C_t H^{s+1}_{x,\mathrm{loc}}\cap C_t^1 H^s_{x,\mathrm{loc}}$
regularity on compact subcylinders including the base, with the same
data as $\phi$ on $B_R=B(x_*,R)$. Its domain contains the shrinking
balls $B_{R-t}$ up to the comparison time. Write $(v,W)=d\psi$,
$\pi=v/\sqrt Q$ with $Q=1+|W|^2-v^2$. In original coordinates
$$
 \partial_t(\pi-p_0/\sqrt{Q_p})
   =\partial_i(W_i/\sqrt Q-p_i/\sqrt{Q_p}),\quad
 \partial_t(W-p_{\rm sp})=\partial_x v,\quad
 v=\pi\frac{\sqrt{1+|W|^2}}{\sqrt{1+\pi^2}} . \tag{R8}
$$
The right sides of the differential identities are continuous
in $L^2$ on compact subcylinders by the spatial chain rule and
a positive local timelike margin. The subtractions also give
global $L^2$ quantities for small global perturbations. Thus the
momentum and spatial slope after subtraction are $C^1 L^2$ there
by the distributional equations. For $U=(\pi,W)$ the inverse
formula has Taylor remainder divided by $h$ bounded in $L^2$ by
$C\|\Delta U\|_\infty\|\Delta U/h\|_2=o(1)$. Its derivatives in
$\pi,W$ are $Q^{3/2}/(1+|W|^2)$ and $vW/(1+|W|^2)$ respectively.
Substituting (R8) recovers (R3), including the mixed term.
The perturbation state
$D_c(t)=(\psi-p_0t-p_{\rm sp}\cdot x,v-p_0)$ therefore has a
continuous $\mathcal H^0$ tangent determined locally by its state,
including a right derivative at the base.

Use the [local restart argument](H1-01-cones.md) in perturbation
variables. Fix $R'<R$ and $t_1\le1$, $t_1<R'$, in the common domain.
Suppose the states agree on $B_{R_0}$ at $t_0<t_1$, $R_0=R'-t_0$.
Choose $\chi=1$ near $\overline B_{R_0}$ with compact support in
$B_{R-t_0}$. For short $0\le a\le h_0\le t_1-t_0$ set
$$
 D_e(a)=\mathcal S_{t_0}^p D+\chi(D_c(t_0+a)-D_c(t_0)).
$$
This global curve is continuous in $\mathcal H^s$ by extension
of the correction by zero. It lies in $\mathcal B_\delta$ for a
short time by the strict margin and equals the competitor on $B_{R_0}$.
For any $0<\tau\le h_0$ restrict
$G(a)=\mathcal S_{\tau-a}^pD_e(a)$ to $B_{R_0-\tau}$. For fixed
$a<\tau$ and small $h>0$ use (R7) at $D_e(a)$ and (V7) on $B_{R_0}$
for elapsed time $\tau-a-h$. Its output ball contains $B_{R_0-\tau}$.
With $\mathcal H^0(B)=H^1(B)\times L^2(B)$,
$$
 \|G(a+h)-G(a)\|_{\mathcal H^0(B_{R_0-\tau})}
 \lesssim \|D_e(a+h)-\mathcal S_h^pD_e(a)\|_{\mathcal H^0(B_{R_0})}
 =o_a(h).
$$
The tangents agree on $B_{R_0}$ by (R3), (R8). The correction outside
this ball need not solve an equation. The continuous path argument
after (R6) gives $G(\tau)=G(0)$, which by (R7) for the reference
extends agreement to $B_{R_0-\tau}$. Agreement through a time on the
inner cone is closed by continuity on compact subballs and extends
to the right, hence reaches $t_1$. Exhaust by $R',t_1$.
For a global competitor take arbitrarily large $R$. This proves
uniqueness without a spacetime or approximation hypothesis on the
competitor.

## A sharpness test for plane dependence

Suppose the admissible planes include an open arc
$p(a)=(0,a,0,0)$ around some $a>0$. For $l\ge s$ use
$c(a)=(1+a^2)^{-1/2}$ and
$a_\lambda=a+\pi/(\lambda|c'(a)|)$, $\lambda\to\infty$.
Put $F(z)=\epsilon\lambda^{-l-1}\sin(\lambda z)$ and fix a smooth
compact $\chi=1$ near $\overline B_4$. Take identical perturbation
data for the two planes,
$$
  D_\lambda=(\chi F(x^1),-c(a)\chi F'(x^1)).
$$
Their $\mathcal H^l$ size is at most $C_l\epsilon$ by Fourier
translation, so they fit any prescribed small ball for fixed
sufficiently small $\epsilon$.

For $d=a,a_\lambda$ first use velocity $-c(d)\chi F'$.
On $B_{4-t}$ the solution is $d x^1+F(x^1-c(d)t)$ by
[the tilted exact waves and smooth comparison](H1-01-cones.md).
Indeed the Hessian is proportional to
$(dx^1-c(d)dt)^{\otimes2}$ of zero graph trace, with
$Q=(\sqrt{1+d^2}+dF'/\sqrt{1+d^2})^2>0$.
At time one the phase difference tends to $\pi$.
Pair the difference of the first spatial perturbation slopes
with $\zeta(x)\cos(\lambda(x^1-c(a)))$ for a fixed nonnegative
nonzero $\zeta\in C_c^\infty(B_3)$. After division by
$\epsilon\lambda^{-l}$, the absolute pairing tends to $\int\zeta$
by the cosine product formula and integration by parts.
Restoring the common velocity changes the pairing by
$O(\epsilon\lambda^{-l-1})$ by (2) at $p(a_\lambda)$.
The test has $H^{-l}$ norm $O_l(\lambda^{-l})$ by rapid Fourier
decay away from the translated bumps. Hence the output perturbation
slopes differ in $H^l$ by at least $c_l\epsilon$ even as the plane
distance tends to zero and the two perturbation inputs are identical.
Uniform continuity in the plane over this data ball fails. The
sequence $D_\lambda$ itself has no strong $\mathcal H^l$ limit.

## Review and verdict

An independent derivation obtained the two output tails, the
comparison by smooth restart in (R5) and the common-velocity test.
A fresh referee checked (R1)–(R8) and the example, in particular
the margin for both inputs in (R5), the order of the cutoff and
data limits, and the two mixed terms in the tangent. The local
argument now specifies pointwise timelikeness and denotes the
interior radius by $R_0$. The Besov margin in (R4) is $19/1044$.

This proves the endpoint statement for perturbations about one
admissible plane, including continuous dependence when the plane
varies. The inputs are [L2-01 (1), (2)](L2-01.md),
[(V7)](L2-01-stability.md), [L1-01 (11)](L1-01.md) and smooth cone
comparison. The review takes these estimates within their stated
scope. [Localization and global summation](L3.md) remain to be proved
for general bounded data.
