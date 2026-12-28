# L2-02 · Corrected averages and the two time faces

24 December 2026 · [L2, B and C](L2.md) · [Conventions](../notes/notation.md)

**Conditional result.** Assume (L2.2) uniformly at the tested indices.
Then (L2.3), (L2.4) and (L2.1) hold, even without $\mathcal I(J)\le1$.
Only absorption uses a bound on $\mathcal I$, smaller than a fixed
positive constant. On any slab where (L2.2) holds also for the tests
on its subintervals, the resulting propagation bound is
$$
 H_\gamma+W_\gamma\lesssim e^{C\mathcal I(J)} E_{\gamma,0}.
 \tag{M1}
$$
The estimate on the graph leaves control of $\mathcal I$ open.

Use the slice-preserving chart $y=C_p X$ of the card, renamed $(t,x)$.
Take a smooth exact minimal graph with $|p|\le A_1$, $Q_p\ge q_1>0$,
$q=dF\in C(J,H^\infty(\mathbb R^3))$, $J$ closed, $0<|J|\le1$,
$2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$,
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$ and $\delta_p=E(|p|+E)$.
Here $E_{\gamma,0}=\|q(t_0)\|_{H^{1+\gamma}}$ at either face.
Use $\mu_l=2^l$, $P_l=\mathsf S_l-\mathsf S_{l-1}$,
$\mathsf S_l=\chi(-i\partial_x/\mu_l)$, $\mathsf S_{-1}=0$,
$q_l=P_l q$, $w_{ab}=\Theta(e_a,e_b)$ in the L0 frame and
$$
 \begin{aligned}
 B(t)^2&=\sum_{l\ge0}\mu_l\|q_l(t)\|_\infty^2,\qquad
 \mathcal I(J)=\int_J B^2\,dt,\\
 b_l&=\mu_l\sup_J\|q_l\|_2+\sum_{\alpha=0}^3\sup_J\|\partial_\alpha q_l\|_2,
 &D_j&=\sum_{l\ge0}\min(1,\mu_l/\mu_j)b_l,\\
 H_\gamma&=\|(\mu_l^\gamma b_l)_l\|_{\ell^2},
 & W_\gamma&=\|(\mu_l^\gamma\sup_J\|P_lw\|_2)_l\|_{\ell^2}.
 \end{aligned}
$$
Use $dt,dx$ and Euclidean component norms unless specified. All
constants and thresholds are uniform for smooth exact approximants
under these bounds, in $\gamma$, frequencies, truncations, faces,
intervals and higher norms. They can depend on the plane bounds,
cutoffs, fixed profiles and constant in (L2.2). Smoothness ensures
that the displayed norms are finite before absorption.

## Kernel and adjoint

Fix $|J|\mu_j^{1-\delta}>1$, so $j\ge1$ and $r=\mu_j^{-1}<|J|$.
Use the first closed half $J^+$ for $\iota=+1$ and the second $J^-$
for $\iota=-1$. At the midpoint both tests are defined. For
$P=(t,x)$, $R=(t',y)$, $h=R-P=(\tau,z)$ set
$$
 v=\mathsf S_jq(P),\quad \widehat e=e^{(j)}(P),\qquad
 r\vartheta=\widehat e^{-1}\big(h+U_v(F(R)-F(P)-v(h))\big).
$$
L0 and [L1-02, (B3)–(B4)](L1-02-reconstruction.md) give
$Q(p+C_p^Tq)\ge Q_p/2$, $|q|+|v|\lesssim E$,
$|U_v|\lesssim |p|+E$ and
$$
 |e-I_4|+|\widehat e-I_4|+|\mathbf g-m|+
 |\varrho_q-1|+|n-1|+|T-\partial_t|\lesssim\delta_p .
$$
For the partial frame sum (B4) through $j$, using
$\sum_l\|q_l(t)\|_\infty\lesssim E$.
The last two terms follow from $n^{-2}=-H_q^{00}$ and $T=-nH_q\,dt$.
Integrate $dF=q$ on the segment to get
$|r\vartheta-h|\lesssim\delta_p |h|$ on the whole slab.

Take $Z=r^{-4}\zeta(\iota\vartheta^0)\psi(\vartheta_{\rm sp})$ and
$Z_*$ with $\psi=-\Delta_x g_*$ replaced by $g_*$, exactly as in
the card. Their supports, those of their derivatives, and those of
the flat versions with $\vartheta=h/r$ lie in
$$
 \Omega^\iota_r=\{|h|<r/3,\quad r/64<\iota\tau<r/8\}.
 \tag{M2}
$$
Indeed $|\vartheta|\le\sqrt{17}/16$ on the profile support and
$1/32\le\iota\vartheta^0\le1/16$. Choose $\varepsilon$ so the
relative error above is at most $1/64$. For $t\in J^\iota$ this
leaves both input time faces strictly outside the support, including
for $t$ at an endpoint of its half. Each formula can be differentiated
from within the closed half. The sign of $\ell_0$ is unrestricted,
and the argument retains the time components of all four columns.

Write $dV(R)=\varrho_q(R)\,dt'\,dy=n\,dt'\,d\mu_g$,
$a=\int Z\,dV$, $a_*=\int Z_*\,dV$ over $J\times\mathbb R^3$,
$\alpha=a/a_*$ and $K=Z-\alpha Z_*$. With
$Z_{\rm fl}=r^{-4}\zeta(\iota\tau/r)\psi(z/r)$, the two uncorrected
profiles differ from their respective flat versions in $dt'\,dy$
by at most $C\delta_p r^{-4}\mathbf 1_{\Omega^\iota_r}$,
by the mean value bound and the density estimate. Their flat
integrals are $0,1$ for either sign. Hence $a=O(\delta_p)$,
$a_*=1+O(\delta_p)\ge1/2$ and $|\alpha|\lesssim\delta_p$. Thus
$$
 \big|\varrho_q(R)K(P,R)-Z_{\rm fl}(h)\big|
 \lesssim\delta_p r^{-4}\mathbf 1_{\Omega^\iota_r},\qquad
 \int K\,dV=\int Z_{\rm fl}\,dt'\,dy=0.
 \tag{M3}
$$

The adjoint on this support is $e_c^*=-e_c-\operatorname{div}_{\mathbf g}e_c$,
where $\operatorname{div}_{\mathbf g}e_c=\varrho_q^{-1}
\partial_\alpha(\varrho_q e_c^\alpha)=\mathbf D_\alpha e_c^\alpha$.
For fixed $P$ the integration by parts in $R$ has no boundary terms
by (M2). Define
$$
 \mathscr C_c=e_c^P+e_c^R+(\operatorname{div}_{\mathbf g}e_c)(R),\qquad
 A_j(t)=r^{-1}\int_{J\cap[t-r,t+r]} B(s)^2\,ds .
$$
Then $e_c^P a=\int\mathscr C_c Z\,dV$ and likewise for $a_*$.
By (L2.2) and the L0 full derivative bound,
$$
 |\mathscr C_c Z|+|\mathscr C_c Z_*|
 \lesssim r^{-4}\mathbf 1_{\Omega^\iota_r}
             \big(B(t)^2+B(t')^2+A_j(t)\big).
$$
The term $r^{-1}\int_{[t,t']_*} B^2$ is dominated by $A_j(t)$.
After integration the $B(t')^2$ term costs $C A_j(t)$ since
the spatial section has volume $O(r^3)$. Consequently
$$
 e_c^P\alpha=a_*^{-1}\int(\mathscr C_c Z-\alpha\mathscr C_c Z_*)\,dV,
 \qquad |e_c^P\alpha|\lesssim B(t)^2+A_j(t).
$$
For $\mathcal T f=\int K f(R)\,dV$ the full scalar commutator is
$$
 \begin{aligned}
 [e_c,\mathcal T]f
 &=\int \mathscr C_c K\,\big(f(R)-f(P)\big)\,dV,\\
 \mathscr C_c K
 &=\mathscr C_c Z-\alpha\mathscr C_c Z_*-(e_c^P\alpha)Z_*,
 &\int\mathscr C_c K\,dV&=0,\\
 |\mathscr C_c K|
 &\lesssim r^{-4}\mathbf 1_{\Omega^\iota_r}
             \big(B(t)^2+B(t')^2+A_j(t)\big).
 \end{aligned} \tag{M4}
$$
The quotient derivative supplies the last term needed for cancellation.
In particular the $R$ time derivative in this computation uses graph
volume, with no derivative of the input density estimated separately.

## Fixed displacements and the one-form equation

For each $h\in\Omega^\iota_r$, $J_\tau=J\cap(J-\tau)$,
$\delta_h f(P)=f(R)-f(P)$, one has
$$
 \sup_{t\in J_\tau}\|\delta_h w(t)\|_2\lesssim D_j,\qquad
 \int_{J_\tau}\|\delta_h\mathcal S(t)\|_2\,dt
       \lesssim\mathcal I(J)D_j .
 \tag{M5}
$$
For the first, expand $w=\sum_l\mathsf F(q,e)\partial_xq_l$ by
[L1-02, (B1)–(B2)](L1-02-reconstruction.md). For $l>j$ use both
values at cost $Cb_l$. For $l\le j$ the derivative in any coordinate
costs at most
$C(\|\partial\mathsf F\|_3\|\partial_xq_l\|_6+
\|\partial_x\partial q_l\|_2)\lesssim\mu_l b_l$
by (B10) and spatial Bernstein, also for $\partial_tq_l=P_l\partial_tq$.
Integrate along the segment in $J$ and use translation invariance in $x$.
For the second use [L0-04, (7)](L0-04-result.md) with the undensitized
scalar source $\mathcal S_b=(m^{ca}e_c w_{ab},e_c w_{ab}-e_a w_{cb})$.
Both signs use the actual time derivative of the cutoff slope in L0.

Let $V=V^\iota=\mathcal T w$. By (M3)–(M5) and Minkowski,
$$
 \begin{aligned}
 \sup_{J^\iota}\|V\|_2&\lesssim D_j,\\
 \|[e_c,\mathcal T]w(t)\|_2
   &\lesssim r^{-4}D_j\int_{\Omega^\iota_r}
       \big(B(t)^2+B(t+\tau)^2+A_j(t)\big)\,dh
    \lesssim D_j\big(B(t)^2+A_j(t)\big),\\
 \|\mathcal T\mathcal S\|_{L^1_{J^\iota}L^2_x}
   &\lesssim r^{-4}\int_{\Omega^\iota_r}
           \int_{J_\tau}\|\delta_h\mathcal S(t)\|_2\,dt\,dh
     \lesssim\mathcal I(J)D_j .
 \end{aligned} \tag{M6}
$$
Here $J^\iota\subset J_\tau$ on this fixed set of displacements,
$dh=d\tau\,dz$, and $\int_J A_j(t)\,dt\le2\mathcal I(J)$ by Fubini.
Taking $\sup_h$ inside the last time integral would exceed the
available conclusion of L0.

Put $G_b=V_{ab}(e^{-1})^a{}_\alpha\,dy^\alpha$ at $P$. Then
$$
 \begin{aligned}
 \mathbf D^\alpha(G_b)_\alpha
 &=\mathcal T(m^{ca}e_c w_{ab})+m^{ca}[e_c,\mathcal T]w_{ab}
                       -m^{ca}G_b(\mathbf D_{e_c}e_a),\\
 dG_b(e_c,e_a)
 &=\mathcal T(e_c w_{ab}-e_a w_{cb})
      +[e_c,\mathcal T]w_{ab}-[e_a,\mathcal T]w_{cb}-G_b([e_c,e_a]).
 \end{aligned}
$$
The last two geometric subtractions cost $CB^2D_j$ in $L^2_x$
by L0. In particular the bracket needs the full connection.
The deformation of the multiplier $e_0$ alone controls neither
the skew part nor the spatial columns. With
$\mathcal LG=(\mathbf D^\alpha G_\alpha,dG)$ this proves (L2.3),
$$
 \sum_b\|\mathcal LG_b\|_{L^1_{J^\iota}L^2_x}\lesssim\mathcal I(J)D_j .
 \tag{M7}
$$

## Additive variation

Take $S[G]=G\otimes G-\frac12\mathbf g\,H_q(G,G)$ and
$\mathfrak j_b^\alpha=-S[G_b]^\alpha{}_\beta e_0^\beta$. For each half put
$$
 \mathcal M^\iota(t)=2\sum_b\int S[G_b]\!(T,e_0)\,d\mu_g
                   =2\sum_b\int\varrho_q\mathfrak j_b^0\,dx .
$$
In the $e$ frame, $2S[G_b]\!(e_0,e_0)=\sum_a|V_{ab}|^2$.
Since $T=e_0+O(\delta_p)$ and $d\mu_g=(\varrho_q/n)\,dx$,
$$
 \mathcal M^\iota(t)=\|V^\iota(t)\|_2^2(1+O(\delta_p)),\qquad
 \left|\sqrt{\mathcal M^\iota(t)}-\|V^\iota(t)\|_2\right|
      \lesssim\delta_p D_j.
$$
For fixed $j$ these forms are smooth up to one-sided derivatives and
continuous in $L^2_x$. Indeed one can differentiate the defining
integrals in $P$ on compact sets. For continuity in $L^2_x$ the
kernel times the density in displacement variables is bounded by
$Cr^{-4}\mathbf 1_{\Omega^\iota_r}$ and the translated $w$
is continuous in $L^2_x$, so dominated convergence applies.

Writing $(f_b,K_b)=\mathcal L G_b$, the volume divergence is
$$
 \mathbf D_\alpha\mathfrak j_b^\alpha
  =-G_b(e_0)f_b-(G_b)^\alpha e_0^\beta(K_b)_{\alpha\beta}
       -\tfrac12 S[G_b]^{\alpha\beta}\,{}^{(e_0)}\pi_{\alpha\beta}.
$$
[L1-01, (C1)–(C4)](L1-01-current.md) gives the upper face minus
the lower after spatial exhaustion, with vanishing cutoff cost
$O(R_0^{-1}|J|D_j^2)$ at radius $R_0$. Sum the four columns and
use (M6)–(M7). For $\eta>0$ the absolutely continuous mass gives
$$
 \begin{aligned}
 \left|\partial_t\sqrt{\mathcal M^\iota+\eta^2}\right|
 &\lesssim
 \frac{\|V^\iota\|_2}{\sqrt{\mathcal M^\iota+\eta^2}}
       \left(B(t)^2\|V^\iota\|_2+\sum_b\|\mathcal LG_b\|_2\right)
 \quad\text{a.e.},\\
 \left|\sqrt{\mathcal M^\iota(t)}-\sqrt{\mathcal M^\iota(t_*)}\right|
 &\lesssim \mathcal I(J)D_j,\qquad t,t_*\in J^\iota .
 \end{aligned} \tag{M8}
$$
In the second line integrate in either direction and let $\eta$
decrease to zero, including at zero mass. This retains coefficient
one on the starting root. Replacing $B(t)^2\|V^\iota\|_2$ by
$CB(t)^2 D_j$ before integration avoids any exponential here.

## Comparison on the same slice

Put $\psi_r(z)=r^{-3}\psi(z/r)$ and $Y(t)=\psi_r*w(t)$.
By (M3) and (M5) subtract $w(P)$ from the input of the difference
kernel. The evenness of $\psi$ and the absolute time Jacobian $r$
for $\tau=\iota rs$ yield
$$
 \left\|V^\iota(t)-\int\zeta(s)Y(t+\iota rs)\,ds\right\|_2
       \lesssim\delta_p D_j.
$$
On columns let $\mathcal D z=(\partial_i z_i,(\partial_i z_0)_i)$,
skew-adjoint in $dx$. [L1-02, (B11)–(B12)](L1-02-reconstruction.md)
at each time gives
$$
 \|(\partial_t-\mathcal D)Y\|_2\lesssim\delta_p\mu_jD_j .
$$
Here $\psi_r$ and its spatial derivative have compact support and
sizes $O(r^{-3})$ and $O(r^{-4})$, so (B11) uses $\beta=0$.
For clarity, the leading flat matrix is
$w_*=\mathsf F(0,I_4)\partial_xq$. Its $00$ entry is
$a_0\partial_i q_{{\rm sp},i}$, $a_0=Q_p^{-1/2}$. By $dq=0$
the only residual entries are $0i,i0$, equal to
$a_0\partial_i(\partial_t q_{\rm t}-\partial_h q_{{\rm sp},h})$,
where $h$ here is a summed spatial index. By (B1) the parentheses
are $C\partial_xq$ with $\|C\|_\infty+\|\partial C\|_3\lesssim\delta_p$,
as for $w-w_*=(\mathsf F-\mathsf F(0,I_4))\partial_xq$ by (B3), (B10).
For $\psi_r*\partial_\alpha(C\partial_i q_l)$ the cost at $l\le j$
is $C'\delta_p\mu_l b_l$ as in (M5). For $l>j$, expand
$$
 (\partial_\alpha C)\partial_iq_l
   -(\partial_i C)\partial_\alpha q_l+\partial_i(C\partial_\alpha q_l).
$$
The first two terms use $L^3\cdot L^2\subset L^{6/5}$
on the slice and $\|\psi_r\|_{3/2}\lesssim\mu_j$. The third uses
$\|\partial_i\psi_r\|_1\lesssim\mu_j$. The sum over all inputs
costs $C'\delta_p\sum_l\min(\mu_l,\mu_j)b_l$ even for two high
factors returning to low output. Only the spatial derivative moves
to the kernel. The time derivative is the actual one on the exact
graph, with all mixed terms in (B1).

For $\tau_*=\iota rs$ in this average, Duhamel gives
$$
 Y(t+\tau_*)-e^{\tau_*\mathcal D}Y(t)=
 \int_0^{\tau_*} e^{(\tau_*-\sigma)\mathcal D}
                  (\partial_t-\mathcal D)Y(t+\sigma)\,d\sigma .
$$
This signed segment stays in $J$. Unitarity and $|\tau_*|\le r/16$
give (L2.4),
$$
 \mathcal A_j^\iota f=\int\zeta(s)e^{\iota rs\mathcal D}(\psi_r*f)\,ds,
 \qquad
 \|V^\iota(t)-\mathcal A_j^\iota w(t)\|_2\lesssim\delta_p D_j .
 \tag{M9}
$$
This is a comparison of exact fields with constant Fourier tests.
It introduces no new graph evolution or paradifferential equation.

## Annulus, midpoint and frequency tails

Use $\widehat f(\xi)=\int e^{-ix\cdot\xi}f(x)\,dx$,
$d\xi=\rho^2d\rho\,d\omega$, $\xi=\rho\omega$, $\rho>0$.
The symbol of $\mathcal D$ is $i\begin{pmatrix}0&\xi^T\\ \xi&0\end{pmatrix}$.
Write $\Pi_\pm$ for the orthogonal projections onto
$(1,\pm\omega)/\sqrt2$ and $\Pi_{\rm st}$ for the projection
onto $\{(0,z):z\perp\omega\}$. The corresponding eigenvalues are
$\pm i\rho$ and $0$. With $Z_0(a)=\int\zeta(s)e^{ias}\,ds$,
$$
 \widehat{\mathcal A_j^\iota f}(\xi)=
 |r\xi|^2\widehat g_*(r\xi)
 \big(Z_0(\iota r\rho)\Pi_++Z_0(-\iota r\rho)\Pi_-+\Pi_{\rm st}\big)
 \widehat f(\xi).
$$
At $\xi=0$ the symbol vanishes. Since
$Z_0(-a)=\overline{Z_0(a)}$, the two tests have exactly the same
norm by orthogonality, including the two stationary dimensions.
For $r\rho\le2$ one has $\widehat g_*(r\xi)\ge\cos(1/2)$ and
$\operatorname{Re} Z_0(\pm r\rho)\ge\cos(1/8)$ by evenness of
$g_*$, support, nonnegativity and unit integrals. Thus for $j\ge1$,
$$
 \|P_j f\|_2\lesssim \mathfrak a_j(f),\qquad
 \mathfrak a_j(f)=\|\mathcal A_j^+ f\|_2=\|\mathcal A_j^- f\|_2 .
 \tag{M10}
$$
Indeed $1/2\le r\rho\le2$ on the spatial output annulus.
Equality is for norms. The signed multipliers themselves can differ.

By (M8)–(M10) and the mass comparison,
$|\mathfrak a_j(w(t))-\mathfrak a_j(w(t_*))|
\lesssim(\delta_p+\mathcal I(J))D_j$ on either closed half.
At the midpoint $\mathfrak a_j$ is the same for both signs.
With at most two comparisons, from either face,
$$
 \sup_J\|P_j w\|_2\lesssim
 \mathfrak a_j(w(t_0))+(\delta_p+\mathcal I(J))D_j .
 \tag{M11}
$$
The use of $\mathcal I(J)$ on both halves costs only an absolute
factor. No subdivision depending on $j$ occurs.

For the initial bound split $f=\sum_{l\ge0}P_l f$.
The symbol is bounded by $C_m\min((r\rho)^2,(r\rho)^{-m})$
for any fixed $m>0$ by smooth compact support. Consequently
$$
 \begin{aligned}
 \mu_j^\gamma\mathfrak a_j(f)
 &\lesssim_m\sum_{l\ge0}
 \begin{cases}
 2^{-(2-\gamma)(j-l)},& l\le j,\\
 2^{-(m+\gamma)(l-j)},& l>j
 \end{cases}
 \mu_l^\gamma\|P_l f\|_2 ,\\
 \mu_j^\gamma D_j
 &=\sum_{l\ge0}
 \begin{cases}
 2^{-(1-\gamma)(j-l)},& l\le j,\\
 2^{-\gamma(l-j)},& l>j
 \end{cases}
 \mu_l^\gamma b_l .
 \end{aligned} \tag{M12}
$$
The first upper estimate also works for $j=0$ with $r=1$ as a flat
test. Both bounds include the ball input and all high inputs, with
no restriction of the corrected kernel to an output annulus.
For the true ball output use [L1-04, (11)](L1-04-result.md).
The quadratic zero would preclude (M10) on the ball. As a flat
test of the low input power, take an $L^2$-normalized packet in
the $+$ eigenline with smooth Fourier support near
$\xi=(3/4)\mu_l\omega_0$, of radius $\mu_l/16$, and its conjugate
reflection for real data. For $0\le l\le j$ the same cosine bounds
give $\mathfrak a_j(f)\simeq 2^{-2(j-l)}$ on this packet. It tests
the multiplier alone.

Take the $\ell^2_j$ norm after the suprema in (M11). Discrete
Young with $m=2$ in (M12), finite overlap and Plancherel bound the
first sequence by $C\|w(t_0)\|_{H^\gamma}\lesssim E_{\gamma,0}$
by [L1-04, (2)](L1-04-result.md), and the second by $C H_\gamma$.
The kernels sum uniformly in the card range. This proves (L2.1).
The second sum also gives the full commutator bound
$$
 \left\|\left(\mu_j^\gamma
    \|[e_c,\mathcal T_j^\iota]w\|_{L^1_{J^\iota}L^2_x}
          \right)_{|J|\mu_j^{1-\delta}>1}\right\|_{\ell^2}
 \lesssim\mathcal I(J)H_\gamma
$$
by (M6). The same sum works in (M7) and for the comparison errors
with $\delta_p$ in place of $\mathcal I(J)$ in (M9).

## Absorption and iteration

Combine the disjoint index sets of (L2.1) and L1-04 (11) and use
L1-04 (2), retaining $\|P_0q(t_0)\|_2$. For a fixed $C_1\ge1$,
$$
 W_\gamma+H_\gamma\le C_1 E_{\gamma,0}
           +C_1(\delta_p+\mathcal I(J))H_\gamma .
 \tag{M13}
$$
Take $\varepsilon$ small so $C_1\varepsilon(A_1+\varepsilon)\le1/4$.
On each closed subinterval $I$ with $\mathcal I(I)\le\kappa=1/(4C_1)$
apply (M13) anew using the suprema, tests, midpoint and index split
of $I$. This gives $W_\gamma(I)+H_\gamma(I)\le2C_1\|q(t_I)\|_{H^{1+\gamma}}$
at either starting face $t_I$. This is the first smallness requirement
on the integrated mass. The condition $\mathcal I(J)\le1$ alone
does not ensure absorption in (M13).

Partition from either face by increments $\kappa$ of $\int B^2$,
with a last piece of mass at most $\kappa$ and at most
$K=1+\lfloor\mathcal I(J)/\kappa\rfloor$ pieces. By finite overlap
$\sup_I\|q(t)\|_{H^{1+\gamma}}\le C_2 H_\gamma(I)$ with $C_2\ge1$.
Hence on piece $a\ge1$ the starting trace is bounded by
$(2C_1 C_2)^{a-1} E_{\gamma,0}$. For each frequency the global
supremum is bounded by the sum over pieces, including separately
every derivative in $b_l$. Minkowski and the geometric sum over
$a\le K$ give (M1). All constants are independent of the smooth
approximant. This argument assumes no uniform estimate of $\mathcal I$
from initial data and yields no construction, stability or uniqueness.

## Inputs

SHA-256 prefixes identify the versions used. Only the indicated
project results, the chord hypothesis and elementary calculations
enter the proof.

| File | Locator | Version |
|---|---|---|
| [Card](L2.md) | (L2.1)–(L2.4), profiles and hypotheses | 585378C78709 |
| [Local notation](../notes/notation.md) | Chart, frames, spatial blocks | F19C3033D2F3 |
| [Parent notation](../../notes/notation.md) | Graph, slice, and curvature | CC6E497A2751 |
| [Parent energy](../../notes/energy.md) | F0 and F1, comparison of derivatives and current | A666B27E3CDD |
| [L0 result](L0-04-result.md) | (1), (2), (7)–(9) | D3AA92EC7352 |
| [L1 current](L1-01-current.md) | (C1)–(C4) | 5E965E162F25 |
| [L1 reconstruction](L1-02-reconstruction.md) | (B1)–(B4), (B10)–(B12) | 3A8E1E07937E |
| [L1 result](L1-04-result.md) | (2), (11) | C6F2E0B6C6CA |
