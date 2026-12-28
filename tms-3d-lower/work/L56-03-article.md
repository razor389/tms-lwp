# L56-03 · Independent article review of physical cone uniqueness

27 December 2026

**Verdict.** The local norm and reflection lemma, the local short comparison, the common-plane estimate and the cone proposition in §17 are supported under the submitted hypotheses. The closing scope in §1 is accurate. I found no unsupported inference in §17. The first outstanding assertion of the full Cauchy theorem is existence for all admitted physical data on the common slab in sections/theorem.tex, lines 57–64.

I reviewed §17 and the closing scope of §1 in review/2026-12-27-publication-15-submitted. All locators below are source lines, with section filenames relative to sections/. I used the submitted statements of earlier results at their stated hypotheses, elementary analysis and the shared notation style. This review tests the deduction in §17 independently of the earlier proofs.

**Quantifiers.** In cones.tex, lines 11–24, take either $\epsilon=\pm1$, any $\tau_0,z_*$ and $0\le d<R_0$. Both distributional graphs are defined on a neighborhood of the closed cone, relative to the included end faces. On compact subcylinders they have a uniform positive lower bound for $Q$ and locally uniform $L^\infty_\tau H_z^b$ bounds for their slopes through the faces, with $b=r\in(5/3,7/4]$ for $P^0$ and $b=5/3$ for $P^1$. Equality of the full rows on the initial ball implies equality on every closed ball of radius $R_0-t$ at $\tau_0+\epsilon t$, and one constant height difference. No $\mathcal I$ bound, global integrability, or approximation hypothesis on either given graph enters this proposition.

## 1. Local norm and reflection

**Supported** (cones.tex, lines 30–131). Work in $dy$ on $B_\rho$, $1/2\le\rho\le1$. The centered primitive gives the quotient by constants. The velocity tests give the dual of the gradient norm on zero-boundary tests. These parts separate compatible rows, and restricting the ball can only decrease each part. For $V=(f,\partial_y h)$ the primitive of the dilated spatial row is $h(\rho\,\cdot)/\rho$. The test on $B_\rho$ from a unit-gradient test $\psi$ on $B_1$ is $\rho^{-1/2}\psi(y/\rho)$. Both contributions therefore have the same factor $\rho^{5/2}$ in the stated formula. Poincaré and the test bound give continuity from $L^2(B_1)$, jointly with $\rho$ by continuity of dilation. For a globally compatible $L^2$ row with finite $\dot H^{-1}$, the multiplier $-{\rm i}\xi\cdot/|\xi|^2$ recovers an $L^2$ primitive from its spatial part. The velocity tests extend by zero. This proves both restrictions, including zero frequency (comparison.tex, lines 10–13 and 326–334).

I recover the moment conditions by asking for two scalar normal jets beyond the value, and for the folded velocity test to have zero trace. For $c=(-10,40,-45,16)$,
\[
 \left(\sum_i c_i/i,\ \sum_i c_i,\ \sum_i (-i)c_i,\ \sum_i i^2 c_i\right)
 =(-1,1,1,1).
\]
The interior radii in the folds are at least $3/8$. Thus the radial changes of variables and all needed derivatives are uniformly bounded in both directions. The matched jets in the normal variable, differentiated tangentially, remove surface terms through derivative three. Extending $h-h_{B_\rho}$ then taking its gradient preserves compatibility and controls the spatial negative norm by its extended $L^2$ primitive.

In the velocity pairing, changing exterior distance $t$ to interior distance $s=it$ gives the exact factor $(c_i/i)(\rho+s/i)^2/(\rho-s)^2$ before the cutoff. The first sum cancels the interior test at $s=0$. The folded gradient in $L^2$ costs at most $C(\|\partial_y\psi\|_2+\|\psi\|_{L^2(B_2)})\lesssim\|\partial_y\psi\|_2$. Cutting off this vanishing smooth test in a boundary layer of width $\delta$ costs $O_\psi(\sqrt\delta)$ in $H^1$. This gives the asserted dual bound. For the smooth outer collar correction, the difference of each scalar and its extension vanishes to order three. After a width-$\delta$ cutoff, the derivative of order $k\le3$ has $L^2$ cost $O_F(\delta^{3-k+1/2})$. This suffices for $H^2$ of both rows, and for $\dot H^{-1}$ by the primitive and the bounded support of the velocity.

**Boundary test.** Take zero spatial row and $f_\delta=\delta^{-1}\Phi((\rho-|y|)/\delta)$ for fixed nonnegative nonzero $\Phi\in C_c^\infty(1,2)$. A unit-gradient zero-boundary test has $L^2$ norm $O(\delta)$ on this shell by integration from the boundary, while $\|f_\delta\|_2=O(\delta^{-1/2})$. Hence $\mathcal N_\rho=O(\sqrt\delta)$. The zero extension has $\dot H^{-1}$ bounded below by a fixed positive constant by pairing with a test equal to one on $B_1$. This disproves a replacement by zero extension and distinguishes the role of the negative moment from smooth matching.

## 2. Uniform local short comparison

**Supported** (cones.tex, lines 133–187). The inputs are short.tex, lines 126–187, 205–211 and 327–345, with smooth compatible data as in smooth.tex, lines 10–17. The smooth zero-difference argument is in completion.tex, lines 41–93. For physical time translated to the launch face the slope perturbation becomes $C_p^{-T}V(D_p^{-1}x)$. At later faces the extra shear is a translation. Uniform matrix bounds on $|p|\le A_1,\ Q_p\ge q_1$ give finite block overlap including the ball and equivalent global $|\xi|^{-1}$ weights. Since $0<n_p\le1$, both physical directions are available to distance $h_j$ (geometry.tex, lines 21–56, comparison.tex, lines 506–519).

For input $P_k V$ and output $P_l\mathsf E_\rho P_k V$, the $L^2$ bound costs a constant. For $l>k$ the bound via two derivatives costs $C2^{-2(l-k)}$. After placing $2^{5l/3}$ on the output and $2^{5k/3}$ on the input the factors are $2^{-(l-k)/3}$ for $l>k$ and $2^{-5(k-l)/3}$ otherwise. This also treats $l=0$. Reconstruction is legitimate by the $L^2$ bound on restrictions. The ratio of the window weights costs at most $\sqrt{1+|l-k|}\,2^{|l-k|/32}$, leaving an $\ell^1$ kernel for both the supremum and the square sum. This gives the uniform extension bound $C_E$ and both Sobolev estimates. Also $\sup_{j,l}\omega_{jl}2^{-l/3}<\infty$, so $H^2$ approximation suffices for $R_j$.

With $c_L=c_{\rm ph}/(2+4C_E)$ one has
\[
 R_j\big(V^0+\mathsf E_\rho(V^1-V^0)\big)
 \le (1+2C_E)c_L=c_{\rm ph}/2 .
\]
The smooth approximants preserve agreement on the entire initial ball. For each approximant the modified solution agrees with $U^1$ on the physical cone by the zero-data implication. In particular the Hessian-dependent Gronwall factor never multiplies a nonzero datum. Use the common-plane global comparison with $U^0$ on the modified difference, which is compactly supported initially, then restrict at $\rho-d_*$ and let the approximation error tend to zero on the right. This needs no global negative norm of $V^1-V^0$ and gives $C_L$ independent of $j,\rho$ and higher norms.

## 3. Compatible traces on a common plane

**Supported** (cones.tex, lines 189–298). For $\tau=\tau_c+Rs,\ z=z_c+Ry$, dividing height by $R$ leaves the complete physical covector composed with the dilation. The solved system scales by the same factor $R$ on both sides (geometry.tex, lines 103–115, short.tex, lines 15–29). At $s=\epsilon a$ the time component is still the $s$ derivative. The evolution in $a$ acquires the sign $\epsilon$.

For $G_R=G(z_c+R\,\cdot)$ one has $\|G_R\|_{\dot H^b}=R^{b-3/2}\|G\|_{\dot H^b}$. In the low ball the squared Cauchy–Schwarz integral after subtracting the central value has radial factor $\int_0^1 v^{4-2b}\,dv$. It controls the function on $B_3$ and its first two derivatives. On the complementary frequencies point evaluation uses $\int_1^\infty v^{2-2b}\,dv$. Both bounds are uniform for $5/3\le b\le7/4$. Smooth cutoff multiplication then bounds the centered trace in $H^b$. The correction $H_c\,\partial_y\chi_*$ is controlled in $H^2$ by $\|\partial_y H_c\|_{H^1(B_3)}+\|\partial_y H_c\|_{L^\infty(B_3)}$ since $H_c(0)=0$. This proves the claimed power, including the cost $|P(\tau,z_c)-p|$ for a fixed plane.

Use traces.tex, lines 7–19, on finitely many nested cylinders relative to the time faces. Weak continuity and the local bounds give actual slice bounds everywhere. Compactness gives one spatial and temporal clearance for the $4R$ balls and elapsed times at most $R/4$ inside the working cover, truncated at an included face. Joint continuity gives a common compact timelike plane family and a common modulus on the closed smaller cylinders. At each agreeing center take $p=P^0(\tau_c,z_c)=P^1(\tau_c,z_c)$. The two cut perturbations are small at every slice because $R^{b-3/2}\le R^{1/6}$ and the center error tends uniformly to zero. This radius can depend on both solutions.

For $j\ge2$, the single compact convolution of radius $\eta=2^{-j}$ sees only the true slope on $B_{3/2}$ since $3/2+\eta<2$. It preserves agreement initially on $B_{1-\eta}$. Thus $D(0)=0$ and $D$ is continuous for $\rho(a)=1-\eta-a\ge1/2$. On the interior the smoothed path is $C^1$ in $a$ with all spatial derivatives, including one-sided derivatives. At each time short.tex, lines 31–45 and 114–124, yields the signed residual $\epsilon f_j^i$ with zero spatial part and global $\dot H^{-1}$ cost $O(2^{-11j/6})$ for the slice extension. No evolution equation for the cutoff on its outer annulus is used.

## 4. Recovering admissible full launches

**Supported** (cones.tex, lines 300–335). On a segment with $D(a)\le 2^{-\theta j}$ put $Z=\mathsf E_{\rho(a)}(A^1-A^0)$. We have
\[
 \|Z\|_{H^{5/3}}+2^{-j/32}\|Z\|_{H^{5/3+1/32}}\lesssim\delta_0,
 \qquad \|Z\|_{\dot H^{-1}}\lesssim D(a).
\]
The first two terms follow by applying the extension bounds after smoothing. They control the unweighted norm and the high weight, including the return $l>j$. For $l\le\sigma_1j$, $\|P_lZ\|_2\lesssim2^l\|Z\|_{\dot H^{-1}}$ even at $l=0$. Hence the middle weight costs at most $C\sqrt{1+j}\,2^{-(\theta-8\sigma_1/3)j}=o(1)$. Above $\sigma_1j$, the gap $\sigma_1-\sigma_0>0$ bounds the middle weight uniformly. The strict reference gap gives $\sup_l\sqrt{1+l}\,2^{-(r-5/3)l}<\infty$ for $SV^0$. Therefore the two perturbations $SV^0$ and $SV^0+Z$ cost at most $c_L/(4C_{\rm ph})$ in $R_j$ by choosing $\delta_0$ small at fixed $r$, then $R$ small, then $j$ large. Smooth collar approximation raises this threshold to at most $c_L/(2C_{\rm ph})$. After adding $p$ these traces agree with the full $A^i$ on the ball and some outer collar. The propagated perturbations cost at most $c_L/2$ for the next restart. Only the difference underwent reflection.

**Frequency test.** Take zero spatial row and velocity $\delta\sum_{m\ge2}m^{-1}2^{-5l_m/3}\psi(y)\cos(2^{l_m}y_1)$ with $l_m=m^4$ and real nonzero $\psi$ having smooth Fourier transform supported in $B_{1/8}$. Disjoint Fourier supports give $H^{5/3}$ size $O(\delta)$. At $j=2l_m$ the mollifier multiplier tends to one on the $m$th pair of packets, and the $P_{l_m}$ symbol tends to one there by theorem.tex, lines 28–36. Because $l_m\le\sigma_0 j$, the middle weight times $d_{l_m}^*$ is bounded below by $c\delta m$. Thus small $H^{5/3}$ alone cannot provide uniformly small $R_j$ of a smoothed trace. For an individual such packet the negative norm is comparable to $2^{-8l_m/3}$ times its $d_{l_m}^*$ size, testing the recovery exponent. The first failed line in a proposed extension to two unrestricted order-$5/3$ slopes would be cones.tex, lines 306–308. A sufficient replacement for that step is a uniformly small $\sup_l\sqrt{1+l}\,d_l^*(V^0(a))$ in addition to the unweighted bound. This is a trace test only.

## 5. Fixed observation time, first contact and exhaustion

**Supported** (cones.tex, lines 337–416). On $[a_-,a_+]$ of length at most $h_j$ every launch reaches the fixed target $\epsilon a_+$ on the same ball of radius $\rho(a_+)$. For signed $h$ with $a+h$ in that interval, the launch at $a$ reaches $\epsilon(a+h)$ since $|h|\le h_j$. Its restart and the launch at $a+h$ both reach the target since
\[
 |\epsilon a_+-\epsilon(a+h)|=a_+-a-h=\rho(a+h)-\rho(a_+)\le h_j .
\]
Uniqueness for the smooth restart and zero-difference cone agreement identify the target with the original one. For a fixed launch at $a$, choose a fixed ball within $B_{3/2}$ extending just into its matching collar. It contains $B_{\rho(a+h)}$ for sufficiently small $|h|$ of either allowed sign. On this fixed ball the $L^2$ expansion is
\[
 A(a+h)-U^a(\epsilon(a+h))
   = h\epsilon f_j(a)+o_{a,j}(|h|).
\]
The constant term vanishes throughout the ball. Both restrictions from §17.1 apply since the derivative and remainder have compatible spatial rows. Applying local comparison gives a target increment bounded by $C|h|2^{-11j/6}+o_{a,j}(|h|)$. This argument permits a separate exterior choice at each launch and works with only inward increments at an included time face.

The resulting target path is continuous in $\mathcal N_{\rho(a_+)}$. Its distance from the first target value has upper right derivative at most $C2^{-11j/6}$ before $a_+$. Subtract a line of strictly larger slope through zero at $a_-$. A positive end value would give a minimum at an earlier point, contradicting the strict right derivative bound. Applying the result to both paths and comparing their first launches once gives
\[
 D(a_+)\le C_4 D(a_-)+C_4(a_+-a_-)2^{-11j/6}.
\]
The little-oh terms never need to be summed over launches. The constant is uniform in $j$, the radius and the chosen higher norms.

Choose $a_*\le1/4$ positive with $\nu=11/6-\theta-a_*\log_2 C_4>0$. For any first contact at $a\le a_*$ at most $1+(1+j)a_*$ intervals give $2^{\theta j} D(a)\le a_* C_4^{1+a_*}2^{-\nu j}$. For sufficiently large $j$ this is strictly less than one. Thus the bound holds throughout the shortened slab. Only one $\eta$ is spent in the radius. At each fixed $a$, every $1/2<\rho<1-a$ is eventually inside the target. Strong $L^2$ convergence there, monotonicity, and separation by $\mathcal N_\rho$ yield equality. Joint continuity supplies the closed boundary.

Take the same sufficiently small $R<R_0-d$ at all centers. At time $t$ let $B=R_0-t$. For any point at distance $v\le B-h$ from $z_*$ choose a center on the same radius at distance $\min(v,B-R)$. Its initial radius-$R$ ball is contained in the agreement set, and its distance to the chosen point is at most $R-h$. This proves coverage at all $0\le h\le\min(a_*R,d-t)$, including tangency by continuity. At most $\lceil d/(a_*R)\rceil$ positive advances suffice. The case $d=0$ is immediate. The $C^1$ representatives and connectedness give one height constant.

**Sharp tilted example.** Set $\tau_0=0$, $z_*=0$, $w=\tau+z^1$, $\phi^0=2w$, $\phi^1=2w+F(\epsilon w)$, with $F(0)=0$ and $F'$ smooth, zero off $[R_0,R_0+\delta]$ and positive inside. Both solve the divergence equation since $dw$ is flat null, $Q=1$ and the Hessians are multiples of $dw\otimes dw$. The plane has $n=1/\sqrt5$, shift $4e_1/5$ and physical inverse spatial entry $H_{\rm ph}^{11}=-3$. On the side with $\omega=\epsilon e_1$ the two coefficients in completion.tex, lines 74–89, satisfy $A=D=1/\sqrt5$. The null flux is allowed to degenerate. The slopes agree on the base and through $|z|\le R_0-t$, but differ at $z=\epsilon(R_0-t+\lambda)e_1$ for every $0<\lambda<\delta$. This tests both signs and prevents any enlargement of the guaranteed ball.

The example already obeys the local hypotheses. To cut the Cauchy data, take a smooth radial cutoff $\chi$ equal to one through $B_{R_0+2\delta}$, zero outside a larger ball, with $|z||\partial_z\chi|\le c$ by a long logarithmic transition. Cutting height and velocity adds $(0,\phi_0^i\partial_z\chi)$ of size $O_F(c)$ to the null row $\chi P^i(0)$. Thus $Q\ge1/2$ for small $c$. Any smooth timelike evolution of these cutoff data agrees with the respective example in slope through $|z|\le R_0+2\delta-t$ during common existence by the smooth cone argument. The sharpness test uses the explicit local graphs and requires no large-data construction.

## 6. Closing scope in §1

**Supported** (introduction.tex, lines 198–218, theorem.tex, lines 49–99, main.tex, lines 17–33). For any reference with the displayed solution regularity, $a=s-1$ gives the required $r=\min(a,7/4)>5/3$. A competitor on the common slab has exactly the required local hypotheses through its included faces. Each point is reached from an initial ball with $R_0>d$, and identical initial heights remove the constant. The comparison requires no spacetime bound for the competitor. The phrase “full class” pertains to the competitor.

**Remaining test outside §17.** Existence in theorem.tex, lines 57–64, still requires constructing one solution on a common physical slab. The comparison radius above depends on both graphs. At the initial face alone the common-plane estimate with $p=G(z_c)$ gives the data-only smallness $C R^{r-3/2}M$. A checkable next requirement for the global bounds is to glue the single-plane solutions from completion.tex, lines 190–219 and 336–363, with a bounded-overlap spatial cover, and prove the summed bounds of theorem.tex, lines 65–76, including the low height block and the separate time suprema in $X_\sigma$. Cone equality supplies consistency on overlaps. The slab estimates, continuity and maximal-flow assertions lie beyond this review.

## Submitted files

Raw SHA256 digests. Paths for the article are relative to the frozen directory, and the style path is relative to the subproject.

| File | SHA256 |
| --- | --- |
| main.tex | 9bff198f8516e636c423036c770a79b4ec3f6d00562ea0a7ec44bd7b797ed60e |
| references.tex | 8a60e3f5ec123c01beb0ac3c776070a633a9c88b291ad20fd6949343d80584e0 |
| sections/comparison.tex | 19407752acb024358ff52361c7bc60eda18277a39fbfa432448e99e763d5a90d |
| sections/completion.tex | 61c5d58601873a634003940e82d807cfd863ce0d5a2a02eb99b240bc70f832b6 |
| sections/cones.tex | 000fa001e00bc235777cd962ec9f7a33f0d88b1d1506600a515d762775cdf9f9 |
| sections/counting.tex | 740662b9b540b3206a293e6fd5d117eb0e451a1d50a03871dc0193e640c5aaa6 |
| sections/dispersion.tex | 6ec186b244487a32a000a658f0e44891e7530229e7bbf1b348c6c87b1e97f23e |
| sections/energy.tex | 64824fcc7b0689e2a6d83305e36bb3a06b30ea88ab387385fd60ec0198e9a15a |
| sections/geometry.tex | 13622645d6242a7455ba0a327ca405a9aaa0d4b455ebdf43a0b345541a9a6596 |
| sections/introduction.tex | 2b72ed760a33b9d1e7e57740bf3e197c1ab611867598a047a7f5dbd8db26adbc |
| sections/operators.tex | 399f9eafdd490d76b80b4388a11d02298d6b6e64d0443c362e1180435e916dbe |
| sections/propagation.tex | 45392886b5482e7221304b1301b251859432b79a8c92c3499c1aa18deadac8f6 |
| sections/rays.tex | bcadc91bee7b64fc6390b3408f0d78a43c932826e74746f2ef0c29d20c090b77 |
| sections/reconstruction.tex | 49dc7541bda3abcc341a08f514cea27f4c600031bebf4c3bf44216a98d775c29 |
| sections/short.tex | e49073cd95f25a0d868e16f9d634cf2b81d1dd516014d35c02ee46bb45e5d8ad |
| sections/smooth.tex | 98b7e6fd008c403c1df9058a04bf7f12148c609ed67a663691fd1ef3440e8f36 |
| sections/sources.tex | f56409f9d2c002f9a96a6d311ff1bb7f76259c1ea343e0382b8fd8d294e517e8 |
| sections/theorem.tex | 7ba10fd038443a8b655a84c0c338331f445cf6fda581f947d3665a1cfb7576ff |
| sections/traces.tex | 651a0d6ca84714419324aa1beb1823f8b0da3c630dc177e7600c29d88f2f89b6 |
| sections/transfer.tex | 5b2dad19d7183fdfa86aa3abc11ee41f90b836356f8906d777e6a8ef95e64ccd |
| sections/waves.tex | 5a7ba2934920b33768384b244d898c97ba36753da349bcd5705078c645662c81 |
| ../tex/krs.sty | 96d39b73944df059ca36d66e46d170d6d7564a3b3a6dcbe2f4e1a8b660b305f0 |
