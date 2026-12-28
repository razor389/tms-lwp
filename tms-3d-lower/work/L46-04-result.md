# L46-04 · Rays on the smoothed graph and the signed errors

26 December 2026 · [Card](L46.md) · [Article §7](../review/2026-12-26-publication-05-final/sections/rays.tex) · [Read offline](../review/2026-12-26-publication-05.html) · [Source map](../notes/publication-provenance.md)

**Disposition.** Accept Lemma 18, Proposition 19, §7.3, Lemma 20 and the closing calculation for a single exponential in edition 05. The correction to the curvature justification has passed a new review. These conclusions apply to the stated smooth graphs. The operator, mass improvement and construction remain to be integrated.

## Inputs and order of proof

Keep the physical foliation in the chart $y=C_pX$ of §2, $|p|\le A_1$, $Q_p\ge q_1>0$. Take a smooth exact graph on $0<|J|\le1$ satisfying $q=dF\in C(J,H^\infty)$, $E=\sup_J\|q\|_{H^{1+\gamma}}$ small and $2/3\le\gamma\le3/4$. All spacetime component estimates use positive lengths and $dt,dx$ unless the measure is displayed. Use one closed $I\subseteq J$, $d=|I|>0$, $M=2^k$, $k\ge0$, $\mathcal J=\mathcal J_k(I)$ and $D=\sqrt{Md\mathcal J}$ small for the optical family. The threshold is uniform in $k$, higher norms, labels, interval and both time directions. Keep the constants of the fixed plane family, profiles and specified derivative orders.

The [cutoff derivation](L46-02-cutoff.md) proves the input estimates independently of the optical claim. Its second part is conditional on the ray estimates. The [optical derivation](L46-01-rays.md) uses the cutoff bounds and derives the ray estimates without the correction or a later operator. Both worked from the card and edition 04. In the paper the coefficient and immersion identities, solved equation and the coarse first derivative are in §2. The acceleration bound is in §4. No mass improvement or fixed-time operator input is used.

## Reconciliation

1. For $A=\mathsf S_kF$, $v=dA$, $h=F-A$, the second derivatives of $A$ cost $\Lambda=\sum_l\min(M,\mu_l)d_l$ by projecting the solved equation on the exact graph. On $l>k$ the derivative is moved to the kernel or coefficient. Invert only the spatial gradient on those annuli to bound the height tail. The constant in $F$ survives the smoothing. The positive sequence for $\Lambda/\sqrt M$ gives equivalence of the two integrated masses after summing $k$. The frequency split at $\mu_*=M^{3/2}E_t^{-3}$ for $E_t>0$ in the proof of L46-02 (6) reproduces the $ME_t^6$ remainder in §4, including high returns to the ball. The [earlier tilt test](L20-04-result.md) excludes a uniform replacement by $C M\Lambda$ at nonzero time tilt.
2. At one interior $t_*$ with $d\Lambda(t_*)^2\le2M\mathcal J$ take $K=\Lambda(t_*)+M\mathcal J$, $R=\Lambda+K$ and $\mathcal P_M=1+Md$. Then $dK\le\sqrt2D+D^2$ and $\int_I R^2\lesssim M\mathcal J$. If $\mathcal J=0$ the whole slope vanishes there. The future root is $n_v|\zeta|_{g_v^{-1}}-\beta_v\cdot\zeta$ for the spatial Hamiltonian. A ray conserves the phase. The preliminary spatial Jacobian bound at fixed cutoff gives the first interval of inversion. In the continuation step the full optical Hessian $S$ obeys
$$
 \mathbf D^v_V S=-S H_v S-\mathbf R_v(\cdot,V,\cdot,V),\qquad
 \mathbf{Ric}_v(V,V)=(\operatorname{tr}_{\mathbf g_v}\Theta_v)
      \Theta_v(V,V)-H_v(\Theta_v(V,\cdot),\Theta_v(V,\cdot)).
$$
The signed curvature is quadratic in $a_v\partial^2 A$ even when the trace is nonzero. The bound $2C_1 K$ improves to $3C_1 K/2$ along rays. The position differential improves from distance $1/2$ to at most $1/4$ from identity. The first estimate uses $\int_I\Lambda^2\le K$ and $dK\lesssim D$, the second uses $\int_I R\lesssim D$. Uniform time continuity at fixed $M$ gives all of $I$.
3. In L46-01 the inverse position map is denoted by $Y$. In §7 it is $\partial_\eta\mathcal U$, while $Y=d\mathcal U$ is the spacetime covector. In both, $\mathcal Z$ is the derivative of the inverse with respect to the current position. Remove one label derivative of the momentum using this matrix, or one spatial derivative using the preceding Hessian bound. Commutation thus costs $C_l(R+M/\mathcal P_M)$ with bounded time integral. Commute first on $S$, then recover the coordinate derivatives of $V,W$, then commute on $\mathcal Z-I_3$. The latter has source $O_l(R+(R+M/\mathcal P_M)D)$ with zero initial value. No derivative-dependent smallness is needed. The normalization on the sphere gives $V=L'_v$, $W=n_v L_v$, $b_v^{-1}=-T_vu$ and $dV_{\mathbf g_v}=n_v b_v\,dt\,du\,d\mu_{\gamma_{AB}}$. For the two signs use the sign both outside and inside the homogeneous phase. Restricting an existing family retains its original $K,D,\mathcal P_M$.
4. The coefficient $\mathcal C=(\ell+v)(V)$ obeys $d\mathcal C=S(\cdot,U_v)+a_v^2\partial^2 A(\cdot,V)$. Thus $d\mathcal C(V)=a_v^2 A_{VV}$ by the eikonal equation. Subtracting $a_v^2 V^\rho A_{\alpha\beta\rho}$ from $\partial_{\alpha\beta}\mathcal C$ leaves $O_l(MK+R^2)$ in the scaled norms. Only the 00 row contains $a_v^2 V^0\partial_t^3 A$. For $c$ the restriction of $\mathcal C$ to the sphere, the corrected covector is $du+c\,dh+h\,dc$. Project $\mathcal E_v V$ onto the exact graph before estimating. In the principal error this removes the linear term in $dh$ and the cost $\Lambda K/M^2$. In the wave error $c\,\partial^2 F$ drops out by exact minimality, while $h H_q^{00}a_v^2 V^0\partial_t^3 A$ remains. Its integrated cost is at most $C(\mathcal J+E^6D/M)$.

In particular, for a carrier $\lambda\ge M$ these calculations give the scalar bounds
$$
 \lambda\int_I\|H_q(d\widetilde u,d\widetilde u)\|_{\infty,x,\omega}
      \lesssim(\lambda/M)\mathcal J,\qquad
 \int_I\|\square_{\mathbf g}\widetilde u\|_{\infty,x,\omega}
      \lesssim D+\mathcal J+E^6D/M .
$$
Use $\int_I\Lambda R\lesssim M\mathcal J$ for the latter. Coarse spatial derivatives and scaled angular derivatives are kept separate. Only the latter apply to the full products. The pointwise part of the [fixed-time module](../tex/fixedtime.tex) is integrated in §7 so that §8 starts at the operator step.

## Review reports and dispositions

- The [full paper-only reader](L46-03-article.md) used §§1–6 as stated and reviewed all of §7. This includes the ball, the time derivatives, both inequalities for the mass, common interior time, inversion, mixed estimates, signs, pointwise error bounds and the two examples. The local profile checks require the indicated profiles of both $A$ and $h$. Local agreement of $F$ alone would be insufficient for the nonlocal cutoff.
- The [independent optical reader](L46-03b-optics.md) took Lemma 18 as given and reviewed Proposition 19 to the end, with an independent calculation by variation of the lifted flow. Both readers found the same issue in the submitted explanation of (7.14). For instance $(dt\wedge dx^1)\otimes(dt\wedge dx^2)$ is skew in each pair but gives different $1V2V$ and $2V1V$ entries at $V=\partial_t+\partial_3$. This algebraic test concerns the explanation only. In the manuscript two antisymmetries give $-\mathbf R_{v,\beta V\alpha V}$, then (7.13) exchanges pairs to give $-\mathbf R_{v,\alpha V\beta V}$. The correction spells out both equalities. Equation (7.14) and its trace are unchanged.
- A [fresh reader of the revision](L46-03c-curvature.md) rederived (7.13)–(7.16), including the two positive connection terms, the Ricci sign, and continuation from the preliminary inverse. The local tests with nonzero trace and with a tilted plane are checks of immersion identities only. This closes the objection. The only other changes to the submitted TeX replace three sectioning commands inside the proof by bold run-in headings.
- Both initial reports identify the full-output $L^1_I L^2_x$ wave error as a later obligation. The first step on that path is the fixed-time bound below. Neither report uses the scalar inequalities to justify an operator estimate.

## Versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L46.md) | Entire card | 861380E680F0 |
| [Optical calculation](L46-01-rays.md) | (1)–(17) and tests | 864F2F6E909B |
| [Cutoff calculation](L46-02-cutoff.md) | (1)–(17) and tests | 955D74C1BF0B |
| [Full review](L46-03-article.md) | Article §7 | 7FBC0BBD170F |
| [Optical review](L46-03b-optics.md) | Proposition 19 through the correction | 246A327325F8 |
| [Curvature review](L46-03c-curvature.md) | Revised (7.13)–(7.16) | 06AC32EABAE2 |
| [Submitted text](../review/2026-12-26-publication-05-submitted/sections/rays.tex) | §7 | B4B9A3F5E1E0 |
| [Frozen text](../review/2026-12-26-publication-05-final/sections/rays.tex) | §7 | BCADC91BEE7B |
| [Master](../review/2026-12-26-publication-05-final/main.tex) | Seven sections | BE83308FFF88 |
| [Introduction](../review/2026-12-26-publication-05-final/sections/introduction.tex) | Draft boundary | 69302F79E927 |
| [Review edition](../review/2026-12-26-publication-05.html) | MathML | 82FB7C319329 |
| [Next card](L47.md) | Operator targets | E2AB2D4C6BB1 |

Assembled TeX 692AA707FFA3 has 1403 formulas, 172 labels and seven bibliography entries. The article remains partial. Native TeX, PDF layout and final cross-section audits are outstanding.

## Next unsupported step in the paper

At $M\mathcal P_M\le C_0\lambda$ and $\lambda\ge\max(2,M)$ the first operator target in [L47](L47.md) includes, for each sign, the estimate
$$
 \left\|(2\pi)^{-3/2}\int e^{\mathrm i\Phi_\epsilon(t,x,\xi)}
     \vartheta(\xi/\lambda) f(\xi)\,d\xi\right\|_{L^\infty_I L^2_x}
 \stackrel{?}{\lesssim}_\vartheta \|f\|_{L^2_\xi}.
$$
Use the entire output. The amplitude, paired kernel and smooth multiplier versions are needed before launch inversion and the integrated wave error. Neither pointwise invertibility of the flat columns nor a smallness assumption on $\lambda\|h\|_\infty$ can supply these estimates.
