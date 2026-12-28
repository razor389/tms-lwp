# L52-04 · Higher energies and construction at a fixed plane

27 December 2026 · [Card](L52.md) · [§13](../publication/sections/smooth.tex) · [Edition 11](../review/2026-12-27-publication-11.html) · [Current](L52-01-higher.md) · [Construction](L52-02-local.md) · [Paper review](L52-03-article.md)

**Verdict.** Accept Propositions 32–33 and Lemmas 34–35 in the integrated article. The paper-only referee checked the statements from the submitted earlier estimates. No correction to the submitted text was needed.

## Scope

Keep the physical foliation in (2.2), $|p|\le A_1$, $Q_p\ge q_1>0$, $P(q)=p+C_p^T q$, $q=dF$ and positive component norms in $dt,dx$. For compatible smooth traces $q_*=(F_1,\partial_xF_0)\in H^\infty$ take
$$
 5/3<r\le7/4,\quad \Delta=r-5/3,\qquad
 e_{\rm in}=\|q_*\|_{H^r}\le c\sqrt\Delta.
$$
The exact graph exists with $q\in C([-1,1],H^\infty)$, $Q(P(q))\ge3Q_p/4$. Each half has physical length $1/n_p$. On either half $I$ and each positive-length closed subinterval $K$ of length $h$,
$$
 \begin{aligned}
 \|q\|_{X_r(I)}+\|\partial_{t,x}q\|_{X_{r-1}(I)}
    &\lesssim e_{\rm in},\\
 \mathcal I(q,K)&\lesssim h^{2r-3}e_{\rm in}^2+
                     \Delta^{-3}h^{1+6\Delta}e_{\rm in}^6,\\
 \sup_{[-1,1]}\|q(t)\|_{\dot H^d}
    &\lesssim_d\|q_*\|_{\dot H^d}\quad(d=0,1,\ldots).
 \end{aligned}
$$
One $c$ suffices for all orders. For $F_0\in L^2$ keep $\|P_0F_0\|_2$ separately for the height. The local lemma and the conditional higher energy on a given exact graph remain available at $r=5/3$. No common interval from unweighted critical data is claimed.

## Dispositions and tests

1. L52-01 commutes the divergence and curl in their first slot. In (13.6)–(13.7) the paper instead commutes the covariant wave. Both give the signed trace $-\operatorname{tr}(H\Theta H\Theta)\Theta$, a positive Ricci action on the derivative slot and a differentiated curvature contribution. In the null jet of L52-01 §5 these last two pieces contribute $1/4$ and $1/2$ to a row of size $11/4$. At order four the separate test gives $-22$ in the cubic coefficient. Retain all triples of total order $d+1$.
2. In (13.9) first solve the temporal equations of the slope. For decreasing homogeneous indices $k,l,i$ the cubic bound after the largest $L^2$ factor and two half derivatives costs at most $2^{(l+i-2k)/2}$. Use the square of the convolution before summing in $k$, retaining negative indices, ties and low returns. L52-01 gives a second summation. The referee's concentration at scale $R$ with velocity $\epsilon R^{3/2-r}\psi(Rx)$ tests the power $\epsilon^3 R^{d+4-3r}$.
3. Normalize $D_d=1$ on a slice by spatial dilation and use (13.12) before scaling. Every point has a set of directions of at least half measure with bounded connection integral. Average the backward spatial estimate over a shell of radii and these directions. For $p_h=2d/h$ and the stated $z_h$, both $3(1/z_h-1/p_h)$ and $1-3/(2d)$ are positive. Optimizing (13.13) forces a lower bound for $\|V_d\|_2$. We kept this shorter argument and checked it against L52-01 §3. Absorbing $C_d E$ would change the quantifiers. Use (13.8) with $2S(T,e_0)d\mu_g$ and $\varrho\,dt\,dx=n\,dt\,d\mu_g$ in either direction. The mixed spacetime route of L26 is unnecessary here.
4. Use projected initial data in (13.16). Require only $\|(1-J_R)q_*\|_\infty\le\eta/8$ by taking $R$ large. The spatial block of the full inverse in the normalized chart symmetrizes the system with its shift. The outer commutator in (13.18) pays for the derivative through the transition annulus. Bootstrap just the radius and $H^3$ to time $c_* /(1+M_3)$, and propagate all higher orders on this same interval.
5. The mixed defect $((J_R)^2-1)\partial_i v_{\rm t}$ precludes use of the exact current on these cutoffs. Estimate (13.19) uses $R^{-1}(1+M_3)M_3$, sufficient for each fixed smooth datum. L52-02 obtains a stronger $R^{-2}M_3$ estimate. Neither that rate nor the real-order cutoff comparison of L27 is required. The limiting spatial rows recover $F$ with both traces. The difference equation gives local uniqueness for timelike $C^2$ competitors with slope continuous in $H^3$. Its Lipschitz integral remains in the constant.
6. Apply §12 from zero on each existing exact half. For small enough $c$ this gives $\mathcal I\le1$, the slope inside $\eta/4$ and the lower threshold for (13.3). Thus every slice on that half admits restart for at least $c_* /(1+C_3M_3)$. The common interval is independent of $M_3$ even though the local step can shrink. Counts and time suprema always use the original trace.

## First missing comparison

For two smooth data sets as in Proposition 32 on one plane the estimate
$$
 \sup_{[-1,1]}\|q^1-q^0\|_2\stackrel{?}{\lesssim}\|q_*^1-q_*^0\|_2
$$
independently of higher norms is still missing from the paper. [L53](L53.md) starts with the three-factor estimate for the Jacobi potential and then uses compatible paths. Uniform comparison, completion, general physical data and rough uniqueness remain outstanding.

The submitted and final versions have identical TeX inputs. The offline copy uses seventeen TeX files with assembled prefix BE3A611A62C5, 2806 formulas, 312 labels and seven references. The offline renderer now preserves the sans-serif symmetrizer glyph. Native layout and global mathematical review are pending.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [A priori estimate](L51-04-result.md) | §12 | EDAA714C5916 |
| [Higher energies](L26-04-result.md) | (1) | 8D54F0884F6D |
| [Smooth construction](L27-04-result.md) | (1) and common time | BB5F7BAC5AE8 |
| [Higher derivation](L52-01-higher.md) | §§1–5 | 78FD3B734F6E |
| [Local derivation](L52-02-local.md) | (1)–(10) | 591133B1D0DC |
| [Paper referee](L52-03-article.md) | Four assertions of §13 | F8788181C3DA |
| [Submitted section](../review/2026-12-27-publication-11-submitted/sections/smooth.tex) | (13.1)–(13.21) | 98B7E6FD008C |
| [Introduction](../review/2026-12-27-publication-11-final/sections/introduction.tex) | Scope | 7D39E8DAAB8F |
| [Reading copy](../review/2026-12-27-publication-11.html) | Offline MathML | 9E09F84C6957 |
