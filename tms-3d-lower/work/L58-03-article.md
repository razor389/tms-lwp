# L58-03 · Fresh article review of §19

27 December 2026

**Verdict.** The remaining conclusions of Theorem 1 follow under the stated §§2–18 inputs. I found no unsupported line in §19 at the claimed indices. There is one possible ambiguity in the submitted abstract about the regularity parameter. The separately checked amendment resolves it.

I read the statement before the proof in §19. The mathematical inputs were the article in `review/2026-12-27-publication-17-submitted/` and elementary analysis. The only later input was the abstract amendment identified below. I take the earlier article results at their stated hypotheses. This review does not certify their proofs or the historical discussion. File locators below use source lines in the submitted `sections/` directory unless indicated otherwise.

## Claims and quantifiers

Fix $8/3<s<\infty$, $a=s-1$, $r=\min(a,7/4)$, $\Delta=r-5/3>0$, $\rho=2r-3$. Use real data in $H^s\times H^a$ with $G=(\phi_1,\partial_z\phi_0)$, $\|G\|_{H^r}\le M$ and $Q(G)\ge q_0>0$. The physical slope is $P=d_X\phi$, $X=(\tau,z)$. The norms in `theorem.tex` 28–47 use Lebesgue measure, spatial projections including the ball, the time supremum inside the sum in $X_\sigma$, and $L^2_\tau L^\infty_z$ in $\mathcal I^{1/2}$.

- **Common slab, regularity, margin, bounds and uniqueness — supported by the inputs.** Proposition 47 (`assembly.tex` 9–31, 341–342) gives `theorem.tex` 49–74, 78–83 with $T_*=R_*/2$. Indeed $D_\sigma\lesssim R_*^{-\sigma}\|G\|_{H^\sigma}$ at this radius and $\mathcal I(P,J)^{1/2}\lesssim R_*^{\rho/2}D_r$. The initial height ball enters only its own estimate. Proposition 44 (`cones.tex` 11–24) uses a reference of order $r>5/3$ and a competitor of order $5/3$, with Lemma 3 (`traces.tex` 7–19) including both one-sided faces. No observation of the competitor is required.
- **Dependence in every listed norm — supported.** See `theorem.tex` 62–76 and `flow.tex` 12–114. The convergence holds for differences in the mixed norm, also for both derivative orders and the height.
- **Persistence with one lower-order threshold — supported.** Lemma 50 (`flow.tex` 118–183) works for every finite $b>a$ including $a<7/4\le b$. The threshold depends on $r$ and the plane family. Constants in the estimates may grow with $b$.
- **Flow law, open domain, joint continuity and compact-interval dependence — supported.** See `flow.tex` 187–243. The topology on states is $H^s\times H^a$ with positive infimum of $Q$.
- **Equality of maximal intervals and divergence at either finite endpoint — supported.** See `theorem.tex` 85–91 and `flow.tex` 245–264. The divergence is a limit of the sum.

## Independent checks of the deductions

### Fixed planes, both time directions and the sequence of cells

Fix dyadic $R\le R_*$, $J=[-R/2,R/2]$. Write $z_i=Ri$, $\sigma=\tau/R$, $y=(z-z_i)/R$, $p_i=G(z_i)$. For $G_n\to G$ in $H^a$, the residual traces relative to $p_i$ differ from those centered at $G_n(z_i)$ by
\[
 \left(\chi_*\delta p_{i,0},\quad
      \chi_*\delta p_i'+(\delta p_i'\cdot y)\partial_y\chi_*\right),
 \qquad \delta p_i=G_n(z_i)-p_i .
\]
The last term enforces the gradient constraint. On $B_2$ the added term in the height is $\delta p_i'\cdot y$. Restoring $\phi_{0,n}(z_i)$ gives the right height there. The chart of `geometry.tex` 34–48 and `assembly.tex` 115–128 sends the traces to $(C_{p_i}^{-T}\widetilde E_{i,n})\circ D_{p_i}^{-1}$, so the restored velocity is exactly $G_{n,\mathrm t}$ on the ball.

Lemma 48 (`assembly.tex` 35–63) bounds the $\ell_i^2 H^a$ difference of these normalized traces by $C_{a,R}\|G_n-G\|_{H^a}$. Thus even the supremum in $i$ of the $H^r$ difference tends to zero. Choose the slack in `flow.tex` 14–19 once, since $2c\Delta^{3/4}\le c_*\sqrt\Delta$ for sufficiently small $c$, simultaneously for Propositions 39 and 41. All sufficiently late traces meet that bound. Each fixed plane satisfies $Q_{p_i}\ge q_0$. The constructed slopes have margin $3Q_{p_i}/4$. Proposition 44 applies on both cones from radius $15R/8<2R$, with smallest radius $11R/8>5R/4$ on $J$, including the faces. The open space buffer permits equality of derivatives on the partition supports. Both the evolving local graphs and the assembled graphs have the necessary local regularity.

For $U_i=C_p^T q^{(i)}\circ C_p$, $p=p_i$, the time derivative inside the pullback is $n_p\partial_t+(D_p\beta_p)\cdot\partial_x$. The same identity applies to differences. The translation in $x$ preserves slice norms, $dt=n_p\,d\sigma$, $n_p$ has a uniform positive lower bound and $\xi_y=D_p^T\xi_x$ permits only finitely many neighboring input blocks per output and conversely, including the ball. These facts justify use of Proposition 41 (`completion.tex` 180–219) for the norm $\mathcal N$ in `flow.tex` 70–75. In the observation, the sixth power costs at most $(2c)^4 e_i^2$ for a normalized trace of size $e_i\le 2c\Delta^{3/4}$ on intervals of length at most one. Hence for any finite set $F$ of cells,
\[
 \sum_{i\notin F}\mathcal N(\widetilde U_{i,n}-U_i)^2
 \lesssim_a \sum_{i\notin F}\|E_i\|_{H^a}^2
       +\sum_i\|\widetilde E_{i,n}-E_i\|_{H^a}^2 .
\]
Take a large $F$ and then large $n$, using fixed-cell convergence on $F$. This proves `flow.tex` 94–96 without uniform continuity of the single-plane map.

### Synthesis and every path norm

Write $[U_i]=\widetilde U_{i,n}-U_i$. By equality on the supports, the terms containing derivatives of the partition sum to zero for the full slope difference. The two full sums in `assembly.tex` 279–288 therefore have inputs $[U_i]$ and $R^{-1}\partial_{\sigma,y}[U_i]$. Lemma 49 (`assembly.tex` 192–216) gives the factors
\[
 R^{3/2-a},\qquad R^{-1} R^{3/2-(a-1)}=R^{3/2-a},
 \qquad R^{1/2-1/2}=1
\]
for $(\infty,2)$ at $a,a-1$ and $(2,\infty)$ at $1/2$. All orders are positive. Choose an even $d>a$ for the summable kernel. Summing in the output by $\ell^1*\ell^2\to\ell^2$ leaves the square sum of $\mathcal N$ on the inputs, with the supremum still inside each block. This proves convergence of $[P]$ in $X_a$, $\partial_X[P]$ in $X_{a-1}$, and $\mathcal I([P],J)^{1/2}\to0$. Lowering weights gives $r,r-1$.

On $j\ge1$, $\mu_j\|P_j[\phi]\|_2\le2\|P_j[P']\|_2$ by spatial support. On the ball use $\|P_0[\phi_0]\|_2+(R/2)\sup_J\|P_0[P_{\rm t}]\|_2$. These give convergence in $X_s$. Bounded overlap and the partition of unity in frequency give $\sup_J\|V\|_{H^\sigma}\lesssim_\sigma\|V\|_{X_\sigma}$. Using $\partial_\tau[\phi]=[P_{\rm t}]$ gives convergence in $C H^s\cap C^1 H^a$ for heights and $C H^a\cap C^1H^{a-1}$ for slopes on the closed interval.

### Persistence across the change of index

At $b>a$ the required lattice bound is square summability. For $V=G(R\,\cdot)$ and a fixed compact cutoff $\xi$, the translate estimate at `assembly.tex` 69–91 gives $\sum_i\|\xi V(i+\cdot)\|_{H^b}^2\lesssim_b\|V\|_{H^b}^2$. It also follows by bounded overlap at neighboring integer orders and interpolation. Local embedding bounds the center values and the size of $H_i$ on $B_3$ by integration from zero. The remaining derivatives of $H_i\partial_y\chi_*$ through order $\lceil b\rceil$ need at most $\lceil b\rceil-1\le b$ derivatives of $V$. Hence
\[
 A_b(\mathbb Z^3)\lesssim_b\|V\|_{H^b}\lesssim_b R^{b-3/2} D_b .
\]
Lemma 48 supplies smallness at $r$.

Smooth each cell trace by a common real even contractive Fourier cutoff on all four rows. Proposition 41 at $a$ gives convergence at $a,a-1$. Apply Proposition 39 (`comparison.tex` 432–451, 484–492) at exponent $b$, $k=\lfloor b\rfloor+1>b$, to the smooth solutions of Proposition 32 (`smooth.tex` 19–37) with the original $r$. For outputs $j\ge L$ the input $l<L/2$ contributes at most $C_b2^{-(k-b)L/2}\|v_i\|_{H^b}$ in $\ell^2$ to the slope. All other contributions are controlled by the trace tail from $L/2$, uniformly in the smoothing parameter.

For clarity the time estimate can be derived directly. In the solved system (`geometry.tex` 103–115) put $\mathcal F(w)=A^i(w)\partial_i w$, $s_l=\mathsf S_l q$, $s_{-1}=0$. The $H^r$ estimate keeps the segments between successive truncations inside the coefficient ball. In $\mathcal F(s_l)-\mathcal F(s_{l-1})$ put the factor $P_lq$ or its differentiated version in $L^2$. Derivatives of the other truncated factors cost $C_m\mu_l^m$ at order $m$ in $L^\infty$. For $h=0,k$, derivatives of the increment of order $h$ thus cost at most $C_k\mu_l^{h+1}\|P_lq\|_2$ at each time. With $d_l^b(q)=\mu_l^b\sup_I\|P_lq\|_2$, telescoping and annular Plancherel give
\[
 d_j^{b-1}(\partial_t q)
 \lesssim_k \sum_{l<j}2^{-(k+1-b)(j-l)}d_l^b(q)
 +\sum_{l\ge j}2^{-(b-1)(l-j)}d_l^b(q).
\]
This recovers `completion.tex` 247–273 for the independent higher exponent. Both exponents are positive, including at integral $b$. The second kernel includes $j=0$. Splitting at $L/2$ now yields exactly the factor $2^{-(k+1-b)L/2}$ in `flow.tex` 159–161 for the low inputs. Spatial derivatives cost $\mu_j$ directly.

On a finite output set raising the weights costs a fixed factor, so lower convergence and the two uniform tails prove higher convergence, including strong time continuity and the derivative traces. Constants are uniform over cells. Uniform convergence rates over all cells are unnecessary. Lemma 49 at $b,b-1$ and $R^{3/2-b}A_b\lesssim_b D_b$ give the slope assertions and vanishing cell tails. The ball and annulus argument supplies $X_{b+1}$ and $C H^{b+1}\cap C^1 H^b$ for the height. This verifies Lemma 50 without invoking Proposition 41 at a raised smallness index.

### Restart and topology

The map $A\mapsto G\mapsto Q(G)-1$ is continuous from $H^s\times H^a$ to $C_0$ via $H^r$, since $r>3/2$. Taking the infimum of $Q$ is Lipschitz in the uniform distance. This gives openness of $\mathcal U_s$ and a positive uniform margin along any compact path segment of states. Proposition 44 compares any two developments from a common state, by choosing each base radius larger than the elapsed time. Translation preserves the velocity sign. Restarting at an included face gives an open overlap on which the solutions agree, so the weak equation glues. The union of intervals through zero is an interval, and restarting excludes a finite included maximal face. Translating the maximal solution and translating back proves both inclusions in the interval identity and the flow law at `flow.tex` 210–219.

For compact $K\subset I_s(A)$ enclose $K\cup\{0\}$ in the interior of a larger compact interval in $I_s(A)$. Choose strict bounds there as in `flow.tex` 221–233. On a finite mesh in each direction, convergence at the preceding node puts the next initial states within the same bounds. Local dependence then gives existence and convergence through the next node. For the mesh intervals $J_\ell$ with disjoint interiors,
\[
 \|W\|_{X_\sigma(\cup J_\ell)}^2\le\sum_\ell\|W\|_{X_\sigma(J_\ell)}^2,
 \qquad \mathcal I(W,\cup J_\ell)=\sum_\ell\mathcal I(W,J_\ell).
\]
This gives all asserted norms on $K$. For $(\tau_n,A_n)\to(\tau,A)$ with $\tau\in I_s(A)$, take $K$ containing $\tau$ in its interior. Eventual existence on $K$ proves openness in the metric product. The state difference at $\tau_n$ is bounded by uniform convergence on $K$ plus the time modulus of the limiting path. This proves joint continuity.

For higher data apply Lemma 50 along the same lower-order mesh. The reverse interval inclusion follows from Sobolev inclusion and uniqueness. If the endpoint limit failed, a sequence tending to that finite endpoint would have $\|P\|_{H^r}\le C$ and $\inf_z Q(P)\ge C^{-1}$. Each full state is admissible, so Proposition 47 gives a common positive time from every member, contradicting the translated maximal interval. A single bounded subsequence suffices.

## Attempts to break the argument

- A unit $H^a$ bump translated to escaping cells can converge to zero on every fixed cell. Its $\ell^2$ tail fails to be uniformly small. This rules out using pointwise cell convergence alone. Strong convergence of the original data and the tail estimate above exclude the example.
- Disjoint time bursts in $m$ separated annuli, each normalized to unit $H^a$ size, have bounded $\sup_\tau H^a$ and $X_a$ of size $\sqrt m$. This tests the order of the two operations. The synthesis and mesh estimates retain the stronger order. These are norm tests only.
- For $a=r<7/4$ and $\phi_0=0$, take $\phi_1=\lambda^{3/2-r}f(\lambda z)$ with nonzero real smooth compactly supported $f$. The margin tends uniformly to one, $H^r$ stays bounded and $H^b$ grows like $\lambda^{b-r}$. Using Proposition 41 at $b$ directly would lose the common threshold. The smooth estimate at fixed $r$ survives. Conversely $\phi_0=L^{-1}f(z/L)$, $\phi_1=0$ gives $Q\ge1$, $\|G\|_{H^a}=O(L^{-1/2})$ and $\|P_0\phi_0\|_2\sim L^{1/2}\|f\|_2$ as $L\to\infty$. The separate ball estimate is essential.
- For smooth $f$ on $\mathbb R$, the local exact graph $\phi=2(\tau+z_1)+f(\tau+z_1)$ has $Q=1$ and zero flux divergence since $d(\tau+z_1)$ is flat null. The affine case $f=0$ has $n_p=1/\sqrt5$, $\beta_p=(4/5,0,0)$. Multiply the initial height by a smooth cutoff equal to one on $B_2$ and supported in $B_3$, and its velocity by a cutoff in $[0,1]$ equal to one on $B_1$ and supported in $B_{3/2}$. On the support of the restricted velocity its magnitude is at most the spatial gradient magnitude, so $Q\ge1$ everywhere. These smooth data agree with the model on $B_1$. Proposition 44 identifies the graphs on $|z|\le1-|\tau|$ for $|\tau|\le T_*$, $|\tau|<1$. This tests the shift and the negative time restart without treating a nonzero affine slope as global $L^2$ data.

## Closing paragraph and abstract

**Supported.** The summary in `introduction.tex` 198–221 matches the hypotheses in §§13–19. In particular `introduction.tex` 214–221 is correct with the asymmetric cone hypothesis in Proposition 44. The fixed planes refer to data extensions on the initial slice. The lower threshold controls the radius at each restart.

The abstract's full connection and spacetime statements agree with Proposition 2 (`geometry.tex` 154–205), the corrected phase in `rays.tex` 442–456 and Proposition 29 (`counting.tex` 11–49). The comparison refers to the reference and competitor of Theorem 1. Harmonicity also holds at the stated regularity. Write $P_m^\beta=m^{\beta\gamma}P_\gamma$ and $A^\alpha=Q^{-1/2}P_m^\alpha$. The local $L^2$ derivatives, bounded slope and positive margin permit the product rule. The curl identity cancels $m^{\alpha\beta}\partial_\alpha\sqrt Q$ against $A^\alpha\partial_\alpha P_m^\beta$, leaving $\partial_\alpha(\sqrt Q\,\mathbf g^{\alpha\beta})=-P_m^\beta\partial_\alpha A^\alpha=0$.

The first possible overreading is submitted `main.tex` 25–27 if one asks for a lifespan uniform as $s\downarrow8/3$. The actual constraint in `assembly.tex` 128–136 contains $\Delta^{3/4}$. Theorem 1 fixes $r$ and makes no such uniform assertion. The minimal clarification is to specify fixed $s$.

I verified the amended `publication/main.tex` SHA-256 3E142EB18A4E237C5D9C25DC9E18667E5A524A75651994F78A5F70781F22D2EE and support its sole source change at lines 25–26, which adds “For fixed $s$” and rewraps the sentence.

No repair to §19 is required under the authorized inputs. The key independent check for a broader audit is that Proposition 39 has a single smallness threshold for all real orders with the original smooth exponent $r$ held fixed. That uniformity was an input here.

## Submitted sources

SHA-256 of the raw files. The style path is relative to the subproject root.

| File | SHA-256 |
| --- | --- |
| main.tex | C7DDD82CB0E21C3C46F110300498BA558B53134E36B30E2A57C1FF599BB3537A |
| references.tex | 8A60E3F5EC123C01BEB0AC3C776070A633A9C88B291AD20FD6949343D80584E0 |
| sections/assembly.tex | 93D1647589AA722B6B587AA895BA0C0510A25FA0F692E1DB8DA77AA3484BDC31 |
| sections/comparison.tex | 19407752ACB024358FF52361C7BC60EDA18277A39FBFA432448E99E763D5A90D |
| sections/completion.tex | 61C5D58601873A634003940E82D807CFD863CE0D5A2A02EB99B240BC70F832B6 |
| sections/cones.tex | 000FA001E00BC235777CD962EC9F7A33F0D88B1D1506600A515D762775CDF9F9 |
| sections/counting.tex | 740662B9B540B3206A293E6FD5D117EB0E451A1D50A03871DC0193E640C5AAA6 |
| sections/dispersion.tex | 6EC186B244487A32A000A658F0E44891E7530229E7BBF1B348C6C87B1E97F23E |
| sections/energy.tex | 64824FCC7B0689E2A6D83305E36BB3A06B30EA88AB387385FD60EC0198E9A15A |
| sections/flow.tex | A80940747C9A6ACAA356DB9E026936A6B7C5CB3EAEF0E87DCD0BBFD141E4E563 |
| sections/geometry.tex | 13622645D6242A7455BA0A327CA405A9AAA0D4B455EBDF43A0B345541A9A6596 |
| sections/introduction.tex | 702644CE278D77970D9D4D58A7727CFFF520ED14CAFB27EE44926AECFF620CBD |
| sections/operators.tex | 399F9EAFDD490D76B80B4388A11D02298D6B6E64D0443C362E1180435E916DBE |
| sections/propagation.tex | 45392886B5482E7221304B1301B251859432B79A8C92C3499C1AA18DEADAC8F6 |
| sections/rays.tex | BCADC91BEE7B64FC6390B3408F0D78A43C932826E74746F2EF0C29D20C090B77 |
| sections/reconstruction.tex | 49DC7541BDA3ABCC341A08F514CEA27F4C600031BEBF4C3BF44216A98D775C29 |
| sections/short.tex | E49073CD95F25A0D868E16F9D634CF2B81D1DD516014D35C02EE46BB45E5D8AD |
| sections/smooth.tex | 98B7E6FD008C403C1DF9058A04BF7F12148C609ED67A663691FD1EF3440E8F36 |
| sections/sources.tex | F56409F9D2C002F9A96A6D311FF1BB7F76259C1EA343E0382B8FD8D294E517E8 |
| sections/theorem.tex | 7BA10FD038443A8B655A84C0C338331F445CF6FDA581F947D3665A1CFB7576FF |
| sections/traces.tex | 651A0D6CA84714419324AA1BEB1823F8B0DA3C630DC177E7600C29D88F2F89B6 |
| sections/transfer.tex | 5B2DAD19D7183FDFA86AA3ABC11EE41F90B836356F8906D777E6A8EF95E64CCD |
| sections/waves.tex | 5A7BA2934920B33768384B244D898C97BA36753DA349BCD5705078C645662C81 |
| ../tex/krs.sty | 96D39B73944DF059CA36D66E46D170D6D7564A3B3A6DCBE2F4E1A8B660B305F0 |
