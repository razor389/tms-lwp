# L2-03 · Independent review of the propagation tests

24 December 2026 · [Card](L2.md) · [Conventions](../notes/notation.md)

**Verdicts.** All four estimates are supported on the given graph.
I derived the chord identity, commutator, mass and multiplier comparisons
and weighted propagation before reading the three L2 drafts. I checked
both consequences of the weighted estimate against the result draft.
The first smallness requirement on integrated mass is absorption.

| Claim | Verdict and draft locators |
|---|---|
| (L2.2) | Supported at all $j\ge0$ by (A1)–(A9) and (2)–(3), with the segment integral. |
| (L2.3) | Supported by (A10)–(A11), (M2)–(M7) and (4)–(6). |
| (L2.4) | Supported for both signs by (M9) and (7). |
| (L2.1) | Supported by (M8)–(M12) and (8)–(9), for arbitrary finite mass. |
| Weighted (9)–(10) | Supported with fixed positive lower bounds on both gaps. The prefix constant in (10) is allowed. |

In the slice-preserving chart $y=C_p X$, renamed $(t,x)$, take
$|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty(\mathbb R^3))$
on a smooth exact minimal graph, $0<|J|\le1$, $J$ closed,
$2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$,
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$,
$\delta_p=E(|p|+E)$. Write
$$
 b_l=\mu_l\sup_J\|P_lq\|_2+\sum_{\alpha=0}^3\sup_J\|P_l\partial_\alpha q\|_2,
 \qquad D_j=\sum_{l\ge0}\min(1,\mu_l/\mu_j)b_l .
$$
Use $dt,dx$, positive component norms, $w_{ab}=\Theta(e_a,e_b)$ and
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$. The bounds are
uniform in this plane family, both faces, $\gamma$, the level and
truncation indices, $J$ and higher graph norms. The fixed profiles
and spatial cutoff enter the constants, as does $C_0$ for chords.

## Simultaneous derivatives

Let $\mathcal E_v$ be the tangent map in (G1),
$Z_{\rm vert}=(0,1)$, $\mathfrak e=\mathcal E_q e$,
$A(S)=\mathcal E_{s_j(S)}e^{(j)}(S)$ and $v=s_j(P)$. For
$h=R-P=(\tau,z)$, $|h|\le C_0r$, $r=\mu_j^{-1}$,
$t,t'\in J$, put $\Delta X=\mathcal E_v h+Z_{\rm vert}\epsilon_F$.
Since $Z_{\rm vert}=\mathcal E_v U_v+a_v\nu_v$,
$r\vartheta=m^{-1}A(P)^T\bar m\,\Delta X$. For every column $b$,
$$
 r(e_b^P+e_b^R)\vartheta
 =m^{-1}\left((e_b^P A(P))^T\bar m\,\Delta X+
      A(P)^T\bar m\,(\mathfrak e_b(R)-\mathfrak e_b(P))\right). \tag{R1}
$$

Set $M^2=r^{-1}\int_{[t,t']_*}B^2$, $A_0=B(t)+M$. Along the path
$P\to (t,y)\to R$ write $d\lambda$ for Euclidean path length and
$s$ for the time coordinate of $S$. By (G4)–(G5),
$$
 \|\partial s_j(s)\|_\infty\lesssim r^{-1/2} B(s),\qquad
 d_{>j}(s):=\sum_{l>j}\|q_l(s)\|_\infty\le r^{1/2} B(s).
$$
The second bound uses Cauchy–Schwarz with $\mu_l^{-1/2}$.
Since $\int B(s)\,d\lambda\lesssim r A_0$ and
$\int B(s)^2\,d\lambda\lesssim r A_0^2$, we obtain
$$
 \sup_{S\text{ on path}}|s_j(S)-v|\lesssim\sqrt r\, A_0,\qquad
 |\epsilon_F|\le\int |q(S)-v|\,d\lambda\lesssim r^{3/2} A_0 .    \tag{R2}
$$
The time derivative is $\mathsf S_j\partial_tq$.
By (G9)–(G10), $\partial A$ has tangent norm $O(B(s)^2)$
and normal norm $O(r^{-1/2}B(s))$, by differentiating
$\mathcal E_{s_j}e^{(j)}$. In the first term of (R1) this costs
$C(r B(t)^2+r^{-1/2} B(t)|\epsilon_F|)$ since
$\bar m(\nu_v,\Delta X)=a_v\epsilon_F$. In the second, integrate
$\partial A$ along the path. The normal projection gains
$|A(P)^T\bar m\,\nu_{s_j(S)}|\lesssim |s_j(S)-v|$.
The projected difference $A(R)-A(P)$ therefore costs $Cr A_0^2$.

For $S=P,R$ telescope (G6) before normalization. Each step $l>j$
adds a normal vector of size $O(\|q_l(s)\|_\infty)$, whose projection
on $A(P)$ gains $C(|s_j(S)-v|+d_{>j}(s))$. By the Gram increment
after (G8) the normalization changes by $O(d_{>j}(s)^2)$ in total.
Thus
$$
 |A(P)^T\bar m(\mathfrak e(S)-A(S))|
 \lesssim d_{>j}(s)\big(|s_j(S)-v|+d_{>j}(s)\big).
$$
This proves (L2.2) after division by $r$. A single input $l\gg j$
contributes $\mu_j\|q_l(s)\|_\infty^2$ to the quadratic tail bound,
with ratio $\mu_j/\mu_l$ to its cost in $B(s)^2$.

**Tilted sign test.** An affine graph gives $r\vartheta=h$. For a
local null wave take $\xi=dx^1-dt$, $F=f(\xi\cdot P)$,
$\lambda=f'$, $c=m^{-1}(\ell,\xi)$, $d=1+c\lambda>0$ and
$\sigma=\lambda/d$. Then $H_q\xi=\xi^\sharp/d$ with flat sharp,
so the trace vanishes. The normal is
$\nu_0-a_*\sigma\mathcal E_0\xi^\sharp$, $a_*=Q_p^{-1/2}$,
with vertical component $a_*/d$, giving timelikeness.
For successive cutoffs the ambient frame
$$
 A(\sigma)=\mathcal E_0+
   (a_*\sigma\nu_0-\tfrac12a_*^2\sigma^2\mathcal E_0\xi^\sharp)\otimes\xi
$$
is recovered because projection from $\sigma_-$ to $\sigma$ sends
$A(\sigma_-)$ to $A(\sigma)-\tfrac12 a_*^2(\sigma-\sigma_-)^2
\mathcal E_0\xi^\sharp\otimes\xi$. The correction accumulates
linearly, then cancels under normalization by nilpotence of
$\xi^\sharp\otimes\xi$. Hence the cross projection in (R1) is
$I_4-\tfrac12a_*^2(\sigma(S)-\sigma_j(P))^2\xi^\sharp\otimes\xi$.
The moving term has sign $+$ since
$\partial_\sigma A=a_*\nu_q\otimes\xi$, with
$e_b^P\sigma_j=\xi_b\lambda_j'/(d(P)(1+c\lambda_j)^2)$
and normal pairing $a_*\epsilon_F/(1+c\lambda_j)$.
These give both signs and all three cutoff powers in (A12).
This checks identities only. A nonzero plane wave has infinite
transverse $L^2$ norm.

## Corrected kernel and mass

For $r\le |J|$, (B4) gives $|e^{(j)}-I_4|\lesssim\delta_p$.
Thus $|r\vartheta-h|\lesssim\delta_p|h|$ on the entire slab by
$|U_v|\lesssim |p|+E$, $|\epsilon_F|\lesssim E|h|$.
For relative error $\le1/64$, the supports and their derivatives
satisfy $|h|<r/3$, $r/64<\iota\tau<r/8$ because
$|\vartheta|\le\sqrt{17}/16$. Both input faces are avoided from
each closed output half, including $r=|J|$ and both signs at the
midpoint. Since $\varrho_q=1+O(\delta_p)$, comparison with the
flat integrals gives numerator $O(\delta_p)$ and denominator
$1+O(\delta_p)\ge1/2$ in $\alpha$.

In graph volume $e_c^*=-e_c-\operatorname{div}_{\mathbf g}e_c$,
with $\operatorname{div}_{\mathbf g}e_c=\varrho_q^{-1}
\partial_\alpha(\varrho_q e_c^\alpha)=O(B^2)$ by (G10).
For $U=Z,Z_*$ one thus has
$$
 e_c^P\int U\,dV_{\mathbf g}(R)=
 \int \mathscr C_c U\,dV_{\mathbf g}(R),\qquad
 \mathscr C_c=e_c^P+e_c^R+(\operatorname{div}_{\mathbf g}e_c)(R).
$$
Put $B_r^2(t)=r^{-1}\int_{J\cap[t-r,t+r]}B^2$. Integrating
(L2.2) on support gives $|e_c\alpha|\lesssim B(t)^2+B_r^2(t)$
by the quotient rule. For $K=Z-\alpha Z_*$ the kernel of
$[e_c,\mathcal T_j^\iota]$ is $\mathscr C_cK$ in graph volume.
It includes $-(e_c\alpha)Z_*$, integrates to zero since
$\mathcal T_j^\iota 1=0$, and satisfies
$$
 |\mathscr C_c K|\lesssim r^{-4}{\bf1}_{|h|<r/3}
             \big(B(t)^2+B(t')^2+B_r^2(t)\big).                 \tag{R3}
$$

Fix $h$ before integration in $t$, and let $J_\tau=J\cap(J-\tau)$.
For $|h|<r/3$, (E1) and (7) of L0-04 give
$$
 \sup_{J_\tau}\|\delta_hw(t)\|_2\lesssim D_j,\qquad
 \int_{J_\tau}\|\delta_h\mathcal S(t)\|_2\,dt
     \lesssim\mathcal I(J)D_j .                                 \tag{R4}
$$
For $w$ use a segment derivative on each increment $l\le j$,
costing $Cr\mu_l b_l$, and both values on $l>j$. The alternative
(M5) costs the same via $\|\partial\mathsf F\|_3
\|\partial_x q_l\|_6\lesssim\delta_p\mu_l b_l$. Use the scalar
trace and curl $\mathcal S$ of (G16) without density, which is
already in the measure. Insert differences in both operators.
Integrate (R3) at fixed $h$ using $\int_J B_r^2\le 2\mathcal I(J)$,
then integrate $r^{-4}\,dh$. This gives $\sup\|V^\iota\|_2\lesssim D_j$
and bounds both the commutator on $w$ and $\mathcal T_j^\iota\mathcal S$
in $L^1_{J^\iota}L^2_x$ by $C\mathcal I(J)D_j$. For $G_b^\iota$
subtract $m^{ca}G_b^\iota(\mathbf D_{e_c}e_a)$ and
$G_b^\iota([e_c,e_a])$ from scalar divergence and curl.
Both corrections cost $CB(t)^2|V^\iota|$ by (G10), proving (L2.3).

Let $\mathfrak M=2\sum_b\int S[G_b^\iota]\!(T,e_0)\,d\mu_g$ as in
(C1)–(C4). Since $\mathbf g=m+O(\delta_p)$, one has
$|n-1|+|\beta_{\rm sh}|\lesssim\delta_p$, $T=e_0+O(\delta_p)$ and
$d\mu_g=(1+O(\delta_p))dx$. Thus
$|\sqrt{\mathfrak M}-\|V^\iota\|_2|\lesssim\delta_p D_j$.
For every $\eta>0$, (C4) implies
$$
 \left|\partial_t\sqrt{\mathfrak M+\eta^2}\right|
 \lesssim B(t)^2\sqrt{\mathfrak M}+\sum_b\|\mathcal L G_b^\iota\|_2 .
$$
The infinity cutoff costs $O(R_0^{-1}|J|D_j^2)$ in the mass identity.
Use $\sqrt{\mathfrak M}\lesssim D_j$ before integration, then send
$\eta$ to zero. For $s,t$ in the same closed half, even at zero mass,
$$
 \left|\sqrt{\mathfrak M(t)}-\sqrt{\mathfrak M(s)}\right|
 \lesssim \mathcal I(J)D_j .                                    \tag{R5}
$$
This keeps coefficient one on the starting square root. All derivatives
at the faces are one-sided, and (R5) holds in both directions.

## Signs, midpoint and frequency leakage

The difference $\varrho_q(R)K-r^{-4}K^\iota(h/r)$ is bounded by
$C\delta_p r^{-4}{\bf1}_{|h|<r/3}$ and integrates to zero in
$dt'\,dy$. Apply (R4), evenness of $\psi$, and $|d\tau|=r\,ds$
for $\tau=\iota rs$ in the average. With $Y=\psi_r*w$,
$$
 \left\|V^\iota(t)-\int\zeta(s)Y(t+\iota rs)\,ds\right\|_2
 \lesssim \delta_p D_j,\qquad
 \|(\partial_t-\mathcal D)Y(t)\|_2\lesssim \delta_p r^{-1}D_j . \tag{R6}
$$
The second estimate uses (B12) on each slice. In (B11), for
$l>j$ only a spatial derivative is transferred, with cost
$\|\partial_i\psi_r\|_1\lesssim r^{-1}$. A coefficient derivative
costs $C\delta_p$ in $L^3$ and $\|\psi_r\|_{3/2}\lesssim r^{-1}$
on the product with the $L^2$ input. This includes arbitrarily high
frequencies returning to low output. Differentiating
$e^{(\iota rs-\sigma)\mathcal D}Y(t+\sigma)$ from $0$ to $\iota rs$
gives (L2.4) by unitarity and $rs<r/16$ on support.

Write $T_j^\iota$ for the flat test of (7), $\rho=|\xi|>0$.
The real symmetric matrix $-\mathrm i\mathcal D(\xi)$ has orthogonal
eigenlines $(1,\pm\xi/\rho)$ and kernel $(0,\xi^\perp)$.
The time factors are $\int\zeta(s)e^{\pm\mathrm i\iota r\rho s}\,ds$
and $1$ twice. Thus $\|T_j^+f\|_2=\|T_j^-f\|_2$ on every slice and
all frequencies. For $1/2\le r\rho\le2$ the time factors have real
part at least $\cos(1/8)$, and the spatial factor
$(r\rho)^2\widehat g_*(r\xi)$ is at least $\cos(1/2)/4$.
At zero the spatial factor vanishes. A unit $L^2$ input supported in
$\rho\le h_0<1$ therefore has $\|P_0 f\|_2=1$ while
$\|T_0^+ f\|_2\lesssim h_0^2$. Use the direct spatial test for the
ball. With (R5)–(R6), matching the flat norms at the midpoint gives
$$
 \sup_J\|P_jw\|_2\lesssim
 \|T_j^+w(t_0)\|_2+(\delta_p+\mathcal I(J))D_j,
 \qquad j\ge1,\quad r\le |J| .                                \tag{R7}
$$
There are at most two comparisons from either face $t_0$.
For $j=0$ or $r>|J|$, (B9) gives the same estimate with the true
spatial trace because $|J|\mu_j^{1-\delta}\le1$.

## Weights, absorption and sharp tests

Fix $0<\omega_j\le1$ with $\omega_j/\omega_l\le
2^{\nu_+(j-l)_++\nu_-(l-j)_+}$, $\nu_\pm\ge0$.
Set $a_+=1-\gamma-\nu_+$, $a_-=\gamma-\nu_-$ and assume
$\kappa=\min(a_+,a_-)>0$. Write $\Omega_j=\omega_j\mu_j^\gamma$.
Then
$$
 \Omega_j D_j\le\sum_{l\ge0}2^{-a_+(j-l)_+-a_-(l-j)_+}\Omega_l b_l .
                                                                  \tag{R8}
$$
For $\Omega_j T_j^+P_l$ relative to $\Omega_l P_l$ the exponents
improve to $a_++1$ and $a_-+2$ by the spatial symbol bound
$C\min((r\rho)^2,(r\rho)^{-2})$, including $l=0$ by the first branch.
At output $j=0$ use (B9) and (R8). Since
$\max(\nu_+,\nu_-)\le\gamma-\kappa\le3/2-\gamma-\kappa$, the
weighted L1-04 (2), (4) apply, including at the initial slice.
In particular the ball trace is $\omega_0\|P_0q(t_0)\|_2$.
Discrete Young after the suprema in (R7) proves (L2.1) at
$\omega=1$, and with the weighted norms of L2-04,
$$
 H_{\gamma,\omega}(J)+W_{\gamma,\omega}(J)\le C_\kappa
 \left[E_{\gamma,\omega}(t_0)+(\delta_p+\mathcal I(J))H_{\gamma,\omega}(J)\right].
                                                                  \tag{R9}
$$
Here $E_{\gamma,\omega}(t_0)=
\|(\Omega_l\mu_l\|P_l q(t_0)\|_2)_l\|_{\ell^2}$.
Smoothness ensures finiteness even before absorption. Choose
$C_\kappa\varepsilon(A_1+\varepsilon)\le1/4$. Partition by mass
$\eta_\kappa=1/(4C_\kappa)$ from the chosen face, with at most
$1+\mathcal I(J)/\eta_\kappa$ pieces including the remainder.
Recompute the tests and separate suprema on each piece $I_a$
using the same weights. Absorbing in (R9) gives factor $2C_\kappa$
from the starting trace to the sum on $I_a$, which bounds the next
trace by the definition of $b_l$. The full sum of norms is bounded
by the sum over pieces by the triangle inequality for each block
and each derivative, then Minkowski. The geometric sum yields
$C'_\kappa e^{C'_\kappa\mathcal I(J)}E_{\gamma,\omega}(t_0)$, also
for zero mass.

* The centered weights $\omega_l=2^{-\nu|l-k|}$ have $\omega_k=1$
  and satisfy both gaps for $0<\nu<1-\gamma$. The comparison for
  the single block $k$ is uniform in its center.
* For $0<a<1$, the weights in L2-04 after (10) have
  $\kappa=\min(1-\max(a,\gamma),\min(a,\gamma))$. If $a>\gamma$,
  multiplying by $2^{(a-\gamma)K}$ gives effective weights
  $2^{(a-\gamma)\min(l,K)}$ increasing to $2^{(a-\gamma)l}$.
  Monotone convergence applies to both sides. For $a\le\gamma$
  the desired weight is already bounded by one. The smallness is
  still imposed on unweighted $E$ in the original range.

### Failed shortcuts and next question

At $a_+=0$, take $\omega_j=2^{-(1-\gamma)(M-j)_+}$ and $b_l={\bf1}_{l=0}$.
At $a_-=0$, take $\omega_j=2^{-\gamma j}$ and $b_l={\bf1}_{l=M}$.
In each case every $0\le j\le M$ gives
$\Omega_j D_j=\|(\Omega_l b_l)_l\|_2$. The loss is at least
$\sqrt{M+1}$ for this majorant. These sequence tests place no
restriction on a different argument on exact graphs.

For a test of the order in (R4), take an interior time $t_*$,
$J=[0,1]$, $t_*=1/2$ and
$U_m(t,x)=m\chi_*(m(t-t_*))f(x)$ with a smooth compact bump
$\chi_*(0)=1$ and $\|f\|_2=1$. Every fixed displacement has
$\int_{J_\tau}\|\delta_hU_m\|_2\le2\|\chi_*\|_1$.
At fixed $r$ one can choose $\tau=t_*-t$ for
$r/32<t_*-t<r/16$, $z=0$, giving integrated supremum at least
$mr/32$ for large $m$. This tests a proposed exchange of quantifiers
on general fields. The corrected proof integrates fixed displacements.
Likewise distinct blocks peaking in disjoint time windows can cost
the square root of the block count under a misplaced time supremum.
Here (R7) precedes the frequency sum and the partition is common
to all blocks.

I found no unsupported step in (L2.1)–(L2.4) at the versions below.
The first missing estimate for a spacetime bootstrap is a strict
improvement for $\mathcal I$ from the data. One falsifiable test,
with a fixed small $\eta>0$ and a sufficiently small initial slope
trace, is
$$
 E\le\varepsilon,\quad\mathcal I(J)\le\eta
 \quad\Longrightarrow\quad
 \sum_{j\ge0}\mu_j\|P_jq\|_{L^2_JL^\infty_x}^2
       \stackrel{?}{\le}\eta/2 .
$$
Three-dimensional Bernstein alone gives the squared loss
$\mu_j^{2-2\gamma}$ relative to the squared slope trace weight
$\mu_j^{2+2\gamma}$, before time integration.
Propagation does not furnish this gain. Construction, stability,
uniqueness and continuous dependence require separate arguments.

## Checked versions

SHA-256 prefixes identify the local inputs and the three drafts.

| File | Locator | Version |
|---|---|---|
| [Card](L2.md) | Hypotheses and A–C | 585378C78709 |
| [Conventions](../notes/notation.md) | Normalized slopes, frames, spatial blocks | F19C3033D2F3 |
| [Parent notation](../../notes/notation.md) | Frames, graph and slice | CC6E497A2751 |
| [L0 geometry](L0-01-geometry.md) | (G1), (G4)–(G10), (G16) | C4F7A45D3F07 |
| [L0 energy](L0-02-energy.md) | (E1) | 69B891CCC577 |
| [L0 result](L0-04-result.md) | (1)–(2), (7)–(9) | D3AA92EC7352 |
| [L1 current](L1-01-current.md) | (C1)–(C4) | 5E965E162F25 |
| [L1 reconstruction](L1-02-reconstruction.md) | (B1)–(B7), (B9)–(B13) | 3A8E1E07937E |
| [L1 result](L1-04-result.md) | (2), (4), (10)–(11) | C6F2E0B6C6CA |
| [L2 chord](L2-01-chord.md) | (A1)–(A12) | E52BFF951D38 |
| [L2 mass](L2-02-mass.md) | (M1)–(M13) | F86914A90F1A |
| [L2 result](L2-04-result.md) | (1)–(10), both consequences | D13B131FD99B |
