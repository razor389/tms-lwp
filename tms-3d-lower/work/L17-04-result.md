# L17-04 · Reconstruction and the cost of differentiating a block

25 December 2026 · [Card](L17.md) · [TeX](../tex/reconstruction.tex)
· [Review copy](../review/2026-12-25-reconstruction.html)
· [Energy](L17-01-energy.md) · [Weights](L17-02-weights.md)
· [Independent review](L17-03-audit.md)

## Verdict

**(L17.1)–(L17.3) hold including both weight equalities.
(L17.4) fails on every plane.** The uniform spatial gain on
actual graph inputs is sharp. There is an improvement for a
particular fixed weight at zero tilt. The absolute differentiated
source loses sharply half a derivative on a horizontal plane.
On every fixed nonzero tilt the proposed bound fails even
at fixed output, including the ball. These conclusions hold on
smooth exact graphs. They place no lower bound on a signed
mass change.

Use the physical slices in the chart $y=C_pX=(t,x)$ of the
[frame estimate](../tex/frame.tex) and
$|p|\le A_1$, $Q_p\ge q_1>0$. Let $q=dF\in C(J,H^\infty)$
come from a smooth exact graph, $J$ closed, $0<|J|\le1$.
Take $2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$,
$E_t=\|q(t)\|_{H^{1+\gamma}}$, $E=\sup_J E_t$ small and
$\delta_p=E(|p|+E)$. Use $dx,dt$ and positive component norms.
All upper bounds allow the fixed profiles and coefficient
derivative bounds, uniformly in the plane family, both time
directions, weights, higher graph norms, interval and frequency.
No mass bootstrap enters the lemma.

## Weighted spatial calculation

Use the ball $P_0$, $\mu_j=2^j$ and
$0<\omega_j\le1$ with
$\omega_j/\omega_k\le2^{\nu_+(j-k)_++\nu_-(k-j)_+}$,
$0\le\nu_+\le1-\gamma$, $0\le\nu_-\le\gamma$.
For the [card norms](L17.md) each $L^2_x$ norm has its
own time supremum before the $\ell^2$ sum. For any map $A$
of the card the successive projections give
$$
 A(s_l,e^{(l)})-A(s_{l-1},e^{(l-1)})=M_l q_l,\qquad
 \sum_{d=0}^2\mu_l^{-d}\|\partial_x^d M_l\|_\infty
       \lesssim D_A(t).
$$
Here $D_A=1$ generally. For the frame, inverse frame, volume
and the three maps in eq:rec-maps one may take $D_A=|p|+E_t$.
The $Y$ increment contains $U_{s_l}$, and differentiating
$\mathbf g_v$, $H_v$ or $\log a_v$ in the slope also costs
$O(|p|+E_t)$. The increments have a summable kernel in
$H^{1+\gamma}$ with rates $1+\gamma$ back to the ball,
$1-\gamma$ above the input. Summing first differences gives
the $C^\delta$ seminorm, uniformly at every truncation.

With $K_A=E$ in general and $\delta_p$ in the six cases, we have
$$
 \left\|\left(\omega_j\mu_j^{\gamma+\delta}
       \sup_J\|[P_j,A]v\|_2\right)_j\right\|_{\ell^2}
       +\|(A-A_*)v\|_{X_{\gamma,\omega}}
 \lesssim K_A\|v\|_{X_{\gamma,\omega}} .                          \tag{1}
$$
Outside $|j-k|\le3$ the coefficient lives at the larger
frequency after restriction. Its $L^2$ cost at that scale
times the smaller frequency to the power $3/2$ gives
$2^{-(3/2-\gamma)(j-k)}$ for $k<j$ and
$2^{-(1+2\gamma)(k-j)}$ for $k>j$ after inserting the powers
of the norms. These leave decay rates at least $1/2,1+\gamma$
after the weights. The near terms use the kernel moment of
order $\delta$. This proof permits weights decreasing to zero.

Fill the time rows by $dq=0$, $H_q^{\alpha\beta}\partial_\alpha
q_\beta=0$ before changing frame. For every $t_0\in J$,
$$
 \begin{aligned}
 W_{\gamma,\omega}&\simeq\|\Theta\|_{X_{\gamma,\omega}}
 \simeq\|\partial q\|_{X_{\gamma,\omega}}
 \simeq\|\partial_xq\|_{X_{\gamma,\omega}},\\
 H_{\gamma,\omega}&\simeq\|q\|_{X_{1+\gamma,\omega}}
 \simeq\omega_0\|P_0 q(t_0)\|_2+W_{\gamma,\omega}.               \tag{2}
 \end{aligned}
$$
Indeed use (1) on the forward map, both inverses and the
two frame slots. Invert a derivative only on the annuli.
Integrate $P_0\partial_t q$ from the chosen slice. The same
proof with only the initial ball gives the single-slice
version. The breadth of the weight range in (1)–(2) does
not extend the absolute integrated translation sum of L15.

## Exact tests

Section 3 of the TeX realizes the data by the [frame series](../tex/frame.tex).
The ball of velocity $\alpha r^{3/2}\psi(rx)$, $r\downarrow0$,
has trace size comparable to $\omega_0\alpha$ and
$W_{\gamma,\omega}\lesssim\omega_0\alpha r$ on a common interval.
This uses support at most $nr$ at degree $n$ and geometric
decay in that degree.

Over a low temporal slope $\rho$ of size $\alpha$ with the
sign of $\ell_0$, the packet just below radius $\lambda/2$
for $\lambda=2^j$ misses $P_j$ while its square reaches $P_j$.
On the spatial slot $ZZ$, eq:rec-leading gives the three
leading multipliers of $P_j(V\partial_\omega V)$,
$$
 -3a_L(0)c_\omega(0),\qquad 2a_L(0)c_\omega(0),\qquad
 3c_\omega(0).
$$
Here $a_L,U_L$ are evaluated at $\rho\,dt$,
$Z=(0,\omega)$ and $|U_L^0+\omega\cdot U_L^{\rm sp}|$
at the origin is $|c_\omega(0)|\gtrsim |p|+\alpha$.
The first coefficient includes both slots and the scalar
factor. The three $L^2$ lower bounds are
$c(|p|+\alpha)\alpha^2\lambda^{-\gamma-\delta}$ on the same graph.
This proves sharpness uniformly over weights on the actual
inputs $\partial_xq,w,w$. The [frequency calculation](L17-02-weights.md)
also tests individual slots and arbitrary inputs.

At $p=0$ and $\omega_j=\mu_j^{-\gamma}$ the same three pairs
instead have optimal power $2\delta$ in place of $\delta$.
If $D_0=\|\partial_x q\|_{X_{0,1}}$, replace $E_t$ in $D_A$
by $\sum_k\|q_k\|_\infty\lesssim E^{1-\delta/\gamma}D_0^{\delta/\gamma}$
when $D_0\le E$. Use the minimum of (1) at this weight
and the unit-weight bound on each slice, splitting both
sums at $\mu_j^\gamma=E/D_0$. The resulting bound is
$C E^2D_0$. A pure velocity packet at $\lambda/3$ with
amplitude $\alpha\lambda^{-\delta}$ returns a cubic to
the output. Its coefficients $1,-1/2,-1$ prove optimality.
This improvement uses the input relation to the graph.

## Differentiated source and propagation boundary

Set $C_{j,b}=\sum_{a,c,\beta}m^{ca}[P_j,e_c^\beta]\partial_\beta w_{ab}$.
With $B^2=\sum_l\mu_l\|P_lq\|_\infty^2$, $\mathcal I=\int_J B^2$,
$$
 \left\|\left(\mu_j^{\gamma-1/2}\|C_j\|_{L^1_JL^2_x}\right)_j
 \right\|_{\ell^2}
 \lesssim\int_J (|p|+B)B E_t\,dt .                              \tag{3}
$$
The differentiated increment uses the true
$\partial_t s_l=\mathsf S_l\partial_t q$. Keeping one scaled
spatial derivative on $\partial_t M_l$ suffices since the
upper leakage decays at rate $1-\gamma$. This uses three
bounded derivatives for a general coefficient. Retaining
two scaled derivatives in [the energy calculation (9)](L17-01-energy.md)
would use four. We use the one-derivative proof in Section 4.1.
The resulting $\|\partial w\|_{H^{\gamma-1}}\lesssim E_t$
includes the time row. The half moment from
$[e]_{C^{1/2}}\lesssim (|p|+B)B$ leaves the two summable
rates $1-\gamma,\delta$ from this input. At zero tilt the
right side of (3) is at most $C\mathcal I H_{\gamma,1}$.

For the lower test take zero height and temporal slope
$$
 W=\rho+d\psi_1(x/b_\lambda)\cos(r_0\lambda x_i),\quad
 d=\alpha\lambda^{-1/2},\quad
 b_\lambda=\lambda^{-(1+2\gamma)/3},\quad r_0<1/2
$$
with $r_0$ close to $1/2$. The envelope width keeps the
$H^{1+\gamma}$ size comparable to $\alpha$ and $B(0)^2$
comparable to $\alpha^2$. Write $\ell=(\kappa,r)$,
$c_*=1-|r|^2$ and choose $i$ maximizing $|r_i|$. Then
$e_0=(1-2\kappa W-c_*W^2)^{-1/2}(1,-Wr)$ on the face.
Differentiate the spacetime trace $w_{00}=\sum_h w_{hh}$
before restricting to the face where $w_{00}$ vanishes. In eq:rec-defect the two leading coefficients
are proportional to $\kappa+c_*\rho(0)$ and
$(1-\kappa\rho(0))r$. Their combined size is at least
$c(|p|+\alpha)$. Thus on sufficiently short half intervals
in either direction
$$
 \frac{\lambda^\gamma\|C_j\|_{L^1_J L^2_x}}
      {\mathcal I(J)H_{\gamma,1}}
 \gtrsim\frac{|p|+\alpha}{\alpha}\sqrt\lambda .                   \tag{4}
$$
This reaches (3) and disproves (L17.4). For each fixed
$p\ne0$, removing the low slope and sending the amplitude
of a much higher carrier to zero at fixed output yields a
quadratic numerator against a cubic budget per unit time.
The mean of the modulated product reaches even $P_0$.

A separate consequence of the [energy calculation (10)–(12)](L17-01-energy.md)
and [frequency calculation, Section 7](L17-02-weights.md) is
$$
 \left\|\left(\mu_j^\gamma\sup_J\|P_jw\|_2\right)_{
             |J|\mu_j^{1-\delta}\le1}\right\|_{\ell^2}
 \lesssim E_{t_0}+(\delta_p+\mathcal I(J))H_{\gamma,1}.            \tag{5}
$$
The differentiated estimate with gain $\delta$ here costs
$\delta_p|J|\mu_j^{1-\delta}$ on the interval. Subdivision
repeats this cost on the complementary indices. The lower
bounds for absolute sources do not address cancellation in
the stress identity.

## First subsequent estimate

For the long indices the manuscript still needs the analogue
of (5) with $|J|\mu_j^{1-\delta}>1$. The next
[projected chord calculation](L18.md) begins with $r=\mu_j^{-1}$,
$P=(t,x)$ and $R=(t',y')$ at distance $O(r)$. For the chord
projected at $s_j(P)$ into the cutoff frame, then divided by
$r$, test
$$
 |(e_c^P+e_c^R)\vartheta(P,R)|
 \stackrel{?}{\lesssim} B(t)^2+B(t')^2+
          r^{-1}\mathcal I([t,t']_*) .                          \tag{6}
$$
The projected tails and the moving projection both enter.
This concerns the next manuscript module. The earlier
[L2 proof](L2-04-result.md) remains part of the internal
strict proof. No unweighted endpoint claim enters this step.

## Reviewed versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Conventions](../notes/notation.md) | Plane, time and spatial blocks | F19C3033D2F3 |
| [Card](L17.md) | (L17.1)–(L17.4) | EA4E58DC4F42 |
| [Frame](../tex/frame.tex) | eq:frame-main, eq:frame-series | B24472725A08 |
| [Source](../tex/source.tex) | eq:src-slots | 002E316EA05A |
| [Translations](../tex/translations.tex) | eq:tr-increment, eq:tr-weighted | 1738BD775796 |
| [Current](../tex/current.tex) | eq:cur-one, eq:cur-slope | 726E074326D3 |
| [Reconstruction](../tex/reconstruction.tex) | lem:rec, eq:rec-leading, eq:rec-edge, eq:rec-half, eq:rec-defect | A3C6ECB7473C |
| [Offline copy](../review/2026-12-25-reconstruction.html) | 436 formulas, 23 numbered equations and 36 labels | 3E5A35016597 |
| [Energy](L17-01-energy.md) | (1)–(19) | 4E01B389CC5F |
| [Weights](L17-02-weights.md) | Sections 1–7 | 363D11CA53B8 |
| [Fresh audit](L17-03-audit.md) | Manuscript, two derivations and scope | 726A820FD2B3 |

All 436 formula annotations match the TeX. A native compiler
was unavailable, so layout and overfull boxes remain unchecked.
