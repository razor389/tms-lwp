# L24-01 · Recovery at a minimizing time and the Codazzi columns

25 December 2026 · [Card](L24.md) · [Notation](../notes/notation.md)

**Verdict.** (L24.1) holds, including both closed halves, with the
projected source as written. The simultaneous square sum (9) holds.
The minimum cannot in general be replaced by the maximum in that
sum. The geometric coefficient in (L24.1) has sharp order at fixed
scale, both at nonzero tilt and horizontally. Given (L24.2) for
arbitrary forms on restrictions, the same estimates hold for (L24.3)
at every stated exponent. A constant array in the moving frame
removes the low part directly inside (L24.1). Its coordinate return
is estimated in (14).

Use the graph, $I,J,K$, plane bounds $A_1,q_1$, margin $Q\ge Q_p/2$,
$2/3\le\gamma\le3/4$ and small $E$ of the card. Keep $y=C_pX=(t,x)$,
$q=dF$, $\ell=C_p^{-T}p$, $L_p=|p|+E$, $a_v=Q(p+C_p^Tv)^{-1/2}$,
$\varrho_v=a_0/a_v$, $\mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v$,
$H_v=\mathbf g_v^{-1}$ and $U_v=H_v(\ell+v)$. Use $\mathbf g=\mathbf g_q$,
$T=-nH_qdt$, $\partial_t=nT+\beta_{\rm sh}$ and
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$. All absolute norms
are positive component norms in $dx,dt$ unless $d\sigma$ is indicated.
The frame $e$ is L13's oriented orthonormal frame. It need not have
$e_0=T$. Use $s_l=\mathsf S_lq$, $q_l=P_lq$, $d_l=\|q_l\|_\infty$,
$\mu_l=2^l$, $l\ge0$, including the ball. Set $\lambda=\mu_j\ge2$,
$r=\lambda^{-1}$, $\Pi=\pi(rD_x)$ as on the card.

Up to (15) the only smallness needed is that of $E$. The constants
use the plane bounds, fixed smooth profiles and cutoffs. They are
uniform in frequencies, grid origins, higher norms, signs, faces and
smooth exact approximants. Higher norms justify convergence of the
series and time traces. The estimates on partial products are
uniform in their stopping index. A truncated slope is never assumed
to solve the graph equation.

## Local slope and frame

Let $|K|\ge r$. Fix a closed $r$-cell $C_b$ meeting $K$, and
$W=W_b=(C_b+[-4r,4r])\cap K$, so $r\le|W|\le9r$ even for a single
point of contact. Fix $s_b\in W$, later minimizing $\Lambda_j$
there, and write $\omega=r\Lambda_j(s_b)$. At a fixed output $x$ put
$$
 v=s_j(s_b,x),\qquad A=e^{(j)}(s_b,x),\qquad
 w_{x,R}(y)=R^{-3}(1+|x-y|/R)^{-12},\qquad
 [u]_{x,R}=\|w_{x,R}^{1/2}u\|_2 .
$$
Here $y$ denotes the spatial integration variable. Use $[u]_x=[u]_{x,r}
=\mathcal A_r u(x)$. All frozen values stay constant inside integrals.
We prove
$$
 \sup_{s\in W,\ j\le a\le\infty}
 \big([s_a(s)-v]_x+L_p^{-1}[e^{(a)}(s)-A]_x\big)\lesssim\omega ,
 \qquad s_\infty=q,\quad e^{(\infty)}=e.                    \tag{1}
$$
Read the second bound as $[e^{(a)}-A]_x\lesssim L_p\omega$ also
when $L_p=0$.

**Affine current at several radii.** For $0\le i\le j$ replace
$r,v$ temporarily by $R=\mu_i^{-1}$ and $v_i=s_i(s_b,x)$.
Set $z=q-v_i$, $R_{v_i}=\varrho_q-\varrho_{v_i}-d\varrho_{v_i}[z]$,
$Z=d_qR_{v_i}$. The physical equation gives $\partial_\alpha Z^\alpha=0$
since $d\varrho_q=C_p m^{-1}P(q)/(\sqrt{Q_p}\sqrt{Q(P(q))})$.
Differentiation gives $d^2\varrho_q=\varrho_q a_q^2H_q
=Q_p^{-1}m^{-1}+O(L_pE)$ throughout the slope ball. Thus
$$
 \mathfrak h^\alpha=\delta^\alpha_0 R_{v_i}-z_{\rm t} Z^\alpha,\qquad
 \partial_\alpha\mathfrak h^\alpha
   =Z^\alpha(\partial_tz_\alpha-\partial_\alpha z_{\rm t})=0,\qquad
 \mathfrak h^0=(2Q_p)^{-1}|z|^2+O(L_p E)|z|^2,\quad
 |\mathfrak h^{\rm sp}|\lesssim\mathfrak h^0.                  \tag{2}
$$
The upper face of $\mathfrak h/\varrho_q$ has density
$-\mathbf g(T,\mathfrak h/\varrho_q)d\mu_g=\mathfrak h^0\,dy$.
The upper integral minus the lower of $w_{x,R}\mathfrak h^0$
equals the spacetime integral of $\partial_iw_{x,R}\mathfrak h^i$
in coordinate measure. Use a large compact cutoff and boundedness
of $z$ to remove the spatial boundary. The weak derivative of the
weight costs at most $12w_{x,R}/R$. Integration in either direction
therefore costs at most $\exp(9C)$ in energy. At $s_b$ bound the
low part by $C|y-x|\sum_{l\le i}\mu_l d_l$ and the high part by
$\sum_{l>i}d_l$. This proves, uniformly in $x$,
$$
 \sup_W [q-v_i]_{x,R}\lesssim R\Lambda_i(s_b),\qquad
 \sup_W\|\partial_{t,x}s_i\|_\infty\lesssim\Lambda_i(s_b).
                                                               \tag{3}
$$
For the second assertion use $\partial_tq=A^h(q)\partial_hq$
from L13 (1.6). At the chosen $x$ integrate by parts against
the spatial kernel $k_R$ of $\mathsf S_i$, writing
$\partial_h q=\partial_h(q-v_i)$. The two costs multiplying
$[q-v_i]_{x,R}$ are bounded by
$$
 C\|w_{x,R}^{-1/2}\partial k_R(x-\cdot)\|_2+
 \|w_{x,R}^{-1/2} k_R(x-\cdot)\|_6\,\|\partial_x A^h(q)\|_3
 \lesssim R^{-1}(1+E).
$$
The second term retains the derivative of the coefficient.
Indeed $\sum_l(d_l+\|\partial_x q_l\|_3)\lesssim E$ by Bernstein
and summing $\mu_l^{1/2-\gamma}\mu_l^{1+\gamma}\|q_l\|_2$.
The spatial rows use only the first cost. This controls the
actual time row even with high inputs returning to the ball.

**All columns.** Write $Y_l=(I-U_{s_l}\otimes q_l)Y_{l-1}$,
$Y_{-1}=I$, and $D_{\alpha,l}=\partial_\alpha Y_l+
(U_{s_l}\otimes\partial_\alpha s_l)Y_l$. Put $R_l=I-U_{s_l}\otimes q_l$.
For every direction $\alpha$ the L13 projection identity gives
$$
 D_{\alpha,l}-R_lD_{\alpha,l-1}
 =\big[a_{s_{l-1}}^2(H_{s_l}q_l)\otimes\partial_\alpha s_{l-1}
       -a_{s_l}^2(H_{s_l}\partial_\alpha s_l)\otimes q_l\big]Y_{l-1}.
                                                               \tag{4}
$$
All products of consecutive $R_l$ are bounded by $\exp(C L_p\sum d_l)$.
Starting at $D_{\alpha,-1}=0$, (3) gives
$\|D_{\alpha,j}(s)\|_\infty\lesssim\sum_{l\le j}d_l(s)\Lambda_l(s_b)
\lesssim E\Lambda_j(s_b)$ on $W$. In the Gram matrix
$Y_j^T\mathbf g_{s_j}Y_j$ the derivative uses $D_{\alpha,j}$ on the
two sides by metric compatibility. Normalize by the smooth inverse
square root as in L13 (2.10), then subtract the coordinate connection
$(U_{s_j}\otimes\partial_\alpha s_j)e^{(j)}$. This yields
$\|\partial_{t,x}e^{(j)}(s)\|_\infty\lesssim L_p\Lambda_j(s_b)$.
Integration first in space at $s_b$ then in time proves
$[e^{(j)}(s)-A]_x\lesssim L_p\omega$.

For $l\ge j$, $\mathsf S_l$ preserves constants and acts boundedly
in $[\cdot]_x$ by the translation cost $(1+|z'|/r)^6$ for shift $z'$.
Hence $[s_l-v]_x\lesssim\omega$ by (3). To avoid a count of high
levels, in $Y_a-Y_j$ replace $U_{s_l}$ by $U_v$ for $j<l\le a$.
The combined cost in $[\cdot]_x$ is at most
$C\sum_{l>j}d_l[s_l-v]_x\lesssim E\omega$. The remaining sum uses
the row identity
$$
 \sum_{j<l\le a}q_lY_{l-1}
  =(s_a-s_j)Y_j+
       \sum_{j<l<a}(s_a-s_l)(Y_l-Y_{l-1}).
$$
Its local norm is $O(\omega)$ since
$\|Y_l-Y_{l-1}\|_\infty\lesssim L_p d_l$. Multiply by $U_v$,
then normalize, using $|d\mathbf g_{s_l}|\lesssim L_p$ for the
slope differential. This proves (1) through $a=\infty$.
At a single time taking $s_b=s$ in (4) also gives the full
$\|\mathbf D e(s)\|_\infty\lesssim\sum_l d_l\Lambda_l\lesssim B^2$
by L13. A multiplier bound on the symmetric derivative of $e_0$
would miss the skew terms and other columns used below.

## Freezing the average and the equation

Use exactly L18 (3.1)–(3.2), with $\iota=+1$ on the earlier half
and $-1$ on the later half. Both signs are available at the
midpoint. Fix $t\in C_b\cap K^\iota$. For $P=(t,y)$, $R'=P+h$,
$h=(\tau,z')$, write
$$
 \begin{aligned}
 r\vartheta&=e^{(j)}(P)^{-1}\big(h+U_{s_j(P)}
       (F(R')-F(P)-s_j(P)(h))\big),\qquad
 \vartheta_0=A^{-1}h/r,\\
 k_G(P,h)&=\varrho_q(R')
 \big(K^\iota(\vartheta)-\alpha(P)K_*^\iota(\vartheta)\big)
 e(P)^{-T}e(R')^T,\qquad
 k_0(h)=\varrho_v K^\iota(\vartheta_0).
 \end{aligned}
$$
They act on $G(R')$ in $r^{-4}dh$. The first gives $G_*^\iota$.
Call the frozen scalar average $\mathcal C_x$. Here
$K^\iota(\theta)=\zeta(\iota\theta^0)\psi(\theta_{\rm sp})$,
$\psi=-\Delta g_*$, $K_*^\iota$ uses $g_*$, and $\alpha$ enforces
zero scalar integral before the two frame factors. The supports lie
in $|h|<r/3$, $r/64<\iota\tau<r/8$ by L18 (3.5) and $A=I+O(L_pE)$.
Thus $t+\tau\in W$ strictly inside $K$, also when $|K|=r$.
The frozen scalar numerator vanishes and denominator is one by
$\varrho_v\det A=1$.

At fixed such $h$, the height remainder has local norm at most
$C r\omega$ by integrating $(q(P+a h)-s_j(P))(h)$ over $0\le a\le1$
and applying (1) with bounded translations. Consequently
$[\vartheta-\vartheta_0]_x+[\varrho_q(R')-\varrho_v]_x
\lesssim L_p\omega$. Integrate the profile differences for the
numerator, use the lower bound $1/2$ on the true denominator, then
use (1) on both frame factors. This gives
$$
 [\alpha(P)]_x+[k_G(P,h)-k_0(h) I_4]_x\lesssim L_p\omega .       \tag{5}
$$

**Flux projection.** For any complex locally $C^1$ form of the card
define the matrices by
$$
 \mathsf A^\alpha(q)G=
 \big(-\varrho_q H_q^{\alpha\beta}G_\beta,\
        (\delta^\alpha_0 G_i-\delta^\alpha_iG_0)_{i=1}^3\big).
$$
Then $\partial_\alpha(\mathsf A^\alpha(q)G)=
\mathcal H=(-\varrho_q f,\Omega_{0i})$ by graph divergence and curl.
No spatial curl restriction enters this identity.
Set $\bar{\mathsf A}^\alpha=\mathsf A^\alpha(v)$,
$C=(\bar{\mathsf A}^0)^{-1}$, $\mathcal D=C\bar{\mathsf A}^i\partial_i$,
$U(\tau)=\exp(-\tau\mathcal D)$ and
$E^\alpha=C(\bar{\mathsf A}^\alpha-\mathsf A^\alpha(q))G$.
The coefficient in each $E^\alpha$ has local norm $O(L_p\omega)$.
The time derivative of the projection error stays in
$Z=\Pi(G-E^0)=C\Pi(\mathsf A^0(q)G)$. Direct expansion gives
$$
 \begin{aligned}
 (\partial_s+\mathcal D)Z
    &=C\Pi\mathcal H+\partial_i\Pi E^i-\mathcal D\Pi E^0,\\
 \Pi G(t+\tau)
    &=U(\tau)\Pi G(t)+\Pi E^0(t+\tau)-U(\tau)\Pi E^0(t)\\
    &\quad+\int_t^{t+\tau}U(t+\tau-s)
       (C\Pi\mathcal H+\partial_i\Pi E^i-\mathcal D\Pi E^0)(s)\,ds .
 \end{aligned}                                                    \tag{6}
$$
These are signed time integrals. Both endpoint terms and the last
spatial derivative come from the temporal flux. In particular the
worst coefficient error differentiates the entire product at output
$\lambda$, even on input blocks far above it. Applying the formal
product rule to $\partial_t E^0$ and estimating the pieces separately
would require a bound for an unprojected derivative of $G$.
By L16 Lemma 1, $G\in C(K,L^2)$ through the actual faces. The
coefficients are continuous in time in supremum on each smooth graph.
The projected equation holds distributionally with $\partial_s Z$
in $L^1_K L^2$, since the spatial derivatives are band limited.
Thus (6) holds for the continuous representative at all times,
pointwise in space by the band bound.

**Inverse at the output.** Use unitary Fourier transform with
$e^{-\mathrm i y\cdot\xi}$. The first term of (6) averaged by
$\mathcal C_x$ gives the following multiplier on $\Pi G(t)$ for
$\kappa=r\xi$,
$$
 M_x(\kappa)=\int K^\iota(\theta)
   e^{\mathrm i (A\theta)_{\rm sp}\cdot\kappa}
   \exp(-\mathrm i(A\theta)^0 C\bar{\mathsf A}^i\kappa_i)\,d\theta .
                                                               \tag{7}
$$
At the plane $C=I$, $A=I$, the last matrix generator before
$-\mathrm i(A\theta)^0$ is
$-(\kappa\cdot G_{\rm sp},\kappa G_0)$ acting on $G$.
Its eigenvalues are $\pm|\kappa|,0,0$, with the two transverse
modes stationary. On $1/3\le|\kappa|\le5/2$ the common spatial
factor $|\kappa|^2\int g_*(z')\cos(z'\cdot\kappa)\,dz'$ is at least
$|\kappa|^2\cos(5/8)$, and the time factors have real parts at
least $\cos(5/32)$. The generators and $A$ change by $O(L_pE)$,
so the least singular value stays positive uniformly. The matrix
exponential on this compact parameter range has bounded derivatives
of every fixed order in $\kappa$. Choose a smooth cutoff $\chi_1$
inside this larger annulus equal to one on the support of $\pi$.
Use the left quantization
$$
 (\mathcal B_x h)(x)=(2\pi)^{-3}\iint e^{\mathrm i(x-y)\cdot\xi}
    (\chi_1 M_x^{-1})(r\xi)h(y)\,dy\,d\xi .
$$
Hold $x$ fixed while composing the frozen multipliers, evaluating
only at the end. Integration by parts gives the kernel bound
$C_N r^{-3}(1+|x-y|/r)^{-N}$ at every order. It persists under
composition with $\Pi$, $U(\tau')$ for $|\tau'|\le r$ and spatial
translation by at most $r$, with factor $C/r$ for one derivative.
No spatial derivative of a frozen parameter occurs. The common
envelope gives all $L^z_x$ bounds for the resulting variable
evaluation, $1\le z\le\infty$.

Apply this inverse to $\Pi\mathcal C_x G$. For a product $a h$
under any undifferentiated kernel the cost is $C[a]_x[h]_x$ by
Cauchy–Schwarz. The endpoint at $t$ in (6) costs
$C L_p\omega [G(t)]_x$. The other endpoint averages with density
$O(r^{-1})$ in $\tau$ after the $z'$ integration. The remaining
flux errors cost $C r^{-1}L_p\omega[G(s)]_x$ before time integration.
Keep $\Pi$ on $\mathcal H$ and use the bounded total absolute
profile mass. Finally (5) allows the replacement by $G_*^\iota$
at cost at most $C L_p\omega r^{-1}\int_W[G(s)]_x\,ds$ by the
same product bound at each $h$. We obtain
$$
 \begin{aligned}
 \mathcal R_{jb}^\iota(G)(t,x)
   &=(\Pi G)(t,x)-(\mathcal B_x\Pi G_*^\iota(t))(x),\\
 |\mathcal R_{jb}^\iota(G)(t,x)|
   &\lesssim L_p\omega\left([G(t)]_x+
                r^{-1}\int_W[G(s)]_x\,ds\right)
      +\int_W[\Pi\mathcal H(s)]_x\,ds .
 \end{aligned}                                                    \tag{8}
$$

## Cells, frequency and observation measure

Choose $s_b$ minimizing $\Lambda_j$ on $W$ by continuity, so
$\omega=\omega_{jb}$. For any independent grids on a common $K$,
$r\le|K|$, the $W_b$ overlap at most ten times at fixed $j$.
Writing $c_l=\sqrt{\mu_l}d_l$ gives
$$
 \sum_{j,b}\omega_{jb}^2
 \le 10\int_K\sum_j r\Lambda_j^2\,ds
 =10\int_K\sum_j\Big(\sum_{l\ge0}2^{-|j-l|/2}c_l\Big)^2 ds
 \lesssim\mathcal I(K)
$$
by the summable convolution kernel. For $2\le z\le\infty$ put
$\theta_z=3(1/2-1/z)$. By convolution on the square,
$\|\mathcal A_r u\|_z\lesssim\min(\lambda^{\theta_z}\|u\|_2,\|u\|_z)$.
Writing $S_{jb}^\iota=C_b\cap K^\iota$, for nonnegative weights
$a_j$ and one common $G$ we have
$$
 \begin{aligned}
 &\left(\sum_{j,b,\iota}a_j^2\lambda^{-2\theta_z}
         \sup_{S_{jb}^\iota}\|\mathcal R_{jb}^\iota(G)(t)\|_z^2
    \right)^{1/2}\\
 &\qquad\lesssim L_p E_G(K)
     \left(\int_K\sum_j a_j^2 r\Lambda_j^2\,ds\right)^{1/2}
     +\int_K\left(\sum_j a_j^2\|\Pi_\lambda\mathcal H(s)\|_2^2\right)^{1/2}ds .
 \end{aligned}                                                    \tag{9}
$$
Only indices $j\ge1$ with $r\le|K|$ enter. Take empty suprema
as zero. Apply Minkowski in space to (8), sum source integrals
absolutely in cells by overlap, then use Minkowski in $\ell^2_j$.
For $a_j=1$ the right side is at most
$C(L_p\sqrt{\mathcal I(K)} E_G(K)+\mathcal F_G(K))$ by finite
annular overlap for a common profile and bounded $\varrho_q$.
The time supremum here precedes the frequency sum.

For the positive finite sampling measure of the card and
$p_t=2,z=\infty$ or $2<p_t<\infty$, $1/p_t+1/z=1/2$,
use the time Lorentz norm of the spatial norm, equivalently
the square root of $2\int_0^\infty v\,\sigma\{H>v\}^{2/p_t}dv$.
The square on a finite cover is bounded by the sum of restricted
squares by subadditivity. Thus at each $j$ a uniform bound $h_b$
on each cell costs at most $m_r^{1/p_t}\|(h_b)\|_{\ell^2_b}$,
also for $p_t>3$. Both closed halves and all closed cell edges
can duplicate atoms only a bounded number of times. For a sum
of two fields use level $v/2$ for each. If $W_\sigma$ denotes
the observation cost in (L24.2), (8) on each half consequently
costs in this norm
$$
 C W_\sigma\big(L_p\sqrt{\mathcal I(K)} E_G(K)+\mathcal F_G(K)\big)
                                                               \tag{10}
$$
for the error alone, since $\log(1+m_T/m_r)\ge\log2$.
The constant is independent of any auxiliary data band.
For $|K|<r$, Bernstein suffices directly since $m_T=m_r$.

## The actual fields by constant subtraction

Put $w_{ab}=\Theta(e_a,e_b)$ and let $w^{[l]}$ be L15 (1.3),
using $a_{s_l}\partial_i s_l$ and the solved row
$a_{s_l}A^i(s_l)\partial_i s_l$ in the algebraic form only.
Set $b_l=b_l(K)$, $D_j=D_j(K)$ as in (L24.3).
Write $G_{\rm col}=e^{-T}w$ for the four coordinate columns.
With $x$ fixed, subtract the **constant array**
$$
 c(x)=w^{[j]}(s_b,x),\qquad
 V_x(s,y)=w(s,y)-c(x),\qquad G_x=e^{-T}V_x .
$$
The reassembled average of $G_x$ equals that of $G_{\rm col}$
since $\mathcal T_j^\iota1=0$ in graph volume. In (8) a bounded
smooth form with bounded first derivatives on this fixed graph is
allowed for this calculation. Multiply first by a spatial cutoff
equal to one on $|y|\le R_0$ and zero past $2R_0$, with derivative
$O(1/R_0)$. Every weighted convolution converges for fixed $x$
by boundedness and integrable envelopes, and the extra source
is $O(1/R_0)$ in supremum. This justifies passage to $G_x$,
even when it has a nonzero value at spatial infinity.

Uniformly over $s\in W$ we have
$$
 \|c\|_\infty\lesssim\lambda\omega,\qquad
 \left\|x\mapsto[V_x(s,\cdot)]_x\right\|_{L^z_x}
       \lesssim \lambda^{\theta_z}D_j,\qquad 2\le z\le\infty .   \tag{11}
$$
Indeed the first bound follows from $|\partial_x s_j(s_b)|\lesssim
\Lambda_j(s_b)$. By L15 Lemma 1, the increment
$w^{[l]}-w^{[l-1]}$ has $L^2$ size $C b_l$ and first spacetime
derivative size $C\mu_l b_l$ on $K$. Hence
$\|w(s)-c(\cdot)\|_2+r\|\partial_xc\|_2\lesssim D_j$ by the
high tail and the time difference of length at most $9r$ on low
increments. Also
$$
 \|\partial_x c\|_\infty
 \lesssim \sum_{l\le j}\mu_l^2d_l(s_b)
       +\left(\sum_{l\le j}\mu_l d_l(s_b)\right)^2
 \lesssim \lambda^{3/2}\sum_{l\le j}\mu_l b_l .
$$
Here the spatial frame derivative follows by differentiating the
products in $Y_j$ and the normalization, using only $l\le j$.
Use $\sum d_l\lesssim E$ in Cauchy–Schwarz for the square and
Bernstein on each $q_l$. For the difference $c(y)-c(x)$ under
$[\cdot]_x$ the $L^2_x$ cost is $C r\|\partial_xc\|_2$ by Fubini
and translation, the supremum costs $C r\|\partial_x c\|_\infty$.
Interpolating and applying the square convolution bound to
$w(s)-c(\cdot)$ proves (11).

**Source of the subtracted column.** Suppress the column index
$b'$ when acting on one column. Write
$\mathcal S=(m^{ha}e_h w_a,e_h w_a-e_a w_h)$ with frame indices
$h,a=0,\ldots,3$. By Codazzi and minimality this is the trace
and antisymmetrization of
$$
 M_{ha,b'}=\Theta(\mathbf D_{e_h}e_a,e_{b'})
                  +\Theta(e_a,\mathbf D_{e_h}e_{b'}).
$$
Differentiating $G_x$ in the frame gives exactly
$$
 \begin{aligned}
 f_{G_x}&=\mathcal S_{\rm tr}-m^{ha}G_x(\mathbf D_{e_h}e_a),\\
 dG_x(e_h,e_a)&=\mathcal S_{ha}-G_x([e_h,e_a]).
 \end{aligned}                                                   \tag{12}
$$
The constant has zero scalar derivative. The coframe terms act
on $V_x$ only. This is useful because $\mathcal S$ in the first
terms still contains **both** connection contributions.
Convert to $\mathcal H_{G_x}=(-\varrho_q f_{G_x},(dG_x)_{0i})$.
The first terms give $\widetilde{\mathcal S}$, whose rows are
$-\varrho_q\mathcal S_{\rm tr}$ and
$(e^{-1})^h{}_0(e^{-1})^a{}_i\mathcal S_{ha}$.
The rest have magnitude at most $CB(s)^2 |V_x|$ by L13 and zero
torsion.

In particular, for each $s\in W$,
$$
 \|\Pi\widetilde{\mathcal S}(s)\|_2\lesssim B(s)^2D_j,\qquad
 \left\|x\mapsto[\Pi\mathcal H_{G_x}(s)]_x\right\|_z
          \lesssim \lambda^{\theta_z}B(s)^2D_j .                \tag{13}
$$
For the first bound multiply the coefficient in L14 (3.3)
by the displayed smooth row maps at $(s_l,e^{(l)})$ **before**
differencing. In the spatial bracket
$[h]^x_{l,a}=\|h\|_a+\mu_l^{-1}\|\partial_xh\|_a$ the maps are
bounded in supremum and their increments cost $C\|q_l\|_2$ in
the $L^2$ bracket by L17 (2.1). The bracket of the preceding
source in supremum costs $CB^2\Lambda_l$ by L14 (3.3),(3.5)–(3.6).
Thus the extra product costs $CB^2\Lambda_l\|q_l\|_2$, bounded by
$CB^2 b_l$ since $\Lambda_l\lesssim \mu_l E$. The other increment
uses L14 (3.2). Apply $\Pi$ by the value for $l\ge j$ and by
$C\lambda^{-1}$ times the spatial derivative for $l<j$.
This sums to $CB^2\sum_l\min(1,\mu_l/\lambda)b_l$ with every
high input allowed to return to this output. For the remaining
terms of (12), $\Pi$ acts boundedly in $[\cdot]_x$ by the weighted
translation bound. Use (11), with the same fixed parameter $x$
throughout the projection. This proves (13).

**Return of the constant.** For any of the linear maps
$C_1(q,e)w= e^{-T}w,w,e^{-T}we^{-1},a_q^{-1}e^{-T}we^{-1}$
use L17 (2.1), including the transpose and identity cases.
Each increment has $L^2$ norm at most $C L_p\|q_l\|_2$
and second spatial derivatives at most
$C L_p\mu_l^2\|q_l\|_2$. Since $\Pi$ kills the plane value,
$$
 \begin{aligned}
 \|\Pi C_1\|_2
   &\lesssim L_p\sum_l\min(1,(r\mu_l)^2)\|q_l\|_2
     \lesssim L_p rD_j,\\
 \|(\Pi C_1)(x)c(x)\|_{L^z_x}
   &\lesssim \lambda^{\theta_z}L_p\omega D_j .
 \end{aligned}                                                   \tag{14}
$$
For $\mu_l<\lambda$ the required factor is exactly
$r\mu_l\min(1,r\mu_l)$, which explains the two derivatives.
For $\mu_l\ge\lambda$ use $1\le r\mu_l$. Bernstein applies to
$\Pi C_1$ before multiplication by $c(x)$. The term in (14)
arises from evaluating $\Pi_y(C_1(s,y)c(x))$ at $y=x$.

Apply (8) to $G_x$ using (11)–(13), then (14) for $e^{-T}$.
This recovers $\Pi G_{\rm col}$ with the original averaged columns.
For the other rows one can freeze the algebraic maps directly.
At each $x$, split $\Pi(C_1w)$ into $\Pi(C_1V_x)$ and (14),
and write
$$
 \Pi(C_1V_x)(x)=C_1(v,A)A^T(\Pi G_x)(x)
  +\Pi\big((C_1(q,e)e^T-C_1(v,A)A^T)G_x\big)(x).
$$
Here $e^T$ acts on the first column index. The last term costs
$C L_p\omega [V_x]_x$ by (1) and the kernel bound. Recover
$\Pi\lambda q$ from $\Pi\partial_i q$ by summing the multipliers
$-\mathrm i\chi_1(\kappa)\kappa_i/|\kappa|^2$, bounded by
uniform $L^1$ kernels. Thus with $G_*^\iota=e^{-T}\mathcal T_j^\iota w$
and all rows of (L24.3),
$$
 \|\Pi V_j(t)\|_z
 \lesssim \|\Pi G_*^\iota(t)\|_z+
 \lambda^{\theta_z}\big(L_p\omega_{jb}+\mathcal I(W_b)\big)D_j(K),
 \quad t\in S_{jb}^\iota,\qquad 2\le z\le\infty .               \tag{15}
$$
In particular there is no restriction $\theta_z\ge1$.
For $|K|<r$ use $\sup_K\|\Pi V_j\|_2\lesssim D_j(K)$.
Indeed the increments of $C_1w$ through one spatial derivative
in the scaled $L^2$ bracket cost $C b_l$, by L15 (2.2), L17 (2.1)
and the bound $C\Lambda_l$ for $w^{[l-1]}$ in the scaled supremum
bracket. Use one derivative below $j$ and the value above, then
the annular inverse for $\lambda q$. For the ball at $\lambda=1$
use the full $L^2$ values of $q,\partial q$ and bounded coefficients
at cost $CD_0(K)$, with no inverse. In both cases use Bernstein.

**Implication for observation.** Reinstate all L24 hypotheses.
By L18 Lemma 2 the averaged forms have
$\mathcal E_{K^\iota}(G_*^\iota)\lesssim(1+\mathcal I(K))D_j(K)$,
using $K$ as the entire interval of that lemma. Apply (L24.2)
on the two restrictions with the original anchor. Ignore zero
measures. Both sampling masses can only decrease and
$a\log(1+b/a)$ increases in each argument for $a,b>0$.
The error bracket in (15) has $\ell_b^2$ norm at most
$C(L_p\sqrt{\mathcal I(K)}+\mathcal I(K))$ by (9) and overlap.
The square cover argument for (10) now proves both observation
bounds with $D_j(K)$, including the Lorentz norm for $p_t>3$.
At $\Pi=P_j$, $d\sigma=dt$ on $K$, use $m_r=\min(r,|K|)$ and
$x\lesssim\log(1+x)$ on $0\le x\le1$. This gives
$$
 \lambda\|P_jq\|_{L^2_K L^\infty_x}^2
      \lesssim\lambda\log(1+\lambda |K|)D_j(K)^2 .              \tag{16}
$$

## Sharpness tests

Use $M=1$, $\lambda$ sufficiently large for $1+|I|\le C_0\lambda$.
For data of Fourier radius $R_*$ scaled by $\alpha$ the L13 §3.1
series gives exact smooth timelike graphs on each fixed interval
for sufficiently small $\alpha$ depending on $R_*$ and the profile.
Indeed apply the individual degree $n$ bound (3.1) at a fixed small
$\alpha_0$, then multiply by $(\alpha/\alpha_0)^n$ by homogeneity.
Taking $\alpha/\alpha_0<\exp(-R_*|J|)/2$ permits summation in
every fixed Sobolev order by the degree supports. The nonlinear
remainder is $O_{R_*,J,{\rm profile}}(\alpha^2)$ in those norms.
Decrease $\alpha$ further as needed for the budgets.

**Replacing minima by maxima.** Fix $J=I=K=[0,2^{-j_0}]$.
At the midpoint $s_f$ take $F=0$ and
$\partial_tF=\alpha\psi_0(\mu x)$ with $\mu=2^h\gg 2^{j_0}$,
$\psi_0$ real radial Schwartz supported in frequency at
$1<|\xi|<2$, $\psi_0(0)=1$. The free slope has supremum at most
$C\alpha/(1+\mu|t-s_f|)$. In scaled space and time $(X,S)$ relative
to the focus the symbols are $\cos(S|\xi|)$ and
$\mathrm i(\xi/|\xi|)\sin(S|\xi|)$ against $\widehat\psi_0$.
For $|X|\ge |S|/2$ use the angular integral $4\pi\sin|Y|/|Y|$
of $e^{\mathrm i\omega\cdot Y}$ and its first derivatives.
For $|X|<|S|/2$, $|S|\ge1$, integrate radially by parts once.
Choose $\alpha=\alpha_h$ so the nonlinear remainder in $C(J,H^4)$
is at most $\alpha\mu^{-2}$, also bounding its $B+\sum_l d_l$
up to a constant. Thus $\mathcal I(K)\lesssim\alpha^2$ by integrating
$C\mu\alpha^2/(1+\mu|t-s_f|)^2$. At the focus
$\Lambda_j(s_f)\gtrsim\lambda\alpha$ for $j_0\le j\le h$.
One cell at each scale gives
$$
 \sum_{j_0\le j\le h}\sum_b(r\max_{W_b}\Lambda_j)^2
     \gtrsim (h-j_0+1)\alpha^2 .
$$
At $j=h$ the minimum still gives $\omega_{hb}\gtrsim\alpha$
on the cell containing $s_f$. The free slope per unit amplitude
has a positive minimum of its supremum on $|S|\le9$ by continuity
and conservation of nonzero $L^2$ norm. This attains the order of
the minimum sum. At $j=j_0$ the window covers $K$ and the endpoint
gives $\omega_{j_0b}\lesssim\alpha 2^{j_0}/\mu$. The focused slope
has size $\alpha$ while $s_{j_0}$ is $O(\alpha\mu^{-2})$ throughout.
Thus (1) would fail for point values. At fixed nonzero tilt the
same holds for the frame by L16 (1.4), taking $E^2=o(\alpha)$.

**Geometric coefficient for (7).** Fix $J=I=K=[0,r]$, a nonzero
$\pi$, $t=x=0$ and the earlier half. Test (8) on a constant
coordinate covector $c_*$ by the cutoff limit before (11).
It has zero graph source by harmonicity and $\Pi c_*=0$.
Choose $\zeta_0$ with $\pi(r\zeta_0)\ne0$, $\omega_0=\zeta_0/|\zeta_0|$,
$\xi_0=(-1,\omega_0)$, $u=x\cdot\omega_0-t$. Take $n_*=1$
for $p\ne0$, $n_*=2$ for $p=0$, $k_*=|\zeta_0|/n_*$. With a
real Schwartz bump $a$ supported in frequency on the unit ball
and $a(0)=1$ use data
$$
 F=\alpha k_*^{-1}a(\epsilon x)\sin(k_* x\cdot\omega_0+\theta),
 \qquad\partial_t F=-\alpha a(\epsilon x)\cos(k_* x\cdot\omega_0+\theta).
$$
For fixed small $\epsilon$, $E\asymp_\epsilon\alpha$ and
$\omega_{jb}\lesssim_\epsilon\alpha$. As $\epsilon\downarrow0$
the linear slope per unit amplitude tends locally uniformly to
$Q_*=\xi_0\cos(k_*u+\theta)$, by Fourier inversion near the two
nonzero centers with bounded Fourier $L^1$ norm. This holds after
each cutoff and only finitely many blocks meet the linear support.

Write $e^Tc_*=c_*+\alpha^{n_*}Z_\epsilon+O_\epsilon(\alpha^{n_*+1})$
in supremum. At nonzero tilt use L16 (1.4). Horizontally, expanding
the products and Gram correction, the degree two coefficient of $e$ is
$-\sum_l s_{l,1}^\sharp\otimes q_{l,1}
+\tfrac12\sum_l q_{l,1}^\sharp\otimes q_{l,1}$, with subscript $1$
denoting linear terms and sharp using $m^{-1}$. Absolute block
summability controls the remainder. In the collinear limit the
blocks are multiples of $Q_*$ by evenness. Telescoping squared
partial sums gives
$$
 Z_\epsilon\longrightarrow Z_*=
 \begin{cases}
 -c_*(\ell^\sharp)Q_* ,&p\ne0,\\
 -\tfrac12 c_*(\xi_0^\sharp)\xi_0\cos^2(k_*u+\theta),&p=0 .
 \end{cases}
$$
Choose $c_*,\theta$ so $(\Pi Z_*)(0,0)\ne0$. The scalar kernel
kills $c_*$ exactly. Its coordinate difference from flat costs
$O(L_p E)$ in absolute integral by L18 (3.8). Thus the reassembled
average divided by $\alpha^{n_*}$ tends at fixed $\epsilon$ to
$\mathcal T^0 Z_\epsilon$ as $\alpha\downarrow0$, and (7) tends
to its flat version. Then let $\epsilon\downarrow0$, using local
uniform convergence with the common integrable kernel envelope.
Since $Z_*$ solves the homogeneous flat system, the resulting
inverse output is $(\Pi Z_*)(0,0)$. Fixing a sufficiently small
$\epsilon$ first therefore gives an error $\gtrsim\alpha^{n_*}$
in (8), attaining the order $L_p\omega_{jb}$ for this inverse.

**Source and low part.** On the plane take
$G=\zeta_1(t/r)\lambda^{3/2}g_1(\lambda x)dt$ with
$\zeta_1(0)=1$, smooth vanishing past $1/64$ in its argument,
$\pi(D)g_1\ne0$, $g_1$ Schwartz. At the initial face $G_*^+=0$
while $\|\Pi G(0)\|_z\simeq\lambda^{\theta_z}$ and
$\|\mathcal H\|_{L^1_KL^2}=O(1)$, testing the source cost.
For $\theta_z<1$ the shortcut
$\|\mathcal A_r G_{\rm col}(0)\|_z\lesssim\lambda^{\theta_z}D_j(K)$
fails on a fixed smooth small graph with nonconstant band limited
initial velocity and $F(0)=0$, taking $I=K=[0,r]$ and $\lambda\to\infty$.
Smoothness gives $D_j(K)=O(r)$ by the sum of $\mu_l b_l$ on its
lifespan. The left side stays bounded below on a ball with a
nonzero mixed derivative. This tests the need for low subtraction.

## Boundary and references

This independent derivation leaves (L24.2) to the separate transfer
calculation. There $\mathcal L(G_*^\iota-d\psi)=\mathcal L G_*^\iota-
(\square_{\mathbf g}\psi,0)$ uses both L22 signs and the original
anchor with $L'_v=H_vdu$ affine, $b_vL'_v=T_v+N_v$. For strict
regularity use small $D+(\lambda/M)\mathcal J$. The distinct
endpoint grid would require
$\|\mathcal P f_s\|_{L^1_I L^2_x}\le\delta_*\|(\lambda w_0,w_1)\|_2$
for the matched labels in [D-22 (3)–(5)](M0.D-22-grid.md), at
arbitrarily small fixed tolerance after fixing the band.
This enters only the scalar forcing. After (16) one still needs
the positive sum $\sum_{j,I'}\lambda\log(1+\lambda|I'|)D_j(I')^2$
on the chosen admissible pieces $I'$. The common-interval error
sum (9) gives no count of these main terms. L6 was compared after
derivation. Separate review and project checks are with the coordinator.

| Local version | Locator | SHA-256 prefix |
|---|---|---|
| [L24](L24.md) | Hypotheses and (L24.1)–(L24.3) | B2EFD5DCE86C |
| [L13](../tex/frame.tex) | (1.6), (2.3)–(2.10), §3.1 | B24472725A08 |
| [L14](../tex/source.tex) | (1.6)–(1.7), (3.2)–(3.7) | 002E316EA05A |
| [L15](../tex/translations.tex) | (1.3), Lemma 1 | 1738BD775796 |
| [L16](../tex/current.tex) | (1.4), Lemma 1, §3 | 726E074326D3 |
| [L17](../tex/reconstruction.tex) | (1.4), (2.1) | A3C6ECB7473C |
| [L18](../tex/chords.tex) | (2.1), §3 and Lemma 2 | B8FFB05CA7B9 |
| [L19](../tex/propagation.tex) | §3, flat signs | 38C7D1A39BB5 |
| [L22](../tex/error.tex) | Lemmas 1–2 | 8433DCA10741 |
| [L23](../tex/dispersion.tex) | Lemma 2, time norm | DB6E57711D97 |
| [Prior recovery](L6-01-recovery.md) | (B2)–(B8), (C2)–(C7) | A82A1237A6F9 |
| [Prior synthesis](L6-04-result.md) | (3)–(9), (16)–(19) | 314073B00788 |
| [D3](M0.D-22-grid.md) | (3)–(5), separate target | E0A3E91E59F0 |
