# L51-03 · Independent article review

27 December 2026

**Verdict.** I find the two counting lemmas, the frequency sums, and Proposition `prop:improvement` supported by the earlier stated estimates. I find no unsupported formula in the assigned deduction. The outline describes the same powers and scope. The equality argument uses extra control of the trace to obtain small mass on a slab of unit length by this method. A single smooth frequency band rules out bounding that extra quantity uniformly by the unweighted critical norm.

I read the submission at `review/2026-12-27-publication-10-submitted/` and the common `../tex/krs.sty`. The mathematical inputs for this report are statements within that submission and elementary analysis. File references below use the stems under `sections/` and line numbers of the submitted text. I checked the use of the preceding propositions. This review does not reprove the preceding wave or transfer theory or verify historical citations against external sources.

## Scope and hypotheses

In `counting` lines 11–61 fix a plane with $|p|\le A_1$, $Q_p\ge q_1>0$, the slice-preserving chart of `geometry` lines 34–78 and a given smooth exact timelike graph there. Its perturbation slope is $q=dF\in C(J,H^\infty)$ for $0<|J|\le1$. The time variable is $t=n_p\tau$ with the plane shift retained. The norms use $dt,dx$, positive component lengths and spatial blocks in $x$, including the ball. Choose either face $t_0$ once. For $5/3\le r=1+\gamma\le7/4$ write $e_{\rm in}=\|q(t_0)\|_{H^r}$, $\Delta=r-5/3$, $\rho=2r-3$. Use $E\le\varepsilon$ and $\mathcal I(q,J)\le1$ temporarily. For every closed $K\subseteq J$ of length $d>0$, $X=\sum_l X_l=\mathcal I(q,K)\le1$. The estimates with these temporary hypotheses include $\Delta=0$. The proposition removing them assumes $\Delta>0$.

## Scale choice and counting

**Supported** (`counting` 58–163). Choose the finite list of exponents and profiles first, including $p_t=2$ and $\pi(\eta)=\chi(\eta)-\chi(2\eta)$, supported on $1/2\le|\eta|\le2$. The improvement needs only this pair. Set the optical constants to $C_0=2$, $C_1=1$. Take $\varepsilon$ small enough for the plane neighborhood, propagation with $\kappa\ge1/8$ and the finitely many transfer hypotheses. The bound $\|q\|_\infty\lesssim E$ is uniform since $\int_{\mathbb R^3}\langle\xi\rangle^{-10/3}d\xi<\infty$. It gives $Q(p+C_p^Tq)\ge3Q_p/4$ by `geometry` 61–65. Take $\eta_c\le1$ below the optical and transfer smallness thresholds. These choices precede the final data constant.

For $j\ge1$, $0\le k\le j$, $\lambda=2^j$, $M=2^k$, the count is exactly $\lceil(X+U(K)+\mathcal V(K))/\eta_c\rceil$ for $U(K)=M^2d/\lambda$ and $\mathcal V(K)=(\lambda/M)\mathcal J_k(K)$. The positive density term $M^2/\lambda$ prevents plateaus and an exact final increment leaves no empty piece. On each resulting piece $I$,
$$
 D=\sqrt{U(I)\mathcal V(I)}\le\eta_c/2,\qquad
 \mathcal I(q,I),\ \mathcal V(I)\le\eta_c,\qquad
 M(1+M|I|)/\lambda=M/\lambda+U(I)\le2 .
$$
These suffice in `rays` 77–95, `operators` 12–25, `dispersion` 3–13 and `transfer` 12–53, even for $M=1,\lambda$. The common interior launch time exists by averaging, also for zero optical mass, and remains fixed on restrictions. For $k=\lfloor 2j/3\rfloor$, $U(K)\le\lambda^{1/3}d$ and $\mathcal V(K)\le2\lambda^{1/3}\mathcal J_k(K)$. This gives both fixed bounds.

For the optimized choice put $J_k'=\mathcal J_k(K)$. The formula
$$
 M^{-1/2}\Lambda_k(t)=\sum_l 2^{-|k-l|/2}\sqrt{\mu_l}\,\|q_l(t)\|_\infty
$$
gives $J_k'\lesssim\sum_l2^{-|k-l|/2}X_l$ by weighted Cauchy–Schwarz and integration. Hence $\sum_k J_k'\lesssim X$. If $X=0$, take $k=0$ on every band. This includes an exact affine graph with arbitrary admissible tilt. Otherwise all $J_k'$ are positive, and $\Lambda_{k+1}/\Lambda_k$ lies between one and two wherever defined. Thus
$$
 \tfrac12 J_k'\le J_{k+1}'\le 2J_k',\qquad
 A_k=2^{3k}d/J_k',\quad
 4\le A_{k+1}/A_k\le16,\quad U(K)/\mathcal V(K)=A_k/4^j .
$$
If $A_0>4^j$ both costs at zero are at most $d/\lambda$. If $A_j\le4^j$ both costs at $j$ are at most $J_j'\lesssim X$. Both give a bounded count with $R_j=0$. In the remaining case $A_k\le4^j<A_{k+1}$ uniquely for $k<j$, and the ratio of costs lies in $(1/16,1]$. Their sum is bounded by a constant times
$$
 U(K)^{1/3}\mathcal V(K)^{2/3}
   =\lambda^{1/3}R_j,\qquad R_j=d^{1/3}(J_k')^{2/3}.
$$
Three powers of four span a factor of at least sixteen. The half-open interval excludes the third, so $\sum_jR_j^{3/2}\le2d^{1/2}\sum_k J_k'\lesssim d^{1/2}X$. This gives $\|R\|_{3/2}\lesssim d^{1/3}X^{2/3}$ and $N_j\lesssim1+(\lambda d)^{1/3}$.

**Boundary test.** In a sequence model with only $X_0=4^{-m}d$ active for an integer $m\ge1$, $J_k'=2^{-k}X_0$ and $A_k=4^{m+2k}$. Both $j=m+2k$ and $j=m+2k+1$ select the same $k$. Multiplicity one fails, while including both endpoints could count three powers. This tests the combinatorics without presuming these block sizes arise on an evolving graph.

## Observation and square summation

**Supported** (`counting` 165–273). In `transfer` 26–53 the projection is on the output. For the one-form retain local $C^1$ regularity through the faces and finite $\mathcal E_K(G)$. For the graph array retain the entry $\lambda q$. The other inputs to the estimate are unrestricted in frequency. Each $L_I$ is bounded by $L_K$ by monotonicity of the separate suprema and the source integral. With $d'_I=|S'\cap I|$, $\sum_I d'_I=d'$ even for disconnected observation sets. The costs of `dispersion` 143–162 give
$$
 \sum_I\log(1+\lambda d'_I)\le N\log(1+\lambda d'/N),\qquad
 \sum_I\min(1,\lambda d'_I)\le\min(N,\lambda d').
$$
Use the first in the squared norm at two and the second in the $p_t$-th power above two. Equal lengths attain the logarithmic bound. A single burst or a null set also satisfies it. Only the original fields are summed over pieces. With $S'=K$ and the optimized rule, $a=1/p_t<1/2$ gives $\lambda^{3a}d^a$ for $\lambda d\le1$ and $\lambda^{7a/3}d^{a/3}$ otherwise. For the ball `transfer` 641–650 gives $d^a$ directly.

For the coefficients, `sources` 168–169, 294–302 and 367–384 identify the initial sequence, the separate suprema including $\partial_tq_l$, and the weight gaps. The convolution for $c_j(K)$ has factors $2^{-(1-\gamma)(j-l)}$ for $l\le j$ and $2^{-\gamma(l-j)}$ otherwise. Both are uniformly summable. Unit weights and the centered weights $2^{-|j-l|/8}$ have gaps at least $1/8$. Apply `propagation` 12–45 and 621–630 on the full temporary slab. The exponential is bounded, the centered weight squared gives $2^{-|j-l|/4}$, and finite overlap plus the partition of unity give
$$
 \|c(K)\|_2\lesssim H_\gamma(K),\qquad
 c_j(K)\le c_j(J)\lesssim C_j,\qquad
 E+H_\gamma(J)+W_\gamma(J)+\|C\|_2\lesssim e_{\rm in}.
$$
Here the sequence norms are in the block index. For a test of the order of operations, unit-height disjoint time bumps on $m$ distinct weighted blocks have $\sup_t\ell^2$ norm one and $\ell^2\sup_t$ norm $\sqrt m$. The cited propagation already controls the latter order.

For $Z$ fixed as in `counting` 235–241, each block costs $d^{a/3}\mu_j^{7a/3-\gamma}c_j(K)$ up to constants. At $7a/3=\gamma$ the submitted square summation works. Indeed for $2\le z<\infty$ telescope the $z$-th powers of $\|\mathsf S_j Z\|_z$. The Hessian of $|v|^z$ is bounded by $C_z|v|^{z-2}$, with the constant interpretation at two. The remainder and ball cost $C_z\|Z\|_z^{z-2}\|P_jZ\|_z^2$. For $j\ge1$ the divergence representation is valid since $i\eta\cdot(-i\eta/|\eta|^2)=1$ on the enlarged annulus. Integration by parts on the linear term gives the factor
$$
 C_z\|Z\|_z^{z-2}\|P_j Z\|_z\sum_{l<j}2^{l-j}\|P_l Z\|_z
$$
by Hölder and Bernstein. The triangular kernel is summable. At finite upper index pass by density, then use $\mathsf S_jZ\to Z$ in $L^z$. Slice finiteness follows from smooth spatial regularity, bounded coefficients and `geometry` 103–115 for the time row. Now take $z=p_x<\infty$ first and apply the triangle inequality in $L^{p_t/2}_K$ to the squares. This gives the full norm bound, including $a=8/28$ when $\gamma=2/3$. For $a=1/3$ the cost there is still $\mu_j^{1/9}$. The $p_t=2$ estimate never invokes a spatial square sum at infinity.

## Frequency sum, trace at equality and continuity

**Supported** (`counting` 275–357). Squaring the bound for $\lambda P_jq$ and dividing by $\lambda$ yields
$$
 X_j\lesssim \lambda^{1-2\gamma}c_j(K)^2N\log(1+\lambda d/N)
 =\lambda^{-\rho}c_j(K)^2N\log(1+\lambda d/N).
$$
Bernstein gives $X_0\lesssim d\,b_0(K)^2$. Thus the fixed rule at equality costs at most $(1+j)c_j(K)^2(\mu_j^{-1/3}+d+J_{\lfloor2j/3\rfloor}')$, including the ball. For the optimized rule bound the logarithm by $\log(1+\lambda d)$ before splitting the upper bound for $N_j$. With $y=\lambda d$,
$$
 \sup_{y>0}y^{-\rho}\log(1+y)\lesssim1,\qquad
 \sup_{y>0}y^{-2\Delta}\log(1+y)\lesssim \Delta^{-1}\quad(\Delta>0).
$$
Use $\log(1+y)\le y$ below one, and $\log(1+y)\le\log2+(y^\alpha-1)/\alpha$ above one, with $\alpha=\rho$ or $2\Delta$. The ball is covered since $d\le d^\rho$. In the excess term $1/3-\rho=-2\Delta$. For any output set $\mathcal A$, Hölder in $\ell^{3/2},\ell^3$ yields
$$
 \sum_{j\in\mathcal A}X_j\lesssim
 d^\rho\left(\|C\|_{\ell^2(\mathcal A)}^2+
 \Delta^{-1} X^{2/3}\|C\|_{\ell^6(\mathcal A)}^2\right).
$$
The $X$ on the right still includes all frequencies. On all indices $\|C\|_6\le\|C\|_2$. For $Y\ge0$, $YX^{2/3}\le X/2+(16/27)Y^3$ by maximizing in $X^{1/3}$. Hence
$$
 X\lesssim d^\rho e_{\rm in}^2+
 \Delta^{-3}d^{3\rho}e_{\rm in}^6,\qquad 3\rho=1+6\Delta .
$$

Write $y_l=\sqrt{1+l}\,\mu_l^{5/3}\|P_lq(t_0)\|_2$. Over the entire range, the kernel taking $y_l^2$ to $(1+j)\mu_j^{-2\Delta}C_j^2$ is
$$
 \frac{1+j}{1+l}2^{-|j-l|/4-2\Delta(j-l)}
 \le (1+|j-l|)2^{-|j-l|/12}.
$$
Convolution on $\ell^3$ proves the claimed $\ell^6$ bound. For $\Delta>0$, $\sup_l\sqrt{1+l}\,2^{-\Delta l}\lesssim\Delta^{-1/2}$ gives the stated trace cost. For $\Delta=0$, using $\log(1+\lambda d)\lesssim1+j$ and the same Young inequality gives $X\lesssim d^{1/3}e_{\rm in}^2+d\|y\|_6^6$ under the temporary assumptions. Small $\|y\|_6$ also implies small $e_{\rm in}$ by pairing $y_l^2$ with $(1+l)^{-1}\in\ell^{3/2}$. Smallness here is sufficient on a unit slab. Shortening a slab depending on $\|y\|_6$ would give a different assertion.

**Concentration test.** Set $p=0$, $F(t_0)=0$, $\partial_tF(t_0,x)=\epsilon 2^{-j_*/6}\psi(2^{j_*}x)$ with $\psi$ a nonzero real Schwartz function whose Fourier support is in an annulus where $|\chi(\eta)-\chi(2\eta)|$ is bounded below. The support can be chosen in symmetric neighborhoods of opposite unit vectors. The trace is compatible and $Q\ge1-\epsilon^2\|\psi\|_\infty^2$. Its $H^{5/3}$ slope norm is comparable to $\epsilon$, while $y_{j_*}\gtrsim\epsilon\sqrt{1+j_*}$. Thus a hypothetical bound $\|y\|_6\lesssim e_{\rm in}$ at equality would fail. At positive gaps the $H^r$ norm is comparable to $2^{j_*\Delta}\epsilon$. Taking $j_*$ comparable to $\Delta^{-1}$ tests the $\Delta^{-1/2}$ loss. This is solely a trace test. It supplies no counterexample to a spacetime estimate for exact graphs.

**Supported** (`counting` 359–390). For either starting face the moving-interval supremum is continuous by the assumed $C(J,H^r)$ regularity. For any fixed $\sigma>2$, Bernstein bounds the $l$-th term of $B^2$ by $C2^{(4-2\sigma)l}\sup_J\|q\|_{H^\sigma}^2$. This gives continuity of the mass on the given smooth graph. No size of this higher norm enters any threshold. On every positive interval still satisfying both temporary bounds, taking $K$ equal to that interval gives
$$
 E\le Cc\sqrt{\Delta},\qquad X\le C(c^2\Delta+c^6)
 \quad\text{if } e_{\rm in}\le c\sqrt\Delta .
$$
Choose $c$ last, using $\Delta\le1/12$, to put the initial norm and improved supremum below $\varepsilon/2$ and the improved mass below $1/2$. Neither threshold can be reached. On all of $J$ reapply the estimates to arbitrary $K$ with the original $t_0$. For $e_{\rm in}\le c\Delta^{3/4}$ the sixth-order term relative to $d^\rho e_{\rm in}^2$ is bounded by $c^4d^{2\rho}$ before the implicit constant, with zero input immediate. No new launch time serves as an energy trace in this step.

## Outline and boundary of the claim

**Supported within the stated scope.** The mixed-norm example at `introduction` 42–54 follows by taking $x_1=-t/\delta$ for $t$ in a fixed sufficiently short interval. The frame and energy account at 74–104 agrees with `geometry` 154–216, `energy` 122–169, `sources` 121–141 and `propagation` 60–96, 177–209, 621–630. In particular the average has mean zero in $\varrho\,dt\,dx$, and the use of the full connection includes curls.

For `introduction` 106–162 the future generator on the coarse graph is $V=L'_v=H_vdu$, with $L_v=b_v V=T_v+N_v$. The ambient null lift pairs with the true tangent map as $du+c\,dh$ and has spacelike normal component $-a_q Vh$. Subtracting its normal square and adding $h\,dc$ to the covector gives the displayed defect, including the negative first sign. This cancels the pure linear $dh$ term. The corrected phase need not be optical. See `geometry` 82–91 and `rays` 391–451, 518–536. Both phase signs use the common launch time. The normalization $\lambda^{-1}$, full spatial output and cost $D+\mathcal V$ follow from `waves` 9–42. The same-sign kernels at `dispersion` 165–230 give the logarithm by integrating $\lambda^3/(1+\lambda|t-s|)$. No decay of a mixed-sign kernel is required. Lines 164–196 of the outline agree with the two sums above.

The status at `introduction` 198–215 accurately separates the given-graph estimate from the proposed construction and comparison. The signed Jacobi identity is available at `geometry` 140–152, and `traces` 7–19 provides traces in the competitor class. The first separate existence assertion in `theorem` 57–64, a common time and a solution for every admissible physical datum, remains outside this partial proof. A proof must in particular produce solutions on that common time from the stated data alone. The continuity step above starts with a smooth graph already defined on $J$. I found no further repair needed to the assigned section or to its announced scope.

## Submitted files

SHA256 was computed on the raw bytes of the sixteen TeX inputs relative to the submission directory and on `../tex/krs.sty` relative to `tms-3d-lower`.

| File | SHA256 |
|---|---|
| main.tex | caeddc7eb7e7f1ca9df6079aabac58b60445af10d6cafcee0caebb350a6bcd34 |
| references.tex | 8a60e3f5ec123c01beb0ac3c776070a633a9c88b291ad20fd6949343d80584e0 |
| sections/counting.tex | 740662b9b540b3206a293e6fd5d117eb0e451a1d50a03871dc0193e640c5aaa6 |
| sections/dispersion.tex | 6ec186b244487a32a000a658f0e44891e7530229e7bbf1b348c6c87b1e97f23e |
| sections/energy.tex | 64824fcc7b0689e2a6d83305e36bb3a06b30ea88ab387385fd60ec0198e9a15a |
| sections/geometry.tex | 13622645d6242a7455ba0a327ca405a9aaa0d4b455ebdf43a0b345541a9a6596 |
| sections/introduction.tex | 91e838ce420537152d2db72a6e1ff0c11fc182574af6b8641bf3a3e6648ee798 |
| sections/operators.tex | 399f9eafdd490d76b80b4388a11d02298d6b6e64d0443c362e1180435e916dbe |
| sections/propagation.tex | 45392886b5482e7221304b1301b251859432b79a8c92c3499c1aa18deadac8f6 |
| sections/rays.tex | bcadc91bee7b64fc6390b3408f0d78a43c932826e74746f2ef0c29d20c090b77 |
| sections/reconstruction.tex | 49dc7541bda3abcc341a08f514cea27f4c600031bebf4c3bf44216a98d775c29 |
| sections/sources.tex | f56409f9d2c002f9a96a6d311ff1bb7f76259c1ea343e0382b8fd8d294e517e8 |
| sections/theorem.tex | 7ba10fd038443a8b655a84c0c338331f445cf6fda581f947d3665a1cfb7576ff |
| sections/traces.tex | 651a0d6ca84714419324aa1beb1823f8b0da3c630dc177e7600c29d88f2f89b6 |
| sections/transfer.tex | 5b2dad19d7183fdfa86aa3abc11ee41f90b836356f8906d777e6a8ef95e64ccd |
| sections/waves.tex | 5a7ba2934920b33768384b244d898c97ba36753da349bcd5705078c645662c81 |
| krs.sty | 96d39b73944df059ca36d66e46d170d6d7564a3b3a6dcbe2f4e1a8b660b305f0 |
