# A3-01 · The chord derivative and commutation

21 December 2026 · [Question](A3.md) · [Transfer](A3-01-transfer.md) · [Result and tests](A3-01.md)

Use the normalized affine graph and spatial cutoffs of
[A2-01-frame (R1)–(R10)](A2-01-frame.md). Thus $|p|\le A_1$,
$Q_p\ge q_1>0$, $X(y)=Ey+ZF(y)$, $q=dF\in C_I H^\infty_x$,
$\mathbf g_q^{\alpha\beta}F_{\alpha\beta}=0$,
$0<|I|\le1$, $e=\sup_I\|q\|_{H^{7/4}}\ll1$,
$B^2=\sum_{l\ge0}2^l\|P_lq\|_\infty^2$ and $X_I=\int_I B^2\le1$.
Write $m=\operatorname{diag}(-1,1,1,1)$, $\bar m=m+dz^2$.
The fixed linear normalization preserves the slices. For small $v$,
$$
 H_v=E+Z\otimes v,\quad \mathbf g_v=H_v^T\bar m H_v,\quad
 Z=H_v U_v+a_v\nu_v,\quad U_v=\mathbf g_v^{-1}(\ell+v),\quad
 d_v=\sqrt{|\det\mathbf g_v|}=Q_p^{-1/2}/a_v.
$$
Here $\ell=C^{-T}p$, $a_v=Q(p+C^Tv)^{-1/2}$ and $\nu_v$ is the
upward normal. Use $\mathbf g=\mathbf g_q$, $g$ on $\Sigma_t$,
$dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$ with $\varrho=d_q$
and $T=-n\mathbf g^{-1}dt$. All norm estimates are positive component
bounds with $dx,dt$. Constants allow $A_1,q_1$, the cutoffs and fixed
support bounds, uniformly in $p,I$, upper cutoffs and higher graph norms.

## Geometry and support

Let $j\ge0$, $r=2^{-j}$, $s_j=S_jq$, $q_j=P_jq$. At
$P=(t,x)$ freeze $v=s_j(P)$ and $\mathsf M=\mathcal Z^{(j)}(P)$.
The lifted partial frame is $V_j^*=H_{s_j}\mathcal Z^{(j)}$,
the limit $V_\infty^*=H_q\mathcal Z$. Use
$\mathfrak e_j^a(P)W=m^{ab}\bar m(V^*_{b,j}(P),W)$.
For $R=(t',y)$, $h=R-P=(\tau,z)$, $\Delta X=X(R)-X(P)$ set
$\epsilon_F=F(R)-F(P)-v(h)$ and $\theta=\mathfrak e_j(P)\Delta X/r$.
Then
$$
 \begin{aligned}
 \Delta X&=H_v(h+U_v\epsilon_F)+a_v\nu_v\epsilon_F,\\
 r\mathsf M\theta&=h+U_v\epsilon_F,\qquad
 \det\mathsf M=d_v^{-1},\qquad
 D_R\theta=r^{-1}\mathsf M^{-1}(I_4+U_v\otimes(q(R)-v)).
 \end{aligned} \tag{C1}
$$
Indeed $\mathsf M^T\mathbf g_v\mathsf M=m$ and $\mathsf M=I_4+O(e)$,
so $\mathfrak e_j H_v=\mathsf M^{-1}$ and the determinant is positive.

For $\varepsilon=+1$ on the first closed half $I'$ and $-1$ on the
second use profiles supported in $|\theta|\le H$, $\varepsilon\theta^0\ge c>0$.
Take $r\le c_*|I|$, $2Hc_*<1/2$ and $e$ sufficiently small for $H,c$.
The map $h\mapsto r\theta$ fixes zero and differs from identity in
Lipschitz seminorm by $Ce$. Thus the support lies in
$|h|\le2Hr$, $\varepsilon\tau\ge cr/2$, strictly inside $I$ in $t'$.
It covers the full profile in the following sense. For each such
$\theta$ solve $h=r\mathsf M\theta-U_v\epsilon_F(h)$ by contraction
in a ball of radius $C e H r$ about $r\theta$, contained in the
time domain by the same margins. These arguments apply to both
choices at the midpoint.

There is an extra cancellation in the mass. Put $w=q(R)-v$.
As $H_{v+w}=H_v(I_4+U_v\otimes w)+a_v\nu_v\otimes w$, the determinant
of the Gram matrix gives
$$
 \frac{d_{v+w}^2}{d_v^2}=(1+w(U_v))^2+a_v^2\mathbf g_v^{-1}(w,w).
$$
Indeed the first summand comes from the tangent factor and the
rank-one normal correction uses
$w(I_4+U_v\otimes w)^{-1}=w/(1+w(U_v))$. The last contraction is
signed. In the coordinates (C1),
$$
 r^{-4}\varrho(R)dR
 =\frac{d_{v+w}}{d_v(1+w(U_v))}\,d\theta
 =(1+O(|w|^2))\,d\theta . \tag{C2}
$$
Thus for $k_K=r^{-4}K(\theta)$, $B_K w_1(P)=\int k_K w_1(R)dV_{\mathbf g}(R)$,
$m_K=B_K1$, we have $|m_K-\int K|\lesssim e^2\|K\|_1$.
In particular $m_\kappa\ge1/2$ for a nonnegative unit mass profile
$\kappa$ with the same support bounds.

## Simultaneous derivative

Take $C_0$ large enough for all fixed boxes below in $|\tau|+|z|$.
For $f$ on $I$ set
$$
 \mathcal A_r f(t)=r^{-1}\int_{I\cap\{|l-t|\le C_0r\}} f(l)\,dl,\quad
 \overline B_j=\mathcal A_r B,\quad \mathfrak b_j=\mathcal A_r(B^2),
 \quad D_j(t,t')=B(t)+B(t')+\overline B_j(t).
$$
In a box $|\tau|+|z|\le C_0r$ use the path $\Gamma$ in time
at $x$, then in space at $t'$. By (R10),
$|\partial(s_j,V_j^*,\mathcal Z^{(j)})|\lesssim r^{-1/2}B$.
On $\Gamma$ the change of each is at most
$C\sqrt r(\overline B_j+B(t'))$. Integrating $q-v$ along the path
using $|q-s_j|\lesssim\sqrt r B$ gives
$$
 \begin{aligned}
 |\epsilon_F|&\lesssim r^{3/2}(\overline B_j(t)+B(t')),\\
 |\partial_P\epsilon_F|&\lesssim\sqrt r B(t),\\
 |q(R)-v|+|\mathcal Z(R)-\mathsf M|&\lesssim\sqrt r D_j(t,t').
 \end{aligned} \tag{C3}
$$
The derivative at fixed $R$ is $v-q(P)-(\partial s_j(P))h$
with the last contraction in the slope slot.

For $J_b=\mathcal Z_b^P+\mathcal Z_b^R$ the exact numerator is
$$
 J_b(r\theta)=(\mathcal Z_b\mathfrak e_j)(P)\Delta X+
 \mathfrak e_j(P)\big(V^*_{\infty,b}(R)-V^*_{\infty,b}(P)\big). \tag{C4}
$$
In the first term the tangent projection of $\partial V_j^*$ costs
$CB(t)^2$ by (R10), paired with a vector of size $Cr$.
The normal projection costs $Cr^{-1/2}B(t)$ paired with
$a_v\epsilon_F$. For the partial columns in the second term, at
$A\in\Gamma$ with time $t_A$,
$$
 |\mathfrak e_j(P)\partial V_j^*(A)|
 \lesssim B(t_A)^2+|s_j(A)-v|r^{-1/2}B(t_A).
$$
This uses $\mathfrak e_j(P)\nu_v=0$ and smooth normal dependence.
The integral of $B^2$ along $\Gamma$ is bounded by
$Cr(\mathfrak b_j(t)+B(t')^2)$. The second summand integrates to
at most $Cr(\overline B_j+B(t'))^2$.

For **each** $A=P,R$ write $V_l^*=V_l C_l$, $V_l=H_{s_l}Y_l$,
$C_l=(m^{-1}G_l)^{-1/2}$, $G_l=V_l^T\bar m V_l$. Projection gives
$$
 V_l^*-V_{l-1}^*
 =a_{s_l}\nu_{s_l}\otimes(q_lY_{l-1}C_l)+V_{l-1}(C_l-C_{l-1}).
$$
The Gram increment is $-a_{s_l}^2(q_lY_{l-1})^T(q_lY_{l-1})$,
so the last term costs $C|q_l|^2$. Use
$|s_l(A)-v|\lesssim\sqrt r D_j(t,t')$ for $l>j$ by (C3) and
$\sum_{l>j}\|q_l(t_A)\|_\infty\lesssim\sqrt r B(t_A)$. The projected
tail is bounded by
$$
 C\sum_{l>j}|q_l(A)|\big(|s_l(A)-v|+|q_l(A)|\big)
 \lesssim r D_j(t,t')^2 .
$$
Since $\overline B_j^2\lesssim\mathfrak b_j$, (C4) and the chain
rule prove [(A3)](A3.md) for every column,
$$
 \boxed{\displaystyle
 |J_b k_K|\lesssim\|\nabla K\|_\infty r^{-4}
 {\bf1}_{|\tau|+|z|\le C_0r}
 (B(t)^2+B(t')^2+\mathfrak b_j(t)).} \tag{C5}
$$
This retains the normal gain even for $U_0=m^{-1}\ell\ne0$.
An estimate on $\partial\mathcal Z$ in place of the lifted
differences in (C4) would require control of the linear connection
term $U_q\otimes\partial q$.

## Fixed profiles

Write $A_j^0=B_\kappa/m_\kappa$, $a=m_K/m_\kappa$ and
$\mathcal T=\mathcal T_j[K]=B_K-a B_\kappa$. For $V=\mathcal Z_c$ put
$$
 D_c k=(V_P+V_R)k+(\operatorname{div}_{\mathbf g}V)(R)k,\qquad
 H_K w=\int (D_c k_K)w\,dV_{\mathbf g}(R).
$$
Integration by parts in $R$ gives $[V,B_K]=H_K$ with the plus sign,
since the volume divergence is $\varrho^{-1}\partial_\alpha(\varrho V^\alpha)$.
There is no boundary flux by (C1). This is local for $C^1$ inputs,
including one-sided derivatives at the outer times. In particular
$Va=(H_K1-a H_\kappa1)/m_\kappa$, so
$$
 [V,\mathcal T]w=\int (D_c k_K-a D_c k_\kappa)
                (w(R)-A_j^0 w(P))\,dV_{\mathbf g}(R). \tag{C6}
$$
The full connection in (R10) gives $|\operatorname{div}_{\mathbf g}V|\lesssim B^2$.
Integrating (C5) gives $|Va|\lesssim\|K\|_{C^1}(B(t)^2+\mathfrak b_j(t))$.
Thus the expanded kernel $D_c k_K-aD_c k_\kappa-(Va)k_\kappa$
has the bound (C5) with $\|K\|_{C^1}$. It annihilates constants,
as does $\mathcal T$, whose kernel has the same bound without the
$B$ weights. Here and below $\kappa$ is fixed.

Use $s=3/4$, $\mathsf f=(\Theta(\mathcal Z_a,\mathcal Z_b))_{ab}$
and the exact sequences of [A2-01 (6), (9)](A2-01.md),
$$
 \begin{aligned}
 d_l^*&=2^{sl}\sup_I\|P_l\mathsf f\|_2,\qquad
 a_l^*=\sum_{|k-l|\le6}d_k^*+e^2 2^{-l/4},\qquad
 \Omega_j=\sum_{l\ge0}2^{-|l-j|/4}a_l^*,\\
 r^s b_j^*&=\sup_{|\tau|+|z|\le C_0r}\int_{I\cap(I-\tau)}
           \|\delta_h\mathcal S(t)\|_2\,dt,\qquad
 \mathcal S=\mathcal P_{\mathcal Z}\mathsf f .
 \end{aligned}
$$
Here $\delta_h w(P)=w(P+h)-w(P)$ and
$\mathcal P_{\mathcal Z}w=(m^{ca}\mathcal Z_c w_a,
\mathcal Z_c w_a-\mathcal Z_a w_c)$ acts by columns.
For a fixed $h$ let $I_h=I'\cap(I-\tau)$ and
$d\mu_r=r^{-4}{\bf1}_{|\tau|+|z|\le C_0r}\,dh$.
After taking absolute kernel bounds, the cost of (C6) in
$L^1_{I'}L^2_x$, divided by $C\|K\|_{C^1}$ for $K\ne0$, is at most
$$
 \int d\mu_r\int_{I_h}
 (B(t)^2+B(t+\tau)^2+\mathfrak b_j(t))\|\delta_h w(t)\|_2\,dt . \tag{C7}
$$
In particular $\|\mathfrak b_j\|_{L^1_I}\lesssim X_I$.
For $w=\mathsf f$ we have $\|\delta_h w(t)\|_2\lesssim r^s\Omega_j$,
hence the cost in (C7) is $O(r^s X_I\Omega_j)$. For $\mathcal T\mathcal S$
use the unweighted integral of $\|\delta_h\mathcal S(t)\|_2$,
bounded by $Cr^s b_j^*$. The supremum over displacements stays
outside the time integral. We use $\|b^*\|_{\ell^2}\lesssim eX_I$
and $\Omega_j\lesssim e$ individually. The available sum for
$\Omega$ is $C(D_f+e^2)$, $D_f=\|d^*\|_{\ell^2}$.

With dual coframe $\zeta^a$ set $g^G_a=G(\mathcal Z_a)$ and write
$\mathcal L_{\mathcal Z}G$ for $(\mathbf D^\alpha G_\alpha,dG)$
in this frame. If $\omega_{ca}^d=\zeta^d(\mathbf D_{\mathcal Z_c}\mathcal Z_a)$,
then
$$
 \mathcal P_{\mathcal Z}g^G=\mathcal L_{\mathcal Z}G+\mathscr A g^G,\qquad
 \mathscr A w=(m^{ca}\omega_{ca}^d w_d,(\omega_{ca}^d-\omega_{ac}^d)w_d).
$$
This includes the mixed curl. Apply the formula to
$G_K=(\mathcal T g^G_a)\zeta^a$ or $G_{K,b}=(\mathcal T f_{ab})\zeta^a$.
The resulting lists are $\mathcal T\mathcal P_{\mathcal Z}w+
[\mathcal P_{\mathcal Z},\mathcal T]w-\mathscr A\mathcal T w$
for the corresponding column. For general $G$ bound both translated
values of $g^G$ in $L^2_x$ by $C E_0$, $E_0=\sup_I\|G\|_2$.
For $\mathcal T\mathcal P_{\mathcal Z}g^G$ use the two translated
values of the combined list in $L^1 L^2$, with
$|\mathscr A|\lesssim B^2$. Only local differentiability was used
before combining the derivatives. For every locally $C^1$ one-form
with $\mathcal E_I(G)=E_0+\|\mathcal LG\|_{L^1_I L^2}<\infty$
we obtain, together with the array estimates,
$$
 \begin{aligned}
 \sup_{I'}\|G_K\|_2&\lesssim\|K\|_{C^1} E_0,\\
 \|\mathcal L G_K\|_{L^1_{I'}L^2}
    &\lesssim\|K\|_{C^1}(\|\mathcal L G\|_{L^1_I L^2}+X_I E_0),\\
 \sup_{I'}\|G_{K,b}\|_2&\lesssim\|K\|_{C^1} r^s\Omega_j,\\
 \|\mathcal L G_{K,b}\|_{L^1_{I'}L^2}
    &\lesssim\|K\|_{C^1} r^s(b_j^*+X_I\Omega_j).
 \end{aligned} \tag{C8}
$$
This proves (F9). Substituting a variable profile before differentiating
would add $\mathcal T_j[d_{\mathsf M}K_{\mathsf M}(V\mathsf M)]w$,
with a possible $r^{-1/2}B$ cost.

## Thin time supports

For [L1-01 (13)](L1-01.md) take $0<\eta<1/16$ and
$K_\eta^\varepsilon(\theta)=\eta^{-1}k(\varepsilon\theta^0/\eta)
\psi(\theta_{\rm sp})$ with smooth unit mass nonnegative $k$ supported
in $(1,2)$ and smooth compact mean-zero $\psi$. Use a nonnegative
unit mass spatial bump in place of $\psi$ for $\kappa$.
Here $8\eta r\le |I|$ suffices in place of $r\le c_*|I|$.
For $Ce\ll\eta$ the preceding contraction has
$\eta r/2\le\varepsilon\tau\le3\eta r$, leaving at least $\eta r$
at the far boundary. Formula (C2) is uniform in $\eta$ for these masses.

Both profiles cost $C/\eta$ in supremum and $C/\eta^2$ for one
derivative. In (C7) replace $d\mu_r$ by its restriction to
$|\tau|\le3\eta r$ divided by $\eta$. The derivative of the ratio
now costs at most
$$
 C\eta^{-1}\big(B(t)^2+\mathfrak b_j(t)
       +(\eta r)^{-1}\int_{I\cap\{|l-t|\le3\eta r\}} B(l)^2\,dl\big).
$$
The extra average also has $L^1$ norm at most $C X_I$. Thus the
size estimates of (C8) have constant $C$ and the differentiated
estimates have constant $C/\eta$ for these profiles, including both
midpoint traces.

In fact the comparison in (13) follows here. By (C1), (C2) and
$|\varrho-1|\lesssim e$, the normalized difference operator $\mathcal T$
minus the flat spacetime convolution with $K_\eta^\varepsilon$
has zero mass and kernel against $dR$ bounded by $Ce/\eta$ times
the density of the restricted normalized box just used. After
subtracting $\mathsf f(P)$ its weighted $L^2_x$ cost is
$C(e/\eta)\Omega_j$. The flat time displacement has
$|\tau|\le2\eta r$. The derivative bound before [A2-01 (6)](A2-01.md)
and the two endpoint values give
$$
 2^{sj}\|\delta_{\tau,0}\mathsf f(t)\|_2
 \lesssim \sum_{l\ge0}2^{s(j-l)}\min(1,\eta 2^{l-j})a_l^* .
$$
The kernel has sum $O(\eta^s)$ by splitting at $2^{l-j}=\eta^{-1}$.
The flat profile has uniformly bounded $L^1$ norm. Consequently
on each closed half,
$$
 \left\|\left(2^{sj}\sup_{I'}
 \|\mathcal T_j[K_\eta^\varepsilon]\mathsf f-P_r^\psi\mathsf f\|_2
 \right)_{j\ge1,\ 8\eta r\le |I|}\right\|_{\ell^2}
 \lesssim(\eta^s+e/\eta)(D_f+e^2). \tag{C9}
$$
Here $P_r^\psi$ uses spatial translation by $rz$ against $\psi(z)\,dz$.
The estimate leaves $D_f$ on the right.
