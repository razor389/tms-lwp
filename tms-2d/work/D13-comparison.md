# D13e · A second route from scalar waves to the graph

22 December 2026 · [Single profile](D13-profile.md) · [Scalar sampling](D10-oneforms.md) · [Signed traces](D05-trace.md)

## 1. The one-form estimate to be recovered

We show how D13d replaces the disk identity and the expansion
in the nine frame entries in both applications. First consider
only a smooth graph on a slab $I$ as in D10a (1).
Fix the output symbol, frequency and grid. For a closed
interval $K\subset I$ and a coordinate one-form $G$ of
the class in D10a §1 put
$$
 E_*=\mathcal E_K(G)=\sup_K\|G\|_2+\int_K\|\mathcal LG(t)\|_2\,dt,
 \quad
 \mathfrak S=\sup_{K,G,\ 0<E_*<\infty}
                  \frac{\mathcal N_K(Q_\lambda G)}{E_*}.
$$
Our aim is D10a (3), a uniform bound on $\mathfrak S$.
The spatial kernel gives the initial finite bound
$C_Q(2+\lambda|I|)^{1/4}$. Use only the coordinate case
of D13d, D08a–c and the scalar estimates obtained in
D05–D07 and D10a §3. In particular there is no graph
energy hypothesis D13a (3) in this part.

Fix $\eta$ and the two profiles of D13d. Partition $K$
at successive masses $\kappa E_*$ of
$\|\mathcal LG(t)\|_2\,dt$, $0<\kappa<1$. There are at most
$1+\kappa^{-1}$ closed pieces $Z$ with disjoint interiors.
Use just one if the source vanishes. Put
$$
 \beta_Z=E_*^{-1}\int_Z\|\mathcal LG(t)\|_2\,dt,\qquad
 \beta_Z\le\kappa,\quad \sum_Z\beta_Z\le1 .
$$
If $r>c_*|Z|$ then the number of grid cells is bounded and
$\mathcal N_Z(Q_\lambda G)\lesssim E_*$ by the spatial
kernel. This includes singletons. On every other piece,
D13d (2) reduces the estimate to $Q_\lambda G_\iota^*$
on $Z^\iota$. By D08c (9),
$$
 \sup_{Z^\iota}\|G_\iota^*\|_2\le C_\eta E_*,
 \qquad
 \|\mathcal L G_\iota^*\|_{L^1_{Z^\iota}L^2_x}
       \le C_\eta(\beta_Z+\delta) E_* . \tag{1}
$$

## 2. The trace for the fixed time profile

For either half let
$$
 Z_\iota^0(t)=\int k(s)P_r^\psi G(t+\iota\eta r s)\,ds .
$$
In this part write $\varepsilon$ for the assumed upper bound
on the slope norm on $I$. At every time in $Z^\iota$,
$$
 \|G_\iota^*(t)- Z_\iota^0(t)\|_2\le C_\eta\varepsilon E_* .
 \tag{2}
$$
Indeed in the unprojected comparison with the flat profile
one can pay $O_\eta(\varepsilon)$ in the kernel by D08a §5
and D08b (7), including the density and both frames.
The normalized mass correction in D08c (4) is smaller.
Take the $L^2$ norm at fixed displacement and integrate.
Only the slice estimate is required here.

Let $\Pi$ be the sharp projection on
$a_0\lambda\le|\xi|\le A_0\lambda$, $0<a_0<1<A_0$,
and $\mathsf P^\perp(\xi)=I_2-\xi\xi^T/|\xi|^2$ away from
zero. By D12c §1,
$|m_\psi(\zeta)|\lesssim\min(|\zeta|^2,|\zeta|^{-2})$.
Consequently
$$
\begin{aligned}
 \|(1-\Pi)Z_\iota^0(t)\|_2&\lesssim (a_0^2+A_0^{-2})E_*,\\
 \|\mathsf P^\perp (Z_\iota^0)_{\rm sp}(t)\|_2
 &\lesssim r\int |k(s)|\|(dG)_{12}(t+\iota\eta r s)\|_2\,ds
       \lesssim_\eta\beta_Z E_* .
\end{aligned} \tag{3}
$$
For the second line resolve the two spatial entries parallel
and perpendicular to $\xi\ne0$. Then
$|\mathsf P^\perp(\xi)\widehat G_{\rm sp}|=
|\widehat{(dG)_{12}}|/|\xi|$ and
$\sup_{\xi\ne0}|m_\psi(r\xi)|/|\xi|\lesssim r$.
The time substitution removes any null exceptional set.
The integral is defined on both faces by slice continuity.
The constants in (2)–(3) are independent of the band.

At any $s_1\in Z^\iota$ put $H=G_\iota^*(s_1)$ and take
$w_1=\Pi H_0$,
$\widehat w_0=-i\mathbf1_{\rm band}|\xi|^{-2}\xi^i\widehat H_i$.
Equations (2)–(3) give
$$
 \|H-(w_1,\partial_xw_0)\|_2
  \le C_\eta(\varepsilon+\beta_Z+a_0^2+A_0^{-2})E_* . \tag{4}
$$
In particular all frequencies below the band, including
the ball, have been accounted for.

## 3. The scalar comparison and the finite supremum

Apply D05b (5)–(6) to these band data.
Take a real radial smooth annular scalar cutoff
equal to one on the band, and the two phases
$\pm|\xi|\widetilde u(t,x,\pm\xi/|\xi|)$ on the original $I$.
Write $\psi_f$ for the scalar operator there,
$\mathcal A_t f=(\lambda\psi_f,i\partial_t\psi_f)(t)$ and
$D_0=\operatorname{diag}(1,|D_x|/\lambda)$ on the band.
Use
$$
 f=\mathcal A_{s_1}^*(2D_0^2)^{-1}(\lambda w_0,iw_1).
$$
The two flat time rows have opposite signs. Their paired
matrix on the band sends the inverse data to
$(\lambda w_0,iw_1,\partial_xw_0)$, including the spatial
rows, by D05b (5). With $C_{\rm band}$ also allowed to
depend on the fixed profiles, D05b §§4–5, D06c (7) and D10a (9)
give
$$
\begin{aligned}
 \|f\|_2+\mathcal N_I(d\psi_f)&\le C_{\rm band} E_*,\\
 \|d\psi_f(s_1)-(w_1,\partial_x w_0)\|_2
      +\|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
 &\le C_{\rm band}(\varepsilon+\delta)E_* .
\end{aligned} \tag{5}
$$
The factor $\lambda\|w_0\|_2\lesssim_\eta a_0^{-1}E_*$
has gone into this constant. The scalar grid estimate D10a (9)
uses only D07c and duality at finitely many points.
No trace inverses are composed across the pieces.

The residual $R=G_\iota^*-d\psi_f$ has derivative list
$\mathcal L G_\iota^*-(\square_{\mathbf g}\psi_f,0)$ by
exactness. It belongs to the same one-form class by the
fixed profile and the compact scalar frequency support.
Indeed D05b §5 gives the gradient slice bounds, and
differentiation through order two under the scalar integral
is justified locally by smoothness and compact support.
Use the current D08c (1) in both time
directions from $s_1$ and (1), (4)–(5) here. This gives
$$
 \mathcal E_{Z^\iota}(R)
 \le\big(C_\eta(\beta_Z+a_0^2+A_0^{-2})
                   +C_{\rm band}(\varepsilon+\delta)\big)E_* .
$$
Use the finite supremum for $Q_\lambda R$ and the bounded
spatial kernel on $d\psi_f$. D13d (2), already absorbed
on $Z$, therefore gives
$$
 \frac{\mathcal N_Z(Q_\lambda G)}{E_*}
 \le C_{\rm band}+
  \big(C_\eta(\beta_Z+a_0^2+A_0^{-2})
             +C_{\rm band}(\varepsilon+\delta)\big)\mathfrak S .
$$
Constants include the two halves and the short pieces.
In the $\ell^4$ sum over $Z$ use
$\sum_Z\beta_Z^4\le\kappa^3$. The coefficient of
$\mathfrak S$ after taking the supremum is at most
$$
 C_\eta\kappa^{3/4}+
 (1+\kappa^{-1})^{1/4}
   \big(C_\eta(a_0^2+A_0^{-2})+
                       C_{\rm band}(\varepsilon+\delta)\big).
$$
With $\eta$ fixed choose $\kappa$ small, then the band
wide, then $\varepsilon,\delta$ small, putting each of
the three costs below $1/6$. This proves D10a (3).
In this order the coefficient in the local absorption of
D13d never acquires a factor $(1+\kappa^{-1})^{1/4}$.

## 4. Return to the graph columns

Use D13d (2) in the frame case with $Z=I$,
$Q_\lambda=P_j$ and $D=\mathfrak d_j$. The fixed-profile
bound D13b (1) and the coordinate estimate just proved
give
$$
 \mathcal N_{I^\iota}(P_j G_\iota^*)
       \lesssim_\eta (1+\mathcal I(I))\mathfrak d_j .
$$
The other terms in D13d (2) cost at most
$C_\eta(E\lambda^{-1/6}+\mathcal I(I))\mathfrak d_j$.
This proves the desired bound for $P_j w$ on long intervals.
D13a §3 supplies the short intervals and the coordinate
products. Thus D13a (6) follows again, using D13b §1 alone
from the first recovery argument. Both proofs then use
the same interval count and continuity argument of D13c.
