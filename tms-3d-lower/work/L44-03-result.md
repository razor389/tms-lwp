# L44-03 · Recovering the slope with separate frequency suprema

26 December 2026 · [Card](L44.md) · [Integrated section](../review/2026-12-26-publication-03-final/sections/reconstruction.tex) · [Offline paper](../review/2026-12-26-publication-03.html) · [Provenance](../notes/publication-provenance.md)

**Verdict.** Accept Proposition 10 and Lemmas 11–12 for the closed weight range in §5. The two independent calculations support both equalities in the weight conditions, including simultaneous equality. The positive displacement matrix in §4 still needs both gaps open. Propagation of the separate frequency suprema from one trace remains an obligation of §6.

## Scope and reconciliation

Use the smooth exact graph and normalized slices of §4, $|p|\le A_1$, $Q_p\ge q_1>0$, $0<|J|\le1$, $q=dF\in C(J,H^\infty)$ and $\sup_J E_t\le\varepsilon$, $E_t=\|q(t)\|_{H^{1+\gamma}}$, $2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$. The coefficient arguments stay in their fixed neighborhood by decreasing the slope threshold once, uniformly in the admissible plane family. Take $t_*$ arbitrary on any nonempty closed $I\subseteq J$, even a singleton. The norms use $dx$ and separate time suprema. No mass bound enters.

1. [Independent derivation](L44-01-weight.md) (1)–(5) uses two scaled spatial derivatives on the successive coefficient increments. The [article referee](L44-02-article.md) also derives the estimate by interpolating the last tangent projection. The integral of the differential along the straight segment in the paper gives the same difference. The factor $|p|+E_t$ follows from the metric differential at fixed frame product, the log derivative $d\log a_v[h]=-h(U_v)$ and $U_{s_l}$ on the frame product increment. This gives $K_A\le\delta_p$ for the frame, inverse, volume and three specified maps, also their fixed products. At zero tilt this is quadratic. The general coefficient bound uses $K_A\le E$. Bounded derivatives through order three suffice. Keep the estimate on the increments themselves for L24 eq:trf-tails.
2. For $|j-k|\le3$ the Hölder moment of the projection kernel costs $O(\mu_j^{-\delta})$. For $|j-k|\ge4$ the term $A P_jv_k$ vanishes. The coefficient is restricted by the other term to $[3\mu_h/8,17\mu_h/8]$ in radius, $h=\max(j,k)$. This gives
$$
 \|[P_j,A]v_k\|_2\lesssim K_A\mu_h^{-1-\gamma}
                \mu_{\min(j,k)}^{3/2}\|v_k\|_2 .
$$
The smaller frequency pays for Bernstein on the input or the $L^2$ kernel on the output, including the ball. After the weight ratio the exponents are $3/2-\gamma-\nu_+\ge1/2$ and $1+2\gamma-\nu_-\ge1+\gamma$. This proof takes the time supremum separately on each pair. It controls the entire commutator and allows weights tending to zero.
3. Apply the multiplier estimate before any geometric propagation. Fill the time row on the full solution with its shift term. Then use $w=e^T\Theta e$ and the inverse maps, which recover $\partial q$ with the same norm. The smooth inputs are in $C(I,H^\infty)$ by bounded smooth frame convergence and the solved equation. On the ball integrate $P_0\partial_t q$ in either orientation. One obtains
$$
 \|b(I)\|_{\gamma,\omega}\simeq\|q\|_{X_{1+\gamma,\omega}(I)}
 \simeq\omega_0\|P_0q(t_*)\|_2+\|w\|_{X_{\gamma,\omega}(I)} .
$$
No inverse derivative at zero or interchange of suprema and square sums occurs.

## Objections and limits

The article-only report uses section-local numbers 5.1–5.3 in the order of statement. In the paper these are Proposition 10, Lemma 11 and Lemma 12. No mathematical objection remains. Its notation objection is valid. The letter $\mathcal L_q$ already denotes the vertical linearization in §2. Rename the algebraic completion to $\mathsf C_v$ in §5. The final source differs from the reviewed one only by the three replacements of this symbol, verified by byte comparison.

The referee tests the entire commutator output on Fourier inputs, including a case with $P_j(Av_k)=0$ but $A P_jv_k\ne0$. Its low frequency test exhibits the cost of losing the trace. These are tests of the analytic inferences. The separate smooth graph calculations in L44-01 and [L17](L17-04-result.md) concern the failed absolute source estimate with a derivative on $w$. The latter failure remains in force. No sharpness or signed energy obstruction is added to the article.

## Versions and handoff

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L44.md) | Scope | 586D63353AC2 |
| [Independent calculation](L44-01-weight.md) | (1)–(8) | 40FAEEF7942D |
| [Article review](L44-02-article.md) | All three statements | DC2C7ACC85CF |
| [Submitted text](../review/2026-12-26-publication-03-submitted/sections/reconstruction.tex) | §5 | 1A89303312FE |
| [Frozen text](../review/2026-12-26-publication-03-final/sections/reconstruction.tex) | §5 | 49DC7541BDA3 |
| [Master](../review/2026-12-26-publication-03-final/main.tex) | Five sections | 9E059A3D0778 |
| [Introduction](../review/2026-12-26-publication-03-final/sections/introduction.tex) | Draft boundary | 9EF0D1E1E845 |
| [Offline paper](../review/2026-12-26-publication-03.html) | MathML | 51D6386B79E1 |
| [Next card](L45.md) | First projected difference | 802B5C2C9A92 |

The offline edition of 83D264910A37 has 795 formulas, 93 labels and seven bibliography entries. The paper remains partial. Native TeX compilation, PDF page and warning review, proof completion and global audit are outstanding.

For [L45](L45.md) the first missing calculation in the article is the simultaneous derivative of a projected chord at length $a$,
$$
 |(e_c^y+e_c^{y'})\theta_j|\stackrel{?}{\lesssim}
 B(t)^2+B(t')^2+a^{-1}\mathcal I(q,[t,t']_*).
$$
This must lead through a normalized average, its current and comparison across the two half intervals to a frequency envelope from one face.
