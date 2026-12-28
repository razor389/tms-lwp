# L2-01 · The projected chord in the graph frame

24 December 2026 · [Card](L2.md) · [Conventions](../notes/notation.md)
· [Frame](L0-01-geometry.md)

**Result.** (L2.2) holds for all four columns, both time directions
and every $j\ge0$, including the ball. For $r=\mu_j^{-1}<|J|$ the
profiles in L2.B have support strictly inside the input time faces.
Their masses and first derivatives satisfy (A10)–(A11) below.
These statements require no upper bound on $\mathcal I(J)$.

Use a given smooth exact minimal graph in $y=C_pX$, renamed $(t,x)$,
with $|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$,
$J$ closed, $0<|J|\le1$, $2/3\le\gamma\le3/4$ and
$E=\sup_J\|q(t)\|_{H^{1+\gamma}}\le\varepsilon$. Put
$\delta_p=E(|p|+E)$. The constants and smallness threshold are
uniform in this range, in the plane family, higher norms, time faces,
interval lengths and frequency levels. They may depend on $A_1,q_1$,
the spatial cutoff and, for the profile estimates, the fixed profiles.
Constants for $|h|\le C_0r$ may also depend on $C_0$. Use Euclidean
component norms and their induced operator norms for matrices.

## Frame and volume

In $\bar m=m+dz^2$ let $Z_{\rm ht}=(0,1)$ be the vertical vector and
write the immersion and the slope-$v$ tangent map as
$$
 \mathcal X(Y)=(C_p^{-1}Y,c_0+\ell(Y)+F(Y)),\qquad
 \mathcal E_v h=(C_p^{-1}h,(\ell+v)(h)).
$$
The upward unit normal is $\nu_v=a_v(-m^{-1}(p+C_p^Tv),1)$.
Thus $\mathcal E_v^T\bar m\mathcal E_v=\mathbf g_v$ and
$Z_{\rm ht}=\mathcal E_v U_v+a_v\nu_v$ by taking tangent and normal
pairings. Use $T=-n H_q\,dt$, $n^{-2}=-H_q^{00}$,
$\partial_t=nT+\beta_{\rm sh}$, and an oriented orthonormal frame
with $dt(e_0)>0$, $\det e>0$ and $e^T\mathbf g e=m$.
Only $e_0$ is timelike. It can differ from $T$. The chart preserves
the physical time slices and their order. Integration uses
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$, also
$nb\,dt\,d\mu_\gamma\,du$ on regular optical levels with
$L'=\mathbf g^{-1}du$, $b^{-1}=-T(u)$, $L=bL'=T+N$.
The calculation below uses no null hypersurface integration.

For $s_k=\mathsf S_k q$, $Y_{-1}=I_4$, $s_{-1}=0$ use
$$
 \begin{aligned}
 Y_k&=(I_4-U_{s_k}\otimes q_k)Y_{k-1},&
 V_k&=\mathcal E_{s_k}Y_k,&
 G_k&=V_k^T\bar m V_k,\\
 C_k&=(m^{-1}G_k)^{-1/2},&
 e^{(k)}&=Y_k C_k,&
 \mathcal B_k&=V_k C_k,\qquad \mathcal B=\mathcal E_q e .
 \end{aligned}
$$
The inverse square root uses the branch at $I_4$. The limiting
frames are those of [L0-01, (G6)–(G10)](L0-01-geometry.md).
Writing $\eta_k=q_kY_{k-1}$ as a row, one has
$$
 V_k-V_{k-1}=a_{s_k}\nu_{s_k}\otimes \eta_k,\qquad
 G_k-G_{k-1}=-a_{s_k}^2 \eta_k^T \eta_k .                   \tag{A1}
$$
Indeed $\mathcal E_{s_{k-1}}=\mathcal E_{s_k}-Z_{\rm ht}\otimes q_k$.
The subtracted normal in $V_{k-1}=V_k-a_{s_k}\nu_{s_k}\otimes \eta_k$
is spacelike and orthogonal to $V_k$. In particular
$|C_k-C_{k-1}|\lesssim |q_k|^2$ since the branch is smooth there.

On each slice write $d_k=\|q_k\|_\infty$,
$B^2=\sum_{k\ge0}\mu_k d_k^2$. The reviewed bounds from
[L0-04, (1)–(2)](L0-04-result.md) give
$$
 \begin{aligned}
 \sum_k d_k&\lesssim E,&
 \sum_{k>j}d_k&\le\sqrt r B,&
 \|\partial s_j\|_\infty&\lesssim r^{-1/2}B,\\
 \|\mathbf D e\|_\infty+
 \sup_j\|\mathbf D^{s_j}e^{(j)}\|_\infty&\lesssim B^2 .
 \end{aligned}                                                \tag{A2}
$$
For the second estimate use $\sum_{k>j}\mu_k^{-1}=r$.
The third uses $\sum_k\min(\mu_k,\mu_j)d_k\lesssim\sqrt{\mu_j}B$,
including the actual cutoff time derivative $\mathsf S_j\partial_t q$.
It applies to arbitrary time tilt. The first estimate follows from
three-dimensional Bernstein with the summable square weights
$\mu_k^{-2(\gamma-1/2)}$. The one-sided time derivatives at both faces
are included in (A2).

Since $|U_{s_k}|\lesssim |p|+E$, the product bound
$|Y_k|\le\exp(C(|p|+E)\sum_l d_l)$ and telescoping give
$|Y_k-I_4|\lesssim\delta_p$. Equation (A1) gives $|C_k-I_4|\lesssim E^2$.
The determinant of $\mathbf g_q=m+O(\delta_p)$ gives the density bound.
Consequently
$$
 |e^{(k)}-I_4|+|(e^{(k)})^{-1}-I_4|
 +|e-I_4|+|\varrho_q-1|\lesssim\delta_p .                       \tag{A3}
$$

## Simultaneous differentiation

Set $P=(t,x)$, $R=(t',y)$, $h=R-P=(\tau,z)$, $v=s_j(P)$,
$\widehat e=e^{(j)}(P)$, $A=\widehat e^{-1}$ and
$\epsilon_F=F(R)-F(P)-v(h)$. Use the frame components of the
tangential projection at $P$,
$$
 \mathcal C_P=m^{-1}\mathcal B_j(P)^T\bar m,\qquad
 \mathcal C_P\mathcal E_v=A,\quad
 \mathcal C_P\nu_v=0,\quad
 \mathcal C_P Z_{\rm ht}=A U_v .
$$
With $\Delta\mathcal X=\mathcal X(R)-\mathcal X(P)
=\mathcal E_v h+Z_{\rm ht}\epsilon_F$, the definition on the card is
$r\vartheta=\mathcal C_P\Delta\mathcal X=A(h+U_v\epsilon_F)$.
For column $b=0,\ldots,3$, let $\mathscr D_b=e_b^P+e_b^R$,
$v'_b=(\partial_{e_b}s_j)(P)$ and
$K_b=(\mathbf D^{s_j}_{e_b} e^{(j)})(P)$.
The vectors differentiating at both endpoints are the **full** frame.
At a face, the coordinate time partials in these differential operators
are the inward limits, even if the vector itself points out of the slab.

In coordinates differentiation gives
$$
 \begin{aligned}
 r\mathscr D_b\vartheta
 &= A\left[e_b(R)-e_b(P)
     +U_v\big((q(R)-v)e_b(R)-(q(P)-v)e_b(P)\big)\right]\\
 &\quad -A K_b(r\vartheta)+a_v^2 A H_v v'_b\,\epsilon_F .
 \end{aligned}                                                \tag{A4}
$$
Indeed $\partial_{e_b}A=-A K_b A+A(U_v\otimes v'_b)$ by
$\mathbf\Gamma^\sigma_{\alpha\beta}(\mathbf g_{s_j})
=U_{s_j}^\sigma\partial_\alpha(s_j)_\beta$.
Differentiating $\mathbf g_v U_v=\ell+v$ gives
$dU_v[w]=a_v^2 H_v w-w(U_v)U_v$, since
$1-(\ell+v)(U_v)=a_v^2$. The two terms from $U_v\otimes v'_b$
cancel $-U_v v'_b(h)$ and $-v'_b(U_v)U_v\epsilon_F$ before estimation.
Estimating $\partial\widehat e$ by itself would leave
$O((|p|+E)r^{-1/2}B(t))$ after division by $r$. This does not
give the desired quadratic bound.

In the ambient frame the same identity is
$$
 \begin{aligned}
 r\mathscr D_b\vartheta
    &=(e_b\mathcal C)_P\Delta\mathcal X
         +\mathcal C_P(\mathcal B(R)-\mathcal B(P))_b ,\\
 \partial_\alpha\mathcal B_j
    &=\mathcal E_{s_j}\mathbf D^{s_j}_\alpha e^{(j)}
      +a_{s_j}\nu_{s_j}\otimes((\partial_\alpha s_j)e^{(j)}).
 \end{aligned}                                                \tag{A5}
$$
The second identity follows by resolving $Z_{\rm ht}$ in
$\partial_\alpha\mathcal E_{s_j}=Z_{\rm ht}\otimes\partial_\alpha s_j$.
The first term of (A5) equals the second line of (A4).
For the normal part use $\bar m(\nu_v,\Delta\mathcal X)=a_v\epsilon_F$
and $m^{-1}\widehat e^T=A H_v$. For the tangent part use the
$m$-skewness of $A K_b$. All four derivatives and the entire
connection matrix enter.

## The two segments and the two tails

For $|h|\le C_0r$ join $P$ to $(t,y)$ by a straight spatial segment
and then to $R$ at fixed $y$. Let $d\ell_{\rm path}$ be Euclidean
coordinate arclength, $s$ the running time, $I_*=[t,t']_*$ and
$M=\mathcal I(I_*)=\int_{I_*}B(s)^2\,ds$. Define
$S=\sqrt r B(t)+\sqrt M$. By (A2) and Cauchy–Schwarz in time,
$$
 \begin{aligned}
 \int_{\rm path}B(s)^2\,d\ell_{\rm path}
     &=|z|B(t)^2+M\lesssim_{C_0} S^2,\\
 \int_{\rm path}|\partial s_j|\,d\ell_{\rm path}
     &\lesssim r^{-1/2}(|z|B(t)+|\tau|^{1/2}\sqrt M)
       \lesssim_{C_0} S,\\
 |\epsilon_F|&\le
    \int_{\rm path}(|q-s_j|+|s_j-v|)\,d\ell_{\rm path}
        \lesssim_{C_0} r S .
 \end{aligned}                                                \tag{A6}
$$
In the last line the first summand costs at most
$\sqrt r(|z|B(t)+|\tau|^{1/2}\sqrt M)$ and the second uses
$\sup_{\rm path}|s_j-v|\lesssim_{C_0}S$. This works for decreasing
time and when $t=t'$. No estimates for a solution with altered slope
or a localized conservation law are needed.

Since $|\Delta\mathcal X|\lesssim |h|$, the moving projection in
(A5) costs at most
$C_{C_0}(rB(t)^2+r^{-1/2}B(t)rS)\lesssim_{C_0} S^2$.
Along the path $|\mathcal C_P\nu_{s_j}|\lesssim |s_j-v|$ by
smoothness and $\mathcal C_P\nu_v=0$. Integrating the second line
of (A5) with $\mathcal C_P$ fixed gives
$$
 |\mathcal C_P(\mathcal B_j(R)-\mathcal B_j(P))|
 \lesssim\int_{\rm path}
    (B(s)^2+|s_j-v|\,|\partial s_j|)\,d\ell_{\rm path}
 \lesssim_{C_0} S^2 .                                         \tag{A7}
$$

At either endpoint $Y=P,R$, write $t_Y$ for its time and
$D_{\rm tail}(Y)=\sum_{k>j}d_k(t_Y)\le\sqrt r B(t_Y)$.
Decompose each increment as
$(V_k-V_{k-1})C_k+V_{k-1}(C_k-C_{k-1})$. The normal and Gram
identities (A1) give
$$
 \begin{aligned}
 |\mathcal C_P(\mathcal B-\mathcal B_j)(Y)|
 &\lesssim \sum_{k>j}
   \big(|s_k(Y)-v|d_k(t_Y)+d_k(t_Y)^2\big)\\
 &\lesssim (|s_j(Y)-v|+D_{\rm tail}(Y))D_{\rm tail}(Y).
 \end{aligned}                                                \tag{A8}
$$
The first factor uses the projection of $\nu_{s_k(Y)}$ at $P$.
At $P$ this costs $O(rB(t)^2)$ in total. At $R$ it costs
$O_{C_0}(S^2+rB(t')^2)$. The bounds hold for every finite tail
and pass to the limit by L0 convergence. Combining (A5)–(A8) and
dividing by $r$ yields
$$
 |\mathscr D_b\vartheta(P,R)|\lesssim_{C_0}
     B(t)^2+B(t')^2+r^{-1}\int_{I_*} B(s)^2\,ds .              \tag{A9}
$$

## Distortion, supports and kernel masses

In either half of $J$ use the corresponding sign $\iota$ and profiles
of [L2.B](L2.md), taking both signs at the midpoint. Holding $P$
fixed gives
$$
 r\partial_R\vartheta=A\big(I_4+U_v\otimes(q(R)-v)\big),\qquad
 |r\partial_R\vartheta-I_4|\le C\delta_p,\qquad
 |r\vartheta-h|\le C\delta_p |h|.
$$
The derivative estimate follows from (A3) and $|U_v|\lesssim |p|+E$.
Integrate along the straight chord in the coordinate slab for the
last inequality. Choose $\varepsilon$ so that $C\delta_p\le 1/64$.
On the supports of either profile or their first derivatives,
$|\vartheta|\le\sqrt{17}/16$ and
$1/32\le\iota\vartheta^0\le1/16$. Hence $|h|<r/3$ and
$|\tau/r-\vartheta^0|\le1/192$. Both curved and flat supports lie in
$$
 \Omega^\iota_r=\{|h|<r/3,\quad 1/64<\iota\tau/r<1/8\}.
$$
If $r<|J|$, the input time lies at distance at least $r/64$
from the near face and $|J|/2-r/8>3r/8$ from the opposite face.
The same margin calculation works for both signs at the midpoint.
It uses only the normalized physical time coordinate.

Let $W=r^{-4}K(\vartheta)$ for $K=K^\iota$ or $K_*^\iota$,
$W^0=r^{-4}K(h/r)$ and $m_W(P)=\int W(P,R)\,dV_{\mathbf g}(R)$.
By the support bound, smoothness, (A3) and the distortion estimate,
$$
 \begin{aligned}
 |\varrho_q(R)W-W^0|
   &\lesssim \delta_p r^{-4}\mathbf1_{\Omega^\iota_r}(h),\\
 m_Z&=O(\delta_p),\qquad m_{Z_*}=1+O(\delta_p),\qquad
 \alpha=m_Z/m_{Z_*}=O(\delta_p).
 \end{aligned}                                               \tag{A10}
$$
Indeed $dt'\,dy$ gives volume $O(r^4)$, and the flat integrals
are zero and one since $\int\psi=0$ and $\int g_*=\int\zeta=1$.
Decrease $\varepsilon$ to ensure $m_{Z_*}\ge1/2$. The corrected
kernel in coordinate measure differs from $r^{-4}K^\iota(h/r)$
by the same pointwise error with integral exactly zero.

The scalar adjoint in graph volume is
$e_b^*=-e_b-\operatorname{div}_{\mathbf g}e_b$ on the input support.
Here $\operatorname{div}_{\mathbf g}e_b
=\varrho_q^{-1}\partial_\alpha(\varrho_q e_b^\alpha)
=\mathrm{tr}(\mathbf D e_b)$, bounded by $CB(t')^2$ from (A2).
Integration by parts in all four input variables thus gives
$$
 \begin{aligned}
 e_b^P m_W(P)
   &=\int \big(\mathscr D_b W+W\operatorname{div}_{\mathbf g}e_b(R)\big)
                   \,dV_{\mathbf g}(R),\\
 |e_b^P m_Z|+|e_b^P m_{Z_*}|+|e_b^P\alpha|
   &\lesssim B(t)^2+\frac1r
      \int_{J\cap[t-r/8,t+r/8]} B(s)^2\,ds .
 \end{aligned}                                               \tag{A11}
$$
Indeed (A9) bounds $|\mathscr D_bW|$ by $C r^{-4}$ times the right
side of (A9) on $\Omega^\iota_r$. Integration in space costs $O(r^3)$.
The segment in (A9) lies inside the displayed time window and
integration over the allowed $\tau$ costs $O(r)$. The quotient rule
and (A10) prove the last bound. These operations also give the
one-sided output derivatives at the endpoints of each closed half.
The right side has $L^1_t(J)$ norm at most
$(1+1/4)\mathcal I(J)$ by Fubini, before the implicit constant.
No supremum over the displacement was moved inside an integral
of translated fields. For $W=Z-\alpha Z_*$ the first line of
(A11) is zero since $m_W=0$. This is the scalar cancellation
needed in (L2.3).

## Plane and null wave checks

On every admissible plane $q=0$ one has $e=I_4$, $\varrho_q=1$,
$r\vartheta=h$ and $\mathscr D_b\vartheta=0$. For
$u=x\cdot\omega-t$, $|\omega|=1$, the normalized chart gives
$n=b=1$ and $L'=L=\partial_t+\omega\cdot\partial_x$.

For a nontrivial jet on a tilted plane use $F=f(u)$, $\xi=du$,
$\lambda=f'(u)$ with $f''(u)\ne0$. Take a smooth bounded slope
small enough for the graph and all cutoffs, and write
$$
 \sharp=m^{-1},\qquad a_*=Q_p^{-1/2},\qquad
 c=\ell(\xi^\sharp),\quad d(\lambda)=1+c\lambda,\quad
 \sigma(\lambda)=\lambda/d(\lambda).
$$
This is a test of the identities only, since a nonzero plane wave
has infinite transverse $L^2$ norm. For $q=\lambda\xi$,
$\mathbf g_q\xi^\sharp=d(\lambda)\xi$ and
$\nu_q=\nu_0-a_*\sigma(\lambda)\mathcal E_0\xi^\sharp$.
The normal formula follows by pairing with $\mathcal E_q$ and
checking unit length. Its vertical component is $a_*/d(\lambda)$.
Thus $\Theta=(a_*/d(\lambda))f''\xi\otimes\xi$ is trace free,
$L'=\xi^\sharp/d(\lambda)$, $b^{-1}=n/d(\lambda)$ and
$L=\xi^\sharp/n$. In particular $\mathbf{Ric}_{LL}=0$ here.

Each partial slope $s_k=\lambda_k\xi$ stays in this family. Use
$\sigma_k=\sigma(\lambda_k)$, $\sigma_{-1}=0$,
$\Xi_k=\sum_{i=0}^k(\sigma_i-\sigma_{i-1})^2$.
Since $\bar m(\nu_{s_k},\mathcal E_0)=-a_*\sigma_k\xi$,
$\bar m(\nu_{s_k},\nu_0)=1$ and
$\bar m(\nu_{s_k},\mathcal E_0\xi^\sharp)=0$, successive ambient
projections give
$$
 V_k=\mathcal E_0+
 \left(a_*\sigma_k\nu_0-\tfrac12a_*^2(\sigma_k^2+\Xi_k)
                     \mathcal E_0\xi^\sharp\right)\otimes\xi .
$$
Indeed the increment is $a_*(\sigma_k-\sigma_{k-1})
\nu_{s_k}\otimes\xi$. The Gram matrix of $V_k$ is
$G_k=m-a_*^2\Xi_k\xi\otimes\xi$. Since
$(\xi^\sharp\otimes\xi)^2=0$, multiplication by $C_k$
deletes $\Xi_k$ from the displayed formula. The resulting frame is
$$
 e^{(k)}=I_4-\left(\sigma_k\ell^\sharp+
                \tfrac12a_*^2\sigma_k^2\xi^\sharp\right)\otimes\xi,
 \qquad \partial_\alpha\mathcal B_k
     =a_*(\partial_\alpha\sigma_k)\nu_{s_k}\otimes\xi .
$$
For the limiting frame take $\sigma=\sigma(\lambda)$.
Write $\Delta F=F(R)-F(P)$ and evaluate $\sigma_j$ at $P$.
Pairing the chord $\mathcal E_0 h+Z_{\rm ht}\Delta F$
against $\mathcal B_j(P)$ gives
$$
 r\vartheta=h+\ell^\sharp\Delta F+
   a_*^2\xi^\sharp\left[\sigma_j\Delta F-
             \tfrac12\sigma_j^2(\xi(h)+c\Delta F)\right].
$$
Here $\xi e=\xi/d(\lambda)$, so
$\mathscr D_b\Delta F=(\sigma(R)-\sigma(P))\xi_b$ and
$\mathscr D_b(\xi(h)+c\Delta F)=0$. Differentiating yields
$$
 r\mathscr D_b\vartheta=a_*^2\xi_b\xi^\sharp
 \left[
   \frac{\lambda_j'(u(P))\,\epsilon_F}
             {d(\lambda(P))\,d(\lambda_j(P))^3}
   -\frac{(\sigma(R)-\sigma_j)^2-(\sigma(P)-\sigma_j)^2}{2}
 \right].                                                     \tag{A12}
$$
The first term has the moving-normal sign in (A4). The two squares
also follow directly by contracting
$\mathcal C_P\mathcal B(Y)=I_4-\tfrac12a_*^2
(\sigma(Y)-\sigma_j)^2\xi^\sharp\otimes\xi$ at $Y=P,R$.

An exact rational check used $p=(1,3/4,0,0)$,
$\omega=(1,2,2)/3$, $\ell=(16/15,3/5,0,0)$,
$h=(1/23,2/11,3/17,-1/5)$ and $\Delta F=7/141$.
The first inverse chart column is $(5/3,-4/5,0,0)$.
Projecting in the ambient metric for the two lists of partial slopes
$(1/19,-2/21,1/12)$ and $(5/32,3/40,-2/37)$ reproduced the six
normalized frames, eighteen cross projections and six chord and
normal derivative pairings. This tests the algebra on sample slopes.

## Scope and sources

The next estimate beyond this calculation is the integrated
$\mathcal L G_b^\iota$ bound of (L2.3). It requires the fixed-shift
field and source differences. The current comparison is a separate step.
No propagation, spacetime or Cauchy estimate is inferred here.

The local inputs below are identified by SHA-256 prefixes.

| File | Locator | Version |
|---|---|---|
| [L2](L2.md) | Hypotheses, A, B and profiles | 585378C78709 |
| [Local conventions](../notes/notation.md) | Physical and normalized slopes, frames and signs, spatial blocks | F19C3033D2F3 |
| [Parent conventions](../../notes/notation.md) | Frames and indices, graph, slice, optical functions | CC6E497A2751 |
| [L0 geometry](L0-01-geometry.md) | (G1), (G3)–(G10), Gram normalization | C4F7A45D3F07 |
| [L0 result](L0-04-result.md) | (1)–(2), actual time derivative and cutoff bounds | D3AA92EC7352 |
| [L1 result](L1-04-result.md) | (3) and preceding derivative of $U_v$, checked in (A4) | C6F2E0B6C6CA |
