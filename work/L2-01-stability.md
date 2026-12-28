# L2-01 · Forced variations and stability on balls

21 December 2026 · [Smooth construction and notation](L2-01.md) · [Affine identities](L1-01.md) · [Cone identity](H1-01-cones.md)

## Forced estimate in original coordinates

Let $\phi=p_0t+p_{\rm sp}\cdot x+f$ be a smooth solution as in
[L2-01 (1)](L2-01.md). Write $\mathbf g_x$ for the spacetime
metric in $(t,x)$, $Q=Q(d\phi)$ and
$$
 \mathcal L_x v=\partial_\alpha
 \big(Q^{-1/2}\mathbf g_x^{\alpha\beta}\partial_\beta v\big).
$$
This is the derivative of the full divergence equation, with $p$
fixed. For any nondegenerate **closed interval** $K\subset[0,1]$,
$s\in K$, $h\in L^1_K L^2_x$ and $(v,\partial_t v)(s)\in
\dot H^1\times L^2$, use the $L^6$ representative of $\dot H^1$.
There is a unique distributional solution of $\mathcal L_x v=h$
with these data in $C(K;\dot H^1)$, $\partial_t v\in C(K;L^2)$, and
$$
 \boxed{\displaystyle
 \sup_K\|d v(t)\|_{L^2_x}
 \lesssim_{A,q_*}\|d v(s)\|_{L^2_x}+\|h\|_{L^1_K L^2_x}.} \tag{V1}
$$
This includes zero data at the left endpoint for retarded forcing
and the backward estimate. For $H^1$ height data one also has
$v\in C H^1$ by integrating $\partial_t v$. The interval condition
excludes gaps in which a source is unmeasured, as in
[the disconnected-time test](L1-01.md).

## Density and momenta

Keep the normalized time $\tau=n_p t$, $z=D_p(x+\beta_p t)$ of
[L2-01 (3)](L2-01.md), $d_p=\det D_p$ and $K_y=n_p K$.
Use $v^c=v\circ C^{-1}$ and similarly for other scalar quantities or
lists of components. Put $a=a_Z=(Q^{-1/2})^c=\gamma_p/\varrho$,
$w=a v^c$, $\mathcal V=\Theta_{\alpha\beta}\Theta^{\alpha\beta}$
in the normalized metric $\mathbf g$. In the two component systems set
$$
 \begin{aligned}
 A_x=Q^{-1/2}\mathbf g_x^{-1},&\qquad B_x=\sqrt Q\,\mathbf g_x^{-1},\\
 A_y=\varrho a^2\mathbf g^{-1},&\qquad B_y=\varrho\mathbf g^{-1}.
 \end{aligned}
$$
Each density transforms as $M_y=\gamma_p C M_x^c C^T$ because
$\det C=\gamma_p^{-1}$. Thus [L1-01 (5)](L1-01.md) yields
$$
 \mathcal L_y v^c=\partial_\mu(A_y^{\mu\nu}\partial_\nu v^c)
   =\gamma_p h^c
   =\gamma_p\big(\square_{\mathbf g}w+\mathcal V w\big),\qquad
 \|h^c\|_{L^1_{K_y}L^2_z}=n_p d_p^{1/2}\|h\|_{L^1_KL^2_x} .
 \tag{V2}
$$
In particular a source prescribed directly in $\mathcal L_y$ has
to be divided by $\gamma_p$ in the normal equation. The identity uses
the signed vertical translation equation
$\square_{\mathbf g}a=-\mathcal V a$.

The initial coordinate derivative $\partial_\tau w$ at $\tau=n_p s$ is
$a n_p^{-1}(\partial_t v-\beta_p\cdot\partial_x v)^c+
(\partial_\tau a)v^c$. For the canonical variables use
$\pi_v^y=-A_y^{0\nu}\partial_\nu v^c$ and
$\pi_w^y=-B_y^{0\nu}\partial_\nu w$, and the corresponding original
densities with $v$ and $Q^{-1/2}v$ in $x$.
Since the first row of $C$ is $(n_p,0,0,0)$,
$$
 \pi_\bullet^y=d_p^{-1}(\pi_\bullet^x)^c,\qquad
 \pi_w^y=a^{-1}\pi_v^y+
      \gamma_p v^c\mathbf g^{0\nu}\partial_\nu\log\varrho . \tag{V3}
$$
The time coefficients are bounded away from zero in absolute value,
so each gradient is equivalent to its spatial part and momentum.
The antisymmetric density $w_1\pi_{w_2}^y-w_2\pi_{w_1}^y$ equals
$v_1^c\pi_{v_2}^y-v_2^c\pi_{v_1}^y$ pointwise. Its spatial integral
is unchanged by the slice transformation when the products are
integrable. For $H^1$ heights its $\tau$ derivative in distributions
is $\gamma_p\int(v_2^c h_1^c-v_1^c h_2^c)\,dz$ by symmetry of $A_y$
and spatial integration by parts. No global pairing of a bare $L^6$
height with an arbitrary $L^2$ momentum is needed.

From $\partial_\mu a=-\Theta_{\mu\nu}U^\nu$,
$\|d_y a^{\pm1}\|_{L^3_z}\lesssim e_\tau$ using (4) of the main note
and $H^{3/4}\hookrightarrow L^3$. Thus by the product rule, Hölder
and $\|w\|_6\lesssim\|\partial_z w\|_2$ in both directions,
$$
 \|d_y w\|_2\simeq\|d_y v^c\|_2\simeq\|d v\|_2 . \tag{V4}
$$
The constants allow the $O(e_\tau)$ derivative of the coefficient.
Arbitrary additive constants would invalidate this comparison on
nonflat backgrounds, as $v=1$ gives $w=a$.

## A priori bound and energy solutions

For smooth data and forcing, apply [L1-01 (8)](L1-01.md) to $d_y w$.
Its exterior derivative vanishes and its divergence is $h^c-\mathcal Vw$.
The integral of $B^2$ over $K_y$ is at most one by (7) of the main
note after decreasing the threshold. The full potential costs
$$
 \begin{aligned}
 \|\mathcal Vw\|_{L^1_{K_y}L^2_z}
 &\lesssim |K_y|^{1/3}
     \left(\sum_{j\ge0}\|P_j\Theta\|_{L^3_{K_y}L^6_z}\right)^2
                  \sup_{K_y}\|d_y w\|_2\\
 &\lesssim |K_y|^{1/3} e_0^2\sup_{K_y}\|d_y w\|_2 .
 \end{aligned} \tag{V5}
$$
Here $P_j$ acts on each input in $z$ before multiplication.
The inverse metrics are bounded outside the two sums. Hölder in
space uses $6,6,6$ and the double sum converges absolutely by (1),
including products with output near zero. There is no restriction to
one wave sign. Choose the data threshold so this term including the
energy multiplier has coefficient below $1/2$. Absorb and use
(V2)–(V4) to prove (V1) from any $s$. The same argument gives the
normal estimate directly, starting with $\|d_y w(n_p s)\|_2$.

For clarity about existence, first take smooth Sobolev data and smooth
forcing of every finite spatial order. On this fixed smooth background
solve for a column $G$ and scalar $w$ with initial $G=d_y w$,
$$
 \partial_\tau G=H^i(q)\partial_i G+
        \mathbf e_0(h^c-\mathcal Vw)/\mathbf g^{00},\qquad
 \partial_\tau w=G_0 . \tag{V6}
$$
Here $\mathbf e_0$ is the first coordinate column. Harmonicity
removes the scalar first-order connection term. Regularize only the
principal part as $J_R(H^i(q)\partial_i J_R G)$ in (V6).
All needed spatial derivatives of the fixed coefficients and
$\partial_\tau\mathsf S$ are bounded. Use the energy (5) of the main
note for $G$ with the fixed $\mathsf S(q)$ and add $\|w\|_{H^m}^2$.
The principal commutator has the same first moment bound. Every term
with a derivative on a coefficient has at most $m$ derivatives on
the fields. Thus the derivative of the root energy in absolute
value is bounded by $C_{m,\phi}$ times the root plus
$C_{m,\phi}\|h^c\|_{H^m}$. This constructs the regularized linear
solution on $K_y$ with uniform bounds at each order. The residual of
the principal term costs $C_\phi R^{-1}\|G\|_{H^2}$ in $L^2$.
The difference energy and interpolation of the main construction
apply here, recovering the exact system and
$G_i=\partial_i w$ by the lower rows. This proves smooth existence.
The background-dependent constants were used only for construction.

Approximate arbitrary initial data in $\dot H^1\times L^2$ and the
forcing in $L^1_K L^2$ by smooth compact data and smooth forcing.
Estimate (V1) on differences gives convergence of the gradients in
$C L^2$ and of the heights in $C L^6$ by spatial Sobolev. This
determines the distributional time derivative and the initial trace.
Equations (V2)–(V5) pass to the limit since (V4) controls both
gradients and (V5) controls the product in $L^1 L^2$.
The integrated antisymmetric identity for $H^1$ heights follows by
the same approximation with $H^1$ convergence.

For uniqueness, an energy solution of the difference equation has
$G=d_yw\in C L^2$ solving (V6) distributionally. Spatial smoothing
gives an absolutely continuous $L^2$ system for $J_R G$. The
additional commutator for each coefficient $H=H^i(q)$ is
$$
 [J_R,H]\partial_iG
 =\int(\partial_i k_R)(z')\big(H(z-z')-H(z)\big)G(z-z')\,dz'
       -J_R((\partial_i H)G)
$$
with $k_R$ the convolution kernel. Its $L^2$ norm is at most
$C\|\partial_z H\|_\infty\|G\|_2$ by the kernel moment.
It tends to zero in $L^1 L^2$ by density from smooth inputs on the
fixed background. The symmetrized inequality for $J_R G$ thus passes
to $G$, also with the term $J_R(-\mathbf e_0\mathcal Vw/\mathbf g^{00})$.
Since $\|\mathcal Vw\|_2\lesssim\|\Theta\|_6^2\|G\|_2$, Gronwall
from zero data in both directions gives $G=0$. The $L^6$
representative then gives $w=0$. This step avoids applying a classical
current directly to a distributional gradient.

## Differentiating the exact flow

Join two smooth perturbation data sets of the **same plane** by their
segment with parameter $\theta\in[0,1]$. The norm condition persists
by convexity. The coordinate matrix $C$ is fixed. Equation (1) in
the main note gives all exact solutions on the same interval with
high norms bounded uniformly in $\theta$, possibly depending on the
pair. For admissible $\theta+h_1$ put
$z_{h_1}=q^{\theta+h_1}-q^\theta$. From (4),
$$
 \begin{aligned}
 \partial_\tau z_{h_1}
 &= H^i(q^\theta)\partial_i z_{h_1}+B_{h_1}z_{h_1},\\
 B_{h_1}v_*&=\int_0^1 D H^i(q^\theta+\sigma z_{h_1})[v_*]\,
             \partial_i q^{\theta+h_1}\,d\sigma .
 \end{aligned}
$$
Here $v_*$ is a column. The coefficients have uniform pair-dependent
$C W^{m,\infty}$ bounds for every finite $m$. The differentiated
symmetric energy for this exact difference gives
$\|z_{h_1}\|_{C H^m}\le C_{m,\rm pair}|h_1|$ by the product rule
and (3). Applying this at higher orders gives
$\|B_{h_1}-B_0\|_{C W^{m,\infty}}\lesssim_{m,\rm pair}|h_1|$.
For $h_1,h_2\ne0$ the quotient difference
$z_{h_1}/h_1-z_{h_2}/h_2$ has zero initial data, coefficient $B_{h_1}$
and external source $(B_{h_1}-B_{h_2})z_{h_2}/h_2$.
Thus its $C H^m$ norm is $O_{m,\rm pair}(|h_1|+|h_2|)$.
This proves differentiability, including one-sided derivatives at
the ends, and continuity by uniform convergence of continuous quotients
on overlapping parameter intervals with fixed sign of increment.

Recover the height by time integration from the initial segment.
In original coordinates $v=\partial_\theta f^\theta$ now satisfies
$\mathcal L_x v=0$ on the corresponding graph by differentiating
the exact divergence equation. Its data are
$(\delta f_0,\delta f_1)$, including the shift conversion in (3).
The estimate (V1) is uniform in the pair and $\theta$.
Minkowski in $\theta$ gives $\sup_t\|d\delta f(t)\|_2\lesssim
\|\delta r[0]\|_2$. Integrating the difference of the time derivatives
proves the remaining height bound in (2). Uniform control uses no
high norms of the pair.

## Smooth local comparison, allowing different planes

There is a useful consequence for localization. After one further
uniform reduction of $\eta_0(A,q_*)$, let $\phi^{(i)}=p^{(i)}\cdot(t,x)
+f^{(i)}$, $i=0,1$, satisfy the initial conditions of the main note
with the same bounds $A,q_*$, possibly with different planes.
In the original coordinates write $\delta\phi=\phi^{(1)}-\phi^{(0)}$,
$B_R=B(x_*,R)$ and take $0\le t\le1$, $t<R$. Then
$$
 \boxed{\begin{aligned}
 \|d\delta\phi(t)\|_{L^2(B_{R-t})}
     &\le C\|d\delta\phi(0)\|_{L^2(B_R)},\\
 \|\delta\phi(t)\|_{L^2(B_{R-t})}
     &\le\|\delta\phi(0)\|_{L^2(B_R)}
       +Ct\|d\delta\phi(0)\|_{L^2(B_R)} .
 \end{aligned}} \tag{V7}
$$
The constants are independent of the planes, center and positive
radii in this range. Here the derivative on the right is the **full**
initial slope difference, including the plane change.

Interpolating arbitrary planes may leave the timelike region.
For example $p^\pm=(\sqrt2,\pm\sqrt2,0,0)$ both have $Q=1$
while their midpoint has $Q=-1$.

First use (1) and (2) for the larger family of planes with
$Q_p\ge q_*/2$. Denote its data threshold before this local comparison
by $\eta_{\rm sm}$. Take $\eta_0\le\eta_{\rm sm}/2$ so small that
$\|df^{(i)}\|_{L^\infty_{t,x}}\le d_0/4$ with $d_0=\sqrt{2q_*}$
by (1). For $|\Delta p|=|p^{(1)}-p^{(0)}|\ge d_0$, the initial
difference has pointwise size at least $|\Delta p|/2$, and the
difference at time $t$ is bounded by $3|\Delta p|/2$. Inclusion of
the balls proves the first line in this case.
For $|\Delta p|\le d_0$ the interpolated plane
$p^\theta=(1-\theta)p^{(0)}+\theta p^{(1)}$ obeys
$$
 |p^\theta|\le A,\qquad
 Q_{p^\theta}=(1-\theta)Q_{p^{(0)}}+\theta Q_{p^{(1)}}
             -\theta(1-\theta)m^{-1}(\Delta p,\Delta p)
             \ge q_*/2.
$$
The affine segment of the two full data pairs, denoted by $D^\theta$,
therefore gives smooth solutions, since their perturbations about
$p^\theta$ have size at most $\eta_{\rm sm}/2$ by convexity.

Let $(g_0,g_1)=D^1-D^0$, subtract the mean $\bar g_0$ on $B_R$
from $g_0$ and extend this pair from $B_R$ to $E\in H^1\times L^2$
by [H1-01-cones (C4)](H1-01-cones.md). Explicitly, reflect the
mean-zero height radially across $R$ out to $3R/2$, cut off there
with derivative at most $C/R$, and extend the velocity by zero.
The reflection has bounded Jacobian and inverse on this annulus.
Poincaré on the ball controls the differentiated cutoff by
$C\|\partial_x g_0\|_{2,B_R}$. Writing
$r[E]=(E_1,\partial_x E_0)$, this gives
$$
 \|r[E]\|_2\lesssim\|d\delta\phi(0)\|_{2,B_R}.
$$
Fix $0<\epsilon<R-t$. Approximate $E$ by smooth compact pairs $E_j$
in $H^1\times L^2$ equal to $(g_0-\bar g_0,g_1)$ on $B_{R-\epsilon}$.
Mollify and restore these inner values by a fixed cutoff supported
inside $B_R$ as in (C4).

For fixed $\epsilon,j$ choose $m_1$ large enough that
$\|r[E_j]\|_{H^{7/4}}/m_1\le\eta_{\rm sm}/2$. For each
$\theta=i/m_1$, $0\le i<m_1$, compare $D^\theta$ with
$D^\theta+E_j/m_1$. These data have the **same** plane $p^\theta$
and fit the enlarged family, so (2) bounds their global slope
difference by $C\|r[E_j]\|_2/m_1$.
On $B_{R-\epsilon}$ the latter data coincide with
$D^{\theta+1/m_1}-(\bar g_0/m_1,0)$.
A vertical constant preserves the equation. Thus the slopes of
the latter solution and the next segment solution agree on
$B_{R-\epsilon-t}$ by smooth cone comparison in original coordinates.
In detail, for $v=R-\epsilon-t-|x-x_*|$ the side satisfies
$$
 \mathbf g_x^{-1}(dv,dv)=-
 \frac{(\partial_t\phi-\omega\cdot\partial_x\phi)^2}{Q}\le0,\qquad
 -T(v)=(1-\beta_{\rm sh}\cdot\omega)/n>0 ,
$$
where $\omega$ is the outward Euclidean radial direction.
The outward stress flux has density
$S[d(\phi-\psi)]\big(\mathbf g_x^{-1}dv,T\big)(n/|\nabla v|_g)
\,dt\,d\mu_\gamma$ and is nonnegative. Here $\phi,\psi$ denote
the two graphs being compared. The bulk comparison of
[C1–C2](H1-01-cones.md) uses only compact-cone constants for exact
agreement, so none enters the stability bound.

Sum over the $m_1$ increments, let $j\to\infty$ and then
$\epsilon\downarrow0$. The subdivision count cancels and this proves
the first line of (V7). Integrate $\partial_t\delta\phi$ at fixed
$x$ using $B_{R-t}\subset B_{R-s}$ for $0\le s\le t$ to get
the second line. This comparison is local even when the global
difference of the two affine slopes has infinite $L^2$ norm.
