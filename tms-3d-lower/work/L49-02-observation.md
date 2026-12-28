# L49-02 · Observation of the five comparison rows

26 December 2026 · [Card](L49.md) · [Article](../publication/main.tex) · [Previous tests](L23-04-result.md)

**Conditional conclusion.** The angular strip estimate on the card and §§7–9 give both time bounds there for the actual column on every measurable set. Only the strip estimate is assumed beyond the article. The proof uses ordinary Lebesgue time. A flat test below gives the logarithm for a single interval even with the full smooth profile.

## Inputs

Use the [slice-preserving chart](../publication/sections/geometry.tex) of §2, `eq:chart`, `eq:smooth-class`. Thus $|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$ on a smooth exact graph, $0<|J|\le1$, $2/3\le\gamma\le3/4$ and $E=\sup_J\|q\|_{H^{1+\gamma}}$ is small. Use $dt,dx$, positive component norms and complex Hilbert adjoints. On a closed $I\subset J$ with $d=|I|>0$ take
$$
 M=2^k\ge1,\quad \lambda=2^j\ge\max(2,M),\quad
 M(1+Md)\le C_0\lambda,\quad
 \mathcal J=\int_I\Lambda_k^2/M\,dt,\quad
 D=\sqrt{Md\mathcal J}\ll1,\quad (\lambda/M)\mathcal J\le C_1 .
$$
Here $\Lambda_k=\sum_{l\ge0}\min(M,2^l)\|P_lq\|_\infty$. Keep one common interior $t_*$ with $d\Lambda_k(t_*)^2\le2M\mathcal J$, including on restrictions. For $A=\mathsf S_k F$, $v=dA$, $h=F-A$ and $u(t_*,x,\omega)=x\cdot\omega$, use $L'_v=H_vdu$, $b_vL'_v=T_v+N_v$, $b_v^{-1}=-T_v u$ and $\widetilde u=u+hc$ with $c=(\ell+v)(L'_v)$. By [§7](../publication/sections/rays.tex), `eq:height-bounds`, `eq:ray-estimates`, `eq:vertical-jets`,
$$
 |d\widetilde u|\le |du|+|c\,dh+h\,dc|\lesssim 1+\Lambda_k/M\lesssim 1.
$$
No flux through a characteristic sheet occurs in either sign. The adjoint pairs the labels in $d\xi$ and the observations in $dx$ or at points. The corrected differential need not be null.

For events $X_1=(t,x)$, $X_2=(s,y)$ put $S_0=|t-s|+|x-y|$ and $f_0(\omega)=\widetilde u(X_1,\omega)-\widetilde u(X_2,\omega)$. The sole extra input is
$$
 \big|\{\omega\in\mathbb S^2:|f_0(\omega)|\le\nu\}\big|
 \lesssim \min(1,\nu/S_0),\qquad S_0>0,\quad \nu\ge\lambda^{-1}. \tag{1}
$$
The measure is surface area. Constants allow the fixed plane bounds, profiles, band, $C_0,C_1$ and indicated exponents, uniformly in the two scales, $I$, the common anchor, signs, sets and higher graph norms.

## One slice and mixed Hölder

Use [§8](../publication/sections/operators.tex), `eq:op-pair`, and [§9](../publication/sections/waves.tex), `eq:wave-rows`, `eq:wave-columns`, `eq:wave-bounds`. At $\xi=\epsilon\rho\omega$, $z=\rho/\lambda$, $\epsilon=\pm1$, put
$$
 B_\epsilon(X_1,z,\omega)=
 (1,-\epsilon z\,\partial_t\widetilde u,\mathrm i\epsilon z\,\partial_x\widetilde u)^T .
$$
The velocity entry includes the factor $\mathrm i$ in (9.1). For any one entry $a$ let
$$
 \mathcal T_a(t)f_\epsilon(x)=(2\pi)^{-3/2}\int
 e^{\mathrm i\epsilon\rho\widetilde u(X_1,\epsilon\xi/\rho)}
 \vartheta(z) B_{\epsilon,a}(X_1,z,\epsilon\xi/\rho)\,f_\epsilon(\xi)\,d\xi .
$$
The sign is fixed. The real radial plateau $\vartheta$ is smooth and compactly supported away from zero. For the calculation only, one can multiply the input by a measurable mask of modulus at most one, independent of $\rho$, supported on a set of area at most $4\pi\alpha^2$, $0<\alpha\le1$. Full aperture means $\alpha=1$ with no mask. The label change for $\epsilon=-1$ preserves area.

The fixed-time $L^2_\xi\to L^2_x$ norm is bounded by §9, also after masking the input. Since $d\xi=\rho^2d\rho\,d\omega$, Cauchy–Schwarz costs $(C\lambda^3\alpha^2)^{1/2}$ into $L^\infty_x$. Put $a_t=1/p_t$, $1/p_x=1/2-a_t$, $2\le p_t<\infty$. Spatial Hölder followed by the time supremum gives for every measurable $S'\subset I$ of length $d'$
$$
 \|\mathcal T_a f_\epsilon\|_{L^{p_t}_{S'}L^{p_x}_x}
 \lesssim (\lambda^3\alpha^2 d')^{a_t}\|f_\epsilon\|_2 . \tag{2}
$$
The bound is sharp for $\lambda\alpha^2 d'\le1$ on intervals. For larger sets this argument alone loses $(\lambda\alpha^2 d')^{a_t}$ against $\lambda^{2a_t}$. No output support, spatial Bernstein on the comparison wave or projection of the gradient was used.

## The equal-sign kernel

On compact spatial tests, by Fubini the kernel of $\mathcal T_a(t)\mathcal T_{a'}(s)^*$ relative to $dy$ is
$$
 \frac{\lambda^3}{(2\pi)^3}\int_{\mathbb S^2}\!\!\int_0^\infty
 e^{\mathrm i\epsilon\lambda z f_0(\omega)}
 z^2\vartheta(z)^2 B_{\epsilon,a}(X_1,z,\omega)
 \overline{B_{\epsilon,a'}(X_2,z,\omega)}\,dz\,d\omega . \tag{3}
$$
For masks include their product with the second conjugated, evaluated at $\epsilon\omega$. The radial factor in (3) is $z^{2+m}\vartheta(z)^2$ times a bounded coefficient, where $m=0,1,2$ counts differentiated rows. Its first two derivatives have uniformly bounded $L^1_z$ norm. Two integrations by parts for $\lambda|f_0|>1$ and absolute integration otherwise give $C(1+\lambda|f_0|)^{-2}$ before angular integration. The masks cost at most their common area.

For the full sphere, separate $|f_0|\le1/\lambda$ and $2^{l-1}<\lambda|f_0|\le 2^l$, $l\ge1$. By (1) the sum for $\lambda S_0>1$ is at most
$$
 C\sum_{l\ge0}2^{-2l}\min(1,2^l/(\lambda S_0))
 \le \frac C{\lambda S_0}\sum_{l\ge0}2^{-l}.
$$
For $\lambda S_0\le1$ use just volume, including coincidence. Consequently
$$
 |K_{aa'}(X_1,X_2)|
 \lesssim\lambda^3\min\{\alpha^2,(1+\lambda S_0)^{-1}\}
 \lesssim \frac{\lambda^3\alpha^2}{1+\lambda\alpha^2|t-s|}. \tag{4}
$$
For an angular partition with $\sum_\kappa |m_\kappa|^2=1$, one recovers (3) by summing the matched products inside the integral. A triangle sum of cap norms would spend the aperture gain. At aperture $\min(1,(\lambda d)^{-1/2})$ the transverse radius is $\max(\lambda^{-1},\sqrt{d/\lambda})\lesssim M^{-1}$, but no packet decomposition is required.

On the plane $q=0$ the phase is $x\cdot\xi-\epsilon\rho(t-t_*)$. Opposite signs at $x=y$, $t+s=2t_*$ give a first-row product of size $c_\vartheta\lambda^3$ even for $\lambda|t-s|\gg1$. The direct sum input has no such cross term. We estimate each sign separately.

## Measurable times

Set both costs to zero for $d'=0$. Compact label support and the row bounds give continuity in $(t,x)$ by dominated convergence, even for $L^2$ inputs. Spatial norms are measurable by exhaustion. If $X(t)$ is any measurable spatial sample, test $(\mathcal T_a(t)f_\epsilon)(X(t))$ against $H\in L^2(S')$. Its adjoint squared norm is the double integral of the sampled kernel against $\overline{H(t)}H(s)$, justified by the pointwise bound and $H\in L^1$. For each $t$,
$$
 \int_{S'}\frac{\lambda^3\alpha^2\,ds}{1+\lambda\alpha^2 |t-s|}
 \le 2\lambda^2\log(1+\lambda\alpha^2 d').
$$
On each side of $t$ move the observed set up to $t$ using monotonicity. The same bound holds with $t,s$ exchanged. Use $2|H(t)H(s)|\le |H(t)|^2+|H(s)|^2$, then duality. For each given $f_\epsilon$, take the first maximizer of the absolute value over successively larger finite subsets of a countable dense spatial set. The choice is measurable, and monotone convergence gives
$$
 \|\mathcal T_a f_\epsilon\|_{L^2_{S'}L^\infty_x}
 \lesssim\lambda\sqrt{\log(1+\lambda\alpha^2 d')}\|f_\epsilon\|_2 . \tag{5}
$$
Spatial continuity identifies the supremum with the essential supremum. This avoids any dual identification for $L^\infty_x$.

Now take $2<p_t<\infty$, $\beta=2/p_t$, $r=p_x'$. The product in (3) has $L^1\to L^\infty$ bound $A_0=C\lambda^3\alpha^2/(1+\lambda\alpha^2|t-s|)$ and $L^2\to L^2$ bound $B_0=C$ by factorization. The $L^r\to L^{p_x}$ bound is
$$
 C_{p_t} A_0^\beta B_0^{1-\beta}
 \lesssim_{p_t}\lambda^{4/p_t}|t-s|^{-2/p_t}\qquad(t\ne s). \tag{6}
$$
For an elementary interpolation proof, take two compact simple tests of unit $L^r$ norm with dyadic level sets $E_n,F_m$ at heights $[2^n,2^{n+1})$ and $[2^m,2^{m+1})$. The masses $u_n=2^{rn}|E_n|$, $v_m=2^{rm}|F_m|$ each sum to at most one. For $l=n+m$, sum the two pairing bounds using $\sum_n u_n v_{l-n}\le1$ and $\sum_n\sqrt{u_n v_{l-n}}\le1$. This costs
$$
 C\sum_{l\in\mathbb Z}
 \min(A_0\,2^{(1-r)l},B_0\,2^{(1-r/2)l})
 \lesssim_r A_0^{2/r-1}B_0^{2-2/r}.
$$
Split where $2^{rl/2}=A_0/B_0$. The two tails converge since $1<r<2$ and $2/r-1=\beta$. The first expression in (6) also controls equal times.

Take a simple spacetime test $G_0$ with bounded spatial support, put $H(t)=\|G_0(t)\|_r$ on $S'$ and extend by zero. Using the adjoint squared norm again with (6) gives
$$
 \left\|\int_{S'}\mathcal T_a(t)^* G_0(t)\,dt\right\|_2^2
 \lesssim_{p_t}\lambda^{4/p_t}
 \iint H(t)H(s)|t-s|^{-\beta}\,ds\,dt .
$$
The time diagonal has zero product measure. For $E_n=\{2^n\le H<2^{n+1}\}$, set $u_n=2^{p_t'n}|E_n|$. On $E_n\times E_m$ integrate first in $s\in E_m$ at cost $C_\beta |E_m|^{1-\beta}$ by monotonicity on each side. By symmetry the last integral is bounded by a constant times
$$
 \begin{aligned}
 \sum_{n\ge m}2^{n+m}|E_n||E_m|^{1-\beta}
 &=\sum_{n\ge m}2^{-(p_t'-1)(n-m)}u_n u_m^{1-\beta}\\
 &\lesssim_{p_t}\Big(\sum_n u_n\Big)^{2-\beta}
 \le C_{p_t}\|H\|_{p_t'}^2 .
 \end{aligned}
$$
Here $p_t'(2-\beta)=2$. Bound the smaller-level mass by the total, then sum the geometric series. Duality and density of the tests yield the large-set bound. The output already has finite mixed norm by (2). Combining with (2) gives
$$
 \|\mathcal T_a f_\epsilon\|_{L^{p_t}_{S'}L^{p_x}_x}
 \lesssim_{p_t}\lambda^{2/p_t}
 \min(1,(\lambda\alpha^2 d')^{1/p_t})\|f_\epsilon\|_2 . \tag{7}
$$
The singular integral argument would fail at $\beta=1$. Keeping the bounded kernel at short separations in (5) is essential. Set $\alpha=1$ and use the triangle inequality over the five rows and $\sum_\epsilon\|f_\epsilon\|_2\le\sqrt2\|f\|_2$ to obtain the two asserted bounds for $\mathcal B_t f$ with the full spatial output.

## A direct flat check of the powers

Take $q=0$ in any allowed plane chart, $M=1$, $\lambda$ large and $S'=[0,d']\subseteq I=[0,d]$. The budgets vanish. Absorb the shift $t_*$ in the input. For the positive sign take the normalized indicator of a subannulus of the plateau and a cap of aperture $c\alpha$ about the first coordinate axis. Its volume is comparable to $\lambda^3\alpha^2$. For
$$
 0\le t\le c'\min(d',(\lambda\alpha^2)^{-1}),\quad
 |x_1-t|\le c'/\lambda,\quad |x_\perp|\le c'/(\lambda\alpha)
$$
the phase is small by $|\omega_1-1|\lesssim\alpha^2$. For fixed small $c,c'$ the value row is at least $c''\lambda^{3/2}\alpha$ in modulus. The spatial box has volume comparable to $\lambda^{-3}\alpha^{-2}$. This proves sharpness of (7) on intervals and of (5) in the short regime.

Here is a separate lower bound for (5) at full aperture. Work directly with the full scalar profile or the velocity row. Sample
$$
 X(t)=(t,\eta\lambda^{-1}W_{\lfloor\lambda t\rfloor},0),
$$
where $W_0=0$ and the increments are independent uniform signs. Take $0<\eta\ll1$ fixed. Write $k_0=\lambda|t-s|$, $R_0=\lambda|X(t)-X(s)|$, $n_0=|\lfloor\lambda t\rfloor-\lfloor\lambda s\rfloor|$. Then $R_0^2=k_0^2+\eta^2 Y^2$ with $Y$ distributed as $W_{n_0}$. By spherical integration the real part of (3) along this sample, for the same row twice and $k_0>0$, is
$$
 \frac{\lambda^3}{4\pi^2 R_0}\int_0^\infty
 z\,\vartheta(z)^2 w(z)
 \big[\sin(z(R_0-k_0))+\sin(z(R_0+k_0))\big]\,dz,\quad
 w(z)=1\ \text{or}\ z^2 .
$$
For $k_0\ge2$ the second sine costs $O_\vartheta(\lambda^3/k_0^2)$ by one radial integration by parts. Set $D_0=R_0-k_0$. Expansion of the second and fourth powers gives $\mathbb E Y^2=n_0$ and $\mathbb E Y^4=3n_0^2-2n_0$, with $k_0/2\le n_0\le 2k_0$. Using $R_0+k_0\le2R_0$ and $D_0=\eta^2Y^2/(R_0+k_0)$,
$$
 \begin{aligned}
 \mathbb E(D_0/R_0)&\ge
 \frac{\eta^2 n_0}{2k_0^2}
 -\frac{\eta^4\mathbb E Y^4}{2k_0^4},\\
 \mathbb E(D_0^2/R_0)&\le\frac{\eta^4\mathbb E Y^4}{4k_0^3}.
 \end{aligned}
$$
The first line uses $(1+x)^{-1}\ge1-x$ for $x\ge0$. Since $\sin y\ge y-y^2/2$ for $y\ge0$, the expected first sine divided by $R_0$ is at least $c_\vartheta\eta^2/k_0$ throughout the supporting annulus for $\eta$ small enough. Thus the expected real kernel is at least $c\lambda^3/k_0$ for $k_0\ge C$ with fixed $C$. For $k_0<C$ use the lower bound $-C'\lambda^3$.

Test the sampled adjoint with the constant $(d')^{-1/2}$. Integration of the preceding bounds gives, for $\lambda d'\ge2C$,
$$
 \mathbb E\|\mathcal T_X^*((d')^{-1/2})\|_2^2
 \ \ge\ \frac{2c\lambda^2}{d'}\int_{C/\lambda}^{d'}
       \frac{d'-s'}{s'}\,ds'-C''\lambda^2
 \ \ge\ c'\lambda^2\log(\lambda d')-C'''\lambda^2 .
$$
Here $(\mathcal T_X f_+)(t)=(\mathcal T_a(t)f_+)(X(t))$. Some walk attains at least the expectation. Duality proves the lower bound for large $\lambda d'$, and the packet covers bounded $\lambda d'$ with a fixed loss. Real scalar waves are obtained by choosing the larger real or imaginary part in the sampled $L^2$ norm and adding the conjugate reflected sign with the corresponding constant phase. For the velocity, first remove the constant $\mathrm i$ to use $\partial_t\psi$. Arbitrary measurable samples are allowed in the spatial supremum. This test imposes no causal speed bound and makes no claim about summation across launches. The [earlier exact-slope and unrestricted-forcing examples](L23-04-result.md) are separate.

## What the strict argument uses

Write $W_{p_t}(d')$ for the cost in (5) or (7) at $\alpha=1$, omitting constants. In [one-form transfer](../tex/transfer.tex), `eq:trf-budget`, `eq:trf-onepiece`, `eq:trf-comparison`, `eq:trf-absorb`, `eq:trf-gain`, use $L^{p_t}_{S'}L^{p_x}_x$ on measurable $S'\subseteq K$ for each closed $K\subseteq I$. Both $W_{p_t}$ are increasing. For the residual recursion take the supremum over $K,S'$ and one-forms with positive denominator
$$
 \frac{\|\Pi G\|_{L^{p_t}_{S'}L^{p_x}_x}}
 {W_{p_t}(|S'|)\left(\sup_K\|G\|_2+
 \|(\mathbf D^\alpha G_\alpha,dG)\|_{L^1_K L^2_x}\right)}.
$$
This ratio is finite before absorption by Bernstein on the smooth annular output, with $\lambda$ fixed. On a cell of length $\lambda^{-1}$,
$$
 \lambda^{3/p_t}|S'\cap C_b|^{1/p_t}
 \le\lambda^{3/p_t}\min(d',\lambda^{-1})^{1/p_t}
 \lesssim W_{p_t}(d').
$$
At two this uses $\min(x,1)\lesssim\log(1+x)$. For a piece shorter than $1/(a\lambda)$ allow also a fixed factor depending on the lower band ratio $a$. For any time cover, the mixed norm squared is bounded by the sum of the restricted squares since $p_t\ge2$. Thus the cell errors sum with exactly the same squared sizes. The comparison uses only $\Pi d\psi$ for a smooth output multiplier $\Pi$ with bounded $L^1$ kernel, applied after observation. The sharp spatial cutoff stays on the prescribed trace.

Split into $N$ pieces of equal source integral, then both halves. Apply the ratio to the residual on each full half with observation restricted to $S'$, keeping the original graph budgets and allowing both directions from the trace. By monotonicity of $W_{p_t}$, the same coefficient $C(\sqrt{2/N}+\sqrt{2N}\,\beta_*)$ multiplies the supremum as in `eq:trf-absorb`. This uses small $\mathcal I(I)$ and small $(\lambda/M)\mathcal J$ in the wave comparison, in addition to small $E,D$. A bounded forcing budget alone gives no such absorption. The full one-form transfer, with arbitrary input frequencies, all curl slots and low returns, remains a separate proof.

For [counting](../tex/counting.tex), `eq:cnt-budgets`, `eq:cnt-times`, `eq:cnt-block`, `eq:cnt-finite`, let $h_K=|K|$, $d_i=|S'\cap I_i|$, where $I_i$ are $N$ admissible pieces and $S'\subseteq K$. The shared faces have zero measure. The two sums, after dividing by the common field size to the corresponding power, cost
$$
 \lambda^2 \sum_i\log(1+\lambda d_i)
 \le\lambda^2 N\log(1+\lambda d'/N),\qquad
 \lambda^2\sum_i\min(1,\lambda d_i)
 \le\lambda^2\min(N,\lambda d').
$$
The first uses concavity. The ball is treated directly by fixed-scale Bernstein at time cost $(d')^{1/p_t}$. For the whole $K$ with $\mathcal I(K)\le1$ and the optimized count $N\lesssim1+(\lambda h_K)^{1/3}$ at weight $1/2$, the ordinary finite cost is at most
$$
 C_{p_t} h_K^{a_t/3}
 \min(1,(\lambda h_K)^{2a_t/3})\lambda^{7a_t/3}.
$$
The count is for the original fields. No comparison kernels are paired across pieces. At $p_t=2$ the last row $\lambda q$ gives $\lambda\|P_jq\|_{L^2_KL^\infty_x}^2\lesssim\lambda N\log(1+\lambda h_K/N) D_j(K)^2$ after division by $\lambda$ before squaring. This is the logarithm used also in [rough comparison](../tex/uniqueness.tex), `eq:path-count`, [completion](../tex/completion.tex), `eq:lim-block`, and [the physical flow](../tex/flow.tex), `eq:fl-count`.

| $a_t$ | $p_t$ | $p_x$ | $2a_t$ | $7a_t/3$ |
|---|---|---|---|---|
| $1/3$ | $3$ | $6$ | $2/3$ | $7/9$ |
| $7/28$ | $4$ | $4$ | $1/2$ | $7/12$ |
| $8/28$ | $7/2$ | $14/3$ | $4/7$ | $2/3$ |
| $9/28$ | $28/9$ | $28/5$ | $9/14$ | $3/4$ |
| $11/28$ | $28/11$ | $28/3$ | $11/14$ | $11/12$ |
| $12/28$ | $7/3$ | $14$ | $6/7$ | $1$ |
| $13/28$ | $28/13$ | $28$ | $13/14$ | $13/12$ |

In fact mixed Hölder between $a_t=13/28$ and $L^\infty_tL^2_x$ gives every smaller listed reciprocal, preserving $[\lambda^2\min(1,\lambda d')]^{a_t}$. The fixed-time $L^2$ bound is needed on the same output.

* [Higher energies](../tex/higher.tex), `eq:hi-observe`, `eq:hi-project`, `eq:hi-others`, `eq:hi-geometric`, use ordinary norms. For the three retained frequencies in decreasing order, $(11,8,9)/28$ gives powers $(-1/12,0,1/12)$ after one derivative inversion and extracting $h_K^{\gamma-2/3}$ on each of the last two factors. The spatial reciprocals sum to $1/2$ and the temporal reciprocals to one. The alternative $(1/3,1/3,1/3)$ gives $(-2/9,1/9,1/9)$ on that ordered region.
* [Jacobi forcing](../tex/jacobi.tex), `eq:jac-block`, `eq:jac-shift`, `eq:jac-kernel`, uses $(8,8,12)/28$ on two graph entries and $Z$. Shift $1/28$ from the highest input to the lowest with ties resolved by position. Graph entries use $7,8,9$ over $28$, and $Z$ uses $11,12,13$ over $28$. On annuli recover $Z$ from $\partial_xZ$ at cost $\lambda^{-1}$ by smooth inversion. At the ball use $Z\in L^6$ and $p_x\ge6$. The graph minima each pay $h_K^{\gamma-2/3}$ since $2a_t/3\ge1/6$. The three powers after this extraction are zero before the shift. After the shift their product is $2^{-(\max-\min)/12}$ for dyadic indices. With the two graph indices $i,l$ fixed, the sum in the third costs $C(1+|i-l|)2^{-|i-l|/12}$. This is summable for all orderings, including cancellation to low output, and uses ordinary Hölder.

Thus the strict route can omit angular masks, general time measures and the time Lorentz refinement. The preceding ordinary argument does not justify atomic observations by substituting an arbitrary measure in (6). The proof only requires the first two bounds in `eq:cnt-times`. No claim about the unweighted endpoint follows.

**Audit boundary.** The first unproved input here is (1) for distinct events with a common anchor. Once supplied, the next independent step is the local projected recovery of a general one-form, `eq:trf-recovery` in the transfer module. The downstream checks above concern the required norms only. The power table was checked by exact rational arithmetic. This is a derivation with a flat self-check, pending independent review of the integrated text.
