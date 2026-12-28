# L8-01 · The outer derivative as a one-form

24 December 2026 · Independent derivation for [L8.A and the jets in C](L8.md)

**Result.** Equation (L8.1) holds at $m=2,3$. The one-form
norm on each slice is equivalent to the homogeneous slope norm
of order $m$. The proof of equivalence below works at any fixed
order with an order-dependent smallness threshold. At $m=4$
there is already a genuine term of type
$\Theta\,\mathbf D\Theta\,\mathbf D\Theta$ in the trace.

## Geometry and conventions

Use the chart $y=C_p X$ renamed $(t,x)$ on the original slices,
$|p|\le A_1$, $Q_p\ge q_1>0$, $Q(p+C_p^Tq)\ge Q_p/2$.
Take a smooth exact graph with $q=dF\in C(J,H^\infty)$ on a
closed $J$, $0<|J|\le1$, $2/3\le\gamma\le3/4$,
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$ sufficiently small.
The identities and slice bounds here require no integrated mass
bound. Use one-sided derivatives at both faces.

Set $H=H_q=\mathbf g^{-1}$, $U=H(\ell+q)$, $a=a_q$.
Use the upward unit normal $a(-m^{-1}(p+C_p^Tq),1)$ in physical
ambient components, with $m^{-1}$ here the flat dual. Use the
future orientation $T=-nHdt$, $n^{-2}=-H^{00}$,
$\partial_t=nT+\beta_{\rm sh}$ and the positive oriented L0 frame
$e_0,\ldots,e_3$ with future $e_0$. The measures are
$$
 dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g,\qquad
 \varrho_q=Q_p^{-1/2}/a .
$$
For regular optical levels use $L'=Hdu$, $b^{-1}=-T(u)$,
$L=bL'=T+N$, $\underline L=T-N$ and
$dV_{\mathbf g}=nb\,dt\,d\mu_\gamma\,du$. All norm estimates
use positive component lengths and $dx,dt$. In particular
$\mathcal V=\Theta_{\rho\sigma}\Theta^{\rho\sigma}$ is signed.

By [L0-01 (G1)–(G10)](L0-01-geometry.md),
$a,n,\varrho_q\simeq1$, $\mathbf g=m+O(E)$, $e=I_4+O(E)$,
$|\beta_{\rm sh}|\lesssim E$, and
$\|\mathbf D e(t)\|_\infty\lesssim B(t)^2$ with
$B^2=\sum_{j\ge0}2^j\|P_j q\|_\infty^2$ including the ball.
All coefficient functions of the slope used below have bounded
derivatives on the small coefficient ball at every fixed order.
Constants can depend on the plane bounds, fixed order and cutoffs,
uniformly in $\gamma$ in this range, higher norms, truncations,
interval lengths and time direction.

## Ordered trace and curl

For a covariant tensor $Z_I$ write $I_r[\sigma]$ for the list
with entry $i_r$ replaced by $\sigma$. Use ordered derivatives,
outermost first. In graph coordinate slots put
$$
 (\mathcal R_{\mu\nu}Z)_I
 =-\sum_r \mathbf R^\sigma{}_{i_r\mu\nu} Z_{I_r[\sigma]},
 \qquad \mathbf R_{\lambda\kappa\mu\nu}
 =\Theta_{\lambda\mu}\Theta_{\kappa\nu}
   -\Theta_{\lambda\nu}\Theta_{\kappa\mu}.
 \tag{A1}
$$
Indeed the flat ambient derivative of the tangent map splits
into the induced connection and the normal part $\Theta=a\partial q$.
The derivative of the unit normal is tangential with coefficients
$-\Theta_\mu{}^\lambda$ by orthogonality. Commuting the ambient
derivatives gives (A1) on vector slots and
$\mathbf D_\mu\Theta_{\nu\kappa}=\mathbf D_\nu\Theta_{\mu\kappa}$
from the normal component. Duality gives the displayed minus sign
for each covariant slot. Thus
$\mathbf D_\mu\mathbf D_\nu Z-\mathbf D_\nu\mathbf D_\mu Z
=\mathcal R_{\mu\nu} Z$, including the cancellation of the two
connections on the interchanged derivative indices by zero torsion.

Write $S=\mathbf D\Theta$, $M=\Theta H\Theta$ and
$M_3=MH\Theta$ in matrix notation. Minimality and Codazzi give
$\mathbf D^\nu\Theta_{\nu\beta}=0$, $S$ symmetric and trace free,
$\mathbf{Ric}=-M$. With $\square_{\mathbf g}$ the covariant trace
$\mathbf D^\nu\mathbf D_\nu$ on tensors,
$$
 \begin{aligned}
 (\square_{\mathbf g}\Theta)_{\alpha\beta}
 &=\mathbf D_\alpha(\mathbf D^\nu\Theta_{\nu\beta})
    +H^{\rho\nu}(\mathcal R_{\rho\alpha}\Theta)_{\nu\beta}\\
 &=\mathbf{Ric}^\sigma{}_\alpha\Theta_{\sigma\beta}
   -H^{\rho\nu}\mathbf R^\sigma{}_{\beta\rho\alpha}\Theta_{\nu\sigma}\\
 &=-(M_3)_{\alpha\beta}-\mathcal V\Theta_{\alpha\beta}
               +(M_3)_{\alpha\beta}
 =-\mathcal V\Theta_{\alpha\beta}.
 \end{aligned}                                                     \tag{A2}
$$
Here $H^{\rho\nu}\mathbf R^\sigma{}_{\nu\rho\alpha}
=-\mathbf{Ric}^\sigma{}_\alpha$ by antisymmetry in the first pair.

To commute one more derivative, first exchange the inner two
derivatives of the triple and then the outer two. Metricity gives
$$
 \begin{aligned}
 (\square_{\mathbf g}\mathbf D Z)_{\alpha I}
 -(\mathbf D_\alpha\square_{\mathbf g} Z)_I
 &= \mathbf D^\nu(\mathcal R_{\nu\alpha}Z)_I
        +H^{\rho\nu}(\mathcal R_{\rho\alpha}\mathbf D Z)_{\nu I}\\
 &=\mathbf{Ric}^\sigma{}_\alpha(\mathbf D_\sigma Z)_I\\
 &\quad-\sum_r\big[
    (\mathbf D^\nu\mathbf R^\sigma{}_{i_r\nu\alpha})Z_{I_r[\sigma]}
   +2\mathbf R^\sigma{}_{i_r\nu\alpha}
               (\mathbf D^\nu Z)_{I_r[\sigma]}\big].
 \end{aligned}                                                     \tag{A3}
$$
The Ricci term acts on the slot $\nu$ of $\mathbf D Z$.
Differentiating the two Gauss products before contracting gives
$$
 \mathbf D^\nu\mathbf R^\sigma{}_{\beta\nu\alpha}
 =\Theta^{\sigma\nu}S_{\nu\beta\alpha}
             -\Theta_\beta{}^\nu S_\nu{}^\sigma{}_\alpha .
$$
The other two terms vanish by the divergence of $\Theta$.
For $Z=\Theta$ put $A_\alpha=\Theta^{\rho\sigma}S_{\alpha\rho\sigma}$
so $\partial_\alpha\mathcal V=2A_\alpha$. Substituting in
(A3) gives the symmetric expression
$$
 \begin{aligned}
 (\square_{\mathbf g}S)_{\alpha\beta\delta}
 ={}&-\mathcal V S_{\alpha\beta\delta}
  +\sum_{\mathrm{cyc}(\alpha,\beta,\delta)}
   \left(-2A_\alpha\Theta_{\beta\delta}
        -M_\alpha{}^\sigma S_{\sigma\beta\delta}
        +2\Theta_\beta{}^\sigma\Theta_\delta{}^\rho
                                      S_{\alpha\sigma\rho}\right).
 \end{aligned}                                                      \tag{A4}
$$
For instance the differentiated curvature on $\beta$ contributes
$-M_\delta{}^\nu S_{\nu\alpha\beta}
+\Theta_\beta{}^\nu\Theta_\delta{}^\sigma S_{\alpha\nu\sigma}$.
The cyclic sum has three terms even on repeated indices.
Taking the $\beta,\delta$ trace gives cancellation of
$-4A^\beta\Theta_{\alpha\beta}$ against $4A^\beta\Theta_{\alpha\beta}$
and $-2M^{\beta\delta}S_{\alpha\beta\delta}$ against
$2M^{\beta\delta}S_{\alpha\beta\delta}$.

For $m\ge2$ let $W=\mathbf D^{m-2}\Theta$, $V_m=\mathbf D W$,
and write $[Z]_A$ for evaluation of the last $m$ slots on the
ordered L0 columns $e_{a_1},\ldots,e_{a_m}$, $0\le a_i\le3$.
Define $w_A=[W]_A$, $G_{A,\nu}=[V_m]_{\nu A}$. In
$K_{\mu\nu A}$ sum the $m$ evaluations of $(V_m)_{\nu I}$
in which one column at a time is replaced by $\mathbf D_\mu e_{a_i}$.
The covariant product rule yields
$$
 \begin{aligned}
 \mathbf D^\nu G_{A,\nu}
   &=[\square_{\mathbf g}W]_A+H^{\mu\nu}K_{\mu\nu A},\\
 (dG_A)_{\mu\nu}
   &=[\mathcal R_{\mu\nu} W]_A + K_{\mu\nu A}-K_{\nu\mu A},\\
 |G|&\simeq_m |V_m|,\qquad |K|\lesssim_m B^2 |G|.
 \end{aligned}                                                     \tag{A5}
$$
For example, before evaluation at $m=3$ the curl is
$$
 -\mathbf R^\sigma{}_{\alpha\mu\nu}S_{\sigma\beta\delta}
 -\mathbf R^\sigma{}_{\beta\mu\nu}S_{\alpha\sigma\delta}
 -\mathbf R^\sigma{}_{\delta\mu\nu}S_{\alpha\beta\sigma}.
$$
This includes the curvature on the first derivative slot.
The frame terms use the entire connection including the time rows.
Only after (A5) may one take components in a variable frame.
For example the trace is the sum over the two free derivative
slots evaluated on $(e_c,e_c)$ with weights $(-1,1,1,1)_c$.
Equivalently for $(L,\underline L,E_1,E_2)$ with orthonormal
section tangents, the weights are $-1/2$ for each of the two
opposite null orders and $1$ for each tangential diagonal.
On the left this uses $(\mathbf D_X G_A)(Y)=X(G_A(Y))-G_A(\mathbf D_X Y)$.

The exact comparison with a free Hessian slot at $m=3$ is
$$
 (\mathbf D_\nu\mathbf D_\alpha\Theta)_{\beta\delta}
 =(\mathbf D_\alpha\mathbf D_\beta\Theta)_{\nu\delta}
        +(\mathcal R_{\nu\alpha}\Theta)_{\beta\delta}.
$$
Codazzi interchanges the inner derivative and the Hessian slot
after one commutation. Thus the trace correction is the first
term on the right of the first line of (A3) with $Z=\Theta$.
For the curl the correction is
$\mathbf D_\mu(\mathcal R_{\nu\alpha}\Theta)_{\beta\delta}
-\mathbf D_\nu(\mathcal R_{\mu\alpha}\Theta)_{\beta\delta}$.
At $m=2$ symmetry of $S$ allows the permutation directly.

Combining (A1)–(A5) proves
$$
 |\mathcal L G|\lesssim_m B^2 |G|+|\Theta|^2 |W|,\qquad m=2,3 .
 \tag{A6}
$$
For any fixed $m\ge2$ the second summand can be replaced by
$$
 \sum_{i_1+i_2+i_3=m-2,\ i_j\ge0}
       |\mathbf D^{i_1}\Theta|\,|\mathbf D^{i_2}\Theta|\,
       |\mathbf D^{i_3}\Theta| .                                  \tag{A7}
$$
Indeed (A3) differentiates the preceding cubic, adds
$\mathbf R\,\mathbf D Z$ terms on every slot, and adds
$(\mathbf D\mathbf R) Z$. For the step to $m\ge3$ use
$Z=\mathbf D^{m-3}\Theta$. Gauss counts exactly $m-2$
derivatives across the three factors, with no derivatives of $H$
in the covariant contractions. The curl in (A5) already has
orders $(0,0,m-2)$.

## Spatial recovery on a slice

Put $h_{\alpha\beta}=\partial_\alpha q_\beta$,
$r_\alpha=U^\sigma h_{\alpha\sigma}$. All time derivatives are
first eliminated by
$$
 \partial_t q_i=\partial_i q_{\rm t},\qquad
 \partial_t q_{\rm t}
 =-\big(2H^{0i}\partial_i q_{\rm t}
             +H^{ij}\partial_i q^{\rm sp}_j\big)/H^{00},
 \qquad q_{\rm t}=\partial_t F.
 \tag{A8}
$$
This follows from $dq=0$ and $H^{\alpha\beta}h_{\alpha\beta}=0$.
In particular $\partial_t\partial_x^\lambda q
=\partial_x^\lambda(\mathsf A^i(q)\partial_i q)$ with $\mathsf A^i$
given by (A8). Apply this identity recursively before taking norms.

The tangent part of the constant ambient vertical vector is $U$ in
the chart, giving $\mathbf\Gamma^\sigma_{\mu\nu}=U^\sigma h_{\mu\nu}$.
Differentiating the determinant and $U=H(\ell+q)$ gives
$$
 \partial_\mu\log a=-r_\mu,\qquad
 \partial_\mu U^\sigma=a^2 H^{\sigma\rho} h_{\mu\rho}-r_\mu U^\sigma .
$$
Here $1-(\ell+q)(U)=a^2$ from the squared normal projection.
Consequently, with cyclic summation over $(\alpha,\beta,\delta)$,
$$
 \begin{aligned}
 S_{\alpha\beta\delta}&=a P_{\alpha\beta\delta},\qquad
 P_{\alpha\beta\delta}
 =\partial_\alpha h_{\beta\delta}-\sum_{\rm cyc} r_\alpha h_{\beta\delta},\\
 (V_3)_{\mu\alpha\beta\delta}/a
 &=\partial_\mu P_{\alpha\beta\delta}-r_\mu P_{\alpha\beta\delta}
      -\sum_{\rm cyc}h_{\mu\alpha}U^\sigma P_{\sigma\beta\delta},\\
 \partial_\mu r_\alpha
 &=U^\sigma\partial_\mu h_{\alpha\sigma}
      +a^2 H^{\sigma\rho}h_{\mu\rho}h_{\alpha\sigma}-r_\mu r_\alpha .
 \end{aligned}                                                     \tag{A9}
$$
These identities retain all terms linear in the tilt.

By (A8) and the product rule each entry of $V_m$ is a sum
of $A(q)\prod_{\nu=1}^d\partial_x^{\lambda_\nu} q_{\beta_\nu}$
with $k_\nu=|\lambda_\nu|\ge1$, $\sum_\nu k_\nu=m$.
Each ordinary derivative raises the total by one, and each
connection in a new slot adds one differentiated factor.
For all spatial $i_1,\ldots,i_m$ and any final slot $\beta$,
$$
 (V_m)_{i_1\ldots i_m\beta}
 = a\partial_{i_1}\cdots\partial_{i_m}q_\beta+\mathfrak r_{i_1\ldots i_m\beta}.
 \tag{A10}
$$
The remainder has $d\ge2$, with $A(q)=O_m(|p|+|q|)$ for $d=2$.
Indeed a quadratic term first arises from differentiating $a$
or inserting one connection, each bearing $U$. Subsequent
derivatives of coefficients add factors. In (A9) the two
remainder types at order three are thus bounded by
$C((|p|+|q|)|\partial_xq||\partial_x^2q|+|\partial_xq|^3)$.

Write $D_m=\|\partial_x^m q\|_2$ with all ordered spatial
derivatives, so $D_m=\|q\|_{\dot H^m}$. To verify the product
estimate set $Z_k=\|\partial_x^k q\|_{2m/k}$ for $0<k\le m$,
$Z_0=\|q\|_\infty$. Integration by parts in one derivative of
each entry of $\partial_x^k q$ against
$|\partial_x^k q|^{2m/k-2}\partial_x^k q$ gives
$Z_k^2\le C_m Z_{k-1}Z_{k+1}$ for $0<k<m$ by Hölder.
Approximation by compact smooth arrays in high Sobolev norms
justifies the integration. Comparing
$\log Z_k-k(m-k)\log(C_m)/2$ with its endpoint chord gives
$Z_k\lesssim_m Z_0^{1-k/m}D_m^{k/m}$, with zero data trivial.
For $d$ factors the cost in $L^2$ is $C_m E^{d-1}D_m$.
In particular
$$
 \|V_m\|_2\lesssim_m D_m,\qquad
 \|\mathfrak r\|_2\lesssim_m (|p|+E)E D_m,\qquad
 \|G\|_2\simeq_m D_m.                                             \tag{A11}
$$
The last comparison uses $\inf a>0$ in (A10) and absorption,
choosing a single small threshold for $m=2,3$.
This argument works before spatial projection, including arbitrary
returns to the ball. The undifferentiated slope is needed at
low frequency. Plancherel gives
$\|q\|_{H^m}\simeq_m\|P_0q\|_2+\|G\|_2$
since $P_0=1$ on $|\xi|\le1$. The slope conservation
in [L1-01 (C8)–(C10)](L1-01-current.md) controls this ball by
$C\|q(t_0)\|_2$ from either face.

To see the loss in dropping it, take horizontal data
$F(0,x)=\eta R^{1/2}\psi(Rx)$, $\partial_t F(0)=0$ with
$0<R<1$ and a fixed real Schwartz $\psi$ supported in Fourier
space in $1/2\le|\xi|\le1$. Then $P_0q=q$ on that slice and
$\|q\|_2=\eta\|\partial_x\psi\|_2$ while $D_m=O(\eta R^m)$.
This is a test of recovery on compatible data.

## Independent coordinate and sign checks

The following tests concern local jets. The explicit graphs used
for them need only a neighborhood of the marked point.
On every affine graph in its normalized chart, $u=x\cdot\omega-t$
with $|\omega|=1$ gives $n=b=1$ and
$L=L'=\partial_t+\omega\cdot\partial_x$. All differentiated
graph tensors vanish. At $p=0$, take $F=f(u)$ with nonzero
$f''$ and $f'''$. Then $Q=1$, $Hdu=L'$, $U=f'L'$ and
$\mathbf Ddu=0$. Hence
$\mathbf D^k\Theta=f^{(k+2)}du^{\otimes(k+2)}$ and
$\mathcal V=\mathbf R=0$ with $\Theta\ne0$. The covariant trace
and curl both vanish before frame contraction. For a separate
signed test, at $p=q=0$ choose $h_{01}=h_{10}=\kappa$ only.
Then $\mathcal V=-2\kappa^2$ and (A2) gives
$(\square_{\mathbf g}\Theta)_{01}=2\kappa^3$.

### A tilted graph with nonzero derivative of curvature

In physical coordinates take the local graph
$$
 \phi(X)=\log\cosh(t_*+X^0)-\log\cos X^1,\qquad
 p_0=\tanh t_*\ne0,\quad p_{\rm sp}=0.
$$
It solves the equation since
$(1+\phi_1^2)\phi_{00}=(1-\phi_0^2)\phi_{11}$ and
$\phi_{01}=0$. In the normalized chart put
$c=(1-p_0^2)^{-1/2}$, $d=cp_0$, $c^2=1+d^2$.
Then $X^0=ct$, $X^1=x^1$. The two active components of
$\ell+q$ and the nonzero components of $h$ are
$$
 v_0=c\tanh(t_*+ct),\quad v_1=\tan x^1,\qquad
 H_0=h_{00}=c^2-v_0^2,\quad H_1=h_{11}=1+v_1^2 .
$$
The scalar symbols $H_0,H_1$ here denote Hessian entries.
In this calculation $a=(H_0/c^2+v_1^2)^{-1/2}$ and
$(U^0,U^1)=a^2(-v_0/c^2,v_1)$. At the origin
$q=0$, $\Theta_{00}=\Theta_{11}=c$, and
$S_{000}=S_{011}=cd$ up to symmetry with all other entries zero.
In particular $\mathbf R_{0101}=c^2$ and
$\mathbf{Ric}_{LL}=c^2$ at $L=T+\partial_2$.

Here is a check with ordinary graph derivatives, independent
of the commuted wave identity. By (A9) the four components
of $S$ near the origin are
$$
 \begin{aligned}
 S_{000}&=a(-2v_0 H_0-3U^0 H_0^2),&
 S_{001}&=-a U^1 H_0 H_1,\\
 S_{011}&=-a U^0 H_0 H_1,&
 S_{111}&=a(2v_1 H_1-3U^1 H_1^2).
 \end{aligned}
$$
Let $Z_{\mu\alpha\beta\delta}=(\mathbf D_\mu S)_{\alpha\beta\delta}$.
Along $x^1=0$ the entries $Z_{0011},Z_{1111}$ are respectively
$c(c^2+v_0^2)/\sqrt{H_0}$ and $-c/\sqrt{H_0}$.
At the origin $Z_{1001}=-c$. Thus the signed trace on
$\Theta_{11}$ is $-Z_{0011}+Z_{1111}=-2c^3$ and the curl on
$\Theta_{01}$ is $Z_{0101}-Z_{1001}=2c^3$.

At zero,
$\partial_{11}S_{011}=cd(2-3c^2)$,
$\partial_1 S_{001}=-c^3$ and
$\partial_1 U^1=c^2$. Therefore
$\partial_1 Z_{1011}=\partial_{11}S_{011}
-2\partial_1(H_1 U^\sigma S_{0\sigma1})=cd(2-7c^2)$.
Also $\partial_1 Z_{0111}=\partial_0\partial_1 S_{111}
=cd(2-9c^2)$ since $\mathbf\Gamma^\sigma_{01}=0$.
Using $\mathbf\Gamma^0_{00}=\mathbf\Gamma^0_{11}=-d$
as the only nonzero symbols at zero gives
$$
 \begin{aligned}
 (\mathbf D_0 Z)_{0011}
   &=\partial_0 Z_{0011}+2dZ_{0011}=cd(5+6d^2),\\
 (\mathbf D_1 Z)_{1011}
   &=\partial_1 Z_{1011}+dZ_{0011}+2dZ_{1001}=cd(-6-5d^2),\\
 (\mathbf D_0 Z)_{1111}&=\partial_0 Z_{1111}=-cd,\\
 (\mathbf D_1 Z)_{0111}
   &=\partial_1 Z_{0111}+3dZ_{0011}=-cd(4+3d^2).
 \end{aligned}
$$
This yields
$$
 (\square_{\mathbf g} S)_{101}=-11 c^3 d,\qquad
 (\mathbf D_0 Z)_{1111}-(\mathbf D_1 Z)_{0111}=3c^3d.             \tag{A12}
$$
For the trace with $\alpha=1$, $(\beta,\delta)=(0,1)$,
the terms in (A3) from $\mathbf D_\alpha\square_{\mathbf g}\Theta$,
Ricci, differentiated curvature, and the twice occurring curvature
are respectively $-2,-1,-4,-4$ in units of $c^3d$.
Each of the three slots in the curl contributes $c^3d$.
In particular swapping a derivative into the free Hessian position
without its correction would change the test.

### The first mixed cubic

At $p=q=0$ take data equal to
$F(0,x)=r(x^1)^2/2$, $\partial_tF(0,x)=z(x^1)^2/2$
near zero, extended by a fixed compact smooth cutoff. Use (A8)
recursively for the compatible jets. At zero the only components
up to symmetry are $\Theta_{00}=\Theta_{11}=r$,
$S_{000}=S_{011}=z$. The array $\mathbf D S$ is independent
of $z$ there. Indeed the first slope variation of $H$ vanishes
at zero and its second coordinate derivatives depend only on
the Hessian. Differentiating the equation twice determines
the fourth height derivatives with two or more time indices
from $r$ and the fourth derivatives with at most one time index,
which vanish. The same independence holds for
$\partial\mathbf\Gamma$ and $\partial^2 a$, with
$\mathbf\Gamma=\partial a=0$ at zero.

By (A4), $(\square_{\mathbf g}S)_{000}=-11r^2 z$.
The part of $\mathbf D_0(\square_{\mathbf g}S)_{000}$ where
the derivative hits a $\Theta$ factor equals $-22r z^2$
since $S_{0\alpha\beta}$ has the same diagonal pattern as
$\Theta_{\alpha\beta}$ with $r$ replaced by $z$.
In (A3) on $S$ the terms containing $\mathbf D S$ are
independent of $z$. The differentiated curvature terms
vanish here because $S_{\sigma00}$ is supported on $\sigma=0$
and $\mathbf D^\nu\mathbf R^0{}_{0\nu0}=0$ at the point.
Thus $(\square_{\mathbf g}\mathbf D S)_{0000}$ contains
the displayed nonzero quadratic dependence on $z$.
This rules out reducing (A7) to the extreme orders
$(0,0,2)$ by a pointwise tensor identity.

## Boundary and sources

For $m=2,3$ the first estimate still needed after (A6) and
(A11) is (L8.3), namely
$$
 \||\Theta|^2 W\|_{L^1_K L^2_x}
 \ \lesssim\ |K|^{2\gamma-1} H_\gamma(K)^2
       \big(\sup_K\|G\|_2+\|\mathcal L G\|_{L^1_K L^2_x}\big)
$$
on closed $K\subset J$ of positive length with $\mathcal I(K)\le1$.
The analogous estimate on each mixed source in (A7) is needed
at higher orders. These are separate spacetime questions.
The coordinate tests above check the derivation internally.
Fresh review belongs to the L8 cycle.

| File | Locator and use | SHA-256 prefix |
|---|---|---|
| [Local notation](../notes/notation.md) | Physical and normalized slopes, frames and signs, spatial blocks | F19C3033D2F3 |
| [Parent notation](../../notes/notation.md) | Graph, slice, and curvature, optical functions | CC6E497A2751 |
| [Frame](L0-01-geometry.md) | (G1)–(G10), normalized coefficients, solved equation and full columns | C4F7A45D3F07 |
| [Current](L1-01-current.md) | (C8)–(C10), slope ball | 5E965E162F25 |
| [Parent comparison](../../tex/evolution.tex) | ev:system, ev:interpolation, ev:jets, ev:commute, ev:cubic, ev:frame | 8E3D0C10B86B |
| [Two-dimensional comparison](../../tms-2d/tex/higher.tex) | eq:hecomm, eq:hetrace, eq:hecubic, eq:heforms, eq:heerror, eq:heorders, eq:herows | FA1A0EAC016B |

The comparisons keep a Hessian slot free. Equations (A1)–(A5)
recompute the derivative order and signs on four columns.
Equations (A8)–(A11) use three-dimensional spatial norms.
No outside result is imported.
