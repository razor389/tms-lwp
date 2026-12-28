# L22-02 · Wave forcing on the exact graph

25 December 2026 · [Card](L22.md) · [Conventions](../notes/notation.md)

Both bounds of (L22.3) hold. In fact the principal and wave
operators below satisfy separately
$$
 \|\mathscr P_t\|_{2\to2}\lesssim_\vartheta
                 \lambda\Lambda^2/M^2,\qquad
 \|\mathscr W_t\|_{2\to2}\lesssim_\vartheta K+\Lambda R/M .
 \tag{1}
$$
There is no extra term $E^6\Lambda/M$ in (1). The second
bound uses the anchor and the graph equation over the interval.
The simpler proof through (5) already suffices for the card.
The argument through (9) removes the extra term in the **sum**
of the two bounds. The separate wave estimate uses (10)–(17).
An isolated estimate with just $\Lambda R/M$ fails on every
plane. With zero coarse Hessian of the optical function at launch,
the time tilt itself can still defeat that estimate if
$\ell_0\ne0$. These are operator tests with the actual phase.

## Setting and signs

Use the slice-preserving plane chart $y=C_pX=(t,x)$,
$|p|\le A_1$, $Q_p\ge q_1>0$, $\ell=C_p^{-T}p$.
Take a given smooth exact graph with perturbation slope
$q=dF\in C(J,H^\infty)$ on the closed interval $0<|J|\le1$,
$2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$,
$E=\sup_J\|q\|_{H^{1+\gamma}}$. For the upward graph normal
and small covectors $v$ use
$$
 \begin{gathered}
 \mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v,\quad
 H_v=\mathbf g_v^{-1},\quad U_v=H_v(\ell+v),\quad
 a_v=Q(p+C_p^T v)^{-1/2},\quad \varrho_v=a_0/a_v,\\
 T_v=-n_vH_vdt,\quad n_v^{-2}=-H_v^{00},\quad
 \partial_t=n_vT_v+\beta_v,\quad
 dV_{\mathbf g_v}=\varrho_v\,dt\,dx=n_v\,dt\,d\mu_{g_v}.
 \end{gathered}
$$
At $v=q$ omit the subscript on the metric, connection, lapse
and slice normal. Here $Q(p+C_p^Tq),Q(p+C_p^Tv)\ge Q_p/2$,
$n_v,\varrho_v=1+O(E)$ and $\beta_v=O(E)$ for the slopes used
below. On the exact graph $\Theta=a_q\partial q$,
$\square_{\mathbf g}=H_q^{\alpha\beta}\partial_{\alpha\beta}$
and $\square_{\mathbf g}F=0$. For energy use the L13 orthonormal
frame $e$, $e_0$ future, $\|\mathbf D e(t)\|_\infty\lesssim B(t)^2$,
$B^2=\sum_l\mu_l\|P_l q\|_\infty^2$.

Use the spatial blocks of the card including $\mu_0=1$,
$I\subseteq J$ closed, $d=|I|>0$, $M=2^k\ge1$,
$\lambda=2^j\ge\max(2,M)$, $P_M=1+Md$, $MP_M\le C_0\lambda$.
Put
$$
 \begin{aligned}
 A&=\mathsf S_kF,\quad v=dA,\quad h=F-A,\quad
 \Lambda=\sum_l\min(M,\mu_l)\|P_l q\|_\infty,\qquad
 \mathcal J=\int_I\Lambda^2/M\,dt,\quad D=\sqrt{Md\mathcal J},\\
 K&=\Lambda(t_*)+M\mathcal J,\qquad R=\Lambda+K,\qquad
 d\Lambda(t_*)^2\le2M\mathcal J .
 \end{aligned}
$$
Take $E,D$ small. Retain the same interior anchor $t_*$ and
constants on restrictions. The aperture is
$\min(1,(\lambda d)^{-1/2})$, the transverse radius
$\max(\lambda^{-1},\sqrt{d/\lambda})\lesssim M^{-1}$.
We use the whole sphere in one estimate on $I$ with positive
norms in $dt,dx$, unitary Fourier transform and
$d\xi=\rho^2d\rho\,d\omega$. Constants allow the plane bounds,
cutoffs, $C_0$, annuli, profiles and fixed derivative counts.
They are independent of higher graph norms, times through the
faces, signs, $M,\lambda,\gamma$ and the anchor.

Use L20's future optical function of $\mathbf g_v$ with
$u(t_*)=x\cdot\omega$, $V=L'_v=H_vdu$ affine,
$b_v^{-1}=-T_vu$, $L_v=b_vV=T_v+N_v$, $N_v$ along the slice
gradient, $\underline L_v=T_v-N_v$ and $e_A$ orthonormal on
sections. Then $b_v=1+O(E+D)$,
$dV_{\mathbf g_v}=n_v b_v\,dt\,du\,d\mu_{\gamma_{AB}}$.
Write $S=(\mathbf D^v)^2u$, $c=(\ell+v)(V)$,
$\widetilde u=u+hc$. No null normalization is applied to
$d\widetilde u$. For $\omega=\epsilon\xi/\rho$, $\rho=|\xi|$,
use $\Phi_\epsilon=\epsilon\rho\,\widetilde u$,
$T_\epsilon$ the column of L21 with this phase and
$\vartheta_\lambda=\vartheta(\xi/\lambda)$ as in (L22.1).
The input is $f=(f_+,f_-)\in L^2_\xi\oplus L^2_\xi$.

## Two signed errors

Let $\mathcal E_v$ be the coarse tangent injection and $Z$ the
upward unit vertical. Then
$\mathcal E_q=\mathcal E_v+Z\otimes dh$ and
$Z=\mathcal E_q U_q+a_q\nu_q$ by L13.
The ambient null vector $\mathcal E_vV$ equals
$\mathcal E_q(V-(Vh)U_q)-a_q(Vh)\nu_q$. Its dual pulls back
to $du+c\,dh$ on the true graph. Thus
$$
 H_q(du+c\,dh)=V-(Vh)U_q,\qquad
 H_q(du+c\,dh,du+c\,dh)=-a_q^2(Vh)^2 .
$$
Also $S(V,\cdot)=0$ by eikonality and
$dc=S(\cdot,U_v)+a_v^2\partial^2 A(\cdot,V)$ by L20.
Contract before taking absolute values. With
$A_{\alpha\beta}=\partial_{\alpha\beta}A$ one obtains
$$
 \begin{aligned}
 \mathcal P&=H_q(d\widetilde u,d\widetilde u)\\
 &=-a_q^2(Vh)^2+2h a_v^2 A_{VV}
       -2h(Vh)dc(U_q)+h^2 H_q(dc,dc),\\
 \mathcal W&=\square_{\mathbf g}\widetilde u
 =H_q^{\alpha\beta}
   (S_{\alpha\beta}+2\partial_\alpha h\,\partial_\beta c+
                                      h\partial_{\alpha\beta}c).
 \end{aligned}                                                     \tag{2}
$$
Indeed $\partial^2u=S+c\,\partial^2A$, so the omitted Hessian
is $c\,\partial^2F$ with zero true trace. No trace condition
on $\partial^2 A$ enters. In the coarse null frame
$dc(V)=a_v^2 b_v^{-2}A_{L_v L_v}$ and
$\operatorname{tr}_{\mathbf g_v}S=\sum_A S_{AA}$, since
$S_{L_v\underline L_v}=0$. The true trace in (2) keeps
$(H_q-H_v)^{\alpha\beta}S_{\alpha\beta}$ as well.

Local differentiation is valid since $\vartheta_\lambda
f_\epsilon\in L^1_\xi$ on a compact annulus. For
$\psi_f=\lambda^{-1}\sum_\epsilon T_\epsilon[\vartheta_\lambda]f_\epsilon$,
$$
 \begin{aligned}
 \square_{\mathbf g}\psi_f&=\mathscr P_t f+\mathscr W_t f,\\
 \mathscr P_t f&=\sum_\epsilon T_\epsilon[
                      -\vartheta_\lambda(\rho^2/\lambda)\mathcal P]f_\epsilon,
 &\mathscr W_t f&=\sum_\epsilon T_\epsilon[
          \mathrm i\epsilon\vartheta_\lambda(\rho/\lambda)\mathcal W]f_\epsilon .
 \end{aligned}                                                     \tag{3}
$$
The amplitude has zero spacetime derivatives. The terms
$\lambda^{-1}(2\mathrm iH_q(d\Phi_\epsilon,d\sigma)+
\square_{\mathbf g}\sigma)$ for a variable amplitude $\sigma$
would have to be included separately.

For each coarse product use the sum $[\cdot]_9$ of suprema
through total order nine in $M^{-1}\partial_x,M\partial_\xi$ on
a fixed enlarged annulus. The scaled frequency derivative on a
unit-sphere field costs at most $C(MP_M/\lambda)$ times a
$P_M^{-1}$ scaled label derivative of its normalized extension.
This follows by the chain rule at $\eta=\epsilon\xi/\lambda$,
where $|\eta|$ is bounded above and below. Derivatives of
$\rho/\lambda,\vartheta_\lambda$ obey constant bounds.
L20, eq:ray-mixed and eq:ray-c, give
$$
 \begin{aligned}
 [V]_9+[c]_9+[a_v^2]_9&\lesssim1,\quad
 [A_{\alpha\beta}]_9\lesssim\Lambda,\quad
 [S]_9\lesssim K,\quad [dc]_9\lesssim R,\\
 [\partial_{\alpha\beta}c-
    \delta_{\alpha0}\delta_{\beta0}a_v^2 V^0 A_{ttt}]_9
 &\lesssim MR .
 \end{aligned}                                                     \tag{4}
$$
In the last line $\partial_t S$ follows from transport and a
scaled spatial derivative, costing $MK+R^2$. Spatial third
derivatives and all mixed thirds of $A$ cost $M\Lambda$.
Each coefficient product follows by Leibniz since $R/M\lesssim1$.
These bounds concern the amplitudes before any rough substitution.

Put $H_q,U_q,a_q,h,dh$ and $A_{ttt}$ outside each oscillatory
integral, contracting indices as finite sums. By L21,
eq:ft-bounds, the operator cost of each remaining column is
bounded by its order-nine seminorm. There is no spatial output
cutoff. In the order of (2) the costs before the factors
$\rho^2/\lambda,\rho/\lambda$ are
$$
 \begin{array}{c|cccc}
 \mathcal P & \Lambda^2/M^2 & \Lambda^2/M^2 &
                   \Lambda^2 R/M^3 & \Lambda^2R^2/M^4\\
 \mathcal W & K & \Lambda R/M & \Lambda R/M &
                          \|h\|_\infty\|A_{ttt}\|_\infty .
 \end{array}
$$
Here $M^2\|h\|_\infty+M\|dh\|_\infty\lesssim\Lambda$.
Using L20, eq:ray-sharp, and Cauchy–Schwarz in the two signs gives
$$
 \|\mathscr P_t\|\lesssim_\vartheta \lambda\Lambda^2/M^2,\qquad
 \|\mathscr W_t\|\lesssim_\vartheta
 K+\Lambda R/M+E^6\Lambda/M.                                      \tag{5}
$$
Integration uses $dK+\int_I\Lambda\lesssim D$ and
$\int_I R^2\lesssim M\mathcal J$ from L20. This proves (L22.3)
with $L^1_I L^2_x$ in this order. All errors are strongly measurable
by restricting to balls, using local continuity there and exhausting
space. No small $(\lambda/M)\mathcal J$ enters the bounds.
Using $|dc|\lesssim R$ directly on $dc(V)$ loses
$\lambda\Lambda K/M^2$ pointwise. Expanding the exponential in
$\lambda h$ is also unjustified.

At $q=0$ both errors vanish and
$\Phi_\epsilon=x\cdot\xi-\epsilon(t-t_*)\rho$. For a local
parallel check on any plane take $A=A(z),h=h(z)$,
$z=x\cdot\omega-t$, $\mathfrak l=m^{-1}dz$. Then $dz$ is null
for both inverses, $u=z+t_*$ and
$V=\mathfrak l/(1+\ell(\mathfrak l)A')$ by direct multiplication.
Thus $c=\ell(V)$ depends only on $z$ and both rows vanish even
for nonzero second derivatives. This checks the local identities,
without a spatial integrability claim.

## Removing the extra term in the sum

We first refine the time estimate and give a short proof for the
full forcing. Write $e^2_{\rm tail}=\sum_{l>k}\mu_l^{2+2\gamma}
\|P_lq\|_2^2$ at the given time and put
$$
 B_*=
 |\ell_0|^{(1+\gamma)/(1-\gamma)}
 e_{\rm tail}^{2/(1-\gamma)}
 M^{(2-3\gamma)/(1-\gamma)}
 \lesssim E^6 .
$$
This symbol is independent of the mass density $B^2$.
For every $X\ge M$, the proof of L20, eq:ray-time through
eq:ray-min, gives
$$
 M^{-1}\|A_{ttt}\|_\infty
 \lesssim\Lambda+
 |\ell_0|\left(M^{-1/2}e_{\rm tail}\Lambda X^{1-\gamma}
                  +M^2e_{\rm tail}^2 X^{-2\gamma}\right).
$$
Indeed all but the quadratic time tilt cost $CM\Lambda$ before
division. When the smaller differentiated input has scale
$\le X$ sum it in supremum up to the larger scale $\mu>M$,
at cost $C\min(X,\mu)\Lambda/M$. Use $L^2$ on that larger
derivative and on the output kernel. Above $X$ on both inputs
use two $L^2$ norms and the $L^\infty$ kernel. This includes
return to the ball. For $B_*>0$ put
$X_*=(\sqrt M/(|\ell_0|e_{\rm tail}))^{1/(1-\gamma)}$.
At $X_*$ the last two costs are $\Lambda,B_*$.
For $0<\Lambda<B_*$ multiply $X_*$ by
$(B_*/\Lambda)^{1/(1+\gamma)}$. Both costs become
$\Lambda^{2\gamma/(1+\gamma)}B_*^{(1-\gamma)/(1+\gamma)}
\le\sqrt{\Lambda B_*}$. Including zero cases,
$$
 M^{-1}\|A_{ttt}\|_\infty
 \lesssim \Lambda+\min(B_*,\sqrt{B_*\Lambda}) .                  \tag{6}
$$

Use $\partial_\alpha(\varrho_q H_q q)^\alpha=0$ and
$\mathfrak b(q)=m^{-1}q-\varrho_q H_q q=O(|q|^2)$.
Hence $\square_m F=\partial_\alpha\mathfrak b^\alpha(q)$.
For $L=2^l\ge M$ and $\mathsf P=\mathsf S_l-\mathsf S_k$,
$$
 \|\mathsf P\mathfrak b(q)\|_\infty\lesssim\Lambda^2/M .
$$
Indeed $\|q-v\|_\infty\lesssim\Lambda/M$,
$\|q\|_\infty+\|v\|_\infty\lesssim\Lambda$ and
$\|\partial_x\mathfrak b(v)\|_\infty\lesssim\Lambda^2$.
Use the first absolute moment of the mean-zero kernel on
$\mathfrak b(v)$. Put $d_1=d+M^{-1}$.
The three-dimensional flat propagators are
$$
 \mathcal S(r)f=r\int_{\mathbb S^2} f(\cdot+r\omega)
                     \,\frac{d\omega}{4\pi},\qquad
 \mathcal C(r)=\partial_r\mathcal S(r).
$$
Fourier transformation gives $\sin(r|D_x|)/|D_x|$ and
$\cos(r|D_x|)$. At spatial support $\lesssim L$ the
$L^\infty$ costs are respectively $|r|$ and $C(1+L|r|)$.
With $r=t-t_*$ the signed identity is
$$
 F(t)=\mathcal C(r)F_*+
 \mathcal S(r)(q_{{\rm t},*}+\mathfrak b^0_*)-
 \int_{t_*}^t
  \left(\mathcal C(t-\tau)\mathfrak b^0+
   \mathcal S(t-\tau)\partial_i\mathfrak b^i\right)(\tau)\,d\tau .
 \tag{7}
$$
The time divergence was integrated by parts and $\mathcal S(0)=0$.
Use (7) after applying $\mathsf P$. The first term costs
$\|\mathsf PF_*\|_\infty+d\|\partial_x \mathsf PF_*\|_\infty
\lesssim d_1 K/M$
by annular inversion. The velocity costs $CdK/M$ and the
initial nonlinear correction costs at most $Cd K/M$ using
$\mathfrak b=O(q^2)$ and $\|q_*\|_\infty\lesssim E$ for one
factor in the same kernel estimate. The integral costs
$C(1+Ld)K/M$. Finally
$\|(1-\mathsf S_l)F(t)\|_\infty\lesssim\Lambda/(LM)$.
Consequently
$$
 \|h(t)\|_\infty\lesssim
 M^{-1}\left(d_1K+\mathbf1_{\{L>M\}}(1+Ld)K+\Lambda/L\right)
 \lesssim M^{-1}\left(K+\sqrt{d_1K\Lambda}\right) .                \tag{8}
$$
In the last bound choose $L$ just above
$\sqrt{\Lambda/(d_1 K)}$ if it exceeds $M$. Otherwise take
$L=M$, so $\mathsf P=0$ and use the tail alone. If $K=0$ the graph
slope vanishes throughout $I$.

Multiply the first cost of (6) by $M\|h\|_\infty\lesssim\Lambda/M$
and its extra cost by (8). This gives
$$
 \|h\|_\infty\|A_{ttt}\|_\infty
 \lesssim \Lambda^2/M+B_* K+
                 \sqrt{B_* d_1 K}\,\Lambda
 \lesssim K+\lambda\Lambda^2/M^2 .                                \tag{9}
$$
Here $M^2d_1\le C_0\lambda$. This proves removal of the extra
term in the full right side by an elementary flat calculation.
Bounding the middle expression of (9) just by
$K+\Lambda^2/M$ fails numerically. For example at
$K=\Lambda^2/M$ the ratio from the mixed term alone is
$\sqrt{B_*Md_1}/2$, unbounded for fixed positive $B_*,d$
as $M$ increases. This is only a test of the numerical estimate.

## Removing the extra term from the wave operator alone

We prove the following stronger height estimate when $0<K\le c_*/M$
for a fixed sufficiently small $c_*>0$,
$$
 M\|h(t)\|_\infty\lesssim K+\sqrt{K\Lambda(t)/M} .                \tag{10}
$$
Only this range is needed. For $K>c_*/M$, (5) suffices since
$\Lambda/M\lesssim_{c_*} K+\Lambda^2/M$.

### A low frequency estimate starting at the anchor

Write $Q_\infty(t)=\|q(t)\|_\infty$, $V_\infty(t)=\|v(t)\|_\infty$.
These are positive spatial norms. We claim
$$
 \|Q_\infty\|_{L^2_I}\lesssim K+\sqrt K/M,\qquad
 \|V_\infty\|_{L^\infty_I}\lesssim\sqrt K,\qquad
 \int_I V_\infty^2\Lambda\lesssim K/M .                           \tag{11}
$$
For the first bound let $X$ denote the $L^2$ norm of
$Q_\infty$ on a segment from $t_*$ in either direction.
For a dyadic $1\le L\le M$ the tail above $L$ costs
$C\sqrt K/L$ since $\int_I\Lambda^2\le K$. Use (7) in the
equivalent first-order system for
$Y=(q_{\rm t}+\mathfrak b^0,q_{\rm sp})$,
$$
 \partial_tY=(\operatorname{div}_xY_{\rm sp},\partial_xY_0)
             -(\partial_i\mathfrak b^i,\partial_x\mathfrak b^0).
$$
The homogeneous group on a block at frequency $\mu$ has
$L^\infty$ cost $C(1+\mu |r|)$. Indeed the spatial block is
$I+(\mathcal C(r)-1)\xi\xi^T/|\xi|^2$ in Fourier variables,
the time block is $\mathcal C(r)$ and the mixed blocks use
$\partial_x\mathcal S(r)$. The projection has a smooth
enlarged annular cutoff here. On the ball the full matrix
is smooth with uniformly bounded derivatives on compact
frequency sets for $|r|\le1$ by the matrix exponential.
Four integrations by parts bound the ball kernel in $L^1$.

Sum $\mu\le L$ before the time norm. The data $q_*$ cost
$C K$, the $\mathfrak b^0_*$ term costs $CL K^2$ and the
integrated source costs $C L^2 X^2$ by Bernstein and geometric
summation. On the output subtract the single low cutoff of
$\mathfrak b^0$ at cost $C E X$. Absorb it and use $LK\le c_*$
to obtain $X\le C(K+\sqrt K/L)+C L^2X^2$.
Choose $L$ the largest dyadic at most $\min(M,\theta/\sqrt K)$
for fixed small $\theta$, then $c_*\le\theta^2$. Since
$L^2(K+\sqrt K/L)\le\theta^2+\theta$, the bootstrap
$X\le 2C(K+\sqrt K/L)$ improves to $3C(K+\sqrt K/L)/2$ for
small $\theta$. Continuity from zero on both segments proves
the first assertion. The second follows by integrating
$\|\partial_t v\|_\infty\lesssim\Lambda$ from the anchor.
Finally use $\|V_\infty\|_{L^2_I}\lesssim\|Q_\infty\|_{L^2_I}$
and Cauchy–Schwarz to bound the last integral by
$C K(K+\sqrt K/M)\lesssim K/M$.

### A fundamental solution evaluated on the original slices

The quadratic part of the graph flux in (7) is too large for
the preceding flat proof of (10). Define the four scalar functions
$Z^\alpha(y)=y^\alpha+r^\alpha F(y)$, $r=m^{-1}\ell$, and matrices
$$
 J_Z=I+r\otimes q,\qquad j=\det J_Z=1+r\cdot q,\qquad
 \check{\mathbf g}=J_Z^T m J_Z,\qquad \check H=\check{\mathbf g}^{-1}.
$$
We use these functions to build a kernel in $(t,x)$.
All traces, projections, source integrals and estimates below
use the original time variable. In particular no data or norm
on $Z^0=\mathrm{const}$ is needed. Since $1-m(r,r)=a_0^2$,
$\mathbf g=\check{\mathbf g}+a_0^2 q\otimes q$. The rank-one
inverse and determinant formulas give
$$
 \varrho_q H_q q=\frac{j\check H q}
              {\sqrt{1+a_0^2\check H(q,q)}},\qquad
 \mathfrak c(q)=j\check H q-\varrho_q H_q q=O(|q|^3).
$$
The smooth coefficient $\mathfrak c$ has first derivative
$O(|q|^2)$. Split the flux as
$$
 \begin{aligned}
 \mathfrak r&=\mathfrak c(q)-\mathfrak c(v),\qquad
 \mathfrak a=j\check H q-\mathfrak r,\qquad
 \partial_\alpha\mathfrak a^\alpha=
                     \partial_\alpha\mathfrak c^\alpha(v),\\
 \int_I\|\mathfrak r\|_\infty\,dt&\lesssim K/M^2,\qquad
 \int_I\|\partial_\alpha\mathfrak c^\alpha(v)\|_\infty\,dt
                   \lesssim K/M .
 \end{aligned}                                                     \tag{12}
$$
Indeed the first integral costs
$C\int_I(V_\infty^2\Lambda/M+E\Lambda^2/M^2)$ by the two
tail bounds $\|q-v\|_\infty\lesssim\min(E,\Lambda/M)$.
For the second use $\|\partial v\|_\infty\lesssim\Lambda$
and (11).

For $y=(t,x)$, $y'=(s,z)$, $\sigma=\operatorname{sgn}(t-t_*)$
with $t\ne t_*$, set
$$
 l=|Z_{\rm sp}(y')-Z_{\rm sp}(y)|,\qquad
 \Psi=\sigma(Z^0(y)-Z^0(y'))-l,\qquad
 G_\sigma(y,y')=\frac{\delta_0(\Psi)}{4\pi l}.
$$
Here $\delta_0$ denotes the Dirac mass. The map $Z$ is
injective with derivative $I+O(E)$ by the slope bound, and
$\partial_{\alpha'}(j(J_Z^{-1})^\alpha{}_\beta)=0$ by symmetry
of $\partial q$. Thus the distributional identity in $y'$ is
$$
 \partial_{\alpha'}(j\check H^{\alpha\beta}
             \partial_{\beta'}G_\sigma)=-\delta_y .               \tag{13}
$$
Indeed applying the left side to a smooth function of $Z(y')$
gives $j$ times its flat wave operator by the cofactor identity.
The flat kernel has spatial Fourier multiplier
$\mathbf1_{\{\sigma\tau>0\}}\sin(|\tau||\xi|)/|\xi|$ in the
convolution convention, with $\tau=Z^0(y)-Z^0(y')$.
Its time derivative has jump one and the flat wave sign is
negative. Smooth approximation gives (13), since $j$ cancels
the Jacobian of the point mass. This also defines the kernel
at the vertex. On its support away from the vertex
$l\simeq |t-s|$, $|x-z|\lesssim |t-s|$ and $\sigma(t-s)>0$,
by the small Lipschitz error in $Z$. At fixed $s$ the spatial
map $z\mapsto Z_{\rm sp}(s,z)$ is a global diffeomorphism by
contraction. Its Jacobian $j_s=1+r_{\rm sp}\cdot q_{\rm sp}(s,z)$
is comparable to one. In polar variables
$Z_{\rm sp}(s,z)=Z_{\rm sp}(t,x)+l\omega$ one has
$$
 -\partial_l\Psi=1+\sigma r^0 w_s\cdot\omega=:a_s,\qquad
 w_s=q_{\rm sp}(s,z)/j_s,\qquad a_s=1+O(E).
$$
There is exactly one positive root for $\sigma(t-s)>0$,
by strict decrease and the sign at $l=0$. In particular
$\int G_\sigma\,dz\lesssim|t-s|$.

Use the $y'$ divergence of
$G_\sigma\mathfrak a-F j\check H d'G_\sigma$. It equals
$G_\sigma\partial_{\alpha'}\mathfrak c^\alpha(v)
    -\mathfrak r^\alpha\partial_{\alpha'}G_\sigma+F\delta_y$.
For interior $t$ integrate from the anchor through a slice
just beyond $t$ in traversal order, using positive volume
$ds\,dz$. The far face vanishes by support, the anchor has
outward conormal $-\sigma\,ds$, and there is no spatial
boundary after cutoff outside the compact cone. This gives
$$
 \begin{aligned}
 F(t,x)&=\mathfrak H(t,x)+
   \int_{[t_*,t]_*}\int
    (\mathfrak r^\alpha\partial_{\alpha'}G_\sigma
      -G_\sigma\partial_{\alpha'}\mathfrak c^\alpha(v))\,dz\,ds,\\
 \mathfrak H&=-\sigma\int_{s=t_*}
       (G_\sigma\mathfrak a^0-
               F j\check H^{0\beta}\partial_{\beta'}G_\sigma)\,dz .
 \end{aligned}                                                     \tag{14}
$$
Here $[t_*,t]_*$ is the unoriented segment. For the differentiated
kernel the integral denotes the restriction away from $s=t$
followed by a limit. A time cutoff changing on a strip of width
$\varepsilon$ at $s=t$ has derivative contribution bounded by
$C\varepsilon^{-1}\int_0^{2\varepsilon}r'\,dr'=O(\varepsilon)$
on compact smooth tests, by the preceding kernel mass. Hence
there is no further term at the vertex.

### Boundary and spatially smoothed source

The boundary in (14) has a derivative-free formula in $q_*$.
At the root for $s=t_*$, using stars for the preceding polar
variables and evaluating the data at the corresponding $z$,
$$
 \mathfrak H=\int_{\mathbb S^2}
  \left(F_*+\frac{l}{a_*}
     \left(w_*\cdot\omega-\sigma\frac{\mathfrak a_*^0}{j_*}\right)\right)
                \frac{d\omega}{4\pi}.                            \tag{15}
$$
Indeed $j\check H^{0\beta}\partial_{\beta'}$ on the flat kernel
equals $-j_s(\partial_{Z'^0}+r^0 w_s\cdot\partial_{Z'_{\rm sp}})$.
With $dz=l^2dl\,d\omega/j_s$ the $F$ term of the boundary
is $F(l a_s\delta_0'(\Psi)+\sigma r^0 w_s\cdot\omega\,\delta_0(\Psi))$
in $dl\,d\omega/(4\pi)$. Integrate
$a_s\delta_0'(\Psi)=-\partial_l\delta_0(\Psi)$ by parts, using
$\partial_l F=w_s\cdot\omega$. This gives (15). For $Z=y$
and $\mathfrak a=m^{-1}q$, it is the flat signed Kirchhoff formula.
As a local check on the sign and the Jacobian take $F=\alpha t$
on a tilted plane. Then $w_*=0$, $a_*=j_*=1$,
$j=1+r^0\alpha$, $\mathfrak a_*^0=-\alpha/j$ and
$l=j|t-t_*|$. The source terms vanish and (15) gives
$\alpha t_*+\sigma|t-t_*|\alpha=\alpha t$ in both directions.

The root and the associated $z$ are uniformly Lipschitz in $x$
by $a_*\simeq1$ and the spatial inverse bound.
The slope data obey
$\|q_*\|_\infty\le K$ and
$|q_*(z)-q_*(z')|\lesssim K(|z-z'|+M^{-1})$
by the low derivative and the tail at the anchor. The low slope
$v_*$ obeys the same bounds up to constants. Thus (15) gives
$|\mathfrak H(t,x)-\mathfrak H(t,x')|
\lesssim K(|x-x'|+M^{-1})$ since $l\lesssim1$. Any difference
of low cutoffs $\mathsf S_l-\mathsf S_k$ with $l\ge k$ applied
to $\mathfrak H$ therefore costs $CK/M$ in supremum.
The undifferentiated kernel term of (14) already costs $CK/M$
by (12).

For a low cutoff at frequency $L\ge1$ with convolution kernel
$\kappa_L$ and each fixed $s\ne t$ we use
$$
 \left\|\kappa_L *_x\int \mathfrak r^\alpha(s,z)
      \partial_{\alpha'}G_\sigma(t,\cdot,s,z)\,dz\right\|_\infty
 \lesssim (1+L|t-s|)\|\mathfrak r(s)\|_\infty .                  \tag{16}
$$
To verify this, write
$\partial_{\alpha'}G_\sigma$ as a sum of a bounded multiple
of $\delta_0(\Psi)/l^2$ and
$c_\alpha\delta_0'(\Psi)/l$ with $|c_\alpha|\lesssim1$,
$|\partial_x c_\alpha|\lesssim l^{-1}$. The first part costs
a constant after $z$ integration. For the second put
$W=\partial_x\Psi/|\partial_x\Psi|^2$.
On the cone $|\partial_x\Psi|=1+O(E)$ and
$|\partial_x W|\lesssim l^{-1}+|\partial_x q(t,x)|$ by
differentiating the unit separation vector and $J_Z$.
Use $\delta_0'(\Psi)=W\cdot\partial_x\delta_0(\Psi)$ and
integrate by parts in the spatial variable of the output
convolution. All differentiations take place off $l=0$
at fixed $s\ne t$. After the $z$ integral, for each target
point $x_0$, the cost per unit $\|\mathfrak r(s)\|_\infty$ is
at most a constant times
$$
 \|\kappa_L\|_1+|t-s|
 \left(\|\partial_x\kappa_L\|_1+
         \|\kappa_L\|_{3/2}\|\partial_x q(t)\|_3\right).
$$
Here each kernel is translated by $x_0$. Both scaled kernel
norms in parentheses cost $O(L)$ and the last graph norm is
$O(E)$ by L13, eq:frame-slope. Smooth spatial truncations
followed by exhaustion justify the integrations since the
kernels are Schwartz and $|x-z|\lesssim|t-s|$. This proves
(16) including the limit needed in (14).

For dyadic $L=2^l\ge M$ apply $\mathsf S_l-\mathsf S_k$ to
(14) and add the original spatial tail above $L$. From
(12), (15), (16),
$$
 \|h\|_\infty\lesssim K/M+(1+L)K/M^2+\Lambda/(LM).
 \tag{17}
$$
For $\Lambda>KM$ take $L$ just above $\sqrt{\Lambda M/K}$.
Otherwise $M\|h\|_\infty\lesssim\Lambda/M\le K$ already.
This proves (10), also at the anchor and the closed faces by
continuity. In (6) use the direct tail bound for the first
cost and (10) for the extra cost. Their combined contribution
is bounded by
$$
 C\left(\Lambda^2/M+B_*K+
                   \sqrt{B_* K/M}\,\Lambda\right)
 \lesssim K+\Lambda^2/M .
$$
Since $A_{ttt}$ was placed outside the integral, this estimate
applies unchanged to the actual column. Together with (5)
in the large $K$ case, it proves (1).

## Tests on exact graphs

All tests use smooth real compatible data of bounded Fourier
support for each choice of parameters. L13, §3.1, supplies
exact graphs near zero. The proof there uses symmetric linear
matrices at $q=0$ and uniform rational coefficient expansions
in the normalized chart. Both hold for every admissible plane.
It gives $E$ bounded by a constant times the initial
$H^{1+\gamma}$ slope size through
$R_{\rm data}|t|\le(\log 2)/2$ if $R_{\rm data}\ge1$ is a
Fourier radius. Choose $I=J$ centered at zero, shortened as
needed so that $\Lambda(t)\simeq\Lambda(0)>0$, zero is a good
anchor, $M\mathcal J\le\Lambda(0)$ and $D$ is small. This
uses continuity on the particular smooth graph. In the first
two tests let $\lambda=L_0 M$ with $L_0$ a sufficiently large
fixed dyadic number and take $d\le M^{-1}$, so $MP_M\le C_0\lambda$.
Even $(\lambda/M)\mathcal J$ can be made arbitrarily small.
All lower bounds use one sign of the unrestricted input, with
the other sign zero.

### The time tilt with $S=0$ on the launch slice

Suppose $\ell_0\ne0$. For a real even Schwartz profile $\psi$
with $\psi(0)=1$ and Fourier radius $1/4$, let
$$
 \begin{aligned}
 F(0,x)&=(\alpha/M)\psi(Mx)\cos(4Mx_1),\\
 F_t(0,x)&=f_0(x)=\alpha\psi(Mx)\cos(Hx_1),\qquad
 \alpha=\sigma_0 M^{3/2}H^{-1-\gamma},
 \end{aligned}
$$
where $H\ge16M$ is dyadic and $\sigma_0>0$ small. The velocity
contributes $\simeq\sigma_0$ to $e_{\rm tail}$, the height
slope at most $C\sigma_0$. The finitely many occupied blocks
give $\Lambda(0)\simeq K\simeq M\alpha$ by reconstruction at
zero. At this time $A=v=0$ on the whole slice, and
$\partial^2 A$ has only the $00$ entry. Hence $S=0$ by the
launch values of $S_{ij}$ and $S(V,\cdot)=0$. Also
$V=(1,\omega)$ and $c=\ell(1,\omega)$.

By L14, eq:src-quadratic, and the estimates in (6) for the
nonexceptional terms, uniformly in space
$$
 A_{ttt}=4\ell_0\mathsf S_k|\partial_x f_0|^2+O(M^2\alpha)
       =2\ell_0\alpha^2 H^2\psi(Mx)^2+O(M^2\alpha).
$$
Indeed $(\Delta F(0))^2$ costs $O(M^2\alpha^2)$.
The cutoff retains the zero harmonic of the squared sine,
the squared envelope derivative costs $O(M^2\alpha^2)$,
and the doubled carrier is absent. Thus the leading part
of $\mathscr W_0$ on the positive branch is
$$
 \mathrm i\,2a_0^2\ell_0\frac{\alpha^3H^2}{M}\,
 H_q^{00}\psi(Mx)^3\cos(4Mx_1)\,
           T_+[\vartheta_\lambda\rho/\lambda] .                  \tag{18}
$$
The remainder is $O_\vartheta(M\alpha^2)$ in operator norm
by (4) and the separated column bound. The entire principal
operator costs $O_\vartheta(L_0 M\alpha^2)$ here.

To test (18), take $f_+(\xi)=\lambda^{-3/2}g(\xi/\lambda)$
with $g\ge0$ smooth of unit $L^2$ norm supported strictly in
the plateau. On $|x|\le c_1/\lambda$,
$$
 \Phi_+(0,x,\xi)=x\cdot\xi+h(x)(\ell_0\rho+\ell_{\rm sp}\cdot\xi)
$$
has magnitude at most $b_1 c_1+C L_0\alpha$ on that support.
Take $c_1$ small and $H$ sufficiently large. The real part of
the column applied to $f_+$ is at least $c\lambda^{3/2}$
there and the absolute output multiplier excluding the scalar
prefactor is bounded below. Integration over the ball yields
$$
 \min\{\|\mathscr W_0\|,\|\mathscr P_0+\mathscr W_0\|\}
 \ge c|\ell_0|\alpha^3H^2/M-C_\vartheta L_0 M\alpha^2 .           \tag{19}
$$
At fixed $M$ the leading order divided by $\Lambda R/M$
grows like $|\ell_0|\sigma_0 H^{1-\gamma}/\sqrt M$.
The same ratio test defeats the isolated $h\,\partial^2 c$
estimate of that size. It also defeats dropping both $K$ and
the extra tilt term from the card's full right side, even
with $\lambda\Lambda^2/M^2$ retained.

For any fixed multiple of $M\alpha^2$ to be subtracted take
$H$ just above
$C_*(\sqrt M/(|\ell_0|\sigma_0))^{1/(1-\gamma)}$ dyadically
with $C_*$ sufficiently large. Then the positive remainder
is comparable to $B_*\Lambda/M$ up to constants depending
on $C_*$. This tests sharpness of that additive term when
only the quadratic costs are retained at $S=0$. The upper
bound in this case follows directly from (2), (4), (6).
The anchor cost $K$ in (1) is much larger on this family.
When $\ell_0=0$, (6) already has no extra term.

### The anchor contribution on every plane

Choose a unit vector $\nu$ along $\ell_{\rm sp}$ when nonzero,
arbitrary otherwise. Take $F_t(0)=0$, $F(0)=a\varphi$ with
$a>0$ small fixed and real Schwartz $\varphi$ of Fourier
radius $1/2$ satisfying
$\partial_x\varphi(0)=\nu$, $\partial_x^2\varphi(0)=I_3$.
For example multiply $x\cdot\nu+|x|^2/2$ by an even real
Schwartz factor of that radius and value one at zero.
Here $h=dh=0$ on the launch slice for every $M$,
$\Lambda(0)\simeq K\simeq a$ and $\mathcal P=0$.
The exact trace at the origin is
$$
 \mathcal W(0,0,\omega)
  =-ac(0,0,\omega)(g_v^{ij}-N_v^i N_v^j)\delta_{ij}.
$$
In fact $H_q=H_v$ and the trace sees just the two section
directions of $S_{ij}=-c A_{ij}$. The section factor is
uniformly positive. As $\omega$ varies, $N_v$ ranges over
the slice unit sphere, $b_v\simeq1$ and
$\sup_\omega|c|\gtrsim|\ell+v(0,0)|\gtrsim |p|+a$ by evaluating
$\ell+v$ on $T_v\pm N_v$. Thus on some angular patch the wave
coefficient has a fixed sign and magnitude $\gtrsim a(|p|+a)$
near $x=0$. At launch $\Phi_+=x\cdot\xi$. Take the preceding
unit input with $g$ supported in that patch. The same
small-ball integration gives $\|\mathscr W_0\|\gtrsim a(|p|+a)$
for large $M$. Meanwhile $\Lambda R/M+\lambda\Lambda^2/M^2
\lesssim_{L_0}a^2/M$ tends to zero. This includes $p=0$.
The test proves necessity of an additional cost and gives
linear size in $K$ at a fixed nonzero tilt as $a\downarrow0$.
It makes no assertion of sharp linear size on the horizontal plane.

### The principal cost in the integrated estimate

On any plane take $F(0)=0$ and
$F_t(0)=a\psi(Mx)\cos(4Mx_1)$ with $a=\sigma_0 M^{-\delta}$.
The initial slope size is $\simeq\sigma_0$. At launch $v=0$,
$h=0$, $dh=F_t(0)\,dt$, and
$\mathcal P=-a_q^2 F_t(0)^2$ with $\Lambda(0)\simeq Ma$.
For each fixed $M$ and graph choose $d$ small, independently
of $\lambda$, so throughout $I$ and $|x|\le c_2/M$
one has $\mathcal P\le-ca^2$ and
$|\partial_\xi\Phi_+|\lesssim M^{-1}$ for all directions.
This follows by homogeneity and continuity from the launch
phase $x\cdot\xi$, using a small fixed $c_2$ and retaining the
anchor. Also $K+\Lambda R/M\lesssim Ma$ on this interval.

Take a nonnegative unit $L^2_\xi$ bump scaled to radius
$c_3 M$ about $\lambda\zeta_0$ for a fixed point $\zeta_0$
strictly inside the band. For large dyadic $\lambda$ its
support is inside the plateau. Factor out the phase at the
center. The remaining phase has magnitude $O(c_3)$, so for
small fixed $c_3$ the principal column on this ball in $x$
has magnitude at least $c\lambda a^2 M^{3/2}$. The wave
operator alone costs at most $CMa$ by (1). For
$\lambda a\gg M$ this one input therefore gives
$$
 \|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
      \gtrsim d\lambda a^2\simeq(\lambda/M)\mathcal J .
$$
The upper bound has this same order in this regime. Fixing
$M,d$ and the graph and taking $\lambda$ arbitrarily large
shows why small $E,D$ alone cannot give small general forcing.
One can instead prescribe a small positive size of
$(\lambda/M)\mathcal J$ by shortening centered intervals for
large $\lambda$, since $\Lambda(t)\simeq Ma$ there.

## Comparison with a given scalar solution

Assume the lift at $s\in I$ satisfies (L22.2), with the
slightly sharper $\|f_s\|_2\le\|D_0^{-1}d_s\|_2$. The latter
follows from (L22.1) when $\eta_*\le\min(1,b_0)^2$ since
$S_s\ge D_0^2$ on the band and
$\|f_s\|_2^2=\langle d_s,S_s^{-1}d_s\rangle$.
Let $w$ be any locally $C^2$ scalar through the faces with
$(w,\partial_t w)(s)=(w_0,w_1)$ as on the card and
$\square_{\mathbf g}w\in L^1_I L^2_x$.
Put $G=d(w-\psi_{f_s})$,
$f_G=\square_{\mathbf g}(w-\psi_{f_s})$. Then $dG=0$.
For real components (sum stresses for complex fields) set
$$
 S_G=G\otimes G-\tfrac12\mathbf g\,H_q(G,G),\qquad
 \mathfrak j^\alpha=-S_G{}^\alpha{}_\beta e_0^\beta,\qquad
 z_a=G(e_a).
$$
Metric compatibility and closure give
$\mathbf D^\alpha S_{G,\alpha\beta}=f_G G_\beta$. Thus in
coordinates and in the L13 orthonormal frame respectively,
$$
 \begin{aligned}
 \varrho_q^{-1}\partial_\alpha(\varrho_q\mathfrak j^\alpha)
   &=-z_0 f_G-\tfrac12 S_G^{\alpha\beta}
                           \,{}^{(e_0)}\pi_{\alpha\beta},\\
 \operatorname{div}_{\mathbf g}\mathfrak j
   &=-z_0 f_G-m^{ab}S_G(e_b,\mathbf D_{e_a}e_0),\qquad
 2\mathfrak j=|z|^2e_0-2 z_0\sum_i z_i e_i .
 \end{aligned}
$$
Here $\,{}^{(e_0)}\pi$ is the sum of both transposed derivatives.
The top face carries $+\varrho_q\mathfrak j^0dx=
+S_G(T,e_0)d\mu_g$ and the bottom carries its negative.
For $e_0=\tau T+\upsilon E_1$ in a slice orthonormal basis,
$\tau=\sqrt{1+\upsilon^2}$, $\upsilon\ge0$, the mass density
in $d\mu_g$ is
$$
 2 S_G(T,e_0)=
 \tfrac12(\tau+\upsilon)|G(T)+G(E_1)|^2+
 \tfrac12(\tau-\upsilon)|G(T)-G(E_1)|^2+
 \tau\sum_{i=2}^3 |G(E_i)|^2 .
$$
It is comparable to $|G|^2$ uniformly. By L16, Lemma 1,
one finite starting trace suffices. For
$\mathcal M_G(t)=2\int S_G(T,e_0)d\mu_g$ the signed change
to $t=s+\sigma r$ is
$$
 \mathcal M_G(t)-\mathcal M_G(s)
   =2\sigma\int_{[s,t]_*}\int
       \varrho_q\operatorname{div}_{\mathbf g}\mathfrak j\,dx\,dt' .
$$
The spatial cutoff in that lemma contracts at speed two
in traversal order since $|\mathfrak j^{\rm sp}|\le
(|\beta_{\rm sh}|+n\|g^{-1}\|_{\rm op}^{1/2})\mathfrak j^0
\le2\mathfrak j^0$. Thus the comparison applies through both
faces without assuming a prior global energy bound.
Using the full leakage at $s$, (3)–(5) and L16 gives
$G\in C(I,L^2_x)$ and
$$
 \sup_I\|G(t)\|_2\lesssim_\vartheta e^{C\int_I B^2dt}
 \left(\|\square_{\mathbf g}w\|_{L^1_I L^2_x}
 +\eta_*\|D_0^{-2}d_s\|_2
 +(D+\mathcal J+(\lambda/M)\mathcal J)\|D_0^{-1}d_s\|_2\right).
$$
This uses the unprojected difference equation. The exponent
is the full integrated mass, with no bound from the single
cutoff assumed. No construction of $w$ or comparison of
nonlinear solutions follows from this calculation.

## Boundary and inputs

The first distinct-time estimate still to prove for scalar
observation is, for instance at one sign and $t,t'\in I$,
$$
 \|T_\epsilon(t)[\vartheta_\lambda]
     T_\epsilon(t')[\vartheta_\lambda]^*\|_{L^1_x\to L^\infty_x}
 \stackrel{?}{\lesssim}_\vartheta
        \lambda^3(1+\lambda |t-t'|)^{-1}
$$
under the intended additional small interval budget.
The fixed-time estimate proves no such decay. Observation,
transfer, interval counts and mass closure remain separate.
This is a derivation for fresh review.

| Local input | Locator | SHA-256 prefix |
|---|---|---|
| [L22](L22.md) | (L22.1)–(L22.3) | 9806B1AA0853 |
| [L13](../tex/frame.tex) | eq:frame-vertical, eq:frame-slope, Lemma 1, §3.1 | B24472725A08 |
| [L14](../tex/source.tex) | eq:src-quadratic and eq:src-middle | 002E316EA05A |
| [L16](../tex/current.tex) | Lemma 1, eq:cur-div through eq:cur-global | 726E074326D3 |
| [L20](../tex/rays.tex) | Lemmas 1–2, eq:ray-integrals, eq:ray-c, eq:ray-wave | 652A7846F055 |
| [L21](../tex/fixedtime.tex) | eq:ft-defect, eq:ft-contraction, eq:ft-bounds | D1B68587F49D |
| [L20 audit](L20-03-audit.md) | (R3), (R6), test recomputed in (18)–(19) | 45E35F14F303 |
| [Earlier lead](L4-02-error.md) | (B3), (B6)–(B10), for comparison only | 340891FE77CE |
