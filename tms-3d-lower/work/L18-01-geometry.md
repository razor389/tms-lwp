# L18-01 · The two ends of the projected chord

25 December 2026 · [Card](L18.md) · [Conventions](../notes/notation.md)

**Verdict.** The global distortion estimate and (L18.1) hold.
The scale of the latter is attained on every admissible plane, even
at displacements inside the averaging supports. There are also
equal-time examples isolating the projected end terms and the
moving projection separately. The unprojected normal estimate loses
one power of slope. The kernel and current calculation below gives
(L18.2) on each half with no upper bound on the integrated mass.
This is an independent derivation and self-check. Review of the
assembled manuscript is separate.

## 1. Coordinates, frames and orientation

Use the exact smooth solution and the fixed slice-preserving plane
chart $y=C_pX=(t,x)$ of [the frame module](../tex/frame.tex),
eq:frame-chart. Thus $|p|\le A_1$, $Q_p=1+m^{-1}(p,p)\ge q_1>0$,
$m=\operatorname{diag}(-1,1,1,1)$, $\ell=C_p^{-T}p$, $q=dF\in
C(J,H^\infty)$ on a closed $0<|J|\le1$. Assume
$E=\sup_J\|q(t)\|_{H^{1+\gamma}}\le\varepsilon$,
$2/3\le\gamma\le3/4$, and set $\delta_p=E(|p|+E)$.
Constants and the threshold use the plane bounds and fixed cutoffs
and profiles, uniformly in this range and in either time direction.
Other dependence is indicated. Norms use positive component lengths
and $dt,dx$. Use the signed forms $m,\bar m=m+dw^2$ for pairings.
Write $Z_{\rm amb}=(0,1)$ for the ambient vertical and put
$$
 \begin{aligned}
 \mathcal X(y)&=(C_p^{-1}y,c_0+\ell(y)+F(y)),\\
 \mathcal E_v h&=(C_p^{-1}h,(\ell+v)(h)),&
 \nu_v&=a_v(-m^{-1}(p+C_p^Tv),1),\\
 \mathbf g_v&=\mathcal E_v^T\bar m\mathcal E_v
   =m+\ell\otimes v+v\otimes\ell+v\otimes v,&
 H_v&=\mathbf g_v^{-1},\qquad U_v=H_v(\ell+v),\\
 a_v&=Q(p+C_p^Tv)^{-1/2},&
 \varrho_v&=a_0/a_v .
 \end{aligned}
$$
The normal is upward, $Z_{\rm amb}=\mathcal E_v U_v+a_v\nu_v$,
$Q(p+C_p^Tv)\ge Q_p/2$ on the slopes used here. On the graph
$\mathbf g=\mathbf g_q$, $\Theta=a_q\partial q$, and
$T=-nH_q\,dt$ is future with $n=(-H_q^{00})^{-1/2}$.
Use $\partial_t=nT+\beta_{\rm sh}$,
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$ and
$d\mu_g=\sqrt{\det g}\,dx$. Keep the shift.

Use the spatial blocks $q_k=P_kq$, $s_k=\mathsf S_kq$ and
$\mu_k=2^k$ of the card, including the ball, $s_{-1}=0$.
Set $d_k(t)=\|q_k(t)\|_\infty$, $B^2=\sum_k\mu_kd_k^2$,
$\mathcal I(I)=\int_I B^2\,dt$. With $Y_{-1}=I_4$ take
$$
 \begin{aligned}
 Y_k&=(I_4-U_{s_k}\otimes q_k)Y_{k-1},&
 \mathfrak G_k&=Y_k^T\mathbf g_{s_k}Y_k,\qquad
 \mathcal C_k=(m^{-1}\mathfrak G_k)^{-1/2},\\
 e^{(k)}&=Y_k \mathcal C_k,&
 A_k&=\mathcal E_{s_k}e^{(k)},\qquad A_\infty=\mathcal E_q e .
 \end{aligned}
$$
Use the series at the identity and the smooth limit $e$ of the
normalized frames. All four columns are retained, with positive
determinant and $e_0$ future, possibly different from $T$.
The frame module gives, for $r=\mu_j^{-1}$,
$$
 \begin{aligned}
 \sum_k d_k&\lesssim E,&
 \sum_{k>j} d_k&\le\sqrt r B,\\
 \|\partial_{t,x}s_j\|_\infty
 &\lesssim\sum_k\min(\mu_k,\mu_j)d_k\lesssim r^{-1/2}B,&
 \|\mathbf D e\|_\infty+\|\mathbf D^{s_j}e^{(j)}\|_\infty
 &\lesssim B^2 .
 \end{aligned}                                                     \tag{1}
$$
For the two frequency factors use Cauchy–Schwarz and
$\sum_{k>j}\mu_k^{-1}=r$,
$\sum_k\min(\mu_k,\mu_j)^2/\mu_k\le3/r$.
The time row here is $\mathsf S_j\partial_t q$ even when the
truncated graph has nonzero mean curvature. All derivatives at
faces use the increasing-time derivative from within the interval.

## 2. Exact projection and simultaneous differentiation

Fix $j\ge1$, $r\le |J|$, $P=(t,x)$, $R=(t',y')$,
$h=R-P=(\tau,z)$, $v=s_j(P)$, $\widehat e=e^{(j)}(P)$.
Let $\mathscr P_P=m^{-1}A_j(P)^T\bar m$. This takes the coordinates
of the tangential projection in the frame at $P$. Pairing with
$\mathcal E_v$ gives
$$
 \mathscr P_P\mathcal E_w
    =\widehat e^{-1}(I_4+U_v\otimes(w-v)),\qquad
 \mathscr P_P\nu_w=a_w\widehat e^{-1} H_v(v-w).                    \tag{2}
$$
Indeed $m^{-1}\widehat e^T=\widehat e^{-1}H_v$ and
$\mathcal E_v^T\bar m\nu_w=a_w(v-w)$. For
$\epsilon_F=F(R)-F(P)-v(h)$ and $W=\mathcal X(R)-\mathcal X(P)$,
$$
 W=\mathcal E_v h+Z_{\rm amb}\epsilon_F,\qquad
 \bar m(\nu_v,W)=a_v\epsilon_F,\qquad
 r\vartheta=\mathscr P_P W=\widehat e^{-1}(h+U_v\epsilon_F).       \tag{3}
$$

Since $|U_{s_k}|\lesssim |p|+E$, the sum of the deviations of the
factors of $Y_j$ from the identity is $O(\delta_p)$, giving the
same estimate for $Y_j-I_4$. The Gram change at each step is
$$
 \mathfrak G_k-\mathfrak G_{k-1}
 =-a_{s_k}^2(q_k\circ Y_{k-1})^T(q_k\circ Y_{k-1}),             \tag{4}
$$
where the functional is written as a row. Its negative sign comes
from removing a spacelike component. Thus $\mathcal C_j-I_4=O(E^2)$ and
$\widehat e^{\pm1}-I_4=O(\delta_p)$ uniformly. Integrating $q$
along the straight chord gives $|\epsilon_F|\lesssim E|h|$.
For arbitrary separation in the slab,
$$
 |r\vartheta-h|\lesssim\delta_p |h|,\qquad
 |\partial_R(r\vartheta)-I_4|\lesssim\delta_p .                  \tag{5}
$$
The second bound also follows from (2) with $w=q(R)$.

For $\mathscr D_c=e_c^P+e_c^R$ use the **full** columns at both points.
With $K=\mathbf D^{s_j}_{e_c(P)}e^{(j)}(P)$ and
$\dot v=e_c(s_j)(P)$,
$$
 \begin{aligned}
 r\mathscr D_c\vartheta
   &=(e_c\mathscr P)_P W+\mathscr P_P(A_\infty(R)-A_\infty(P))_c,\\
 (e_c\mathscr P)_P W
   &=m^{-1}K^T\mathbf g_v(h+U_v\epsilon_F)
       +a_v^2 m^{-1}\widehat e^T\dot v\,\epsilon_F .
 \end{aligned}                                                  \tag{6}
$$
The column subscript on the difference is free. For the second
line, at any point and in any coordinate row $\alpha$,
$$
 \partial_\alpha A_j
  =\mathcal E_{s_j}\mathbf D^{s_j}_\alpha e^{(j)}
     +a_{s_j}\nu_{s_j}\otimes((\partial_\alpha s_j)\circ e^{(j)}).
                                                                    \tag{7}
$$
This uses the graph connection $U_{s_j}\otimes\partial_\alpha s_j$
and the vertical decomposition. Contract with $W$ after taking the
row in direction $e_c(P)$. For a coordinate check differentiate
the last formula of (3) holding $W$ fixed. The derivative of
$\epsilon_F$ in this part is $-\dot v(h)$, which cancels the
corresponding term from $\partial(\widehat e^{-1})$. The remaining
coefficient uses $\dot U_v+\dot v(U_v)U_v=a_v^2H_v\dot v$ from
differentiating $\mathbf g_v U_v=\ell+v$. Also
$-\widehat e^{-1}K\widehat e^{-1}=m^{-1}K^T\mathbf g_v$ by
orthonormality and metric compatibility.

## 3. The path and the two tails

Take $|h|\le C_0r$ and let
$$
 I_*=[t,t']_*,\qquad S=\sqrt r(B(t)+B(t'))+\sqrt{\mathcal I(I_*)}.
$$
Use the segment from $x$ to $y'$ at $t$ followed by the time
segment to $t'$ at $y'$. Parametrize by coordinate arclength.
In either direction in time (1) gives
$$
 \int_{\rm path}|\partial s_j|
 \lesssim r^{-1/2}(|z|B(t)+\sqrt{|\tau|\mathcal I(I_*)})
 \lesssim_{C_0} S,\qquad
 \int_{\rm path}B^2=|z|B(t)^2+\mathcal I(I_*)\lesssim_{C_0} S^2 .
$$
In particular $\sup_{\rm path}|s_j-v|\lesssim_{C_0}S$.
Integrate $q-v$ on the same path. The tail $q-s_j$ costs at most
$\sqrt r(|z|B(t)+\sqrt{|\tau|\mathcal I(I_*)})$ and the low part
costs $O_{C_0}(rS)$. Hence $|\epsilon_F|\lesssim_{C_0} r S$.
In (6) the first term of the second line costs $O_{C_0}(rB(t)^2)$
by (5), and the second costs $O_{C_0}(\sqrt r B(t) S)$.

Keep $\mathscr P_P$ fixed when integrating (7) along the path.
By (2) the normal gains $|s_j-v|$, so
$$
 |\mathscr P_P(A_j(R)-A_j(P))|
 \lesssim \int_{\rm path}(B^2+|s_j-v||\partial s_j|)
 \lesssim_{C_0} S^2 .                                           \tag{8}
$$
At either $X_*\in\{P,R\}$ the projected frame tail is a sum over
$k>j$. At that point the exact ambient increment is
$$
 A_k-A_{k-1}
 =a_{s_k}\nu_{s_k}\otimes(q_k\circ e^{(k-1)})
      +\mathcal E_{s_k}Y_k(\mathcal C_k-\mathcal C_{k-1}).       \tag{9}
$$
Indeed $\mathcal E_{s_k}Y_k$ is the orthogonal projection of
$\mathcal E_{s_{k-1}}Y_{k-1}$ onto $\nu_{s_k}^\perp$. The
coefficient of the discarded normal is $-a_{s_k}q_k\circ Y_{k-1}$,
also proving (4). At $X_*$ with time $t_*$,
$|s_k(X_*)-v|\lesssim_{C_0} S+\sqrt r B(t_*)$ and
$|\mathcal C_k-\mathcal C_{k-1}|\lesssim d_k(t_*)^2$ by (4). Thus
$$
 |\mathscr P_P(A_\infty(X_*)-A_j(X_*))|
 \lesssim_{C_0} S\sum_{k>j}d_k(t_*)+\sum_{k>j}d_k(t_*)^2
 \lesssim_{C_0} S^2 .                                           \tag{10}
$$
Both tails are projected at $P$. Combining (6), (8), (10) gives
$$
 |\mathscr D_c\vartheta|\lesssim_{C_0}
 B(t)^2+B(t')^2+r^{-1}\mathcal I(I_*) .                         \tag{11}
$$
Estimating $|A_\infty-A_j|$ before projection only gives
$O(\sqrt r B(t_*))$, leaving $r^{-1/2}B(t_*)$ after division.
The linear normal cannot be charged to the quadratic budget.

## 4. Checks on the signs

For $q=0$, including a tilted reference plane, $r\vartheta=h$,
$\mathscr D_c\vartheta=0$ and $u=x\cdot\omega-t$, $|\omega|=1$, has
$L'=\mathbf g^{-1}du=L=\partial_t+\omega\cdot\partial_x$,
$n=b=1$ in the plane chart.

As an algebraic check take $p=0$, $F=f(u)$ with $f''\ne0$ at
the test point, $\xi=du$, $a=f'(u)$, $s_j=\sigma\,\xi$ and
$\xi^\sharp=m^{-1}\xi$.
Here $Q=1$, $\Theta=f''(u)\xi\otimes\xi$, $L'=\xi^\sharp$,
$n=(1+a^2)^{-1/2}$, $b^{-1}=-T(u)=n$.
Writing $s_l=\sigma_l\,\xi$ and $H_*=\sum_{l\le j}(\sigma_l-\sigma_{l-1})^2$,
nilpotence of $\xi^\sharp\otimes\xi$ gives
$Y_j=I_4-(\sigma^2+H_*)\xi^\sharp\otimes\xi/2$ and
$\mathfrak G_j=m-H_*\xi\otimes\xi$. Thus
$e^{(j)}=I_4-\sigma^2 \xi^\sharp\otimes\xi/2$ and
$\mathbf D^{s_j}e^{(j)}=0$. With $\Delta F=F(R)-F(P)$,
$$
 \begin{aligned}
 r\vartheta &= h+\xi^\sharp(\sigma\Delta F-\sigma^2\xi(h)/2),\\
 r\mathscr D_c\vartheta &= \xi^\sharp \xi_c
 \left(\sigma'\epsilon_F-\tfrac12[(a(R)-\sigma)^2-(a(P)-\sigma)^2]\right).
 \end{aligned}                                                  \tag{12}
$$
Here $\sigma,\sigma'=d\sigma/du$ are taken at $P$.
The first term in parentheses comes from the moving normal.
Direct differentiation uses $e_c u=\xi_c$ and gives the same
formula for every column. The transverse-constant profile tests
the identities only. The examples below have finite Sobolev norm.

## 5. Smooth realization and sharpness

**Length of the graph.** Use scaled variables $(s,y)=(Mt,Mx)$,
$M=\mu_j$, and write $F(t,x)=M^{-1}\widetilde F(s,y)$.
The scaled equations have identical coefficients. For fixed
compatible profiles of frequency at most $3$ take initial scaled
slope of size $\eta=O(A)$ in $H^{1+\gamma}$, $A>0$. The time
window stated after eq:frame-series is too short by itself for
$|s|\le1$. Here is the modification. In the degree expansion of
the solved slope system use $\Lambda_*=e^5$ and the bounds
$$
 \operatorname{supp}\widehat v_d(s)\subset\{|\xi|\le3d\},\qquad
 \|v_d(s)\|_{H^{1+\gamma}}
    \le\eta \Lambda_*^{1-d}d^{-2}e^{3d|s|}.                    \tag{13}
$$
The linear part is unitary. For $d\ge2$ form $v_d$ by Duhamel
from products of $m'\ge2$ lower terms of total degree $d$.
Their supports add. Each product has one spatial derivative,
costing at most $3d$, canceled by integrating
the exponential in either direction. The Sobolev algebra and the
coefficients of the analytic solved rows cost $C^{m'}$ uniformly.
The sum of $\prod n_i^{-2}$ over positive $n_i$ of sum $d$ is
at most $C_1^{m'-1}d^{-2}$ by splitting the two-factor convolution
at $d/2$ and iterating. Thus the induction needs only
$\sum_{m'\ge2}C^{m'}(C_1 \Lambda_*\eta)^{m'-1}\le1$, achieved by
decreasing the initial size. More generally any fixed scaled
frequency radius and time are possible by increasing $\Lambda_*$
before choosing $\eta$. Just decreasing the size in the original
fixed majorant leaves its geometric ratio unchanged.

On $|s|\le1$ the ratio $e^3/\Lambda_*<1$ absorbs every fixed number of
spatial derivatives. The integral equation follows by absolute
convergence. The solved system gives time smoothness and the
mixed rows recover the spatial gradient by integrating the time
component of the slope from the initial height. This gives an exact
graph, uniformly timelike by smallness. At each fixed spatial
Sobolev order the scaled slope is its linear solution plus
$O(A^2)$ uniformly on this interval, by homogeneity in $A$ and
(13) at a fixed larger small amplitude. Use $J=[0,r]$ or $[-r,0]$.
For nonzero fixed profiles in an annulus away from zero,
$$
 E\simeq A M^{\gamma-1/2},\qquad
 \sup_{J}\sum_l d_l\lesssim A,\qquad
 \sup_{J} B^2\lesssim M A^2 .                                   \tag{14}
$$
The first claim uses the face for the lower bound and scaling
of $H^{1+\gamma}$ for the upper. In the scaled variables Bernstein
gives $d_l\lesssim A(\mu_l/M)^{3/2}$ for $l\le j$, and higher
Sobolev orders give $d_l\lesssim A(M/\mu_l)^2$ for $l>j$.
The same bounds with $A^2$ hold for the nonlinear remainder.
Take $A=\eta_*M^{1/2-\gamma}$ with $\eta_*>0$ sufficiently small,
or smaller. These estimates use no general continuation result.

**Upper annulus and the time column.** Set $\widetilde F(0)=0$,
$\partial_s\widetilde F(0,y)=A V(y)$, where $V$ has smooth,
nonnegative, even Fourier transform supported in $2<|\xi|<3$
and $V(0)=1$. At time zero $q=w_*\,dt$, $w_*=A V(Mx)$, and
$s_l=0$ for $l\le j$. Only $j+1,j+2$ can contribute. Thus
$B(0)^2\simeq MA^2$ by reconstruction at the origin.
$A_j=\mathcal E_0$ and $\mathbf D^{s_j}e^{(j)}=0$ on this face,
including the time row since every term in eq:frame-recurrence
contains an undifferentiated $q_l$ for $l\le j$. The spatial
columns of $Y_l$ remain fixed. Formula (4) changes only its time
Gram entry, so $e_i=\partial_i$ and orthonormality determines
$$
 d(w)^2=1-2\ell_0 w-(1-|\ell_{\rm sp}|^2)w^2,\qquad
 e_0=\frac{(1,-w_*\ell_{\rm sp})}{d(w_*)}.
$$
Put $P=(0,0)$, $R=(0,y/M)$ with $0<|y|<\min(C_0,1/4)$.
Here $0<V(y)<1$ and $\epsilon_F=0$. At either point the normal and
tangential components of the full ambient temporal column are
$$
 \bar m(\nu_0,(A_\infty)_0)=\frac{a_0 w_*}{d(w_*)},\qquad
 \mathscr P_P(A_\infty)_0
   =\frac{1-\ell_0 w_*}{d(w_*)}\partial_t
   =\sqrt{1+\frac{a_0^2 w_*^2}{d(w_*)^2}}\ \partial_t .          \tag{15}
$$
Use $a_0^2=1+\ell_0^2-|\ell_{\rm sp}|^2$.
The normal difference is of order $A$ and the normal is killed
by projection. Each projected tail is of order $A^2$. For $p=0$
the two coefficients in (15) reduce to $w_*/\sqrt{1-w_*^2}$
and $1/\sqrt{1-w_*^2}$. Since the moving term vanishes,
$$
 r\mathscr D_0\vartheta
  =\big[\tfrac12 a_0^2 A^2(V(y)^2-1)+O(A^3)\big]\partial_t,
 \qquad |\mathscr D_0\vartheta|\simeq MA^2 .                    \tag{16}
$$
The other columns give zero on this pair. At the origin the
normalization alone has time correction
$-\tfrac12 a_0^2\sum_{l>j}(q_l)_{\rm t}^2+O(A^3)$ in $\mathcal C_\infty-I_4$
by (4), comparable to $A^2$ since there are at most two blocks.
It enters at leading order.

**Interior displacements.** Keep $P$ and use $R=(s/M,y/M)$ with
$1/32<|s|<1/16$, $|y|<1/4$, choosing the matching time face.
At $P$ the mixed rows give $\partial_t(s_j)_{\rm sp}=0$ and the
solved row gives $\partial_t(s_j)_{\rm t}=O(MA^2)$, since the
linear divergence vanishes on this initial face. All spatial
derivatives of $s_j$ vanish there. Thus (6) has moving term
$O(A^3)$ by $|\epsilon_F|\lesssim A/M$.
By (14) the product expansion at $R$ gives
$e=I_4-U_0\otimes q+O(A^2)$, so $\mathscr P_P A_\infty=I_4+O(A^2)$
by (2). The normal coefficient of $(A_\infty(R))_0$ is
$a_0 q(e_0)=a_0 q_{\rm t}+O(A^2)$. Its ambient signed square
is $-1$, hence the projected time component is
$1+\tfrac12 a_0^2 q_{\rm t}^2+O(A^3)$, with the squared projected
spatial component $O(A^4)$. The linear solution yields
$q_{\rm t}(R)=A(\cos(s|D_y|)V)(y)+O(A^2)$.
The absolute value of the cosine average is at most $\cos(2/32)<1$
by the support and positivity of $\widehat V$. Thus the time
component of $\mathscr D_0\vartheta$ still has magnitude $\gtrsim MA^2$,
while the right side of (11) is $O(MA^2)$ by (14). One may choose
$(s,y)$ strictly inside a nonzero part of either profile below,
using (5) to retain this property for small data.

**Moving projection alone.** Take
$\widetilde F(0,y)=A f(y)$, $\partial_s\widetilde F(0)=0$,
with real even Schwartz $f$ supported in frequency between $1/4$
and $1/2$, $\Delta f(0)\ne0$. Select the equal-time pair in (16)
with $f(y)\ne f(0)$. Every $q_l(P)$ vanishes by evenness, so
$v=0$, $\widehat e=I_4$ and $K=0$ there by the recurrence and
normalization. The time column is $\partial_t$ at both points
since all blocks on the face are spatial and (4) preserves that
column. Hence $(A_\infty(R)-A_\infty(P))_0=0$. In the solved
system the time derivative of the temporal slope has linear part
$AM\Delta f(Mx)$ with error $O(MA^2)$, and the mixed rows vanish.
The low cutoff passes the linear part. Consequently (6) gives
$$
 r\mathscr D_0\vartheta
 =-a_0^2 A^2\Delta f(0)(f(y)-f(0))\partial_t+O(A^3).
$$
Thus differentiating the projector is essential even on the
initial slice. These tests prove sharpness of the overall scale.
They leave open whether the time integral in (11) can separately
be dropped.

**Global distortion.** For a further test use a fixed frequency
velocity $A V_0(x)$ with signed amplitude and a Schwartz profile
of Fourier support in the unit ball,
$V_0(0)=1$, and zero initial height. Use (13) without scaling
to obtain $E\simeq |A|$ on $[0,r]$. At $P$ one has $s_j=q$ and
$\widehat e=e$. The time column of $\partial_R(r\vartheta)-I_4$
at $R=P$ equals $(d(A)-1,A\ell_{\rm sp})$ by (2) and the frame
formula above (15).
Choose $\ell_0 A\ge0$. Since $1-|\ell_{\rm sp}|^2=(1+|p_{\rm sp}|^2)^{-1}$
and $|\ell|\simeq|p|$, its size is $\gtrsim E(|p|+E)$.
Letting $R$ approach $P$ along increasing time tests (5) itself.

## 6. From (11) to the scalar commutator

Use the two closed halves $J^\iota$ and the real profiles of
[L18](L18.md), with $\iota=+1$ on the first, $-1$ on the second.
Use each formula at the midpoint on its own half. Put
$K^\iota(\theta)=\zeta(\iota\theta^0)\psi(\theta_{\rm sp})$,
$K_*^\iota(\theta)=\zeta(\iota\theta^0)g_*(\theta_{\rm sp})$,
$\psi=-\Delta g_*$. Define $Z=r^{-4}K^\iota(\vartheta)$ and $Z_*$
likewise. Take the constant times $\delta_p$ in (5) at most $1/64$.
Then $|\vartheta|\le\sqrt{17}/16$ on either support, so
$$
 |h|<r/3,\qquad r/64<\iota\tau<r/8 .                           \tag{17}
$$
Indeed $|\vartheta-h/r|\le1/192$ there. This holds also for all
profile derivatives and both flat tests at $h/r$. The input stays
strictly inside both time faces since at least $|J|/2\ge r/2$
is available in direction $\iota$, including at the midpoint.

Integrate in $R$ against $dV_{\mathbf g}$. Write
$\mathcal N=\int Z$, $\mathcal N_*=\int Z_*$,
$\alpha=\mathcal N/\mathcal N_*$ and $\mathcal K=Z-\alpha Z_*$.
Use $\mathcal T$ for the resulting integral operator.
Since $\varrho_q=1+O(\delta_p)$, (5), (17) and the flat integrals
$0,1$ give $|\mathcal N|+|\mathcal N_*-1|\lesssim\delta_p$,
so $\mathcal N_*\ge1/2$. In particular
$$
 \mathcal T1=0,\qquad
 |\varrho_q(R)\mathcal K-r^{-4}K^\iota(h/r)|
 \lesssim \delta_p r^{-4}\mathbf1_{|h|<r/3}.                    \tag{18}
$$
The difference has zero integral in $dt'\,dy'$.

The adjoint of $e_c$ in graph volume on the input support is
$-e_c-\operatorname{div}_{\mathbf g}e_c$, with divergence
$\varrho_q^{-1}\partial_\alpha(\varrho_q e_c^\alpha)=O(B^2)$ by
(1). Define
$$
 \mathfrak C_c Z'=\mathscr D_c Z'+(\operatorname{div}_{\mathbf g}e_c)(R) Z',
 \qquad
 A_r(t)=r^{-1}\int_{J\cap[t-r,t+r]} B(s)^2\,ds .
$$
The chain rule and (11) bound $\mathfrak C_c Z,\mathfrak C_c Z_*$
by a constant times
$$
 r^{-4}\mathbf1_{|h|<r/3}
         (B(t)^2+B(t+\tau)^2+A_r(t)).                          \tag{19}
$$
By interior support $e_c\mathcal N=\int\mathfrak C_c Z$,
with the same identity for the star. Thus
$|e_c\mathcal N|+|e_c\mathcal N_*|\lesssim B(t)^2+A_r(t)$
by integrating (19), and
$e_c\alpha=(e_c\mathcal N-\alpha e_c\mathcal N_*)/\mathcal N_*$
has the same bound. Therefore
$\mathfrak C_c\mathcal K=\mathfrak C_c Z-\alpha\mathfrak C_c Z_*-
(e_c\alpha)Z_*$ obeys (19). This is the kernel of
$[e_c,\mathcal T]$ by integration by parts. Its integral in graph
volume vanishes since $[e_c,\mathcal T]1=0$. These identities
extend to one-sided output derivatives on the closed halves.

## 7. Source and signed change of the norm

Use the card's $b_l=\mu_l\sup_J\|q_l\|_2+
\sum_{\alpha=0}^3\sup_J\|\partial_\alpha q_l\|_2$ and
$D_j=\sum_l\min(1,r\mu_l)b_l$. Put $w_{ab}=\Theta(e_a,e_b)$,
$\mathcal S=(m^{ca}e_c w_{ab},e_cw_{ab}-e_a w_{cb})$ with
the trace contracted and curl indices free. Use the undensitized
source. By eq:tr-difference at each **fixed** $|h|\le r$,
$$
 \sup_{t\in J_\tau}\|\delta_h w(t)\|_2\lesssim D_j,\qquad
 \int_{J_\tau}\|\delta_h\mathcal S(t)\|_2\,dt
 \lesssim\mathcal I(J)D_j,\qquad J_\tau=J\cap(J-\tau).          \tag{20}
$$
Here $\delta_h f(P)=f(P+h)-f(P)$. The zero integrals permit the
replacement by these differences before taking absolute values.
Use Minkowski for each $h$ on $J^\iota\cap J_\tau$. The three
coefficients of (19) integrate in $t$ at fixed $\tau$ at cost
$\mathcal I(J),\mathcal I(J),2\mathcal I(J)$ respectively by
translation and Fubini. Only then integrate $h$ over volume
$O(r^4)$. Thus, for $V=\mathcal T w$,
$$
 \sup_{J^\iota}\|V\|_2\lesssim D_j,\qquad
 \|\mathcal T\mathcal S\|_{L^1_{J^\iota}L^2_x}
 +\sum_c\|[e_c,\mathcal T]w\|_{L^1_{J^\iota}L^2_x}
 \lesssim\mathcal I(J)D_j .                                    \tag{21}
$$
The source bound in (20) does not authorize an $h$ supremum
inside the time integral. By (18), (20) and evenness of $\psi$,
$$
 \left\|V(t)-\int\zeta(s)\,\psi_r*w(t+\iota rs)\,ds\right\|_2
 \lesssim\delta_p D_j,\qquad \psi_r(z)=r^{-3}\psi(z/r).         \tag{22}
$$

Reassemble $G_b(e_a)=V_{ab}$ as a one-form at $P$. Its divergence
and exterior derivative in the frame are
$$
 \begin{aligned}
 \mathbf D^\alpha G_{b,\alpha}
 &=m^{ca}\big(e_c V_{ab}-G_b(\mathbf D_{e_c}e_a)\big),\\
 dG_b(e_c,e_a)
 &=e_c V_{ab}-e_a V_{cb}-G_b(\mathbf D_{e_c}e_a-\mathbf D_{e_a}e_c).
 \end{aligned}
$$
The scalar derivatives give $\mathcal T\mathcal S$ and the
commutators. Both coframe corrections cost $O(B^2 D_j)$ in
spatial $L^2$. This proves the second line of (L18.2).

For one column abbreviate $G=G_b$, $z_a=G(e_a)$,
$S_{\alpha\beta}=G_\alpha G_\beta-\mathbf g_{\alpha\beta}H_q(G,G)/2$,
$\mathfrak j^\alpha=-S^\alpha{}_\beta e_0^\beta$. The coordinate
and frame identities of eq:cur-div and its proof give
$$
 \begin{aligned}
 \varrho_q^{-1}\partial_\alpha(\varrho_q\mathfrak j^\alpha)
 &=-z_0\mathbf D^\alpha G_\alpha
   -G^\alpha e_0^\beta(dG)_{\alpha\beta}
   -S^\alpha{}_\beta\mathbf D_\alpha e_0^\beta,\\
 2\mathfrak j&=|z|^2 e_0-2z_0\sum_{i=1}^3 z_i e_i .
 \end{aligned}
$$
With $T=\tau_* e_0+\sigma^i e_i$,
$2S(T,e_0)=\tau_*|z|^2+2z_0\sigma\cdot z_{\rm sp}$ controls
all four components with eigenvalues $\tau_*\pm|\sigma|,\tau_*,\tau_*$.
Here $\tau_*=\sqrt{1+|\sigma|^2}$, $|\sigma|\lesssim\delta_p$.
Only spacelike faces occur. The upper mass enters positively,
the lower negatively, with
$\mathcal M(t)=2\sum_b\int S[G_b](T,e_0)d\mu_g$ since
$n\mathfrak j^0=S(T,e_0)$. By eq:cur-comparison, (21) and
the source estimate, for $\eta>0$,
$$
 \left|\sqrt{\mathcal M(t)}-\|V(t)\|_2\right|\lesssim\delta_p D_j,
 \qquad
 |\partial_t\sqrt{\mathcal M+\eta^2}|
 \lesssim B^2 D_j+\sum_b\|\mathcal L G_b\|_2\quad\text{a.e.}
$$
Indeed $G_b$ is locally $C^1$ up to the faces of the half by
smoothness and the input support, with finite trace by (21).
Integrate before sending $\eta$ to zero, including at zero mass.
Comparing the two faces of any subinterval of that half gives
$$
 \left|\|V(t)\|_2-\|V(s)\|_2\right|
 \lesssim(\delta_p+\mathcal I(J))D_j,\qquad s,t\in J^\iota .
$$
This retains coefficient one on the initial norm in either
direction. No absorption by small integrated mass was used.

## 8. Boundary of this calculation and versions

The next untreated estimate for the flat comparison is
$$
 \|\psi_r*(\partial_t-\mathcal D)w(t)\|_2
 \stackrel{?}{\lesssim}\delta_p r^{-1}D_j,\qquad
 \mathcal D z=(\operatorname{div}_x z_{\rm sp},\partial_x z_0).
$$
The two values at the midpoint belong to separate tests. Matching
their norms via the flat evolution, recovering the annulus, the
ball and $r>|J|$, and summing over the output are outside this
calculation. No construction at low regularity or endpoint estimate
follows here.

| Local input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L18.md) | (L18.1), (L18.2) | 9308417FB391 |
| [Frame](../tex/frame.tex) | eq:frame-chart through eq:frame-solved, eq:frame-main, eq:frame-slope, eq:frame-projection through eq:frame-normalization, eq:frame-series | B24472725A08 |
| [Source](../tex/source.tex) | eq:src-solved, eq:src-slots, eq:src-main | 002E316EA05A |
| [Translations](../tex/translations.tex) | eq:tr-difference, eq:tr-average | 1738BD775796 |
| [Current](../tex/current.tex) | eq:cur-first, eq:cur-current, eq:cur-comparison, eq:cur-one, eq:cur-div | 726E074326D3 |
| [Reconstruction](../tex/reconstruction.tex) | eq:rec-maps, eq:rec-norms for conventions | A3C6ECB7473C |
| [L2 proposal](L2.md) | A–B, C for the next test | 585378C78709 |
| [L2 synthesis](L2-04-result.md) | (2)–(6) and following mass calculation as claims | D13B131FD99B |

The local command `python -B tools/check.py` passed, including eight
tilted null jets and the support arithmetic. It checks conventions
and identities. The analytic argument above requires proof review.
