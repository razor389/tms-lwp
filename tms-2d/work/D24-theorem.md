# D24a · The Cauchy problem in two space dimensions

23 December 2026 · [Question](D24.md) · [Physical data](D22-data.md) · [Stability](D23-stability.md)

## 1. Statement for review

Work on $\mathbb R^{1+2}$ in physical harmonic graph coordinates.
Write $m=\operatorname{diag}(-1,1,1)$, $Q(V)=1+m^{-1}(V,V)$,
$\mathcal H^s=H^s_x\times H^{s-1}_x$ and
$\phi[t]=(\phi,\partial_t\phi)(t)$. Use $dt,dx$ in function
norms, with time outermost.

**Proposed theorem.** Let $s\ge7/3$ be real. For
$D=(\phi_0,\phi_1)\in\mathcal H^s$ suppose
$$
 P=(\phi_1,\partial_x\phi_0),\qquad
 \|P\|_\infty\le A,\quad Q(P)\ge q_*>0,\quad
 \|P\|_{\dot H^{4/3}}\le M .
$$
One may take $R=c(A,q_*)(1+M)^{-3}$, $0<c\le1$, and
$I_R=[-R,R]$. On this interval the problem
$$
\begin{aligned}
 &\partial_\alpha\big(Q(d\phi)^{-1/2}m^{\alpha\beta}
                         \partial_\beta\phi\big)=0,\qquad \phi[0]=D,\\
 &Q(d\phi)\ge q_*/2,\qquad
 \phi\in C(I_R,H^s)\cap C^1(I_R,H^{s-1})\cap C^2(I_R,H^{s-2})
\end{aligned} \tag{1}
$$
has a solution depending continuously on the data in these
norms on the same interval. The choice of $c$ is independent
of $s$. This includes $H^{7/3}\times H^{4/3}$ and the original
target $H^{19/8}\times H^{11/8}$.

Uniqueness allows a distributional competitor with ordinary
pairs locally in $L^\infty_t\mathcal H^{7/3}_x$ up to the faces,
$Q>0$ almost everywhere and locally integrable current in the
interior. Use spatial cutoffs and the traces of D21c (3).
Agreement of the pairs on a ball propagates at speed one
in either direction, with strict timelikeness of the first
graph on the comparison region as in D21a (2).

This guide gives the implication from the calculations cited
below. Those calculations and their combination still require
human verification.

## 2. Which stability estimate enters the proof

For two data sets in §1 use the same bounds and interval.
Write $\Delta$ for the first minus the second. Set
$$
\begin{aligned}
 W_R(f,v)&=\|\langle R D_x\rangle^{1/2}f\|_2+
                 R\|\langle R D_x\rangle^{-1/2}v\|_2,\\
 S(J)&=L^{20/3}_J L^5_x,\qquad S_0(J)=L^8_J L^{14/3}_x ,
 \qquad D_x=-i\partial_x .
\end{aligned}
$$
For any closed $J\subset I_R$ with $0<h=|J|/R\le1$,
the further conclusion of D23a (1) is
$$
\begin{aligned}
 &\sup_{I_R} W_R(\Delta\phi[t])
       +R^{9/20}h^{-1/20}\|\Delta\phi\|_{S(J)}\\
 &\qquad+R^{25/56}h^{-3/56}\|\Delta\phi\|_{S_0(J)}
               \lesssim_{A,q_*} W_R(\Delta D).
\end{aligned} \tag{2}
$$
The two data sets may be far apart. Only the analogous
estimate within a single small perturbation ball is used
for the construction and the rough comparison. A stronger
unscaled conclusion needs an additional argument for the
low frequencies of the velocity. We give it separately
at the end.

**Proof order.** D24b obtains a short interval estimate for
arbitrary one-forms. D24c closes the smooth graph bounds and
gives existence for smooth data. D24d uses only free scalar
waves and their forced estimate at half a derivative to
compare smooth graphs. D24e takes limits and proves the
physical comparison. D24f assembles (1) and (2).

The analytical inputs are the local derivations identified
by part and equation or section. Their numbers are local
to each part. We need no assertion from D01–D04, the
three-dimensional project or a paper on rough metrics.
The graph and Fourier conventions are collected at the end.
Sharpness of the regularity threshold is open.
