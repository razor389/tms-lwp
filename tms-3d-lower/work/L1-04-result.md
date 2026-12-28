# L1-04 · Energy, reconstruction and the cost of spatial projection

24 December 2026 · [L1](L1.md) · [Conventions](../notes/notation.md)
· [Current](L1-01-current.md) · [Spatial blocks](L1-02-reconstruction.md)
· [Independent review](L1-03-audit.md)

## What one face determines

The three L1 estimates hold. In (L1.3) the exponential can be removed,
and the only slope trace needed for the inverse estimate is the ball.
There is still a separate estimate to prove for propagation of the
frame components.

Use the normalized graph chart $y=C_p X$ of [L1](L1.md), with
$|p|\le A_1$, $Q_p\ge q_1>0$ and $q=dF\in C(J,H^\infty)$ on a
given smooth exact minimal graph. Let $0<|J|\le1$, $J$ closed,
$t_0$ either time face, $2/3\le\gamma\le3/4$,
$\delta=\gamma-1/2$, $E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$.
Write $\delta_p=E(|p|+E)$, $\mathcal I(J)=\int_J B(t)^2dt$.
Use the [L0 frame](L0-01-geometry.md), $w_{ab}=\Theta(e_a,e_b)$,
and positive component norms with $dt,dx$. Set
$$
 b_j=\mu_j\sup_J\|P_jq\|_2+
       \sum_{\alpha=0}^3\sup_J\|P_j\partial_\alpha q\|_2,\qquad
 H_\gamma=\|(\mu_j^\gamma b_j)\|_{\ell^2},\qquad
 W_\gamma=\|w\|_{X_\gamma(J)}.
$$
The upper bounds are uniform on this range, in $J$, the plane
family, higher norms and frequency levels. Constants and the smallness
threshold may depend on the plane bounds, fixed profiles and cutoffs,
and indicated smooth coefficient bounds. No estimate of $\mathcal I$
from initial data enters.

For a smooth real coordinate one-form $G\in C(J,L^2_x)$ with
$\mathcal L G=(\mathbf D^\alpha G_\alpha,dG)\in L^1_J L^2_x$,
$$
 \begin{aligned}
 \sup_J\|G(t)\|_2&\lesssim e^{C\mathcal I(J)}
     \big(\|G(t_0)\|_2+\|\mathcal L G\|_{L^1_J L^2_x}\big),\\
 \sup_J\|w(t)\|_2 &\lesssim e^{C\mathcal I(J)}\|q(t_0)\|_{H^1},
 \qquad \sup_J\|q(t)\|_2\lesssim\|q(t_0)\|_2 .
 \end{aligned}                                                  \tag{1}
$$
The sequence bounds are
$$
 \begin{aligned}
 \|w(t_0)\|_{H^\gamma}&\lesssim\|q(t_0)\|_{H^{1+\gamma}},\\
 W_\gamma &\simeq \|\Theta\|_{X_\gamma}
             \simeq \|\partial q\|_{X_\gamma}
             \simeq \|\partial_x q\|_{X_\gamma},\\
 H_\gamma &\simeq \|P_0q(t_0)\|_2+W_\gamma .
 \end{aligned}                                                   \tag{2}
$$
Here $\partial$ includes time. In particular (1) does not estimate
$W_\gamma$ with the time suprema inside the square sum.

### Two energy calculations

In the [one-form proof](L1-01-current.md), (C1)–(C7), the current
$\mathfrak j^\alpha=-S^\alpha{}_\beta e_0^\beta$ has density
$\varrho_q\mathfrak j^0\,dx=S(T,e_0)\,d\mu_g$ with
$T=n^{-1}(\partial_t-\beta_{\rm sh})$ and
$\varrho_q\,dt\,dx=n\,dt\,d\mu_g$. Upper and lower faces have
opposite signs. The curl contributes
$-G^\alpha e_0^\beta(dG)_{\alpha\beta}$ to the divergence.
For $\Theta(\cdot,e_b)$ the bracket in $dG$ subtracts the first
connection slot of the scalar curl. The remaining source is bounded
by $CB^2|\Theta|$. Sum the four masses before using the integrating
factor. The solved row gives $|\Theta(t_0)|\lesssim|\partial_xq(t_0)|$.

There is a second conservation law for the perturbation. Define
$R(v)=\varrho_v-1-m^{-1}(\ell,v)$. Differentiating the graph determinant
gives $d^2R(v)=\varrho_v a_v^2 H_v$, since
$d\varrho_v[h]=\varrho_v h(U_v)$ and
$dU_v[h]=a_v^2H_v h-h(U_v)U_v$. Thus
$\partial_\alpha R_{v_\alpha}(q)=0$ by the exact trace equation.
Closure gives
$$
 \partial_\alpha\left(\delta^\alpha_0 R(q)-q_{\rm t}R_{v_\alpha}(q)\right)=0,
 \quad R(q)-q_{\rm t} R_{v_0}(q)
 =\frac{|q|^2}{2Q_p}+O(|q|^3).                                 \tag{3}
$$
Here $q_{\rm t}$ denotes the time component and $|q|$ is Euclidean.
This is a coordinate density integrated against $dx$. The spatial flux
is $O(|q|^2)$, so the expanding cutoff error vanishes, proving the
last inequality of (1) independently of $\mathcal I(J)$.

### The block calculation and a weighted variant

The [reconstruction proof](L1-02-reconstruction.md), (B1)–(B7), uses
the actual frame transitions. For a smooth matrix $A(q,e)$ with
bounded derivatives set $K_A=E$ in general, $K_A=\delta_p$ for
the frame and the three geometric maps of (B2). Their increments
obey (B4), which puts $A-A(0,I_4)$ in $H^{1+\gamma}$ and
$C^\delta_x$ on each slice with cost $C K_A$. Spatial output $j$
and input $k$ give, for any positive weights $\omega_j$,
$$
 \begin{aligned}
 \omega_j\mu_j^{\gamma+\delta}\sup_J\|[P_j,A]v\|_2
 &\lesssim K_A\sum_{k\ge0}
      \frac{\omega_j}{\omega_k}K_{j-k}
             \omega_k\mu_k^\gamma\sup_J\|P_kv\|_2,\\
 K_d&=\begin{cases}
   2^{-(3/2-\gamma)d}& d\ge4,\\
   1 & |d|\le3,\\
   2^{(1+2\gamma)d}&d\le-4 .
 \end{cases}
 \end{aligned}                                                  \tag{4}
$$
For positive $d\ge4$, put the lower input in $L^\infty$ and the
coefficient at scale $\mu_j$ in $L^2$. The resulting power is
$\mu_j^{\gamma+\delta-1-\gamma}\mu_k^{3/2-\gamma}$.
For $d\le-4$, use $L^1$ on the product and $L^2$ on the output
kernel, giving $\mu_j^{\gamma+\delta+3/2}\mu_k^{-1-2\gamma}$,
also at $j=0$. The middle range uses the $\delta$ moment of the
kernel. The constants are independent of $\omega$.

For $\omega_j=1$, Young gives (L1.2). More generally let
$0<\omega_j\le1$ with
$\omega_j/\omega_k\le 2^{\nu|j-k|}$, $0\le\nu<3/2-\gamma$.
Inserting $\omega_j$ before squaring each sequence yields the same
commutator and multiplication bounds with constants depending on the
gap $3/2-\gamma-\nu$. Here it suffices to take $v\in X_\gamma$
without weights to justify every expansion, even when
$\inf_j\omega_j=0$.

Indeed the forward map $w=\mathsf F(q,e)\partial_xq$ solves the full
time row first. The inverse maps are
$\Theta=(e^{-1})^T w e^{-1}$, $\partial q=a_q^{-1}\Theta$.
Multiplication in the weighted or unweighted norm proves the middle
line of (2), and the same argument on one slice gives the first.
Annular inversion bounds $\mu_j\|P_jq\|_2$ by
$2\|P_j\partial_xq\|_2$ for $j\ge1$. For the ball use
$$
 \sup_J\|P_0q\|_2\le \|P_0q(t_0)\|_2+|J|\sup_J\|P_0\partial_tq\|_2.
$$
The reverse comparisons follow from the definition of $b_j$.
Thus the last two lines of (2) also hold with all sequence norms
weighted and the ball trace multiplied by $\omega_0$.

The trace term cannot in general be discarded. At one face take
$F=0$ and $q_{\rm t}=\eta s^{3/2}\psi(sx)$ for a fixed nonzero
real Schwartz function with Fourier support in the unit ball,
$0<s<1$ and $\eta$ sufficiently small. Then
$\|P_0q(t_0)\|_2\simeq\eta$ while $\|w(t_0)\|_{H^\gamma}\lesssim\eta s$
by the solved map. Realize the data on a small slab by
[L0-02, (E15)](L0-02-energy.md) and shrink it at this fixed $s$.
The separate block suprema tend to their trace values in the square
sum by the higher smooth norms of this one solution. Taking $s$ to
zero rules out $H_\gamma\lesssim W_\gamma$ uniformly in $J$.

## A failed route to propagation on tilted planes

Consider the scalar frame divergence after applying the spatial output
$P_j$ to the entries of $w$. Write
$$
 C_{j,b}=m^{ca}[P_j,e_c^\alpha]\partial_\alpha w_{ab},\qquad
 m^{ca} e_c(P_jw_{ab})=P_j(m^{ca}e_c w_{ab})-C_{j,b}.
$$
Commutators here mean $[P,A]=P A-A P$. A direct source estimate
suggested by L0 would be
$$
 \mu_j^\gamma\|C_j(t)\|_2
       \stackrel{?}{\lesssim} B(t)^2 H_\gamma,\qquad
 C_j=(C_{j,b})_{b=0}^3 .                                      \tag{5}
$$
This fails for **every fixed admissible $p\ne0$**, even allowing
constants depending on that plane. The failure includes $j=0$ and
persists if one integrates the norm over $J$ and uses
$\mathcal I(J)H_\gamma$ on the right. The argument tests an absolute
source bound. It leaves open cancellation in the signed mass identity.

### Exact face and frame

Put $\kappa=\ell_0$, $r=\ell_{\rm sp}$, $c_*=1-|r|^2$,
$a_*=Q_p^{-1/2}$. Fix $j\ge0$, $\lambda=\mu_j$ and take
$$
 F(0,x)=0,\qquad q_{\rm t}(0,x)=V(x)=d f(\lambda x),\qquad
 d=\eta\lambda^{-\delta},\qquad
 f(y)=\psi(y)\cos(Ry^i).
$$
Here $\widehat\psi$ is smooth, real, even, supported in the unit ball
and positive on its interior. Take $i$ with $|r_i|$ largest, choosing
$i=1$ when $r=0$. Fix $R>8$ sufficiently large as specified below.
Constants in this test may depend on $R,p,\psi$. The two bands
lie outside the support of $P_j$. Dilation and finite overlap give
$$
 \|q(0)\|_{H^{1+\gamma}}\simeq\eta,\qquad
 B(0)^2\simeq\lambda d^2.
$$

In fact only a bounded number of blocks intersect the bands and
their sum recovers $V$. Use (E15) of [L0-02](L0-02-energy.md)
with $M=(R+1)\lambda$ for $\eta$ sufficiently small. This yields
smooth exact graphs on either side of zero with $E\lesssim\eta$
and $Q\ge Q_p/2$. The solved map and (2) on the face bound
$\|(\mu_l^\gamma\beta_l(0))_l\|_{\ell^2}\lesssim\eta$, where
$\beta_l(0)$ uses the values at zero in $b_l$. For each fixed
$\lambda,\eta$, shrink either half interval so $H_\gamma\lesssim\eta$
by smooth convergence of the sequence of suprema as above. No bound
on its length from below is used.

At $t=0$ all $q_l$ are multiples of $dt$. Each projection therefore
fixes the three spatial columns, and each Gram increment has only a
$00$ entry by [L0-01, (G6) and the Gram formula](L0-01-geometry.md).
Thus $e_h=\partial_h$ for spatial $h$, and $e_0$ is the future unit
normal there. With $h$ a spatial column index, this gives
$$
 D=1-2\kappa V-c_* V^2,\qquad
 e_0=D^{-1/2}(\partial_t-Vr\cdot\partial_x),\qquad
 w_{00}=0,\quad w_{0h}=a_*D^{-1}\partial_h V,\quad w_{ih}=0 .
                                                               \tag{6}
$$
Indeed $D=\varrho_q^2=n^2$ on this face. The spatial second
derivatives vanish, and $-w_{00}+\sum_i w_{ii}=0$ by minimality.
The time derivative of this identity, valid throughout the slab,
does not require the spatial columns to remain coordinate fields
away from the face.

On the face one has
$$
 \partial_t w_{00}=a_*\Delta V+O_{L^2}(d^2\lambda^{1/2}),\quad
 \partial_x w_{00}=0,\quad
 \partial_t w_{0h}=O_{L^2}(d^2\lambda^{1/2}),\quad
 \partial_x w_{0h}=a_*\partial_x\partial_h V+
                                  O_{L^2}(d^2\lambda^{1/2}).
                                                               \tag{7}
$$
To check the time rows, $\|\partial q\|_\infty\lesssim d\lambda$
and $\|\partial q\|_2\lesssim d\lambda^{-1/2}$ by the solved system.
Thus $\|\partial e\|_\infty+\|\partial a_q\|_\infty\lesssim d\lambda$
by the Christoffel formula and L0. Differentiating the coefficients
of $a_q e^T(\partial q)e$ costs $O(d^2\lambda^{1/2})$ in $L^2$.
In $\partial_t w_{00}=\sum_i\partial_t w_{ii}$ the other terms give
$a_q\Delta V$. For $\partial_t w_{0h}$ the derivative of the Hessian
uses $\partial_h\partial_t q_{\rm t}=\partial_h(2Vr\cdot\partial_x V)$
from (B1) and the spatial part of $e_0$ times $\partial_i\partial_h V$.
Both cost $O(d^2\lambda^{1/2})$ since
$\|\partial_x^2 V\|_2\lesssim d\lambda^{1/2}$. This proves (7).

### The returned output

Only $c=a=0$ in the frame contraction contributes to $C_{j,b}$ on the
face. With $e_0^0=1+\kappa V+O(d^2)$,
$e_0^{\rm sp}=-Vr+O(d^2)$, $P_jV=0$ and (7),
$$
 \begin{aligned}
 C_{j,0}(0)&=-a_*\kappa P_j(V\Delta V)+O_{L^2}(d^3\lambda^{1/2}),\\
 C_{j,h}(0)&=a_*P_j(V(r\cdot\partial_x)\partial_h V)
                          +O_{L^2}(d^3\lambda^{1/2}).
 \end{aligned}                                                 \tag{8}
$$
The errors use $L^2$ boundedness of $P_j$ and the $O(d)$
supremum norm of the nonconstant part of $e_0$.

In $y=\lambda x$ the output acts by the multiplier $\Pi$ with symbol
$\chi(\xi)-\chi(2\xi)$ for $j\ge1$ or $\chi(\xi)$ for $j=0$.
In either case $\|\Pi(\psi^2)\|_2>0$, since
$\widehat{\psi^2}$ is positive near $|\xi|=1$ and both symbols
equal one there on the unit sphere. Doubled modulations miss the
output. Keeping the mean in the products gives
$$
 \begin{aligned}
 \Pi(f\Delta f)&=\tfrac12 \Pi(\psi\Delta\psi-R^2\psi^2),\\
 \Pi(f(r\cdot\partial_y)\partial_i f)
   &=\tfrac12 \Pi\big(\psi(r\cdot\partial_y)\partial_i\psi
                                  -R^2r_i\psi^2\big)
 \end{aligned}
$$
with $i$ fixed, no summation. Choose $R$ large in terms of $\psi,\chi$
for both multipliers. The first norm is then bounded below by a
constant times $R^2$, and the second by a constant times $R^2|r|$,
since $|r_i|\ge |r|/\sqrt3$. At least one of $|\kappa|,|r|$ is
positive. For this fixed plane take $\eta$ sufficiently small.
Using $dx=\lambda^{-3}dy$ in (8) gives
$$
 \begin{aligned}
 \lambda^\gamma\|C_j(0)\|_2
 &\gtrsim_p d^2\lambda^{\gamma+1/2}
   =\eta^2\lambda^{1-\delta},\\
 B(0)^2 H_\gamma &\lesssim\eta^3\lambda^{1-2\delta}.
 \end{aligned}                                                  \tag{9}
$$
At fixed $j$ the ratio diverges as $\eta\downarrow0$, and at
fixed small $\eta$ it grows at least as $\lambda^\delta$.
By continuity the lower bound on the left and the upper bound on
$B(t)^2$ persist up to constant factors on a sufficiently short
interval adjacent to the chosen face. This also defeats the
integrated version of (5). By [L0-04, after (9)](L0-04-result.md)
the exact projected scalar source is $O(B(t)^2 E)$ after weighting
by $\lambda^\gamma$. Thus it cannot cancel (9) in the absolute
norm of the commuted scalar divergence.

## Which frequencies remain

Write $D_j=\sum_l\min(1,\mu_l/\mu_j)b_l$. By
[L0-04, (8)](L0-04-result.md), $\|(\mu_j^\gamma D_j)\|_{\ell^2}
\lesssim H_\gamma$. The absolute estimate in
[the spatial calculation, (B9)–(B13)](L1-02-reconstruction.md)
bounds the change in $\|P_jw\|_2$ over $I\subset J$ by
$$
 C\big(\delta_p+\mathcal I(I)+\delta_p |I|\mu_j^{1-\delta}\big)D_j .
                                                               \tag{10}
$$
Its commutator cost $\delta_p\mu_j^{1-\delta}D_j$ has the
frequency power in (9), since $\mu_j^\gamma D_j\lesssim H_\gamma$
and $H_\gamma\lesssim\eta$ for those tests. The change of the norm
itself need not saturate that cost.

On the indices $|J|\mu_j^{1-\delta}\le1$, (10) gives
$$
 \left(\sum_{|J|\mu_j^{1-\delta}\le1}
      \mu_j^{2\gamma}\sup_J\|P_j w(t)\|_2^2\right)^{1/2}
 \lesssim E_{\gamma,0}+(\delta_p+\mathcal I(J))H_\gamma ,
 \qquad E_{\gamma,0}=\|q(t_0)\|_{H^{1+\gamma}} .                \tag{11}
$$
For the complementary indices, $\mathcal I(J)\le1$, the same
right side is the first open part of the propagation target.
Simply dividing $J$ into pieces of length $\mu_j^{-1+\delta}$
costs $\lceil |J|\mu_j^{1-\delta}\rceil$ comparisons per index.
The examples rule out one direct estimate for bypassing this cost.
They imply no failure of propagation, stability or well-posedness.

## Local sources

The inputs are the [card](L1.md) (SHA-256 prefix 39C853AFA145),
[L0 geometry](L0-01-geometry.md) (G6)–(G10), (G16) at C4F7A45D3F07,
[L0 energy](L0-02-energy.md) (E15)–(E16) at 69B891CCC577 and the
[L0 result](L0-04-result.md) (1), (8)–(9) at D3AA92EC7352.
The two L1 derivations above are checked in the
[referee report](L1-03-audit.md).
