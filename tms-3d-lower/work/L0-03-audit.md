# L0 · Independent review of the frame and source

24 December 2026 · [Card](L0.md) · [Conventions](../notes/notation.md)

## Independent calculation

I derived the powers and projection cancellation before reading the
local proofs. Use the inputs of L0, writing $E_t=\|q(t)\|_{H^{1+\gamma}}$,
$\sup_J E_t=E\le\varepsilon$ and $2/3<\gamma\le3/4$. The graph is smooth
and exact throughout $J$, including both faces, $0<|J|\le1$. Work in
the slice-preserving normalized chart with $dx,dt$ and positive component
norms. Constants are uniform over $|p|\le A_1$, $Q_p\ge q_1>0$, time,
truncations and higher graph norms. They can depend on the fixed cutoff,
$\gamma,A_1,q_1$ and the translation constant $C_0$.

### 1. The low output of two time derivatives

Write $d_j=\|q_j(t)\|_\infty$, $D_j^*=\sum_{r\le j}\mu_r d_r$,
$R_j=\|\partial s_j\|_\infty$ with all four partial derivatives, and
$\delta=\gamma-1/2$. Bernstein and Cauchy–Schwarz give
$$
 \sum_j d_j\lesssim_\delta E_t,\qquad
 D_j^*\lesssim\min(\sqrt{\mu_j}B,\mu_j E_t),\qquad
 \sum_j d_j D_{j+4}^*\lesssim B^2 .
$$
The last kernel on $r\le j+4$ is $2^{(r-j)/2}$ after extracting
$\sqrt{\mu_r}d_r\sqrt{\mu_j}d_j$. Widely separated annuli thus sum
even with many active scales.

The solved equation is $\partial_t q_{\rm t}=-(2H_q^{0i}\partial_iq_{\rm t}
+H_q^{ij}\partial_{ij}F)/H_q^{00}$. Also
$\partial_t q_i^{\rm sp}=\partial_i q_{\rm t}$. Thus
$\partial_t q=M_1(q)=A(q)\partial_xq$ and
$\partial_t^2 q=M_2(q)=C(q)\partial_x^2q+K(q)[\partial_xq,\partial_xq]$
for smooth coefficients on the uniform small ball. Both expressions
apply to the exact graph before taking $\mathsf S_l$.

Telescope $M_r(q)$ from $s_{l+4}$ upwards for $r=1,2$. For $k>l+4$,
in $C(s_k)\partial_x^r q_k$ (also with $A$ for $r=1$),
$\mathsf S_{k-4}C(s_k)$ gives zero output under $\mathsf S_l$ by support.
The complementary coefficient is bounded by
$O(\mu_k^{-1}D_k^*)$ by the first absolute moment of the kernel.
The other terms have a factor $q_k$ from differencing coefficients,
or $\partial_x q_k$ paired with a first derivative when $r=2$.
Use $\|\partial_x^2s_k\|_\infty\lesssim\mu_k D_k^*$ and
$(D_k^*)^2\lesssim\mu_k D_k^*$. Consequently
$$
 \|\mathsf S_l(M_r(s_k)-M_r(s_{k-1}))\|_\infty
 \lesssim\mu_k^{r-1}D_k^*
 \min\{d_k,\,\mu_l^{3/2}\|q_k\|_2\}.
 \tag{1}
$$
The second choice uses $L^2_x$ before low output Bernstein, including
comparable high inputs with arbitrary low output. The first choice
for $r=1$ gives $R_l\lesssim D_{l+4}^*+\sum_{k>l+4}d_k D_k^*$,
so $\sum_l d_l R_l\lesssim B^2$. The same holds with $R_{l-1}$.

For the second choice the tail in (1) costs at most
$$
 \mu_l^{3/2}E_t B\sum_{k>l+4}\mu_k^{r-3/2-\gamma}
 \lesssim_\delta E_t B\,\mu_l^{r-\gamma}.
$$
For $r=2$ the power of $\mu_k$ is $-\delta$, still $-1/6$ at
$\gamma=2/3$. The bottom term costs $O(\mu_l^{r-1}D_{l+4}^*)$.
Using $D_k^*\lesssim E_t\mu_k$ in (1) also gives
$R_l\lesssim E_t\mu_l$. Mixed derivatives use spatial Bernstein
on $\mathsf S_l\partial_t q$. Thus
$$
 R_l\lesssim\min(\sqrt{\mu_l}B,\mu_l E_t),\qquad
 \|\partial^2s_l\|_\infty\lesssim_\delta\mu_l^{3/2}B.
 \tag{2}
$$
No inverse derivative is applied to the ball.

### 2. Cancellation and the differentiated source

Let $v=s_l$, $v_-=s_{l-1}$, $w=q_l$, $P=I_4-U_v\otimes w$
and $D_{\alpha,l}=\mathbf D_\alpha^v Y_l$. For each coordinate $\alpha$
write $\partial=\partial_\alpha$ temporarily. Direct expansion gives
$$
\begin{aligned}
 D_{\alpha,l}-P D_{\alpha,l-1}
 &=\big[-(\partial U_v+U_v(\partial v\cdot U_v))\otimes w\\
 &\quad +(U_v-U_{v_-}+U_v(w\cdot U_{v_-}))\otimes\partial v_-\big]Y_{l-1}.
\end{aligned}
\tag{3}
$$
The bare row $\partial w$ cancels. Each summand on the right has a
factor of $w$ after expanding smooth differences.
Consecutive products of $P$ are bounded by $\exp(C\sum d_l)$.
Equations (1)–(3) imply, writing $D_l$ for all the entries,
$$
 \|D_l\|_\infty\lesssim
 \min(B^2,E_t\sqrt{\mu_l}B,E_t^2\mu_l),\qquad
 \|\partial D_l\|_\infty\lesssim \mu_l B^2.
 \tag{4}
$$
Indeed $\partial_\alpha Y_l=D_{\alpha,l}-\mathbf\Gamma_\alpha^v Y_l$
costs $O(\min(\sqrt{\mu_l}B,\mu_l E_t))$. Differentiating (3), each
inhomogeneous term costs $O(\mu_l B^2)$ by (2), including
$\|w\|_\infty\|\partial^2v\|_\infty$. Sum the weights $\mu_k$ for $k\le l$.

Metric compatibility gives
$\partial_\alpha G_l=D_{\alpha,l}^T\mathbf g_vY_l+
Y_l^T\mathbf g_v D_{\alpha,l}$.
Thus the normalized derivative is linear in $D_l$ with smooth coefficients
in $v,Y_l$. The trace of $\mathbf D\Theta$ vanishes by Codazzi and
minimality and its antisymmetrization vanishes by Codazzi. In
$e_c(\Theta(e_a,e_b))$ both connection slots therefore enter with a
plus before taking $m^{ca}$ trace or the $ca-ac$ difference. The density,
if used, is $\varrho_v$ inside the smooth coefficient. Hence the two
sources both have approximants of the form
$F_l=\mathfrak C(v,Y_l)[D_l,\partial_x v]$, using the solved time
row for $\Theta^{[l]}$ and the actual $\partial_t v$ in $D_l$.

Let $c_l(t)=\mu_l\|q_l\|_2+\sum_{\alpha=0}^3\|\partial_\alpha q_l\|_2$.
This is $\beta_l(t)$ of the synthesis. Its symbol $c_l$ denotes
$\sqrt{\mu_l}d_l$ there.
Expanding $\Delta_l F$ using (3) leaves smooth coefficients times
$$
 D_l\,\partial_x w,\qquad
 w\, D_{l-1}\partial_x v_-,\qquad
 w\,(\partial v,\partial v_-)\partial_x v_- .
$$
Derivatives of the smooth coefficients cost $O(\mu_l)$.
In the first term use $\|\partial\partial_x w\|_2\lesssim\mu_l c_l(t)$.
In the last two use $\|w\|_2\le c_l(t)/\mu_l$ and (2)–(4).
The product $D_{l-1}\partial_x v_-$ uses $B^2$ for $D_{l-1}$ and
$O(\mu_l E_t)$ for $\partial_x v_-$. Its differentiated spatial factor
obeys $\|\partial\partial_x v_-\|_\infty\lesssim\mu_l^2 E_t$.
At $l=0$ the preceding frame is $I_4$ and the preceding slope and
connection vanish. For each coordinate, including time, this gives
$$
 \|\Delta_l F\|_2+\mu_l^{-1}\|\partial\Delta_l F\|_2
 \lesssim B^2 c_l(t).
 \tag{5}
$$
The potentially dangerous $\partial_t^2 s_l$ occurs with $w$ and is
placed in $L^\infty_x$. No estimate on $\partial_t^2q_l$ in terms of
$c_l(t)$ alone enters (5).

### 3. Translations and the order of suprema

For either sign of $\tau$, $I_\tau+r\tau\subset I$ when $0\le r\le1$.
For fixed $h=(\tau,z)$, $|h|\le C_0 a$, apply (5) at the two endpoints
or integrate along the straight segment in the graph coordinates.
Translation in $x$ preserves $dx$. After integrating in $t$ and summing,
$$
 \int_{I_\tau}\|\delta_h F_{\rm src}\|_2\,dt
 \lesssim_{C_0}\int_I B^2\sum_l\min(1,a\mu_l)c_l(t)\,dt .
 \tag{6}
$$
The empty intersection contributes zero. Smoothness gives convergence
of the telescoping sources for each given graph. Since $c_l(t)\le b_l$,
this proves the card's form for every closed $I\subset J$.

For $\theta\in(0,1]$ put $a=\theta/\mu_j$. The $\mu_j^\gamma$-weighted
kernel on $\mu_l^\gamma c_l$ equals $\theta^\gamma$ times the lesser of
$(\theta 2^{l-j})^{1-\gamma}$ and $(\theta 2^{l-j})^{-\gamma}$.
Its shifted sum over $l-j\in\mathbb Z$ after removing $\theta^\gamma$
is bounded uniformly in $\theta$ for each $0<\gamma<1$, with constants
uniform in $\gamma$ on compact subintervals such as $[2/3,3/4]$.
This proves square summability
against $\|(\mu_l^\gamma b_l)\|_{\ell^2}$ if that majorant is used.

There is also a direct same-time estimate. For
$N_k=M_1(s_k)-M_1(s_{k-1})$, the mean value formula, Bernstein and
$\|\partial_x^r s_k\|_\infty\lesssim E_t\mu_k^r$ for $r=1,2$ give
$$
 \|N_k\|_2+\mu_k^{-1}\|\partial_xN_k\|_2\lesssim\mu_k\|q_k\|_2.
$$
For $k<l$ gain $\mu_l^{-1}$ on $\partial_xN_k$ from the output annulus.
For $k\ge l$ use the zeroth estimate. On $\mu_k^{1+\gamma}\|q_k\|_2$
the kernels for $\mu_l^\gamma\|P_l\partial_t q\|_2$ are
$2^{-(1-\gamma)(l-k)}$ for $k<l$ and $2^{-\gamma(k-l)}$ otherwise.
Both sum on the same range, so $\|(\mu_l^\gamma c_l(t))\|_{\ell^2}
\lesssim E_t$ with the same uniformity.
The right side of (6) is independent of $h$. Take the supremum for each
$j$ first, then apply Minkowski in $\ell^2$ and the shifted kernel bound
at each time. The result is
$$
 \left\|\left(\mu_j^\gamma
 \sup_{|h|\le C_0\theta/\mu_j}
 \int_{I_\tau}\|\delta_h F_{\rm src}\|_2\,dt\right)_j\right\|_{\ell^2}
 \lesssim_{C_0}\theta^\gamma\int_I B^2 E_t\,dt.
 \tag{7}
$$
No exchange of $\sup_J$ with $\ell^2$ was needed. As a diagnostic,
$K$ smooth time bumps with disjoint supports, each in a separate
well-separated annulus normalized to unit weighted size, have pointwise
sequence norm at most one but norm of block suprema comparable to
$\sqrt K$. This tests the norm inference alone and imposes no dynamics.

## Tests on the graph and on the supporting estimates

### Planes, a null profile and localization

For every admissible plane $q=0$ is exact with $\Theta=0$, $e=I_4$,
$n=1$ and $\varrho_q=1$ in this chart, including planes whose physical
shift is nonzero. At first order in a perturbation on a tilted plane,
$Y_l=I_4-(m^{-1}\ell)\otimes s_l+O(E_t^2)$ and $G_l=m+O(E_t^2)$.
The derivative of the displayed linear term cancels the linear
Christoffel term in each coordinate. Equation (3) controls the full
remainder without differentiating an unspecified error.

For a pointwise test take smooth $f$ with bounded small derivative,
$\xi=dx^1-dt$, $K=m^{-1}\xi$,
$F=f(x^1-t)$, $q=v\xi$, $v=f'(x^1-t)$, $r=\ell(K)$ and $1+rv>0$.
Then $\mathbf g_q K=(1+rv)\xi$, $\varrho_q=1+rv$ by the determinant,
and $H_q^{\alpha\beta}\partial_\alpha q_\beta=0$.
The profile is exact and timelike. Horizontal and tilted planes both
admit the parallel frame
$$
 \widetilde e=I_4-
 \left[\frac{v}{1+rv}m^{-1}\ell+
 \frac{v^2}{2Q_p(1+rv)^2}K\right]\otimes\xi.
$$
Indeed $1-m^{-1}(\ell,\ell)=Q_p^{-1}$ gives
$\widetilde e^T\mathbf g_q\widetilde e=m$,
and $U_q=(m^{-1}\ell)/(1+rv)+vK/(Q_p(1+rv)^2)$ gives
$\partial_\alpha\widetilde e=-(U_q\otimes\partial_\alpha q)\widetilde e$.
This nondecaying profile checks the signs only.

For localization multiply the height and velocity on the face $t=0$
by a fixed smooth cutoff equal to one on $|x|\le R$ and zero on
$|x|\ge2R$, taking the spatial slope of the cut height. At fixed $R$
and fixed smooth $f$ the initial norm can be made small by scaling
$f$ by a constant. Any smooth small solution with these data agrees
with the profile on $|x|<R-2|t|$ where both exist. Indeed the height
difference $W$ solves $H_q^{\alpha\beta}\partial_{\alpha\beta}W=
O(|\partial W|)$ with smooth bounded coefficients there. Multiply by
$-\partial_t W$ and integrate on shrinking balls. The density
$(-H_q^{00}|\partial_tW|^2+H_q^{ij}\partial_iW\partial_jW)/2$
is positive and the absolute boundary flux from integration by parts
is at most $(1+O(\varepsilon))$ times this density by closeness to
$m$. Speed two makes the moving boundary term nonpositive in either
time direction. The volume terms are bounded by a constant times the
energy, initially zero. This conditional comparison transfers no
nonlocal Fourier cutoff identity.

### Concentration and separated annuli

For exact localized tests take real Schwartz $f,g$ with Fourier
support in $3/4<|\xi|<5/4$, not both zero. At $t=0$ set
$$
 F(0,x)=\eta\lambda^{-1-\delta}f(\lambda x),\qquad
 q_{\rm t}(0,x)=\eta\lambda^{-\delta}g(\lambda x),\quad \lambda=2^j.
$$
Compatibility fixes $q_{\rm sp}$. Dilation gives
$E_0\simeq\eta$, $B(0)^2\simeq\eta^2\lambda^{1-2\delta}$,
and $c_l(0)\lesssim\eta\lambda^{-\gamma}$ for $\mu_l\simeq\lambda$
by the solved equation. Thus (5) costs at most
$C\eta^3\lambda^{2-3\gamma}$ there, constant in frequency at $2/3$.
This tests the upper bound and makes no assertion of saturation.
Summing finitely many such data at frequencies separated by factors
of at least $16$ gives $E_0^2\simeq\sum_j\eta_j^2$ and
$B(0)^2\simeq\sum_j\eta_j^2\mu_j^{1-2\delta}$. These comparisons
use bounded overlap and reconstruction over each cluster of at most
a fixed number of blocks. The kernel in §1 sums the cross terms
independently of the number of clusters.

The realization in [energy](L0-02-energy.md), (E15), works for both
these data and the modulated profiles below. In degree $j$ the support
radius is at most $2Mj$ by convolution from an initial radius $2M$.
The linear matrices are symmetric at zero. In Duhamel's formula the
worst derivative factor is canceled by
$$
 2Mj\int_0^{|t|}e^{2Mj s}\,ds\le e^{2Mj|t|}.
$$
The coefficient series has geometric bounds by the rational formulas
on the small ball, and $H^{1+\gamma}$ is an algebra by the Fourier
$L^1$ estimate for $1+\gamma>3/2$. The $m$-fold degree convolution of
$j^{-2}$ on positive integers costs $C^{m-1}j^{-2}$ by splitting the
two-factor sum at $j/2$. Dividing the product of the degree weights in
(E15) by the target weight leaves $(2\delta_{\rm data})^{m-1}$, with
$\delta_{\rm data}$ the small initial norm bound there. The series sums
at every spatial derivative order on $|t|\le c_*/M$ for fixed
$0<2c_*<\log 2$, since any fixed power of $j$ times
$(e^{2c_*}/2)^j$ is summable. The solved equation yields all time
derivatives. Integrating $q_{\rm t}$ recovers the given initial
height and the spatial rows preserve compatibility. Taking either half
of the interval realizes the same jet on either face as a smooth exact
graph, with uniform small norm and timelike margin.

### Returning high inputs and the first false strengthening

For $p_{\rm sp}=0$, $\ell=\kappa\,dt$, $F(0)=0$, $q_{\rm t}(0)=V$,
one has $\partial_t q_{\rm t}=0$, $\partial_t q_{\rm sp}=\partial_x V$
on the face. Here $H^{00}=-1/(1-2\kappa V-V^2)$ and differentiating
the mixed inverse row gives
$\partial_t H^{0i}=(\kappa+V)\partial_i V/(1-2\kappa V-V^2)$.
Thus
$$
 \partial_t^2 q_{\rm t}
  =(1-2\kappa V-V^2)\Delta_x V+2(\kappa+V)|\partial_x V|^2 .
$$
For $V=A\psi(x)\cos(Mx^1)$ take $\widehat\psi$ smooth, even,
nonnegative and supported in the radius $1/8$ ball. With
$\psi(0)=1$, $A=\eta M^{-1-\gamma}$ and $M\ge8$,
the ball sees $\mathsf S_0 q=\mathsf S_0\partial_t q=0$ but
$$
 \mathsf S_0\partial_t^2 q_{\rm t}
 =2\kappa A^2\left(M^2\psi^2+
       \tfrac12(|\partial_x\psi|^2-\psi\Delta_x\psi)\right).
 \tag{8}
$$
The linear and cubic terms miss this output. Only opposite modulations
in the quadratic terms contribute. For fixed $\kappa\ne0$ this disproves
$\|\partial_t^2 q_0\|_2\lesssim c_0(t)$ at the face. Here $q_0=P_0q$.
Even the version with $b_0$ fails by shrinking the adjacent time
interval for this fixed smooth graph. The factor $q_l$ in (3)
prevents this failure from passing to (5).

For a mixed tilt put $r=\ell_{\rm sp}$, $c=1-|r|^2$,
$D=1-2\kappa V-cV^2$ where $\kappa=\ell_0$.
The lapse squared at this jet is $D$ and the shift is $Vr$.
The solved coefficients on the time row are $2Vr$ and
$D I_3-V^2 r\otimes r$. The differential of the first in a slope
direction $h$ is $2(rh_0+(\kappa+cV)h_{\rm sp}-Vr(r\cdot h_{\rm sp}))$.
Consequently the divergence coefficient on $\partial_x V$ in (E5) is
$D I_3+3V^2 r\otimes r$ and the remainder is
$4(\kappa+cV)|\partial_x V|^2$. This verifies (E16) and gives exactly
(8) again. Now $\mathsf S_0\partial_t q_{\rm t}=
r\cdot\partial_x(A^2\psi^2/2)$ can be nonzero. Still $c_0(0)=O(A^2)$,
whereas (8) has $L^2$ size comparable to $|\kappa|A^2 M^2$ for large
$M$, also defeating the same-block bound. Write $\lambda=\mu_k$ and
$\Lambda_k=\sum_m\min(\mu_k,\mu_m)d_m$. The first
failed strengthening for nonzero $\ell_0$ is
$$
 \|\partial_t^2s_k\|_\infty\lesssim\mu_k\Lambda_k .
 \tag{9}
$$
Already for $k=0$, $\Lambda_0\simeq A$ in this test, giving ratio
$\gtrsim |\kappa|\eta M^{1-\gamma}$. The same calculation replacing
$\psi$ by $\psi(\lambda x)$ and $A$ by
$\eta\lambda^{3/2}M^{-1-\gamma}$, $M\ge8\lambda$, gives (E17)
and the ratio $\gtrsim|\kappa|\eta\lambda^{-1/2}M^{1-\gamma}$.
Thus dropping the time tilt term in (E14) fails for every admissible
plane with nonzero time tilt. The repair used for L0 is (2), or
(E6) with the high inputs displayed.

When $\ell_0=0$ the quadratic spatial tilt term in (E5) is a
divergence by symmetry of the third spatial derivatives of $F$.
Its low output costs $O(\lambda\Lambda_k)$ by (E4). For the cubic
error one can also split the differentiated factors above $k$ at
frequency $M_*$ in the norm weighted by the absolute cutoff kernel.
The squared cost is bounded by
$$
 C\left(M_*^2(\Lambda_k/\lambda)^2
       +\lambda^3 M_*^{-2\gamma}E^2\right).
$$
The first term uses $L^\infty$ up to $M_*$, the second uses $L^2$
above it. For $\Lambda_k>0$ choose
$M_*^{1+\gamma}=\lambda^{5/2}E/\Lambda_k$.
Multiplying by $\|q\|_\infty\lesssim\min(E,\Lambda_k)$ gives
$O(E^2\Lambda_k\lambda^{(3-2\gamma)/(1+\gamma)})$
by geometric interpolation. The factors at frequencies $\le\lambda$
cost $O(E\Lambda_k^2)$ after squaring, and mixed products are bounded
by the sum of the squares. This proves (9) at zero time tilt for
$2/3\le\gamma<1$, including equality without a logarithm.
For the supplementary example after (E17), the two high inputs and
one fixed low input give at the origin
$2c\eta^3 M^2/\lambda^2+O(\eta+\eta^3)$, since derivatives outside
the products hit the mean when a pair returns below the cutoff.
With $M=\lambda^{5/(2(1+\gamma))}$ the ratio to $\lambda\Lambda_k$
grows like $\eta^2\lambda^{(2-3\gamma)/(1+\gamma)}$ for each fixed
$1/2<\gamma<2/3$. This threshold applies only to (9).

## Findings on the submitted proofs

* **L0.1 is supported.** In (G6)–(G7) the projection discards the
  normal component with spacelike sign, giving a negative Gram
  increment. In (3) above, multiplying the vector coefficient of
  $\partial v_-$ by $\mathbf g_v$ gives $a_{v_-}^2 w$, and the other
  vector before its minus sign gives $a_v^2\partial v$.
  This recovers (G7) for each column. In (G9) the inverse square root
  is $m$-self-adjoint by its convergent series, so normalization is
  Lorentzian. Closeness to $I_4$ gives $dt(e_0)>0$ and
  $\det e=\varrho_q^{-1}$. Smooth spatial decay of dyadic norms and
  the solved equation give convergence in every fixed derivative
  norm on the given closed slab, including one-sided time derivatives.
  In (G4) and (E4) the $L^{3/2}$ output kernel costs $\mu_k$ and the
  derivative of the coefficient belongs to $L^3$. Thus the first
  derivative argument also covers high inputs above the cutoff.
* **L0.2 and its time derivative are supported.** The high pair in
  (G12), (E6) and (4) of the synthesis costs
  $2^{-(m-n)/2}\mu_m^{-\delta}(\sqrt{\mu_n}d_n)
  (\mu_m^{1+\gamma}\|q_m\|_2)$ for $n\le m$. Taking $m>k$ gains
  $\mu_k^{-\delta}$ before the $\mu_k^{3/2}$ output factor.
  The complementary pair costs
  $O(\mu_k^{1/2}B\,\mu_k^{1-\delta}E_t)$ in $L^\infty$, verifying
  (5) of the synthesis.
  In (E9)–(E11) both connection slots and the
  density are included. In (5) above, retaining only spatial
  derivatives allows $c_l(t)$ to be replaced by
  $\alpha_l(t)=\mu_l\|q_l(t)\|_2$ throughout by Bernstein on $w=q_l$.
  Thus both versions of (1) of the synthesis hold. The scaled time
  estimate needs no extra term beyond $B^2 c_l(t)$.
* **L0.3 is supported**, as are the bound against the sequence of
  separate suprema in (E13) and the integrated bound (9) of the
  synthesis. Section 3 above checks the time domains and the order
  of operations. The output argument there applied to (5) gives
  $\|F_{\rm src}(t)\|_{H^\gamma}\lesssim B(t)^2 E_t$ using its spatial
  version and placing $P_j$ on the increment only after differencing.

The core L0 bounds and the stronger translations hold by these proofs
for each fixed $1/2<\gamma<1$ with $\gamma$-dependent constants and
smallness threshold, uniform on compact subintervals including
$[2/3,3/4]$. At $1/2$ the initial absolute coefficient sum loses
summability. At $1$ the weighted first-difference kernel no longer
sums. Neither observation asserts a sharp regularity threshold for
the equation. No step needs $\mathcal I(J)\le1$. I found no
unsupported implication in the submitted proofs of L0.
The estimates leave open control of $\mathcal I(J)$ and
$\|(\mu_l^\gamma b_l)\|_{\ell^2}$ from data on one face, and give
no construction or comparison theorem for rough data.

## Versions checked

The inherited items specify notation and comparison formulas.
No analytic estimate was imported from the two-dimensional draft.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [L0](L0.md) | Allowed input, A–C | 134432C285CE |
| [Local notation](../notes/notation.md) | Physical and normalized slopes, frames and signs, spatial blocks | F19C3033D2F3 |
| [Parent notation](../../notes/notation.md) | Graph, slice, and curvature | CC6E497A2751 |
| [Frame](../../tms-2d/tex/frame.tex) | eq:projectstep, eq:gramframe | A6BE4BEB595F |
| [Reconstruction](../../tms-2d/tex/reconstruction.tex) | eq:reconnorm | B12A67F8A48D |
| [Source](../../tms-2d/tex/source.tex) | eq:srcslots, eq:srcapprox | EA594A34FD24 |
| [Translations](../../tms-2d/tex/translations.tex) | eq:trbounds | 0423841D8334 |
| [Geometry](L0-01-geometry.md) | (G1)–(G17), point checks | C4F7A45D3F07 |
| [Energy](L0-02-energy.md) | (E1)–(E17), supplementary threshold | 69B891CCC577 |
| [Synthesis](L0-04-result.md) | (1)–(9) | D3AA92EC7352 |
