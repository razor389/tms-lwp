# L1-01 · Frame and spatial transfer on the affine graph

21 December 2026 · [Statement and notation (1)–(5)](L1-01.md) · [Question](L1.md)

Work in the constant normalized coordinates of (2). The ambient vertical
is $Z$. Use $\mathcal Z$ for the orthonormal tangent frame denoted by
$Z$ in [F2-01-frame](F2-01-frame.md). All derivatives $\partial$ include
time unless marked spatial. Write $s=3/4$, $\mu_j=2^j$, $r_j=2^{-j}$,
$s_j=S_jq$, $q_j=P_jq$ with $S_{-1}=0$.
The input $q$ has all four components. The unit block includes zero.

## Projection and all four derivatives

The solved equation (4) gives $\partial_t q=H^i(q)\partial_i q$,
using $\partial_t q_i=\partial_i\partial_t F$ and
$$
 \partial_t^2 F=-
 (2\mathbf g^{0i}\partial_i\partial_t F+
  \mathbf g^{ik}\partial_i\partial_k F)/\mathbf g^{00}.
$$
All coefficients here and in (3) are uniformly analytic near $q=0$.
A coefficient minus its constant part costs $O(e)$ in $H^{7/4}$
by the algebra property. Constant plus $H^{7/4}$ multiplies $H^b$,
$|b|\le7/4$, by interpolation and duality. In particular
$\|\partial q\|_{H^s}+\|\Theta\|_{H^s}\lesssim e$.
Put $c_l=2^{l/2}\|q_l\|_\infty$, $\|c\|_{\ell^2}=B$.
For any $R=H_1^i\partial_i q$ with such coefficient bounds,
$$
 2^{-j/2}\|S_jR\|_\infty
 \lesssim\sum_{l\le j+4}2^{(l-j)/2}c_l+
 e\sum_{l>j+4}2^{j-5l/4}c_l. \tag{F1}
$$
Use the kernel in $L^1$ in the first sum. In the second,
$S_{l-3}H_1^i$ including its constant part gives zero output by support.
Put the remaining coefficient in $L^2$ at cost $Ce2^{-7l/4}$,
$\partial_i q_l$ in $L^\infty$ and apply $S_j:L^2\to L^\infty$
after the product. Thus for $D_j=\|\partial s_j\|_\infty$,
$\|(2^{-j/2}D_j)\|_{\ell^2}\lesssim B$ and
$\sum_j\|q_j\|_\infty(D_j+D_{j-1})\lesssim B^2$.
Also $\sum_j\|q_j\|_\infty\lesssim\min(e,B)$ by spatial Bernstein
and the two weights. These are slice estimates.

Use $\nu_j=\nu_{s_j}$ from (3) and the Lorentzian projection
$\Pi_j W=W-\bar m(W,\nu_j)\nu_j$. For the four initial columns
$V_{-1}=E$, $Y^{(-1)}=I_4$, set
$$
 \begin{aligned}
 V_j&=\Pi_j V_{j-1}=H_{s_j}Y^{(j)},&
 Y^{(j)}&=(I_4-U_{s_j}\otimes q_j)Y^{(j-1)},\\
 b_j&=\bar m(\nu_j,V_{j-1})=-a_{s_j}q_jY^{(j-1)},&
 G_j&=V_j^T\bar m V_j=G_{j-1}-b_j^T b_j .
 \end{aligned} \tag{F2}
$$
Here $b_j$ is a row of projection coefficients. Indeed
$H_{s_{j-1}}w=H_{s_j}w-Zq_j(w)$ and $\Pi_j Z=H_{s_j}U_{s_j}$.
Thus $Y^{(j)}-I_4=O(e)$ by the product bound
$\exp(C\sum\|q_j\|_\infty)$, while $G_j-m=O(e^2)$.
The limit $Y$ is invertible and $Y_0$ is uniformly future timelike.

For **each** coordinate derivative set $A_j=\Pi_j\partial V_j$.
Differentiating the projection gives [F0-01 (6)](F0-01.md) verbatim,
$$
 A_j=\Pi_j A_{j-1}-
  (\Pi_j\nu_{j-1})\,\bar m(V_{j-1},\partial\nu_{j-1})
  -(\partial\nu_j)b_j .
$$
The middle pairing is a row. On the preceding tangent plane
$\Pi_j-I=\Pi_j-\Pi_{j-1}=O(|q_j|)$ and
$\Pi_j\nu_{j-1}=O(|q_j|)$. Equation (F1) gives
$\sup_j\|A_j\|_\infty\lesssim B^2$ by iteration from $A_{-1}=0$.
The fixed map $Ew+Zz\mapsto w$ extracts
$\partial Y^{(j)}+U_{s_j}(\partial s_j)Y^{(j)}$ from $A_j$.
At the limit this is $\mathbf D Y$ by (4), before any symmetrization.
Smooth Sobolev regularity gives convergence of the differentiated
products on compact sets, as in F0-01. A partial frame uses its own
projected derivative.

Use $C_j=(m^{-1}G_j)^{-1/2}$ by its near-identity series and write
$\mathcal Z^{(j)}=Y^{(j)}C_j$, $V_j^*=V_j C_j$.
The matrix $m^{-1}G_j$ is $m$-self-adjoint, so $C_j^TG_j C_j=m$.
Let $\mathcal Z,V^*$ be the limits and $\zeta^a$ the dual coframe.
For $W=Y$ or $\mathcal Z$ we obtain
$$
 \begin{aligned}
 \|W-I_4\|_{H^{7/4}}+\|\partial W\|_{H^s}&\lesssim e,\\
 \|\mathbf D W\|_\infty&\lesssim B^2,\qquad
 \|\mathbf D W\|_{H^{5/4}}\lesssim e B,\qquad
 \|\mathbf D W\|_{H^1}\lesssim e^2,\\
 \|\partial(s_j,\mathcal Z^{(j)},V_j^*)\|_\infty
 &\lesssim L_j:=\min(\mu_j^{1/2}B,e\mu_j^{3/4}),\qquad
 \|\Pi_j\partial V_j^*\|_\infty\lesssim B^2,\\
 \|(q-s_j,\mathcal Z-\mathcal Z^{(j)})\|_\infty
 &\lesssim r_j^{1/2}B .
 \end{aligned} \tag{F3}
$$
To check [the refinement (B6)](F1-01-blocks.md), use
$\|w\|_{X_j^p}=\sum_{a=0}^2\mu_j^{-a}\|\partial_x^a w\|_p$.
For $k\le j$ the increment of the matrix factor in (F2) from identity
costs $C\|q_k\|_\infty$ in $X_j^\infty$, its derivative costs $C L_k$
by (F1) and the alternative $H^s$ Bernstein bound.
Iterate by the product rule using $\sum_{k\le j}L_k\lesssim L_j$.
This bounds $Y^{(j)},V_j$ by a constant and their derivatives by
$C L_j$ in $X_j^\infty$. Each projection difference factors through
$q_j$ with bounded $X_j^\infty$ coefficients. Thus the two increments cost
$$
 \|\Delta_j Y\|_{X_j^2}\lesssim\|q_j\|_2,\qquad
 \|\Delta_j A\|_{X_j^2}\lesssim L_j\|q_j\|_2 .
$$
At output $k$ convolve the $\ell^2$ sequence $\mu_j^{7/4}\|q_j\|_2$
with $2^{b(k-j)}\min(1,2^{-2(k-j)})$ for $b=7/4,5/4,1$
respectively, using the two alternatives for $L_j$. The low outputs
are summable. For normalization use
$\partial G_j=V_j^T\bar m A_j+A_j^T\bar m V_j$ and
$\Delta_j G=-b_j^Tb_j$.
In particular $\|G-m\|_{H^{7/4}}\lesssim e^2$ by the same increment
bound with $e\|q_j\|_2$. This proves the covariant bounds also for
$\mathcal Z$. For the coordinate derivative subtract $\mathbf\Gamma W$
with $\|\mathbf\Gamma\|_{H^s}\lesssim e$. Summing the tails of (F2)
gives the last line. The linear term $U_0=\ell^\sharp$ rules out
counting an extra $e$ on an ordinary frame increment in general.

## Components and translations

Put $f_{ab}=\Theta(\mathcal Z_a,\mathcal Z_b)$ and use $\mathsf f$
for this array, distinct from the height perturbation. With
$\mathcal P_{\mathcal Z}\mathsf f=(m^{ca}\mathcal Z_c f_{ab},
\mathcal Z_c f_{ab}-\mathcal Z_a f_{cb})$ the constant contractions
in [F2-01-frame (F2)–(F6)](F2-01-frame.md) give
$$
 \mathcal P_{\mathcal Z}\mathsf f=\mathcal S
   =\sum A(q,Y)\,(\mathbf D Y)\,\Theta,\qquad
 \partial_t\mathsf f=\partial_i(A^i\mathsf f)+R,\quad
 \|R\|_2\lesssim e^2 . \tag{F4}
$$
Indeed the first derivative of $\Theta$ cancels in the two contractions
by minimality and Codazzi. Both differentiated frame slots remain.
For the time equation use the solved coordinate divergence and curl
[B3](F1-01-blocks.md) of each column of $\Theta$ before changing frame.
The coordinate sources are $O(\mathbf\Gamma\Theta)$.
They and the products with differentiated coefficients now cost
$O(e^2)$ by $H^s\hookrightarrow L^4$ on both factors.
For the smooth coefficient fields in these equations, including
$\varrho^{\pm1},a_Z^{\pm1}$ and the coframe,
$$
 \begin{aligned}
 \|A-A(0,I_4)\|_{H^{7/4}}+\|\partial A\|_{H^s}
   +\|\mathsf f\|_{H^s}+\|\partial\mathsf f\|_{H^{s-1}}&\lesssim e,\\
 \|S_j(\partial A,\mathsf f)\|_\infty&\lesssim \mu_j^{1/2}B,
 & [A]_{C^{1/2}_x}&\lesssim B,\qquad
 \|\mathcal S\|_{H^{1/4}}\lesssim e^2B .
 \end{aligned} \tag{F5}
$$
For the low projection use (F1) on $A_1\partial_i q$ and (F3) on
$A_2\mathbf D Y$ at cost $C\mu_j^{1/4}eB$. Invert on annuli for
the Hölder bound, using the derivative at the bottom and
$\|A-A(0,I_4)\|_\infty\lesssim B$ for large distances. For the source
use $H^{5/4}\cdot H^{3/4}\subset H^{1/4}$, by grouping the larger
input at $k$ in $L^2$ and using Bernstein on the lower one.
The resulting output weights decay at least as $2^{(j-k)/4}$ for $j\le k$.

On $I\subset J$ with $X_I\le1$ write
$$
 d_k^* =2^{sk}\sup_I\|P_k\mathsf f\|_2,\quad
 a_k^*=\sum_{|l-k|\le6}d_l^*+e^2 2^{-k/4},\quad
 \Omega_j=\sum_{k\ge0}2^{-|k-j|/4}a_k^* .
$$
Individually all three are $O(e)$. For $\mu_k\ge32$ the coefficient
above $k-4$ in the divergence of (F4) costs $Ce2^{-k}$ in $L^4$
against $\mathsf f$ in $L^4$ before the derivative. Its low part
meets only comparable inputs. At the bottom split off the constant.
Thus $2^{-k/4}\sup_I\|P_k\partial\mathsf f\|_2\lesssim a_k^*$.
At fixed translations with $|\tau|+|z|\le C r_j$ and both times in $I$,
$$
 \begin{aligned}
 r_j^{-s}\|\mathsf f(t+\tau,\cdot+z)-\mathsf f(t)\|_2&\lesssim\Omega_j,\\
 b_j^*&=r_j^{-s}\sup_{|\tau|+|z|\le Cr_j}\!
 \int_{I\cap(I-\tau)}
 \|\mathcal S(t+\tau,\cdot+z)-\mathcal S(t)\|_2dt,\qquad
 \|b^*\|_{\ell^2}\lesssim eX_I .
 \end{aligned} \tag{F6}
$$
For the first line take a derivative below $j$, both endpoints above.
For the second, here are the derivative bounds needed in the proof of
[F2-01-frame (F6)](F2-01-frame.md). At $m$ write $\mu=2^m$ and $D^{(m)}$
for the fixed horizontal extraction of $A_m$. Differentiating
$R_0=\Theta$ or $\partial q$ gives a divergence
$\partial_i(H^i_1(q)\partial q)$ plus $O((\partial q)^2)$.
Thus $\|\partial R_0\|_{H^{-1/4}}\lesssim e$ and
$\|S_m\partial R_0\|_\infty\lesssim\mu^{3/2}B$.
For the latter use (F1) after solving time derivatives, and
$\|(\partial q)^2\|_2\lesssim eB$ by placing the larger spatial
derivative block $k$ in $L^2$ at cost $Ce2^{-3k/4}$ and the lower
sum in $L^\infty$ at cost $C2^{k/2}B$.

Consequently $\|\partial^2Y^{(m)}\|_\infty\lesssim\mu^{3/2}B$
by differentiating (F2) twice, using
$L_m^2\le e\mu^{5/4} B$ and iteration factors $1+C\|q_m\|_\infty$.
In $\Delta_m D=q_m\cdot H_m$ the coefficient and its derivative
cost $C\mu^{1/2}B,C\mu^{3/2}B$ by the projection difference formula.
In particular $\|\partial D^{(m)}\|_\infty\lesssim\mu B^2$
by summing the differentiated increments. Telescope (F4) with terms
$$
 \mathcal S_m=A(q,Y)\big(D^{(m)}P_m\Theta+
                 \Delta_m D\,S_{m-1}\Theta\big).
$$
The partial product tends to the full product by (F3) and dominated
convergence in $L^1_I L^2$. The bounds just obtained give
$$
 \begin{aligned}
 \mu^s\|\mathcal S_m\|_2+\mu^{s-1}\|\partial\mathcal S_m\|_2
 &\lesssim B^2\big(\mu^{7/4}\|q_m\|_2+
  \mu^{3/4}\|(\partial q_m,P_m\Theta)\|_2\\
 &\hspace{34mm}+\mu^{-1/4}\|P_m\partial\Theta\|_2+e^2\mu^{-1/4}\big).
 \end{aligned}
$$
A derivative on $A$ uses $L^4\cdot L^4$, with the parenthesis in
$\mathcal S_m$ bounded by $Ce B^2$ in $L^4$ by (F3) and the increment
bounds. The sequence inside the last estimate has $\ell^2$ norm $O(e)$
before multiplying by $B^2$. Integrate along the translation for $m\le j$,
use endpoints for $m>j$ and translate integration variables before
taking the supremum. The costs $2^{-(j-m)/4}$ and $2^{-3(m-j)/4}$
sum, proving (F6).

## Graph averages

Use $r=r_j$, $P=(t,x)$, $R=(t',y)$, $\Delta=R-P$,
$\mathsf M=\mathcal Z^{(j)}(P)$, $\sigma=s_j(P)$,
$\mathfrak e_j^a(P)W=m^{ab}\bar m(V^*_{b,j}(P),W)$.
For the chord $\Delta X=X(R)-X(P)$ put
$\epsilon_F=F(R)-F(P)-\sigma(\Delta)$. Then
$$
 \mathsf M\mathfrak e_j(P)\Delta X=\Delta+U_\sigma\epsilon_F,\qquad
 \bar m(\nu_\sigma,\Delta X)=a_\sigma\epsilon_F,\qquad
 |\det\mathsf M|=d_\sigma^{-1}. \tag{F7}
$$
Indeed $\mathsf M\mathfrak e_j(P)$ is the coordinate extraction after
projection onto $H_\sigma$, and its column on $Z$ is $U_\sigma$.
Thus as a function of $\Delta$ the unscaled argument
$\mathfrak e_j(P)\Delta X$ differs from identity in Lipschitz norm by
$O(e)$, using $\partial_R\epsilon_F=q(R)-\sigma$.

For a fixed smooth profile $K$ put
$$
 k_K=r^{-4}K(\mathfrak e_j(P)\Delta X/r),\quad
 B_K w(P)=\int k_K w(R)\,dV_{\mathbf g}(R),\quad
 A_j^0 w=B_\kappa w/B_\kappa1,\quad
 \mathcal T_j[K]w=B_K w-(B_K1)A_j^0 w.
$$
Here $\kappa$ is a smooth unit mass nonnegative profile. Both profiles
are supported in a fixed ball, in $\theta^0\ge c>0$ for the first half
of $I$ or $\theta^0\le-c$ for the second, with $r\le c_*|I|$ and
$c_*$ sufficiently small. The supports lie in $I$ at distance $O(r)$
from $P$ and $B_\kappa1=1+O_\kappa(e)$ by comparison to flat measure
and argument. The time supports used later with a small constant $c$
will be checked separately.

Write $\overline B_j(t)=r^{-1}\int_{I\cap\{|v-t|\le Cr\}} B(v)\,dv$
and $\mathfrak b_j(t)$ for the same expression with $B^2$.
Let $B_j^\circ=B(t)+B(t')+\overline B_j(t)$.
For $|\Delta|\le Cr$ integrate first in time at $x$, then spatially
at $t'$. Equation (F3) controls the tail and the change of $s_j$ along
this path. Hence
$$
 |\epsilon_F|\lesssim r^{3/2}(\overline B_j(t)+B(t')),\qquad
 |\partial_t\epsilon_F|\lesssim\sqrt r B(t)
$$
where $R$ is fixed in the derivative, which equals
$(\sigma-q(P))(\partial_t)-(\partial_t s_j(P))\Delta$.
For $\|K\|_{C^1}\le1$ we obtain
$$
 |(\mathcal Z_b^P+\mathcal Z_b^R)k_K|
 \lesssim r^{-4}\mathbf1_{|\Delta|\le Cr}
  \big(B(t)^2+B(t')^2+\mathfrak b_j(t)\big). \tag{F8}
$$
In detail, before dividing by $r$ the derivative of the argument is
$(\mathcal Z_b\mathfrak e_j)(P)\Delta X+
\mathfrak e_j(P)(V_b^*(R)-V_b^*(P))$.
In the first term the tangent part costs $Cr B(t)^2$ by (F3).
The normal part costs $C r^{-1/2}B(t)|a_\sigma\epsilon_F|$.
In the second term first use the truncated columns and integrate
along the path. Tangential derivatives cost $CB^2$ there. The
normal derivative $O(r^{-1/2}B)$ gains
$|\mathfrak e_j(P)\nu_j|\lesssim\sqrt r(\overline B_j(t)+B(t'))$
by variation of $s_j$. The tails at either endpoint are sums of
$\nu_l O(|q_l|)+O(|q_l|^2)$ for $l>j$ by (F2) and normalization.
Use $\sum_{l>j}\|q_l\|_\infty\lesssim\sqrt r B$ at that endpoint
and $|\mathfrak e_j(P)\nu_l|\lesssim\sqrt r B_j^\circ$.
Squaring the time average uses $\overline B_j^2\lesssim\mathfrak b_j$.
This proves (F8) even when the column $U_0$ in (F7) is nonzero.

With $D_b k=(\mathcal Z_b^P+\mathcal Z_b^R)k+
(\operatorname{div}_{\mathbf g}\mathcal Z_b)(R)k$, integration by
parts against $\varrho(R)dR$ gives
$$
 [\mathcal Z_b,\mathcal T_j[K]]w=
 \int\left(D_b k_K-\frac{B_K1}{B_\kappa1}D_b k_\kappa\right)
 (w(R)-A_j^0 w(P))\,dV_{\mathbf g}(R).
$$
The divergence costs $CB(t')^2$. Apply fixed box majorants before
$L^2_x$, insert $w(P)$ in the difference, and use (F6) for $\mathsf f$.
Since $\int_I\mathfrak b_j\lesssim X_I$, the commutator costs
$Cr^s X_I\Omega_j$ in $L^1 L^2$. The average of $\mathcal S$ costs
$Cr^s b_j^*$ by mass cancellation and (F6). With
$\mathcal L G=(\mathbf D^\alpha G_\alpha,dG)$, on either half $I'$,
$$
 \begin{aligned}
 G_{K,b}&=(\mathcal T_j[K] f_{ab})\,\zeta^a,\\
 \sup_{I'}\|G_{K,b}\|_2&\lesssim r^s\Omega_j,\qquad
 \|\mathcal L G_{K,b}\|_{L^1_{I'} L^2}\lesssim
       r^s(b_j^*+X_I\Omega_j).
 \end{aligned} \tag{F9}
$$
This uses (F4) and $|\mathbf D\zeta|\lesssim B^2$ for reconstruction.
For a locally $C^1$ one-form $G$ of finite
$\mathcal E_I(G)=\sup_I\|G\|_2+\|\mathcal L G\|_{L^1_I L^2}$, put
$g_a^G=G(\mathcal Z_a)$ and $G_K=(\mathcal T_j[K]g_a^G)\zeta^a$.
The corresponding bounds are $C\mathcal E_I(G)$ and
$C(\|\mathcal L G\|_{L^1_I L^2}+X_I\mathcal E_I(G))$.
Indeed use the energy supremum on both translated values, and
$|\mathcal P_{\mathcal Z}g^G|\lesssim|\mathcal L G|+B^2|G|$.
All bounds scale by $\|K\|_{C^1}$ for larger profiles.

## One frozen wave formula for both transfers

Fix a compact smooth mean-zero spatial profile $\psi$ and
$P_r^\psi w(P)=\int\psi(z)w(t,x+rz)\,dz$.
Use [F2-01-transfer (T3)–(T4)](F2-01-transfer.md) with the frozen
constant columns $\widehat Z_c=\mathsf M_c^\alpha\partial_{R^\alpha}$
on each component column $w$. In fact
$\widehat\Box w_a=\widehat Z_a\widehat H+
m^{cd}\widehat Z_c\widehat C_{da}$, where
$(\widehat H,\widehat C)=\mathcal P_{\widehat Z}w$.
The future or past fundamental solution convolved with $\psi$ and
cut off at dimensionless times $1$ to $2$ gives
$$
 P_r^\psi w(P)=
 \int r^{-4}\Psi_{\mathsf M}(\Delta/r)\,w(R)dR+
 r\int r^{-4}H_{\mathsf M}(\Delta/r)
     \mathcal P_{\widehat Z}w(R)dR. \tag{F10}
$$
The explicit spherical mean in (T4) is applicable since
$\mathsf M=I_4+O(e)$. It retains both temporal roots.
Both kernels have zero spatial integral at each time, compact support,
and smooth parameter dependence. $\Psi_{\mathsf M}$ is smooth on the
chosen side away from zero. $H_{\mathsf M}$ is piecewise smooth with
a bounded jump at zero from one derivative of the fundamental solution.

For comparison, in the transfer of bare components in (T6) the
profile $|\det\mathsf M|\Psi_{\mathsf M}(\mathsf M\theta)$ gives
a raw kernel against $dR$ equal to
$$
 r^{-4}\frac{\varrho(R)}{d_\sigma}
  \Psi_{\mathsf M}\big((\Delta+U_\sigma\epsilon_F)/r\big).
$$
Its difference from $r^{-4}\Psi_{\mathsf M}(\Delta/r)$ and $r\partial_t$
of the difference at fixed $R$ are bounded by
$Cr^{-4}\mathbf1_{|\Delta|\le Cr}\sqrt r B_j^\circ$.
Indeed $|q(R)-\sigma|\lesssim\sqrt r B_j^\circ$ and
$r|\partial_t(\mathsf M,U_\sigma,d_\sigma)|\lesssim
\min(\sqrt r B(t),e r^{1/4})$. Use (F7) and the bounds for
$\epsilon_F$ also on the profile derivatives. The subtraction of the mass
adds only a time average of $B_j^\circ$ to the bound. This verifies
the tilted (T6).

We use a version that freezes the density and avoids taking a time
trace. At fixed $P$ take $w(R)=\varrho(R)g^G(R)$ for the one-form,
and $w(R)=\varrho(R)(\mathsf f(R)-\mathsf f(P))$ for the array.
Write $v$ for the corresponding factor of $\varrho$, only in this
calculation. For each entry,
$$
 \widehat Z_c w
 =\varrho\,\mathcal Z_c v+
 \partial_{R^\alpha}\big((\mathsf M_c^\alpha-\mathcal Z_c^\alpha(R))w\big)
 +(\operatorname{div}_{\mathbf g}\mathcal Z_c)w. \tag{F11}
$$
This is [W6](O1-01-oneform.md) by the product rule. All derivatives
are in $R$, with the value at $P$ held constant. Thus the first term
of (F10) already contains the volume measure. Take
$K_{\mathsf M}(\theta)=\Psi_{\mathsf M}(\mathsf M\theta)$ **without**
a determinant. We claim on each half
$$
 \begin{aligned}
 P_r^\psi G &=\varrho(P)^{-1}G_{K_{\mathsf M}}+\mathcal R_G,\qquad
 \|\mathcal R_G\|_{L^2_{I'}L^2}
 \lesssim \sqrt r\big(\|\mathcal L G\|_{L^1_I L^2}
                       +\sqrt{X_I}\mathcal E_I(G)\big),\\
 P_r^\psi\mathsf f &=\varrho(P)^{-1}\mathcal T_j[K_{\mathsf M}]\mathsf f
                       +\mathcal R_f,\qquad
 \|\mathcal R_f\|_{L^2_{I'}L^2}
 \lesssim r^{s+1/2}\big(\sqrt{X_I}\Omega_j+e^2\sqrt{X_I}\big).
 \end{aligned} \tag{F12}
$$
The parameter is evaluated at $P$ after forming the fixed-profile
expressions. To verify the estimates, denote the size of the translated
input by $D_*=\mathcal E_I(G)$ or $D_*=r^s\Omega_j$, respectively.
For the latter use (F6) at every fixed displacement in the box.
Use the following bounds before taking the time norm.

* On the left of (F10) freeze $\zeta^a/\varrho$ for the one-form or
  $\varrho$ for the array at the spatial center. The error costs
  $C\sqrt r B(t)D_*$ by (F5). The constant subtraction for the array
  disappears from the leading term by $\int\psi=0$.
* On the right of (F10) changing the argument to the chord costs
  $C\sqrt r B_j^\circ$ times the box majorant by (F7). The raw mass
  has the same bound after averaging in $t'$ since replacing the density
  by $d_\sigma$ at the flat argument gives zero integral. In the
  subtracted term $A_j^0 v$ costs $C D_*$, including the difference
  $A_j^0\mathsf f-\mathsf f(P)$ in the second case.
* Integrate the coordinate divergence in (F11) by parts. A kernel
  derivative cancels the outer $r$. The jump gives an $O(r^{-3})$
  spatial kernel on the diagonal $t'=t$. Both retain
  $|\mathsf M-\mathcal Z(R)|\lesssim\sqrt r B_j^\circ$ by (F3).
  The time average of $B_j^\circ$ and its diagonal value have
  $L^2_t$ norm $O(\sqrt{X_I})$. All these box estimates therefore
  cost $C\sqrt{rX_I}D_*$.
* The last term in (F11) costs $C\sqrt r X_I D_*$ since $r$ times
  a time average of width $Cr$ maps $L^1$ to $L^2$ at cost $C\sqrt r$.
  The first term after contractions costs
  $C\sqrt r(\|\mathcal L G\|_{L^1_I L^2}+X_I D_*)$ for the one-form.
  For the array that term is $\varrho\mathcal S$. Subtract its value
  at $(t',x)$ by the spatial cancellation of $H_{\mathsf M}$.
  Translations by $|z|\le Cr$ cost $Cr^{1/4}\|\varrho\mathcal S(t')\|_{H^{1/4}}$
  in $L^2_x$. The time average is bounded on $L^2_t$ and (F5) gives
  a total $Cr^{5/4}e^2\sqrt{X_I}$ including the outer $r$.

These estimates prove (F12), using $X_I\le1$, $s+1/2=5/4$.
All spatial translations are independent of $x$ after taking kernel
majorants. In particular no time derivative falls on the value
subtracted at $P$. The reference [T4](F2-01-transfer.md) only needs
a frozen constant-coefficient identity, which extends by local smooth
approximation to the indicated one-forms.
