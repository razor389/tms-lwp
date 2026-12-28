# L16-01 · One finite trace and the two graph energies

25 December 2026 · [Card](L16.md) · [Conventions](../notes/notation.md)
· [Frame](../tex/frame.tex) · [Sources](../tex/source.tex)

**Result.** (L16.1)–(L16.3) hold from every slice. Moving cutoffs
give the first global bound. A shrinking Fourier support test on
exact solutions rules out replacing the slope trace by its derivative.

## Graph and frame

Use the smooth exact graph of [frame (1.1)–(1.6)](../tex/frame.tex),
$\partial_{X^\alpha}(Q(P)^{-1/2}m^{\alpha\beta}P_\beta)=0$,
$P=d_X\phi$, $Q(P)=1+m^{-1}(P,P)>0$, $m=\operatorname{diag}(-1,1,1,1)$,
$\phi=c_0+p\cdot X+F(C_pX)$, $|p|\le A_1$, $Q_p\ge q_1>0$,
in its slice-preserving chart $y=C_pX=(t,x)$. Write $q=dF$,
$\ell=C_p^{-T}p$, $\ell^\sharp=m^{-1}\ell$,
$\mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v$,
$H_v=\mathbf g_v^{-1}$, $U_v=H_v(\ell+v)$,
$a_v=Q(p+C_p^Tv)^{-1/2}$, $\varrho_v=Q_p^{-1/2}/a_v$.
Omit the subscript at $v=q$. With $g$ induced on $\Sigma_t$,
$$
 T=-nH\,dt,\quad n=(-H^{00})^{-1/2},\quad
 \partial_t=nT+\beta_{\rm sh},\qquad
 dV_{\mathbf g}=n\,dt\,d\mu_g=\varrho\,dt\,dx .
$$
Assume $q\in C(J,H^\infty(\mathbb R^3))$, $0<|J|\le1$, $J$ closed,
$2/3\le\gamma\le3/4$ and $E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$.
Constants and the small threshold use only $A_1,q_1$ and the cutoff.
All estimates are uniform for smooth exact approximants under those
hypotheses, with the displayed dependence on $\mathcal I$.
Use positive component norms in $dx,dt$ and $\delta_p=E(|p|+E)$.

Use $\mu_j=2^j$, $\mathsf S_j=\chi(-\mathrm i\partial_x/\mu_j)$,
$P_j=\mathsf S_j-\mathsf S_{j-1}$, $j\ge0$, $\mathsf S_{-1}=0$,
with the real even smooth cutoff of frame §2, including the ball.
Write $s_j=\mathsf S_jq$, $q_j=P_jq$, $d_j=\|q_j\|_\infty$,
$B^2=\sum_j\mu_jd_j^2$, $\mathcal I(I)=\int_I B^2dt$. All products
are pointwise. The solved rows $\partial_t q=A^i(q)\partial_iq$
apply to the exact slope, with $\partial_t q_i^{\rm sp}=\partial_i q_{\rm t}$
and $\partial_t q_{\rm t}=-(2H^{0i}\partial_iq_{\rm t}
+H^{ih}\partial_iq_h^{\rm sp})/H^{00}$. Thus
$\partial_t s_j=\mathsf S_j(A^i(q)\partial_iq)$.

Here is the high-input check behind frame Lemma 1. Finite overlap
and three-dimensional Bernstein give
$\sum_k(d_k+\|\partial_x q_k\|_3)\lesssim E$ by pairing
$\mu_k^{1/2-\gamma}$ against $\mu_k^{1+\gamma}\|q_k\|_2$ in $\ell^2$.
For $A^i=A^i(q)$ the commutator on input $k$ is
$$
 [\mathsf S_j,A^i]\partial_i q_k
 =\partial_i\mathsf S_j(A^i q_k)-A^i\partial_i\mathsf S_j q_k
             -\mathsf S_j((\partial_i A^i)q_k).
$$
For $k>j$ the right side costs $C\mu_j(1+E)d_k$ in supremum by
the differentiated $L^1$ and undifferentiated $L^{3/2}$ kernel norms.
For $k\le j$ the left side costs $C\mu_k d_k$ directly. Adding
$A^i\partial_i\mathsf S_j q_k$ preserves these bounds. Thus
$\|\partial_{t,x}s_j\|_\infty\lesssim\Lambda_j
=\sum_k\min(\mu_j,\mu_k)d_k$. The frame recurrence and normalization
in frame §2 cost $C d_j\Lambda_j$ per connection increment, for each
derivative and column. Indeed in $\partial_\alpha Y_j+
(U_{s_j}\otimes\partial_\alpha s_j)Y_j$ the differentiated projection
$-U_{s_j}\otimes\partial_\alpha q_j$ cancels the new connection
derivative of $q_j$. The two remaining terms of the recurrence
each contain $q_j$. By frame Lemma 1 and diagonal Cauchy–Schwarz,
$$
 \|\mathbf D e\|_\infty\lesssim\sum_j d_j\Lambda_j
 =\sum_{j,k}2^{-|j-k|/2}(\mu_j^{1/2}d_j)(\mu_k^{1/2}d_k)
 \lesssim B^2 .                                                   \tag{E1}
$$
This covers the full derivative including time. Only its symmetric
part for $e_0$ enters the multiplier, while the curl below uses the
full estimate. Smoothness gives $\mathcal I(J)<\infty$.

For the sharper comparison sum
$Y_j-Y_{j-1}=-(U_{s_j}\otimes q_j)Y_{j-1}$ from $Y_{-1}=I_4$.
Since $U_{s_j}=\ell^\sharp+O(E)$ and $\|Y_j-I_4\|_\infty\lesssim E$
by the product bound, the sum is $-\ell^\sharp\otimes q+O(E^2)$.
Write $Y=\lim_jY_j$ here.
In $Y^T\mathbf g Y$ the linear terms cancel. The normalizing
matrix $(m^{-1}Y^T\mathbf g Y)^{-1/2}$ is therefore $I_4+O(E^2)$.
Hence, uniformly in the chart,
$$
 e=I_4-\ell^\sharp\otimes q+O(E^2),\qquad
 \varrho=1+\ell^\sharp\cdot q+O(E^2),\qquad
 |e-I_4|+|\mathbf g-m|+|T-\partial_t|+|n-1|+|\beta_{\rm sh}|
 \lesssim\delta_p .                                               \tag{E2}
$$
The density follows by expanding $\sqrt{-\det\mathbf g}$.

## Signed current and the first global bound

Let $G$ be locally $C^1$ up to the time faces, with only $G(s)\in L^2$
at some $s\in J$ and $\mathcal L G=(f,K)=(\mathbf D^\alpha G_\alpha,dG)
\in L^1_JL^2_x$. Add real currents for all entries of a finite array,
splitting complex forms into real and imaginary parts. For one real
entry now set $Y=e_0$, $z_a=G(e_a)$, $S=G\otimes G-\mathbf g H(G,G)/2$,
$\mathfrak j^\alpha=-S^\alpha{}_\beta Y^\beta$.
Metric compatibility and zero torsion give
$$
 \begin{aligned}
 \mathbf D^\alpha S_{\alpha\beta}
  &=f G_\beta+G^\alpha(\mathbf D_\alpha G_\beta-\mathbf D_\beta G_\alpha),\\
 \mathcal D:=\mathbf D_\alpha\mathfrak j^\alpha
  &=-z_0 f-G^\alpha Y^\beta K_{\alpha\beta}
    -\tfrac12S^{\alpha\beta}(\mathbf D_\alpha Y_\beta+\mathbf D_\beta Y_\alpha),\\
 2\mathfrak j&=|z|^2 e_0-2z_0\sum_i z_i e_i .
 \end{aligned}                                                   \tag{E3}
$$
Use summed densities $d=2\varrho\mathfrak j^0$,
$F_{\rm sp}=2\varrho(\mathfrak j^i)_i$, $h=2\varrho\mathcal D$.
Then $\partial_t d+\partial_i F_{\rm sp}^i=h$, and
$d\,dx=-2\mathbf g(T,\mathfrak j)d\mu_g=2S(T,Y)d\mu_g$.
Since $2|z_0||z_{\rm sp}|\le|z|^2$, (E1)–(E3) give
$$
 d=(1+O(\delta_p))|z|^2\simeq|G|^2,\qquad
 |F_{\rm sp}|\le(1+C\delta_p)d\le2d,\qquad
 |h|\lesssim B^2 d+\sqrt d\,|\mathcal L G| .                      \tag{E4}
$$
Array constants are independent of length by Cauchy–Schwarz.
For one real entry the linear terms are
$$
 d-|z|^2=(\ell_{\rm sp}\cdot q_{\rm sp})|z|^2+
             2\ell^0 z_0(q_{\rm sp}\cdot z_{\rm sp})+O(E^2)|z|^2 ,
 \qquad \ell^0=(\ell^\sharp)^0 .                                  \tag{E5}
$$
They can persist in the integral. Take $F(0)=\eta\psi$ with real
bandlimited Schwartz $\psi$, $q_{\rm t}(0)=0$. For spatial tilt
choose $\ell_{\rm sp}\cdot\partial_x\psi>0$ on a small ball and
take $z_0$ a nonzero bump there, $z_{\rm sp}=0$. For pure time tilt
take $\partial_1\psi>0$ there and $z_1=z_0$, $z_2=z_3=0$. For either
direction $v$ use $\psi=(v\cdot x)\psi_*$ with $\psi_*(0)=1$ real,
Schwartz and supported in a fixed Fourier ball.
Prescribe $z$ constant in time in the smooth dual frame. Frame §3.1
realizes these slopes with $E=O(\eta)$ for fixed support and small
$\eta>0$. Thus $O(E^2)$ alone fails at nonzero tilt.

For a time-dependent spatially compact weight $\omega$ and $a<b$,
the outward conormals are $dt$ at $b$ and $-dt$ at $a$, giving
$$
 \int(\omega d)(b)\,dx-\int(\omega d)(a)\,dx
 =\int_a^b\!\!\int(\omega h+\partial_t\omega\,d+
                      \partial_x\omega\cdot F_{\rm sp})\,dx\,dt .  \tag{E6}
$$
The outward unit normals are $T$ and $-T$, respectively.
A fixed cutoff error $C R^{-1}\int_J\|G\|_2^2dt$ presupposes finiteness.
Instead traverse $t=s+\sigma r\in J$, $\sigma=\pm1$, $r\ge0$.
Take $\omega=\theta(|x|-R+2r)$, $R>3$, with smooth decreasing
$0\le\theta\le1$ equal to one up to zero and zero from one onward.
For $M_R(r)=\int\omega d\,dx$ equation (E6) gives
$$
 M_R'=\int\left[\sigma\omega h+
 \theta'\left(2d+\sigma \frac{x}{|x|}\cdot F_{\rm sp}\right)\right]dx
 \le C B^2 M_R+C\sqrt{M_R}\|\mathcal LG(t)\|_2 .                   \tag{E7}
$$
The derivative of the cutoff vanishes near $x=0$. Apply the integrating
factor $\exp(-C\int_0^r B(s+\sigma v)^2dv)$ to $\sqrt{M_R+\zeta^2}$,
$\zeta>0$, then send $\zeta\downarrow0$ and $R\uparrow\infty$ by
monotone exhaustion in $R$. For $I$ between $s,t$ this gives
$$
 \sqrt{\mathcal M_G(t)}\le e^{C\mathcal I(I)}
   \left(\sqrt{\mathcal M_G(s)}+C\|\mathcal LG\|_{L^1_I L^2_x}\right),
 \qquad \mathcal M_G(t)=\int d(t)\,dx .                           \tag{E8}
$$
This proves the bound in (L16.1) on both sides of $s$.

## Actual traces and coefficient one

Now $h\in L^1_{t,x}$ by (E4), (E8). With $\omega=\theta(|x|/R-1)$
in (E6) the fixed cutoff error tends to zero and dominated convergence
on both faces gives $\mathcal M_G(b)-\mathcal M_G(a)=\int_a^b\int h$.
Thus the actual mass is absolutely continuous. Local continuity
tested on compact sets and (E8) by density give weak $L^2$ continuity.
If $t_l\to t$ then $\int_{|x|\le R}d(t_l)\to\int_{|x|\le R}d(t)$.
Subtracting from convergent total masses and using (E4) makes
$\limsup_l\int_{|x|>R}|G(t_l)|^2$ arbitrarily small as $R$ grows.
This proves continuity of the coordinate norm, hence strong
continuity, also at either face.

By (E4) and the mass identity,
$$
 \begin{aligned}
 |\sqrt{\mathcal M_G}-\|z\|_2|&\lesssim\delta_p\|G\|_2 ,\\
 |\partial_t\sqrt{\mathcal M_G+\zeta^2}|&\lesssim
    B^2\|G\|_2+\|\mathcal LG\|_2=:D(t)\quad\text{a.e.}
 \end{aligned}                                                   \tag{E9}
$$
The second line divides by $2\sqrt{\mathcal M_G+\zeta^2}$.
Integrate before sending $\zeta\downarrow0$. For either order of
the two endpoints the absolute change of $\sqrt{\mathcal M_G}$ is
at most $C\int_I D$. In particular
$$
 \|z(t)\|_2\le\|z(s)\|_2+C\delta_p(\|G(t)\|_2+\|G(s)\|_2)
                         +C\int_I D .
$$
This retains coefficient one on the starting norm, with both
face errors explicit. It tests the mass comparison after L2-04 (6)
without any assertion on projected forcing.

## Codazzi and the undifferentiated slope

For $G^{(b)}=\Theta(\cdot,e_b)$, $0\le b\le3$, symmetry of
$\mathbf D\Theta$ and $\operatorname{tr}_{\mathbf g}\Theta=0$
from source §1.2 give
$$
 f^{(b)}=H^{\alpha\beta}\Theta(\partial_\beta,\mathbf D_\alpha e_b),
 \qquad K^{(b)}_{\alpha\beta}=
 \Theta(\partial_\beta,\mathbf D_\alpha e_b)
 -\Theta(\partial_\alpha,\mathbf D_\beta e_b).                     \tag{E10}
$$
Indeed, for $w_{ab}=\Theta(e_a,e_b)$ the scalar trace and curl of
source (1.6) include both slots. To get $f^{(b)}$ from $m^{ca}e_c w_{ab}$
subtract $m^{ca}\Theta(\mathbf D_{e_c}e_a,e_b)$. To get
$K^{(b)}(e_c,e_a)$ from $e_cw_{ab}-e_aw_{cb}$ subtract
$\Theta([e_c,e_a],e_b)$. These remove exactly the first slot.
No derivative of a truncated algebraic form is used.

Since $\Theta=a_q\partial q$, the solved rows give
$|\Theta|\simeq|\partial_xq|$. Smoothness supplies finite traces
and (E1), (E10) give $|\mathcal LG|\lesssim B^2|\Theta|$ for the
array. Summing its four masses gives $M\simeq\|w\|_2^2$ and
$|M'|\lesssim B^2 M$. A single integrating factor yields
$$
 \sup_J\|w\|_2\lesssim e^{C\mathcal I(J)}\|\partial_x q(s)\|_2 .     \tag{E11}
$$

Also $\mathcal Lq=0$ since $dq=0$ and the divergence equals
$(1-q(U_q))H^{\alpha\beta}\partial_\alpha q_\beta$ by frame (1.5).
For the sharper estimate set $R(v)=\varrho_v-1-m^{-1}(\ell,v)$.
The determinant gives
$d\varrho_v[h]=\varrho_v h(U_v)$. Differentiate
$\mathbf g_v U_v=\ell+v$ and use $1-(\ell+v)(U_v)=a_v^2$ to get
$dU_v[h]=a_v^2H_v h-h(U_v)U_v$. Thus $R(0)=dR(0)=0$ and
$d^2R(v)=\varrho_v a_v^2H_v$. The exact trace equation gives
$\partial_\alpha R_{v_\alpha}(q)=0$. With $q_{\rm t}=q(\partial_t)$,
$$
 \begin{aligned}
 \mathfrak h^\alpha&=\delta^\alpha_0 R(q)-q_{\rm t}R_{v_\alpha}(q),\\
 \partial_\alpha\mathfrak h^\alpha
 &=R_{v_\alpha}(q)(\partial_t q_\alpha-\partial_\alpha q_{\rm t})=0,\\
 \mathfrak h^0&=\frac{|q|^2}{2Q_p}+O(|q|^3),\qquad
 \mathfrak h^i=O(|q|^2) .
 \end{aligned}                                                   \tag{E12}
$$
The quadratic term uses $d^2R(0)=Q_p^{-1}m^{-1}$ and the minus
sign on $q_{\rm t}R_{v_0}$. To check (C8)–(C9) independently put
$A=1+m^{-1}(\ell,q)$, $c=Q_p^{-1}$. From
$C_p^Tm C_p=m+p\otimes p$ one gets $m^{-1}(\ell,\ell)=1-c$ by
inverting the rank-one update. Taking the two-column determinant
of $\mathbf g=m+\ell\otimes q+q\otimes(\ell+q)$ relative to $m$
gives $\varrho^2=A^2+c\,m^{-1}(q,q)$. Thus
$R=c\,m^{-1}(q,q)/(\varrho+A)$ and
$dR=(c\,m^{-1}q-R\ell^\sharp)/\varrho$, yielding
$$
 \mathfrak h^0=
 \frac{c\left((\varrho+\ell^0q_{\rm t})|q_{\rm sp}|^2+
           (1+\ell_{\rm sp}\cdot q_{\rm sp})q_{\rm t}^2\right)}
 {\varrho(\varrho+A)} .
$$
This is a density in $dt\,dx$.
Uniform coercivity follows by smallness. The fixed spatial cutoff
error is $O(R_*^{-1}|J|E^2)$ at radius $R_*$, so $\int\mathfrak h^0dx$
is conserved. Hence $\sup_J\|P_0q\|_2\lesssim\sup_J\|q\|_2
\lesssim\|q(s)\|_2$ independently of $\mathcal I$.

**Failed line.** Even $\|P_0q(0)\|_2\lesssim\sup_J\|\partial q\|_2$
fails. Set $F(0)=0$, $q_{\rm t}(0)=\eta r^{3/2}\psi(rx)$ with
$0<r<1$, real Schwartz $\psi$ supported in Fourier space in the unit
ball, $\|\psi\|_2=1$. Then $P_0q(0)=q(0)$ has norm $\eta$, while
$\|\partial_xq(0)\|_2=O(\eta r)$. Frame §3.1 with support radius
one gives exact solutions on a common short interval with every fixed
spatial Sobolev norm of $q$ bounded by $C_l\eta$. Indeed its degree
$k$ bound gains at most $(1+k)^l$ at order $l$ against geometric
decay. Thus $\mathcal I(J)\lesssim\eta^2$ by Bernstein at order
three. Apply (E11) to obtain $\sup_J\|\partial q\|_2\lesssim\eta r$.

## Boundary and local versions

The first separate issue for propagation is
$\|(\mu_j^\gamma\sup_J\|P_jw\|_2)_j\|_{\ell^2}$. Direct projection
of the scalar equations adds $[e_c,P_j]w$, whose kernel on spatial
input $y'$ is $P_j(x-y')(e_c^\alpha(t,x)-e_c^\alpha(t,y'))
\partial_\alpha w(t,y')$, with $P_j(x-y')$ denoting the kernel.
The derivative includes time. (E1) gives no such summed estimate
by itself. No propagation, reconstruction or rough limit is inferred.

| Local file | Locator and use | SHA-256 prefix |
|---|---|---|
| [Card](L16.md) | (L16.1)–(L16.3) | 13AADEB1C4D1 |
| [Conventions](../notes/notation.md) | Chart and spatial blocks | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | §1, Lemma 1 and its recurrence and normalization, §3.1 for exact tests | B24472725A08 |
| [Source](../tex/source.tex) | §1.2, (1.6)–(1.7) | 002E316EA05A |
| [Current](L1-01-current.md) | (C1)–(C10) checked above | 5E965E162F25 |
| [Energy](L1-04-result.md) | (1), (3) checked above, (2) separate | C6F2E0B6C6CA |
| [Comparison](L2-04-result.md) | Mass after (6) | D13B131FD99B |
| [Trace](L6-04-result.md) | (10), prior uniform bound in its statement | 314073B00788 |

Independent derivation with self-checks. Fresh review is separate.
