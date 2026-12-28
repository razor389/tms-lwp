# L37-02 · One center and the exact physical radius

26 December 2026 · [Question](L37.md) · Independent derivation for review

## 1. Claim and quantifiers

Take the maximal solution of L35 Lemma 1 with either finite
end $\tau_*$. I obtain (L37.1), including a stronger assertion
with the open physical ball of radius $d=|\tau_*-\tau|$.
The proof uses L31 at the lower order, L33 for equality
and L35 for continuation. The one-scale conclusion of L36
alone would leave a moving center.

Use $X=(\tau,z)$, $P=d_X\phi=(v,w)$, $m=\operatorname{diag}(-1,1,1,1)$,
$Q(P)=1+m^{-1}(P,P)$ and
$$
 \partial_\alpha\mathcal P^\alpha(P)=0,\qquad
 \mathcal P(P)=Q(P)^{-1/2}m^{-1}P,\qquad \mathbf g=m+P\otimes P .
$$
All norms use positive component lengths and Lebesgue measures.
For finite $s=a+1$, $a\ge5/3$, set
$$
 \begin{gathered}
 r=\min(a,7/4),\qquad \rho=r-3/2,\qquad \Delta=r-5/3,\qquad
 \epsilon=\begin{cases}\sqrt\Delta&\Delta>0,\\1&\Delta=0,\end{cases}\\
 w_j=\sqrt{1+j},\qquad
 Z(V)=\|(w_j2^{5j/3}\|P_j V\|_2)_{j\ge0}\|_{\ell^6},\qquad
 A_r(V)=\|V\|_{H^r}+\mathbf1_{\{\Delta=0\}}Z(V).
 \end{gathered}
$$
Use the full data topology of L35 eq:fl-data, including
$Z$ of the slope at equality. For a trace $G=P(\tau)$, $h>0$,
$x\in\mathbb R^3$ and $b=1,8$ put
$$
 D_h^b(G;x)=\inf_{p,V} A_r(V),\qquad
 p\in\mathbb R^4,\quad V\in H^r(\mathbb R^3;\mathbb R^4),
 \quad V(y)=G(x+hy)-p\quad (y\in B_b(0)).
$$
The weight acts in $y$ with **zero shift**. No condition on
the curl outside $B_b$ enters this infimum.

Fix the positive function $c(A,q_0)$ in §5, depending also
on the profiles. For each end there exists at least one
fixed $x_*$ such that for **all** $A\ge0$ finite, $q_0>0$,
all trace times $0<d<1/8$, all $h\ge d$ and all $x$ we have
$$
 |x-x_*|\le h-d,\quad |G(x)|\le A,\quad Q(G(x))\ge q_0
 \quad\Longrightarrow\quad
 D_h^1(G;x)\ \ge\ c(A,q_0)\epsilon .                              \tag{1}
$$
In particular use $h=d$, $x=x_*$. Also $D_R^8\ge D_R^1$,
so $x=x_*$ and $2d<R\le4d$ give (L37.1).
Sections 2 and 5 give a separate proof of the local step
for (L37.1) without reflection.

## 2. Multiplication and the centered cutoff

Use the unitary spatial Fourier transform, $\mu_j=2^j$,
$\mathsf S_j=\chi(-\mathrm i\partial_z/\mu_j)$,
$P_j=\mathsf S_j-\mathsf S_{j-1}$, $\mathsf S_{-1}=0$ with
the real even smooth profile of L35. The same convention
applies in $y$. For $0<l<m_0$ and $m_0$ an even integer, a
spatial multiplier $\zeta$ satisfies
$$
 \begin{aligned}
 &\mu_k^l\Big(\|P_k(\zeta f)\|_2+
       \sum_i\|[P_k,\zeta]\partial_i f\|_2\Big)\\
 &\quad\lesssim_{m_0} \|\zeta\|_{W^{m_0,\infty}}
 \sum_{j\ge0}2^{-(m_0-l)(k-j)_+-l(j-k)_+}\mu_j^l\|P_j f\|_2 .
 \end{aligned}                                                     \tag{2}
$$
For $f_j=P_j f$ bound the product in $L^2$ and after $m_0$
derivatives, inverting on the output annulus for $k>j$.
For the differentiated commutator the integral is
$$
 \int K_k(z-z')(\zeta(z')-\zeta(z))\partial_i f_j(z')\,dz',
$$
where $K_k$ is the kernel of $P_k$. Integrate by parts in
$z'$. Both $\|K_k\|_1$ and $\||z|\partial K_k\|_1$ are
bounded, also for $k=0$. This suffices for $k\le j+3$,
including arbitrarily low output. For $k>j+3$,
$P_k\partial_i f_j=0$ and only $(1-\mathsf S_{k-4})\zeta$
in the product contributes. Its supremum costs
$C_{m_0}2^{-m_0 k}\|\zeta\|_{W^{m_0,\infty}}$ by Taylor subtraction
in the convolution, since $\chi=1$ near zero. The derivative
cost $2^j$ leaves at most $C_{m_0}2^{-m_0(k-j)}$.
Sum (2) by Young on $\ell^2$, and on $\ell^6$ at $l=5/3$
after multiplying the kernel by $\sqrt{1+|k-j|}$ to pay
$w_k/w_j$. The constants are uniform for $l=r$ with $m_0=4$.
This works also with a time supremum on each input and output
block, as the cutoffs are fixed in time. Finite overlap and
the resolution of the identity give the usual equivalence of
the square sum with the Sobolev norm.

Every fixed dilation acts boundedly on $A_r$. In particular
for $h=2^{-m}$, $m\ge0$, the output ball of $G(x+h\,\cdot)$
comes from $\mathsf S_m G$ and output $j\ge1$ from $P_{m+j}G$,
with factor $h^{-3/2}$ in $L^2$. For inverse dilation the
finitely many physical outputs up to $m$ cost $L^2$ with
fixed weights, and the higher outputs have input $j-m$.
For ratios in $[1/2,2]$ use bounded overlap including the ball.
This proves finiteness for arbitrary $h$, also of $D_h^b$.
For strong continuity as $h\to h_0>0$, first truncate the
input $G(x+h_0\,\cdot)$ to finitely many blocks. The discarded
tail tends to zero in $A_r$ by finite overlap and the finite
sequence exponents. On bounded frequencies use strong $L^2$
continuity of dilations, obtained by approximation by continuous
compactly supported functions, and the bounded output support.
For the quotient, keep any competitor and add the difference
of the dilated traces to its ambient row, in each direction.
Thus
$$
 |D_h^b(G;x)-D_{h_0}^b(G;x)|
 \le A_r(G(x+h\,\cdot)-G(x+h_0\,\cdot))\longrightarrow0 .         \tag{3}
$$

Write $p_*=G(x)$, $\phi_0=\phi(\tau)$ and
$$
 H(y)=h^{-1}(\phi_0(x+hy)-\phi_0(x))-p_{*,\mathrm{sp}}\cdot y .
$$
For every ambient competitor, on $B_b$ we have
$W=G(x+h\,\cdot)-p_*=V-V(0)$, $\partial_y H=W_{\rm sp}$
and $H(0)=0$. Indeed $H^r$ embeds in $C_0$ uniformly by
Fourier Cauchy–Schwarz at $r=5/3$. Hence
$$
 |V(0)|+\|H\|_{H^2(B_b)}\lesssim A_r(V).                         \tag{4}
$$
Use the supremum of $W$ along radii for $H$ and the $L^2$
derivative of $V$ for its Hessian. For $b=8$, $\eta=1$ on
$B_4$ smooth and supported in $B_8$, L36-03 (1) at $x$ is
$$
 E=(\eta W_{\rm t},\partial_y(\eta H))
    =\eta(V-V(0))+(0,H\partial_y\eta),\qquad
 A_r(E)\le C D_h^8(G;x).                                         \tag{5}
$$
Apply (2) to the first term, (4) to the second and take
the infimum. A compactly supported $H^2$ term pays also
$Z$ by $\sup_j w_j2^{-j/3}<\infty$ and $\ell^2\subset\ell^6$.
The constants in (4)–(5) are uniform down to $r=5/3$.
The same proof for differences of actual data uses the
corresponding difference of the sampled slopes.

## 3. Compatible extension from the entire unit ball

For $b=1$ use the collar $0<t<1/8$ outside the sphere.
Write $y=(1+t)\omega$, $\Phi_i(y)=(1-it)\omega$ for
$i=1,2,3$ and $c_i=(6,-8,3)_i$. Let $\psi(t)$ be smooth,
one near zero and zero near $1/8$. We have
$$
 \sum_i c_i(-i)^k=1\quad(k=0,1,2),\qquad
 \sum_i c_i\Phi_i(y)=y .
$$
On an arbitrary ambient row $f$ define $\mathscr E f=f$
inside the ball, zero outside the ball and collar, and in
the collar put
$$
 \mathscr E f=\psi\sum_i c_i
    \big(f_{\rm t}\circ\Phi_i,\ D\Phi_i^T(f_{\rm sp}\circ\Phi_i)\big).
$$
Each map has bounded derivatives and inverse Jacobian on
its collar. The operator is bounded on $L^2$ and on $H^2$.
For the latter first use smooth inputs. Values match by
the first two moments. At $t=0$,
$D\Phi_i=I-\omega\otimes\omega-i\omega\otimes\omega$.
The derivative of the spatial row has a term with
$\sum_i c_i D^2\Phi_i=0$ and a term whose matrix on any
input derivative $M$ is
$\sum_i c_i D\Phi_i^T M D\Phi_i=M$ by the three moments.
The temporal component uses just $\sum_i c_i D\Phi_i=I$.
Thus first derivatives match, so the second weak derivatives
are the piecewise derivatives. Approximation proves the bound.
Consequently
$$
 \|P_k\mathscr E P_j f\|_2\lesssim 2^{-2(k-j)_+}\|P_j f\|_2 .
$$
Sum as in (2) with $m_0=2$, since $2-r\ge1/4$. This gives a
uniform map on $A_r$, including the unshifted weight.

Apply this operator to $f=V-V(0)\zeta$, with a fixed compact
smooth $\zeta=1$ near the closed unit ball. Its restriction
is $W$. Extend the height by $H$ inside and
$\psi\sum_i c_i H\circ\Phi_i$ in the collar, zero beyond it.
Call this extension $f_0$. It is continuous across the seam.
With $f_1=(\mathscr E f)_{\rm t}$ the resulting compatible
row is
$$
 E=(f_1,\partial_y f_0)=\mathscr E f+
 \Big(0,(\partial_y\psi)\sum_i c_i H\circ\Phi_i\Big),\qquad
 A_r(E)\le C D_h^1(G;x).                                         \tag{6}
$$
The second term is supported strictly inside the collar
and bounded in $H^2$ by (4). Both $E$ and $f_0$ depend only
on the actual centered data, so taking the infimum needs
no minimizer. The height is compactly supported in $H^{r+1}$
by its gradient and $L^2$ norm. This argument uses only the
lower order. It imposes no global compatibility on $V$.

## 4. Ordinary intrinsic norm and a test

For $\Delta>0$ write $\theta=r-1$ and use
$$
 [f]^2_{\theta,U}=\int_U\int_U
    \frac{|f(z)-f(z')|^2}{|z-z'|^{3+2\theta}}\,dz\,dz'.
$$
For $b=1,8$ and $B=B_{bh}(x)$,
$$
 D_h^b(G;x)\simeq
 h^{-1/2}\|\partial_z G\|_{L^2(B)}
       +h^\rho[\partial_z G]_{\theta,B}.                          \tag{7}
$$
Indeed scaling gives these factors for the derivative and
its seminorm on $B_b$. On $\mathbb R^3$ Plancherel and
rotation give
$[f]^2_{\theta,\mathbb R^3}=C_\theta\||D|^\theta f\|_2^2$.
The integral for $C_\theta$
has numerator $|e^{\mathrm i z_1}-1|^2$ and denominator
$|z|^{3+2\theta}$. It is bounded above by splitting at one
and below on a ball near $(1,0,0)$ uniformly for
$2/3\le\theta\le3/4$. Restrict any competitor for one direction.

For the converse subtract the mean of $G(x+h\,\cdot)$
on $B_b$, obtaining $f$. Convexity and integration on
segments give
$\|f(\cdot+y)-f\|_{L^2(B_b\cap(B_b-y))}\le |y|\|\partial f\|_{L^2(B_b)}$.
Integrating its square for $|y|\le2b$ against the constant
and the fractional kernels controls $\|f\|_2$ by the
mean-zero identity and $[f]_{\theta,B_b}$ by the same
gradient bound. Extend componentwise by
$\psi(t)\sum_i c_i f(\Phi_i)$ as in §3 with radii scaled
by $b$. In the collar the fractional norm of the derivative
is bounded by the interior $H^1$ norm and
$[\partial f]_{\theta,B_b}$. Indeed the changes of variables
are bi-Lipschitz and each smooth coefficient difference
costs $C|y-y'|$, square-integrable against the fractional
kernel on bounded sets. For an interior point $y$ and
an exterior collar point $y'$ near the seam,
$\sum_i c_i D\Phi_i(y')=I$ expresses the gradient difference
as a bounded sum of differences between $y$ and $\Phi_i(y')$.
Here $|y-\Phi_i(y')|\le5|y-y'|$. Change variables to
$\Phi_i(y')$ to bound all these cross integrals by the
interior seminorm squared. The remaining cross terms have
positive separation from the seam or from the support and
cost $H^1$ by integrability at infinity. Values match at
the seam. These computations for smooth data pass by
approximation of the actual global trace in $H^r$ and
the whole-space identity. They prove (7).

For a test at any timelike plane $p$ use a smooth
$0\le\xi\le1$ equal to one on $B_1$ and supported in $B_2$.
Take $z'=z-x$ and data
$$
 \phi_0=\xi(z'/(32h))
       \big(p_{\rm sp}\cdot z'+\alpha(z'_1)^2/(2h)\big),\qquad
 \phi_1=p_{\rm t}\xi(z'/(8h)).
$$
For sufficiently small $|\alpha|$ the timelike margin is
positive on the velocity support by closeness of the spatial
slope to $p_{\rm sp}$ and $|\phi_1|\le|p_{\rm t}|$.
Off that support $Q\ge1$. On $B_{8h}(x)$ the slope derivative
is constant. The second term of (7) vanishes and the first
is comparable to $|\alpha|$. The spatial row in (5) is
$\alpha(\eta y_1 e_1+y_1^2\partial\eta/2)$. At $\alpha=0$
the local solution agrees with the exact affine plane on
each common compact cone by L33, even at nonzero shift.

## 5. Launch at a single trace

Fix $\iota=+1$ at a right end and $\iota=-1$ at a left end.
Then $\tau_*=\tau+\iota d$. Always use the increasing-time
velocity $v$, also when comparing to the past. Take just
$|p_*|\le A$, $Q(p_*)\ge q_0$ at $x$, and use the plane
family $|p|\le A+1$, $Q_p\ge\min(1,q_0)/2$. Write $c_{31}$
for the L31 eq:lim-small constant on this family, $C_E\ge1$
for a common bound in (5)–(6), and $C_{\rm ch}\ge1$ for
the following chart cost. Fix
$c(A,q_0)=c_{31}/(4C_E C_{\rm ch})$.

Suppose $D_h^1(G;x)<c(A,q_0)\epsilon$. By (3) choose
$H_0>h$ with $D_{H_0}^1(G;x)<2c(A,q_0)\epsilon$.
Apply (6) at $H_0$. For the direct test of (L37.1) instead
take $H_0=R$ and $(f_0,f_1)=(\eta H,\eta W_{\rm t})$ from (5)
if $D_R^8<c(A,q_0)\epsilon$. This launch also works whenever
the actual row in (5) satisfies $A_r(E)\le2C_E c(A,q_0)\epsilon$.
In each case $H_0>d$. Use $p=p_*$ and
$$
 \begin{gathered}
 \sigma=(\tau'-\tau)/H_0,\quad y=(z-x)/H_0,\quad
 D_p=(I+p_{\rm sp}p_{\rm sp}^T)^{1/2},\quad
 n_p=\sqrt{Q_p}/\det D_p,\quad \beta_p=p_{\rm t}D_p^{-2}p_{\rm sp},\\
 (t,\widetilde x)=C_p(\sigma,y)=(n_p\sigma,D_p(y+\beta_p\sigma)),\\
 F_0=f_0\circ D_p^{-1},\qquad
 F_1=n_p^{-1}(f_1-\beta_p\cdot\partial_y f_0)\circ D_p^{-1},
 \qquad (F_1,\partial_{\widetilde x}F_0)=C_p^{-T}E\circ D_p^{-1}.
 \end{gathered}
$$
The chart cost in $A_r$ is uniform by bounded overlap
including the ball, since $\xi_y=D_p^T\xi_{\widetilde x}$
and $C_p^{\pm1}$ are bounded on this family. Here
$d\widetilde x=\det D_p\,dy$, $dt=n_p\,d\sigma$ and
$0<c_1\le n_p\le1$. L31 Lemma 1 at order $r$ gives $q=dF$
for $|t|\le1$ with the lower block bounds and margin.
Return to the physical graph by
$$
 \phi^{x}(\tau',z)=\phi_0(x)+H_0(p\cdot(\sigma,y)+F(C_p(\sigma,y))),
 \qquad P^{x}=p+C_p^T q\circ C_p .
$$
This covers $|\tau'-\tau|\le H_0$. For the chart flux
$C_p\mathcal P(p+C_p^T q)$ the physical weak integral
becomes the chart integral times $H_0^3/\det C_p$.
The physical volume is $\sqrt Q\,d\tau'\,dz$, the chart
volume before dilation is $\sqrt{Q/Q_p}\,dt\,d\widetilde x$.
The equation is unchanged and $Q(P^x)\ge3Q_p/4$.

In physical coordinates $T=-n\mathbf g^{-1}d\tau'$,
$n^2=Q/(1+|w|^2)$ and $\partial_{\tau'}=nT+vw/(1+|w|^2)$.
For $\mathcal H=\mathbf g^{-1}$ the mixed curls and the time
row of L33 Lemma 1 are
$$
 \partial_{\tau'}w_i=\partial_i v,\qquad
 \partial_{\tau'}v=
 -\frac{2\mathcal H^{0i}\partial_i v+\mathcal H^{ij}\partial_i w_j}
        {\mathcal H^{00}} .
$$
On smooth graphs $\Theta=Q^{-1/2}\partial_XP$ and
$\mathbf\Gamma^\alpha_{\mu\nu}=(\mathcal H P)^\alpha\partial_\mu P_\nu$.
The full frame derivative contains
$\partial_\mu e_a^\alpha+\mathbf\Gamma^\alpha_{\mu\nu}e_a^\nu$.
The symmetric deformation tensor of a multiplier would leave
its antisymmetric derivatives undetermined. Here the entire
localization is on traces and on previously identified
solutions. No bound on a full connection is inferred from a
multiplier, and no spatially cut solution is evolved as an
exact graph. For fixed spatial cutoffs the time commutator
with $\partial_{\tau'}$ vanishes.

On the initial open ball of radius $H_0$ the full data
agree, including the height. For (5) the radius is $4H_0$.
On each compact time truncation $0\le t'\le e<d$ apply
L33 Lemma 7 on the cone from that ball in direction $\iota$.
Indeed the launched graph supplies the reference on every
compact cylinder. Its slopes are locally bounded in $H^r$.
At equality finite local $Z$ follows from L31 eq:lim-regularity,
fixed dilation, the chart and (2), with the affine term cut
off. This bounds the weighted block supremum. At strict order
use $\sup_j w_j2^{-\Delta j}<\infty$, only for finiteness.
The old graph has a positive margin and locally essentially
bounded $H^{5/3}$ slopes on each truncation up to the faces.
L33 requires no weight on this competitor. Its bounds need
not stay uniform as $e\uparrow d$. Both graphs exist in the
required cone neighborhoods. The constant height difference
is zero by its initial trace.

In particular throughout $0\le t'<d$ the original solution
at $\tau+\iota t'$ agrees on **one fixed open ball**
$B_{H_0-d}(x)$ containing $\overline B_{h-d}(x)$, understood
as including $x$ when $h=d$. For (5) use $B_{3R}(x)$.
At the exact radius $H_0=d$ the direct shrinking cone
would give no fixed positive radius. Equation (3) resolves
this issue without a uniform modulus of enlargement.

## 6. Exterior data on one earlier slice

First take a common positive physical half length $T_0$ of
L35 Lemma 1 for $M=1$, margin $1/2$, at the given $r$ and
profiles. Then fix an interior time
$\tau_{\rm e}=\tau_*-\iota d_{\rm e}$ with
$0<d_{\rm e}<\min(T_0,1/8)$. Only now take $L\ge1$ and
$\zeta_L=1-\xi(z/L)$ with $\xi$ as in §4.
Write $\phi_{\rm e}=\phi(\tau_{\rm e})$,
$G_{\rm e}=P(\tau_{\rm e})$. Use exterior data
$$
 (\zeta_L\phi_{\rm e},\zeta_L v(\tau_{\rm e})),\qquad
 G_{\rm e}^L=\zeta_L G_{\rm e}+(0,\phi_{\rm e}\partial_z\zeta_L).
$$
They tend to zero in $H^s\times H^a$ and in $Z(G_{\rm e}^L)$
at equality. Indeed (2) is uniform for $L\ge1$. Truncate
the fixed input to finitely many blocks with small remainder
in the relevant trace norm. For this finite input the exterior
product tends to zero in $H^{m_0}$ for even $m_0>s$ by the
product rule and the $L^2$ tails of all derivatives through $m_0$.
The extra differentiated cutoff term costs
$C L^{-1}\|\phi_{\rm e}\|_{H^2}$ in $H^2$, sufficient also
for $Z$. Thus take $L$ large enough for $A_r(G_{\rm e}^L)\le1$
and $Q(G_{\rm e}^L)\ge1/2$ by embedding. This order of
choices permits arbitrary growth of the old norms near the end.

The new L35 solution with slope $P^{\rm e}$ has margin
$3/8$ and bounded $A_r$ on its slab through $\tau_*$.
For each $|z|>2L+d_{\rm e}$ take a base centered at $z$
of radius strictly between $d_{\rm e}$ and $|z|-2L$.
Its data agree throughout the base. L33 on each truncated
compact cone as in §5 gives equality at $z$ for
$0\le t'<d_{\rm e}$ from $\tau_{\rm e}$, in either direction.
This gives the single fixed exterior region
$U_{\rm e}=\{|z|>2L+d_{\rm e}\}$.

## 7. A finite cover and the consequence

Fix $c(A,q_0)$ for **all** pairs before defining the cover.
Include $U_{\rm e}$ and every open ball supplied by a
successful small launch in §5, allowing independent choices
of $\tau,h,x,A,q_0$ for each ball. Suppose these sets cover
space. The compact complement of $U_{\rm e}$ admits a finite
subcover by interior balls $U_i$. Fix smooth compact cutoffs
$\zeta_i$ supported there with sum one near this compact
complement. For instance take finitely many nonnegative bumps
with positive sum on the compact set, normalize on a slightly
larger neighborhood and multiply by a cutoff supported there.
Then $\zeta_{\rm e}=1-\sum_i\zeta_i$ is supported in
$U_{\rm e}$. For
$0<\delta<\min(d_{\rm e},\min_i d_i)$ every launch has already
occurred at time $\tau_*-\iota\delta$ in the chosen direction.
At all these times
$$
 P=\zeta_{\rm e}P^{\rm e}+\sum_i \zeta_i P^{x_i},\qquad
 \inf_z Q(P)\ge\min\big(3/8,\min_i 3Q_{p_i}/4\big)>0 .           \tag{8}
$$
The margin follows from pointwise agreement. The $A_r$ norm
is bounded uniformly in $\delta$ by (2), L31, fixed chart and
dilation costs for finitely many inputs, the compact affine
pieces $\zeta_i p_i$, and the L35 exterior bound. The constants
may depend on the chosen cover. There is no infinite sum of
cell weights. This contradicts L35 eq:fl-restart using only
the lower order. In particular one need not glue higher-order
reflections beyond the end.

Choose $x_*$ outside the union. Any violation of (1) would
place $x_*$ inside a member of that union. The same proof
with just (5) and the exterior proves (L37.1) separately.
No rate of convergence of moving centers is available from
compactness alone. Even $x_j=x_*+2^{-j/2}e_1$ and $d_j=2^{-j}$
have $|x_j-x_*|/d_j\to\infty$.

Under common pointwise bounds $|P|\le A$, $Q(P)\ge q_0$
near the end, the same point gives
$D_d^1(P(\tau);x_*)\ge c(A,q_0)\epsilon$ at **every**
sufficiently close trace time. For ordinary data (7) gives
the corresponding lower bound on the two terms on $B_d(x_*)$.
In both cases $d^\rho A_r(P(\tau))\gtrsim_{A,q_0}\epsilon$.
Indeed for dyadic $2d<R\le4d$ the actual cutoff at $x_*$
must have $A_r(E)>2C_E c(A,q_0)\epsilon$, or its launch would
cover $x_*$. Translate the lattice in L34 eq:asm-square to
that center to bound this cutoff by $C R^\rho A_r(G)$.
Uniform bounds just at $x_*$ suffice here.

The multiplier, extension and lower launch estimates are
uniform on compatible smooth approximants within the stated
plane family and threshold reserve. On fixed convergent data
sequences the exterior tail estimate is uniform by (2) and
the same finite approximation argument. The sizes of collar
enlargements, final time windows and finite-cover constants
need no uniformity over bounded trace balls. No single input
frequency is identified. For unrestricted $r=5/3$ the first
unavailable launch would drop $Z$ in L31 eq:lim-small,
and the reference hypothesis of L33 would also need attention.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Question](L37.md) | (L37.1), tests 1–3 | 9A25198C5524 |
| [Completion](../tex/completion.tex) | §1, Lemma 1, eq:lim-chart, eq:lim-flux, eq:lim-small, eq:lim-regularity | 7E3A111AEA50 |
| [Physical cones](../tex/local.tex) | §2 Lemma 1, eq:loc-solved, §8 Lemma 7 | 3336B178A42D |
| [Assembly](../tex/assembly.tex) | §2 Lemma 2, eq:asm-height, eq:asm-square, §4 eq:asm-chart, eq:asm-pull and Lemma 3 | A0A8C1491A0F |
| [Physical flow](../tex/flow.tex) | §1 Lemma 1, eq:fl-graph, eq:fl-geometry, eq:fl-norms, eq:fl-data, eq:fl-restart and §7 | 7D2DE3FFE08C |
| [One scale](L36-03-restart.md) | (1), (2), (4) | 0D0AB56EA4CB |
| [Composition](L36-05-result.md) | One-scale consequence (4)–(5) | 896141FDB35D |
