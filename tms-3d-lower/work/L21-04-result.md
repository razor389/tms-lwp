# L21-04 · The corrected phase on a graph slice

25 December 2026 · [Question](L21.md) · [Manuscript](../tex/fixedtime.tex)
· [Offline copy](../review/2026-12-25-fixedtime.html)
· [Frequency divergence](L21-01-fixed.md) · [Spatial multiplier](L21-02-sharp.md)
· [Fresh audit](L21-03-audit.md)

**Verdict.** All three operator estimates (L21.1)–(L21.2)
hold with nine amplitude derivatives and ten profile derivatives.
The signed principal defect has the sharper bound in (2) below.
The positive Taylor majorant at order 18 can fail the desired
rate on exact graphs. A separate exact family defeats a
discontinuous comparison multiplier even on the projected band.

## Scope and signs

Use [the fixed chart](../notes/notation.md), $|p|\le A_1$,
$Q_p\ge q_1>0$, and a smooth exact graph $q=dF\in C(J,H^\infty)$
on a closed interval $0<|J|\le1$. Write $2/3\le\gamma\le3/4$,
$E=\sup_J\|q\|_{H^{1+\gamma}}$. For a closed $I\subseteq J$
of length $d>0$, dyadic $1\le M=2^k\le\lambda=2^j$,
$\lambda\ge2$, use
$$
 \begin{aligned}
 A&=\mathsf S_k F,\quad v=dA,\quad h=F-A,\quad
 \Lambda=\sum_{l\ge0}\min(M,\mu_l)\|P_lq\|_\infty,\qquad
 \mathcal J=\int_I\Lambda^2/M\,dt,\\
 D&=\sqrt{Md\mathcal J},\qquad P_M=1+Md,\qquad M P_M\le C_0\lambda .
 \end{aligned}                                                     \tag{1}
$$
Take $E,D$ small. There is no upper bound on $\lambda/M$
or smallness hypothesis on $(\lambda/M)\mathcal J$.
With positive norms in $dt,dx$ all bounds are uniform on
the indicated ranges including both signs and faces, the ball
$M=1$ and higher norms. Constants allow the plane bounds,
$C_0$, fixed cutoffs, annuli and derivative orders. The common
anchor $d\Lambda(t_*)^2\le2M\mathcal J$ and original constants
are retained on restrictions. Put $K=\Lambda(t_*)+M\mathcal J$,
$R=\Lambda+K$.

Use $V=L'_v=H_vdu$ for the future optical function
of [L20](../tex/rays.tex), $b_v^{-1}=-T_vu$, $L_v=b_v V=T_v+N_v$,
$c=(\ell+v)(V)$ and $S=(\mathbf D^v)^2u$. The corrected function
$\widetilde u=u+h c$ satisfies
$$
 \begin{aligned}
 H_q(d\widetilde u,d\widetilde u)
  &=-a_q^2(Vh)^2+2h(a_v^2\partial^2A(V,V)-(Vh)dc(U_q))
                        +h^2H_q(dc,dc),\\
 \square_{\mathbf g_q}\widetilde u
  &=H_q^{\alpha\beta}(S_{\alpha\beta}
    +2\partial_\alpha h\,\partial_\beta c+h\partial_{\alpha\beta}c),\\
 |H_q(d\widetilde u,d\widetilde u)|&\lesssim\Lambda^2/M^2,\qquad
 |\square_{\mathbf g_q}\widetilde u|
     \lesssim K+\Lambda R/M+E^6\Lambda/M .
 \end{aligned}                                                     \tag{2}
$$

Indeed the coarse ambient vector is the full tangent of $V$
minus the upward vertical vector times $Vh$. Its normal
component is $-a_q Vh$, its tangent in coordinates
$H_q(du+c\,dh)=V-(Vh)U_q$. Contract before estimating.
The [audit, §1](L21-03-audit.md) uses $S(V,\cdot)=0$ to
obtain $dc(V)=a_v^2\partial^2 A(V,V)$, including after scaled
label derivatives of the identity. This removes $K$ from the
principal cost since $R/M\lesssim1$. The wave row uses
$\partial^2 u=S+c\,\partial^2 A$ and harmonicity of $F$.
The exceptional time term is retained. Both defects vanish
in the affine and local parallel tests, including a tilt
as checked in [the first derivation](L21-01-fixed.md).

## Main argument

Use $(\Psi,C)=\epsilon|\xi|(u,c)(t,x,\epsilon\xi/|\xi|)$ and
$\Phi_s=x\cdot\xi+s(\Psi+hC-x\cdot\xi)$, $0\le s\le1$.
For unitary Fourier normalization let
$\tau=(2\pi)^{-3/2}\|(M+|\zeta|)\widehat h\|_1
\lesssim EM^{1/2-\gamma}$ by the tail support,
$z_x=Mh(x)/\tau$ or zero if $\tau=0$.
For the [operators of the card](L21.md) with phase $\Phi_s$,
$$
 \|T_s[\sigma]\|_{L^2_\xi\to L^2_x}\lesssim[\sigma]_9,\quad
 \|\mathcal K_s[B]\|_{L^2_y\to L^2_x}\lesssim[B]_9,\quad
 \|\mathcal K_s[G(\xi/\lambda)]-G(D_x/\lambda)\|_{2\to2}
       \lesssim(D+\tau)\|G\|_{C^{10}} .                           \tag{3}
$$
The amplitudes and profile are smooth on fixed annuli in
$\xi/\lambda$. Use total order in $M^{-1}\partial_{x,y}$,
$M\partial_\xi,\partial_z,\partial_w$ before substitution
of $z_x,z_y$, $|z|,|w|\le2$.

Let angle brackets average along the spatial chord from
$y$ to $x$, and write
$$
 p_c=\langle\partial_x\Psi-\xi\rangle
      +h(y)\langle\partial_x C\rangle
      +\langle\partial_xh\rangle C(x,\xi),\qquad \Xi_s=\xi+s p_c .
$$
The phase difference equals $(x-y)\cdot\Xi_s$.
The mixed derivative of $\Psi$ differs from identity by $O(D)$
and $\partial_\xi C$ costs $O(1)$ with the remaining scaled
derivatives by L20. Thus $\partial_\xi p_c$ is small.
The contraction extends across zero by homogeneity.
For $A_s=\partial_\xi\Xi_s$, $J_s=\det A_s$ and
$B_s=\operatorname{adj}(A_s)p_c$, the cofactor divergence gives
$$
 \partial_s(e^{\mathrm i(x-y)\cdot\Xi_s}J_s)
   =\operatorname{div}_\xi(e^{\mathrm i(x-y)\cdot\Xi_s}B_s).
                                                                    \tag{4}
$$
Every determinant here is affine in $\langle\partial_x h\rangle$,
since all column increments are multiples of that vector.
Integrating (4) moves one derivative onto the multiplier.
This is the sole profile derivative beyond the amplitude norm.

* On one cube of side $M^{-1}$ start with
  $W=(1+|\xi|^2/\lambda^2)^{-2}$. The column with weight
  $\sqrt W$ has squared Hilbert–Schmidt norm
  $(\lambda/M)^3/(8\pi)$. Use (4) on truncated annuli,
  since $L^3 W(L)\to0$ at zero and infinity.
  Four spatial derivatives give a summable Fourier series
  for each coarse factor on the cube. On the chord each
  mode splits into two modulations, and the Fourier integral
  for $\langle\partial_x h\rangle$ does so at cost $\tau$.
  Both $J_s-1$ and $\partial_\xi W\cdot B_s/W$ thus cost
  $C(D+\tau)$ as sums of separated products. The supremum
  $H$ of the squared column norms satisfies
  $H\le1+C(D+\tau)H$, so $H\le2$.
* Between separated cubes integrate four times in frequency
  before substituting the heights. The eight box variables
  split into four per endpoint. Parseval with five derivatives
  gives the square sum of coefficients with weight
  $\langle a,b\rangle^{10}$ uniformly in frequency.
  Apply Cauchy–Schwarz in modes at fixed frequency,
  $\langle a,b\rangle^{-10}\le\langle a\rangle^{-5}\langle b\rangle^{-5}$,
  then Cauchy–Schwarz in frequency on the local adjoints.
  The two weights sum in dimension four and the cube decay
  $\langle i-l\rangle^{-4}$ sums in dimension three.
  Exhaustion proves the paired estimate and then the column
  estimate. Applying (4) to the smooth profile proves (3)
  by the affine dependence and the same chord modulations.

## Independent checks and failures

[The second proof (8)–(10)](L21-02-sharp.md) shows that
multiplication of a bounded operator's locally bounded kernel
by $e^{\mathrm i a\cdot\langle\partial_x h\rangle}-1$ costs at most
$C(|a|\tau+|a|^2\tau E M^{1/2-\gamma})$ times its norm.
After the linear term, take Fourier transform in $Mx$ alone.
The homogeneous orders $1,5/3$ give the square-integrable
inverse weight $(|\eta|^2+|\eta|^{10/3})^{-1/2}$.
The second difference of the remainder uses
$\|\Delta_z U\|_4^2\le3\|U\|_\infty\|\Delta_z^2 U\|_2$
by summation by parts for real $U$.
This gives the comparison separately with 21 profile
derivatives, and a bound $C_{G,r}\tau^r$ for the actual
Taylor remainder of each fixed order $r\ge1$.

In the absolute approach, for a kernel remainder of order $r$
the Schur cost takes the form $C_{G,r}\tau^r P_M^a$.
Five directional integrations at scale $\lambda/P_M$ give
$a=3$. Taking the better of two separate bounds, directional
and radial, gives $a=5/2$ by splitting the scaled radial
distance at $P_M^{1/4}$. Two radial integrations after the
directional ones retain both decays and give $a=2$.
At $\gamma=2/3$ this gives the following first sufficient orders.

| Cost | Uniform smallness | Retain $\tau$ |
|---|---:|---:|
| Directional | 18 | 19 |
| Better separate estimate | 15 | 16 |
| Coupled | 12 | 13 |

Indeed the power after retaining $\tau$ is $a-(r-1)/6$.
At $r=18$, $a=3$, the claimed inequality
$\tau^{18}P_M^3\lesssim D+\tau$ fails even under the additional
small wave budget. The [chirped data and degree series (16)](L21-01-fixed.md)
and [translated frequency cells in the review](L21-03-audit.md)
give exact solutions for $I=[0,1]$, $\lambda\asymp M^2$,
$E\lesssim\alpha$, $\tau(0)\simeq\alpha M^{-1/6}$ and
$D\lesssim M e^{-5M}$. The ratio grows like
$\alpha^{17}M^{1/6}$ at fixed small amplitude. This tests
the scalar majorant only.

In contrast, on a short exact graph with $M=1$ the two-sine
example of [Section 3](../tex/fixedtime.tex) gives a common
launch diffeomorphism for both signs. Its derivative expands
the first direction. For a sharp annular projection $\Pi$,
a packet just inside the inner edge moves outside under the
adjoint pullback. Thus the compressed sharp comparison error
has norm at least $1-o(1)$, and the two sharp columns have no
uniform projected right inverse there. The outer edge gives
a separate uncompressed test. Sharp data projection with a
wider smooth plateau is allowed. For the value column alone
the projected Gram inverse and the complementary error follow
from (3) by a Neumann series. Uniformity under iteration over
changing families would require an additional estimate.

## First subsequent test

For the smooth two-sign scalar wave with
$\mathcal A_t f=(\lambda\psi_f,\mathrm i\partial_t\psi_f)$,
$\mathcal B_t f=(\mathcal A_t f,\partial_x\psi_f)$,
[L22](L22.md) starts with
$$
 \sup_I\|\mathcal B_t\mathcal A_t^*-\mathcal M(D_x/\lambda)\|_{2\to2}
      \stackrel{?}{\lesssim}_\vartheta E+D ,
 \qquad
 \mathcal M(\zeta)=2\vartheta(\zeta)^2
   \begin{pmatrix}1&0\\0&|\zeta|^2\\\mathrm i\zeta&0\end{pmatrix}.
$$
Full initialization, derivative leakage and the wave error
in $L^1_I L^2_x$ still require proof in the manuscript.
No distinct-time, mass or endpoint estimate follows from
(3) alone.

| Document | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L21.md) | (L21.1)–(L21.2) | 27D82ECD0C68 |
| [Manuscript](../tex/fixedtime.tex) | Lemma 1, eq:ft-contraction, eq:ft-sharp | D1B68587F49D |
| [Offline copy](../review/2026-12-25-fixedtime.html) | 347 formulas | 4AABA428A0B6 |
| [Frequency divergence](L21-01-fixed.md) | (1)–(17) | B3E8B5E22158 |
| [Alternative multiplier](L21-02-sharp.md) | (1)–(18) | B64610086ACB |
| [Fresh review](L21-03-audit.md) | Both calculations and TeX | 53B7BBD29EBC |
