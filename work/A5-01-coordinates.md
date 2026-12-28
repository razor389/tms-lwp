# A5-01 · Returning to the original graph slices

21 December 2026 · [Card](A5.md) · [Result](A5-01.md) · [Conventions](../notes/notation.md)

## Constant affine coordinates

Let $\phi(t,x)=p_0t+p_{\rm sp}\cdot x+f(t,x)$ be the original
timelike minimal graph on $J_x=[t_0,t_1]$, $|J_x|\le1$. Take
$|p|\le A_1$, $Q_p=1+m^{-1}(p,p)\ge q_1>0$, $r=df$ and
$r\in C_{J_x}H^\infty_x$. Define
$$
 \begin{gathered}
 D_p=(I+p_{\rm sp}p_{\rm sp}^T)^{1/2},\qquad
 d=\det D_p=\sqrt{1+|p_{\rm sp}|^2},\qquad
 d_{\max}=\sqrt{1+A_1^2},\\
 n_p=\sqrt{Q_p}/d,\qquad \beta_p=p_0D_p^{-2}p_{\rm sp},\qquad
 y=(\tau,z)=C(t,x)=(n_pt,D_p(x+\beta_pt)),\qquad J=n_pJ_x .
 \end{gathered}
$$
The spatial eigenvalues are $1,1,d$ and $\sqrt{q_1}/d_{\max}\le n_p\le1$.
The mixed row of $C^Tm C$ is $(D_p^2\beta_p)^T=p_0p_{\rm sp}^T$.
The time-time entry is
$-Q_p/d^2+p_0^2|p_{\rm sp}|^2/d^2=-1+p_0^2$. Thus
$C^Tm C=m+p\otimes p$, $\det C=\sqrt{Q_p}$, and $C,C^{-1}$ are
uniformly bounded. We retain every original slice and $|J|\le1$.
For $F=f\circ C^{-1}$ and $q=d_y F$, at corresponding points
$$
 q=C^{-T}r,\qquad q_\tau=n_p^{-1}(r_0-\beta_p\cdot r_{\rm sp}),\qquad
 q_{\rm sp}=D_p^{-T}r_{\rm sp},\qquad
 r_0=n_p q_\tau+\beta_p\cdot D_p^T q_{\rm sp}. \tag{C1}
$$

For clarity, subscripts $x,y$ below indicate the two spacetime charts.
Put $\ell=C^{-T}p$ and $\varrho=\sqrt{|\det\mathbf g|}$ in each.
Then
$$
 \begin{aligned}
 \mathbf g_x&=C^T\mathbf g_y C,\qquad
 \mathbf g_y=m+\ell\otimes q+q\otimes\ell+q\otimes q,\\
 \varrho_x&=\sqrt{Q(p+C^Tq)}=\sqrt{Q_p}\,\varrho_y,\qquad
 \Theta_x=C^T\Theta_y C,\qquad
 \Theta_y=\frac{\partial_y^2 F}{\sqrt{Q(p+C^Tq)}} .
 \end{aligned} \tag{C2}
$$
The constant Hessian rule and upward graph normal give the last
two identities. Contracting with the inverse metric gives exactly
$\mathbf g_y^{\alpha\beta}\partial_\alpha q_\beta=0$.
Equivalently, in [L1-01 (3)](L1-01.md) write $Ey=(C^{-1}y,\ell(y))$,
$Z=(0,1)$, $\gamma_p=Q_p^{-1/2}$ and $\nu_p=\gamma_p(-m^{-1}p,1)$.
Since $E^T\bar m E=m$, pairing with $E,\nu_p$ gives
$Z=E\ell^\sharp+\gamma_p\nu_p$ and $m^{-1}(\ell,\ell)=1-\gamma_p^2$.
Here $\sharp$ uses $m^{-1}$. For a small test slope $v$ the vector
$(1+v(\ell^\sharp))\nu_p-\gamma_p E v^\sharp$ is orthogonal to
$E+Z\otimes v$, pairs with $Z$ to $\gamma_p$, and has square
$$
 (1+v(\ell^\sharp))^2+\gamma_p^2m^{-1}(v,v)=Q(p+C^T v)/Q_p .
$$
For the equality invert $C^{-T}m C^{-1}=m-\ell\otimes\ell$ by
a rank-one update. Normalization gives the same coefficient
$a_v=Q(p+C^T v)^{-1/2}$ as [A2-01-frame (R1)](A2-01-frame.md).
The tangential projection of $Z$ has components
$U_v=\mathbf g_v^{-1}(\ell+v)$, which also equal the slope derivative
of $\log\sqrt{|\det\mathbf g_v|}$ by the determinant derivative.
Consequently the Christoffel symbols are
$U_q^\mu\partial_{\alpha\beta}F$ in $y$, with vanishing contracted
trace on this graph.

With $T=-n\mathbf g^{-1}dt$ in $x$ and $d\tau$ replacing $dt$
in $y$, the normal, lapse and shift transform as
$$
 CT_x=T_y,\qquad n_x=n_p n_y,\qquad
 \beta_{{\rm sh},x}=\beta_p+n_pD_p^{-1}\beta_{{\rm sh},y}.
$$
Indeed $C\partial_t=n_p\partial_\tau+(D_p\beta_p)\cdot\partial_z$.
The spatial volume on corresponding slices satisfies
$d\mu_{g_x}=\sqrt{\det g_y}\,d\,dx$, and
$\varrho_x dt\,dx=\varrho_y d\tau\,dz$.
In particular $n_y=1+O(e)$, $\beta_{{\rm sh},y}=O(e)$ and both lapse
factors are bounded above and below for small
$e=\sup_J\|q\|_{H^{7/4}_z}$. Also $Q(p+C^Tq)\ge Q_p/2$ by Sobolev
embedding and the uniform plane bounds once $e$ is sufficiently small.

## Block estimates with translation

Using the Fourier transform with phase $-ix\cdot\xi$ gives
$$
 \widehat r(t,\xi)=d^{-1}\mathrm e^{it\beta_p\cdot\xi}
            C^T\widehat q(n_pt,D_p^{-T}\xi).
$$
Hence for each $l\ge0$, at corresponding times with the Bessel potential norm,
$$
 \|q\|_{H^l_z}\le d^{1/2}\|C^{-1}\|\|r\|_{H^l_x},\qquad
 \|r\|_{H^l_x}\le d^{l-1/2}\|C\|\|q\|_{H^l_z}. \tag{C3}
$$
Here the matrix norms are Euclidean. Strong continuity of translations
on $H^l$ follows by dominated convergence of the phases, so $q$ has
the required $C_J H^\infty_z$ regularity.

For corresponding covariant tensors $U_x,U_y$ of order $h=0,1,2$
and $1\le a,b_1\le\infty$,
$$
 \|P_j^x U_x\|_{L_t^{b_1}L_x^a}
 \le K_P\|C\|^h n_p^{-1/b_1}d^{-1/a}
      \sum_{\substack{k\ge0\\|k-j|\le M_0}}
       \|P_k^z U_y\|_{L_\tau^{b_1}L_z^a},\qquad
 M_0=2+\lceil\log_2 d_{\max}\rceil . \tag{C4}
$$
Indeed $|\xi|/d\le|D_p^{-T}\xi|\le|\xi|$, so a $j$-annulus
can only meet the displayed $k$-blocks. For a ball on either side
the same upper support and the annular lower bound on the other
side imply this range. Insert their partition of unity before the
outer projection. The translation commutes with spatial projections.
Use the uniform $L^1$ kernel bound $K_P$ of the outer projection,
the constant covariant matrices and the two Jacobians. This works
also for $b_1=\infty$ by taking the supremum on each input block.
The reverse comparison has the inverse matrices and reciprocal
Jacobian factors, with the same overlap range. The two families
of projections are constructed separately in their own charts.

Young's sequence inequality now gives the transfer of the $\ell^1$
and $\ell^2$ estimates in [the slab iteration (S6)](A5-01-slabs.md)
and [the return (R8)–(R9)](A5-01-return.md). For a factor $2^{lj}$
the extra cost is bounded by $(2M_0+1)2^{|l|M_0}$.
The [refined weights (E2)](A5-01-weights.md) have bounded ratios
on this range too, since $w'$ is bounded and
$(1+j)/(1+k)\le1+M_0$ there. The frame need only be built in $y$.
For $\mathcal Z_a^x=C^{-1}(\mathcal Z_a^y\circ C)$, the components
$\mathsf f_{ab}^x=\mathsf f_{ab}^y\circ C$ transform as scalars
in (C4). This makes no comparison with a frame built anew in $x$.

## Uniform thresholds and the input to L2

Let $K_{\rm in}\ge1$ bound $d^{1/2}\|C^{-1}\|$ over the planes.
Choose $e_b$ so $K_{\rm in}e_b$ lies below every normalized threshold
used above and in (S4), (R9), (E2). Under
$\sup_{J_x}\|r\|_{H^{7/4}}\le e_b$ set $E_0=\|r(t_0)\|_{H^{7/4}}$.
Then $e_0=\|q(n_pt_0)\|_{H^{7/4}}\le K_{\rm in} E_0$. In particular
already (R9) and (S6) imply [L2-01 (7)](L2-01.md) in $y$,
$$
 \sup_J\|q\|_{H^{7/4}}\lesssim E_0,\qquad
 \int_J(B^2+\|\Theta_y\|_{L^6_z}^2)\,d\tau
 \le X_J+|J|^{1/3}\left(\sum_j\|P_j^z\Theta_y\|_{L^3_J L^6_z}\right)^2
 \lesssim E_0^2 . \tag{C5}
$$
By (C3)–(C4), take $C_L\ge1$ bounding the product of the output
comparison, normalized estimates and $K_{\rm in}$ in the
[original-coordinate result](A5-01.md). For $E_0\le e_b/(2C_L)$
the slice bound improves to $e_b/2$ on every such existing interval.
Continuity precludes a first hit of $e_b$ there. This argument by
itself gives no control of a high norm needed for continuation.

## Tests

* **Unit ball.** Take normalized data $F(0)=0$,
  $\partial_\tau F(0,z)=\varepsilon R^{-3/2}h(z/R)$ with
  $0<\varepsilon\ll1$, $R\ge1$
  and nonzero real Schwartz $h$ supported in Fourier space in
  $|\xi|<1/4$. Then $\|P_0 q(0)\|_2=\varepsilon\|h\|_2$ and
  $\|q(0)\|_{H^{7/4}}\simeq_h\varepsilon$, but
  $\|\Theta_y(0)\|_{H^{3/4}}\lesssim_h\varepsilon/R$ by the spatial
  derivatives and the solved time slots. No uniform bound of the
  full slope by the second form alone can follow from the slice
  equations. This is a compatible data test.
* **Overlap at the ball.** For $p_0=0$, $p_{\rm sp}=\sqrt{63}\,e_1$
  the stretch in the first direction is $8$. A scalar with Fourier
  support in the two balls of radius $1/32$ at $\pm3e_1/4$ in $z$
  lies entirely in $P_0^z$. Its pullback in $x$ has zero $P_0^x$.
  The comparison needs the neighboring blocks in (C4).
* **Sign of the time component.** Locally take $p=(P,P,0,0)$ with
  $P>1$, so $Q_p=1$, $d=\sqrt{1+P^2}$, $n_p=1/d$ and
  $\beta_p^1=P^2/d^2$. Let $F=h(u)$ with
  $u=z^1-\tau=a t+d x^1$, $a=d-2/d>0$. Write
  $\rho=1+(2P/d)h'>0$. Directly
  $Q(d\phi)=\rho^2$ and
  $\mathbf g_x^{-1}du=(d\partial_t-a\partial_1)/\rho=L'$.
  This is null, so $\Theta_x=h''du\otimes du/\rho$ has zero
  trace. The future affine generator has $L'(t)=d/\rho$ and
  $b^{-1}=-T_x(u)=d/\sqrt{1+(P+d h')^2}$, so $L=bL'=T_x+N$.
  Formula (C1) gives $q_\tau=-h'$ even though $r_0=a h'$.
  For the plane normal $T_p=d(\partial_t-\beta_p^1\partial_1)$
  one has $T_p(u)=-1$. The stress of $r$ therefore satisfies
  $S[r]\big(T_x,\partial_t\big)=-a(h')^2/b$ and
  $S[r]\big(T_x,T_p\big)=(h')^2/b$. The coordinate time field can lose
  positivity. This exact local example makes no claim of a global
  Sobolev bound.
