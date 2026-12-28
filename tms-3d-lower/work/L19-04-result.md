# L19-04 · Propagation from one trace

25 December 2026 · [Card](L19.md) · [Manuscript](../tex/propagation.tex)
· [Offline review](../review/2026-12-25-propagation.html)
· [Energy calculation](L19-01-energy.md) · [Weight calculation](L19-02-weights.md)
· [Independent audit](L19-03-audit.md)

**Verdict.** (L19.1)–(L19.4) hold. The first two estimates
hold at every frequency. The midpoint identity compares
norms for all inputs. The positive error sum has sharp cost
$1/\kappa$, even evaluated on exact graphs. The propagated
bound assumes a strictly positive margin and a small slope
threshold depending on that margin.

Use the [fixed chart](../notes/notation.md) $y=C_pX=(t,x)$,
$|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$
on a given smooth exact graph over a closed interval
$0<|J|\le1$. Assume $2/3\le\gamma\le3/4$ and
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$ small,
$\delta_p=E(|p|+E)$. Use $dt,dx$ in positive norms, upward
normal and the successive projection frame of [L13](../tex/frame.tex).
All four columns of $w_{ab}=\Theta(e_a,e_b)$ are included.
Use $P_j$, $\mu_j=2^j$ including the ball, $B,\mathcal I$,
$b_l,D_j$ from the card. Constants are uniform in the plane
family, $\gamma$, frequencies, truncations, orientation, length
and higher norms for fixed plane bounds, cutoffs and profiles.

## Residual and midpoint

Let $\mathcal D z=(\operatorname{div}_x z_{\rm sp},\partial_x z_0)$.
On the **undensitized** $w$, for $\Pi_j=P_j$ or the convolution
$\psi_r*$ of [chords](../tex/chords.tex) with $r=\mu_j^{-1}$,
$$
 \begin{aligned}
 \|\Pi_j(\partial_t-\mathcal D)w(t)\|_2&\lesssim\delta_p\mu_jD_j,\\
 \|\Pi_jw(t)-e^{(t-s)\mathcal D}\Pi_jw(s)\|_2
 &\lesssim\delta_p\mu_j|t-s|D_j .
 \end{aligned}                                                    \tag{1}
$$
After freezing $\mathsf F$ of [reconstruction](../tex/reconstruction.tex)
at $(0,I_4)$ and dividing by $a_0=Q_p^{-1/2}$, the residual
has only the mixed entries
$\partial_i(\partial_t q_{\rm t}-\operatorname{div}_x q_{\rm sp})$.
The parentheses and the error in $w$ are of the form
$C\partial_x q$ with $\|C\|_\infty+\|\partial C\|_3\lesssim\delta_p$.
The proof in Lemma 1 differentiates the frame product directly.
[L19-01 (1)–(6)](L19-01-energy.md) also gives the covariant
recurrence argument. Both use $\partial_t q_l=P_l\partial_t q$.
For $l>j$ use
$$
 \partial_\alpha(C\partial_i q_l)
 =\partial_i(C\partial_\alpha q_l)+
   (\partial_\alpha C)\partial_i q_l-(\partial_i C)\partial_\alpha q_l .
$$
The two products cost $O(\delta_p b_l)$ in $L^{6/5}$,
hence $O(\delta_p\mu_j b_l)$ after projection. For $l\le j$
direct differentiation costs $O(\delta_p\mu_l b_l)$.
Summing proves (1) by unitarity.

For the [sharp test (16)–(17)](L19-01-energy.md) take
an admissible pure time tilt, including zero when allowed,
and a signed low velocity of size $\alpha$ plus a bump of
width $\mu_j^{-1}$ and amplitude $\alpha\mu_j^{1/2-\gamma}$.
The low coefficient against the high Hessian gives
$\gtrsim\delta_p\mu_jD_j$ on the face for both projections.
The differentiated spatial columns there must still be kept.
This tests the first line of (1) only.

For $j\ge1$, $r\le|J|$ introduce
$T_j^\iota=\int\zeta(s)e^{\iota rs\mathcal D}\psi_r*\,ds$.
The [averaged current](../tex/chords.tex) includes conversion
of graph volume. Apply (1) to the remaining flat time shifts.
With $\iota=+,-$ on the first and second closed half,
$$
 \begin{aligned}
 \sup_{J^\iota}\|V^\iota(t)-T_j^\iota w(t)\|_2&\lesssim\delta_pD_j,\\
 \|P_jz\|_2&\lesssim\|T_j^+z\|_2=\|T_j^-z\|_2 .
 \end{aligned}                                                    \tag{2}
$$
Both stationary modes have time multiplier one. The propagating
modes exchange conjugate multipliers. The sine integral is
strictly positive for positive frequency on the test annulus,
so the operators differ. At zero the spatial multiplier vanishes.
Compare the norms on each half with coefficient one through the
common midpoint norm. Recover $P_j$ only at the end. The other
outputs use (1) directly with $\mu_j|J|\le1$.

## Propagation and the exact weight test

Let $\theta_l=\omega_l\mu_l^\gamma$ with
$0<\omega_l\le1$, $\omega_j/\omega_l\le
2^{\nu_+(j-l)_++\nu_-(l-j)_+}$, $\nu_\pm\ge0$ and
$\kappa=\min(1-\gamma-\nu_+,\gamma-\nu_-)>0$.
Use $E_{\gamma,\omega}$ for the trace norm on
$\theta_l\mu_l\|q_l\|_2$, $H_{\gamma,\omega},W_{\gamma,\omega}$
for the $\ell^2$ norms on $\theta_l b_l$ and
$\theta_l\sup_J\|P_lw\|_2$ respectively.
From either face $t_0$, Lemma 3 gives
$$
 \begin{aligned}
 W_{\gamma,\omega}&\le C E_{\gamma,\omega}(t_0)
       +C\kappa^{-1}(\delta_p+\mathcal I(J))H_{\gamma,\omega},\\
 H_{\gamma,\omega}+W_{\gamma,\omega}
   &\le C e^{C\mathcal I(J)/\kappa} E_{\gamma,\omega}(t_0).
 \end{aligned}                                                    \tag{3}
$$
Initial leakage from $l$ to $j$ after weighting costs
$O(2^{-|j-l|})$ or less by the two spatial powers at zero
and rapid decay, even through both weight equalities.
For $D_j$ the cost is at most $2^{-\kappa|j-l|}$. Apply
Young after taking the separate suprema, then use the ball
trace and [reconstruction, Lemma 1](../tex/reconstruction.tex).
Only the second line of (3) needs local absorption.
Take $\delta_p\le c\kappa$ and one partition of mass at most
$c\kappa$ per piece, using at most $1+\mathcal I(J)/(c\kappa)$
pieces. Recompute both sequences and the test choice on each
piece. Sum their norms after iterating the trace inequality.
This also works for zero mass.

The exponential envelope in Section 6 results from
$\omega_l=2^{-\nu|l-k|}$ with $0<\nu<1-\gamma$.
The same right side with an extra $C/\sqrt\kappa$ controls
$\mu_k^\gamma D_k$. For each $0<a<1$ one may shift the sequence
order to $a$ in (3) with unit weights and constants depending
on $a$, retaining the original slope hypothesis. Above $\gamma$
use the clipped growing weights in Section 6.

For one weight in the closed range let $\sigma_l=\mu_l/\theta_l$.
The norm of the positive map $(\theta_l b_l)\mapsto(\theta_j D_j)$
is comparable to the least $d\ge1$ such that, for every $l$,
$$
 \theta_{l+d}\ge2\theta_l,\qquad \sigma_{l+d}\ge2\sigma_l .       \tag{4}
$$
It is unbounded if no such $d$ exists. Both sequences are
nondecreasing. The entries are $\sigma_l/\sigma_j$ for $j\ge l$
and $\theta_j/\theta_l$ otherwise. Iteration gives the upper
bound. Failure over a stretch gives a triangle of entries at
least $1/2$. [L19-02 (14)–(16)](L19-02-weights.md) realizes
these tests by tiny separated velocity blocks on exact graphs
on $[0,1]$. Enlarging the data by $e^{2R}$ for frequency
radius $R$ in the estimate for each homogeneous term, then
rescaling, leaves $e^{(2-n)R}$ at degree $n$ and allows the
linear term to dominate. The positive sum and its row cost
can lose $1/\kappa$ and $1/\sqrt\kappa$ respectively.
No failure of signed propagation at a zero margin follows.

## First subsequent estimate

Within these seven modules the following spacetime implication
for $\gamma>2/3$ still needs proof on subintervals $I$,
$$
 \mathcal I(I)\le\eta_0\quad\Longrightarrow\quad
 \sum_j\mu_j\|P_jq\|_{L^2_I L^\infty_x}^2
       \stackrel{?}{\lesssim}_{\gamma} H_{\gamma,1}(I)^2 .
$$
The slice estimate loses $|I|\mu_j^{2-2\gamma}$ on squares.
The [internal argument](L7-04-result.md) uses scalar comparison,
dispersion, one-form transfer and a count. The next module
starts with the [coarse graph and null rays](L20.md).
No construction or general unweighted endpoint assertion
is inferred from (3).

| Document | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L19.md) | (L19.1)–(L19.4) | 03FF03B15988 |
| [Manuscript](../tex/propagation.tex) | Lemmas 1–3, Sections 5–6 | 38C7D1A39BB5 |
| [Review copy](../review/2026-12-25-propagation.html) | 313 formulas | 655C69F01B89 |
| [Energy](L19-01-energy.md) | (1)–(17) | B250BE906A2D |
| [Weights](L19-02-weights.md) | (1)–(17) | EDBF33D25DE8 |
| [Fresh audit](L19-03-audit.md) | Both notes and manuscript | D73B9B70273A |
