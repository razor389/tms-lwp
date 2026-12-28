# L46-02 · Spatial truncation and the correction on the exact graph

26 December 2026 · Independent derivation for [L46](L46.md).

The cutoff and scale sum hold, including at $k=0$. Conditional on the
ray bounds in the card, the coordinate Hessian of the correction
coefficient satisfies
$$
 [\partial_{\alpha\beta}C-a_v^2 V^c\partial_{\alpha\beta c}A]_l
 \lesssim_l MK+R^2\lesssim_l MR .
$$
The pure time term removed here contributes at most
$C(\mathcal J+E^6D/M)$ in $L^1_I L^\infty_{x,\eta}$ after multiplication
by $h$. The oscillatory operator estimate at the end is open in this
calculation.

## Inputs and conventions

I used the [26 December 2026 article, edition 04](../review/2026-12-26-publication-04-final/main.tex)
and the shared [KRS notation](../../tex/krs.sty) dated 21 December.
Locators below refer to that edition's sections.

- [§1, theorem.tex](../review/2026-12-26-publication-04-final/sections/theorem.tex), lines 29–47, eq:blocks and eq:paths.
  [Introduction](../review/2026-12-26-publication-04-final/sections/introduction.tex),
  lines 106–156, eq:defect-outline and eq:budget-outline, specifies the target.
- [§2, geometry.tex](../review/2026-12-26-publication-04-final/sections/geometry.tex),
  lines 34–136, eq:chart through eq:gauss, and lines 156–268,
  eq:smooth-class, eq:frame-sizes and the first part of prop:frame.
- [§4, sources.tex](../review/2026-12-26-publication-04-final/sections/sources.tex),
  lines 29–118, lem:acceleration, especially the second estimate in
  eq:acceleration-bounds and the split after eq:cutoff-sums.

Use $y=(t,x)=C_pX$ on the original slices, $|p|\le A_1$, $Q_p\ge q_1>0$,
$P(v)=p+C_p^Tv$, $\ell=C_p^{-T}p$ and $a_v=Q(P(v))^{-1/2}$.
Take a smooth exact graph with $q=dF\in C(J,H^\infty)$,
$E_t=\|q(t)\|_{H^{1+\gamma}}\le E\ll1$,
$2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$, $0<|J|\le1$.
All bounds are uniform on such smooth approximants including one-sided
time derivatives at the faces. Constants depend on $A_1,q_1$, the
fixed cutoffs, the label annulus and the displayed derivative order.
All norms below use positive coordinate lengths and $dx,dt$.
Signed contractions use the indicated inverse metric.

## Cutoff, including the time row

Use the real even spatial Fourier multipliers
$\mathsf S_k=\chi(-i\partial_x/M)$, $M=2^k$, $k\ge0$,
$P_j=\mathsf S_j-\mathsf S_{j-1}$ and $\mathsf S_{-1}=0$.
Spatial truncation commutes with $\partial_t$. Set $q_j=P_jq$,
$\mu_j=2^j$, $d_j=\|q_j\|_\infty$, $f_j=\mu_j^{1+\gamma}\|q_j\|_2$
and $\Lambda=\sum_j\min(M,\mu_j)d_j$. At fixed time, finite overlap,
Plancherel and Bernstein in three dimensions give
$$
 \|f\|_{\ell^2}\lesssim E_t,\qquad
 d_j+\|\partial_xq_j\|_3\lesssim\mu_j^{-\delta} f_j,\qquad
 \sum_j d_j+\|\partial_xq\|_3\lesssim E_t,\qquad
 \Lambda\lesssim M^{1-\delta}E_t .
 \tag{1}
$$
The last sum splits at $k$ with geometric powers $1-\delta$ and
$-\delta$. All slopes used in smooth coefficients stay in the
uniform ball of eq:coefficients, with $Q(P(v))\ge3Q_p/4$ and
$-H_v^{00}\ge1/2$.

Let $A=\mathsf S_k F$, $v=dA=\mathsf S_k q$, $h=F-A$ and $w=dh=q-v$.
The bounded spatial gradient makes $F(t)$ tempered even without a
height norm. The convolution preserves constants, and
$h=\sum_{j>k}P_jF$ in distributions by telescoping. For $j>k$
there is an enlarged annular multiplier equal to one on the support
of $P_j$ on which $-i\xi_i/|\xi|^2$ has kernel of $L^1$ norm
$O(\mu_j^{-1})$. Apply it to $P_j\partial_i F$ and sum in $i$.
Thus the height series converges uniformly with
$$
 M^2\|h\|_\infty+M\|w\|_\infty
 \lesssim M^2\sum_{j>k}\mu_j^{-1}d_j+M\sum_{j>k}d_j\lesssim\Lambda .
 \tag{2}
$$
No inversion on the ball or adjustment of the height constant occurs.

For the coarse fields write $[\,\cdot\,]_l$ for the sum of supremum
norms over $(x,\eta)$ on a fixed compact annulus in $\eta$ after
up to $l$ derivatives in $M^{-1}\partial_x,P_M^{-1}\partial_\eta$,
$P_M=1+M|I|$. The brackets at fixed $t$ have a product bound.
On the exact graph $\partial_t q=A^i(q)\partial_i q$ by eq:solved.
The commutator left on taking a cutoff is
$$
 \partial_t v-A^i(v)\partial_i v
 =[\mathsf S_k,A^i(q)]\partial_iq+
       (A^i(q)-A^i(v))\partial_i v .
 \tag{3}
$$
Here $A^i$ is the matrix in eq:solved, separate from the scalar $A$.
For $G=A^i(q)-A^i(0)$, $\|G\|_\infty+\|\partial_xG\|_3\lesssim E_t$.
For $j\le k$ both commutator terms cost $O(E_t\mu_j d_j)$.
For $j>k$ use the identity
$$
 \mathsf S_k(G\,\partial_i q_j)
 =\partial_i\mathsf S_k(Gq_j)-\mathsf S_k((\partial_iG)q_j).
$$
The differentiated kernel in $L^1$ and the original kernel in
$L^{3/2}$ both cost $O(M)$. Also
$\|G\,\partial_i\mathsf S_k q_j\|_\infty\lesssim E_t M d_j$.
Hence the commutator costs at most
$C E_t(\sum_{j\le k}\mu_jd_j+M\sum_{j>k}d_j)$, even for a return
from arbitrarily high inputs to $M=1$. The last term of (3) costs
$O(\Lambda^2/M)$ by (2). Spatial Bernstein on the output
$\partial_t v$, and directly on $\partial_x v$, now gives
$$
 [v]_l\lesssim_l E_t,\qquad [\partial^2 A]_l=[\partial v]_l\lesssim_l\Lambda .
 \tag{4}
$$
In particular (2) and (4) yield the first cutoff inequality of L46.
For scaled derivatives of (3) one can subtract the constant matrix
before estimating $\mathsf S_k(G\partial_iq)$ as above and use
$[A^i(v)-A^i(0)]_l\lesssim_l E_t$ on the other product. Thus (3)
costs $O_l(E_t\Lambda)$ as well.

The graph connection in every coordinate slot is
$\mathbf\Gamma^\rho_{v,\alpha\beta}=U_v^\rho A_{\alpha\beta}$,
$U_v=H_v(\ell+v)$, where subscripts on the scalar $A$ are partial
derivatives. We have
$$
 [\mathbf\Gamma_v]_l\lesssim_l (|p|+E_t)\Lambda,\qquad
 [\Theta_v]_l\lesssim_l\Lambda,\qquad
 H_v^{\alpha\beta}A_{\alpha\beta}
 =H_v^{00}\big(\partial_t v-A^i(v)\partial_i v\big)_0 .
 \tag{5}
$$
The last expression has size $O_l(E_t\Lambda)$ and must be retained.
Smooth functions of $v$ have bounded brackets, their first spacetime
derivatives cost $O_l(\Lambda)$ by (4), and $[\mathbf R_v]_l\lesssim_l
\Lambda^2$ by Gauss. This uses the full connection. A quadratic
multiplier estimate for the symmetric deformation of a vector would
leave its antisymmetric derivative undetermined. The separate
$O(B^2)$ bound of eq:frame-control is for the covariant derivative
of the successive frame, while (5) allows a term linear in $\partial v$
at a tilt.

## Third derivatives

Every $A_{\alpha\beta c}$ with a spatial index costs $O_l(M\Lambda)$
by (4). The exceptional component is
$$
 [A_{000}]_l=[\partial_t^2 v_0]_l\lesssim_l M(\Lambda+E_t^6)
 \tag{6}
$$
by §4 eq:acceleration-bounds, second line, and spatial Bernstein
on the already truncated output. To check the power, differentiate
the exact solved equation before truncating. The result is
$$
 \partial_t^2 q=\partial_i(A^i A^j\partial_j q)+
 dA^i[\partial_tq]\partial_iq-dA^i[\partial_iq]\partial_tq
$$
with all coefficients at $q$. The divergence costs $O(M\Lambda)$
as in (3) with the constant part restored. In the residual use the
solved equation for $\partial_t q$. Order the two differentiated
inputs $n\le j$ in either placement, leaving bounded coefficients
intact. For $j\le k$ the sum costs $O(\Lambda^2)$. If $E_t>0$ put
$\mu_*=M^{3/2}E_t^{-3}\ge M$. For $j>k$ and $\mu_n\le\mu_*$,
the sum of the smaller derivatives in supremum is bounded by
$C\min(\mu_j,\mu_*)\Lambda/M$, splitting at $M$. The $L^2$ kernel
and $\|\partial_x q_j\|_2\lesssim\mu_j^{-2/3} f_j$ give the bound
$$
 C M^{1/2}\Lambda\sum_{j>k}\mu_j^{-2/3} f_j\min(\mu_j,\mu_*)
 \lesssim M^{1/2}\Lambda E_t\mu_*^{1/3}= M\Lambda .
$$
The powers on the two sides are $1/3,-2/3$. For both inputs above
$\mu_*$ the $L^\infty$ kernel gives
$$
 C M^3\left(\sum_{\mu_j>\mu_*}\mu_j^{-2/3} f_j\right)^2
 \lesssim M^3 E_t^2\mu_*^{-4/3}=M E_t^6 .
$$
These estimates include $k=0$. At $E_t=0$ the differentiated
equation vanishes on the slice. Dropping the last return by claiming
$[A_{000}]_l\lesssim_l M\Lambda$ would require an additional argument.

## Scale and time integrals

For $c_j=\sqrt{\mu_j}d_j$, extend by zero to negative indices.
At every time,
$$
 \frac{\Lambda_k}{\sqrt{2^k}}=\sum_{j\ge0}2^{-|k-j|/2}c_j,\qquad
 B^2=\sum c_j^2\le\sum_{k\ge0}2^{-k}\Lambda_k^2\lesssim B^2 .
 \tag{7}
$$
The lower bound uses the nonnegative diagonal and the upper bound
uses the summable convolution kernel. Integration and Tonelli give
$\sum_k\mathcal J_k(I)\simeq\mathcal I(q,I)$. There is no exchange
of a time supremum with this square sum.

Set $d=|I|>0$, $\mathcal J=M^{-1}\int_I\Lambda^2$,
$D=\sqrt{Md\mathcal J}\le1$. Continuity gives an interior $t_*$
with $d\Lambda(t_*)^2\le2M\mathcal J$ for all rays at this scale.
If $\mathcal J=0$, nonnegativity and continuity give $q=0$ on $I$,
$F$ is constant, $h=0$ and every interior anchor works.
With $K=\Lambda(t_*)+M\mathcal J$ and $R=\Lambda+K$,
$$
 \begin{aligned}
 \int_I\Lambda&\le D,&
 dK&\le\sqrt2D+D^2,& dK^2&\le(4+2D^2)M\mathcal J,\\
 \int_I R&\lesssim D,& \int_I R^2&\lesssim M\mathcal J,&
 M^{-1}\int_I\Lambda R&\lesssim\mathcal J,\\
 \mathcal J&\lesssim E M^{-\delta}D,&
 \sup_I R/M&\lesssim E M^{-\delta},&
 P_M K/M&\lesssim E M^{-\delta}+D .
 \end{aligned}
 \tag{8}
$$
Indeed $\mathcal J\le \sup_I(\Lambda/M)\int_I\Lambda$ by (1) and
$P_M K/M=K/M+dK$. Also $P_M\mathcal J=\mathcal J+D^2$.
Restriction to a shorter interval keeps these upper bounds with
the original parameters. To assert (8) with new parameters one
must check a new anchor condition.

## Correction on a given coarse null family

Assume the card's smooth future family $\mathcal U(t,x,\eta)$ with
$\mathcal U(t_*,x,\eta)=x\cdot\eta$ for $D$ small. Put
$\zeta=d\mathcal U$, $V=H_v\zeta$, $W=V/V^0$,
$S=(\mathbf D^v)^2\mathcal U$ and
$\mathcal Z_{ij}=\partial_{\eta_j}\zeta_i$. I use as hypotheses
$V^0\simeq1$, $[V,W,\partial_\eta V,\partial_\eta W]_l\lesssim_l1$,
$[S]_l\lesssim_l K$ and $[\mathcal Z-I_3]_l\lesssim_l D$ for
each fixed $l$. These include no derivative in time. For the coarse
lapse $n_v=(-H_v^{00})^{-1/2}$ one has
$b_v^{-1}=-T_v(\mathcal U)=n_v V^0$, so $V=L'_v=b_v^{-1}L_v$.
In particular the contraction $Vh$ below equals $b_v^{-1}L_vh$.

Write $C=(\ell+v)(V)$, the $c$ of §1. Metric compatibility and
eq:connection give the coordinate identities
$$
 \partial_\alpha\zeta_\beta=S_{\alpha\beta}+C A_{\alpha\beta},
 \qquad
 \partial_\alpha V^\beta=H_v^{\beta c} S_{\alpha c}
                    -U_v^\beta A_{\alpha c}V^c .
 \tag{9}
$$
Hence $[\partial\zeta,\partial V,\partial W]_l\lesssim_l R$.
By $1-(\ell+v)(U_v)=a_v^2$ and $S(V,\cdot)=0$ from nullity,
$$
 \partial_\alpha C=U_v^c S_{\alpha c}+a_v^2 V^c A_{\alpha c},
 \qquad VC=a_v^2 A_{\alpha\beta}V^\alpha V^\beta .
 \tag{10}
$$
In the label direction $\partial_{\eta_j}\zeta_0
=-W^i\mathcal Z_{ij}$ by the differentiated eikonal equation, so
$$
 \begin{aligned}
 \partial_{\eta_j} C&=(U_v^i-U_v^0 W^i)\mathcal Z_{ij},\\
 \partial_{\eta_j}\partial_\alpha C
   &= U_v^c\partial_{\eta_j} S_{\alpha c}
          +a_v^2 (\partial_{\eta_j} V^c) A_{\alpha c}.
 \end{aligned}
 \tag{11}
$$
Thus $[C,\partial_\eta C]_l\lesssim_l |p|+E_t$,
$[dC]_l\lesssim_l\Lambda+(|p|+E_t)K$,
$[\partial_\eta dC]_l\lesssim_l\Lambda+(|p|+E_t)P_M K$.
Here $[\partial_\eta S]_l\le P_M[S]_{l+1}$, while
$[VC,\partial_\eta(VC)]_l\lesssim_l\Lambda$ without that loss.
In particular $W(\partial_{\eta_j}C)=\partial_{\eta_j}(VC/V^0)
-(\partial_{\eta_j}W^\alpha)\partial_\alpha C$ costs $O_l(R)$.
Restricting the displayed label derivatives to unit tangents on
the sphere gives the first angular bounds. For example with
$\widetilde{\mathcal U}=\mathcal U+hC$,
$$
 \partial_{\eta_j}\partial_i\widetilde{\mathcal U}
 =\mathcal Z_{ij}+w_i\partial_{\eta_j} C
                     +h\partial_{\eta_j}\partial_i C .
$$
The sup norm of its difference from the identity is
$O(D+(|p|+E_t)\Lambda/M+\Lambda(\Lambda+P_MK)/M^2)$ by (2).
We have taken no scaled spatial derivatives of $w$.

### The time derivative of $S$

To differentiate (10) use the transport equation for $S$.
With the curvature convention of §2 the commutator on $\zeta_\beta$
is $[\mathbf D^v_\mu,\mathbf D^v_\alpha]\zeta_\beta
=-\mathbf R_v{}^c{}_{\beta\mu\alpha}\zeta_c$. Contracting with
$V^\mu$ and differentiating $V^\mu S_{\mu\beta}=0$ gives
$$
 \mathbf D^v_V S_{\alpha\beta}
 =-(S H_v S)_{\alpha\beta}-\mathbf R_v(\partial_\alpha,V,\partial_\beta,V).
$$
Here Gauss gives the last curvature component as
$a_v^2(A_{\alpha\beta} A_{cd}V^c V^d-A_{\alpha c}V^c A_{\beta d}V^d)$.
Its trace is
$(\operatorname{tr}_{H_v}\Theta_v)\Theta_v(V,V)
-H_v(\Theta_v(V,\cdot),\Theta_v(V,\cdot))$.
The coordinate derivative is therefore
$$
 \begin{aligned}
 \partial_t S_{\alpha\beta}
 &=-W^i\partial_i S_{\alpha\beta}
 + W^\mu(\mathbf\Gamma^c_{v,\mu\alpha} S_{c\beta}
                 +\mathbf\Gamma^c_{v,\mu\beta} S_{\alpha c})\\
 &\quad -(V^0)^{-1}
       \big((S H_v S)_{\alpha\beta}+\mathbf R_v(\partial_\alpha,V,\partial_\beta,V)\big) .
 \end{aligned}
 \tag{12}
$$
The spatial derivative costs $O_l(MK)$ by the next bracket on
$S$. The other terms cost $O_l(\Lambda K+K^2+\Lambda^2)$.
Thus $[\partial S]_l\lesssim_l MK+R^2$ including time. Applying
one unscaled label derivative to (12) costs
$O_l(MP_MK+R(\Lambda+P_MK))$, since the curvature itself is
independent of the label.

### Coordinate Hessian

Product differentiation of (10) now gives
$$
 \begin{aligned}
 \mathfrak e_{\alpha\beta}
 &:=\partial_{\beta\alpha} C-a_v^2 V^c A_{\alpha\beta c}\\
 &=(\partial_\beta U_v^c)S_{\alpha c}
 +U_v^c\partial_\beta S_{\alpha c}
 +\partial_\beta(a_v^2 V^c) A_{\alpha c}.
 \end{aligned}
 \tag{13}
$$
The three costs are $O_l(\Lambda K)$, $O_l(MK+R^2)$ and
$O_l(R\Lambda)$ by (4), (9) and (12). In particular
$$
 [\mathfrak e]_l\lesssim_l MK+R^2\lesssim_l MR,\qquad
 [\partial^2 C]_l\lesssim_l M(R+E_t^6).
 \tag{14}
$$
The second bound uses (6) only for $\partial_{00} C$ in
$a_v^2 V^0 A_{000}$. One unscaled label derivative on
$\partial^2 C$ costs $O_l(M(\Lambda+P_MK+E_t^6))$ by (9)–(13)
and $R\lesssim M$. Using $(\mathbf D^v)^2 C$ in (13) would
subtract $\mathbf\Gamma_v^c\partial_c C$ of size $O_l(\Lambda R)$.
The exact graph Hessian would instead subtract $\mathbf\Gamma_q^c
\partial_c C$, for which (5) supplies no coarse bound.

There is no use of (6) in (9)–(12) or in the estimate of
$\mathfrak e$. In particular no derivative of $\mathbf\Gamma_v$
in (12) was estimated separately. For comparison,
$\partial_t\mathbf\Gamma^\gamma_{v,00}
=U_v^\gamma A_{000}+O_l(\Lambda^2)$, and differentiating (9) and
the quotient $W=V/V^0$ gives, with $O_l$ in the bracket norm,
$$
 \begin{aligned}
 \partial_{\alpha\beta}\zeta_\gamma
   &= C A_{\alpha\beta\gamma}+O_l(MK+R^2),\\
 \partial_{\alpha\beta}V^\gamma
   &=-U_v^\gamma V^c A_{\alpha\beta c}+O_l(MK+R^2),\\
 \partial_{\alpha\beta}W^\gamma
   &=-\frac{U_v^\gamma-W^\gamma U_v^0}{V^0}
                       V^c A_{\alpha\beta c}+O_l(MK+R^2).
 \end{aligned}
$$
Thus two direct time derivatives can also encounter (6) in these
expressions. For any smooth coefficient $G(v)$ the exceptional
term of $\partial_t^2G(v)$ is $dG_v[dt]A_{000}$, with the other
terms bounded by $O_l(M\Lambda+\Lambda^2)$.

## Wave and eikonal identities on the exact graph

Let $H=H_q$, $\mathbf g=\mathbf g_q$. The scalar operator here is
$$
 \square_{\mathbf g}=
 \varrho_q^{-1}\partial_\alpha(\varrho_q H^{\alpha\beta}\partial_\beta)
 = H^{\alpha\beta}\partial_{\alpha\beta},
 \qquad \varrho_q=a_0/a_q .
$$
The last equality uses $H^{\alpha\beta}F_{\alpha\beta}=0$.
The vertical linearization would have divergence coefficient
$a_qH$ and is a different equation. On the coarse graph the
coordinate trace would require the additional first order term
$-(H_v^{\alpha\beta}A_{\alpha\beta})U_v^c\partial_c$.

Taking two coordinate derivatives of $\widetilde{\mathcal U}$ gives
$S_{\alpha\beta}+C F_{\alpha\beta}+w_\alpha\partial_\beta C
+w_\beta\partial_\alpha C+h\partial_{\alpha\beta} C$ by (9).
Only after contraction on the exact graph does the second term
vanish. Consequently
$$
 \square_{\mathbf g}\widetilde{\mathcal U}
 = H^{\alpha\beta} S_{\alpha\beta}+2H(w,dC)
 +h H^{\alpha\beta}\big(\mathfrak e_{\alpha\beta}
                                +a_v^2 V^c A_{\alpha\beta c}\big).
 \tag{15}
$$
In particular $h H^{00} a_v^2 V^0 A_{000}$ survives. By (2)
and (6) it costs $O(\Lambda^2/M+E_t^6\Lambda/M)$ and has time
integral in supremum bounded by $C(\mathcal J+E^6 D/M)$.
A second way to bound its pointwise cost is $O(E M^{-\delta}\Lambda)$
by (1). Absorption of $E_t^6\Lambda/M$ into $\Lambda^2/M$ alone
has no justification here. All terms in (15) together satisfy
$$
 \|\square_{\mathbf g}\widetilde{\mathcal U}(t)\|_{\infty,x,\eta}
 \lesssim K+\Lambda R/M+E_t^6\Lambda/M ,
 \qquad
 \int_I\|\square_{\mathbf g}\widetilde{\mathcal U}(t)\|_{\infty,x,\eta}\,dt
 \lesssim D+\mathcal J+E^6 D/M
 \tag{16}
$$
by (8). The same scalar bound holds with only scaled label derivatives,
by the product rule on the displayed coarse factors. Full spatial
brackets on $h,w,H_q$ have not been used.

In ambient notation $\mathcal E_v V=\mathcal E_q V-Z(Vh)$ with
$Z=(0,1)=\mathcal E_qU_q+a_q\nu_q$ as in §2. Its tangential
part has dual $\zeta+Cw$ and vector $V-U_q(Vh)$. Its normal
coefficient is $-a_q Vh$. Since the lifted vector is null,
$$
 \begin{aligned}
 p_{\mathbf g}(d\widetilde{\mathcal U})
 &=H(\zeta+Cw+h\,dC,\zeta+Cw+h\,dC)\\
 &=-a_q^2(Vh)^2+2h\{VC-(Vh)U_q^c\partial_c C\}+h^2 H(dC,dC).
 \end{aligned}
 \tag{17}
$$
The contraction $VC$ in (10) saves $K$. From (2), (8) and
(10)–(11), even with one unscaled label derivative,
$$
 \|p_{\mathbf g}\|_{\infty,x,\eta}+
 \|\partial_\eta p_{\mathbf g}\|_{\infty,x,\eta}
 \lesssim \Lambda^2/M^2,\qquad
 \lambda\int_I\|p_{\mathbf g}\|_{\infty,x,\eta}\,dt
 \lesssim (\lambda/M)\mathcal J .
$$
Indeed $[\partial_\eta dC]_l/M\lesssim_l(\Lambda+P_M K)/M\lesssim_l1$.
The corrected differential need not be null.

## Tests and first operator estimate still needed

For $q=0$ and any tilt, $\mathcal U=x\cdot\eta-(t-t_*)|\eta|$,
$C=\ell((|\eta|,\eta))$, $h=S=dC=0$. For a parallel algebraic
test take $\kappa=(-1,\omega)$, $|\omega|=1$, $F=f(\kappa\cdot y)$
with small derivative. This plane wave is outside the global slope
space unless constant. Truncation leaves $v=r\kappa$ and
$H_v\kappa=m^{-1}\kappa/(1+r\ell(m^{-1}\kappa))$, with the
same formula for $q$ at its own coefficient. Thus at $\eta=\omega$
the anchored phase is $\kappa\cdot y+t_*$ and the corrected phase
is still a function of $\kappa\cdot y$. Both (15) and (17) vanish
even for $\ell(m^{-1}\kappa)\ne0$.

For the §1 input with $\rho=|\xi|\simeq\lambda=2^j\ge M$, $j\ge1$,
$d\xi=\rho^2 d\rho\,d\omega$ and $\eta=\epsilon\xi/\rho$, the
amplitude $\vartheta(\xi/\lambda)$ is independent of $(t,x)$.
Differentiating first, the multiplier inside the wave error is
$$
 i\epsilon\rho\,\square_{\mathbf g}\widetilde{\mathcal U}
          -\rho^2p_{\mathbf g}(d\widetilde{\mathcal U}) .
$$
For variable amplitude $a$ one would also need $\square_{\mathbf g}a+
2i\epsilon\rho H(da,d\widetilde{\mathcal U})$. In the flat test a cap
of aperture $\theta=\min(1,(\lambda d)^{-1/2})$ and radial width
$\simeq\lambda$ has volume comparable to $\lambda^3\theta^2$.
For $\epsilon=+1$, $f_-=0$, and center $\omega_0$, the phase on
$x=(t-t_*)\omega_0$ varies by $O(\lambda d\theta^2)$ across this cap.
Taking a sufficiently small fixed fraction of
the aperture and $L^2$ normalized constant input there, where the
cutoff is bounded away from zero with one sign, gives size
$\simeq\lambda^{1/2}\theta$ after the factor $\lambda^{-1}$.
The transverse scale is $(\lambda\theta)^{-1}$.

The first missing implication for the wave error on a slab with
$M^2d/\lambda+(\lambda/M)\mathcal J+\mathcal I(q,I)$ small is
$$
 \left\|\frac{(2\pi)^{-3/2}}{\lambda}
 \sum_{\epsilon=\pm1}\int e^{i\epsilon\rho\widetilde{\mathcal U}}
 \vartheta(\xi/\lambda)
 \big(i\epsilon\rho\,\square_{\mathbf g}\widetilde{\mathcal U}
   -\rho^2p_{\mathbf g}(d\widetilde{\mathcal U})\big)
 f_\epsilon(\xi)\,d\xi\right\|_{L^1_I L^2_x}
 \stackrel{?}{\lesssim}
 \left(D+\frac{\lambda}{M}\mathcal J\right)
 \left(\sum_\epsilon\|f_\epsilon\|_2^2\right)^{1/2}.
$$
This is the entire output, including the ball, with the phase
evaluated at the stated $\eta$ for each sign. The factor $D$ is
the square root of the product of the first two costs in §1.
Equations (16)–(17) bound scalar amplitudes. Control of the
oscillatory maps in $L^2_x$, their angular summation and the data
inverse have yet to be supplied. This derivation uses the card's
ray bounds conditionally and awaits separate article review.
