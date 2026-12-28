# L54-01 · Two smooth graphs on physical cones

27 December 2026 · [L54](L54.md) · Independent derivation for the strict range

**Claim.** In $X=(\tau,z)$ take real smooth compatible data for
$\phi^i=c_i+p^i\cdot X+f^i$, $i=0,1$, with $|p^i|\le A_1$,
$Q(p^i)\ge q_1>0$. Assume
$$
 w^i=d_X f^i(0)\in H^\infty,\qquad
 \|w^i\|_{H^r}\le c\sqrt\Delta,\qquad
 5/3<r\le7/4,\qquad \Delta=r-5/3 .
$$
For the corresponding smooth exact solutions put
$P^i=d_X\phi^i$, $W=\phi^1-\phi^0$. At any
$\tau_0,\tau\in[-1,1]$, $d_*=|\tau-\tau_0|<R$ and any center
$z_*$, write $B_R=B(z_*,R)$. Then
$$
 \begin{aligned}
 \|d_XW(\tau)\|_{L^2(B_{R-d_*})}
     &\lesssim \|d_XW(\tau_0)\|_{L^2(B_R)},\\
 \|W(\tau)-W(\tau_0)\|_{L^2(B_{R-d_*})}
     &\lesssim d_*\|d_XW(\tau_0)\|_{L^2(B_R)} .
 \end{aligned}                                                     \tag{1}
$$
These are positive component norms in $dz$, including the affine
difference in every row. The constants and the choice of $c>0$
depend only on $A_1,q_1$ and fixed profiles. No higher norm enters.

**Inputs.** [Edition 12, 27 December 2026](../review/2026-12-27-publication-12-final/main.tex),
with SHA-256 prefixes for the section sources.

- [§1](../review/2026-12-27-publication-12-final/sections/theorem.tex), 7BA10FD03844, eq:graph, eq:blocks, eq:paths.
- [§2](../review/2026-12-27-publication-12-final/sections/geometry.tex), 13622645D624, eq:physical-geometry, eq:chart and the harmonic-coordinate calculation preceding eq:solved.
- [§3](../review/2026-12-27-publication-12-final/sections/energy.tex), 64824FCC7B06, eq:stress and eq:divergence, used as tensor identities with multiplier $T$. We derive the physical speed and boundary form below.
- [§13](../review/2026-12-27-publication-12-final/sections/smooth.tex), 98B7E6FD008C, Proposition 32, eq:smooth-data and eq:smooth-bounds.
- [§14](../review/2026-12-27-publication-12-final/sections/comparison.tex), 19407752ACB0, Proposition 36, first line of eq:comparison.
- [L30-04](L30-04-result.md), D05260490BD9, statement (1) with positive gap only, used to specify the target.

## 1. Exact agreement at speed one

Here any two smooth timelike solutions on a neighborhood of the
closed truncated cone suffice, allowing one-sided time derivatives
at included faces. Set $\tau=\tau_0+\epsilon s$, $\epsilon=\pm1$,
$0\le s\le d_*<R$. Use $\mathbf g=m+P^0\otimes P^0$, $H=\mathbf g^{-1}$,
$Q=Q(P^0)$. Write $P^0=(v,w')$ and fix
$$
 \begin{gathered}
 g=I+w'w'{}^T,\qquad n^2=Q/(1+|w'|^2),\qquad
 T=-nH d\tau,\qquad \partial_\tau=nT+\beta_{\rm sh},\qquad
 \beta_{\rm sh}=vw'/(1+|w'|^2),\\
 dV_{\mathbf g}=\sqrt Q\,d\tau\,dz=n\,d\tau\,d\mu_g,\qquad
 d\mu_g=\sqrt{1+|w'|^2}\,dz .
 \end{gathered}
$$
$T$ is future directed for both traversals. On the side put
$\rho=|z-z_*|$, $\nu=d_z\rho$, $c_\nu=|\nabla\rho|_g$,
$N=-\epsilon\nabla\rho/c_\nu$ and complete $(T,N)$ with a
$g$-orthonormal tangent pair $e_A$ to the spheres. Use
$L=T+N$, $\underline L=T-N$. With $dS$ Euclidean sphere measure
and $\gamma$ the induced section metric,
$\sqrt Q\,dS=n c_\nu^{-1}d\mu_\gamma$ by spatial coarea.
For $u_\epsilon=-\tau-\epsilon\rho$,
$$
 \begin{aligned}
 Hdu_\epsilon&=\sigma T+c_\nu N,\qquad
 \sigma=-T(u_\epsilon)=(1-\epsilon\nu(\beta_{\rm sh}))/n>0,\\
 p_{\mathbf g}(du_\epsilon)&=c_\nu^2-\sigma^2
 =-Q^{-1}(-v+\epsilon w'\cdot\nu)^2\le0 .
 \end{aligned}                                                     \tag{2}
$$
Indeed $|\beta_{\rm sh}|<1$ by timelikeness. The side is a
Minkowski null sheet. For the graph $L$ is a null proxy, with
$Hdu_\epsilon=\sigma L$ and $b=\sigma^{-1}$ where the defect
vanishes. In absolute coarea measure
$dV_{\mathbf g}=n c_\nu^{-1}d\tau\,d\mu_\gamma\,du_\epsilon$.

Let $G=d_XW$. Harmonic coordinates on the first graph and the
equation on the second give
$$
 \square_{\mathbf g}W=(H-H^1)^{\alpha\beta}
          \partial_{\alpha\beta}\phi^1=:\mathcal F,\qquad
 H^1=(m+P^1\otimes P^1)^{-1}.
$$
On bounded slopes with positive uniform margin,
$|H-H^1|\lesssim |G|$ directly by the inverse matrix difference
identity. A line segment joining the slopes can leave the timelike
set. For $S=G\otimes G-\tfrac12\mathbf g H(G,G)$ use
$\mathfrak j^\alpha=-S^\alpha{}_\beta T^\beta$ and
$(D,V)=2\sqrt Q(\mathfrak j^\tau,\mathfrak j^{\rm sp})$. With
$h=G(T)$, $y_i=G(E_i)$ for any orthonormal spatial frame and
$k_{ij}=-\mathbf g(\mathbf D_{E_i}T,E_j)$, one obtains
$$
 \begin{aligned}
 2\mathfrak j&=(h^2+|y|^2)T-2h y_i E_i,\qquad
 D\,dz=(h^2+|y|^2)\,d\mu_g,\\
 \frac{\partial_\tau D+\partial_i V^i}{2\sqrt Q}
 &=-\mathcal F G(T)-S^{\alpha\beta}\mathbf D_\alpha T_\beta\\
 &=-\mathcal F h+h y_i E_i(\log n)
     +k_{ij}\left(y_i y_j+\tfrac12\delta_{ij}(h^2-|y|^2)\right).
 \end{aligned}                                                     \tag{3}
$$
Indeed $dG=0$, $\mathbf D^\alpha S_{\alpha\beta}=\mathcal F G_\beta$,
and $T^\flat=-n\,d\tau$ gives $\mathbf D_TT=\nabla\log n$.
In spatial coordinates $k_{ij}=-n\mathbf\Gamma^0_{ij}
=n v Q^{-1}\partial_iP^0_j$. Thus $D\simeq|G|^2$ and the absolute
density divergence is at most
$C(|\partial_XP^0|+|\partial_XP^1|)D$ with bounds from this compact
cone. These coefficients are used only for zero initial difference.

Integrating on the moving balls gives, with times evaluated at
$\tau_0+\epsilon s$,
$$
 \begin{aligned}
 \int_{B_{R-d_*}}D(\tau)\,dz
 +\int_0^{d_*}\int_{\partial B_{R-s}}(D+\epsilon V\cdot\nu)\,dS\,ds
 &=\int_{B_R}D(\tau_0)\,dz\\
 &\quad+\epsilon\int_0^{d_*}\int_{B_{R-s}}
           (\partial_\tau D+\partial_iV^i)\,dz\,ds .
 \end{aligned}                                                     \tag{4}
$$
By (2)–(3) the side density is exactly
$$
 D+\epsilon V\cdot\nu=\sqrt Q\left[
 \frac{\sigma+c_\nu}{2}|G(L)|^2+
 \sigma\sum_A |G(e_A)|^2+
 \frac{-p_{\mathbf g}(du_\epsilon)}{2(\sigma+c_\nu)}
                   |G(\underline L)|^2\right].                     \tag{5}
$$
A positive defect would cost the last square with coefficient
$p_{\mathbf g}/(2(\sigma+c_\nu))$ inside the brackets. Here there
is no negative part. At zero defect the controlled squares are
precisely the $L,e_A$ rows with measure $n\,ds\,d\mu_\gamma$.
Equivalently $\mathfrak j$ is future causal or zero by (3), so
$m(\mathfrak j,\mathfrak j)\le0$ also proves the speed-one sign.

Gronwall in (4) proves equality of slopes throughout the shrinking
cone if they agree on $B_R$ initially. The heights then differ by
the same single constant throughout, by integration at fixed $z$.
This step uses no uniform Lipschitz estimate.

## 2. A compatible extension

For a centered ball $B_S$ in rescaled variables, $S\ge1$, take smooth
data $U=(a,\partial h_0)$ defined also just outside it. Extend the
scalar $a$ and the scalar $h_0-(h_0)_{B_S}$, where the subtracted
constant is the ball mean. Denote the pair consisting of the first
extension and the spatial gradient of the second by $\mathcal E_SU$.
There is a linear construction with
$$
 \|\mathcal E_SU\|_2\lesssim\|U\|_{L^2(B_S)},\qquad
 \|\mathcal E_SU\|_{H^2}
       \lesssim\sum_{k=0}^2\|\partial^k U\|_{L^2(B_S)}.             \tag{6}
$$
Use the same scalar rule for both entries. At $\rho=S+\eta$, $\eta>0$,
on each ray extend a scalar $f$ by
$$
 \psi(\eta/S)\sum_{j=1}^3 b_j f((S-j\eta)\omega),\qquad
 (b_1,b_2,b_3)=(6,-8,3),\qquad \omega=z/|z| ,
$$
where $\psi$ equals one near zero and vanishes for $\eta/S\ge1/8$.
The moments $\sum b_j(-j)^k=1$ for $0\le k\le2$ match all jets
through order two at the sphere, including the mixed derivatives.
Thus the third scalar derivatives introduce no surface measure.
The radial maps on this shell have Jacobians bounded above and
away from zero, with derivative of order $k\ge1$ bounded by
$C_kS^{1-k}$. The $m$th derivative in the shell costs at most
$C_m\sum_{k\le m} S^{k-m}\|\partial^kf\|_{L^2(B_S)}$.
In the height row use $m=1,2,3$ and Poincaré to bound the
undifferentiated mean-free scalar by $CS\|\partial h_0\|_2$.
This proves (6), also for an affine scalar.

On globally defined compatible inputs,
$$
 \|\mathcal E_SU\|_{H^r}\lesssim\|U\|_{H^r},
 \qquad 5/3\le r\le7/4.                                          \tag{7}
$$
In fact apply (6) to spatial $P_lU$ using a primitive of its spatial
row. For output $P_j$, including both ball indices,
$$
 \mu_j^r\|P_j\mathcal E_S(P_lU)\|_2
 \lesssim \min(2^{r(j-l)},2^{-(2-r)(j-l)})
                  \mu_l^r\|P_lU\|_2 .
$$
Sum in $l$ then take $\ell^2_j$ on this slice. The kernel is
uniformly summable. Finite overlap and the $L^2$ estimate identify
the limit. No bound on the low height frequencies is involved.

To obtain smooth data for §13, retain the actual scalar in an
outer collar $0\le\eta\le\delta$ and smoothly blend to the reflected
one by $2\delta$, with cutoff derivatives $O_k(\delta^{-k})$.
Difference derivatives through order $k\le3$ there cost
$O_{\rm data,S}(\delta^{3-k})$ by the matching jets, so the modified
pairs converge to the reflected pairs in $H^2$ as $\delta\downarrow0$.
For two inputs use one collar width. The difference of the two
extensions tends to $\mathcal E_S(U^1-U^0)$ in $L^2$, with exact agreement on
$B_S$ throughout. Hence we can allow arbitrarily small additive
errors in (6)–(7) when choosing the smooth extensions. There is no
uniform demand on their higher norms.

## 3. Freezing a common plane on one step

The chart of article §2 acts on slope traces by a constant invertible
matrix and a spatial affine change with bounded determinant and
inverse. Its $H^r$ equivalence is uniform by Fourier transformation.
In particular $0<n_{p^i}\le1$ and Proposition 32 on the two halves
gives smooth physical solutions for $|\tau|\le1$, with
$$
 \sup_{\tau,i}\|P^i(\tau)-p^i\|_{H^r}\le C_0 c\sqrt\Delta,
 \qquad Q(P^i)\ge3Q_{p^i}/4 .                                    \tag{8}
$$
Here the $X_r$ bound implies the ordinary supremum by bounded
overlap. Set $e=c\sqrt\Delta$. Treat first $0<d_*\le1$.
Rescale about the actual new face by
$$
 \lambda=\min(R,1),\quad S=R/\lambda,\quad
 \Phi^i(s,y)=\lambda^{-1}\phi^i(\tau_0+\lambda s,z_*+\lambda y),
 \qquad A=\lambda^{-3/2}\|d_XW(\tau_0)\|_{L^2(B_R)} .
$$
The rescaled slopes are unchanged in value, the equation gains
only a common factor $\lambda$ and $d_*/\lambda\le1$.
On $B_S$ the $L^2$ norms of $d\Phi^i-p^i$ at every available face
are $O(e)$, by (8) for $\lambda=1$ and by $H^{5/3}\subset L^\infty$
for $\lambda<1$, $S=1$. Thus
$$
 |B_S|^{1/2}|p^1-p^0|\le A+Ce .
$$
For $A\ge e$ the triangle inequality at the final face gives the
desired scaled estimate immediately. For $A=0$ use §1 above.

Suppose $0<A<e$. Take both traces relative to $p=p^0$,
$$
 U^i=d\Phi^i(0)-p,\qquad h_0^i(y)=\Phi^i(0,y)-p'\cdot y .
$$
Then $\|\mathcal E_SU^i\|_{H^r}\lesssim e$. The constant plane
difference costs $O(S^{3/2}|p^1-p^0|)$ by (6). For the perturbations
use (7) when $\lambda=1$. When $\lambda<1$, split each physical
perturbation $w=P^i(\tau_0)-p^i$ at frequency $\lambda^{-1}$
by the smooth profile of §1 of the article. The low part after
scaling has derivatives of orders $0,1,2$ bounded in $L^\infty$
by $C\|w\|_\infty$ by kernel scaling. Use (6) on $B_1$. For the
high part,
$$
 \|w_{\rm hi}(z_*+\lambda\,\cdot)\|_{H^r}
       \lesssim\lambda^{r-3/2}\|w\|_{H^r}
$$
by its support and the Fourier change of variables, so use (7).
Both parts retain spatial compatibility.

Use the smooth collar with errors below $\min(e,A)/4$ per trace.
We obtain smooth global pairs $\widetilde U^i=(\widetilde a^i,
\partial_y\widetilde h^i)$ equal to $U^i$ on $B_S$ and satisfying
$$
 \|\widetilde U^i\|_{H^r}\le C_1 e,\qquad
 \|\widetilde U^1-\widetilde U^0\|_2\le C_1 A .
$$
In the common chart $(t,x)=C_p(s,y)$ the perturbation data are
$$
 q_*^i(x)=C_p^{-T}\widetilde U^i(D_p^{-1}x),\qquad
 F_0^i(x)=\widetilde h^i(D_p^{-1}x),\qquad
 F_1^i=n_p^{-1}
 (\widetilde a^i-\beta_p\cdot\partial_y\widetilde h^i)\circ D_p^{-1}.
$$
Thus $q_*^i=(F_1^i,\partial_x F_0^i)$. Restore the subtracted
means as additive constants in the physical heights. Choose $c$
once so the original chart bound and the bound $C_2 C_1 e$ after
extension and chart change are at most half the smaller permitted
trace size from Propositions 32 and 36. Here $C_1$ already includes
$C_0$ from (8). No time step changes this reserve.

Those propositions applied in the common chart, then pulled back,
give the two smooth solutions $\widetilde\Phi^i$ for $|s|\le1$ with
$$
 \sup_{|s|\le1}\|d(\widetilde\Phi^1-\widetilde\Phi^0)(s)\|_2
 \lesssim A .
$$
Indeed $t=n_ps$, and the spatial translation by the shift changes
neither the $L^2$ cost nor the time slice. Apply §1 above separately
to each $\widetilde\Phi^i,\Phi^i$ on the physical rescaled cone
$|y|\le S-|s|$ up to $s=(\tau-\tau_0)/\lambda$. This gives the first
line of (1) after restoring $\lambda^{3/2}$.

For $1<d_*\le2$ use the midpoint, first shrinking by $d_*/2$ and
then starting from the resulting radius and the actual original
solutions there. Both steps have length at most one and positive
final radius. Bound (8) is available on each new face even across
zero. Finally apply the slope bound at each intermediate time on
the fixed final ball and integrate $\partial_\tau W$ in $d\tau$.
This gives the second line including $d_*=0$.

## 4. Checks and limitation

- On the horizontal graph $u=z\cdot\omega-\tau$ gives $L'=L=
  \partial_\tau+\omega\cdot\partial_z$, $n=b=1$. On the cone choose
  $\omega=-\epsilon\nu$ at the test point. Formula (5) gives the
  incoming derivative for forward shrinking balls and the outgoing
  one for backward shrinking balls. On the plane $P=(2,2,0,0)$,
  $Q=1$, $H^{11}=-3$. The physical spatial block of the §13
  symmetrizer fails positivity. For $\nu=dz^1$ the two defects in
  (2) are $0,-16$ in the order $\epsilon=+1,-1$.
- At a nontrivial null jet take $\phi^0=f(z^1-\tau)$,
  $\phi^1=h_1(z^1+\tau)$ with $f'f''h_1''\ne0$. Both are exact,
  with $Q=1$ and rank-one null Hessians. Here
  $\mathcal F=-4(f')^2h_1''$, $k_{11}=-n f'f''$ on graph zero.
  At $\nu=dz^1$, $\epsilon=-1$ gives zero defect while
  $\epsilon=+1$ gives $-4(f')^2$. These are local tests. To realize
  the jets on a small physical cone, multiply the two scalar traces
  and velocities by a cutoff equal to one on its base, then reduce
  both amplitudes for (8) at plane zero. Exact agreement follows
  from (4).
- A smooth compactly supported scalar bump of radius $\rho\le1$
  and height $e\rho^{r-1/2}$ has gradient of $H^r$ size $O(e)$
  and $L^2$ size $O(e\rho^r)$. On the unit rescaled ball its slope
  size is $O(e\rho^{r-3/2})$. The summable kernel in (7) permits
  arbitrarily many distinct bands. At the opposite extreme an
  affine difference on $B_S$ costs $|B_S|^{1/2}|p^1-p^0|$.
  Dropping that factor before extension would lose uniformity.

This proves (1) for smooth data. For two limits of smooth sequences
with the same uniform hypotheses, convergence of slopes in
$C_\tau L^2_{\rm loc}$ suffices to pass both lines by taking
height increments through time integration. The planes can differ
between the two sequences. This passage requires the stated
convergence. For an arbitrary competitor, the first unsupported
step in applying (3) directly would be an integrable bound for
$\|\partial_XP^i\|_{L^\infty_z}$ from the competitor norm.
The argument leaves rough comparison to the later short-time
analysis. This note contains self-checks only. Fresh review of
the integrated section belongs to the coordinator.
