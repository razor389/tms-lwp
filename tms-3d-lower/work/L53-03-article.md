# L53-03. Independent reading of §14 and the closing paragraphs of §1

27 December 2026

**Verdict.** The fixed-plane smooth comparisons, real-order estimates and uniform tails are supported under the stated inputs. I found no unsupported inference in §14. The end of §1 correctly identifies the stopping point. I give a wording clarification concerning the Jacobi equation below. This reading does not certify the earlier inputs, the full local theorem or any claim of rough uniqueness.

## Scope and inputs

I read the statements first, derived the three-factor powers, the choice of momentum and the two return kernels, then checked the submitted arguments. The mathematical inputs are confined to the submitted article, the shared notation package and elementary analysis. I used no other draft, proof log or review. Line references below refer to the submitted files. The digest table identifies the whole source set, including files whose results were needed only through later statements.

- **main.tex** 17–53, **theorem.tex** 10–99, **introduction.tex** 1–216, especially 98–104 and 198–216, and **krs.sty** 1–31 give the scope, blocks, path norms, envelope and conventions. The historical claims were outside the assignment.
- **geometry.tex** 21–217 and 220–233 give the plane family, chart, harmonic trace, frame, potential and slice bounds. **traces.tex** 7–19 gives the competitor's trace statement. **energy.tex** 12–120 and 124–127 give the one-form estimate, current and definitions of the columns.
- **sources.tex** 294–302 and 367–379, **reconstruction.tex** 48–61 and **propagation.tex** 12–45 and 622–630 give the block sizes, weights, maps and propagated envelope. **transfer.tex** 12–53 and 640–650 allow a locally $C^1$ one-form with unrestricted input and include the ball.
- **counting.tex** 11–68, 108–123, 170–233, 296–331 and 361–390 give the temporary bounds, finite exponent list, counts, observations, envelope, restricted mass estimate and strict improvement. **smooth.tex** 10–37, 270–306, 420–467 and 476–511 give the exact development, integer estimates, symmetrizer, difference equation and restart. I take the earlier propositions as stated. No external estimate is imported to produce a backwards test.
- **comparison.tex** 1–525 is the argument under review. Every reference in this file and in the introduction has one matching label in the supplied TeX. I did not build the article or run project checks.

In the comparison the plane $p$ is common, $|p|\le A_1,\ Q_p\ge q_1>0$. Constants allow these bounds and the fixed cutoffs. Normalized time is $t=n_p\tau$. There is no change of foliation. In the first two lemmas the graph is smooth exact, $q=dF\in C(J,H^\infty)$, $5/3\le r=1+\gamma\le7/4$, $E\le\varepsilon$, $0<h=|K|\le |J|\le1$ and $\mathcal I(q,K)\le1$. In the two propositions $\Delta=r-5/3>0$, the compatible smooth traces satisfy $\|q_*\|_{H^r}\le c\sqrt\Delta$, and $I=[-1,1]$ is treated from zero on each half. The higher norms may be large.

## The estimates on one graph

**Lines 40–51 and 53–137, supported.** Taking the temporary interval to be $K$ gives $H_\gamma(K)\lesssim E$ from either face. In the convolution for $c$ the two positive rates are $1-\gamma,\gamma$, giving uniform $\ell^2$ control even at equality. This invocation requires the given mass bound. It does not derive that bound at $\Delta=0$.

For the observation of $P_jdZ$, the input is the entire form with divergence $\square_{\mathbf g}Z$ and zero curl. The annular inverse of its spatial gradient costs $\mu_j^{-1}$ in every required spatial norm. The ball has no such inverse. For $Z\in L^6$ the cutoff error in the homogeneous Sobolev inequality is bounded by $CR^{-1}|B_{2R}|^{1/3}\|Z\|_{L^6(R<|x|<2R)}$, which vanishes. Ball convolution then gives the required $h^{a_3}$ using $a_3\ge11/28>1/3$. The sign of the cutoff is immaterial.

For the three time reciprocals start with $(8,8,12)/28$. Move $1/28$ from the largest index to the smallest, using a fixed positional order at ties. Every resulting exponent is in the finite list. The time reciprocals sum to one and the spatial reciprocals to $1/2$. For the graph factors $2a_b/3\ge1/6\ge\gamma-2/3$, so each minimum in the observation bound permits a factor $(\mu h)^{\gamma-2/3}$. This leaves the time power $1/3+2(\gamma-2/3)=2\gamma-1$ and the three frequency powers
$$
  (7a_1/3-2/3,\ 7a_2/3-2/3,\ 7a_3/3-1).
$$
These vanish at the starting triple and give $2^{-(\max-\min)/12}$ after the move. For $D_m=2^{-|m|/24}$ the total sequence cost is at most $\sum_j (D*c)_j^2\lesssim\|c\|_2^2$. This includes two large inputs cancelling to the ball, arbitrarily separated scales and repeated bursts at different maximizing times. Absolute convergence gives an $L^1_KL^2_x$ limit. A subsequence converges in $L^2_x$ almost everywhere in time, where the three simultaneous low passes also converge in $L^6_x$ separately, identifying the product.

**Lines 141–233, both energies and the work bound supported.** In these coordinates $\varrho a_q=a_0$ and $\partial_\alpha(\varrho H^{\alpha\beta})=0$. Thus
$$
 \mathcal L_qv=a_q\square_{\mathbf g}v+2H(da_q,dv)
 =\mathcal J_q(a_qv)
$$
by $\mathcal J_q a_q=0$. The signed $\Theta_{\alpha\beta}\Theta^{\alpha\beta}$ is only bounded in absolute value by $C|\Theta|^2$. A rank-one null second form would give zero signed contraction even with positive component length. The positive estimate uses the full three-factor bound.

The slice conversion follows in both directions from $d(a_q^{\pm1})\in L^3$ uniformly, including the solved time row, and $L^6$ controlled by the spatial gradient. For vertical data the initial gradient is closed, so the Fourier primitives truncated away from zero have gradients converging in $L^2$. Homogeneous Sobolev gives a unique $L^6$ limit modulo the initial constant. Subtracting this constant preserves $\mathcal L_q v$. For normal data $v=Z/a_q$ already has the needed initial representative. In particular a constant vertical shift on a nonflat graph does not create an artificial energy.

For finiteness alone the smooth graph gives bounded $\|da_q\|_\infty$. With $G=dv$, $D\,dx=2S(T,e_0)d\mu_g$, the cutoffs shrinking at speed two have boundary factor $2D\pm V\cdot x/|x|\ge0$ multiplied by a nonpositive derivative. This works on either side of an interior trace. Gronwall for the regularized square root and spatial exhaustion first give finite vertical energy. The wave source is now integrable and the one-form lemma gives continuity. Since $v(t)-v(s_0)\in H^1$, one constant suffices for all times. Thus $A<\infty$ and $P_Z<\infty$ by the smooth graph's $L^\infty_KL^6$ bound for $\Theta$.

Only now use the uniform inequalities $A\le C(D_0+B_F+P_Z)$, $P_Z\le C\kappa(A+B_F+P_Z)$, with $D_0=\|dZ(s_0)\|_2$. Choose $\varepsilon$ so $C\kappa,2C^2\kappa\le1/2$ using $\kappa\lesssim\varepsilon^2$. Absorb in the second inequality first, then the first. The work is at most $CAP_Z$ using $dV_{\mathbf g}=\varrho\,dt\,dx$ and bounded $e_0$. Neither the initial finiteness argument nor the conversion uses a sign of the potential.

## Comparison and terminal tests

**Lines 15–36 and 237–322, first comparison supported.** Convex interpolation of both initial rows preserves compatibility and the trace bound. The strict theorem on each half gives $\mathcal I\lesssim c^2\Delta+c^6$ uniformly on the path. For fixed endpoints, integer orders zero and five control the $H^5$ norm and hence $W^{3,\infty}$. In the difference system this controls two spatial derivatives of $B_1$, the derivatives of $A^i$ and $\partial_t\mathsf M$. With $|\alpha|\le2$, every commutator differentiates the coefficient at least once, leaving at most two derivatives on $z$. Symmetry of $\mathsf M A^i$ gives the displayed negative spatial derivative of this matrix after integration. Gronwall and the solved equation give $\|z\|_{H^2}+\|\partial_tz\|_2\lesssim_{\rm pair}\delta$.

Differentiating $a_w C_p m^{-1}P(w)$ gives $a_q C_p(m^{-1}-Q^{-1}m^{-1}P\otimes m^{-1}P)C_p^T=a_q H$. Therefore the source is the negative coordinate divergence of the Taylor remainder, without a density. Its derivative is bounded by $C|z||\partial z|+C|z|^2|\partial q|$. The $L^2$ estimate puts undifferentiated factors in $L^\infty$. The $L^{6/5}$ estimate moves one to $L^3$. Both are $O_{\rm pair}(\delta^2)$ in $L^1_t$. Summing $N$ steps after the uniform vertical estimate leaves $C_{\rm pair}/N$, which vanishes at fixed endpoints. This establishes the first comparison before it is used at a terminal slice.

**Lines 326–422, negative comparison supported.** The Fourier test on $1/N<|\xi|<N$ gives the exact truncated norm after normalization. Approximation by compact tests is legitimate in $H^1$ for each fixed $N$ because the row being paired is $L^2$. The resulting supremum detects an infinite norm as well. Each required multiplier has bounded $L^\infty$ norm and gradient in $L^3$, so $\|\partial_x(b\psi)\|_2\lesssim\|\partial_x\psi\|_2$. This includes $1/A_q^{00}$ by the uniform gap. Recovering $\partial_tv$ from $\pi_q(v)=-A_q^{0\beta}\partial_\beta v$, and using $\|\partial_x v\|_{\dot H^{-1}}=\|v\|_2$ for the $L^2$ primitive, proves the momentum equivalence. Only the initial spatial difference needs inversion. Time integration and smooth slope continuity give $v\in C(I,H^1)$. No finite negative norm at the terminal face is presumed.

Choose the original trace constant small enough that the background at every $s$ is below half the first comparison threshold. Translation in normalized time preserves the equation and the plane. For each fixed pair $f,g_*$ the velocity in line 366 is smooth compactly supported and solves $\pi_q(w)(s)=g_*$, including the shift. Its higher norms may determine $\eta_0$. A segment of fixed length $\eta_0$ in these data reaches zero by the smooth theorem since $|s|\le1$. The first comparison bounds $\sup_K\|dw\|_2$ by $CN_*$. The error for its first fraction $\eta/\eta_0$, divided by $\eta$, costs at most $C_{\rm segment}\eta/\eta_0^2$. No exact linear propagator or differentiability of the nonlinear flow is needed.

Symmetry gives
$$
 \partial_\alpha(w A_q^{\alpha\beta}\partial_\beta v
       -v A_q^{\alpha\beta}\partial_\beta w)
   =w\mathcal L_qv-v\mathcal L_qw .
$$
The upper time row is $v\pi_q(w)-w\pi_q(v)$. Integration uses $dx\,dt$ with the oriented integral $0$ to $s$, valid also for $s<0$. The spatial cutoff error is at most $C R^{-1}\int_K(\|w\|_2\|dv\|_2+\|v\|_2\|dw\|_2)\,dt$, finite for each test. The initial pairing costs $CN_*\|z(0)\|_{\dot H^{-1}}$. The first bulk term costs $C_{\rm pair}N_*\delta^2$ and the second vanishes as $\eta\to0$ for fixed step, time and tests by $L^6$ against $L^{6/5}$. The terminal expression is fixed. Take this limit **before** either test supremum, the supremum over $s$ and the mesh limit. The first two bounds survive uniformly. Add slopes over steps only after returning from the step-dependent momentum.

As a low-frequency test, a real even velocity with Fourier transform $c'|\xi|^{-1}\rho(\xi)$, for smooth real even $\rho=1$ near zero of compact support, belongs to every inhomogeneous Sobolev space and has infinite $\dot H^{-1}$ norm. Share it between the two zero-height traces and add a real annular perturbation to one velocity. Small coefficients give admissible traces and a finite negative difference. The proof above uses no individual negative norm. A common large additive height constant also disappears.

## Orders, tails and the return to physical coordinates

**Lines 424–482, supported.** The bounded initial gradient permits low-pass convolution of the height. The cutoff costs at most $\max(1,\|\chi\|_\infty)$ in the trace condition, independent of the desired order. The discarded data are supported at $|\xi|\ge\mu_j$. Bounded overlap in their sum over $l>j$ and the output estimate $\|P_j z\|_2\lesssim\mu_j\|z\|_{\dot H^{-1}}$ give the squared weight $(\mu_j/\mu_l)^2$, including $j=0$. For $l\le j$ the order $k$ bound on the truncated solution gives $(\mu_l/\mu_j)^{2k}$ at $j\ge1$. Use order zero at $j=0$. Multiplication by $\mu_j^{2a}$ gives the claimed kernels with rates $k-a$ and $1+a$. The threshold is simultaneous in $a$, while summation constants may grow as either gap vanishes. Spatial inversion above the ball and integration of the time row at the ball suffice for the height when $P_0F_0\in L^2$.

For one discarded block near $l=L$, the return to $j<L$ costs $2^{-2(1+a)(L-j)}$ relative to its weighted input. At $a=-1$ this numerical bound counts $L$ outputs. Using just the first comparison would already incur that count at zero. Neither test disproves a stronger estimate for exact graphs. The strict range in the text avoids both losses.

**Lines 484–504, supported.** Summing after the time suprema over $j\ge J_0$ gives a bounded factor for $l\ge J_0$ and $O_{a,k}(2^{-2(k-a)(J_0-l)})$ otherwise. For the mixed norm the restricted $\ell^6$ norm is at most the restricted $\ell^2$ norm and the full mass is at most one on each half. Summing $2^{-|j-l|/4}$ over the same outputs gives $O(2^{-(J_0-l)_+/4})$. Splitting at $J_0/2$ proves both uniform tail claims with the respective boundedness and uniform input tails. The mass estimate keeps $1+\Delta^{-1}$.

**Lines 506–525, supported.** For $G=d_Xf$ one has
$$
 \widehat G(\tau,\zeta)
 =(\det D_p)^{-1}e^{\mathrm i\tau\beta_p\cdot\zeta}
      C_p^T\widehat q(n_p\tau,D_p^{-T}\zeta).
$$
Bounded invertibility gives both comparison norms, including the homogeneous weight at zero, on corresponding slices. The frequency indices change by at most a bounded integer, including ball interactions. Insert the neighboring sum before taking any supremum or mixed norm, using the uniform projection kernel bound and $dt=n_p\,d\tau$. A bounded index shift multiplies each tail kernel by a bounded factor at fixed orders. Here $0<c'\le n_p\le1$, so the physical unit interval on either side fits. The physical height uses its own initial ball. None of this compares different planes on all of space. Distinct affine slopes alone would have a nonzero constant difference.

## The closing paragraphs of §1

**Lines 198–216, scope supported.** The description of the submitted stopping point matches §14. Lines 203–210 describe the intended continuation. Comparing solutions on physical cones from local data, constructing rough limits and proving uniqueness in the competitor class remain beyond this submission. The first such missing implication is a localized comparison when traces agree only on the base of a physical cone. The global same-plane estimate alone gives no such restriction.

One optional clarification at lines 201–202 is to write “A variation through exact solutions has a normal component solving the homogeneous Jacobi equation.” If read as an assertion about arbitrary normal deformations, the present sentence would be too broad. At the zero graph $Z=t^2g(x)$ has $\mathcal J_0Z|_{t=0}=-2g$ for any nonzero smooth compactly supported $g$. Section 14 itself consistently retains the forcing of finite increments and does not use that broader assertion.

## Submitted source identifiers

SHA-256 below uses raw file bytes. Article paths are relative to `review/2026-12-27-publication-12-submitted` under the subproject. The shared style path is relative to the subproject.

| File | SHA-256 |
|---|---|
| main.tex | cfb2793203b428c023eabedbdeaca5882a5903e2c00621f3ef4fef7eca9f4e20 |
| references.tex | 8a60e3f5ec123c01beb0ac3c776070a633a9c88b291ad20fd6949343d80584e0 |
| sections/comparison.tex | 1444b20cd0da65b6e79b70302822f978cd92b7884befc82b9d9ec0c8e0395ff7 |
| sections/counting.tex | 740662b9b540b3206a293e6fd5d117eb0e451a1d50a03871dc0193e640c5aaa6 |
| sections/dispersion.tex | 6ec186b244487a32a000a658f0e44891e7530229e7bbf1b348c6c87b1e97f23e |
| sections/energy.tex | 64824fcc7b0689e2a6d83305e36bb3a06b30ea88ab387385fd60ec0198e9a15a |
| sections/geometry.tex | 13622645d6242a7455ba0a327ca405a9aaa0d4b455ebdf43a0b345541a9a6596 |
| sections/introduction.tex | 3d01025cfdcc96b68736f74caa7c31a7e85743ad1b057dd881c275b235db703c |
| sections/operators.tex | 399f9eafdd490d76b80b4388a11d02298d6b6e64d0443c362e1180435e916dbe |
| sections/propagation.tex | 45392886b5482e7221304b1301b251859432b79a8c92c3499c1aa18deadac8f6 |
| sections/rays.tex | bcadc91bee7b64fc6390b3408f0d78a43c932826e74746f2ef0c29d20c090b77 |
| sections/reconstruction.tex | 49dc7541bda3abcc341a08f514cea27f4c600031bebf4c3bf44216a98d775c29 |
| sections/smooth.tex | 98b7e6fd008c403c1df9058a04bf7f12148c609ed67a663691fd1ef3440e8f36 |
| sections/sources.tex | f56409f9d2c002f9a96a6d311ff1bb7f76259c1ea343e0382b8fd8d294e517e8 |
| sections/theorem.tex | 7ba10fd038443a8b655a84c0c338331f445cf6fda581f947d3665a1cfb7576ff |
| sections/traces.tex | 651a0d6ca84714419324aa1beb1823f8b0da3c630dc177e7600c29d88f2f89b6 |
| sections/transfer.tex | 5b2dad19d7183fdfa86aa3abc11ee41f90b836356f8906d777e6a8ef95e64ccd |
| sections/waves.tex | 5a7ba2934920b33768384b244d898c97ba36753da349bcd5705078c645662c81 |
| ../tex/krs.sty | 96d39b73944df059ca36d66e46d170d6d7564a3b3a6dcbe2f4e1a8b660b305f0 |

## Addendum on §1, 27 December 2026

The corrected introduction in the final review copy has raw SHA-256 5707f50777aace8dbd49ba69069e8804a95a8546b9a8f595d8c3493ba4c03d27.

**Clarification resolved.** The only change is in lines 201–206 of the corrected text. A smooth variation through exact solutions has $\mathcal J_q(a_qv)=\mathcal L_qv=0$ by differentiation. For finite increments the text retains the quadratic source, as required by §14, lines 288–312. The closing scope statement still leaves localization and rough limits for later. No further change is needed here.

## Addendum on the subsection label, 27 December 2026

The final §14 source has raw SHA-256 19407752acb024358ff52361c7bc60eda18277a39fbfa432448e99e763d5a90d.

**Duplicate resolved.** The submission used `subsec:increments` in both §4 (sources.tex, line 121) and §14 (comparison.tex, line 235). My earlier reference check missed this unused label. The only change to §14 is the rename to `subsec:path-increments`. Across the 18 final TeX files and shared style, all 344 labels are distinct and all 614 cross-references resolve. The mathematics is unchanged.
