# L2-04 · Propagation from either time face

24 December 2026 · [Card](L2.md) · [Conventions](../notes/notation.md)
· [Chord calculation](L2-01-chord.md) · [Energy calculation](L2-02-mass.md)
· [Independent review](L2-03-audit.md)

## Result

Use the given smooth exact minimal graph of [L2](L2.md) in the
slice-preserving chart $y=C_pX$, renamed $(t,x)$. Assume
$|p|\le A_1$, $Q_p\ge q_1>0$, $0<|J|\le1$, $J$ closed,
$q=dF\in C(J,H^\infty)$,
$$
 2/3\le\gamma\le3/4,\qquad E=\sup_J\|q(t)\|_{H^{1+\gamma}}\le\varepsilon,
 \quad \delta=\gamma-1/2,\quad \delta_p=E(|p|+E).
$$
For $w_{ab}=\Theta(e_a,e_b)$ in the [L0 frame](L0-01-geometry.md)
put
$$
 \begin{aligned}
 b_l(J)&=\mu_l\sup_J\|P_l q\|_2
             +\sum_{\alpha=0}^3\sup_J\|P_l\partial_\alpha q\|_2,\qquad
 D_j(J)=\sum_{l\ge0}\min(1,\mu_l/\mu_j)b_l(J),\\
 H_\gamma(J)&=\|(\mu_l^\gamma b_l(J))_l\|_{\ell^2},\qquad
 W_\gamma(J)=\|w\|_{X_\gamma(J)},\qquad
 \mathcal I(J)=\int_J\sum_l\mu_l\|P_l q(t)\|_\infty^2\,dt .
 \end{aligned}
$$
The last integrand is $B(t)^2$. Use positive component norms with
$dx,dt$ and the actual graph volume in the current. For **either**
face $t_0$ the four card estimates give
$$
 \begin{aligned}
 W_\gamma(J)&\lesssim \|q(t_0)\|_{H^{1+\gamma}}
             +(\delta_p+\mathcal I(J))H_\gamma(J),\\
 H_\gamma(J)+W_\gamma(J)&\lesssim
       e^{C\mathcal I(J)}\|q(t_0)\|_{H^{1+\gamma}} .              \tag{1}
 \end{aligned}
$$
In fact neither line requires $\mathcal I(J)\le1$. Small mass on
a subinterval first enters in absorption. The constants and smallness
threshold depend only on the plane bounds and fixed profiles and cutoffs,
uniformly through both endpoints in $\gamma$, in the frequencies,
truncations, interval, choice of face and higher graph norms. We give
a weighted version below. The proof supplies no bound for $\mathcal I$
from the data.

## The two ends of the chord

For $j\ge1$ with $r=\mu_j^{-1}\le |J|$ write $P=(t,x)$,
$R=(t',y)$, $h=R-P=(\tau,z)$ and take $|h|\le C_0r$. This range
includes every index in (L2.1). For the immersion $\mathcal X$
and the tangent map $\mathcal E_v$ of [L0 geometry](L0-01-geometry.md),
write
$$
 A_j=\mathcal E_{s_j}e^{(j)},\qquad
 A_\infty=\mathcal E_q e,\qquad C_P=m^{-1}A_j(P)^T\bar m .
$$
In the last formula $\bar m=m+dz_{\rm amb}^2$. Then
$r\vartheta=C_P(\mathcal X(R)-\mathcal X(P))$ as in L2.A.
Writing $v=s_j(P)$, the vertical coordinate vector has tangential
component $\mathcal E_v U_v$. Thus
$|r\vartheta-h|\lesssim\delta_p |h|$, since
$|U_v|\lesssim |p|+E$, $|\epsilon_F|\lesssim E|h|$ and
$|e^{(j)}-I_4|\lesssim\delta_p$ by [L1, (B3)–(B4)](L1-02-reconstruction.md).
Simultaneous differentiation gives exactly
$$
 r(e_b^P+e_b^R)\vartheta
 = (e_b C)_P(\mathcal X(R)-\mathcal X(P))
       +C_P(A_\infty(R)-A_\infty(P))_b .                        \tag{2}
$$

For clarity, put $I_*=[t,t']_*$ and
$S=\sqrt r(B(t)+B(t'))+\sqrt{\mathcal I(I_*)}$.
Use the spatial segment at $t$ then the vertical time segment
at $y$. By [L0, (1)–(2)](L0-04-result.md),
$\|\partial s_j\|_\infty\lesssim r^{-1/2}B$ and
$\sum_{k>j}\|q_k\|_\infty\lesssim\sqrt r B$ on each slice.
Thus $\int_{\rm path}|\partial s_j|\lesssim S$,
$\int_{\rm path}B^2\lesssim S^2$, and integration of $q-v$
gives $|\epsilon_F|\lesssim r S$ by Cauchy–Schwarz in time.
The tangent part in $e_b C$ costs $O(rB(t)^2)$ in (2) and the
normal part costs $O(r^{-1/2}B(t)|\epsilon_F|)$, since the
normal pairing with the chord is $a_v\epsilon_F$.

For the second term, projecting the derivative of $A_j$ along
the path costs $O(S^2)$. Indeed the tangent part integrates
$B^2$ and the projected normal is $O(|s_j-v|)=O(S)$, multiplying
$\partial s_j$. At either endpoint the step $k>j$ in the ambient
frame has a normal increment of size $O(\|q_k\|_\infty)$ and a
Gram correction of size $O(\|q_k\|_\infty^2)$ by (G6) and (G9).
The normal at that step projects by $C_P$ with cost $O(S)$.
Summation again gives $O(S^2)$. Dividing (2) by $r$ proves
$$
 |(e_b^P+e_b^R)\vartheta|
 \lesssim_{C_0} B(t)^2+B(t')^2+r^{-1}\mathcal I(I_*) .          \tag{3}
$$
All derivatives include the time row. A direct estimate of the
unprojected tails by $\sqrt r B$ would leave $r^{-1/2} B$
after division. The [projection argument](L2-01-chord.md)
removes that loss.

## Why the kernel can be commuted

Use the two halves and profiles of L2.B. With
$Z=r^{-4}K^\iota(\vartheta)$, $Z_*=r^{-4}K_*^\iota(\vartheta)$
put $\mathcal N(P)=\int Z\,dV_{\mathbf g}(R)$,
$\mathcal N_*(P)=\int Z_*\,dV_{\mathbf g}(R)$ and
$\mathcal K=Z-\alpha Z_*$, $\alpha=\mathcal N/\mathcal N_*$.
Integrate against $dV_{\mathbf g}(R)=\varrho_q(R)\,dt'\,dy
=n\,dt'\,d\mu_g$. The distortion bound and smallness imply
$|h|<r/3$, $r/64<\iota\tau<r/8$ on either support, including
derivatives. Thus $R$ stays strictly inside both time faces even
for $r=|J|$. The same holds for the flat tests at $h/r$.
Since $\varrho_q=1+O(\delta_p)$, comparison with the two flat
integrals gives $|\mathcal N|+|\mathcal N_*-1|\lesssim\delta_p$.
Hence
$$
 \int\mathcal K\,dV_{\mathbf g}=0,\qquad
 |\varrho_q(R)\mathcal K-r^{-4}K^\iota(h/r)|
 \lesssim\delta_p r^{-4}\mathbf1_{|h|<r/3}.                     \tag{4}
$$
The kernel difference also has zero integral in $dt'\,dy$.

Write $\mathcal T=\mathcal T_j^\iota$ and
$A_r(t)=r^{-1}\int_{J\cap[t-r,t+r]}B^2$. For a kernel $Z'$ put
$$
 \mathfrak C_b Z'=(e_b^P+e_b^R)Z'
                 +(\operatorname{div}_{\mathbf g}e_b)(R)Z' .
$$
Indeed the adjoint in graph volume is
$-e_b-\varrho_q^{-1}\partial_\alpha(\varrho_q e_b^\alpha)$.
By (3) and L0, $\mathfrak C_b Z$ and $\mathfrak C_b Z_*$
are bounded in absolute value by a constant times
$$
 r^{-4}\mathbf1_{|h|<r/3}
       \big(B(t)^2+B(t+\tau)^2+A_r(t)\big).                      \tag{5}
$$
Integrating gives $|e_b\mathcal N|+|e_b\mathcal N_*|+|e_b\alpha|
\lesssim B(t)^2+A_r(t)$ by the quotient rule and interior support.
Thus $\mathfrak C_b\mathcal K$ obeys (5) as well.
It is the kernel of $[e_b,\mathcal T]$ and annihilates constants
because $\mathcal T1=0$.

For fixed $h$ on $J_\tau=J\cap(J-\tau)$ the field increments of
[L0, (E1)](L0-02-energy.md) and the source translations of
[L0, (7)](L0-04-result.md) give
$$
 \sup_{J_\tau}\|\delta_h w\|_2\lesssim D_j,\qquad
 \int_{J_\tau}\|\delta_h\mathcal S\|_2\,dt
                     \lesssim\mathcal I(J)D_j,\quad |h|\le r . \tag{6}
$$
Here $\delta_h f(P)=f(P+h)-f(P)$ and $\mathcal S$ denotes the
undensitized scalar trace and curl for all columns. For the first
bound use the segment on increments $l\le j$ and both values for
$l>j$. Integrate in $h$ **after** these bounds. In (5) the three
time coefficients integrate for fixed $\tau$ at cost at most
$\mathcal I(J),\mathcal I(J),2\mathcal I(J)$ respectively by
translation and Fubini. The displacement volume cancels $r^{-4}$.
This gives
$$
 \sup_{J^\iota}\|V^\iota\|_2\lesssim D_j,\qquad
 \|\mathcal T\mathcal S\|_{L^1_{J^\iota}L^2_x}
 +\sum_c\|[e_c,\mathcal T]w\|_{L^1_{J^\iota}L^2_x}
 \lesssim\mathcal I(J)D_j,\quad V^\iota=\mathcal T w .
$$
The supports restrict $t$ to $J_\tau$ under each integral.
Taking the displacement supremum inside the source time integral
would require a stronger premise than (6).

Reassemble $G_b^\iota(e_a)=V^\iota_{ab}$.
To get $\mathcal L G_b^\iota=(\mathbf D^\alpha G_{b,\alpha}^\iota,
dG_b^\iota)$ subtract $m^{ca}G_b^\iota(\mathbf D_{e_c}e_a)$
and $G_b^\iota([e_c,e_a])$ from the scalar trace and curl.
These cost $CB^2D_j$ in $L^2_x$. This proves (L2.3).
With $S[G]$ the [L1 stress](L1-01-current.md), set
$\mathcal M^\iota=2\sum_b\int S[G_b^\iota]\!(T,e_0)\,d\mu_g$.
The shift is included in $T=-n H_q\,dt$. As in (C1)–(C4),
$$
 \begin{aligned}
 |\sqrt{\mathcal M^\iota}-\|V^\iota\|_2|&\lesssim\delta_p D_j,\\
 |\partial_t\sqrt{\mathcal M^\iota+\eta^2}|&\lesssim
 B^2\|V^\iota\|_2+\sum_b\|\mathcal L G_b^\iota\|_2
 \quad\text{a.e.},\quad\eta>0 .
 \end{aligned}
$$
For the first line the density in $dx$ is
$|V^\iota|^2+O(\delta_p)|V^\iota|^2$ by (B3).
Integrating and sending $\eta$ to zero works also at zero mass.
The change of the norm in either direction on a half is at most
$C(\delta_p+\mathcal I(J))D_j$, with coefficient one on the
starting norm. Both traces at the midpoint are taken from their
own halves.

## A common norm on the two halves

Define the flat tests
$$
 T_j^\iota z=\int\zeta(s)e^{\iota rs\mathcal D}
                    (\psi_r*z)\,ds,\qquad
 \mathcal D z=(\operatorname{div}_x z_{\rm sp},\partial_x z_0)
$$
on each column. Here $\iota$ is a real sign. By (4), (6),
$V^\iota(t)$ differs from $\int\zeta(s)\psi_r*w(t+\iota rs)\,ds$
in $L^2_x$ by at most $C\delta_p D_j$. Evenness of $\psi$ fixes the
convolution orientation. The residual
$\psi_r*(\partial_t-\mathcal D)w$ costs
$C\delta_p r^{-1}D_j$ on each slice by
[L1, (B11)–(B12)](L1-02-reconstruction.md) with the smooth
compact spatial kernel and no derivative of the density.
The group is unitary. Duhamel in either direction over a distance
at most $r/16$ proves
$$
 \|V^\iota(t)-T_j^\iota w(t)\|_2\lesssim\delta_p D_j .            \tag{7}
$$

In Fourier space $\mathcal D$ has multiplier $\mathrm i$ times a real
symmetric matrix with eigenvalues $|\xi|,-|\xi|,0,0$ for $\xi\ne0$.
With $a=r|\xi|$, the two propagating multipliers of the time
average are $\int\zeta(s)e^{\pm\mathrm i\iota as}\,ds$.
The two transverse modes have multiplier one. Changing $\iota$
preserves every modulus, so $\|T_j^+ z\|_2=\|T_j^- z\|_2$ for
**every** input, even off the test annulus. On $1/2\le a\le2$
the real parts are at least $\cos(1/8)$.
The spatial multiplier is
$a^2\int g_*(y)e^{-\mathrm i r y\cdot\xi}\,dy$, at least
$a^2\cos(1/2)$ on this annulus. Its absolute value is bounded by
$C_N\min(a^2,a^{-N})$ everywhere for $N\ge1$, with value zero
at $a=0$. Plancherel gives $\|P_j z\|_2\lesssim\|T_j^+ z\|_2$
for $j\ge1$.

Apply (7) and the mass comparison on the two closed halves,
matching the **norms** at the midpoint. This yields
$$
 \sup_J\|P_jw(t)\|_2
 \lesssim \|T_j^+ w(t_0)\|_2+(\delta_p+\mathcal I(J))D_j,
 \qquad j\ge1,\quad r\le |J| .                                \tag{8}
$$
The multiplier alone does not recover the ball. For $j=0$ or
$r>|J|$ use [L1, (B9)](L1-02-reconstruction.md), since
$|J|\mu_j^{1-\delta}\le1$. This gives (8) with $P_j$ in place
of $T_j^+$ on the right. There is no frequency-dependent repetition
of the two halves. In particular (8) covers the entire complement
of [L1, (11)](L1-04-result.md).

## Summation with frequency weights

Allow fixed $0<\omega_j\le1$ with
$$
 \frac{\omega_j}{\omega_l}\le
 2^{\nu_+(j-l)_++\nu_-(l-j)_+},\qquad
 \nu_\pm\ge0,\qquad
 \kappa=\min(1-\gamma-\nu_+,\gamma-\nu_-)>0 .
$$
Use $H_{\gamma,\omega},W_{\gamma,\omega}$ for the two sequences
with weights $\omega_j\mu_j^\gamma$ and
$E_{\gamma,\omega}(t)=
\|(\omega_j\mu_j^{1+\gamma}\|P_j q(t)\|_2)_j\|_{\ell^2}$.
Constants and smallness may now depend on a positive lower bound
for $\kappa$. In the unweighted case $\kappa\ge1/4$.

For $d=j-l$, the kernel for $D_j$ from inputs
$\omega_l\mu_l^\gamma b_l$ costs at most
$2^{-(1-\gamma-\nu_+)d}$ for $d\ge0$ and
$2^{(\gamma-\nu_-)d}$ for $d<0$. For $T_j^+ P_l$ acting on
the initial field, the spatial multiplier bounds replace those
exponents by $2-\gamma-\nu_+$ and $N+\gamma-\nu_-$.
For $l=0$ only the first estimate is needed, using $|\xi|\le2$.
For $j=0$ the direct spatial trace term is used.
Thus discrete Young applies after the individual time suprema.
Since $\max(\nu_+,\nu_-)\le\gamma-\kappa
\le 3/2-\gamma-\kappa$, [L1, (2), (4)](L1-04-result.md)
apply with these weights, also at one time. With
$\mathfrak H(J)=H_{\gamma,\omega}(J)+W_{\gamma,\omega}(J)$,
$$
 \mathfrak H(J)\le C_\kappa E_{\gamma,\omega}(t_0)
  + C_\kappa(\delta_p+\mathcal I(J))\mathfrak H(J).              \tag{9}
$$
Indeed (8) first bounds $W_{\gamma,\omega}$ with only
$H_{\gamma,\omega}$ in the error. Use the trace bound on $w(t_0)$
and reconstruct $H_{\gamma,\omega}$ using the ball trace.
This proves (L2.1) and the first line of (1) with $\omega=1$.
The strict bounds on $\nu_\pm$ concern this absolute summation.
At a zero gap the corresponding geometric majorant ceases to decay.

## Absorption and iteration

Decrease $\varepsilon$ so that $C_\kappa E(A_1+E)\le1/4$.
Partition from the chosen face into intervals $I_a$ of mass at
most $\eta_\kappa=1/(4C_\kappa)$, using continuous accumulation
of $B^2$ and ending at the other face. The number $n$ satisfies
$1\le n\le1+\mathcal I(J)/\eta_\kappa$, including zero mass.
Use the same weights on each interval, recomputing $b_l(I_a)$,
$D_j(I_a)$ and the choice of test there. If $t_a$ is the face
starting $I_a$ and $t_{a+1}$ its other face, then
$$
 E_{\gamma,\omega}(t_{a+1})\le H_{\gamma,\omega}(I_a)
 \le\mathfrak H(I_a)\le 2C_\kappa E_{\gamma,\omega}(t_a).
$$
The first inequality follows directly from the slope term of $b_l$.
The last uses (9) with both errors absorbed, valid since the graph
is smooth so the sequence norms are finite. By the triangle
inequality on the block sequences,
$\mathfrak H(J)\le\sum_a\mathfrak H(I_a)$, irrespective of where
each supremum occurs. Summing at most $n$ powers of
$\max(2,2C_\kappa)$ proves
$$
 \mathfrak H(J)\lesssim_\kappa e^{C'_\kappa\mathcal I(J)}
                          E_{\gamma,\omega}(t_0).              \tag{10}
$$
Taking $\omega=1$ gives the second line of (1).
This partition is common to every frequency. It bounds propagation
on the given graph and supplies no dispersive interval count.

Two consequences retain the smallness hypothesis at the original
order $1+\gamma$.

* Take $\omega_l=2^{-\nu|l-k|}$, $0<\nu<1-\gamma$.
  Then $\mu_k^\gamma b_k(J)$ is bounded by the right side of (10),
  uniformly in $k$ with constants depending on the gap. The same
  comparison applies to the $k$th frame block.
* For any fixed $0<a<1$ take $\omega_l=2^{(a-\gamma)l}$ if
  $a\le\gamma$. For $a>\gamma$ take
  $\omega_l=2^{(a-\gamma)(\min(l,K)-K)}$, multiply (10) by
  $2^{(a-\gamma)K}$ and send $K\to\infty$ by monotone convergence.
  With $\nu_\pm=(\pm(a-\gamma))_+$ the gap is positive uniformly
  in the card range for fixed $a$. Consequently
  $H_a(J)+W_a(J)\lesssim_a e^{C_a\mathcal I(J)}
  \|q(t_0)\|_{H^{1+a}}$, replacing only the sequence exponents
  in $H,W$. The permissible smallness may depend on $a$.
  This does not lower the regularity assumed on the graph.

## Scope and inputs

The missing spacetime control is a bound for $\mathcal I$ from
the data that improves an assumed bound on the same quantity.
In particular $E$ is still a hypothesis. No construction, Jacobi
stability, uniqueness or continuity statement is used or proved.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L2.md) | A–C | 585378C78709 |
| [L0 geometry](L0-01-geometry.md) | (G1), (G4)–(G10), (G16) | C4F7A45D3F07 |
| [L0 energy](L0-02-energy.md) | (E1) | 69B891CCC577 |
| [L0 synthesis](L0-04-result.md) | (1)–(2), (7)–(9) | D3AA92EC7352 |
| [L1 current](L1-01-current.md) | (C1)–(C4) | 5E965E162F25 |
| [L1 blocks](L1-02-reconstruction.md) | (B1)–(B4), (B9)–(B13) | 3A8E1E07937E |
| [L1 synthesis](L1-04-result.md) | (2), (4), (11) | C6F2E0B6C6CA |
