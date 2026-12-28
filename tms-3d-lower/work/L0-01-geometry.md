# L0-01 · Successive projections on the graph

24 December 2026 · Geometry derivation and sign checks for [L0](L0.md)

**Result.** (L0.1) holds for all four columns and all four derivatives,
with one-sided derivatives on both time faces. The constants are uniform
for $2/3\le\gamma\le3/4$. The same proof works for each
$1/2<\gamma<2/3$ with $\gamma$-dependent constants. The differentiated
projection also gives the frame increments used in (L0.2). No bound on
$\mathcal I(J)$ enters.

## Chart, orientation and constants

Use the smooth exact graph, $J$, $E$, $B$ and cutoffs of
[L0](L0.md) and the [normalized chart](../notes/notation.md).
The affine chart $y=C_p X$, renamed $(t,x)$, preserves the physical
slices. Write covectors as rows when acting on vectors. In the ambient
metric $\bar m=m+dz^2$, the graph tangent map at perturbation slope $v$
and upward unit normal are
$$
 \mathcal E_v h=(C_p^{-1}h,(\ell+v)h),\qquad
 \nu_v=a_v(-m^{-1}(p+C_p^Tv),1),\qquad Z=(0,1).
$$
Indeed $\bar m(\nu_v,\nu_v)=1$, $\bar m(\nu_v,\mathcal E_v)=0$
and $\bar m(\nu_v,Z)=a_v>0$. The plane identity
$C_p^Tm C_p=m+p\otimes p$ gives
$$
 \mathcal E_v^T\bar m\mathcal E_v=\mathbf g_v,\qquad
 Z=\mathcal E_v U_v+a_v\nu_v,\qquad
 1-(\ell+v)(U_v)=a_v^2 .
 \tag{G1}
$$
Here $H_v=\mathbf g_v^{-1}$, $U_v=H_v(\ell+v)$, and the last equality
follows by pairing the middle one with $Z$. Since $\det C_p=\sqrt{Q_p}$,
the determinant of the rank-one update in physical coordinates gives
$\det\mathbf g_v=-Q(p+C_p^Tv)/Q_p=-\varrho_v^2$.

Use future $T_v=-n_v H_v\,dt$, $n_v^{-2}=-H_v^{00}$,
$\partial_t=n_v T_v+\beta_{{\rm sh},v}$ with the spatial shift retained.
The frame below has columns $e_0,\ldots,e_3$ with Gram matrix $m$,
$dt(e_0)>0$ and positive determinant. It need not have $e_0=T_q$.
For $v=q$ omit the subscript on $T,n$ and the slice metric $g$.
The measures are $dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$
and, on regular optical levels, $n b\,dt\,d\mu_\gamma\,du$ with
$L'=\mathbf g^{-1}du$, $b^{-1}=-T(u)$ and $L=bL'=T+N$.
The estimates below use $dx$ and positive Euclidean component norms.

The plane set $|p|\le A_1$, $Q_p\ge q_1>0$ is compact, with $C_p$
and $C_p^{-1}$ uniformly bounded. Take $r>0$ depending on this set so
that $|v|\le r$ implies $Q(p+C_p^Tv)\ge q_1/2$,
$-H_v^{00}\ge1/2$ and $\mathbf g_v=m+O(|v|)$ with spatial part
between $I_3/2$ and $2I_3$. All coefficient derivatives of any fixed
order are uniformly bounded there. Constants below may depend on
$A_1,q_1$, the fixed cutoffs and a positive lower bound for
$\delta=\gamma-1/2$. Take $E\le\varepsilon_*\le1$ small in terms of
these constants as detailed below. None depend on the higher norms,
time, interval length, levels or truncations.

## Spatial cutoffs and the actual time derivative

Write $q_{\rm t}$ for the time component, distinct from the ball
$q_0=P_0q$. The exact differential and minimality give
$$
 \partial_t q_r=\partial_r q_{\rm t}\quad(1\le r\le3),\qquad
 \partial_t q_{\rm t}=
 -\frac{2H_q^{0i}\partial_i q_{\rm t}
                    +H_q^{ij}\partial_i q_j^{\rm sp}}{H_q^{00}} .
 \tag{G2}
$$
Here $q_j^{\rm sp}$ means the $j$th spatial component. Thus
$\partial_t q=A^i(q)\partial_iq$ for smooth matrices, with no
restriction on the tilt. All products in (G2) are taken before
applying the spatial cutoff.

At a single time put $d_k=\|q_k\|_\infty$,
$c_k=\mu_k^{1/2}d_k$, $a_k^{\rm dy}=\mu_k^{1+\gamma}\|q_k\|_2$,
and
$$
 \Lambda_l=\sum_{k\ge0}\min(\mu_k,\mu_l)d_k,\qquad
 \Lambda_{-1}=0,\qquad B_{\le l}^2=\sum_{0\le k\le l}c_k^2.
$$
Finite overlap of the annuli and the ball gives
$\|(a_k^{\rm dy})\|_{\ell^2}\lesssim E$ by Plancherel.
Bernstein in three dimensions gives
$$
 d_k+\|\partial_x q_k\|_3
 \lesssim\mu_k^{3/2}\|q_k\|_2
 =\mu_k^{-\delta}a_k^{\rm dy},\qquad
 \sum d_k+\|\partial_x q\|_3
 \lesssim(1-2^{-2\delta})^{-1/2}E .
 \tag{G3}
$$
Choose $\varepsilon_*$ so the upper bound for $\sum d_k$ is at most
$r$. This places $q$ and every $s_l=\mathsf S_l q$ in the same ball.

For every uniformly smooth matrix $M$ on that ball and spatial $i$,
$$
 \|\mathsf S_l(M(q)\partial_i q)\|_\infty
       \lesssim\Lambda_l,\qquad
 \|\partial s_l\|_\infty\lesssim\Lambda_l,\qquad
 \partial=(\partial_t,\partial_x).
 \tag{G4}
$$
For an input $q_k$ with $k\le l$ the kernel $L^1$ bound costs
$C\mu_k d_k$. For $k>l$ write the output as
$$
 \partial_i\mathsf S_l(M(q)q_k)
       -\mathsf S_l((\partial_i M(q))q_k).
$$
The first term costs $C\mu_l d_k$. Bounding the second by the $L^2$
kernel and $\|\partial_i M(q)\|_2$ would cost $C\mu_l^{3/2}E d_k$,
losing $\mu_l^{1/2}$. Instead the $L^{3/2}$ kernel has norm
$C\mu_l$, and $\|\partial_i M(q)\|_3\lesssim E$ by (G3).
This includes inputs to both factors above the output cutoff even for
$l=0$. Use (G2) to obtain the time entry of (G4). In particular
$\partial_t s_l=\mathsf S_l\partial_t q$.

The normalized sequence is an exact convolution on extending $c$ by
zero to negative indices. Consequently
$$
 \mu_l^{-1/2}\Lambda_l=\sum_{k\ge0}2^{-|l-k|/2}c_k,\qquad
 \Lambda_l\lesssim\min(\mu_l^{1/2}B,E\mu_l),\qquad
 \sum_{k\le l}d_k\Lambda_k\lesssim
       \min(B_{\le l}B,E\Lambda_l).
 \tag{G5}
$$
The last bounds use $\ell^1*\ell^2\subset\ell^2$ followed by
Cauchy–Schwarz, or monotonicity and (G3). All sums here use one
slice.

## Projection and full connection

Set $s_{-1}=0$, $Y_{-1}=I_4$, $V_{-1}=\mathcal E_0$ and at a step
write $v=s_l$, $v_-=s_{l-1}$, $w=q_l=v-v_-$ with subscript $-$
for the preceding level. Let $\Pi_v=I_5-\nu_v\otimes\nu_v^\flat$
using the ambient dual. By (G1),
$$
 \begin{aligned}
 V_l&=\Pi_v V_-=\mathcal E_v Y_l,\qquad
 Y_l=P Y_-,\qquad P=I_4-U_v\otimes w,\\
 V_l-V_-&=a_v\nu_v\otimes(wY_-).
 \end{aligned}
 \tag{G6}
$$
Indeed $\mathcal E_{v_-}=\mathcal E_v-Z\otimes w$. Products of any
consecutive $P$ have norm at most $\exp(C\sum d_k)$, so
$\|Y_l-I_4\|_\infty\lesssim E$ by telescoping.

Every $s_l$ is closed in spacetime since the spatial cutoff commutes
with all coordinate derivatives, including the one-sided time
derivatives. Thus $\partial_\alpha\mathcal E_v=Z\otimes\partial_\alpha v$
has symmetric coordinate indices and its tangential part gives the
Levi-Civita symbols $\mathbf\Gamma^\sigma_{\alpha\beta}
=U_v^\sigma\partial_\alpha v_\beta$. For $0\le\alpha\le3$ put
$$
 D_{\alpha,l}=\partial_\alpha Y_l+
                    (U_v\otimes\partial_\alpha v)Y_l,\qquad
 D_{\alpha,-1}=0 .
$$
Then
$$
 \partial_\alpha V_l=\mathcal E_v D_{\alpha,l}
       +a_v\nu_v\otimes((\partial_\alpha v)Y_l),\quad
 \partial_\alpha\nu_v=-a_v\mathcal E_v H_v\partial_\alpha v,\quad
 \Pi_v\nu_{v_-}=a_{v_-}\mathcal E_v H_v w .
$$
The second identity follows by differentiating unit length and
orthogonality, the third by pairing $\nu_{v_-}$ with $\mathcal E_v$.
Project the derivative of (G6) by $\Pi_v$. The derivative of the
scalar row $a_v wY_-$ drops out and the preceding normal projects
with the positive sign above. Removing $\mathcal E_v$ gives
$$
 D_{\alpha,l}=P D_{\alpha,-}
 +\left[
 a_{v_-}^2(H_v w)\otimes\partial_\alpha v_-
 -a_v^2(H_v\partial_\alpha v)\otimes w
 \right]Y_- .
 \tag{G7}
$$
As a coordinate check, multiplying by $\mathbf g_v$ verifies
$U_v-PU_{v_-}=a_{v_-}^2H_v w$ since
$\mathbf g_v P=\mathbf g_{v_-}+w\otimes(\ell+v_-)$.
Differentiating $\mathbf g_v U_v=\ell+v$ gives
$\partial_\alpha U_v+(\partial_\alpha v)(U_v)U_v
=a_v^2 H_v\partial_\alpha v$. In the product rule for $P Y_-$
these are precisely the coefficients of $\partial_\alpha v_-$ and
$-w$ in (G7). In particular the time derivative of the new block
does not appear alone.

By (G4)–(G7),
$$
 \|D_l\|_\infty\lesssim\sum_{k\le l}d_k\Lambda_k
       \lesssim\min(B_{\le l}B,E\Lambda_l),\qquad
 \|\partial Y_l\|_\infty\lesssim\Lambda_l .
 \tag{G8}
$$
Here $D_l=(D_{\alpha,l})_{\alpha=0}^3$ contains every column.

## Lorentzian normalization and faces

Orthogonality and the spacelike sign of the discarded normal give
$$
 G_l=Y_l^T\mathbf g_vY_l,\qquad
 G_l-G_-=-a_v^2(wY_-)^T(wY_-),\qquad
 \|G_l-m\|_\infty\lesssim E^2.
$$
Decrease $\varepsilon_*$ so $\|m^{-1}G_l-I_4\|\le1/2$.
Set $C_l=C(G_l)=(m^{-1}G_l)^{-1/2}$ by the binomial series, which
converges there together with all fixed derivatives. The matrix
$m^{-1}G_l$ is $m$-self-adjoint. Thus $C_l^Tm=m C_l$ and
$C_l^TG_l C_l=m$. The frame $e^{(l)}=Y_l C_l$ satisfies
$\|e^{(l)}-I_4\|_\infty\lesssim E$. Choose the smallness constant so
this norm is at most $1/2$. Then $dt(e_0^{(l)})>0$,
$\mathbf g_v(T_v,e_0^{(l)})=-n_v dt(e_0^{(l)})<0$ and
$\det e^{(l)}=\varrho_v^{-1}$. In particular the time orientation
agrees with physical time because $n_p>0$.

Metric compatibility gives
$$
 \begin{aligned}
 \partial_\alpha G_l
  &= D_{\alpha,l}^T\mathbf g_vY_l+Y_l^T\mathbf g_v D_{\alpha,l},\\
 K_{\alpha,l}:=\mathbf D_\alpha^{v}e^{(l)}
  &=D_{\alpha,l} C_l+Y_l\,dC_{G_l}[\partial_\alpha G_l].
 \end{aligned}
 \tag{G9}
$$
Thus $K_{\alpha,l}$ depends linearly on $D_{\alpha,l}$ with smooth
coefficients of $(v,Y_l)$. It obeys the full first bound of (G8).
The matrix $(e^{(l)})^{-1}K_{\alpha,l}$ is $m$-skew by differentiating
orthonormality. Its entire positive component norm is controlled.

For the smooth graph, (G2) gives $\partial_t q\in C(J,H^r)$ for
every integer $r\ge0$ by differentiation and the product rule,
placing one spatial derivative factor in $L^2$ and the others in
$L^\infty$. Iterating gives all time derivatives with the same
property. The continuous extensions to the closed faces are the
inward one-sided derivatives by the fundamental theorem of calculus.
Thus at any fixed derivative order the $q_l$ decay faster than any
power of $\mu_l$ in $C(J,L^2\cap L^\infty)$ by frequency support.
The factors $P-I_4$ are summable in each bounded spacetime
$C^r$ norm, using uniform bounds for derivatives of $s_l$ at that
order. In the norm with factorial weights on derivatives the product
rule gives submultiplicativity, hence the products converge with
those derivatives. Composition gives convergence of $e^{(l)}$ to a
smooth frame $e$, also on both faces. These convergence statements
alone use higher norms. Passing to the limit in (G8)–(G9) proves
$$
 \|e-I_4\|_\infty\lesssim E,\qquad
 \|\mathbf D e(t)\|_\infty+
       \sup_{l\ge0}\|\mathbf D^{s_l} e^{(l)}(t)\|_\infty
          \lesssim B(t)^2 .
 \tag{G10}
$$

## A differentiated increment for L0.B

The only second derivatives of the cutoff needing a separate estimate
are $\partial_t^2s_l$. With $A^i$ from (G2), differentiation gives
$$
 \partial_t^2q=\partial_i(A^i(q)A^j(q)\partial_j q)+\mathcal R,\qquad
 \mathcal R=dA^i_q[\partial_t q]\partial_i q
                -dA^i_q[\partial_iq]\partial_t q.
 \tag{G11}
$$
The remainder has only a time component. For clarity, let
$z_i=\partial_i q_{\rm t}$, $W_{ij}=\partial_i q_j^{\rm sp}$,
$a=\partial_t q_{\rm t}$, $\kappa=\ell_0$ and $r_{\rm sp}=\ell_{\rm sp}$.
The symmetric choice of spatial coefficients in (G2) gives
$$
 \begin{aligned}
 (dA^i_0[h])_{00}&=2(\kappa h_i+\ell_i h_0),\\
 (dA^i_0[h])_{0j}&=-\ell_i h_j-\ell_j h_i-2\kappa h_0\delta_{ij}.
 \end{aligned}
$$
Indeed $dH_0[h]=-m^{-1}(\ell\otimes h+h\otimes\ell)m^{-1}$.
Substituting in (G11) yields
$$
 \mathcal R_{\rm t}
   =4\kappa(|z|^2-a\,\mathrm{tr} W)
    +r_{\rm sp}\cdot(z\,\mathrm{tr} W-Wz)
    +O(|q|\,|\partial_x q|^2).
$$
The spatial tilt term also equals
$\partial_i(q_{\rm t}(\ell_i\,\mathrm{tr}W-\ell_j W_{ij}))$
by the Hessian identity. All terms, including the time tilt, obey the
same absolute estimate in three dimensions. In fact
$$
 \begin{aligned}
 \||\partial_x q|^2\|_2
 &\lesssim\sum_{0\le n\le m}
       \|\partial_x q_n\|_\infty\|\partial_x q_m\|_2\\
 &\lesssim\sum_{0\le n\le m}
       2^{-(m-n)/2}c_n\,\mu_m^{1/2-\gamma}a_m^{\rm dy}
 \lesssim B E .
 \end{aligned}
 \tag{G12}
$$
Use the $\ell^1$ kernel and Cauchy–Schwarz. This includes $m,n>l$
and needs no cancellation after multiplication by the coefficients.
By (G2), $|\mathcal R|\lesssim|\partial_xq|^2$. The $L^2$ kernel of
$\mathsf S_l$ therefore costs $C\mu_l^{3/2}BE$ for this term. For
the divergence in (G11) use (G4) and spatial output Bernstein,
giving $C\mu_l\Lambda_l$. The mixed and spatial derivatives follow
from the same output support applied to (G4). Thus
$$
 \|\partial^2 s_l\|_\infty\lesssim\mu_l^{3/2}B .
 \tag{G13}
$$
The calculation relies on the actual dimension and slope exponent.
It has no loss at $\gamma=2/3$ or on the ball.

Use $[V]_{l,r}=\|V\|_r+\mu_l^{-1}\sum_{\alpha=0}^3
\|\partial_\alpha V\|_r$ on this slice,
$b_l=\mu_l\sup_J\|q_l\|_2+\sum_{\alpha=0}^3\sup_J\|\partial_\alpha q_l\|_2$.
Write $\Delta_l$ for the difference of successive approximants.
Differentiating (G7), the term with $\partial D_{\alpha,-}$ has
coefficient $P$. All remaining terms have supremum bounded by
$$
 C\big(\Lambda_l\|D_-\|_\infty+\Lambda_l^2+
              d_l\mu_l^{3/2}B\big)\lesssim\mu_l B^2
$$
by (G4), (G5), (G8), (G13) and $\|\partial q_l\|_\infty\lesssim\Lambda_l$.
In particular second derivatives always retain the block $q_l$.
Iterate the bounded transition products and sum
$\sum_{k\le l}\mu_k\le2\mu_l$. It follows that for $k=l-1,l$
$$
 [D_k]_{l,\infty}\lesssim B^2,\qquad
 [\partial s_k]_{l,\infty}\lesssim\mu_l^{1/2}B.
 \tag{G14}
$$
For the differentiated transition term in the increment one also
needs $[D_{l-1}]_{l,\infty}\lesssim\mu_l^{1/2}B$ when $B$ is large.
Indeed the same displayed error at index $k$ is bounded by
$C E\mu_k^{3/2}B$ using $\Lambda_k\lesssim E\mu_k$ for one of its
factors, (G8), and $d_k\lesssim E$. The geometric sum after division
by $\mu_l$ and (G8) give $[D_k]_{l,\infty}\lesssim E\mu_l^{1/2}B$
for $k=l-1,l$. This argument avoids an assumption that $B$ is small.

Set $Z_k^{\rm par}=(s_k,Y_k)$. Smooth coefficients of these pairs have
bounded $[\,\cdot\,]_{l,\infty}$ norm for $k=l-1,l$ by (G4), (G5),
(G8). Since $\Delta_l Z^{\rm par}=(q_l,-U_v\otimes(q_lY_-))$,
the mean value formula bounds their increments by $C b_l/\mu_l$
in $[\,\cdot\,]_{l,2}$. Subtract $D_{\alpha,-}$ in (G7), place $q_l$
in this last norm and use (G14) with its refinement. Equation (G9)
then yields
$$
 [\Delta_l D]_{l,2}+[\Delta_l K]_{l,2}
       \lesssim (b_l/\mu_l)\mu_l^{1/2}B .
 \tag{G15}
$$
No frequency support for the nonlinear increments is used.

## Contracted Codazzi signs

On the exact graph $\Theta_{\beta\sigma}=a_q\partial_\beta q_\sigma$.
Differentiating $Q$ in the chart gives
$\partial_\alpha a_q=-a_q(\partial_\alpha q)(U_q)$, since
$U_q=C_p m^{-1}(p+C_p^Tq)/Q(p+C_p^Tq)$. Thus
$$
 (\mathbf D_\alpha\Theta)_{\beta\sigma}
  = a_q\partial_{\alpha\beta}q_\sigma
   -a_q\big((\partial_\alpha q)(U_q)\partial_\beta q_\sigma
       +(\partial_\beta q)(U_q)\partial_\alpha q_\sigma
       +(\partial_\sigma q)(U_q)\partial_\alpha q_\beta\big).
$$
This is fully symmetric, and its trace vanishes by differentiating
$\mathrm{tr}_{\mathbf g}\Theta=0$. For fixed column $b$ put
$w_a=\Theta(e_a,e_b)$ and
$$
 M_{ca,b}=\Theta(\mathbf D_{e_c}e_a,e_b)
                    +\Theta(e_a,\mathbf D_{e_c}e_b).
$$
The scalar product rule gives
$e_c w_a=(\mathbf D_{e_c}\Theta)(e_a,e_b)+M_{ca,b}$, hence
$$
 m^{ca}e_c w_a=-M_{00,b}+\sum_{i=1}^3 M_{ii,b},\qquad
 e_c w_a-e_a w_c=M_{ca,b}-M_{ac,b}.
 \tag{G16}
$$
Both slots have positive product-rule signs. The second slot remains
in the antisymmetric difference.

For $F_l$, use (G16) with $e^{(l)}$, $\mathbf D_{e_c}e_a$ replaced
by the $a$th column of $(e_c^{(l)})^\alpha K_{\alpha,l}$, and
$\Theta^{[l]}=a_v R(v,\partial_xv)$, where $R$ has spatial rows
$\partial_i v$ and time row $A^i(v)\partial_i v$. Multiply by $1$
or $\varrho_v$ before differencing. Only the form uses the solved
time row. Generally it differs from the second fundamental form of the
cutoff graph. Take $F_{-1}=\Theta^{[-1]}=0$.
Then $F_l=\mathfrak A(Z_l^{\rm par})[D_l,\Theta^{[l]}]$ for a smooth
family of bilinear maps by (G9). These approximants converge to the
source of (G16) with the chosen factor in $C(J,L^2)$ by the smooth
frame convergence and convergence of $\partial_x s_l$ in that space.

For $k=l-1,l$, (G14) gives
$[\Theta^{[k]}]_{l,\infty}\lesssim\mu_l^{1/2}B$ and
$\|\Theta^{[k]}\|_\infty\lesssim E\mu_l$.
The scaled increment is $\lesssim b_l$ in $L^2$. Indeed
$[\partial_xq_l]_{l,2}\lesssim b_l$ by spatial Bernstein applied
also to $\partial_tq_l$. When the increment hits the coefficient,
use $[\Delta_l Z^{\rm par}]_{l,2}\lesssim b_l/\mu_l$ and
$\|\partial_xs_k\|_\infty\lesssim E\mu_l$. For the time or spatial
derivative on $\partial_xs_k$, spatial Bernstein on (G4) gives
$[\partial_xs_k]_{l,\infty}\lesssim\Lambda_l\lesssim E\mu_l$.
This also proves $[\Theta^{[k]}]_{l,\infty}\lesssim E\mu_l$.
Telescoping the coefficient, connection and form in turn yields
$$
 [\Delta_l F]_{l,2}
 \lesssim (b_l/\mu_l)B^2 E\mu_l+
   (b_l/\mu_l)(\mu_l^{1/2}B)^2+B^2 b_l
 \lesssim B^2 b_l .
 \tag{G17}
$$
This includes the first time derivative with the same weight. The
separate time suprema in the $b_l$ have been retained throughout.

## Independent point checks and scope

* For any admissible plane, $q=0$ gives $Y_l=e^{(l)}=I_4$,
  $\Theta=K_l=0$ and $\varrho=1$. The plane phase
  $u=x\cdot\omega-t$ gives $T=\partial_t$, $n=b=1$,
  $L'=L=\partial_t+\omega\cdot\partial_x$. The physical plane shift
  $\beta_p$ can be nonzero.
* To check the signs at a nonzero null jet, use the horizontal plane
  and a single step from $v_-=0$. Put $\xi=dx^1-dt$,
  $v=\lambda\xi$, $\eta=dx^2-\zeta\,dt$,
  $\zeta=(1+\lambda^2)^{-1/2}$, and $\mathcal J_{\alpha\beta}=\partial_\alpha
  v_\beta=(\xi\otimes\xi+\eta\otimes\eta)_{\alpha\beta}$ at the point.
  Here $\sharp$ uses $m^{-1}$. Both covectors are null for
  $H_v=m^{-1}-\lambda^2\xi^\sharp\otimes\xi^\sharp$,
  $\Theta=\mathcal J$ and $\mathrm{tr}_{\mathbf g_v}\mathcal J=0$.
  At $du=\xi$ one has $n=\zeta$, $L'=\xi^\sharp$, $b^{-1}=\zeta$ and
  $\Theta(L,\cdot)=-\eta$. Thus $\mathbf{Ric}_{LL}=0$ here even
  though $\mathbf R_{1212}=1$ by Gauss.
  Third derivatives can be chosen to satisfy differentiated minimality
  by solving successively for the entries with two and three time
  indices, since $H_v^{00}\ne0$. This is a pointwise algebra test.
* At this jet $Y=I_4-\lambda^2\xi^\sharp\otimes\xi$,
  $G=m-\lambda^2\xi\otimes\xi$ and
  $C=I_4+\frac12\lambda^2\xi^\sharp\otimes\xi$ by nilpotence.
  For the derivative use the general one-step formula
  $e=I_4-v^\sharp\otimes v/(s(1+s))$, $s=\sqrt{Q(v)}$, obtained
  by squaring $C=I_4+v^\sharp\otimes v/(1+s)$ and multiplying by
  $Y=I_4-v^\sharp\otimes v/s^2$. Put $\widehat\eta=\eta e
  =\eta+\frac12\lambda^2\zeta\xi$ and note $\xi e=\xi$.
  Then $m^{-1}(\widehat\eta,\widehat\eta)=0$ and
  $m^{-1}(\widehat\eta,\xi)=-\zeta$. Differentiating $e$ in direction
  $h=\partial_\alpha v$ gives
  $-\frac12(h^\sharp\otimes v+v^\sharp\otimes h)
    +\frac34 h(v^\sharp)v^\sharp\otimes v$ at $s=1$.
  Adding $(v^\sharp\otimes h)e$ and multiplying on the left by $e^{-1}$
  gives
  $e^{-1}K_\alpha=\frac{\lambda}{2}\eta_\alpha
  (\xi^\sharp\otimes\widehat\eta-\widehat\eta^\sharp\otimes\xi)$.
  In particular $K_0\ne0$ for nonzero $\lambda$ and
  $M_{ca,b}=\lambda\zeta\widehat\eta_c
  (\xi_a\xi_b-\widehat\eta_a\widehat\eta_b)$.
* Direct scalar differentiation of $a_v\mathcal J(e_a,e_b)$ checks
  (G16). Apart from $a_v(\partial^3 F)(e_c,e_a,e_b)$ the differentiated
  factors give
  $2\lambda\zeta\widehat\eta_c(\xi_a\xi_b+\widehat\eta_a\widehat\eta_b)
    +\lambda\zeta\xi_c(\xi_a\widehat\eta_b+\widehat\eta_a\xi_b)$,
  using $e_c(a_v)=\lambda\zeta\widehat\eta_c$ and the derivative of $e$
  above. The third derivative term has zero curl and trace
  $-a_v e_b^\sigma(\partial_\sigma H_v^{\alpha\beta})
   \mathcal J_{\alpha\beta}=2\lambda\zeta^2\xi_b$ by differentiating
  $H_v=m^{-1}-v^\sharp\otimes v^\sharp/Q(v)$.
  Consequently the trace is $-\lambda\zeta^2\xi_b$ and the
  curl is $\lambda\zeta(\eta_c\xi_a-\eta_a\xi_c)\xi_b$,
  agreeing with both contractions of $M$. As a separate arithmetic
  check, evaluating the matrices with exact rational entries at
  $\lambda=11/60,-19/180,5/12$ gave the displayed connection,
  trace and curl in every slot.

This derivation is on a given smooth graph. In particular (G17)
contains no estimate of $\|(\mu_l^\gamma b_l)\|_{\ell^2}$ from the
data. Replacing that expression by the outside-time supremum $E$
would require a separate argument.

## Local references

Versions are SHA-256 prefixes of the files consulted. The
two-dimensional formulas below specify the construction and the
quantities to test. All bounds above are recalculated in three space
dimensions.

| File | Locator | Version |
|---|---|---|
| [L0](L0.md) | Allowed input, A and B | `134432C285CE` |
| [Local notation](../notes/notation.md) | Physical and normalized slopes, frames and signs, spatial blocks | `F19C3033D2F3` |
| [Parent notation](../../notes/notation.md) | Graph, slice, and curvature, optical functions | `CC6E497A2751` |
| [Frame](../../tms-2d/tex/frame.tex) | `eq:blocktime`, `eq:projectstep`, `eq:framerecurrence`, `eq:gramframe`, `eq:framejets` | `A6BE4BEB595F` |
| [Reconstruction](../../tms-2d/tex/reconstruction.tex) | `eq:reconnorm` | `B12A67F8A48D` |
| [Source](../../tms-2d/tex/source.tex) | `eq:srcslots`, `eq:srck`, `eq:srcapprox`, `eq:srcreg`, `eq:srcconn` | `EA594A34FD24` |
