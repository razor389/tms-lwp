# L49-03 · Independent article review of §10

26 December 2026

**Verdict.** The angular strip lemma, the same-sign kernel bound and the observation proposition in *sections/dispersion.tex* are supported under their stated inputs. I found no unsupported line in §10. The endpoint logarithm survives a flat-graph lower test. The submitted introduction has one scope ambiguity, resolved by the live wording checked below. No substantive objection remains in the reviewed implication.

## Scope and inputs

I used the submitted article at *review/2026-12-26-publication-08-submitted/*, the shared *krs.sty* and elementary analysis. I tested the two statements against earlier results as stated, without importing a dispersive estimate or assuming a flow theorem. I did not re-referee the proofs of those inputs. The separate live check concerns only the introductory status paragraph. Line numbers below refer to the submitted files unless specified.

* The plane obeys $|p|\le A_1$, $Q_p\ge q_1>0$. Use the slice-preserving graph chart and Lebesgue $dt\,dx$ of *geometry.tex* 34–78, and the given smooth exact graph on $J$ with $5/3\le r\le7/4$, $E=\sup_J\|q(t)\|_{H^r}$ small and $|J|\le1$ at 156–177. The shift is retained.
* For closed $I\subseteq J$ of length $d>0$, $M=2^k\ge1$, $\mathcal J=M^{-1}\int_I\Lambda^2$, $D^2=Md\mathcal J$ small, take the same interior launch $t_*$ throughout. See *rays.tex* 23–50, 77–105, 132–178, 393–451 and 456–467. Use the coarse null flow $W=V/V^0=n_vL_v$, $L_v=b_vH_vdu$, along with $\mathcal Z-I_3=O(D)$, $\|\mathsf w-\omega\|_{C^1_\omega}\lesssim E+D$, $\int_I\|\partial_x\mathsf w\|_\infty\lesssim D$ and $\|d(hc)\|_{L^\infty_x C^1_\omega}\lesssim\Lambda/M$. The corrected phase need not generate a null flow.
* The input satisfies $\lambda=2^j\ge\max(2,M)$, $M(1+Md)\le C_0\lambda$ by *operators.tex* 12–26. The transverse scale $\max(\lambda^{-1},\sqrt{d/\lambda})$ is $O_{C_0}(M^{-1})$. The complex data space, radial cutoff, five rows and energy bound are in *waves.tex* 9–42, 49–56. Impose additionally $\mathcal V=(\lambda/M)\mathcal J\le C_1$ by *dispersion.tex* 3–13. Constants may depend on the fixed plane bounds, profiles, $C_0,C_1$ and the stated exponent. No higher graph norm enters.

## Angular strip

For all events, exchange them to take $\tau=t-s\ge0$, put $r_0=|x-y|$, $S_0=r_0+\tau>0$, $\sigma=E+D$ and $\alpha=\nu/S_0$ with $\nu\ge\lambda^{-1}$. The trivial area bound covers $\alpha$ bounded below. Here is my check at small $\alpha,\sigma$.

1. Solve the coarse ray backwards from $x$. Differentiating in a unit angular direction gives a variation vanishing at $t$, forced by $e+O(\sigma)$ with an integrable matrix coefficient of norm integral $O(D)$. The variation is $O(\tau)$, then its value at $s$ is $-\tau e+O(\sigma\tau)$. Thus
   $$
   Q_0=X_s-y=x-y-\tau\omega+r_1(\omega),\qquad
   \|r_1\|_{C^1}\lesssim\sigma\tau .
   $$
   Differentiating the coarse eikonal in $\eta$ gives $V^\alpha\partial_\alpha\partial_\eta\mathcal U=0$. Divide by $V^0>0$ and integrate the label on the spatial segment from $y$ to $X_s$. This yields $\Delta\partial_\eta\mathcal U=(I_3+O(D))Q_0$ on the sphere. These are the estimates at lines 33–62.
2. If $\tau>0$, integration of $d(hc)$ along the straight spacetime segment costs
   $$
   \|\Delta(hc)\|_{C^1_\omega}
   \lesssim \frac{S_0}{M\tau}\int_s^t\Lambda
   \lesssim S_0\sqrt{\frac{\mathcal J_k([s,t])}{M\tau}} .
   $$
   The other bound is $O(S_0 EM^{-\delta})$, valid also at $\tau=0$. Write $e_{st}$ for the smaller factor as at lines 63–72. Homogeneity gives $\partial_\eta(h\mathcal C)=hc\,\omega+\nabla_{\mathbb S^2}(hc)$ at $|\eta|=1$. For $Z_c=\partial_\eta(\mathcal U+h\mathcal C)$ this proves
   $$
   \Delta Z_c=Q_0+O(D|Q_0|+S_0e_{st}),\qquad
   (F_0,\partial_\theta F_0)=(\omega,\omega')\cdot\Delta Z_c
   $$
   componentwise on a unit-speed meridian. This step avoids any second angular derivative of the error.
3. If $r_0<\tau/2$ the flat leading expression excludes the strip. Otherwise $r_0\ge S_0/3$. The map normalizing $x-y+r_1(\omega)$ has denominator $\gtrsim S_0$ and Lipschitz constant $O(\sigma)$ in chord distance. Its fixed point $\omega_0$ gives $Q_0=a\omega_0-\tau\omega+O(\sigma S_0\theta)$ with $a\asymp S_0$, $\theta=\angle(\omega,\omega_0)$. The strip requires $\theta<2\pi/3$, and if $r_0\ge2\tau$ also $\theta>\pi/6$. On it, the transverse component of $Q_0$ is $O(S_0\theta)$ and the parallel component is bounded by $\nu+O(D|Q_0|+S_0e_{st})$. Absorption gives
   $$
   |\partial_\theta F_0+a\sin\theta|
   \lesssim S_0(\sigma\theta+D\alpha+e_{st}).
   $$
   Thus lines 87–118 work directly in the separated case, including equal times.
4. For $\tau/2\le r_0<2\tau$ discard $\theta<C(\alpha+e_{st})$. Its area is $O(\alpha^2+e_{st}^2)$, and
   $$
   \lambda S_0 e_{st}^2\le 3\lambda M^{-2}\int_s^t\Lambda^2\le3C_1 .
   $$
   This proves the area cost $O_{C_1}(\alpha)$ even for one short spike or many disjoint bursts. The integral counts the sum of their squared masses. Using only the uniform $EM^{-\delta}$ here would leave an uncontrolled $\lambda S_0 E^2 M^{-2\delta}$.
5. On the retained strip $\partial_\theta F_0\le-cS_0\sin\theta$. Clip $F_0$ to $[-\nu,\nu]$ on the full retained meridian interval. The derivative of the clipped function equals the original derivative inside the strip and vanishes outside, almost everywhere. Interior boundary crossings have nonzero derivative and are isolated. Hence $cS_0\int_{\rm strip}\sin\theta\,d\theta\le2\nu$ there. This also rules out an extra multiplicity or dyadic angular logarithm. Azimuthal integration gives the claimed $\min(1,\nu/S_0)$ bound at lines 119–138.

## Kernel, energy and time sums

At lines 165–206 the row product uses the **same sign** and the adjoint conjugates the second amplitude. With $\xi=\epsilon\lambda z\omega$, $d\xi=\lambda^3z^2dz\,d\omega$, the column is
$$
\vartheta(z)(1,-\epsilon z\,\partial_t\widetilde u,
                     \mathrm i\epsilon z\,\partial_x\widetilde u)^T .
$$
The time entry follows from $\mathrm i\partial_t\psi_f$. The antipodal change preserves surface measure. The phase difference is $\epsilon\lambda z F_0$. The product amplitude including $z^2$ has two bounded radial derivatives and compact support away from zero. Two radial integrations give the angular integral of $O((1+\lambda|F_0|)^{-2})$. Shells of width $2^l/\lambda$ cost
$$
\lambda^3\sum_{l\ge0}2^{-2l}\min(1,2^l/(\lambda S_0))
\lesssim \lambda^3/(1+\lambda S_0).
$$
At $S_0=0$ use volume. No output annulus or almost orthogonality of corrected frequencies is assumed. The signs can be added by the triangle inequality on the direct sum. The five rows cost only a fixed factor.

For any measurable $S'\subset I$, $d'=|S'|$, each row $U_t$ has $2\to\infty$ norm $O(\lambda^{3/2})$ by input volume and $2\to2$ norm $O(1)$ by the earlier full-output energy with only one sign active. For $2\le p_t<\infty$, $1/p_x=1/2-1/p_t$, spatial Hölder gives $\lambda^{3/p_t}(d')^{1/p_t}$, sufficient when $\lambda d'\le1$.

* At $p_t=2$, fix any measurable evaluation path on $S'$. Both time integrals of the absolute kernel are bounded by $2C\lambda^3\int_0^{d'}(1+\lambda r)^{-1}dr$. The factor two allows either side of the chosen time, even on fragmented sets. Schur and the square root give $\lambda\sqrt{\log(1+\lambda d')}$. The path may depend on the input through maximization over finitely many spatial points. Continuity follows from the compact input support and bounded amplitude, so increasing finite maxima over a dense set recover $L^2_tL^\infty_x$ by monotone convergence. This justifies the norm order at lines 217–230.
* For $2<p_t<\infty$ put $\beta=2/p_t$, $b_*=p_x'=2/(1+\beta)$. The $L^1,L^1$ and $L^2,L^2$ spatial pairing bounds are $A\lesssim\lambda^2/|t-s|$ and $B\lesssim1$. For unit $L^{b_*}$ tests, at summed dyadic level $k'$ the two bounds are $A2^{(1-b_*)k'}$ and $B2^{(1-b_*/2)k'}$. The masses sum by positivity in the first and their square roots by Cauchy–Schwarz in the second. The powers have opposite signs. Splitting at $2^{b_* k'/2}=A/B$ costs $A^\beta B^{1-\beta}$. This gives lines 232–254.
* With $g(t)=\|G(t)\|_{p_x'}$, $a_*=p_t'$, $E_l=\{2^l\le g<2^{l+1}\}$ and $D_l=2^{la_*}|E_l|$, the part $n\ge l$ of the time pairing after taking out $\lambda^{2\beta}$ costs
  $$
  C_{p_t}\sum_{n\ge l}2^{n+l}|E_n||E_l|^{1-\beta}
  =C_{p_t}\sum_{n\ge l}2^{-(a_*-1)(n-l)}D_n D_l^{1-\beta}.
  $$
  Indeed the decreasing time kernel is integrable locally since $\beta<1$, and $a_*(2-\beta)=2$. Bound $D_l$ by its total and sum geometrically for fixed $n$. Symmetry and $\sum_lD_l\le\|g\|_{a_*}^{a_*}$ yield the squared bound $O(\lambda^{2\beta}\|g\|_{a_*}^2)$. Density and duality are available here at finite exponents. The square root and the small-set estimate give $\lambda^{2/p_t}\min(1,(\lambda d')^{1/p_t})$ as at lines 256–279.

## Sharpness and failed extensions

These tests use an exact affine graph $q=0$, including admissible planes with nonzero physical shift. Then $Q=Q_p>0$, $D=\mathcal V=0$, $h=0$, and $u=x\cdot\omega-(t-t_*)$ in the fixed chart. One can fix $M=1$ and take large dyadic $\lambda$. No cutoff of a model graph or limit of nonlinear solutions is needed.

* At $x-y=\tau\omega_0$, $\tau>0$, the strip has exact area $2\pi\nu/\tau$ for $0<\nu\le2\tau$. The single parallel null direction is the pole of this cap. With $\nu=\lambda^{-1}$ and $\lambda\tau\gg1$ its aperture is comparable to $(\lambda\tau)^{-1/2}$, matching transverse radius $\sqrt{\tau/\lambda}$. A unit $L^2_\xi$ profile constant on a smaller cap in the plateau annulus has scalar row of size $\gtrsim\lambda^{3/2}(\lambda\tau)^{-1/2}$ along $x=(t-t_*)\omega_0$ over time $\tau$ starting at $t_*$. The phase variation there is less than a fixed small constant. This costs $\gtrsim\lambda$ in $L^2_tL^\infty_x$.
* Using the whole plateau annulus with constant positive unit-normalized profile gives size $\gtrsim\lambda^{3/2}$ on $|x|+|t-t_*|\le c/\lambda$. On a centered observation interval of length $d'$ this gives $\gtrsim\lambda^{3/p_t}\min(d',\lambda^{-1})^{1/p_t}$, sharp for $p_t>2$ and for short observations at $p_t=2$.
* A mixed-sign scalar kernel at the same input frequency has phase $(x-y)\cdot\xi-(t+s-2t_*)|\xi|$. At $x=y$, $t+s=2t_*$ its size is a positive constant times $\lambda^3$ even for $\lambda|t-s|\gg1$. The proof correctly avoids this product.

**Independent endpoint test.** The square root of the logarithm is necessary for uniform data on long intervals in wavelength units. Let $S'=I=[0,d]$ and evaluate the first positive-sign row at
$$
x(t)=t e_1+\lambda^{-1}\sum_{1\le j\le\lfloor\lambda t\rfloor} Z_j
$$
with independent standard two-dimensional Gaussian vectors in $e_1^\perp$. Denote the path operator by $A_x$. This averages over finitely many ordinary Gaussian integrals. Fubini holds by the volume bound. For $t>s$, write $a=\lambda(t-s)$, $m=\lfloor\lambda t\rfloor-\lfloor\lambda s\rfloor$. Then $|m-a|\le1$. Gaussian integration of the transverse oscillation and $v=1-\omega_1$ give the expected kernel of $A_x A_x^*$ as
$$
\frac{\lambda^3}{(2\pi)^2}
\int_0^\infty \vartheta(z)^2 z^2
\int_0^2 e^{-\mathrm i a z v-m z^2(2v-v^2)/2}\,dv\,dz .
$$
Multiply the inner integral by $a$ and split at $v=1$. The substitutions $w=av$ and $w=a(2-v)$ give
$$
\frac{1}{z^2+\mathrm i z}
+\frac{e^{-2\mathrm i a z}}{z^2-\mathrm i z}+o(1)
\qquad(a\to\infty).
$$
Indeed on $0\le w\le a$, for $a\ge2$ and $z\ge z_{\min}>0$ on the support, the common absolute majorant is $\exp(-z_{\min}^2 w/4)$. The convergence after factoring out the oscillation is uniform for $|m-a|\le1$ and $z$ in the fixed compact annulus. Radial integration by parts eliminates the oscillatory term in the limit. The first term has real part $1/(1+z^2)>0$. Consequently the real expected kernel is $\ge c\lambda^3/a$ for $a\ge a_0$ uniformly. The contribution for $|t-s|<a_0/\lambda$ is bounded absolutely by $C\lambda^2d$. Integration on the rest, using symmetry, gives
$$
\mathbb E\|A_x^*1_I\|_2^2
\ge c'\lambda^2d\log(\lambda d)-C'\lambda^2d .
$$
Some measurable path attains at least this lower bound. Dividing by $\|1_I\|_2^2=d$ and taking square roots proves the logarithmic lower test for $\lambda d$ sufficiently large. This concerns the comparison-wave norm. It gives no counterexample to well-posedness.

## Scope of the conclusion and disposition

* **Substantive review.** No gap found in the deduction of §10 from the stated inputs. It is a homogeneous observation on one fixed optical family, with all spatial output frequencies. Neither a retarded estimate nor a change of launch time follows by the same argument.
* **Next unsupported implication.** The count and slope observation in *introduction.tex* 164–175 are an outline. In particular the formula
  $$
  \lambda\|P_jq\|_{L^2_K L^\infty_x}^2
  \lesssim \lambda^{3-2r}C_j^2N_j\log(1+\lambda d/N_j)
  $$
  still requires a transfer to the one-form evolution. A checkable sufficient intermediate target on each piece $D_i$ is
  $\|P_jq\|_{L^2_{D_i}L^\infty_x}\lesssim \lambda^{-r}C_j W_2(|D_i|)$
  with constants uniform over the partition, including input outside the band and residuals at other frequencies. Squaring, adding and using concavity of the logarithm then gives the display. The partition count needs a separate argument. These are outside the §10 conclusion.
* **Editorial review of the submitted version.** The last paragraph of *introduction.tex* 212–217 correctly reserves the transfer, improvement, construction and comparison. The phrase “each optical interval” at 215 could include intervals satisfying only §§7–9. For fixed $M,I$ and $\mathcal J>0$ the earlier scale condition allows arbitrarily large $\lambda$, so it alone gives no uniform bound for $\mathcal V$. I suggested explicitly mentioning the additional budget. No other editorial change is needed for this reading.

## Separate live introduction check

The live *publication/sections/introduction.tex* at lines 212–218 now qualifies the dispersion assertion by the reference to **eq:disp-budget**. This agrees with the submitted §10 hypotheses and resolves the editorial objection. The remaining proof obligations are still identified. Its raw SHA-256 was `7c048040c8e288d107c52395c61dfff88aaaf0b307276b41bcc486dffd5ad26b`. This check is separate from the submitted inventory.

## Submitted source inventory

The fourteen TeX paths are relative to the submitted directory. The style file is the shared one at *../tex/krs.sty* relative to *tms-3d-lower/*. Digests use raw file bytes.

| Source | SHA-256 |
| --- | --- |
| main.tex | 14422291cd8f615405807c6fa514a8acdbffea6138227dd175c0b1d611575c59 |
| references.tex | 8a60e3f5ec123c01beb0ac3c776070a633a9c88b291ad20fd6949343d80584e0 |
| sections/dispersion.tex | 6ec186b244487a32a000a658f0e44891e7530229e7bbf1b348c6c87b1e97f23e |
| sections/energy.tex | 64824fcc7b0689e2a6d83305e36bb3a06b30ea88ab387385fd60ec0198e9a15a |
| sections/geometry.tex | 13622645d6242a7455ba0a327ca405a9aaa0d4b455ebdf43a0b345541a9a6596 |
| sections/introduction.tex | ffca91092dcbf21b47dc4519e202304354247fc1a8ac41fe05c43b7b29d90162 |
| sections/operators.tex | 399f9eafdd490d76b80b4388a11d02298d6b6e64d0443c362e1180435e916dbe |
| sections/propagation.tex | 45392886b5482e7221304b1301b251859432b79a8c92c3499c1aa18deadac8f6 |
| sections/rays.tex | bcadc91bee7b64fc6390b3408f0d78a43c932826e74746f2ef0c29d20c090b77 |
| sections/reconstruction.tex | 49dc7541bda3abcc341a08f514cea27f4c600031bebf4c3bf44216a98d775c29 |
| sections/sources.tex | f56409f9d2c002f9a96a6d311ff1bb7f76259c1ea343e0382b8fd8d294e517e8 |
| sections/theorem.tex | 7ba10fd038443a8b655a84c0c338331f445cf6fda581f947d3665a1cfb7576ff |
| sections/traces.tex | 651a0d6ca84714419324aa1beb1823f8b0da3c630dc177e7600c29d88f2f89b6 |
| sections/waves.tex | 0c67af3d07acd10bc8b9ada6ef26aebbd08188381d6a8352070b42874dd6ff19 |
| krs.sty | 96d39b73944df059ca36d66e46d170d6d7564a3b3a6dcbe2f4e1a8b660b305f0 |
