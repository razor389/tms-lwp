# A8-01 · Construction, approximation and uniqueness

21 December 2026 · [Card](A8.md) · [Current](A8-01-current.md) · [Result](A8-01.md) · [Tests](A8-01-tests.md)

## A fixed smooth graph

Use [the chart (G1)](A8-01-geometry.md) and fix a nondegenerate
closed $K\subset[0,1]$, $s\in K$, $I=n_p K$, $\sigma=n_p s$.
Let $\mathcal W=\mathcal V$ or $0$. In the first case the
vertical data $(v_0,v_1)$ at $s$ and source $h$ correspond to
$$
 \begin{aligned}
 w_0&=a(\sigma)v_0^c,\qquad
 w_1=a(\sigma)n_p^{-1}(v_1-\beta_p\cdot\partial_x v_0)^c
                                +(\partial_\tau a)(\sigma)v_0^c,\\
 \square_{\mathbf g}w+\mathcal Ww&=h^c,\qquad
                  (w,\partial_\tau w)(\sigma)=(w_0,w_1) . \tag{E1}
 \end{aligned}
$$
Composition on the initial slice uses $x=D_p^{-1}z-\beta_p s$.
We also solve (E1) directly for arbitrary normal data and scalar
source, denoting that source by $h^c$. The principal part is
$\mathbf g^{\mu\nu}\partial_\mu\partial_\nu w$ by harmonicity.
We will construct smooth solutions first. The uniform bounds used
for the energy limit follow from [the exact current (W7)](A8-01-current.md).

Take smooth Sobolev initial data of every order, including $w_0\in L^2$,
and smooth forcing, continuous with all time derivatives in each
spatial $H^m$. For a four-component column $G$ solve
$$
 \partial_\tau G=H^i(q)\partial_iG+
        \mathbf e_0(h^c-\mathcal W w)/\mathbf g^{00},\qquad
 \partial_\tau w=G_0,\qquad G(\sigma)=(w_1,\partial_z w_0) . \tag{E2}
$$
Here $\mathbf e_0$ is the first unit column. Use
$H^i,\mathsf S$ of [A6 (E1)](A6-01-energy.md) at the **fixed** exact
$q$. In particular $\mathsf S H^i$ is symmetric,
$\tfrac12 I_4\le\mathsf S\le2I_4$ and
$\partial_\tau\mathsf S=D_q\mathsf S[H^i\partial_iq]$ is bounded.
For integer $m\ge0$ let $C_{m,\phi}$ allow finite higher norms
of the fixed graph, uniform in the regularization parameter.

Use the spatial multipliers $J_R$ of A6 (E5). Replace the
principal part alone by $J_R(H^i\partial_i J_R G_R)$, with
unchanged initial data, unknowns $(G_R,w_R)$ and
$\partial_\tau w_R=G_{R,0}$. At fixed $R$ the linear operator on
$H^m\times H^m$ is norm continuous in time and bounded by
$C_{m,\phi}(1+R)$ by the product rule. Iterating the time integral
on intervals shorter than the reciprocal of twice this bound
constructs a unique solution of the regularized equation in both
directions on $I$. Uniqueness identifies the different orders.
No projected support constraint is imposed on $G_R$.

## Uniformity in the regularization parameter

For $|\alpha|\le m$ write $W=\partial_z^\alpha G_R$,
$U_\alpha=\partial_z^\alpha w_R$ and set
$$
 D_\alpha=\sum_{0<\beta\le\alpha}\binom\alpha\beta
    (\partial_z^\beta H^i)\partial_i J_R\partial_z^{\alpha-\beta}G_R,\quad
 F_\alpha=\partial_z^\alpha\big(\mathbf e_0(h^c-\mathcal Ww_R)/
                                             \mathbf g^{00}\big).
$$
These have $L^2_z$ norms at most
$C_{m,\phi}(\|G_R\|_{H^m}+\|w_R\|_{H^m}+\|h^c\|_{H^m})$
because every term in $D_\alpha$ differentiates a coefficient.
As in [A6 (E7)](A6-01-energy.md), self-adjointness, the product
rule and spatial integration by parts give in real $L^2(dz)$
$$
 \begin{aligned}
 \frac{d}{d\tau}\left(\langle W,\mathsf S W\rangle+\|U_\alpha\|_2^2\right)
 ={}&\langle W,(\partial_\tau\mathsf S)W\rangle
 -\langle J_R W,\partial_i(\mathsf S H^i)J_R W\rangle\\
 &+2\langle[J_R,\mathsf S]W,H^i\partial_i J_R W\rangle
   +2\langle J_R(\mathsf S W),D_\alpha\rangle\\
 &+2\langle\mathsf S W,F_\alpha\rangle+2\langle U_\alpha,W_0\rangle .
 \end{aligned} \tag{E3}
$$
Spatial cutoff errors vanish by $L^2$ integrability and bounded
coefficients. The first kernel moment gives
$\|[J_R,\mathsf S]W\|_2\lesssim R^{-1}\|\partial_z\mathsf S\|_\infty
\|W\|_2$, while $\|\partial_i J_R W\|_2\lesssim R\|W\|_2$.
Summing (E3), taking a regularized square root at zero and applying
Gronwall in both directions gives
$$
 \sup_I\big(\|G_R\|_{H^m}+\|w_R\|_{H^m}\big)
 \le C_{m,\phi}\big(\|G(\sigma)\|_{H^m}+\|w_0\|_{H^m}
                            +\|h^c\|_{L^1_I H^m}\big) . \tag{E4}
$$
This auxiliary bound uses the height in $L^2$.

The error in writing (E2) for the regularized pair is confined
to the first equation and equals
$$
 \mathfrak r_R=(J_R-1)(H^i\partial_i J_R G_R)+
                   H^i\partial_i(J_R-1)G_R,\qquad
 \|\mathfrak r_R\|_{H^m}\le C_{m,\phi} R^{-1}\|G_R\|_{H^{m+2}}. \tag{E5}
$$
Use $\|(J_R-1)b\|_{H^l}\lesssim R^{-1}\|b\|_{H^{l+1}}$
by the multiplier support. Subtract two such systems using
the unregularized principal part with the same fixed coefficients.
Formula (E3) with $J_R$ replaced by the identity applies to the
difference with zero data and added column source
$\mathfrak r_R-\mathfrak r_{R'}$. Equations (E4)–(E5) at the
required higher orders make the pairs Cauchy in every $C_I H^m$.
The equations give the time derivatives of the limit in each
$C H^m$ by taking one additional spatial order, and iteration
gives smoothness.

At finite $R$ the lower rows give
$\partial_\tau(G_{R,i}-\partial_i w_R)=
\partial_i(J_R^2-1)G_{R,0}$. In the limit the right side vanishes,
and the initial defect is zero. Thus $G=d_yw$ and the time row
gives (E1) with the prescribed sign of the source. Only now apply
(W7). In particular its constant is independent of $C_{m,\phi}$
and the auxiliary height norm.

## The energy limit

For arbitrary $(w_0,w_1)\in\dot H^1\times L^2$ and
$h^c\in L^1_I L^2_z$ approximate the data by smooth compact data
and the forcing in the indicated norm by smooth functions.
For the forcing one can approximate time step functions with smooth
compact spatial values by convolution after extension by zero.
Use [the homogeneous density argument](A8-01-geometry.md) for $w_0$.
Equivalently approximate the original vertical inputs and use
(G4)–(G6), since the chart is fixed. On differences, (W7) gives
Cauchy convergence of $d_yw$ in $C_I L^2_z$ and hence of $w$ in
$C_I L^6_z$ by spatial Sobolev. Distributional derivatives, the
initial traces and $\square_{\mathbf g}w$ pass to the limit.
The potential term converges in $L^1_I L^2_z$ by (P1) or (P2).
We obtain (E1), and in the vertical case (G4) returns
$\mathcal L_x v=h$ for $v=(a^{-1}w)\circ C$.

Conversely, any distributional solution in
$L^1_K\dot H^1_x$ with $\partial_t v\in L^1_K L^2_x$ in the
$L^6$ representative transforms by (G4)–(G6) to the corresponding
integrable normal class. [The trace argument (W1)–(W6)](A8-01-current.md)
applies to this solution independently of the approximants. Thus
it has the strong continuous representative and (W7) holds on
differences from any data time. Zero difference data and zero
source give zero gradient, and the $L^6$ condition gives zero
height. This also proves uniqueness for the normal problem with
or without $\mathcal V$.

For every such vertical solution,
$$
 v(t)-v(s)=\int_s^t\partial_r v(r)\,dr\quad\text{in }L^2_x . \tag{E6}
$$
Indeed test against smooth compact spatial functions first and use
the continuous time representatives. The right side is an $L^2$
integral even if neither individual height is in $L^2$. For
$v_0\in H^1$ it gives $v\in C H^1\cap C^1 L^2$ and the same
convergence for approximations with initial heights converging
in $H^1$. This supplies the approximation used in (G8).
The normal height satisfies the identical statement in its chart.

## Comparison on the same metric

Let $w$ solve (E1) with $\mathcal W=\mathcal V$ and let $w_{\rm sc}$
solve the scalar equation with $\mathcal W=0$, the same data and
the same scalar source. On any closed interval $J\subset I$
containing $\sigma$, the difference has zero data and scalar
source $-\mathcal V w$. Apply (W7), (P1) and again (W7) to get
$$
 \boxed{\displaystyle
 \sup_J\|d_y(w-w_{\rm sc})\|_2
 \lesssim E_0^2 |J|^{1/2}
   \left(\|d_yw(\sigma)\|_2+\|h^c\|_{L^1_J L^2_z}\right) .} \tag{E7}
$$
This compares two linear equations on the same graph. The
[concentration test](A8-01-tests.md) examines the time power.
