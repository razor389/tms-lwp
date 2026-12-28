# L45-04 · Propagation from one trace in the integrated article

26 December 2026 · [Card](L45.md) · [Integrated §6](../review/2026-12-26-publication-04-final/sections/propagation.tex) · [Offline paper](../review/2026-12-26-publication-04.html) · [Provenance](../notes/publication-provenance.md)

**Verdict.** Accept Proposition 13 and Lemmas 14–17 under the smooth graph assumptions of §6. The argument propagates weighted separate suprema from either face with exponential dependence on the actual mass. The dispersive estimate of that mass and construction of the flow remain to be integrated.

## Reconciliation

The [geometry calculation](L45-01-chords.md) and [propagation calculation](L45-02-propagation.md) worked from earlier material before seeing the new §6. Extracts of the old statements exposed parts of the old proofs. Their separate checks use a coordinate projection and the physical inverse in the first calculation, commuting constant operators and duality for the high return in the second. The [full reader](L45-03-article.md) and [second reader](L45-03b-weights.md) were assigned the integrated text, with only the paper and shared notation as mathematical inputs.

Use the §2 chart $y=C_pX$ on the physical slices, $|p|\le A_1$, $Q_p\ge q_1>0$. Take a smooth exact graph with $0<|J|\le1$, $q=dF\in C(J,H^\infty)$, $E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$, $2/3\le\gamma\le3/4$, $\delta_p=(|p|+E)E$. Use positive component norms in $dt,dx$ and $dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$ in the averaging kernels. Fix the positive weight gaps of §4 with minimum $\kappa$.

1. For $a=2^{-j}$ and $|h|\le R_0a$, put $S=\sqrt a(B(t)+B(t'))+\sqrt{\mathcal I(q,[t,t']_*)}$. The height defect relative to $v=s_j(y)$ costs $O(aS)$ by integration along two segments. The normal derivative of the moving projection therefore costs $O(S^2)$ in the unscaled chord. With the projection now fixed, its normal component at each intermediate coarse slope costs $O(S)$. At either end this factor multiplies the normal frame increments and the Gram corrections sum absolutely at quadratic order. This gives $O(S^2/a)$ for the simultaneous derivative even for the ball or $a>|J|$. In L45-01 (3) the corresponding linear terms cancel in coordinates.
2. For $j\ge1$, $a\le |J|$, put $\xi=q(y')-v$, $d=1+\xi(U_v)$. The identity $J_*^2=1+a_v^2 H_v(\xi,\xi)/d^2$ uses the signed contraction. L45-01 (6) checks it by changing back to the physical slope. Differentiate both normalization integrals with the simultaneous derivative and the input divergence. On $I\subseteq J^\iota$ with $I'=I+\iota[0,a/8]$ subtract the input value at fixed displacement, integrate in time, then in the displacements. The term $A_a$ has integral at most $\mathcal I(q,I')/8$. Use the scalar source without inserting a second density. Restoring the coframe and applying §3 in both time orders gives the difference of norms with coefficient one and error $O((\delta_p+\mathcal I(q,I'))\mathfrak D_j(I'))$.
3. The flat completion fills the 00 component by $\operatorname{div}_x q_{\rm sp}$. Its mixed residual is $\partial_x(\partial_t q_{\rm t}-\operatorname{div}_x q_{\rm sp})$ in both slots. For a differentiated product $C\partial_iq_l$, at $l>j$ move a spatial derivative to the projection. Pair the differentiated coefficients in $L^3$ with $L^2$ into $L^{6/5}$. The output kernel in $L^{3/2}$ costs $\mu_j$, also for the ball. At $l\le j$ use $L^3$ times $L^6$ and put the derivative cost $\mu_l$ on the input. The projected residual is $O(\delta_p\mu_j\mathfrak D_j(J))$. The time separation at most $a$ pays for $\mu_j$. The tilted test L45-02 (16) illustrates why the differentiated coefficient matters for a high return.
4. The scalar factors on the travelling modes are conjugate under reversal. The transverse zero modes are unchanged. Thus the flat norms agree at the midpoint for every input, even though the graph averages can differ. The annular lower bound recovers $P_j$. Use direct short evolution for $j=0$ and $a>|J|$. Take each supremum before summing in frequency. The data leakage exponents $2-\gamma-\nu_+$ and $2+\gamma-\nu_-$ stay at least $1$ and $2$. The displacement exponents $1-\gamma-\nu_+$ and $\gamma-\nu_-$ cost $C/\kappa$ after summation.
5. Use §5 with its ball term, then absorb on intervals of mass at most $\kappa/(4C_{\rm en})$ after choosing $(A_1+\varepsilon)\varepsilon\le\kappa/(4C_{\rm en})$ for the uniform inequality constant. At most $1+4C_{\rm en}\mathcal I(q,J)/\kappa$ pieces suffice in either direction with one partition for all frequencies. Iterate on the common face traces and sum the norms over pieces. This gives
$$
 H_{\gamma,\omega}(J)+W_{\gamma,\omega}(J)
 \lesssim e^{C\mathcal I(q,J)/\kappa} E_{\gamma,\omega}(t_*).
$$
The centered weights give $\kappa\ge1/8$ and square kernel $2^{-|j-l|/4}$. The change to $0<\sigma<1$ uses monotone rescaling of capped weights above $\gamma$ and permits a threshold depending on $\sigma$.

## Review dispositions

Both fresh readers find the assigned implications supported. The first reader's short flat slab $|J|=a/100$ would have zero denominator if the averaged current were applied there. Repeat $j\ge1$, $a\le|J|$ at Lemma 16, already required where the operators are defined. The second reader identifies a collision of the partition constant and the centered envelope at $j=0$. Reserve $C_j$ for the envelope, use $C_{\rm en}$ in the partition and $R_0$ for the chord radius factor. These are the only changes from the reviewed source.

The one-dimensional wave on a tilted graph in the full report tests the linear cancellation locally and has infinite spatial energy. The pulse and closed-gap sequences there test passages between norms. The second report also checks the size of the displacement loss. These tests give no counterexample to the endpoint theorem. The earlier failed absolute differentiated estimate remains excluded.

For §11 retain the local commutator, the zero integral of the scalar kernel and the first two bounds of the averaged current. L45-01 (12)–(14) identify separate obligations for the band estimate and local comparison with a frozen plane. The matrix kernel on general one-forms changes the frame at its input, so the scalar mean-zero identity does not justify subtracting a constant there. Review those obligations with §11.

## Versions and handoff

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L45.md) | Whole card | 802B5C2C9A92 |
| [Geometry](L45-01-chords.md) | (1)–(11), §11 obligations in (12)–(14) | 2FF1826E7569 |
| [Energy](L45-02-propagation.md) | (1)–(15), tests on exact graphs | 72E327688487 |
| [Article review](L45-03-article.md) | §6 | 9373272220FB |
| [Second review](L45-03b-weights.md) | Flat comparison and summation | CD70EA6A3E40 |
| [Submitted text](../review/2026-12-26-publication-04-submitted/sections/propagation.tex) | §6 | BD7FA9EEAB30 |
| [Frozen text](../review/2026-12-26-publication-04-final/sections/propagation.tex) | §6 | 45392886B548 |
| [Master](../review/2026-12-26-publication-04-final/main.tex) | Six sections | 77B357645C92 |
| [Introduction](../review/2026-12-26-publication-04-final/sections/introduction.tex) | Draft boundary | 00D9F5FACD08 |
| [Offline paper](../review/2026-12-26-publication-04.html) | MathML | 96D1EE5D4103 |
| [Next card](L46.md) | Smoothed graph and null rays | 861380E680F0 |

The offline edition of E7CB2EB5E3EB has 1119 formulas, 137 labels and seven bibliography entries. The article is partial. Native TeX and PDF layout, completion and global audits remain pending.

The strict bootstrap still needs $\mathcal I(q,J)\le1$ and small data to imply $\mathcal I(q,J)\le1/2$ on the stated smooth graphs when $\gamma>2/3$. First [L46](L46.md) must construct null rays on the smoothed graph. For $A=\mathsf S_k F$, $M=2^k$ the next bound to integrate is
$$
 \|\partial^2 A\|_\infty+M^{-1}\|\partial_x\partial^2 A\|_\infty+
 M\|d(F-A)\|_\infty+M^2\|F-A\|_\infty
 \stackrel{?}{\lesssim}\Lambda_k .
$$
Keep the third time derivative remainder and the curvature of the actual coarse metric. No endpoint implication follows from the propagation estimate.
