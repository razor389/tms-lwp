# L54-04 · Physical cones and strong limits

27 December 2026 · [Card](L54.md) · [Integrated §15](../publication/sections/completion.tex) · [Offline reading copy](../review/2026-12-27-publication-13.html) · [Physical derivation](L54-01-cone.md) · [Completion derivation](L54-02-limit.md) · [Fresh paper-only referee](L54-03-article.md) · [Next](L55.md)

**Verdict.** Accept Propositions 40 and 41, (15.1)–(15.8), §15.3 and the closing scope statement of §1 on the precise earlier paper inputs. The referee found no substantive objection. No submitted TeX changed after review. This is an integrated section review. The earlier proofs and the final composition still require the end-to-end audits.

## Scope

Use $X=(\tau,z)$ and $y=C_pX=(t,x)$, $|p|\le A_1$, $Q_p\ge q_1>0$, $I=[-1,1]$, $5/3<r\le7/4$, $\Delta=r-5/3$, $\rho=2r-3$. Uniform thresholds use only the fixed plane family and profiles. Take two real compatible smooth physical perturbations with $\|d_X f^i(0)\|_{H^r}\le c\sqrt\Delta$. Allow different planes. For the whole difference $W=\phi^1-\phi^0$, $d_*=|\tau-\tau_0|<R$, $\tau_0,\tau\in I$, any center and radius, use positive component lengths and $dz$. Then
$$
 \begin{aligned}
 \|d_XW(\tau)\|_{L^2(B_{R-d_*})}
    &\lesssim\|d_XW(\tau_0)\|_{L^2(B_R)},\\
 \|W(\tau)-W(\tau_0)\|_{L^2(B_{R-d_*})}
    &\lesssim d_*\|d_XW(\tau_0)\|_{L^2(B_R)}.
 \end{aligned}
$$
At one plane set $a=s-1>5/3$, $r=\min(a,7/4)$ and $v=(F_1,\partial_xF_0)\in H^a$ real compatible, $e=\|v\|_{H^r}\le c\sqrt\Delta$. The slope map has a unique continuous extension in the $H^a$ topology to this closed trace set, with $q(0)=v$, $Q(P(q))\ge3Q_p/4$, vanishing curls and the distributional graph equation. In $dx,dt$ on $I$,
$$
 \begin{aligned}
 \|q\|_{X_b}+\|\partial_{t,x}q\|_{X_{b-1}}&\lesssim_b\|v\|_{H^b}
                   \quad (b=r,a),\\
 \mathcal I(q,K)&\lesssim h^\rho e^2+\Delta^{-3}h^{3\rho}e^6
                     \qquad (K\subseteq I,\ h=|K|>0).
 \end{aligned}
$$
Include $C H^a\cap C^1 H^{a-1}$ and convergence in the square root of the supremum of $h^{-\rho}\mathcal I$ on closed intervals. Keep $P_0F_0$ in the initial topology for inhomogeneous height convergence. Both comparisons of §14 extend at a common plane with the same hypotheses. The physical ball estimates extend for the two constructed limits with the small physical bounds and a common order. This does not yet give a comparison with every rough solution of the equation.

## Independent checks and dispositions

1. In (15.2) divide the stress convention of L54-01 (5) by two. The Euclidean lateral area factor is $\sqrt Q$. For spatial radial function $s_z$ one has $d\mu_\gamma=\sqrt{\det g}\,|\nabla s_z|_g\,dS_z$ by coarea. Thus the version with intrinsic area has the same sign. The multiplier is $T=-nH_0d\tau$, with the shift in (2.1). On a null side the coefficient of $|\underline L W|^2$ can vanish. The referee realized this at $p=(2,2,0,0)$ with a compactly localized null profile and arbitrarily large Hessian. In particular $H^{11}=-3$ is admissible. Use cone energy only for equality.
2. The independent proof in L54-01 rescales by $\min(R,1)$ and matches two boundary jets for extension to a common plane. The article uses the shorter path from L30. For plane distance at least $\sqrt{2q_1}$ compare volumes. Otherwise $Q(p_\theta)\ge q_1/2$ and (13.2) leaves half the available norm at every new face. The mean-free reflection incurs $O_{V,w,R}(\delta^{1/2})$ extra cost in the seam. Fix the smooth extension first, then take sufficiently many increments. Higher extension norms change only that number. The factor from comparison is used once per difference in a telescoping sum, with at most a midpoint split in time. The face and collar checks in the report support this proof directly.
3. L54-02 recovers the time derivative and treats additional observation powers. Retain just $\rho$ in the paper. At $b=r$ take $k=2$ in (15.7). For arbitrary $b=a$ choose $k>b$, with the same coefficient ball. On a Cauchy family the derivative tails and the solved equation give strong convergence, including high inputs returning to the ball. In (15.8) the observation constant may depend on the fixed gap. The short observation test in L54-03 concentrates an $H^r$-bounded velocity at scale $2^{-j}$ and gives a normalized observation of fixed size on length comparable to $2^{-j}$. Bounded trace balls alone give no uniform vanishing tails.
4. Use a contractive common multiplier for density and for the initial negative norm of a difference. In the output truncate $|\xi|^{-1}$ away from zero, then pass to the limit by monotone convergence. This proves precisely (14.1) on the extension. The further assertions in the independent notes beyond the submitted claims are outside this verdict.

## First missing comparison

For a compact spatial smoothing $S$ at $\eta=2^{-j}$ and $\partial_\tau P=\mathcal F(P)$ in the physical chart, the first consistency estimate for [L55](L55.md) at small $e=\|V\|_{H^{5/3}}$ is
$$
 \|S\mathcal F(p+V)-\mathcal F(p+SV)\|_{\dot H^{-1}}
 \stackrel{?}{\lesssim} (|p|+e)e^2\eta^{11/6}.
$$
The uniform smooth comparison on durations $(1+j)^{-1}$ needs a separate argument at $r=5/3$. Physical uniqueness, assembly, continuity and restart remain to be integrated.

## Version record

Edition 13 has assembled prefix A0A0585499D5, 19 TeX files, 41 numbered statements, 3312 formulas, 358 labels and seven references. The offline copy is for mathematical reading. Native TeX and page layout remain outstanding. No new external theorem was needed.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Smooth comparison](L53-04-result.md) | §14 | 7D40218B99F6 |
| [Physical balls](L30-04-result.md) | (1)–(2), strict branch | D05260490BD9 |
| [Completion](L31-04-result.md) | (1), strict branch | B891FCC46DD0 |
| [Independent cone](L54-01-cone.md) | §§1–4 | E8453ABD378F |
| [Independent limit](L54-02-limit.md) | §§1–5 at the lower observation power | EE2D4C51845D |
| [Article referee](L54-03-article.md) | §15 and end of §1 | 63966E1D9240 |
| [Submitted section](../review/2026-12-27-publication-13-submitted/sections/completion.tex) | (15.1)–(15.8) and §15.3 | 61C5D5860187 |
| [Final section](../review/2026-12-27-publication-13-final/sections/completion.tex) | Unchanged | 61C5D5860187 |
| [Introduction](../review/2026-12-27-publication-13-final/sections/introduction.tex) | Scope | 58E3C1B86796 |
| [Reading copy](../review/2026-12-27-publication-13.html) | Offline MathML | A4C8D6A1A5EA |
