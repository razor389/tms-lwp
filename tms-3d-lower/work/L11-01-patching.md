# L11-01 · Physical patches and comparison on arbitrary balls

24 December 2026 · Independent calculation for [L11](L11.md)
· [Conventions](../notes/notation.md) · [Rough input](L10-04-result.md)

## Claim

The strict assertions (L11.1)–(L11.3) hold with uniform constants
at all sufficiently small dyadic radii. The low frequency price
in (L11.1) is necessary. Quantitative comparison on an arbitrary
shrinking ball holds between any two of the resulting solutions,
from any common time face.

Use $X=(\tau,z)$, $P=d_X\phi$, $m=\operatorname{diag}(-1,1,1,1)$,
$\mathbf g=m+P\otimes P$ and
$$
 Q(P)=1+m^{-1}(P,P),\qquad
 J^\alpha(P)=Q(P)^{-1/2}m^{\alpha\beta}P_\beta .
$$
Norms use positive components and $d\tau,dz$. Take real data
$(\phi_0,\phi_1)\in H^{a+1}\times H^a(\mathbb R^3)$ and put
$$
 \begin{aligned}
 a&=s-1>5/3,\qquad r=\min(a,7/4)=1+\gamma,\qquad
 \delta=r-3/2,\qquad \vartheta=2\delta,\\
 W&=P^{\rm in}=(\phi_1,\partial_z\phi_0),\qquad
 \|W\|_{H^r}\le M,\qquad Q(W)\ge q_0>0,\\
 D_\alpha(R,W)^2&=\|W\|_{\dot H^\alpha}^2+R^{-2\alpha}\|W\|_2^2 .
 \end{aligned}
$$
Here $\alpha$ on $D_\alpha$ denotes an order. For every dyadic
$0<R\le R_*(M,q_0,r)\le1/2$ write $I_R=[-R/2,R/2]$. Thus the
half length in the card can be taken to be $R_*/2$. Constants
allow $M,q_0,r$, fixed cutoffs and the indicated orders, uniformly
in $R$, patch, plane, time direction, higher norms and tails.

There is a unique solution of $\partial_\alpha J^\alpha(P)=0$
in distributions with these traces in the local class below,
with $Q(P)\ge q_0/2$ and
$$
 \begin{aligned}
 \phi&\in C(I_R,H^{a+1})\cap C^1(I_R,H^a),\\
 \|P\|_{X_a(I_R)} &\lesssim_a D_a(R,W),\\
 \|\partial_X P\|_{X_\gamma(I_R)}^2+
 \sup_{K\subset I_R}|K|^{-\vartheta}\mathcal I(P,K)
 &\lesssim D_r(R,W)^2 ,\\
 \mathcal I(P,K)&=\sum_{j\ge0}2^j
                  \|P_jP\|_{L^2_K L^\infty_z}^2 .
 \end{aligned}                                                    \tag{1}
$$
Here $K$ ranges over positive length closed subintervals.
$X_a$ puts the time supremum **inside** the square sum.
All displayed conclusions are continuous in the data, using
the mass expression on differences. Higher regularity persists
without decreasing $R_*$.

## A failed spacetime inference

Hölder in time and Bernstein in space from $X_r$ alone cost
$$
 2^j\|P_jP\|_{L^2_K L^\infty_z}^2
 \lesssim |K|\,2^{(4-2r)j}
        \big(2^{rj}\sup_K\|P_jP\|_2\big)^2 .
$$
At $\lambda=2^j$, Fourier inversion with $(2\pi)^{-3/2}$ and
$d\xi=\rho^2\,d\rho\,d\omega$ gives on a cap of aperture $\theta$
the factor $C(\lambda^3\theta^2)^{1/2}$ against the cap $L^2$
norm. Summing $O(\theta^{-2})$ bounded overlap caps by
Cauchy–Schwarz loses $\theta^{-1}$, recovering the full cost.
Both opposite caps are allowed. The static height
$\lambda^{1/2-r}g(\lambda z)$ with real nonzero annular Schwartz
profile $g$ has bounded slope $X_r$ and mass comparable to
$|K|\lambda^{4-2r}$. This tests norms only. The equation is used
through the reviewed mass of each exact perturbation in L10.
No wave representation or characteristic flux is required in
the patching argument.

## Initial localization

Fix a smooth partition $\sum_{i\in\mathbb Z^3}\chi(y-i)=1$
with $\chi$ supported in $B_2$, by normalizing translates of a
bump positive on $\overline B_1$. Take $\eta=1$ on $B_4$ with
support in $B_8$, and $\psi=1$ on $\overline B_8$ with compact
support, both smooth. Use $x_i=Ri$, $y=z/R-i$, $\sigma=\tau/R$,
$G(y)=W(Ry)$, $p_i=G(i)$, and set
$$
 \begin{aligned}
 H_i(y)&=R^{-1}(\phi_0(x_i+Ry)-\phi_0(x_i))-p_{i,\rm sp}\cdot y ,\\
 (f_{i,0},f_{i,1})&=(\eta H_i,\ \eta(G_{\rm t}(i+\cdot)-p_{i,\rm t})),\\
 E_i&=(f_{i,1},\partial_y f_{i,0}),\qquad
 W_i(y)=\psi(y)(G(i+y)-p_i).
 \end{aligned}                                                     \tag{2}
$$
These are compatible and $p_i+E_i=G(i+\cdot)$ on $B_4$.
The height constant in (2) gives $H_i(0)=0$ and disappears
from all slope bounds.

For a smooth compactly supported $\zeta$, $\alpha>0$ and an
even integer $m_0>\alpha$, at input $l$ and output $j$ we have
$$
 \begin{aligned}
 &\left(\sum_i\|P_j\{\zeta(\cdot)(P_lG)(i+\cdot)\}\|_2^2\right)^{1/2}
 \lesssim_{m_0,\zeta}\min(1,2^{-m_0(j-l)})\|P_lG\|_2 ,\\
 &\sum_i\|\zeta(\cdot)G(i+\cdot)\|_{H^\alpha}^2
       \lesssim_{\alpha,\zeta}\|G\|_{H^\alpha}^2 .
 \end{aligned}                                                    \tag{3}
$$
Indeed the $L^2$ bound follows from bounded overlap before
projection. The same argument after $m_0$ spatial derivatives
costs at most $C2^{m_0l}$ by the product rule. Invert the power
of the Laplacian on the output annulus $j>l$. At $j=0$ always
use the first bound without derivatives. Multiplication by
$2^{\alpha j}$ gives a convolution on $2^{\alpha l}\|P_lG\|_2$
with the summable kernel
$$
 K_{\alpha,m_0}(v)=2^{-\alpha(-v)_+-(m_0-\alpha)v_+}.
$$
Young gives the second estimate, since finite overlap and the
block sum one identify the weighted square sum with $H^\alpha$.
This also proves the corresponding single cutoff bound.

For $\alpha>3/2$, Fourier Cauchy–Schwarz with
$\langle\xi\rangle^{-\alpha}\in L^2$ gives the continuous
representative and
$\sum_i |p_i|^2\lesssim_\alpha\|G\|_{H^\alpha}^2$ by (3) with
$\zeta=\psi$. Thus the same square estimate holds for $W_i$.
On $B_8$, $\partial_y H_i=W_{i,\rm sp}$ and integration on a
radius bounds $|H_i|\le8\|W_i\|_\infty$. With
$d_\alpha=\lceil\alpha\rceil$, the product rule through
$d_\alpha$ on $H_i\partial_y\eta$ uses only this supremum
and derivatives of $W_i$ through $d_\alpha-1\le\alpha$.
Consequently
$$
 \|H_i\partial_y\eta\|_{H^{d_\alpha}}+
 \|E_i\|_{H^\alpha}+\|f_{i,0}\|_{H^{\alpha+1}}
 \lesssim_\alpha \|W_i\|_{H^\alpha}.
$$
For the last term use its $L^2$ bound and the gradient.
The calculation is valid by approximation in the given data,
or directly with spatial weak derivatives. This proves (L11.2)
at every available $\alpha\ge r$, since
$$
 \sum_i (|p_i|^2+\|E_i\|_{H^\alpha}^2)
 \lesssim_\alpha \|G\|_{H^\alpha}^2
 \simeq_\alpha R^{2\alpha-3} D_\alpha(R,W)^2.                    \tag{4}
$$
Here $\|G\|_2=R^{-3/2}\|W\|_2$ and
$\|G\|_{\dot H^\alpha}=R^{\alpha-3/2}\|W\|_{\dot H^\alpha}$.
All initial maps are linear, so these estimates hold on differences.

Smallness uses a different estimate. Split $G=G_-+G_+$
at $|\xi_y|=1$ by Fourier restriction. The high part costs
$C\|G_+\|_{H^r}\le C_r\|G\|_{\dot H^r}$ in each centered $W_i$
by (3) and sampling. For low frequencies
$\|\partial_y^k G_-\|_\infty\lesssim_r\|G\|_{\dot H^r}$
for $k=1,2$, by integrability of $|\xi|^{2k-2r}$ on the unit
ball in three dimensions. The mean value formula on the support
of $\psi$ controls the centered zeroth order term. The low
part of $W_i$ therefore costs $C\|G\|_{\dot H^r}$ already in
$H^2$. This checks the rescaling of [L10-02 (4)–(5)](L10-02-local.md)
with the larger cutoffs here, giving
$$
 \sup_i\|E_i\|_{H^r}\le C_0 R^\delta\|W\|_{\dot H^r}.              \tag{5}
$$

## The physical graph on overlaps

Allow the enlarged data bounds $M+1$ and $3q_0/4$. The samples
belong to $|p|\le A_1=C_r(M+1)$, $Q_p\ge q_1=3q_0/4$.
For the unit physical variables $(\sigma,y)$ the normalized
coordinates $(t,x)$ of [L10-04](L10-04-result.md) are
$$
 \begin{aligned}
 (t,x)&=C_p(\sigma,y)=(n_p\sigma,D_p(y+\beta_p\sigma)),\\
 D_p&=(I_3+p_{\rm sp}p_{\rm sp}^T)^{1/2},\qquad
 n_p=\sqrt{Q_p}/\det D_p,\qquad \beta_p=p_{\rm t}D_p^{-2}p_{\rm sp}.
 \end{aligned}
$$
In particular $0<c\le n_p\le1$. At $p=p_i$ the normalized
height datum is $f_{i,0}\circ D_p^{-1}$ and velocity is
$n_p^{-1}(f_{i,1}-\beta_p\cdot\partial_y f_{i,0})\circ D_p^{-1}$.
The perturbation slope in unit physical coordinates is
$V_i=d_{\sigma,y}f_i=C_p^T q^{(i)}\circ C_p$ where $q^{(i)}$
is the normalized perturbation. The spatial Jacobian is
$\det D_p$, $dt=n_p\,d\sigma$ and every spatial projection meets
only boundedly many normalized blocks at bounded index distance,
including the ball. This follows from $\xi_y=D_p^T\xi_x$ and
uniform singular value bounds. Translations on each slice
preserve the norms. For $L^\infty$ use also the uniform $L^1$
projection kernels.

Fix $\epsilon_f>0$ within the L10 physical threshold for this
family, including comparison and changing planes. For
$\|E_i\|_{H^r}\le\epsilon\le\epsilon_f$ the estimates on
$[-1,1]$ in unit physical time give
$$
 \begin{aligned}
 \|V_i\|_{X_\alpha}&\lesssim_\alpha\|E_i\|_{H^\alpha},\\
 \|\partial_{\sigma,y}V_i\|_{X_\gamma}
       +\sup_J |J|^{-\vartheta/2}\mathcal I(V_i,J)^{1/2}
 &\lesssim\|E_i\|_{H^r},\qquad
 \sup_\sigma\|V_i(\sigma)\|_{H^r}\le C_1\epsilon .
 \end{aligned}                                                    \tag{6}
$$
Use $0<|J|\le 1$ here. Time integration changes the squared mass
bound by $n_p^{-1}(n_p|J|)^\vartheta$, with a fixed factor if
split at zero. For every $\alpha\ge r$ keep the **same** lower
hypothesis. Indeed on smooth data apply [L10-01 (F2)](L10-01-flow.md)
at order $r$ with integer $m_0>\alpha$, then multiply by
$2^{(\alpha-r)j}$. The two resulting decay exponents are
$\alpha,m_0-\alpha$ with input weight $2^{\alpha l}$. The ball
uses order zero. This gives (F3) at $\alpha$ and passes to
rough data by smoothing and the lower order comparison. No
smallness in $H^{7/4}$ is needed when $r<7/4$.

Choose $\epsilon$ small for one restart and the auxiliary
comparison below. Take $R_*$ the largest dyadic radius at most
$1/2$ with $C_0 R_*^\delta(M+1)\le\epsilon/2$, so (5) leaves
strict room. The resulting signed physical heights are
$$
 \Phi_i(\sigma,y)=R^{-1}\phi_0(x_i)+p_i\cdot(\sigma,y)+f_i(\sigma,y),
 \qquad
 \phi^{(i)}(\tau,z)=R\Phi_i(\tau/R,z/R-i) .                       \tag{7}
$$
Then $d_X\phi^{(i)}=p_i+V_i$ at the displayed arguments,
$Q\ge3Q_{p_i}/4\ge9q_0/16$ and the traces match the actual
data on $B_{4R}(x_i)$. Testing divergence after dilation gives
a common factor $R^4 R^{-1}=R^3$ in the weak integral.

At any point of $B_{4R-|\tau|}(x_i)\cap B_{4R-|\tau|}(x_l)$,
a ball about that point of radius strictly greater than $|\tau|$
lies in both base balls. By [L10-02](L10-02-local.md) the two
full slopes agree on its shrinking cone. The heights agree
by the initial values and integration of the time components.
This works on both sides of zero. The open patches cover since
the nearest center is within $\sqrt3 R/2$. They contain
$B_{3R}(x_i)$ on the whole slab $I_R$. The common height and
slope solve the equation in distributions by locality, including
through zero since each patch is one solution there. In
particular for a compactly supported test, derivatives of a
partition in the weak divergence integral cancel by the common
value of $J^\alpha(P)$ on overlaps.

## Spatial synthesis with the time norm inside each block

For a list $U_i$ in unit coordinates define
$$
 \begin{aligned}
 \chi_i(z)&=\chi(z/R-i),\qquad
 \mathcal T_R U=\sum_i \chi_i(z)U_i(\tau/R,z/R-i),\\
 A_j&=\left(\sum_i\|P_j U_i\|_{L^v_{K/R}L^w_y}^2\right)^{1/2},
 \qquad (v,w)=(\infty,2)\ \text{or}\ (2,\infty).
 \end{aligned}
$$
Let $R=2^{-k_R}$, $\alpha>0$ and $m_0>\alpha$ even. Then
$$
 2^{\alpha l}\|P_l\mathcal T_R U\|_{L^v_K L^w_z}
 \lesssim_{\alpha,m_0}
 R^{1/v+3/w-\alpha}
 \sum_{j\ge0}K_{\alpha,m_0}(l-j-k_R)\,2^{\alpha j} A_j .          \tag{8}
$$
The same bound holds for the $\ell^2_i$ norm of individual
projected summands with the mixed norm taken first. For a
separate list of constants $p_i$ replace the definition of
$A_j$ by $A_0=|K/R|^{1/v}\|(p_i)\|_{\ell^2}$, $A_{j>0}=0$.
Only the products with $\chi_i$ enter physical norms.

To verify (8), at each input $j$ take the mixed norm before
output projection. Bounded overlap and the square sum bound
the spatial norm at every time, even for $w=\infty$. Then
$L^v_\tau\ell^2_i$ is bounded by $\ell^2_i L^v_\tau$.
Dilation gives $R^{1/v+3/w}A_j$. For $m_0$ derivatives apply
the product rule and Bernstein, costing $(2^j/R)^{m_0}$ more.
For the constants only the cutoff is differentiated and its
unit support controls the spatial norm. The $L^1$ kernel bound
for $P_l$ gives the undifferentiated estimate. If $l>j+k_R$
use $P_l(-\Delta_z)^{-m_0/2}$ on the derivatives, gaining
$2^{-m_0l}$ by rescaling its smooth annular multiplier.
This proves (8), including the actual output ball and high
inputs returning below $2^{k_R}$. Young on the shifted kernel
is uniform in $k_R$. The argument starts on finite lists and
bands. The estimates below give convergence of their tails.

Apply (8) with $(v,w)=(\infty,2)$, $U_i=p_i+V_i$. Interchange
the two square sums **after** the time suprema. From (4), (6)
and $P=\mathcal T_R U$ we obtain
$$
 \begin{aligned}
 \|P\|_{X_\alpha(I_R)}^2+
 \sum_i\|\chi_i d_X\phi^{(i)}\|_{X_\alpha(I_R)}^2
 &\lesssim_\alpha R^{3-2\alpha}
       \sum_i(|p_i|^2+\|E_i\|_{H^\alpha}^2)\\
 &\lesssim_\alpha D_\alpha(R,W)^2 .
 \end{aligned}                                                    \tag{9}
$$
This implies (L11.1) and (L11.3) since $X_\alpha$ dominates
the ordinary supremum in $H^\alpha$. On the supports the
slopes actually coincide, so
$\partial_X P=R^{-1}\mathcal T_R(\partial_{\sigma,y}V_i)$
in distributions. Use (8) at $\gamma$, with squared prefactor
$R^{-2}R^{3-2\gamma}=R^{3-2r}$, to get (1) for the derivatives.

For $(v,w)=(2,\infty)$ and $\alpha=1/2$, the factor in (8)
is $R^{1/2-1/2}=1$. With $h=|K|/R\le1$, (6) yields
$$
 \begin{aligned}
 \mathcal I(P,K)&\lesssim\sum_i
       \big(h |p_i|^2+h^\vartheta\|E_i\|_{H^r}^2\big)\\
 &\lesssim h^\vartheta R^{2r-3}D_r(R,W)^2
  = |K|^\vartheta D_r(R,W)^2 .
 \end{aligned}                                                    \tag{10}
$$
Each perturbation uses its own L10 intervals internally.
There is no common dispersive partition across patches.

## Continuity and the uniqueness class

Consider convergence in $H^{a+1}\times H^a$ at one datum in the
original bounded family. The enlarged bounds hold eventually
by $H^r\hookrightarrow C_0$ and continuity of $Q$ on bounded
sets. Use one $R$ and lattice. The lists $(p_i,E_i)$ converge
in $\ell^2_i(\mathbb R^4\times H^a)$ by (4) on differences.
The bounds (6), (8)–(10) make the contributions outside a
finite list uniformly small, also for the derivatives and
the supremum over $K$ of the scaled square root of mass.
For each remaining patch with changing plane use
[L10-01 (F14)](L10-01-flow.md),
$$
 \|\Delta V_i\|_{C_\sigma L^2_y}
 \lesssim\|\Delta E_i\|_2+|\Delta p_i|\,\|E_i^0\|_{H^1}.
$$
Together with (F3) and finite frequency overlap this gives
$X_a$ convergence by fixing the frequency tail first. For the
derivatives and mass use (F7)–(F10) and the physical transfer
in L10, with convergence in the low blocks by the solved
equation for derivatives and by Bernstein for mass. The inserted
planes converge separately. Applying (8) on this finite list
proves the global continuity in (1). For a single solution
each patch has continuous slope and derivative in local
$L^2$ by L10. The summable squared block suprema in (6)
give continuity of each perturbation and its derivatives
in $H^a$ and $H^\gamma$, respectively, by truncating the
frequency sums. The uniform limits of finite lists give
$P\in C_\tau H^a$ and $\partial_X P\in C_\tau H^\gamma$.
In particular the $L^2$ time tangent is strong.

Recover the height by
$$
 \phi(\tau)=\phi_0+\int_0^\tau P_{\rm t}(v)\,dv,\qquad
 \sup_{I_R}\|P_0\phi\|_2\le\|P_0\phi_0\|_2+
             (R/2)\sup_{I_R}\|P_0P_{\rm t}\|_2 .
$$
The formula agrees with (7) on the smaller cylinders. The
spatial gradient equals $P_{\rm sp}$, so
$2^j\|P_j\phi\|_2\lesssim\|P_j P_{\rm sp}\|_2$ for $j\ge1$.
The ball bound, this inequality and their versions on
differences give $\phi\in X_{a+1}\cap C_\tau H^{a+1}$,
$\partial_\tau\phi=P_{\rm t}\in C_\tau H^a$ and continuity
with both traces. This avoids summing a separate height
constant for every cell.

For any distributional graph competitor assume a positive
uniform margin and $P$ essentially bounded in time in local
$H^r$ on each compact subcylinder, up to the included faces,
in the sense of [L10-02 (1)](L10-02-local.md). These bounds
are local and may differ between competitors. Use the traces
from (2)–(3) there. Specifically $\pi=P_{\rm t}/\sqrt Q$
satisfies $\partial_\tau\pi=\operatorname{div}_z(P_{\rm sp}/\sqrt Q)$
and $\partial_\tau P_{\rm sp}=\partial_z P_{\rm t}$.
The pointwise inverse
$P_{\rm t}=\pi\sqrt{1+|P_{\rm sp}|^2}/\sqrt{1+\pi^2}$
recovers the continuous local slope representative by the L10
argument. Agreement of traces on any ball propagates on its
unit speed cone within the common domain by L10-02, in either
time direction. Apply this to arbitrary base balls for global
uniqueness, with the height constant fixed by its trace.
This also proves independence of $R$ and of all cutoff choices
on common intervals. Any local slope order strictly greater
than $5/3$ suffices by lowering the common exponent when needed.
No smallness of competitors, mass bound or approximation
hypothesis is used.

## The moving boundary of an observation ball

For two constructed solutions in the enlarged family, take
$\tau_0,\tau\in I_R$, $d=|\tau-\tau_0|\le R$, $L>d$,
$B_L=B_L(z_*)$ arbitrary and $U=\phi^1-\phi^0$. We claim
$$
 \begin{aligned}
 \|d_X U(\tau)\|_{L^2(B_{L-d})}
      &\lesssim\|d_X U(\tau_0)\|_{L^2(B_L)},\\
 \|U(\tau)-U(\tau_0)\|_{L^2(B_{L-d})}
      &\lesssim d\,\|d_X U(\tau_0)\|_{L^2(B_L)} .
 \end{aligned}                                                    \tag{11}
$$
Uniformity includes the radius, the center and the cut of the
ball by the grid. Interior cone agreement alone cannot give
this estimate by summing a cover reaching tangency.

In one unit physical patch center the cell balls $B_j$ at zero.
For this paragraph write $B$ for the image of the observation
ball under $y=z/R-i$ and $B'$ for its shrinkage by
$e=d/R\le1$. Put $\sigma_0=\tau_0/R$, $\sigma=\tau/R$,
$\Omega=B\cap B_3$. Write $\Delta\Phi=\Phi_i^1-\Phi_i^0$ and
$\Delta V=V_i^1-V_i^0$. For $B'\cap B_1$ nonempty it suffices
to show
$$
 \|d_{\sigma,y}\Delta\Phi(\sigma)\|_{L^2(B'\cap B_1)}
 \lesssim \|d_{\sigma,y}\Delta\Phi(\sigma_0)\|_{L^2(\Omega)} .     \tag{12}
$$
Fix $d_0>0$ small below. For $|\Delta p_i|\ge d_0$, take
$2C_r C_1\epsilon\le d_0/2$ by Sobolev and (6). Then the
full slope difference everywhere lies in norm between
$|\Delta p_i|/2$ and $3|\Delta p_i|/2$. Inclusion proves (12).

For $|\Delta p_i|<d_0$ set
$H=\Delta\Phi(\sigma_0)$, $w=\partial_\sigma\Delta\Phi(\sigma_0)$
and let $\bar H$ be the average over $\Omega$. Fix
$\zeta\in C_c^\infty(B_3)$ equal to one on $B_{5/2}$.
Add to the trace of graph zero at this face the data
$(\zeta(H-\bar H),\zeta w)$ with slope
$$
 E=(\zeta w,\partial_y(\zeta(H-\bar H))).
$$
We have the two distinct estimates
$$
 \|E\|_{H^r}\le C_2(d_0+2C_1\epsilon),\qquad
 \|E\|_{L^2(B)}\lesssim\|(w,\partial_yH)\|_{L^2(\Omega)} .         \tag{13}
$$
For the first, $\sup_{B_3}|H-\bar H|\le6\sup_{B_3}|\partial_yH|$
by integration from points of $\Omega$. The derivative and
velocity on $B_3$ are the plane difference plus $\Delta V$.
As in (2)–(4), the differentiated cutoff times $H-\bar H$
costs only this supremum and local $H^1$ of $\partial_yH$
for its $H^2$ bound. This proves the first inequality even
when $\Omega$ has arbitrarily small volume. For the second,
use the variance identity, then Cauchy–Schwarz on each segment.
Convexity, diameter at most six, and exchange of endpoints on
the second half give
$$
 \begin{aligned}
 \int_\Omega|H-\bar H|^2
 &=\frac{1}{2|\Omega|}\int_{\Omega^2}|H(y)-H(y')|^2\,dy\,dy'\\
 &\le36\int_0^{1/2}(1-\theta)^{-3}\,d\theta
                                      \int_\Omega|\partial_yH|^2 .
 \end{aligned}
$$
The Jacobian is for $y\mapsto(1-\theta)y+\theta y'$ at fixed
$y'$. The integral in $y'$ cancels the denominator. This pays
for the cutoff derivative inside $B$ in (13).

Choose $d_0$ with $C_2d_0\le\epsilon_f/4$, then $\epsilon$
so the preceding far-plane condition and
$(1+2C_2)C_1\epsilon\le\epsilon_f/4$ hold. This makes the
restart of graph zero and the modified data about its same
plane admissible for L10 at order $r$. The translated affine
constant includes $p_{i,\rm t}^0\sigma_0$. By uniqueness the
unmodified restart agrees with graph zero through the target
time. The auxiliary solution agrees in slope with graph one
on $B_{5/2-e}\supset B_1$ there, since the slopes agree on
$B_{5/2}$ at launch. The height difference on this launch
ball is constant. Use [L10-04 (3)](L10-04-result.md) for the
two restarts on $B$ over elapsed time $e$, then (13). This
proves (12) with one comparison and no dependence on the
shape of $\Omega$.

Both $L^2$ norms acquire $R^{3/2}$ in physical coordinates.
The $R$ balls cover and the $3R$ balls have bounded overlap
and stay inside the patches on all of $I_R$. Squaring and
summing (12) gives the first part of (11). Integrate at
fixed physical positions in the final ball for the second.
Let $L\to\infty$ to get the same height increment comparison
globally and
$$
 \sup_{\tau\in I_R}\|d_X U(\tau)\|_2
 \lesssim\|d_X U(\tau_0)\|_2\qquad(\tau_0\in I_R).
$$
In particular comparison with
zero yields $\sup_{I_R}\|P\|_2\lesssim\|W\|_2$, since $q_0\le1$
for nonempty data families by decay of the slopes at infinity.

## Restart and persistence

The set of states with a positive uniform margin is open by
Sobolev embedding. Every interior state is valid initial data,
and uniqueness identifies its translated evolution on overlaps.
This gives the local flow law and the unique maximal open
interval through the initial face. On a compact subinterval
the continuous state path has bounded lower norm and a common
positive margin. A finite partition with steps smaller than
the corresponding uniform half length transports continuity
for nearby data by composition, using the enlarged bounds at
each step. By (6), (9) and the height argument, data of order
$\alpha+1,\alpha$ with $\alpha\ge a$ stay at that order
through the same steps. Thus the maximal intervals at the
two orders coincide. Data at all orders yield smooth solutions
by iterating the physical solved system [L10-02 (3)](L10-02-local.md),
whose coefficients have denominator $1+|P_{\rm sp}|^2$.

At any finite endpoint $\tau_*$ it follows that
$$
 \|P(\tau)\|_{H^r}+\big(\inf_z Q(P(\tau,z))\big)^{-1}
                  \longrightarrow\infty
 \qquad(\tau\to\tau_*\ \text{inside the interval}).
$$
Indeed a bounded subsequence would give a fixed positive restart
length across that endpoint, even if the height ball and higher
norms there were unbounded along the sequence.

## Tests and boundary of the argument

* A fixed small constant velocity on a unit ball, smoothly
  truncated, with zero height, gives $\gtrsim R^{-3}$ nonzero
  samples of the same size. At the initial face the squared
  homogeneous norm of each interior cutoff slope costs a
  fixed multiple of $R^{3-2a}$. Thus omitting $R^{-3}$ in
  the low term of (4) or $R^{-2a}$ in the squared patch sum
  fails uniformly as $R\downarrow0$. In the **global** bound
  one can always use the solution at $R_*$ and restrict in
  time by uniqueness.
* With zero height take $n_*$ disjoint translates of a fixed
  compact smooth velocity bump at lattice centers separated
  by at least ten, each of size $n_*^{-1/2}$ times a small
  constant. The $L^2$ norm is fixed and every fixed $H^a$
  norm stays bounded by the integer derivative estimates
  through $\lceil a\rceil$. A uniform bound on each patch
  alone would lose the number of centers. Formula (4) keeps
  the square sum.
* For $\lambda\gg R^{-1}$ and a fixed real annular Schwartz
  profile $g\ne0$ take velocity $\lambda^{-\delta}g(\lambda z)$
  with zero height. The lower slope norm is comparable to one,
  while $\|W\|_{\dot H^a}\simeq\lambda^{a-r}$. At the origin
  the rescaled concentrated part has $\dot H^a$ size comparable
  to $R^{a-3/2}\lambda^{a-r}$. Indeed in variables $v=\lambda Ry$
  the cutoff profile $\eta(v/(\lambda R))g(v)$ converges in
  Schwartz norms to $g$, and the subtracted constant times
  $\eta$ costs only $O(\lambda^{-\delta})$ in $H^a_y$.
  The large order stays out of (5).
* For $\phi_0=L^{-1/2}g(z/L)$, $\phi_1=0$, $L\to\infty$,
  the slope $H^a$ norm stays bounded while the height ball
  grows like $L$. For a tilt choose instead compact data
  equal to $(cz_1,c)$ on a ball, cutting off both entries
  by the same bump and taking $0<|c|<1/2$. For a cutoff
  between zero and one, $Q\ge1-c^2$. On inner patches
  $p=(c,c,0,0)$, $Q_p=1$, $n_p=(1+c^2)^{-1/2}$ and
  $\beta_p=c^2(1+c^2)^{-1}(1,0,0)$. The plane alone remains
  exact there until the cone edge arrives. In particular a
  localized affine slope contributes even when $V_i=0$.

**Separate endpoint test.** At $r=5/3$ the extra trace in
L10 is $Z(v)=\|(\sqrt{1+j}\,2^{5j/3}\|P_jv\|_2)_j\|_{\ell^6}$.
The swapped sum $\ell_i^2\ell_j^6$ of weighted cell entries
cannot be deduced from $\ell_j^6\ell_i^2$. An array with
$n_*$ entries $n_*^{-1/6}$ in distinct rows and distinct
columns $j=2^l$, $1\le l\le n_*$, has the latter norm one
and the former $n_*^{1/3}$. Removing the weights
$\sqrt{1+j}$ even gives a bounded ordinary square sum.
This numerical test concerns a proposed summation step only.
No weighted endpoint theorem is used or concluded here.

This calculation closes the strict estimates on L11 from
the listed inputs. Independent review is pending. For the
unweighted endpoint the first missing input would already be
small-plane control without $Z$. For example the estimate
$$
 \mathcal I(q,K)\ \stackrel{?}{\lesssim}
             |K|^{1/3}\|q(0)\|_{H^{5/3}}^2
$$
for arbitrary small smooth normalized data on a common interval
does not follow from L10. An escaping annular trace of size
$(1+j)^{-1/4}$ in $H^{5/3}$ can have $Z\simeq(1+j)^{1/4}$,
as in [L10-03](L10-03-audit.md). This is a trace obstruction
to that implication and leaves the exact evolution question open.

## Versions

The parent patching argument is a comparison only. Equations
(3)–(5), (8) and (12)–(13) above recheck the relevant estimates
in three dimensions using the local L10 inputs.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L11.md) | (L11.1)–(L11.3), comparison and tests | 0E53A9B2EAD2 |
| [Conventions](../notes/notation.md) | Chart, slopes and spatial blocks | F19C3033D2F3 |
| [Smooth comparison](L9-02-comparison.md) | (3), (8), extension and variance | 1EE5B2996E5D |
| [Rough flow](L10-04-result.md) | (1)–(5) and local class | C771BAF60631 |
| [Continuity](L10-01-flow.md) | (F1)–(F4), (F7)–(F14), physical transfer | 03AA9362976A |
| [Local comparison](L10-02-local.md) | (1)–(8), rescaling and coverage | A57325F849BB |
| [Review](L10-03-audit.md) | (R1)–(R9), escape and speed tests | 19CF8F691D66 |
| [Parent comparison](../../tex/patching.tex) | eq:cell, eq:localsmall, eq:cellgraph, eq:intersection, eq:reconstruct, eq:synthesis | FDC328CD04DE |
