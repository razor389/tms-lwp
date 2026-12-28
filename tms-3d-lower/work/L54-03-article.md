# L54-03 · Independent article review of §15 and the close of §1

27 December 2026

**Verdict.** The physical ball comparison, fixed-plane completion, and limit comparisons are supported under the submitted earlier statements. I find no unsupported line in these arguments. The last paragraph of §1 accurately delimits the partial result. This review tests the deductions from the earlier statements, without certifying their proofs or the full Cauchy theorem.

The mathematical inputs are the submitted paper in `review/2026-12-27-publication-13-submitted`, the shared notation file and elementary analysis. File names below refer to `sections/` unless otherwise indicated. `main.tex` lines 36–52 give the order. I use `theorem.tex` lines 10–18 and 28–47 for the divergence equation, inhomogeneous blocks and order of norms. The fixed range throughout is $5/3<r\le7/4$, $\Delta=r-5/3$, $\rho=2r-3$, $I=[-1,1]$ in the chart indicated. A small threshold is chosen using the plane bounds and fixed profiles only. Constants for higher orders and continuity at fixed $\Delta$ are distinguished below.

## Physical balls

Take any $|p^i|\le A_1$, $Q(p^i)\ge q_1>0$ with smooth compatible $H^\infty$ perturbation slopes of physical $H^r$ norm at most $c\sqrt\Delta$ at zero. Take any two physical times in $I$, either order $\epsilon=\pm1$, and any finite ball with $R>d_*=|\tau-\tau_0|$. The case $d_*=0$ is immediate.

**Cone agreement is supported** (`completion.tex` lines 41–93). Here $P^i=d_X\phi^i$, $W=\phi^1-\phi^0$ and $Q=Q(P^0)$. Let $G=d_XW$, take $\mathbf g=m+P^0\otimes P^0$, and raise indices with $H_0=\mathbf g^{-1}$. The identity $H_0-H_1=H_0(H_1^{-1}-H_0^{-1})H_1$ gives exactly the two terms in lines 50–52. The harmonic identity in `geometry.tex` lines 103–107 applies directly in physical coordinates by the same trace calculation. Thus
\[
 f=\mathbf D^\alpha G_\alpha=(H_0-H_1)^{\alpha\beta}\partial_{\alpha\beta}\phi^1,
 \qquad |f|\le C|G||\partial_X P^1|,\qquad dG=0 .
\]
This computation needs no timelike segment between the slopes. For $S=G\otimes G-\tfrac12\mathbf g H_0(G,G)$ and $\mathfrak j^\alpha=-S^\alpha{}_\beta T^\beta$, `energy.tex` lines 19–23 and 48–55 give
\[
 \partial_\alpha(\sqrt Q\,\mathfrak j^\alpha)
 =-\sqrt Q\big(fG(T)+S^\alpha{}_\beta\mathbf D_\alpha T^\beta\big).
\]
Only the tensor identity is used. Differentiating $T=-nH_0d\tau$ and adding the Christoffel term bounds $|\mathbf D T|$ by $C|\partial_XP^0|$. The constants may depend on the two compact-cone slope ranges and margins. Since $n\mathfrak j^0=S(T,T)$ and $\sqrt Q=n\sqrt{\det g}$, the face density is $\sqrt{\det g}\,S(T,T)$ against $dz$. Twice $S(T,T)$ is $|G(T)|^2+|G|_g^2$ with the second term restricted to the slice. This is equivalent to the full positive coordinate square on the cone.

Write $s_z=|z-z_*|$, $\omega=\partial_z s_z$, $\alpha=d\tau+\epsilon ds_z$. For the face integral $E(h)$ at $\tau_0+\epsilon h$,
\[
 E'(h)=\epsilon\int_{B_{R-h}}\partial_\alpha(\sqrt Q\,\mathfrak j^\alpha)\,dz
 -\int_{\partial B_{R-h}}\sqrt Q\,(\mathfrak j^0+\epsilon\omega\cdot\mathfrak j^{\rm sp})\,dS_z .
\]
Here $dS_z$ is Euclidean. The moving radius supplies the unsigned $\mathfrak j^0$ term in both time directions. From `geometry.tex` lines 21–32, writing $P^0=(v,w')$, we have $|\beta|=|v||w'|/(1+|w'|^2)<1$ and
\[
 -H_0\alpha=A T+D N,\quad A=(1-\epsilon\beta\cdot\omega)/n>0,\quad
 D=|\nabla s_z|_g,\quad N=-\epsilon\nabla s_z/D,\quad
 A^2-D^2=Q^{-1}(v-\epsilon w'\cdot\omega)^2 .
\]
The side pairing is $A S(T,T)+D G(T)G(N)$. Completing squares in $L=T+N,\ \underline L=T-N$ gives $(A+D)/4,(A-D)/4,A/2$ on $|LW|^2,|\underline L W|^2,\sum_i|E_iW|^2$ respectively. Thus $E'(h)\le C\sup_{B_{R-h}}(|\partial_XP^0|+|\partial_XP^1|)E(h)$. For $C^2$ timelike graphs Gronwall propagates zero. The height constant follows by connectedness. A uniform bound for nonzero increments needs the separate argument below.

**Tilt and concentration tests.** Take $p=(2,2,0,0)$, $Q_p=1$, so the spatial entry $H^{11}=-3$ precludes a naive positive physical spatial block. Here $n=1/\sqrt5$, $\beta=(4/5,0,0)$ and $A=D=1/\sqrt5$ at $\omega=\epsilon(1,0,0)$. With $\phi^0=p\cdot X$, let
\[
 \phi^1=\phi^0+\delta\lambda^{1/2-r}\sin(\lambda(\tau+z^1)),\qquad \lambda\ge1 .
\]
Its slope is a multiple of $d\tau+dz^1$ depending on $\tau+z^1$, hence $Q=1$ and the divergence vanishes. At those side directions $LW=E_iW=0$ while $\underline L W$ can be nonzero. To realize the test with admissible traces multiply the perturbation height and velocity at zero by a fixed smooth compact cutoff in $\lambda z$ equal to one on $|\lambda z|\le2$. The resulting perturbation slope is $\delta\lambda^{3/2-r}$ times a fixed smooth profile in $\lambda z$, including the cutoff derivative. Its $H^r$ norm is $O(\delta)$ and the margin persists for sufficiently small $\delta\lesssim c\sqrt\Delta$. By smooth construction and the preceding zero comparison the exact wave is recovered for $|\tau|\le1/\lambda$, $|z|\le2/\lambda-|\tau|$. Hessians can reach order $\delta\lambda^{5/2-r}$. The example tests the missing transversal square and shows that the pointwise Hessian bound alone cannot be taken uniform.

**Extension and quantitative estimate are supported** (`completion.tex` lines 19–39 and 95–178). For $v=V-\operatorname{avg}_{B_R}V$, averaging $|V(z)-V(y)|^2$ gives $\|v\|_2^2\le C R^2\|\partial_zV\|_2^2$ on $B_R$. Along $(1-\theta)z+\theta y$ change the endpoint of coefficient at least $1/2$, at inverse Jacobian cost at most eight. Outside the ball the reflected radius has absolute derivative one and angular factor $(2R-s_z)/s_z\in[1/3,1]$, hence inverse volume cost at most nine. The outer cutoff costs $C R^{-1}\|v\|_2$. For collar width $\delta<R/4$ also inside the given neighborhood, $v-v_{\rm ref}=O(\delta)$ cancels the cutoff derivative. The gradient correction and extended exterior velocity have $L^2$ cost at most $C_{V,w,R}\delta^{1/2}$. The joined extension equals the original pair near the seam, with the height shifted by its mean. This proves lines 99–102 with a universal leading constant and arbitrary additive $\eta$. No uniform $H^r$ cost is needed.

For any restart face $\sigma$ use `geometry.tex` lines 34–65 with $\tau-\sigma$. The normalized trace is
\[
 \left(n_p^{-1}(f_\tau-\beta_p\cdot\partial_z f),D_p^{-T}\partial_z f\right)(\sigma,D_p^{-1}x).
\]
Apply `smooth.tex` lines 10–37 and `comparison.tex` lines 15–32 and 506–522 with family bound $q_1/2$. The inverse chart, determinant and frequency distortion are uniformly bounded. The allowable physical perturbation radius $c_*\sqrt\Delta$ works on both sides through physical distance one because $0<n_p\le1$. First choose $c_*$ for that family, then choose $c$ so that each original solution has physical $H^r$ perturbation norm at most $c_*\sqrt\Delta/2$ at every $\sigma\in I$. This uses the original smooth estimate, bounded block overlap and the bounded range of $r$. Embedding at $5/3$ controls the uniform perturbation size.

If $b_*=|p^1-p^0|\ge\sqrt{2q_1}$, further reduction of $c$ makes the full difference lie between $b_*/2$ and $3b_*/2$ in length. The ratio of final to initial $L^2$ norms is bounded by $3(1-d_*/R)^{3/2}$. This branch matters. The planes $(2,\pm2,0,0)$ have $Q=1$ but midpoint $Q=-3$. Otherwise the exact quadratic identity in lines 151–153 gives $Q(p_\theta)\ge q_1-b_*^2/4\ge q_1/2$ and $|p_\theta|\le A_1$. Convexity applies to the perturbation traces in the common physical variables before normalizing. The two restarted endpoints agree with the original graphs by cone agreement on arbitrarily large finite balls.

For $d_*\le1$ fix $\eta$, then the smooth extension, then an integer $M$ large enough for lines 164–165. At each $\theta=l/M$ the increment on plane $p_\theta$ fits the unused trace radius. The modified data on $B_R$ have exactly the next full slope since the increment is $(\partial_\tau W,\partial_z W)/M$ there. Zero comparison identifies the slopes throughout the cone. The same-plane $L^2$ estimate costs $C\|(\partial_z V_*,w_*)\|_2/M$ for the increment with uniform $C$. Summing cancels $M$ before $\eta\downarrow0$. Thus neither a small ball nor an arbitrarily large higher norm of the extension changes the constant. For $1<d_*\le2$ the two lengths are $d_*/2\le1$ with intermediate radius $R-d_*/2>d_*/2$. Apply the result twice to the original pair, at cost at most $C^2$. Integration along vertical segments on the final ball gives the asserted height increment with factor $d_*$. Equality of slopes alone leaves one height constant.

## Strong completion

**Density, derivative bounds and continuity are supported** (`completion.tex` lines 180–288). For every fixed admissible plane and $5/3<a<\infty$ take $r=\min(a,7/4)$ and compatible real $v$ with $\|v\|_{H^r}\le c\sqrt\Delta$. A bounded continuous spatial gradient gives a $C^1$ primitive of at most linear growth after fixing a constant, by mollification and segment integration. A common compactly supported even real multiplier equal to one near zero and valued in $[0,1]$ preserves compatibility and the closed threshold. It converges strongly on $H^a$ and on the prescribed $L^2$ ball of the initial height by commutation with $P_0$. The profile of `theorem.tex` lines 30–36 need not have modulus at most one.

For $b=r,a$, the two bounds in `comparison.tex` lines 432–451 and 484–492 control the slope path and its tail with the supremum taken separately in every block. On a Cauchy family the input tails are uniformly small by approximation by finitely many members. Inputs below $J_0/2$ in the low-input part of the squared output tail cost $O(2^{-(k-b)J_0})$ times the bounded squared input norm for integer $k>b$. For $b=r$ take $k=2$. The gap is at least $1/4$.

For the time row use `geometry.tex` lines 108–115 and `smooth.tex` lines 272–288. The convolution bound on $\mathsf S_l$ and the uniform low-order estimate put all truncated slopes and their joining segments inside the smooth coefficient ball independently of $a$. For $s_l=\mathsf S_l q$, $\mathcal F(q)=A^i(q)\partial_i q$, the difference $\mathcal F(s_l)-\mathcal F(s_{l-1})$ has one $P_lq$ factor in $L^2$ and one derivative in total before additional differentiations. The differential of $A^i$ is averaged on the segment in the term containing $\partial_i s_{l-1}$. At spatial order $d=0,k$ the bound is $C_k\mu_l^{1+d}\sup_I\|P_l q\|_2$. At $l=0$ the second term vanishes. The series telescopes on smooth solutions. For $d_l^b=\mu_l^b\sup_I\|P_lq\|_2$, the coefficients of $d_l^b$ after output projection and weighting are bounded by
\[
 \begin{cases}
 \mu_j^{b-1-k}\mu_l^{1+k-b}=2^{-(k+1-b)(j-l)},& l<j,\\
 \mu_j^{b-1}\mu_l^{1-b}=2^{-(b-1)(l-j)},& l\ge j .
 \end{cases}
\]
Only the first case uses annular inversion. This proves lines 265–273 even at $j=0$. The kernels are summable. For $j\ge J_0$, the part $l<J_0/2$ uses the first kernel restricted to gaps at least $J_0/2$, whose $\ell^1$ norm tends to zero. The other inputs use the existing uniform slope tails. Spatial rows follow by support.

The first comparison at `comparison.tex` lines 21–31 controls finite slope blocks by $\|[v]\|_2$. Adding the tails gives Cauchy convergence in $X_a$, hence in $C(I,H^a)$ and uniformly in space and time. Now the solved equation gives
\[
 \sup_I\|\partial_t[q]\|_2\le C\sup_I\left(\|\partial_x[q]\|_2+
 \|[q]\|_\infty\|\partial_x q^0\|_2\right)\longrightarrow0 .
\]
Thus finite time derivative blocks converge too. Adding their tails gives $X_{a-1}$ and $C(I,H^{a-1})$ convergence for the full derivative. Limits of each finite block sum agree with the projected limits by $C(I,L^2)$ convergence. Integrating the time derivative identifies the $C^1$ path, including one-sided derivatives at the ends.

**Short-interval convergence is supported** (`completion.tex` lines 290–312). Use `counting.tex` lines 11–49, 212–233, 313–331 and 373–389 and `smooth.tex` lines 19–33. Each whole half satisfies the temporary bounds after reducing $c$, since $\Delta^{-3}e^6\le c^6$. For every closed $K$ in that half with $h=|K|>0$, the envelope is based at zero. In the restricted sum the factor is $h^{2\Delta}h^{1/3}=h^\rho$ with the full mass $X\le1$. Thus for outputs $j\ge J_0$ divide by $h^\rho$, use $\ell^6\le\ell^2$ on this tail, and sum
\[
 \sum_{j\ge J_0}2^{-|j-l|/4}\le C\,2^{-\max(J_0-l,0)/4}.
\]
This gives exactly lines 296–300 with $1+\Delta^{-1}$, uniformly in $K$. For crossing intervals the two nonempty contributions add with each length at most $h$, both here and in the bound with powers $\rho,1+6\Delta$. Uniform trace tails suffice at fixed $\Delta>0$. For differences the high tails add by the triangle inequality and the low part is bounded after squaring by
\[
 C h^{1-\rho}\sum_{j<J_0}\mu_j^4\|[v]\|_2^2
 \le C h^{1-\rho}\mu_{J_0}^4\|[v]\|_2^2 .
\]
This includes the ball by Bernstein. Choose $J_0$ first, then the data accuracy independently of $0<h\le2$. Finite mixed norms converge by the same block estimate and the tail estimate passes by finite summation. This identifies the limit in $\mathcal M_\rho$.

**Tests of the order of quantifiers.** At the zero plane take $a=r$, $\lambda=2^j$, zero height and velocity $\delta\lambda^{3/2-r}g(\lambda x)$ for a real Schwartz function $g$ whose block at profile $\chi(\xi)-\chi(2\xi)$ is nonzero. These traces are bounded by $C\delta$ in $H^r$ and admissible for small fixed $\delta$. The initial $j$th velocity block has supremum $c_g\delta\lambda^{3/2-r}$. The smooth derivative bound and Bernstein give $\|\partial_tP_j q\|_\infty\le C\delta\lambda^{5/2-r}$. Hence on $K=[0,c'/\lambda]$ for small fixed $c'>0$,
\[
 h^{-\rho}\lambda\|P_jq\|_{L^2_KL^\infty}^2\gtrsim
 \delta^2\lambda^{\rho+3-2r}=\delta^2.
\]
These exact solutions rule out a uniform vanishing tail for merely bounded inputs even with traces tending to zero in $L^2$. They fail the $H^r$ Cauchy hypothesis. Separately, disjoint time bumps of maximum one multiplying $m$ separated annular functions of unit $H^r$ size have bounded $L^\infty_tH^r$ but $X_r$ of order $\sqrt m$. This is a test of a norm implication only. The submitted proof retains the block suprema in all tails.

**Equation and height are supported** (`completion.tex` lines 314–334). Uniform slope convergence preserves $Q(P(q))\ge3Q_p/4$. The curl vanishes in distributions. With `comparison.tex` lines 288–291 the transformed flux is $\mathcal P(q)=C_p Q(P(q))^{-1/2}m^{-1}P(q)$. Subtracting $\mathcal P(0)$ gives a Lipschitz map of the small slope ball into the pointwise differences, hence convergence in $C(I,L^2)$. The discarded vector is constant. The chain rule for the fixed linear chart gives the physical divergence equation, with constant Jacobian $\det C_p=\sqrt{Q_p}$. For $F(t)=F_0+\int_0^t q_{\rm t}$ the mixed curl and trace give $\partial_xF=q^{\rm sp}$. If $P_0F_0\in L^2$, the ball costs at most $\|P_0F_0\|_2+\sup_I\|P_0 q_{\rm t}\|_2$. On each $j\ge1$, $\mu_j\|P_jF\|_2\le2\|P_j q^{\rm sp}\|_2$. The same estimates apply to differences. Together with $F_t=q_{\rm t}$ they give the claimed height paths and continuity in the enriched topology. Interleaving and diagonal approximation give a unique continuous extension on the closed trace set.

## Limit comparisons and scope

**Both comparisons persist with their original hypotheses** (`completion.tex` lines 336–363). At a common plane and common $r$ retain the small trace bounds in `comparison.tex` lines 15–32. The first estimate passes in $C(I,L^2)$. For the second use a common smoothing on the input difference in $\dot H^{-1}$. At $|\xi|\ge\delta$ the negative weight is bounded by $\delta^{-1}$, so the output estimate passes for every time with one constant. Monotone convergence as $\delta\downarrow0$ at each time and then a supremum give the required bound. This avoids assuming continuity of the negative norm under $L^2$ convergence near zero. For instance $L^2$ mass in norm of order $\delta$ on $\delta\le|\xi|\le2\delta$ can have negative norm of order one.

The physical transfer in `comparison.tex` lines 506–525 uses $d_X f=C_p^T q(C_p X)$ and one more constant chart factor on each derivative. Translation preserves each slice norm. Frequency distortion is bounded in both directions, with boundedly many neighboring blocks also at the ball. The convolution bounds apply before taking the supremum or the mixed norm. For corresponding intervals, the squared observation after time conversion carries $n_p^{\rho-1}$, uniformly bounded. For two planes smooth the perturbations separately in physical variables while keeping the planes fixed. After the common reduction of $c$ both constructions apply. Convergence of each perturbation in physical $C L^2$ gives convergence of the full difference on each fixed ball after restoring the affine slopes. Velocity integration gives convergence of height increments even without global height integrability. Both physical inequalities therefore pass for every admissible pair of times and every finite ball with $d_*<R$.

**The ending of §1 is supported as a scope statement** (`introduction.tex` lines 198–218, `completion.tex` lines 365–369). The smooth increment argument at `comparison.tex` lines 240–322 indeed retains a quadratic source. Agreement on physical cones identifies the constructed limits. The traces of `traces.tex` lines 7–19 alone do not compare an arbitrary competing solution with these limits. For example, inserting a competitor $P$ into lines 32–33 of `completion.tex` would require
\[
 \|P(\tau)-P_{\rm constructed}(\tau)\|_{L^2(B_{R-d_*})}
 \lesssim \|P(\tau_0)-P_{\rm constructed}(\tau_0)\|_{L^2(B_R)}
\]
or another estimate sufficient for zero data. Such an insertion is outside the hypotheses. The text explicitly leaves the competitor argument, general-data assembly and flow assertions of `theorem.tex` lines 49–92 open. No repair to the submitted §15 deductions is required.

## Submitted inputs

SHA-256 on raw file bytes. The style path is relative to the subproject.

| File | SHA-256 |
| --- | --- |
| main.tex | D99275B59617B64B31047638EEFEF3A735B197E22EB0C65C24FB680E24F80F93 |
| references.tex | 8A60E3F5EC123C01BEB0AC3C776070A633A9C88B291AD20FD6949343D80584E0 |
| sections/comparison.tex | 19407752ACB024358FF52361C7BC60EDA18277A39FBFA432448E99E763D5A90D |
| sections/completion.tex | 61C5D58601873A634003940E82D807CFD863CE0D5A2A02EB99B240BC70F832B6 |
| sections/counting.tex | 740662B9B540B3206A293E6FD5D117EB0E451A1D50A03871DC0193E640C5AAA6 |
| sections/dispersion.tex | 6EC186B244487A32A000A658F0E44891E7530229E7BBF1B348C6C87B1E97F23E |
| sections/energy.tex | 64824FCC7B0689E2A6D83305E36BB3A06B30EA88AB387385FD60EC0198E9A15A |
| sections/geometry.tex | 13622645D6242A7455BA0A327CA405A9AAA0D4B455EBDF43A0B345541A9A6596 |
| sections/introduction.tex | 58E3C1B867962C601B6126844E6F820DE8549B2E3FC13BF3A9DBF62A54F11EFD |
| sections/operators.tex | 399F9EAFDD490D76B80B4388A11D02298D6B6E64D0443C362E1180435E916DBE |
| sections/propagation.tex | 45392886B5482E7221304B1301B251859432B79A8C92C3499C1AA18DEADAC8F6 |
| sections/rays.tex | BCADC91BEE7B64FC6390B3408F0D78A43C932826E74746F2EF0C29D20C090B77 |
| sections/reconstruction.tex | 49DC7541BDA3ABCC341A08F514CEA27F4C600031BEBF4C3BF44216A98D775C29 |
| sections/smooth.tex | 98B7E6FD008C403C1DF9058A04BF7F12148C609ED67A663691FD1EF3440E8F36 |
| sections/sources.tex | F56409F9D2C002F9A96A6D311FF1BB7F76259C1EA343E0382B8FD8D294E517E8 |
| sections/theorem.tex | 7BA10FD038443A8B655A84C0C338331F445CF6FDA581F947D3665A1CFB7576FF |
| sections/traces.tex | 651A0D6CA84714419324AA1BEB1823F8B0DA3C630DC177E7600C29D88F2F89B6 |
| sections/transfer.tex | 5B2DAD19D7183FDFA86AA3ABC11EE41F90B836356F8906D777E6A8EF95E64CCD |
| sections/waves.tex | 5A7BA2934920B33768384B244D898C97BA36753DA349BCD5705078C645662C81 |
| ../tex/krs.sty | 96D39B73944DF059CA36D66E46D170D6D7564A3B3A6DCBE2F4E1A8B660B305F0 |
