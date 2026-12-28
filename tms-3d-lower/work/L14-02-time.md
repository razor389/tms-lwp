# L14-02 · Two time derivatives and the full connection in the source

24 December 2026 · [Card](L14.md) · [Frame](../tex/frame.tex)
· [Conventions](../notes/notation.md)

**Result.** All assertions of (L14.1) and both versions of (L14.2)
hold, including both endpoints in $\gamma$. The bound for the
isolated remainder has the sharp power $3/2-\delta$ when the
plane family contains a time tilt. For the second derivative
itself, (T15) below improves the extra term and uses only tails.
The first false shortcut is $\|\partial_t^2s_j\|_\infty\lesssim
\mu_j\Lambda_j$ on such planes. The source proof uses (T5) alone.

Use the physical graph equation of [the frame module, (1.1)](../tex/frame.tex)
in its fixed linear chart $y=C_pX$ renamed $(t,x)$, so the
physical slices are unchanged. Take $|p|\le A_1$, $Q_p\ge q_1>0$,
$\ell=C_p^{-T}p$, and $q=dF\in C(J,H^\infty)$ from a smooth
exact graph on a closed interval $0<|J|\le1$. Put
$E_t=\|q(t)\|_{H^{1+\gamma}}$, $\sup_J E_t\le\varepsilon$,
$2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$. Use $dx,dt$,
positive component norms, and one-sided coordinate derivatives
at either face. Constants and the sufficiently small $\varepsilon$
use only $A_1,q_1$ and the spatial cutoff. The estimates are uniform
for all smooth exact approximants with these bounds, independently
of higher norms, interval, time, cutoff level and $B(t)$. No
integrated assumption enters. All sums in the estimates are on a
single slice.

## 1. Exact rows, quadratic terms and the low output

Write $V=q_{\rm t}$, $W=q_{\rm sp}$, $z=\partial_x V$,
$S_{ij}=\partial_i W_j$, $d=\operatorname{tr} S$,
$\kappa=\ell_0$, $h=\ell_{\rm sp}$. The mixed rows give
$\partial_t W=z$, $S=S^T$. With $H=H_q$, use exactly
$A^i_{00}=-2H^{0i}/H^{00}$, $A^i_{0j}=-H^{ij}/H^{00}$,
$A^i_{j0}=\delta_{ij}$ and $A^i_{jk}=0$ for spatial $j,k$.
Thus $\partial_t q=A^i(q)\partial_i q$. Differentiate the
exact equation and move the spatial derivative outside before
cutting off. The matrix order matters.
$$
 \begin{aligned}
 \partial_t^2 q&=\partial_i(A^i A^k\partial_k q)+\mathcal R,\\
 \mathcal R&=dA^i[\partial_t q]\partial_i q
                    -dA^i[\partial_i q]\partial_t q .
 \end{aligned}                                                     \tag{T1}
$$
For a covector $a$, $dH_0[a]=-a^\sharp\otimes\ell^\sharp-
\ell^\sharp\otimes a^\sharp$ with $\sharp=m^{-1}$. This gives
$dA^i_{00}(0)[a]=2\kappa a_i+2h_i a_0$ and
$dA^i_{0j}(0)[a]=-2\kappa a_0\delta_{ij}-h_i a_j-h_j a_i$.
In particular
$$
 \begin{aligned}
 \partial_t V&=d+2\kappa(W\cdot z-Vd)+2h\cdot(Vz-SW)
                            +O(|q|^2|\partial_x q|),\\
 \mathcal R_{\rm sp}&=0,\\
 \mathcal R_{\rm t}
 &=4\kappa(|z|^2-d^2)+h\cdot(dz-Sz)
                        +O(|q||\partial_xq|^2).
 \end{aligned}                                                     \tag{T2}
$$
Indeed in (T1) the two time entries with $\partial_t q$ replaced
by $(d,z)$ give respectively $2\kappa(|z|^2-d^2)+2h\cdot(dz-Sz)$
and $2\kappa(d^2-|z|^2)+h\cdot(dz-Sz)$ before subtraction.
The incurred error is cubic as displayed. The spatial tilt term is
$h_i\partial_k[V(\delta_{ik}d-S_{ik})]$ since $S$ is a Hessian.
For comparison, differentiating the first line of (T2) directly gives
$$
 \begin{aligned}
 \partial_t^2 V={}&\Delta_x V+
 2\kappa\big(|z|^2+W\cdot\partial_x d-d^2-V\Delta_x V\big)\\
 &+2h\cdot\big(dz+V\partial_xd-(\partial_x^2 V)W-Sz\big)\\
 &+O(|q|^2|\partial_x^2q|+|q||\partial_x q|^2).
 \end{aligned}
$$
The spatial row is $\partial_x\partial_t V$. For parallel
rank-one Hessians the two products of (T1) cancel by
proportionality of the rows, for either propagation sign.

Take $\mu_j=2^j$ for $j\ge0$, $M=\mu_j$,
$\mathsf S_j=\chi(-i\partial_x/M)$, $\mathsf S_{-1}=0$,
$s_j=\mathsf S_jq$, $q_l=P_lq=(\mathsf S_l-\mathsf S_{l-1})q$.
Use the real even smooth $\chi$ of Lemma 1, one on the unit
ball and zero outside the ball of radius two. No time frequency
cutoff, wave decomposition, paraproduct or equation change enters.
At fixed $t$ put
$$
 d_l=\|q_l\|_\infty,\quad c_l=\sqrt{\mu_l}d_l,\quad
 f_l=\mu_l^{1+\gamma}\|q_l\|_2,\quad
 \Lambda_j=\sum_l\min(M,\mu_l)d_l,\quad B=\|c\|_{\ell^2}.
$$
Finite overlap gives $\|f\|_{\ell^2}\lesssim E_t$.
By Bernstein in three dimensions,
$d_l+\|\partial_x q_l\|_3\lesssim\mu_l^{-\delta} f_l$.
The geometric sum gives $\sum_l d_l+\|\partial_x q\|_3
\lesssim E_t$, so $q,s_l$ lie in the common coefficient ball
with $Q(p+C_p^Tv)\ge Q_p/2$ and $-H_v^{00}\ge1/2$.
Also
$$
 M^{-1/2}\Lambda_j=\sum_l2^{-|j-l|/2}c_l,\qquad
 \Lambda_j\lesssim\min(\sqrt M B,M E_t),\qquad
 \sum_l d_l\Lambda_l\lesssim B^2 .                                \tag{T3}
$$
Use Cauchy–Schwarz and convolution on sequences extended by zero.

For a smooth bounded coefficient $C(q)$ with bounded first
derivative, $\|\mathsf S_j(C(q)\partial_i q)\|_\infty
\lesssim\Lambda_j$. For $l\le j$ use $O(\mu_l d_l)$ per input.
For $l>j$ the full spatial commutator is
$$
 [\mathsf S_j,C]\partial_i q_l=
 \partial_i\mathsf S_j(Cq_l)-\mathsf S_j((\partial_i C)q_l)
 -C\partial_i\mathsf S_j q_l .
$$
The kernel $L_M(x)=M^3 L_1(Mx)$ satisfies
$\|\partial_iL_M\|_1+\|L_M\|_{3/2}\lesssim M$.
Thus the end terms cost $CMd_l$ and the middle term costs
$CMd_l\sum_k\mu_k^{-\delta} f_k\lesssim CMd_l E_t$,
allowing every frequency of the coefficient. Sum over $l>j$.
This proves $\|\partial_{t,x}s_j\|_\infty\lesssim\Lambda_j$.
With $C=A^i A^k$ it bounds the projected divergence in (T1)
by $CM\Lambda_j$ using spatial Bernstein on the output.

In $\mathcal R$ replace $\partial_tq$ by the solved row. Each
term is a bounded coefficient times two spatial derivatives of
the slope, one on each input. Order their indices $n\le m'$ and
write $H_*=\mu_{m'}$. In either order the absolute projected
cost is at most
$$
 \begin{aligned}
 C\mu_n d_n\,\min(M,H_*)^{3/2} H_*^{-\gamma} f_{m'}
  &= C\,2^{-(m'-n)/2} c_n f_{m'}
                 \min(M,H_*)^{3/2}H_*^{-\delta}\\
  &\lesssim M^{3/2-\delta}2^{-(m'-n)/2} c_n f_{m'} .
 \end{aligned}                                                     \tag{T4}
$$
Use $\|L_M\|_1\lesssim1$ with both derivatives in $L^\infty$
or $\|L_M\|_2\lesssim M^{3/2}$ with the upper one in $L^2$.
The omitted ratio is $(H_*/M)^{3/2-\delta}$ below $M$ and
$(M/H_*)^\delta$ above. The one-sided kernel in $m'-n$ is
summable, so Young and Cauchy–Schwarz give the required bound
on $\mathcal R$. This includes $n,m'>j$, separated indices,
opposite frequencies and the ball $j=0$ with no support
condition on the bounded multiplier. Spatial output Bernstein
handles every derivative with a spatial index. Thus
$$
 \begin{aligned}
 \|\mathsf S_j\mathcal R\|_\infty&\lesssim M^{3/2-\delta}E_t B,\\
 \|\partial_{t,x}^2 s_j\|_\infty
 &\lesssim M\Lambda_j+M^{3/2-\delta} E_t B\lesssim M^{3/2} B .
 \end{aligned}                                                     \tag{T5}
$$

## 2. Signed source and distinct truncations

For the immersion $(C_p^{-1}y,c_0+\ell\cdot y+F(y))$ the second
derivative is the vertical vector $Z$ times $P_{\alpha\beta}
=\partial_\alpha q_\beta$ (two indices distinguish this Hessian
from the physical slope). Project $Z=\mathcal E_q U_q+a_q\nu_q$
as in the frame module. Then $\Theta_{\alpha\beta}=a_qP_{\alpha\beta}$
and $\mathbf\Gamma^\sigma_{\alpha\beta}=U_q^\sigma P_{\alpha\beta}$.
From $\varrho_v=\sqrt{Q(p+C_p^T v)/Q_p}$ and
$\det\mathbf g_v=-\varrho_v^2$,
$\partial_\lambda\log\varrho_q=-\partial_\lambda\log a_q
=P_{\lambda\sigma}U_q^\sigma$. Hence
$$
 a_q^{-1}(\mathbf D_\lambda\Theta)_{\alpha\beta}
 =\partial_\lambda P_{\alpha\beta}
 -U_q^\sigma(P_{\lambda\sigma}P_{\alpha\beta}
 +P_{\lambda\alpha}P_{\sigma\beta}
 +P_{\lambda\beta}P_{\alpha\sigma}).
$$
This is fully symmetric. Its trace for $\mathbf D\Theta$
vanishes in any two indices since metric compatibility gives
$H_q^{\alpha\beta}(\mathbf D_\lambda\Theta)_{\alpha\beta}
=\partial_\lambda(\operatorname{tr}_{\mathbf g}\Theta)=0$
by the exact equation. For fixed $b$, set $w_a=\Theta(e_a,e_b)$ and
$M_{ca,b}=\Theta(\mathbf D_{e_c}e_a,e_b)+\Theta(e_a,\mathbf D_{e_c}e_b)$.
The other term of $e_c w_a$ is $(\mathbf D_{e_c}\Theta)(e_a,e_b)$,
so
$$
 \mathcal S=(m^{ca}e_c w_a,\ e_c w_a-e_a w_c)
 =\left(-M_{00,b}+\sum_{i=1}^3 M_{ii,b},\,
                        M_{ca,b}-M_{ac,b}\right).                  \tag{T6}
$$
For example the difference of the first slots is
$\Theta([e_c,e_a],e_b)$ by torsion freeness.
For $Y=\varrho_q Z_0$ one has
$$
 \varrho_q^{-1}\mathbf D_\alpha Y=
 \partial_\alpha Z_0+ U_q(\partial_\alpha q)(Z_0)
                   +(\partial_\alpha q)(U_q) Z_0 .
$$
A multiplier estimate on the deformation tensor sees only
the symmetric part after lowering the vector index. It cannot
bound an arbitrary skew part. The frame controls every entry
here, also on any constant seed vector by linearity.

Use either $\mathcal S$ or $\varrho_q\mathcal S$ as $F_{\rm src}$,
with $dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$,
$n=(-H_q^{00})^{-1/2}$. At step $l$ put $v=s_l$. Use the right
side of (T6) with $e^{(l)}$ and $K_{\alpha,l}=\mathbf D_\alpha^v
e^{(l)}$ contracted against $(e_c^{(l)})^\alpha$.
The connection uses $\partial_t v=\mathsf S_l(A^i(q)\partial_iq)$
since $dv=0$ and the tangent map differentiates the actual cutoff.
Use the algebraic form
$$
 \Theta^{[l]}_{i\cdot}=a_v\partial_i v,\qquad
 \Theta^{[l]}_{0\cdot}=a_v A^i(v)\partial_i v .
$$
This form uses the exact relation as a function of the spatial
rows. At finite $l$ the truncated graph need not be minimal.
For instance [the frame test, §3.2](../tex/frame.tex) has $s_0=0$
with $\partial_t s_0\ne0$ on a time tilt. Using the solved row
in the connection would change it. Using the actual time row
in the form would introduce $\|\partial_t^2 q_j\|_2/M$ in its
differentiated increment. See the pure time test after (T17).
Insert the respective factor $1$ or $\varrho_v$ in $F_l$ now.
With $F_{-1}=0$, the resulting arrays have the structure
$$
 F_l=\mathfrak C(s_l,Y_l)[K_l,\partial_x s_l]                     \tag{T7}
$$
with smooth bilinear coefficients containing all frame factors,
$a_v,A^i(v)$ and the chosen density.

## 3. Scaled derivative of every partial connection

Fix $j$ and $M=\mu_j$. Use
$[V]_{j,r}=\|V\|_r+M^{-1}\sum_{\alpha=0}^3
\|\partial_\alpha V\|_r$ and $[V]^x_{j,r}$ omitting the time
derivative. Suppress $j$ on these norms locally. Products obey
Leibniz with one factor in $[\,\cdot\,]_2$ and the others in
$[\,\cdot\,]_\infty$, or all in $[\,\cdot\,]_\infty$. For
matrices use operator norms to iterate with product constant one.
For $0\le l\le j$ put
$$
 z_l^*=d_l+M^{-1}\Lambda_l,\qquad
 p_l^*=\Lambda_l+M^{-1}\mu_l^{3/2-\delta}E_t B .
$$
By (T3) and (T5),
$[q_l]_\infty\lesssim z_l^*$ using $q_l=s_l-s_{l-1}$,
$[\partial s_l]_\infty+[\partial s_{l-1}]_\infty\lesssim p_l^*$,
and
$$
 \sum_{l\le j}z_l^*\lesssim E_t,\quad
 \max_{l\le j}p_l^*\lesssim\sqrt M B,\quad
 \sum_{l\le j} z_l^*p_l^*\lesssim B^2.                            \tag{T8}
$$
Indeed $\Lambda_l\lesssim\mu_l E_t$ suffices for the first.
For the last, $\sum d_l\Lambda_l\lesssim B^2$. Bound the
remaining terms by
$$
 C B^2\sum_{l\le j}\left(
 \frac{\mu_l}{M}+\frac{E_t\mu_l^{1-\delta}}M
                    +\frac{E_t\mu_l^{2-\delta}}{M^2}\right)
 \lesssim B^2
$$
using $d_l\le B/\sqrt{\mu_l}$ and $\Lambda_l\lesssim\sqrt{\mu_l}B$.

Write $v_-=s_{l-1}$ and use a minus for the previous step.
The unnormalized derivative $D_{\alpha,l}=\mathbf D^{v}_\alpha Y_l$
satisfies the recurrence of Lemma 1,
$$
 \begin{aligned}
 R_l&=I-U_v\otimes q_l,\qquad Y_l=R_l Y_-,\\
 D_{\alpha,l}&=R_l D_{\alpha,-}
 +\left[a_{v_-}^2(H_v q_l)\otimes\partial_\alpha v_-
         -a_v^2(H_v\partial_\alpha v)\otimes q_l\right]Y_- .
 \end{aligned}                                                    \tag{T9}
$$
Here $s_{-1}=0$, $Y_{-1}=I$, $D_{\alpha,-1}=0$.
The scaled norms of smooth functions of $v,v_-$ are bounded
since $[s_l]_\infty\lesssim E_t$. Thus
$[R_l-I]_\infty\lesssim z_l^*$ and consecutive products
of the $R_l$ cost at most $\exp(C\sum_{l\le j}z_l^*)$ in
the scaled norm. This bounds $[Y_l]_\infty$. The bracketed
terms in (T9) cost $C z_l^*p_l^*$. Iterating (T9) gives
$$
 [D_l]_\infty+[K_l]_\infty
 \lesssim \min(B^2,E_t\sqrt M B),\qquad l\le j .                   \tag{T10}
$$
For the second bound use $(\sum z_l^*)\max p_l^*$. For $K_l$
use $G=Y_l^T\mathbf g_v Y_l$, $C(G)=(m^{-1}G)^{-1/2}$,
$$
 K_{\alpha,l}=D_{\alpha,l}C(G)+
 Y_l\,dC_G[D_{\alpha,l}^T\mathbf g_vY_l+Y_l^T\mathbf g_v D_{\alpha,l}]
$$
by metric compatibility. This is linear in $D_{\alpha,l}$ with
smooth coefficients of $(v,Y_l)$. Its derivative acts on
these coefficients or on $D_{\alpha,l}$. The series on a fixed
neighborhood of $I$ for $m^{-1}G$
has uniformly bounded derivatives of the required orders.

## 4. Last increment

Let $r_j=\beta_j=M\|q_j\|_2+\sum_\alpha\|\partial_\alpha q_j\|_2$
for the full norms, $r_j=\alpha_j=M\|q_j\|_2$ for spatial norms.
Write $\Delta_j$ for the difference from $j-1$. In either case
the appropriate scaled norms obey
$$
 [q_j]_2\lesssim r_j/M,\qquad
 [\partial_x q_j]_2\lesssim r_j,\qquad
 [\partial_x s_l]_\infty\lesssim\Lambda_j\quad (l\le j).          \tag{T11}
$$
Spatial Bernstein applies also to $\partial_t q_j$ and
$\partial_t s_l$, with the same spatial support. There is no
replacement of $\|\partial_t q_j\|_2$ by $M\|q_j\|_2$.
Since $\Delta_j Y=-(U_{s_j}\otimes q_j)Y_{j-1}$, every smooth
coefficient $\Psi(s_l,Y_l)$ used above satisfies
$[\Delta_j\Psi]_2\lesssim r_j/M$. Integrate its first differential
along the segment of the arguments. Its scaled norm uses bounded
second differentials and the bounded scaled argument norms.
This accounts for the change of Gram normalization and the
derivative of that change.

Subtract $D_{\alpha,j-1}$ in (T9). In every term put the explicit
$q_j$ in scaled $L^2$. In $R_j-I$ it is paired with $D_{j-1}$,
which uses the second bound in (T10) if $B$ is large.
The two remaining products pair it with
$\partial_\alpha s_{j-1}$ or $\partial_\alpha s_j$. For example
when both derivative indices are time, the differentiated factors
in these products cost for $l=j-1,j$
$$
 M^{-1}\big(\|q_j\|_2\|\partial_t^2s_l\|_\infty+
            \|\partial_t q_j\|_2\|\partial_t s_l\|_\infty\big)
 \lesssim (r_j/M)\sqrt M B .
$$
Use (T5) on the whole cutoff, including the newest block, and
$\|\partial_t q_j\|_2\le\beta_j$ in this full derivative test.
With a spatial outer derivative only, use Bernstein on $q_j$
and $[\partial_\alpha s_l]^x_\infty\lesssim\Lambda_j$.
Changes of coefficients of $D$ in the Gram formula above obey
the identical estimate after using (T10). Therefore
$$
 [\Delta_jD]_2+[\Delta_jK]_2\lesssim (r_j/M)\sqrt M B .            \tag{T12}
$$
Finally telescope $\mathfrak C,K,\partial_x s$ in (T7).
The costs in this order are bounded by
$$
 C r_j\left(\frac{B^2\Lambda_j}M+
              \frac{B\Lambda_j}{\sqrt M}+B^2\right)\lesssim r_j B^2 .
$$
Use both bounds on $\Lambda_j$ from (T3). This proves
$$
 [\Delta_j F_{\rm src}]^x_{j,2}\lesssim B^2\alpha_j,\qquad
 [\Delta_j F_{\rm src}]_{j,2}\lesssim B^2\beta_j                    \tag{T13}
$$
for either density, even at $j=0$. For a fixed smooth graph,
the solved system gives all fixed time derivatives continuously
in every spatial Sobolev norm as in the proof of Lemma 1. Thus
$\beta_j$ decays faster than every power uniformly on $J$, and
$B$ is bounded there. The series converges absolutely through
one derivative in $C(J,L^2)$ by (T13). Formula (T7), convergence
of the frames, and the exact solved row identify the limit with
the indicated source. Higher derivative convergence on that graph
follows by differentiating the products using Lemma 1 and the
smooth slope bounds. These convergence arguments use the higher
norms only on a fixed graph. No annular support of $\Delta_j F$
was used.

## 5. Separate experiment on the optimal mixed power

Put $E_{>j}^*=\|(f_l)_{l>j}\|_{\ell^2}$,
$B_{>j}=\|(c_l)_{l>j}\|_{\ell^2}$ and
$r=1/(1-2\delta)=1/(2-2\gamma)$.
Use (T2). The spatial tilt is a divergence estimated by the
commutator argument before (T4). For the products in the remaining
terms with at least one input $\le j$, both low inputs cost
$C\Lambda_j^2$ and the mixed pair in either order costs
$CM^{3/2}\Lambda_j\sum_{m'>j}\mu_{m'}^{-\gamma}f_{m'}$.
Together these cost $CE_t M\Lambda_j$. For the two inputs
$j<n\le m'$ of the $\kappa$ term, interpolate on the lower one
by the exact identity
$$
 \mu_n d_n=\mu_n^\gamma d_n^{2\delta}c_n^{1-2\delta}.
$$
Place the upper one in $L^2$ and project. The sum before
multiplication by $|\kappa|$ is bounded by
$$
 \begin{aligned}
 C M^{3/2}\sum_{m'>j} f_{m'}
    \sum_{j<n\le m'}2^{-\gamma(m'-n)}d_n^{2\delta}c_n^{1-2\delta}
 &\lesssim M^{3/2} E_{>j}^*
                (\Lambda_j/M)^{2\delta} B_{>j}^{1-2\delta} .
 \end{aligned}                                                    \tag{T14}
$$
Use Young, Cauchy–Schwarz, Hölder on the two lower sequences,
and $\|(d_n)_{n>j}\|_{\ell^2}\le\sum_{n>j}d_n\le\Lambda_j/M$.

For the cubic in (T2) use $L^2(|L_M(x-y)|\,dy)$ at each
output $x$ on both differentiated factors in the high pair.
The lower derivative costs at most
$C\min(\mu_n d_n,M^{3/2}\mu_n^{-\gamma}f_n)$ using the kernel
in $L^1$ or $L^\infty$. Interpolate with weight
$\theta=2\gamma/(1+\gamma)$ on the first bound. The result is
$C\mu_n^\gamma d_n^\theta(M^{3/2}f_n)^{1-\theta}$.
Use $CM^{3/2}\mu_{m'}^{-\gamma}f_{m'}$ on the upper derivative.
The same kernel $2^{-\gamma(m'-n)}$ and sequence estimates as
in (T14) give a cost
$$
 C\|q\|_\infty M^{3/(1+\gamma)}
       (\Lambda_j/M)^\theta E_t^{2-\theta}
 \lesssim E_t^2\Lambda_j M^{(3-2\gamma)/(1+\gamma)}
 \le E_t^2\Lambda_j M .
$$
Here $\|q\|_\infty\lesssim\min(E_t,\Lambda_j)
\le E_t^\theta\Lambda_j^{1-\theta}$. The last exponent is one
at $\gamma=2/3$. The estimates allow either ordering and arbitrary
bounded coefficients. Multiplying (T14) by $|\kappa|$ gives
the product of $(M\Lambda_j)^{2\delta}$ and the $(1-2\delta)$
power of the extra term below. Weighted arithmetic–geometric
mean proves
$$
 \boxed{\displaystyle
 \|\partial_t^2 s_j\|_\infty\lesssim M\Lambda_j+
 M^{3/2}\big(|\ell_0|M^{-\delta}E_{>j}^*\big)^r B_{>j}.}         \tag{T15}
$$
The exponent $r\delta$ runs from $1/4$ to $1/2$.
At zero time tilt the first term suffices. The refinement
does not enter (T13).

## 6. Exact smooth tests

On the face $t=0$ prescribe $F=0$ and $q_{\rm t}=V$, so $W=S=0$.
To keep the transverse variation, first write the time equation
for general $W$ using the spatial metric $g$ and shift $\beta_{\rm sh}$,
$$
 \begin{aligned}
 g&=I+h\otimes W+W\otimes h+W\otimes W,\qquad
 G_{\rm mix}=(\kappa+V)W+Vh,\qquad \beta_{\rm sh}=g^{-1}G_{\rm mix},\\
 n^2&=1-2\kappa V-V^2+G_{\rm mix}\cdot\beta_{\rm sh},\\
 \partial_t V&=2\beta_{\rm sh}\cdot z+
      (n^2g^{-1}-\beta_{\rm sh}\otimes\beta_{\rm sh}):S .
 \end{aligned}
$$
These formulas follow by block inversion. On the face put
$c_*=1-|h|^2$, $D_*=1-2\kappa V-c_*V^2$.
Then $n^2=D_*$, $\beta_{\rm sh}=Vh$,
$\partial_t V=2Vh\cdot z$,
and differentiation with $\partial_t W=z$ gives
$\partial_t\beta_{\rm sh}=(\kappa+c_*V)z+Vh(h\cdot z)$.
Use also $\partial_t S=\partial_x^2 V$. This yields
$$
 \begin{aligned}
 \partial_t^2 V
 &=D_*\Delta_xV+3V^2(h\cdot\partial_x)^2 V+
     2(\kappa+c_* V)|z|^2+6V(h\cdot z)^2\\
 &=\operatorname{div}_x\big(D_* z+3V^2 h(h\cdot z)\big)
      +4(\kappa+c_*V)|z|^2 .
 \end{aligned}                                                    \tag{T16}
$$
The displayed divergence equals the time component of that
in (T1), by $A^i\partial_tq$ on this face. Thus the last
term is exactly $\mathcal R_{\rm t}$.

Take any admissible $\kappa\ne0$, if present. Let $\psi$ be
real Schwartz with even nonnegative smooth Fourier transform
supported in $1/16<|\xi|<1/8$, $\psi(0)=1$. For $\lambda\ge8M$,
$\eta>0$ small, take
$$
 V=a_0\psi(Mx)\cos(\lambda x^1),\qquad
 a_0=\eta M^{3/2}\lambda^{-1-\gamma}.
$$
The two Fourier bumps have $E_0\simeq E_{>j}^*\simeq\eta$.
Only boundedly many blocks of size $\simeq\lambda$ occur.
Reconstruction and the uniform $L^1$ kernels imply
$\sum_l d_l\simeq a_0$, $\Lambda_j\simeq M a_0$ and
$B=B_{>j}\simeq\sqrt\lambda a_0$. These are compatible
smooth exact data by [the frame module, §3.1](../tex/frame.tex)
with spectral radius $2\lambda$. The argument applies to every
admissible plane since $A^i(0)$ are the same symmetric matrices
and the analytic coefficient bounds are uniform. Its degree $m'$
terms have support $|\xi|\le 2\lambda m'$ and $H^{1+\gamma}$
size at most $E_0\,2^{1-m'}(m')^{-2}e^{2\lambda m'|t|}$.
The series thus converges in every spatial order with
$\sup_J E_t\lesssim\eta$ on either half of
$|t|\le(\log2)/(4\lambda)$. No common lifespan is needed.

The linear, cubic and doubled harmonics in (T16) miss the
output. The mean of each quadratic passes unchanged. At the
origin $\partial_x\psi(0)=0$ and $\Delta_x\psi(0)<0$, so exactly
$$
 \begin{aligned}
 (\mathsf S_j\mathcal R_{\rm t})(0,0)&=2\kappa a_0^2\lambda^2,\\
 \partial_t^2(s_j)_{\rm t}(0,0)
   &=\kappa a_0^2\big(2\lambda^2-M^2\Delta_x\psi(0)\big).
 \end{aligned}                                                    \tag{T17}
$$
With $\lambda=8M$ the isolated remainder attains
$|\kappa| M^{3/2-\delta}E_0 B$. In general let $X_*=|\kappa|\eta
M^{-\delta}$ and $y_*=\lambda/M$. The size of the second line
relative to $M\Lambda_j$ is comparable to $X_* y_*^{1-\gamma}$.
This diverges even at $j=0$ for fixed $\eta,\kappa$ as the
carrier grows. If a pure time tilt is admissible, set $h=0$ and
$j=0$. On the face $q_0=s_0=0$ and $\partial_t q_0=0$ since
$\partial_t q=(0,z)$ has only the high band. Thus $\beta_0=0$
while (T17) gives $\|\partial_t^2q_0\|_2>0$. This refutes an
estimate for the actual second time derivative of that block
by $M\beta_j$ alone.

The second term of (T15) relative to $M\Lambda_j$
is comparable to $X_*^r\sqrt{y_*}$. For $X_*\to0$ take
$y_*=D X_*^{-1/(1-\gamma)}$ with $D$ a large fixed constant.
The two ratios then have sizes $D^{1-\gamma}$ and $\sqrt D$.
Given the constant on the first term, choose $D$ so the first
ratio exceeds twice that constant. A further factor tending to
zero on the extra term along this family would contradict (T17).
This excludes improving the exponent of $M$ at fixed $\eta,\kappa$
or that of $\eta$ at fixed $M,\kappa$ in (T15), and likewise
of $|\kappa|$ if the family admits nonzero time tilts tending
to zero. The same tests work with the full $E_t,B$ instead of tails.

For the first term take $V=\eta M^{-\delta}\psi(Mx)$ alone
on any admissible plane. The high tails vanish, and
$\Lambda_j\lesssim\eta M^{1-\delta}$ by the fixed number of
active blocks. All terms of (T16) pass the cutoff. The value
at zero is $D_*(0)\eta M^{2-\delta}\Delta_x\psi(0)
+O(\eta^3 M^{2-3\delta})$, attaining the order $M\Lambda_j$.
These tests concern only the cutoff inequalities on given graphs.

## Version checks and scope

I derived (T1)–(T5), the recurrence estimates in scaled norms
and the mixed exponents from the frame definitions, then compared
the local calculations below. The direct shift calculation (T16)
checks the sign at mixed tilt. Equations (T14)–(T15) use sequence
interpolation in place of a threshold split. The full bounds agree
with the earlier exponents. No external paper estimate enters.
Separate referee review of this note is pending. Translations,
reconstruction, evolution and any unrestricted endpoint claim
lie outside these estimates.

| Local file | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L14.md) | (L14.1), (L14.2) | B1DC47916EF9 |
| [Conventions](../notes/notation.md) | Physical and normalized slopes, spatial blocks | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | eq:frame-solved, lem:frame, eq:frame-recurrence, eq:frame-normalization, §§3.1–3.2 | B24472725A08 |
| [Frame verdict](L13-04-result.md) | (1) | AB4A1953D3EB |
| [Frame review](L13-03-audit.md) | Exact tests, final tilt calculation | 80D4CE9BA6A0 |
| [Source comparison](L0-04-result.md) | (1)–(6) | D3AA92EC7352 |
| [Energy comparison](L0-02-energy.md) | (E5)–(E11), (E14)–(E17) | 69B891CCC577 |
| [Independent check](L0-03-audit.md) | §§1–2 | E27559661998 |
| [Jet comparison](L3-01-jets.md) | (J2), (J11)–(J13) and §5 | 382B28970234 |
| [Weighted connection](../../notes/energy.md) | F0 identity | A666B27E3CDD |
