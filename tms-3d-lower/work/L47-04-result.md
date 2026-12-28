# L47-04 · The paired kernel on one graph slice

26 December 2026 · [Card](L47.md) · [Article §8](../review/2026-12-26-publication-06-final/sections/operators.tex) · [Offline paper](../review/2026-12-26-publication-06.html) · [Provenance](../notes/publication-provenance.md)

**Disposition.** Accept Proposition 21, (8.1)–(8.19) on their stated domain. The two independent calculations and two fresh article readers agree on all three estimates. Edition 06 repeats the frequency restriction in the separated cube calculation. No new mathematical assumption or external theorem enters.

## What is established

Keep the physical foliation in the plane chart (2.2), $|p|\le A_1$, $Q_p\ge q_1>0$, and the smooth exact graph (2.10) on $0<|J|\le1$. Let $q=dF\in C(J,H^\infty)$, $2/3\le\gamma\le3/4$ and $E=\sup_J\|q\|_{H^{1+\gamma}}$. On the closed $I\subseteq J$ of length $d>0$ keep the common launch of (7.5), $M=2^k\ge1$, $\mathcal P_M=1+Md$, $D^2=Md\mathcal J_k(I)$ and both signs from §7. Assume $E,D$ sufficiently small, $\lambda=2^j\ge\max(2,M)$ and $M\mathcal P_M\le C_0\lambda$. Constants allow the plane bounds, fixed profiles, annuli, $C_0$ and specified derivative orders. There is no upper restriction on $\lambda/M$, smallness of $(\lambda/M)\mathcal J$ or dependence on higher graph norms.

With $h=F-\mathsf S_k F$, $\tau$ as in (8.3), $\theta\in[0,1]$ the interpolation parameter in (8.2), and $|\cdot|_{l,M}$ the suprema through total order $l$ in (8.4) before inserting either height, the result is
$$
 \begin{aligned}
 \|\mathcal T_\theta[\sigma]\|_{L^2_\xi\to L^2_x}
 &\lesssim|\sigma|_{9,M},\\
 \|\mathcal K_\theta[B]\|_{L^2_y\to L^2_x}
 &\lesssim|B|_{9,M},\\
 \|\mathcal K_\theta[G(\xi/\lambda)]-G(D_x/\lambda)\|_{2\to2}
 &\lesssim (D+\tau)\|G\|_{C^{10}},\qquad
 \tau\lesssim EM^{1/2-\gamma}.
 \end{aligned}
$$
Use the smooth annular profiles of the proposition, $d\xi=\rho^2d\rho\,d\omega$ and the whole spatial output in $dx$. The paired assertions are for a single time and common sign. Uniformity includes either face and restrictions with the original family. No time maximal operator, estimate for opposite signs in one paired kernel or sum over new launches is involved.

## Reconciliation and review decisions

1. Both [the chord derivation](L47-01-chord.md) and [the summation derivation](L47-02-boxes.md) use the unscaled first frequency derivative at $\eta=\epsilon\xi/\lambda$. With the row convention of §7, $\partial_x\Psi-\xi=(\mathcal Z-I_3)^T\xi$. The time root has principal value $-\epsilon\rho$. The small coefficient is the mixed Hessian error. The height column itself may be of size $\lambda$ on a tilted plane. Section 7 gives the exceptional third time derivative used in (8.7), without the sharper tail-dependent refinement of L21.
2. The split at $h(y)C(x,\xi)$ makes the columns of $\partial_\xi p_c$ affine in the same vector $a$. Replacing a column by $p_c$ preserves this structure. With output rows for $A_\theta=\partial_\xi\Xi_\theta$, the flux uses $\operatorname{adj}(A_\theta)p_c$. The frequency derivative on the profile enters with a minus sign. Under $\Xi_\theta=(1+\theta c_1)\xi$ one obtains the infinitesimal multiplier $-3c_1g-c_1\xi\cdot\partial_\xi g$. This tests both contributions of (8.12).
3. We use the eight-variable argument twice, consolidating the separate local and distant product expansions of L21. For $W_\lambda=(1+|\xi|^2/\lambda^2)^{-2}$, the squared norm $H_*$ of the weighted column, taken in supremum over cubes and interpolation parameters, is at most $(\lambda/M)^3/(8\pi)$ by the Hilbert–Schmidt bound. This is the square of the quantity in L47-01 (5). For the two-box estimate sum Fourier modes at fixed $\xi$, then integrate using the two local adjoints. The weights $\langle n\rangle^{-5}$ sum over $\mathbb Z^4$. Apply this to the constant and linear coefficients after division by $W_\lambda$, using the representation (8.9) only on the linear terms. Thus $H_*\le1+C(D+\tau)H_*$. The bound at truncated radii costs $O(L^3 W_\lambda(L))$ per face and vanishes at both limits. The whole-frequency argument needs only spatial and height derivatives of the divided coefficients.
4. For far cubes, the separate height variables preserve the lower bound for $\mathcal D_e\Omega_\theta/R_0$. Four integrations in frequency and five box derivatives cost nine in total. The remaining lattice weight has exponent four in dimension three. Exhaustion on restricted outputs gives the paired result first, then the column. In (8.19) the profile pays for one more derivative since the replaced column contains $p_c$. All modulations act on full $L^2$.
5. The [paper-only referee](L47-03-article.md) supports all statements and suggests repeating the annular restriction immediately before (8.18). Adopted. Higher frequency derivatives in this estimate are on the fixed annulus. The all-radius argument uses degree zero with only spatial derivatives. The [second reader](L47-03b-pair.md) checks (8.12)–(8.19), including the precise two sums, interpolation and exhaustion. There are no outstanding objections to §8. The full referee's disjoint frequency test has modes of size $R^{-5}$, one per frequency set on a shell of radius $R$ in dimension eight. The sum of separate coefficient suprema grows like $R^3$. This explains the order of (8.15).

The [L21 verdict](L21-04-result.md) retains two exact tests. The scalar majorant $\tau^{18}\mathcal P_M^3\lesssim D+\tau$ can fail. A sharp incoming profile can invalidate the compressed comparison and projected lift. These concern different assertions. A sharp projection of the data with a smooth larger input plateau remains available. L47-02 also tests just the first Taylor term on a tilted slice. The optional analytic construction and alternate interval count in L47-01 are outside this disposition.

## Versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L47.md) | Statement | E2AB2D4C6BB1 |
| [Chord](L47-01-chord.md) | (1)–(5) and separated boxes | 59FAD0B020EA |
| [Summation](L47-02-boxes.md) | (1)–(3) and global bounds | 578878D5D2D3 |
| [Full review](L47-03-article.md) | §8, 13 digest checks | 2E6C7C7C20C6 |
| [Pair review](L47-03b-pair.md) | (8.12)–(8.19) | 6A66056E7568 |
| [Submitted §8](../review/2026-12-26-publication-06-submitted/sections/operators.tex) | Proposition 21 | A25402A928A8 |
| [Frozen §8](../review/2026-12-26-publication-06-final/sections/operators.tex) | Fixed annulus repeated | 760751259D08 |
| [Master](../review/2026-12-26-publication-06-final/main.tex) | Eight sections | 7846316B3C46 |
| [Introduction](../review/2026-12-26-publication-06-final/sections/introduction.tex) | Scope of draft | 1FFA500FBFD7 |
| [Offline paper](../review/2026-12-26-publication-06.html) | MathML | 9E29439E88E3 |
| [Next card](L48.md) | Two rows and forcing | 786F65362912 |

The assembled TeX has prefix 121D8594182C, 1603 formulas, 197 labels and seven bibliography entries. The independent mathematical reviews are local. Native compilation and PDF layout, global proof review and the remainder of the article are outstanding.

## First missing implication

With the definitions in [L48](L48.md), the next target is
$$
 \sup_{t\in I}\|\mathcal B_t\mathcal A_t^*-\mathcal M(D_x/\lambda)\|_{2\to2}
 \stackrel{?}{\lesssim}_\vartheta E+D .
$$
Both Cauchy entries, the complementary gradient and the integrated wave error must be recovered. The strict proof uses the latter in [the one-form comparison](../tex/transfer.tex) at eq:trf-comparison. The pointwise bounds (7.25) do not justify treating the entire error as an amplitude with nine scaled spatial derivatives. For example, take $a_q^2\partial_\alpha h\,\partial_\beta h$ outside and estimate the column with $V^\alpha V^\beta$ inside. All components, both signs and the exceptional time row still need to be checked in §9.
