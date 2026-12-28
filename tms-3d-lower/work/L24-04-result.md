# L24-04 · Projected one-forms and the slope on one interval

25 December 2026 · [Card](L24.md) · [Manuscript](../tex/transfer.tex)
· [Offline review](../review/2026-12-25-transfer.html)
· [Recovery](L24-01-recovery.md) · [Transfer](L24-02-transfer.md)
· [Fresh audit](L24-03-audit.md)

## Verdict

Accept (L24.1)–(L24.3) on a given smooth exact graph. The
[three lemmas](../tex/transfer.tex) use the original physical
slices and the same anchor for both corrected signs and all
restrictions. No endpoint improvement enters. This is the
twelfth internally reviewed manuscript module.

Use the admissible plane and timelike margin of the card,
$q=dF\in C(J,H^\infty)$, $E=\sup_J\|q\|_{H^{1+\gamma}}$,
$2/3\le\gamma\le3/4$, $0<|J|\le1$. For closed $K\subseteq I\subseteq J$
of positive length let $\lambda=2^j\ge\max(2,M)$, $M=2^k$,
$r=\lambda^{-1}$, $d=|I|$, $M(1+Md)\le C_0\lambda$. Use
$\Lambda_i=\sum_l\min(2^i,2^l)\|q_l\|_\infty$,
$\mathcal J=\int_I\Lambda_k^2/M\,dt$ and
$\mathcal I(I)=\int_I\sum_l2^l\|q_l\|_\infty^2\,dt$.
Assume $E$, $D=\sqrt{Md\mathcal J}$, $(\lambda/M)\mathcal J$
and $\mathcal I(I)$ sufficiently small for the plane bounds,
profiles, $C_0$ and exponents.

Take any locally $C^1$ complex one-form through the faces with
finite $\mathcal E_K(G)=\sup_K\|G\|_2+
\|(\mathbf D^\alpha G_\alpha,dG)\|_{L^1_K L^2_x}$.
For a finite positive nonzero Borel measure $\sigma$ on $K$,
$m_r=\sup_a\sigma(K\cap[a,a+r])$, $m_T=\sigma(K)$, and
a fixed smooth **output** profile $\Pi=\pi(D_x/\lambda)$
supported on $1/2\le|\xi|/\lambda\le2$,
$$
 \begin{aligned}
 \|\Pi G\|_{L^2(d\sigma)L^\infty_x}
 &\lesssim\lambda^{3/2}\sqrt{m_r\log(1+m_T/m_r)}\,\mathcal E_K(G),\\
 \|\Pi G\|_{L^{p_t,2}(d\sigma)L^{p_x}_x}
 &\lesssim(\lambda^3 m_r)^{1/p_t}\mathcal E_K(G),
 \qquad 2<p_t<\infty,\quad 1/p_t+1/p_x=1/2 .
 \end{aligned}                                                      \tag{1}
$$
The estimates hold also with the left input replaced by the
whole array $V_j$ of (L24.3) and right norm by its $D_j(K)$.
They include shared endpoint atoms and arbitrary input frequencies.
Use $dx$ for space. For the unit ball use fixed-scale Bernstein
and $m_T^{1/p_t}$ including $p_t=2$. In particular,
$$
 \lambda\|P_jq\|_{L^2_K L^\infty_x}^2
 \lesssim\lambda\log(1+\lambda |K|)D_j(K)^2 .                       \tag{2}
$$

## Decisive steps

1. For $|K|\ge r$ use $W_b$ and $\omega_{jb}=r\min_{W_b}\Lambda_j$
   of the card. The relative slope current transports the local
   mean at the minimizing time. Summing by parts on partial
   slope differences controls every column of $e$. This costs
   $C(|p|+E)\omega_{jb}$ in the normalized local square mean.
   The square sum of $\omega_{jb}$ on common $K$ costs
   $C\mathcal I(K)$ by overlap and the kernel $2^{-|j-l|/2}$.
2. Freeze the entire projected chord at that event. In the
   projected conservative equation write
   $R^\alpha=\Pi((D^\alpha(q)-D^\alpha(v))G)$ using the density
   matrices of Section 2. Evolve
   $Z=\Pi G+D^0(v)^{-1}R^0$, restoring both end terms.
   This avoids an uncontrolled $\partial_tR^0$ and leaves only
   one spatial derivative at frequency $\lambda$. At zero slope
   the multiplier in eq:trf-inverse has smallest singular value
   at least $|r\xi|^2\cos(3/4)\cos(3/16)$ on the enlarged annulus,
   on both wave modes and both zero modes. Smooth perturbation
   and the local mean estimates give (L24.1).
3. On a source piece $P$, project the averaged field sharply
   to $[a\lambda,b'\lambda]$. Its complementary energy costs
   $C(a^2+(b')^{-2}+(|p|+E)E)E_G(P)$. Choose a time on each
   closed half by spatial curl averaging. The two transverse
   errors cost together at most $4\mathcal F_{G_*}(P^\iota)/
   (a\lambda |P|)$, with $\mathcal F$ the integrated source.
   If $a\lambda|P|<1$ use Bernstein before comparison.

   Use the L22 minimum norm lift at these times, both signs,
   full leakage including low output, L23 observation and L16
   energy on the remainder. For the finite supremum of ratios
   in (1) the coefficient is bounded by
   $$
    C\big(\sqrt{2/N}+\sqrt{2N}\,\beta_*\big),\quad
    \beta_*=C(a^2+(b')^{-2}+(|p|+E)E+\mathcal I(I))
       +C_{\rm band}(E+D+(\lambda/M)\mathcal J).
   $$
   The first $C$ is independent of the band. Cut into $N$ equal
   source integrals and use subadditivity of squared observations
   on covers. Choose $N$ first, then the band, then the graph and
   budget thresholds, to get a coefficient below $1/2$.
4. In one frame column subtract $w^0=\mathsf S_{j-4}w(t)$,
   held fixed in time at the observation event, or zero for $j<4$.
   In eq:trf-w the connection now multiplies $w-w^0$.
   The surviving spatial derivative on $w^0$ gains the coefficient
   variation after projection. When returning to coordinates
   the coefficient tail costs $C(|p|+E)rD_j$ in $L^2$ and
   $\|w^0\|_\infty\lesssim r^{-1}\omega_{jb}$. The low-low
   product has disjoint support from the output.
   The separate derivations subtract a constant frame array
   at a point. The manuscript gives the full low-function
   version so the conservative and support calculations are explicit.

## Limits and handoff

The flat divergence-free examples in Section 5 rule out
omitting spatial curls and prescribing the face in the
$1/(a\lambda|P|)$ selection gain. [L24-01](L24-01-recovery.md)
tests replacing cell minima by maxima, the size of the error
for this inverse and the failure of a whole-column estimate
when $3/p_t<1$. The slope row in (2) comes from the projected fields in (1)
with ordinary time measure.

The first calculation in [L25](L25.md) is the optimized count
(L25.1) for (2). At $\sigma=1/2$, $h=|K|$, test
$$
 N_j\lesssim 1+\lambda^{1/3}R_j,\qquad
 \|R\|_{\ell^{3/2}}\lesssim h^{1/3}\mathcal I(K)^{2/3}.
$$
This concerns the main observations, beyond the common-interval
sum of recovery errors. The equality case of the unweighted
mass estimate remains open.

Separately L24-02 (16) would suffice to use the original D3
grid. [D-24 (18)](M0.D-24-current.md) and its
[review](M0.D-26-audit.md) invalidate that uniform bound.
The packing inequality (17) concerns the norm on **all** labels
with the anchor fixed. It gives a sufficient aggregate test,
still open. The [signed work estimate](M0.D-25-pairing.md)
alone gives no substitute for the source norm in the residual
argument.

The offline review copy has 488 formula trees, 30 numbered
equations and 40 labels matching the TeX source. Native TeX
layout remains unchecked.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L24.md) | (L24.1)–(L24.3) | B2EFD5DCE86C |
| [Manuscript](../tex/transfer.tex) | Lemmas 1–3 and eq:trf-slope | CD946C94DD26 |
| [Recovery](L24-01-recovery.md) | (1)–(16) and tests | 64A3688901DD |
| [Transfer](L24-02-transfer.md) | (1)–(17) | 51CD80B0AD54 |
| [Audit](L24-03-audit.md) | Recovery, observation, actual fields and scope | 5D00651221AF |
| [Next calculation](L25.md) | (L25.1)–(L25.3) | 7AC6EBBE6EA7 |
