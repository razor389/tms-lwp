# L17-01 · Reconstruction and the commuted divergence

25 December 2026 · [Card](L17.md) · [Notation](../notes/notation.md)

**Result.** (L17.1)–(L17.3) hold including both closed weight edges. The gain $\delta$ is sharp on the actual forward and inverse inputs on every plane. (L17.4) fails even for $p=0$. At $p=0$ the sharp single-output loss relative to its right side is $\mu_j^{1/2}$ as $j\to\infty$. At fixed $p\ne0$ even the ball fails. The argument concerns absolute sources. A signed comparison for long intervals is left open in this module.

## 1. Equation and actual transitions

Write $m=\operatorname{diag}(-1,1,1,1)$, $Q(P)=1+m^{-1}(P,P)$. Use the physical graph $\phi=c_0+p\cdot X+f$ in the fixed linear chart $y=C_p X=(t,x)$ of [frame](../tex/frame.tex), eq:frame-chart. Thus $|p|\le A_1$, $Q_p\ge q_1>0$, $\ell=C_p^{-T}p$, $q=dF$ with $F=f\circ C_p^{-1}$, and
$$
 \mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v,\quad
 H_v=\mathbf g_v^{-1},\quad U_v=H_v(\ell+v),\quad
 a_v=Q(p+C_p^Tv)^{-1/2},\quad \varrho_v=Q_p^{-1/2}/a_v .
$$
The original divergence is $\partial_{X^\alpha}(Q^{-1/2}m^{\alpha\beta}\partial_{X^\beta}\phi)=0$. In this chart it gives $H_q^{\alpha\beta}\partial_\alpha q_\beta=0$. We keep $n=(-H_q^{00})^{-1/2}$, $T=-nH_qdt$ and $dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$. The shift is allowed. All estimates use positive component norms in $dx,dt$. There are no optical or sign restrictions.

Take a smooth exact graph on a closed interval $0<|J|\le1$, $q\in C(J,H^\infty)$, $E_t=\|q(t)\|_{H^{1+\gamma}}$, $E=\sup_J E_t$ small, $2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$, $\delta_p=E(|p|+E)$. All truncated slopes have $Q\ge Q_p/2$, $-H^{00}\ge1/2$ by the frame module. The constants in the estimates below are uniform in $\gamma$, the indicated planes, all smooth exact approximants with this smallness, intervals and time directions, higher norms, frequencies, truncations and weights. They allow $A_1,q_1$, the fixed cutoff and bounded derivatives of the indicated maps on a fixed neighborhood. No mass bound is assumed.

The quantization is pointwise multiplication and spatial Fourier multipliers $\mathsf S_l=\chi(-i\partial_x/\mu_l)$, $\mu_l=2^l$, $\mathsf S_{-1}=0$, $P_l=\mathsf S_l-\mathsf S_{l-1}$ for $l\ge0$, including the ball. The smooth real even $\chi$ is one on the unit ball and zero for $|\xi|\ge2$. Put $[P_j,A]v=P_j(Av)-A P_jv$, $q_l=P_lq$, $s_l=\mathsf S_l q$. Write $q_{\rm t}$ for the temporal component of $q$. For a spatial array $z_{i\beta}$ define $R_q z$ by
$$
 (R_qz)_{i\beta}=z_{i\beta},\qquad
 (R_qz)_{0i}=z_{i0},\qquad
 (R_qz)_{00}=-\frac{2H_q^{0i}z_{i0}+H_q^{ih}z_{ih}}{H_q^{00}}.
 \tag{1}
$$
Then $R_q\partial_x q=\partial q$ by closure and the exact equation. With $\vartheta=e^{-1}$, the maps are
$$
 \mathsf F z=a_q e^T(R_qz)e,\qquad
 \mathsf T v=\vartheta^T v\vartheta,\qquad
 \mathsf G v=a_q^{-1}\mathsf T v .
$$
In particular $w=\mathsf F\partial_x q$, $\Theta=\mathsf T w$, $\partial q=\mathsf G w$. A solved row at $s_l$ in an algebraic approximation is allowed. In the connection and all differentiated coefficients the actual row is $\partial_t s_l=\mathsf S_l\partial_t q$, including inward limits at the faces.

For a smooth $A(q,e)$ take $A_*=A(0,I_4)$ and $D_A=1$ on a slice, improved to $D_A=|p|+E_t$ for $e,\vartheta,\varrho_q,\mathsf F,\mathsf T,\mathsf G$. Write $K_A(t)=D_A E_t$, $K_A=E$ or $\delta_p$ respectively on $J$. Define
$$
 |h|_{l,r}=\sum_{|\sigma|\le2}\mu_l^{-|\sigma|}\|\partial_x^\sigma h\|_r/\sigma!,
 \qquad d_i=\|q_i\|_\infty,\quad f_i=\mu_i^{1+\gamma}\|q_i\|_2 .
$$
By Bernstein and finite overlap, $d_i\lesssim\mu_i^{-\delta} f_i$, $\|f\|_{\ell^2}+\sum_i d_i\lesssim E_t$. For $i\le l$ the scaled norms of $q_i,s_i$ in supremum are bounded by $C d_i,C E_t$. Leibniz gives the product bound with one factor in $|\,\cdot\,|_{l,r}$ and the others in $|\,\cdot\,|_{l,\infty}$.

Start at $(s_{-1},Y_{-1})=(0,I_4)$. Use
$$
 Y_i=(I_4-U_{s_i}\otimes q_i)Y_{i-1},\qquad
 e^{(i)}=\mathcal C(s_i,Y_i),\qquad
 \mathcal C(v,Y)=Y(m^{-1}Y^T\mathbf g_vY)^{-1/2}.
$$
In $|\,\cdot\,|_{l,\infty}$ each factor differs from $I_4$ by $O((|p|+E_t)d_i)$. Multiplying and telescoping gives $|Y_i-I_4|_{l,\infty}\lesssim (|p|+E_t)E_t$. For $Z_i=(s_i,Y_i)$ and $\Psi(v,Y)=A(v,\mathcal C(v,Y))$, write
$$
 \begin{aligned}
 \mathcal R_l h&=(h,-U_{s_l}\otimes(h\circ Y_{l-1})),\\
 M_l&=\int_0^1 d\Psi_{Z_{l-1}+\tau\mathcal R_l q_l}\mathcal R_l\,d\tau,\qquad
 \Delta_l A=\Psi(Z_l)-\Psi(Z_{l-1})=M_l q_l .
 \end{aligned}                                                     \tag{2}
$$
The Gram series is smooth throughout the segments. In the improved case the $Y$ differential is paired with $U_{s_l}$. The $v$ differential at fixed $Y$ passes through $\mathbf g_v,H_v,a_v$ since (1) uses $H_v$. Their differentials are $O(|p|+E_t)$, using $d\log a_v[h]=-h(U_v)$ by the determinant. Each positive scaled spatial derivative of $M_l$ carries a differentiated argument of size $O(E_t)$. Hence
$$
 |M_l|_{l,\infty}\lesssim D_A,\qquad
 |\Delta_l A|_{l,r}\lesssim D_A\|q_l\|_r,\quad r=2,\infty .          \tag{3}
$$
Stop the series at $i$ for $A(s_i,e^{(i)})$. For $A(q,e^{(i)})$ continue after $i$ using $\Psi(v,Y)=A(v,e^{(i)})$ with $e^{(i)}$ fixed in the $v$ differential, retaining its scaled spatial bounds.

For output $j\le l$ use the value of (3) and for $j>l$ invert the spatial Laplacian on the output annulus. No support assumption on $\Delta_l A$ enters. Thus
$$
 \mu_j^{1+\gamma}\|P_j(A-A_*)\|_2
 \lesssim D_A\sum_l
 \begin{cases}
  2^{-(1+\gamma)(l-j)} f_l,&l\ge j,\\
  2^{-(1-\gamma)(j-l)} f_l,&l<j .
 \end{cases}                                                       \tag{4}
$$
Both tails are uniformly summable. Plancherel using the finite overlap partition proves the Sobolev estimate. For spatial differences use $C D_A\sum_l d_l\min(1,\mu_l|z|)\lesssim K_A(t)|z|^\delta$ by splitting the geometric sums. This proves (L17.1) and $\|A-A_*\|_\infty\lesssim K_A(t)$, also at every partial frame. Absolute convergence in $L^2$ and supremum follows directly from (3).

## 2. The weighted sums and inversion

Set $\|v\|_{X_{a,\omega}}=\|(\omega_j\mu_j^a\sup_J\|P_jv\|_2)_j\|_{\ell^2}$. Use $0<\omega_j\le1$ and $\omega_j/\omega_k\le2^{\nu_+(j-k)_++\nu_-(k-j)_+}$ with $0\le\nu_+\le1-\gamma$, $0\le\nu_-\le\gamma$. Put $v_k=P_kv$ for smooth $v\in C(J,H^\infty)$. On one slice,
$$
 \|[P_j,A]v_k\|_2\lesssim K_A(t)\|v_k\|_2
 \begin{cases}
  \mu_j^{-1-\gamma}\mu_k^{3/2},&k\le j-4,\\
  \mu_j^{-\delta},&|k-j|\le3,\\
  \mu_j^{3/2}\mu_k^{-1-\gamma},&k\ge j+4 .
 \end{cases}                                                       \tag{5}
$$
For neighboring indices use the $\delta$ moment of the convolution kernel against $A(x-z)-A(x)$, including $P_0$. Otherwise $P_j v_k=0$ and the coefficient frequency is in $[3\mu_h/8,17\mu_h/8]$ in modulus, $h=\max(j,k)$. This only uses blocks $|m-h|\le2$ in (4). For $k<j$ take $v_k$ in supremum. For $k>j$ take the two factors in $L^2$ and use the output kernel in $L^2$ at cost $C\mu_j^{3/2}$ even at $j=0$.

Take separate time suprema at fixed indices. Multiply by $\mu_j^{a+\delta}$ and remove $\mu_k^a$ from the input. Before the weight ratio the off-diagonal kernels are
$$
 2^{-(3/2-a)(j-k)}\ (j-k\ge4),\qquad
 2^{-(1+\gamma+a)(k-j)}\ (k-j\ge4).
$$
For $a=\gamma$ these are exactly the powers $3/2-\gamma,1+2\gamma$ of [L1-04](L1-04-result.md) (4). After the weight ratio the gaps are at least $1/2,1+\gamma$. For $a=\gamma-1$ they are at least $3/2,\gamma$. The middle range costs a uniform constant. Young on the zero extensions and the term $(A-A_*)P_jv$ give for both $a$
$$
 \|(\omega_j\mu_j^{a+\delta}\sup_J\|[P_j,A]v\|_2)_j\|_{\ell^2}
 +\|(A-A_*)v\|_{X_{a,\omega}}\lesssim K_A\|v\|_{X_{a,\omega}} .      \tag{6}
$$
The unweighted smooth input expansion converges absolutely in $C(J,L^2)$ before estimating any weighted sequence. No $\inf\omega_j$ occurs. This proves (L17.2) including the two edges. All bounds have a slice version with $K_A(t)$.

Apply (6) to (1) and the maps in both directions, including $a_q$ and $a_q^{-1}$ as multipliers. It gives
$$
 W_{\gamma,\omega}:=\|w\|_{X_{\gamma,\omega}}\simeq
 \|\Theta\|_{X_{\gamma,\omega}}\simeq
 \|\partial q\|_{X_{\gamma,\omega}}\simeq\|\partial_xq\|_{X_{\gamma,\omega}} .
$$
For $b_j=\mu_j\sup_J\|q_j\|_2+\sum_{\alpha=0}^3\sup_J\|\partial_\alpha q_j\|_2$ let $H_{\gamma,\omega}=\|(\omega_j\mu_j^\gamma b_j)_j\|_{\ell^2}$. For $j\ge1$ use $\mu_j\|q_j\|_2\le2\|\partial_x q_j\|_2$. For any $s_0\in J$,
$$
 \omega_0\sup_J\|P_0q\|_2\le\omega_0\|P_0q(s_0)\|_2+
              |J|\omega_0\sup_J\|P_0\partial_t q\|_2 .
$$
The reverse bounds follow from $b_j$ and Bernstein. Thus
$$
 H_{\gamma,\omega}\simeq\|q\|_{X_{1+\gamma,\omega}}
 \simeq\omega_0\|P_0q(s_0)\|_2+W_{\gamma,\omega}.                    \tag{7}
$$
On any slice use that time for $s_0$ and drop each supremum in these equivalences. In particular $\|w(t)\|_{H^\gamma}\lesssim E_t$ and $E_t\lesssim H_{\gamma,1}$. No supremum passes through a square sum.

For the ball, take $F(0)=0$, $F_t(0,x)=\alpha r^{3/2}\psi(rx)$, $0<r<1$, $\psi$ real Schwartz of unit $L^2$ norm supported in frequency inside the unit ball. Use [frame](../tex/frame.tex), sec:frame-series with radius one, on the common $J=[0,(\log2)/2]$. The degree $n$ term has actual support $|\xi|\le nr$ by addition, with $\sup_J\|v_n\|_2\lesssim\alpha 2^{-n/2}$ for small $\alpha$. Since $\omega_j\mu_j^\gamma\le\omega_0\mu_j$, the contribution to $\|\partial_xq\|_{X_{\gamma,\omega}}$ is bounded by $C\omega_0 nr(1+nr)\alpha 2^{-n/2}$ by geometric summation up to $2nr$ and the ball. Hence $W_{\gamma,\omega}\lesssim\omega_0 r\alpha$ while $\omega_0\|P_0 q(0)\|_2=\omega_0\alpha$. The [current](../tex/current.tex), sec:cur-ball, by itself only tested the unweighted derivative supremum.

## 3. Gain on actual forward and inverse inputs

Here and below use sec:frame-series on either half of $|t|\le c/\lambda$ for data of radius $C_*\lambda$, $\lambda=\mu_j$, with $c C_*\le(\log2)/2$. For initial $H^{1+\gamma}$ size $\asymp\alpha$ small it yields $E\asymp\alpha$ and $\sup_J\|q\|_{H^{2+\gamma}}\lesssim\lambda\alpha$ by the degree supports and exponential decay. The algebra bound at $1+\gamma$ from that construction and (1), (4) give $\|\partial_t q\|_{H^{1+\gamma}}\lesssim\lambda\alpha$. Integrate separately on each block and apply Minkowski to the integral. Thus $\|q\|_{X_{1+\gamma,1}}+H_{\gamma,1}\lesssim\alpha$ by (7) on either half.

Fix any plane and $\lambda$ large. Put $r_p=|p|+\alpha$, $d=\alpha\lambda^{-\delta}$, $q^L=\rho\,dt$, $\rho=\pm\alpha\psi(x)$ with sign that of $\ell_0$ (plus at zero), $\psi(0)=1$ real Schwartz supported in frequency in $|\xi|<1/8$. Write $a_L=a_{q^L}$, $U_L=U_{q^L}$. At the origin $|U_L(0)|\simeq r_p$ by invertibility of $\mathbf g_{q^L}$ and the sign. Since $U_L^{\rm sp}=(1-\rho U_L^0)\ell_{\rm sp}$, choose a unit vector $\zeta$ along $\ell_{\rm sp}$ in either orientation (arbitrary if zero) with
$$
 c_\zeta=U_L^0+\zeta\cdot U_L^{\rm sp},\qquad |c_\zeta(0)|\gtrsim r_p .
$$
Let $Z=(0,\zeta)$ and take
$$
 F(0,x)=d\lambda^{-1}f(\lambda x),\qquad F_t(0,x)=\rho(x)+V(x),
 \qquad V=d(\partial_\zeta f)(\lambda x) .
$$
Choose $\widehat f$ a pair of real nonnegative smooth bumps reflected about zero near $\pm r_0\zeta$, $r_0<1/2$ close to $1/2$, wholly inside $0<|\xi|<1/2$. The annular multiplier $\Pi=\chi(D_x)-\chi(2D_x)$ equals one at radius one, hence is positive near the doubled bumps uniformly in direction. On the positive doubled bump the convolution for $(\partial_\zeta f)^2$ has one sign and $\partial_\zeta$ has multiplier bounded away from zero. Consequently
$$
 \mathcal V=P_j(V\partial_\zeta V),\qquad
 \|\mathcal V\|_2\simeq d^2\lambda^{-1/2},\qquad
 \||x|\mathcal V\|_2\lesssim d^2\lambda^{-3/2}.
$$
These data have slope size $\asymp\alpha$ and $P_j\partial_x q(0)=0$.

On the face the low projection fixes all spatial columns and changes only the time entry of the Gram matrix. For each of boundedly many high blocks, the change of the Gram matrix is $-a_{s_l}^2(q_l\circ Y_{l-1})^T(q_l\circ Y_{l-1})$. In the linear part of $Y_l-Y_{l-1}$ applied to $Z$ replace $U_{s_l}$ by $U_L$, $Y_{l-1}Z$ by $Z$, since each error brings a second high factor. Summation and $d\log a_v[h]=-h(U_v)$ give
$$
 eZ=Z-U_L V+O(d^2),\qquad
 a_q=a_L(1-c_\zeta V)+O(d^2).
$$
Here the errors also cost $O(d^2\lambda^{-3/2})$ in $L^2$ by taking one high factor there. The simplification $q^H(U_L)=c_\zeta V$ uses the parallelism of $U_L^{\rm sp}$ and $\zeta$, with $q^H=q-q^L$ on this face. For $R=\partial q$,
$$
 R(Z,Z)=\partial_\zeta V,\quad
 R(Z,U_L)=c_\zeta\partial_\zeta V+U_L^0\partial_\zeta\rho,\quad
 \|R\|_\infty\lesssim\alpha+\lambda d.
$$
The coefficient $a_q$ contributes once and the two slots contribute twice in $w_{ZZ}$. Projecting and putting $D=r_p d^2\lambda^{-1/2}$ gives
$$
 \begin{aligned}
 (P_jw)_{ZZ}&=-3a_L(0)c_\zeta(0)\mathcal V+O_{L^2}(\lambda^{-\delta}D),\\
 (P_j\Theta)_{ZZ}&=-a_L(0)c_\zeta(0)\mathcal V+O_{L^2}(\lambda^{-\delta}D).
 \end{aligned}                                                     \tag{8}
$$
Indeed the two-high-factor remainders in the coefficients cost $O(d^2\lambda^{-3/2}(\alpha+\lambda d))$. The $\partial_\zeta\rho$ term and freezing $a_L,a_L c_\zeta$ cost $O((r_p\alpha d+\alpha d^2)\lambda^{-3/2})$ using first moments, $\|\partial_x a_L\|_\infty\lesssim r_p\alpha$, $\|\partial_x U_L\|_\infty\lesssim\alpha$. The frozen linear term misses the output. Divide by $D$ and use $d/r_p\le\lambda^{-\delta}$ and $\alpha/(\lambda d)=\lambda^{-1+\delta}$.

The first line of (8) is the $ZZ$ entry of $[P_j,\mathsf F]\partial_x q$. By (6) on the slice $\|P_jw\|_2\lesssim D$ in all entries. Since $\vartheta Z=Z+O(r_p d)$ and $a_q^{-1}=a_L^{-1}+O(r_p d)$, the $ZZ$ entries of $[P_j,\mathsf T]w$ and $[P_j,\mathsf G]w$ have respective leading coefficients $2a_L(0)c_\zeta(0)$ and $3c_\zeta(0)$ multiplying $\mathcal V$, with the same error as (8). Here $P_jR(Z,Z)=0$ and the additional freezing uses the first moment of $\mathcal V$. All three norms are therefore $\gtrsim D=r_p\alpha^2\lambda^{-\gamma-\delta}$. This disproves any increased gain uniformly over the weights already at $\omega=1$, even on $p=0$, and tests the constrained $v=w$ for both inverses.

## 4. Differentiated inputs and the absolute energy cost

For the actual time row first prove
$$
 \|\partial_{t,x} A\|_{H^\gamma}\lesssim K_A(t).                    \tag{9}
$$
Spatial derivatives follow from (4). The solved system and (6) on a slice imply $\|\partial_t q\|_{H^\gamma}\lesssim E_t$. For $i\le l$ use the spatial support to get $|\partial_t q_i|_{l,\infty}\lesssim \mu_i^{1-\delta} E_t$. Sum over $i$ to bound the scaled $\partial_t s_l$. Differentiating the transition product once costs at most
$$
 C\sum_{i\le l} E_t\mu_i^{1-\delta}(d_i+|p|+E_t)
 \lesssim E_t\mu_l^{1-\delta}
$$
for $|\partial_t Y_l|_{l,\infty}$, since the products on both sides are bounded. Differentiating the smooth factors in (2) then gives $|\partial_t M_l|_{l,\infty}\lesssim E_t\mu_l^{1-\delta}$, hence
$$
 \mu_l^\gamma |\partial_t\Delta_l A|_{l,2}
 \lesssim D_A\mu_l^\gamma\|\partial_t q_l\|_2+
                   E_t\mu_l^{-\delta} f_l .
$$
The analogue of (4) now has exponents $\gamma,2-\gamma$. Both are summable and the input has square norm $\lesssim K_A(t)$. This proves (9) without replacing a truncated time derivative by a solved row.

In particular $\|\partial\mathsf F\|_3\lesssim\delta_p$ by Bernstein and $\sum_l\mu_l^{-\delta}<\infty$. For $v_k=P_kv$ the products $P_j((\partial\mathsf F)v_k)$ cost at most $C\delta_p\|v_k\|_2$ times
$$
 \mu_j^{-\gamma}\mu_k^{3/2}\quad(k\le j-4),\qquad
 \mu_k\quad (|k-j|\le3),\qquad
 \mu_j^{3/2}\mu_k^{-\gamma}\quad(k\ge j+4).
$$
Use the support argument of (5) and (9) off the diagonal, and $L^3\cdot L^6\subset L^2$ in space on it. From input $\gamma$ to output $\gamma-1$ the two kernels before weights are $2^{-(j-k)}\mu_k^{-\delta}$ and $2^{-2\gamma(k-j)}\mu_j^{-\delta}$, so both weight edges are allowed. For $\partial w=(\partial\mathsf F)\partial_xq+\mathsf F\partial_x\partial q$, use this estimate and then (6) at $a=\gamma-1$ on the second term. A second application of (6) now gives
$$
 \begin{aligned}
 \|\partial w\|_{X_{\gamma-1,\omega}}&\lesssim H_{\gamma,\omega},\\
 \left\|\left(\omega_j\mu_j^{\gamma-1+\delta}
  \sup_J\|[P_j,e_c^\alpha]\partial_\alpha w\|_2\right)_j\right\|_{\ell^2}
 &\lesssim\delta_p H_{\gamma,\omega}.
 \end{aligned}                                                     \tag{10}
$$
All rows are included. In particular the time commutator costs the same as a spatial one.

Set $V_{ab}=P_j w_{ab}$ and $G_b=V_{ab}\vartheta^a$ in the dual coframe. With $\mathcal S$ the trace and curl of [source](../tex/source.tex), eq:src-slots, put $C_{j,b}=m^{ca}[P_j,e_c^\alpha]\partial_\alpha w_{ab}$. Then
$$
 \begin{aligned}
 \mathbf D^\alpha(G_b)_\alpha
 &=P_j\mathcal S_{{\rm tr},b}-C_{j,b}
                   -m^{ca}G_b(\mathbf D_{e_c}e_a),\\
 dG_b(e_c,e_a)
 &=P_j\mathcal S_{{\rm curl},ca,b}
   -[P_j,e_c^\alpha]\partial_\alpha w_{ab}
   +[P_j,e_a^\alpha]\partial_\alpha w_{cb}-G_b([e_c,e_a]).
 \end{aligned}                                                     \tag{11}
$$
The subtractions and both differentiated slots in $\mathcal S$ need the full $\mathbf D e$ bound. The stress current $-S[G_b]^\alpha{}_\beta e_0^\beta$, $S[G]=G\otimes G-\frac12\mathbf g\,\mathbf g^{-1}(G,G)$, sees only the symmetric deformation in its multiplier term. The comparison of $2\sum_b\int S[G_b](T,e_0)d\mu_g$ with $\|V\|_2^2$ has relative error $O(\delta_p)$ by [current](../tex/current.tex). The frame lemma gives $\|\mathbf D e\|_\infty\lesssim B^2$, $B^2=\sum_l\mu_l d_l^2$. The projected source in (11) costs $CB^2 E_t$ in the unweighted $\mu_j^\gamma\ell^2$ slice norm by [translations](../tex/translations.tex), eq:tr-weighted. Only the unit weight slice bound is needed here.

Apply eq:cur-one to (11) in either direction between $s_0$ and each $t\in J$. On $\mathcal J_s=\{j:|J|\mu_j^{1-\delta}\le1\}$, Minkowski for the integrated sources, (7) and (10) yield
$$
 \|(\mu_j^\gamma\sup_J\|P_j w\|_2)_{j\in\mathcal J_s}\|_{\ell^2}
 \lesssim E_{s_0}+(\delta_p+\mathcal I(J))H_{\gamma,1},
 \qquad \mathcal I(J)=\int_J B^2dt.                                 \tag{12}
$$
On complementary indices the absolute commutator sum from (10) retains the multiplier $|J|\mu_j^{1-\delta}$. Subdivision into $\lceil |J|\mu_j^{1-\delta}\rceil$ intervals leaves that order of comparison count.

There is a second useful bound, with sharp horizontal power. Return to (2)–(3) for $e$. For the value and first scaled derivative one can replace $|p|+E_t$ there by $|p|+B$, since $\sum d_i\lesssim B$ and smallness is still secured by $E_t$. The spatial difference costs $C(|p|+B)\sum_l d_l\min(1,\mu_l|z|)$, so $[e]_{C^{1/2}_x}\lesssim (|p|+B)B$ by Cauchy–Schwarz and $\sum_l\mu_l^{-1}\min(1,\mu_l|z|)^2\lesssim |z|$. The same size times $\mu_k^{-1/2}$ bounds $\|P_k(e-I_4)\|_\infty$ by the kernel moment, using the value at $k=0$. For $k\le j+3$ use the half moment at $j$ in the commutator. For $k\ge j+4$ use the coefficient at $k$ in supremum. From $\mu_k^{\gamma-1}\|P_k\partial w\|_2$ to $\mu_j^{\gamma-1/2}\|C_j\|_2$ the respective kernels after removing $(|p|+B)B$ are $2^{-(1-\gamma)(j-k)}$ and $2^{-\delta(k-j)}$. By (10) on each slice,
$$
 \left\|(\mu_j^{\gamma-1/2}\|C_j\|_{L^1_JL^2_x})_j\right\|_{\ell^2}
 \lesssim \int_J (|p|+B)B E_t\,dt .                                \tag{13}
$$
Thus for $p=0$ the ball does obey (L17.4). The following test at high output reaches the loss in (13).

## 5. A velocity face on every plane

This calculation tests $C_j$ itself, including the time row in (11). Write $\ell=(\kappa,r)$, $c_*=1-|r|^2=(1+|p_{\rm sp}|^2)^{-1}>0$, $a_*=Q_p^{-1/2}$. For pure velocity data $F(0)=0$, $F_t(0)=V$, every $q_l$ on this face is a multiple of $dt$. Thus the transitions fix the three spatial columns, and the Gram updates only change the time entry. Orthonormality and future orientation give exactly
$$
 \begin{gathered}
 D(V)=1-2\kappa V-c_*V^2=n^2=\varrho_q^2,\qquad
 e_h=\partial_h,\qquad e_0=\mathscr E(V)=D(V)^{-1/2}(1,-Vr),\\
 w_{00}=w_{ih}=0,\qquad w_{0h}=a_*D(V)^{-1}\partial_h V,\qquad
 \partial_t q_{\rm t}=2V r\cdot\partial_x V .
 \end{gathered}                                                     \tag{14}
$$
The time-time value uses $-w_{00}+\sum_i w_{ii}=0$ and the last identity follows from (1). In particular
$$
 C_{j,b}=-[P_j,\mathscr E^\alpha(V)]\partial_\alpha w_{0b},
 \qquad \mathscr E'(s)=D(s)^{-3/2}(\kappa+c_*s,-(1-\kappa s)r).
 \tag{15}
$$

Take $\lambda=\mu_j$ large and $\rho$ as in Section 3. For $\tau=\delta$ or $1/2$ let
$$
 d=\alpha\lambda^{-\tau},\quad h=\lambda^{-2(1+\gamma-\tau)/3},\quad
 V=\rho+v,\qquad v=d\,\Psi(x/h)\cos(r_0\lambda x_i).
$$
Choose $|r_i|\ge |r|/\sqrt3$ (any $i$ at $r=0$). The real Schwartz $\Psi$ has smooth even nonnegative, nonzero Fourier transform supported in a sufficiently small ball. Use $r_0$ just below $1/2$ as before. Since $\lambda h\ge1$, both high packets miss $P_j$ and the symbol is uniformly positive on the doubled packets. Uniformly for both widths,
$$
 \begin{aligned}
 d\lambda^{1+\gamma}h^{3/2}&=\alpha,\qquad
 M=d\lambda^2 h^{3/2}=\alpha\lambda^{1-\gamma},\\
 \|q(0)\|_{H^{1+\gamma}}&\simeq\alpha,\qquad
 B(0)^2\simeq\alpha^2+\lambda d^2,\qquad
 \|\partial_x^2 v\|_2+h^{-1}\||x|\partial_x^2 v\|_2\lesssim M.
 \end{aligned}                                                     \tag{16}
$$
The $B$ comparison uses boundedly many high blocks summing to $v$, with $|v(0)|\simeq d$. Section 3 realizes these data with $H_{\gamma,1}\lesssim\alpha$.

For the time derivative use the trace on the slab and then (14) on the face. In particular
$$
 \partial_t w_{00}=a_q\Delta V+
              2a_q\sum_i(\partial_t e_i^0)\partial_i V.
$$
In $\partial_t w_{0b}$ for spatial $b$ the Hessian derivative contributes
$$
 a_q D(V)^{-1/2}\big(\partial_b(2V r\cdot\partial_x V)
                             -V(r\cdot\partial_x)\partial_b V\big)
$$
and all other terms differentiate a coefficient or a frame slot. In $L^2$ these products are $O(\alpha M)$. Indeed $\|\partial_x V\|_4^2\lesssim\alpha^2+d M$ by separating the two scales. For $A=e,a_q$ we have $\|\partial A\|_2\lesssim\alpha$ by (9) and $\|\partial A\|_\infty\lesssim\lambda d$ using (1), $\partial_\alpha e=\mathbf D_\alpha e-(U_q\otimes\partial_\alpha q)e$, (16) and the frame lemma on this face. Pair the first bound with $\|\partial_x\rho\|_\infty\lesssim\alpha$ and the second with $\|\partial_x v\|_2\lesssim M/\lambda$. Also $\|\partial q\|$ in these products is bounded pointwise by $C|\partial_x V|$. Spatial derivatives follow from (14). In array form, with derivative index first and column index second,
$$
 (\partial_\alpha w_{0b})_{\alpha b}
 =a_*\begin{pmatrix}\Delta v&0\\0&\partial_x^2v\end{pmatrix}
      +O_{L^2}((\alpha+\lambda^{-(1-\gamma)})M).
 \tag{17}
$$
The last power allows the low Hessian of size $O(\alpha)$. In particular no time derivative was inferred from a face-only identity for $e_i$.

Expand $\mathscr E(V)=\mathscr E(\rho)+\mathscr E'(\rho)v+O(d^2)$. The smooth low coefficient has spatial Lipschitz constant $\lesssim r_p\alpha$, so its commutator costs $C r_p\alpha M/\lambda$ by the first kernel moment. The high coefficient has size $O(r_p d)$, paying for the error in (17). The main array there misses $P_j$, so only the projected product remains. Freeze $\mathscr E'(\rho)$ at the origin inside this product at cost $C\alpha h d M$ by (16). With $s=\rho(0)$ we get
$$
 \begin{aligned}
 C_{j,0}&=-a_*(\mathscr E')^0(s)P_j(v\Delta v)+\mathrm{err}_0,\\
 C_{j,b}&=-a_*P_j(v\,(\mathscr E')^{\rm sp}(s)\cdot\partial_x\partial_b v)
                      +\mathrm{err}_b,\qquad b=1,2,3,\\
 \|\mathrm{err}\|_2&\lesssim r_p d M
 \left(\alpha+\lambda^{-(1-\gamma)}+\frac{\alpha}{\lambda d}
                       +\frac d{r_p}+\frac{\alpha h}{r_p}\right).
 \end{aligned}                                                     \tag{18}
$$
The parenthesis is as small as needed for small $\alpha$ and large $\lambda$ uniformly. In (15), $|(\mathscr E')^0(s)|\gtrsim|\kappa|+\alpha$ by the sign choice, and $|(\mathscr E')^{\rm sp}(s)|\simeq |r|$. On the doubled positive packet the convolution for $v\Delta v$ has constant sign and is bounded below in modulus by $c\lambda^2$ times the positive convolution of the bumps. For $v(r\cdot\partial_x)\partial_i v$ use $|(r\cdot\xi)\xi_i|\gtrsim |r|\lambda^2$ with fixed sign on the original positive packet, by the choice of $i$ and the small Fourier radius of $\Psi$. The doubled positive, negative and central packets are disjoint. Plancherel and scaling of $\Psi^2(x/h)$ thus give respective lower bounds $c d M$ and $c|r|d M$ after projection. Consequently
$$
 \lambda^\gamma\|C_j(0)\|_2\gtrsim r_p\alpha^2\lambda^{1-\tau},
 \qquad B(0)^2 H_{\gamma,1}\lesssim\alpha^3\lambda^{1-2\tau}.
 \tag{19}
$$
These estimates pass to the integrated test by choosing a sufficiently short half interval at fixed data on either side. Indeed $C_j$ is continuous in $L^2$, $B^2$ is continuous by smooth block decay, and $H_{\gamma,1}$ can only decrease on restriction. Both sides gain the same length factor. At $\tau=\delta$ this attains the power in (10) for all tilts. At $\tau=1/2$ the ratio is at least $c(r_p/\alpha)\sqrt\lambda$, matching (13) at $p=0$ and violating (L17.4) for every plane. In particular the zero-tilt obstruction uses an actual background velocity and a second scale.

**Fixed output including the ball.** For completeness, at any fixed $p\ne0$ take $\rho=0$, $h=\lambda^{-1}$, $d=\alpha\lambda^{-\delta}$ and $v=d\Psi(\lambda x)\cos(R\lambda x_i)$ for any $j\ge0$. Here take $\widehat\Psi$ even, smooth, positive inside the unit ball and zero outside. Choose $R>8$ large and fixed. Equations (14)–(18) now have no low errors, and (17) has error $O_{L^2}(d M)$ with constants depending on $R$. For this improvement every derivative of $V$ is on the high scale, $\|\partial e\|_\infty+\|\partial a_q\|_\infty\lesssim_R\lambda d$ and $\|a_q-a_*\|_\infty\lesssim_R d$. The error in (18) is $O_{L^2}(d^2 M)$. In scaled variables the doubled carriers miss the output. For $f=\Psi\cos(Rx_i)$ the remaining products after projection by $\Pi$ (use $\chi(D_x)$ for $j=0$) are
$$
 \Pi(f\Delta f)=\tfrac12\Pi(\Psi\Delta\Psi-R^2\Psi^2),\qquad
 \Pi(f(r\cdot\partial_x)\partial_i f)
   =\tfrac12\Pi(\Psi(r\cdot\partial_x)\partial_i\Psi-R^2r_i\Psi^2).
$$
Both profiles of $\Pi$ are one at radius one, where $\widehat{\Psi^2}>0$. Taking $R$ large gives lower bounds $cR^2$ and $c|r|R^2$. Now $\mathscr E'(0)=(\kappa,-r)$ is nonzero, giving the ratio $\gtrsim_p\alpha^{-1}\lambda^\delta$ in (19) for small $\alpha$. Thus the tilt test of L1-04 (5)–(9) also persists at any fixed output as $\alpha\downarrow0$.

## 6. Boundary and versions

In (11) the projected scalar source and the connection correction have single-output integrated cost $\lesssim \mu_j^{-\gamma}\mathcal I(J)H_{\gamma,1}$ by the slice bound and (7). They cannot absorb (19) in the absolute divergence norm. There is no lower bound here on the signed change of the mass. The first unsupported propagation line after (12) for $\mathcal I(J)\le1$ is
$$
 \|(\mu_j^\gamma\sup_J\|P_j w\|_2)_{j\notin\mathcal J_s}\|_{\ell^2}
 \stackrel{?}{\lesssim} E_{s_0}+(\delta_p+\mathcal I(J))H_{\gamma,1}.
$$
A comparison retaining signs or using different tests is required. No chord estimate, dispersion, construction at rough regularity, uniqueness or unweighted endpoint bound entered this derivation.

SHA-256 prefixes of local files used. The L1 calculations were retested as claims. This note is an independent energy calculation pending separate referee review.

| File | Locator | Version |
|---|---|---|
| [L17](L17.md) | (L17.1)–(L17.4) | EA4E58DC4F42 |
| [Notation](../notes/notation.md) | Physical and normalized slopes, spatial blocks | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | eq:frame-chart, eq:frame-solved, eq:frame-definition, eq:frame-main, eq:frame-recurrence, eq:frame-normalization, sec:frame-series | B24472725A08 |
| [Source](../tex/source.tex) | eq:src-slots, eq:src-form | 002E316EA05A |
| [Translations](../tex/translations.tex) | eq:tr-fields, eq:tr-weighted | 1738BD775796 |
| [Current](../tex/current.tex) | eq:cur-one, eq:cur-slope, sec:cur-ball | 726E074326D3 |
| [Spatial proof](L1-02-reconstruction.md) | (B1)–(B15) | 3A8E1E07937E |
| [Energy and reconstruction](L1-04-result.md) | (2), (4)–(11) | C6F2E0B6C6CA |
