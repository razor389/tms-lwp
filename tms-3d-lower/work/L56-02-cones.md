# L56 · Propagation of equality on compact physical cones

27 December 2026 · Independent derivation for [L56](L56.md) · Conditional on the extension input (E) below

Let $\epsilon\in\{-1,1\}$, $0\le d<L$ and
$$
 \mathcal C=\{(\tau_0+\epsilon t,z):0\le t\le d,\ |z-z_*|\le L-t\}.
$$
For $i=0,1$ suppose $\phi^i$ solves the physical graph equation in distributions
on a neighborhood of $\mathcal C$, allowing one-sided neighborhoods at included
time faces. Assume locally uniform positive timelike margins and local
$L^\infty_\tau H^{r_i}_z$ bounds through the faces on $P^i=d_X\phi^i$, with
$r_0=r\in(5/3,7/4]$, $r_1=5/3$. Read both by Lemma 3. If the slopes agree
on the base, then $P^0=P^1$ on $\mathcal C$ and $\phi^1-\phi^0$ there equals
its initial constant. The proof below uses no mass bound on either given graph.

## Inputs

The locators count lines in the archived TeX sources. Hashes use the first
twelve uppercase hex digits of SHA256 of the raw bytes.

| Input | Locator | SHA256 |
|---|---|---|
| [Theorem and conventions](../review/2026-12-27-publication-14-final/sections/theorem.tex) | §1 lines 10–45, 78–83, 94–99 | 7BA10FD03844 |
| [Physical chart](../review/2026-12-27-publication-14-final/sections/geometry.tex) | §2 lines 21–48, 103–115 | 13622645D624 |
| [Time traces](../review/2026-12-27-publication-14-final/sections/traces.tex) | §2 Lemma 3 lines 7–19, 34–56 | 651A0D6CA847 |
| [Smooth data](../review/2026-12-27-publication-14-final/sections/smooth.tex) | §13 lines 10–17, 272–292 | 98B7E6FD008C |
| [Zero difference](../review/2026-12-27-publication-14-final/sections/completion.tex) | §15 lines 42–93 only | 61C5D5860187 |
| [Smoothing and short flow](../review/2026-12-27-publication-14-final/sections/short.tex) | §16 lines 15–45, 114–187, 327–345 | E49073CD95F2 |

### First test and the smooth cone input

In the original coordinates the divergence density is
$Q(P)^{-1/2}m^{\alpha\beta}P_\beta$ and $\mathbf g=m+P\otimes P$.
The smooth difference energy in §15 has bulk cost bounded by the
integral of $(|\partial_XP^0|+|\partial_XP^1|)|G|^2$ in $d\tau\,dz$,
$G=d_X(\phi^1-\phi^0)$. Mixed Hölder with
$\partial_X P^i\in L^\infty_\tau L^3_z$ locally, from Lemma 3, the solved
system and spatial Sobolev embedding, costs $\|G\|_{L^2_\tau L^3_z}^2$.
Energy alone gives $L^\infty_\tau L^2_z$. At a single slice take
velocity rows $\lambda^{-1/6}f(\lambda z)$ and
$\lambda^{-1/6}g_*(\lambda z)$ for a slope perturbation and a difference
with zero spatial rows. Choose smooth profiles of compact support with
$\int|\partial_z f||g_*|^2>0$. Both $H^{5/3}$ norms are bounded,
while the absolute spatial cost divided by $\|G\|_2^2$ grows as
$\lambda^{5/6}$. This tests a proposed absolute energy bound only.

Use §15 just for **exact agreement of smooth solutions**. On the side of a
ball shrinking in direction $\delta=\pm1$, write $s_z=|z-z_c|$,
$\alpha=d\tau+\delta\,ds_z$, $K=-\mathbf g^{-1}\alpha=A T+D N$,
$D=|\nabla s_z|_g$, $N=-\delta\nabla s_z/D$, $A=\alpha(T)\ge D$.
The outgoing density for the difference stress $S$ on the first graph is
$\sqrt Q\,S(T,K)\,dS_z$ per unit elapsed time, $dS_z$ Euclidean area.
It is nonnegative. On a characteristic part $A=D$ it is
$$
 \tfrac n2\big(|(T+N)(\phi^1-\phi^0)|^2+
     \textstyle\sum_{A'=1}^2 |E_{A'}(\phi^1-\phi^0)|^2\big)d\mu_\gamma,
$$
since $\sqrt Q\,dS_z=(n/D)d\mu_\gamma$, for an orthonormal section frame.
This is the only characteristic flux used here. There is no wave
superposition for the rough slopes. The Hessian-dependent smooth
Gronwall constant is harmless for zero input.

## Local comparison and the extension hypothesis

In the spatial coordinates $y$ of a rescaled physical ball, write $B_b=B(0,b)$
and $1/2\le b\le1$. Here $b$ denotes a radius. With Lebesgue measure use
$$
 N_b(f,\partial_y H)=\inf_{c\in\mathbb R}\|H-c\|_{L^2(B_b)}
 +\sup_{\psi\in C_c^\infty(B_b),\ \|\partial_y\psi\|_2\le1}
      \left|\int_{B_b} f\psi\,dy\right|.
$$
This is a norm on compatible slopes. The minimizing constant is the mean.
Restriction decreases both terms, and $N_b(V)\lesssim\|V\|_{L^2(B_b)}$
by the two Poincaré inequalities. It is continuous in $b$ for fixed smooth
data. Indeed scaling to $B_1$ puts factors $b^{3/2}$ and $b^{5/2}$ in
front of the corresponding terms for $H(b\,\cdot)$ and $f(b\,\cdot)$.
For a global compatible slope $V\in\dot H^{-1}$ its spatial rows give
an $L^2$ primitive by Fourier inversion, with norm equal to their
$\dot H^{-1}$ norm. It differs from any local primitive by a constant.
Extending tests by zero therefore gives $N_b(V)\lesssim\|V\|_{\dot H^{-1}}$.

**(E)** Assume a linear extension $\mathsf E_b$ on smooth compatible data
on a neighborhood of $\overline B_b$ depending only on their restriction,
returning compatible global slopes equal to those data on $B_b$, with
$$
 \|\mathsf E_b V\|_{\dot H^{-1}}\le C N_b(V),\qquad
 \|\mathsf E_b V\|_{H^m}\le C\|V\|_{H^m(B_b)},\qquad m=0,2 .
$$
Constants are uniform in $b$. For fixed data and radius assume smooth
compatible $H^\infty$ approximations agreeing exactly on $B_b$, converging in $H^2$
and $\dot H^{-1}$. A common bounded support and $H^2$ convergence suffice
by duality with $\dot H^1\subset L^6$. No rate or smooth dependence on $b$
is needed.

Fix the gaps of §16, so $16/9<\theta<11/6$,
$2/3<\sigma_0<\sigma_1<3\theta/8$ and $1<\sigma_2<3\sigma_0/2$.
Use $j\ge2$, $\eta=2^{-j}$, $h_j=(1+j)^{-1}$ and the norm
$$
 d_l^*(V)=2^{5l/3}\|P_lV\|_2,\qquad
 R_j(V)=\|V\|_{H^{5/3}}+\sup_{l\ge0}\omega_{jl}d_l^*(V),\qquad
 \omega_{jl}=\max(1,\sqrt{1+l}\,2^{-(l-\sigma_0 j)_+/32},
                         2^{(l-j)_+/32}).
$$
Set $T_bV=\mathsf E_b(V|_{B_b})$. For input $k$, output $l$, (E)
and the annular bound when $l>k$ give
$$
 2^{\nu l}\|P_l T_b P_kV\|_2
 \lesssim 2^{-(2-\nu)(l-k)_+-\nu(k-l)_+}\,2^{\nu k}\|P_k V\|_2 .
 \tag{1}
$$
All projections are in the rescaled physical space and preserve compatibility.
The $L^2$ estimate includes returns to $l=0$. Sum by $\ell^2$ convolution
for $\nu=5/3,5/3+1/32$. At $5/3$ also use $\ell^\infty$ convolution
after multiplying the kernel by
$\omega_{jl}/\omega_{jk}\le\sqrt{1+|l-k|}\,2^{|l-k|/32}$.
The kernel remains summable. Finite sums pass by the $L^2$ bound in (E).
Thus $R_j(T_bV)\le C_E R_j(V)$ uniformly. Also $R_j(U)\lesssim\|U\|_{H^2}$
uniformly, so smooth collar errors can be made arbitrarily small.

Write $\Phi_\sigma(V)$ for the evolved **perturbation slope** at physical
time displacement $\sigma$ from smooth compatible data $V\in H^\infty$ about a fixed
plane $p$ with $|p|\le A_1$, $Q_p\ge q_1>0$. Use $c_{\rm ph},C_{\rm ph}$
of §16, with the physical time row unchanged in either direction.
There is $\lambda_*>0$ independent of $j$ such that for $R_j(V^i)\le\lambda_*$
and $|\sigma|\le h_j$, $b-|\sigma|\ge1/2$,
$$
 N_{b-|\sigma|}\big(\Phi_\sigma(V^1)-\Phi_\sigma(V^0)\big)
       \le C_*N_b(V^1-V^0).
 \tag{2}
$$
Indeed take $(1+2C_E)\lambda_*\le c_{\rm ph}/2$. Replace $V^1$ by
$V^0$ plus a smooth approximation of $T_b(V^1-V^0)$ from (E).
The new trace lies inside $c_{\rm ph}$ for sufficiently small collar
error. Its solution agrees with that of $V^1$ in slope on the final ball
by smooth cone agreement, regardless of the initial height constant.
Apply the global §16 negative comparison to the new pair, restrict, and
let the collar error tend to zero on the input. No estimate comparing
rough solutions has entered. In what follows impose the smaller launch
radius $\lambda_*/(2C_{\rm ph})$. Each restart within $h_j$ then lies
inside $\lambda_*$ even before using (2).

## Uniform physical rescaling

Cover $\mathcal C$ by finitely many smaller cylinders whose spatial
enlargements and time enlargements relative to $[0,d]$ lie in working
cylinders. In each use a fixed smooth cutoff identically one on the spatial
enlargement. Lemma 3 and compactness give uniform bounds $M$ on the cutoff
slopes in $H^{r_i}$ at **every** time and on their time derivatives in
$L^2$, joint continuity and common plane bounds $A_1,q_1$. A common
$0<R\le1$ can be chosen so each starting point $(\tau_c,z_c)$ on the cone
has all times $\tau_c+\epsilon R a$ still in the time range,
$0\le a\le1/4$, and all $|z-z_c|\le 3R$ in one such enlargement.
Here and below times are truncated at the terminal face.

For clarity, the spatial Fourier bound used in this rescaling follows
from $d\xi=\rho^2d\rho\,d\omega$ with unitary normalization.
On $\rho\sim\mu$ and a cap of aperture $\alpha\le1$, Fourier inversion
and Cauchy–Schwarz give
$\|\partial_y^m U\|_\infty\lesssim_m\alpha\mu^{m+3/2}\|U\|_2$.
A constant Fourier profile on a smaller such sector gives the power at
the origin for $m=0$, also with the reflected cap for a real profile.
Summing over $O(\alpha^{-2})$ caps of bounded overlap by Cauchy–Schwarz
costs $\alpha^{-1}$ against their square sum. No angular gain is used.
In particular the time change of each central slope is bounded by
$C M|\Delta\tau|^{1-3/(2r_i)}$ for $0<|\Delta\tau|\le1$ in the cylinder.
Split its cutoff difference at $\Lambda=|\Delta\tau|^{-1/r_i}$. The
low ball costs $C\Lambda^{3/2}M|\Delta\tau|$ by $C^1 L^2$, and the
dyadic high sum costs $C M\Lambda^{3/2-r_i}$.

Suppose the slopes agree at $\tau_c$ on $\overline B(z_c,R)$. Fix
$p=P^0(\tau_c,z_c)=P^1(\tau_c,z_c)$ once. Put
$\tau_a=\tau_c+\epsilon R a$ and $P_R^i(a,y)=P^i(\tau_a,z_c+Ry)$.
The rescaled height is $R^{-1}\phi^i(\tau_c+R\sigma,z_c+Ry)$ at
$\sigma=\epsilon a$, so its physical slope is $P_R^i$ and
$\partial_a P_R^i=\epsilon\mathcal F(P_R^i)$ locally, with
$\mathcal F$ of §16 in $y$. Keep the fixed plane when the center changes
in time. For a smooth cutoff $\zeta=1$ on $B_2$ supported in $B_3$ put
$$
 \begin{aligned}
 H^i_a(y)&=R^{-1}\big(\phi^i(\tau_a,z_c+Ry)-\phi^i(\tau_a,z_c)\big)-p'\cdot y,\\
 U^i_a&=\big(\zeta((P_R^i)_{\rm t}-p_0),\ \partial_y(\zeta H^i_a)\big).
 \end{aligned}
$$
These are compatible traces, with $p+U^i_a=P_R^i(a)$ on $B_2$, and
$$
 \|U^i_a\|_{H^{r_i}}
 \lesssim M\big(R^{r_i-3/2}+R^{1-3/(2r_i)}\big).
 \tag{3}
$$
To see this, the dilated cutoff slope $W$ has
$\|W\|_{\dot H^{r_i}}\le M R^{r_i-3/2}$. Its frequencies above one
lie in $H^{r_i}\subset L^\infty$ at this cost. For frequencies below one
bound derivatives of orders one and two in $L^\infty$ by the same cost,
summing powers $\mu^{m+3/2-r_i}$ toward zero. Subtract the central value
on $B_3$ before cutting off the low part. Multiplication by a fixed smooth
cutoff is bounded in $H^{r_i}$ by weighted Fourier convolution. Add the
time change at the center estimated above. This bounds $\zeta(P_R^i-p)$,
and gives the same local $L^\infty$ and $H^1$ costs on $B_3$ for $P_R^i-p$.
Since $H^i_a(0)=0$, integration along segments bounds $H^i_a$ there,
and its gradient gives the remaining derivatives through order two.
Thus $(\partial_y\zeta)H^i_a$ obeys the stated bound even in $H^2$.
Decrease $R$ until both right sides of (3) are below a prescribed $e>0$.

## Smoothing and the recovered frequencies

Use the compactly supported convolution $S$ of §16 in $y$ at scale $\eta$.
Write $Z^i(a)=SU^i_a$ and $Y^i(a)=SP_R^i(a)=p+Z^i(a)$ on $B_{3/2}$.
The latter path is $C^1$ in $a$ with values smooth in space there by
Lemma 3, including one-sided derivatives. For each fixed $a$ the defect
$$
 F^i_a=S\mathcal F(p+U^i_a)-\mathcal F(p+Z^i(a)),\qquad
 \|F^i_a\|_{\dot H^{-1}}\lesssim (|p|+e)e^2\eta^{11/6}
 \tag{4}
$$
is global and has only a time row. On $B_{3/2}$,
$\partial_a Y^i(a)=\epsilon(\mathcal F(Y^i(a))+F^i_a)$.
This uses the extension on just one slice. No derivative of its height
constant, cutoff or exterior velocity is used.

For $0\le a\le1/4$ in the available range set
$$
 b(a)=1-\eta-a,\qquad D(a)=N_{b(a)}(Y^1(a)-Y^0(a)).
$$
Then $1/2\le b(a)\le1$, $D$ is continuous by the fixed-radius $L^2$
bound and radius continuity, and $D(0)=0$ by support of the convolution.
At every $a$ with $D(a)\le 2^{-\theta j}$ construct smooth global
perturbations $W^i(a)$ satisfying
$$
 p+W^i(a)=Y^i(a)\quad\text{on }B_{b(a)},\qquad
 R_j(W^i(a))\le\lambda_*/(2C_{\rm ph}).
 \tag{5}
$$
Take $W^0=Z^0$. Smoothing gives
$\|Z^i\|_{H^{5/3}}+2^{-j/32}\|Z^i\|_{H^{5/3+1/32}}\lesssim e$.
For $Z^0$ the middle weight is bounded using
$\sup_l\sqrt{1+l}\,2^{-(r-5/3)l}\lesssim (r-5/3)^{-1/2}$ and (3).
The strict gap alone may be smaller than $1/32$, so the last weight
still uses smoothing.

Take $W^1=Z^0+V$ where $V$ is a smooth approximation from (E) of
$T_{b(a)}(Z^1-Z^0)$ with error at most $2^{-\theta j}$ in both stated
convergence norms. By (1) the unweighted and last-weight bounds on $V$
cost $C(e+2^{-\theta j})$. For the middle weight above $\sigma_1j$ its
exponential gives a bounded factor. Below or at $\sigma_1j$ use (E),
giving $\|V\|_{\dot H^{-1}}\lesssim 2^{-\theta j}$ and
$$
 \sup_{0\le l\le\sigma_1j}\sqrt{1+l}\,d_l^*(V)
 \lesssim \sqrt{1+j}\,2^{(8\sigma_1/3-\theta)j}=o(1).
 \tag{6}
$$
Here $\|P_l V\|_2\lesssim 2^l\|V\|_{\dot H^{-1}}$ includes the low ball.
Choose $e$ small depending on the plane bounds, $r-5/3$, the §16 gaps, profiles and
extension constants, then $R$ as in (3), then $j$ sufficiently large.
This proves (5) uniformly. In particular (6) uses the extension of the
**difference**. Applying it directly to $Z^1-Z^0$ would be unjustified,
since the exterior may contain an arbitrary difference even when $D=0$.

## A fixed target and increments of either sign

Suppose $D\le2^{-\theta j}$ on $[s,t]$ with $t-s\le h_j$. Choose traces
(5) at each $a\in[s,t]$ and fix them. For $a,v\in[s,t]$ set
$$
 G_i(a,v)=p+\Phi_{\epsilon(v-a)}(W^i(a)).
$$
Fix $a$ and take $h$ of either sign with $a+h\in[s,t]$. Then
$$
 N_{b(a+h)}(Y^i(a+h)-G_i(a,a+h))
 \le C|h|\eta^{11/6}+o_{a,j,i}(|h|).
 \tag{7}
$$
Indeed Taylor expansion in $L^2(B_{3/2})$ gives the difference as
$$
 Y^i(a)-G_i(a,a)
 +\epsilon h\big(\mathcal F(Y^i(a))-\mathcal F(G_i(a,a))\big)
 +\epsilon h F^i_a+o_{a,j,i}(|h|).
$$
The first two terms vanish on $B_{b(a)}$. For $h<0$ the required ball
has radius $b(a)+|h|$. Its added shell has volume $O(|h|)$. The initial
mismatch there is $O_{a,j,i}(|h|)$ by smooth matching at the sphere,
and the difference of the two $\mathcal F$ values is bounded at this
fixed launch. Their contributions are $O_{a,j,i}(|h|^{3/2})$ in $L^2$.
Use (4) and restriction for the defect, then the $L^2$ bound on the
compatible remainder. For $h>0$ no shell is needed. The large constants
in the remainder disappear with $h\to0$ at fixed $a,j,i$.

At $a+h$ restart the solution launched from $a$ and compare with the
one launched from $a+h$. Both are inside $\lambda_*$ by (5) and §16.
Smooth uniqueness identifies the restart up to $t$ even if the first
leg went backward. Since $b(a+h)-(t-a-h)=b(t)$, (2) and (7) yield
$$
 N_{b(t)}(G_i(a+h,t)-G_i(a,t))
 \le C_* C |h|\eta^{11/6}+o_{a,j,i}(|h|).
 \tag{8}
$$
For a backward leg, shrinking the original ball by $|h|$ before this
restart would miss the target radius by $2|h|$. The shell in (7) avoids
that loss without differentiating a family of extensions.

Now $f(a)=N_{b(t)}(G_1(a,t)-G_0(a,t))$ is continuous including both
endpoints by (8), and its upper right derivative is bounded by
$2C_* C\eta^{11/6}$ for $a<t$. Subtract any strictly larger multiple
of $a$. The resulting continuous function can attain its minimum only
at $t$, by testing small right increments. Send the excess to zero.
Since $f(t)=D(t)$ and $f(s)\le C_*D(s)$ by (2), we have
$$
 D(t)\le C_4 D(s)+ C_4(t-s)2^{-11j/6},\qquad C_4\ge1 .
 \tag{9}
$$
There is one multiplicative cost per interval of length at most $h_j$.
Iteration of the direct comparison on a mesh tending to zero would
place that cost at every mesh point.

## First exit, exhaustion and the height

Choose $0<a_*\le1/4$ with $a_*\log_2 C_4<11/6-\theta$. Work through
$a_*$ or the terminal face, whichever comes first. Up to and including
the first hitting time of $2^{-\theta j}$, subdivide $[0,a]$ into
$m=\lceil(1+j)a\rceil$ steps for $a>0$. By (9) and $D(0)=0$,
$$
 D(a)\le a C_4^m 2^{-11j/6}
 \le a_* C_4^{1+a_*}2^{-(11/6-a_*\log_2 C_4)j}
 <\tfrac12\,2^{-\theta j}
$$
for all sufficiently large $j$, uniformly in the starting point and
sign. Continuity rules out that hitting time. Fix $a$ in this range
and any $1/2\le b'<1-a$. For large $j$ restrict to $B_{b'}$, then let
$j\to\infty$ using local $L^2$ convergence of the mollifications.
Definiteness of $N_{b'}$ gives equality. Exhaust the open ball and
use continuity for the closed ball of radius $1-a$.

Decrease $R$ from the start so that $R<L-d$. If equality holds on
the slice of elapsed physical time $t_0$, use all centers in
$\overline B(z_*,L-t_0-R)$. Their closed initial balls of radius $R$
fit the known slice. At elapsed increment $0\le v\le\min(Ra_*,d-t_0)$,
the union of their closed balls of radius $R-v$ is exactly
$\overline B(z_*,L-t_0-v)$ by addition of radii. Finitely many such
time steps cover $\mathcal C$. The argument uses the same constants
for $\epsilon=1,-1$. The common spatial slope on the connected base
fixes the initial height difference up to one constant. Every vertical
segment from a point of the cone back to the base lies in the cone.
Integrating the common physical velocity along it preserves that constant.

**Scope of the check.** The first input still requiring a separate proof
here is $\|\mathsf E_b V\|_{\dot H^{-1}}\lesssim N_b(V)$ jointly with
the two positive-order bounds and exact interior agreement in (E).
Given (E), no further conditional estimate is used beyond the archived
statements. The strict reference supplies the middle weight in (5).
Without its gap, $\sup_l\sqrt{1+l}\,d_l^*(Z^0)\lesssim e$ does not follow
uniformly from $H^{5/3}$ alone, as a single block with $l\ll j$ shows.
This derivation does not establish endpoint uniqueness for two unrestricted
references. Independent review of the integrated text is separate.
