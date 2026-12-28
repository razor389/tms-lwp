# L55-03 · Independent mathematical review of the submitted article

27 December 2026

**Verdict.** The smoothing lemma, the interior identity, the trace recovery estimate, both parts of the short smooth proposition and the physical restart in §16 are supported under the stated earlier inputs. The close of §1 accurately describes what is proved. I found no unsupported inference in this scope. The first missing step towards the full theorem is identified below.

The review concerns the frozen files under `review/2026-12-27-publication-14-submitted/`. File names below refer to its `sections/` directory unless stated otherwise. I use the submitted earlier statements and elementary analysis, with the shared style for notation. I checked the parts of §14's proof needed at equality. This is a local mathematical review. It does not independently establish the upstream parametrix, verify historical citations or certify the Cauchy theorem.

## Interior error and admissibility of the traces

**System and representatives** (`short.tex:15–35,114–124`, `traces.tex:7–56`, `geometry.tex:21–32,103–115`, `smooth.tex:272–292`). Put $P=(v,w)$ in physical coordinates. The top row of $\mathsf A^i$ is
\[
 \left(\frac{2v w_i}{1+|w|^2},
 \frac{Q(P)\delta_{ij}-w_iw_j}{1+|w|^2}\right).
\]
The bottom rows give $\partial_i v$ with constant coefficients. This verifies the sign, $|d\mathsf A^i|\lesssim|P|$ on bounded sets and uniform bounds for higher derivatives. The denominator in solving the time equation is $-H_{\rm ph}^{00}=(1+|w|^2)/Q(P)$. For example, $p=(2,2,0,0)$ gives $Q_p=1$ and $H^{11}_{\rm ph}=-3$. Positivity of that spatial block is only needed in the normalized chart.

For a local distributional competitor one first differentiates $(-v/\sqrt Q,w)$ in time by spatial divergence and mixed curls. The right side is locally bounded in $L^2_z$. The explicit inverse in `traces.tex:34–41` is Lipschitz on bounded ranges. Continuous local $L^2$ traces inherit the slice bound weakly in $H^{5/3}$ by subsequences, including at faces. Interpolation gives strong continuity below that order, in particular above $3/2$. Hence the coefficients are continuous in the local supremum norm and the first spatial derivatives in $L^2$. The inverse difference quotient then gives $C^1_\tau L^2_{\rm loc}$ and the solved system, with one-sided derivatives at included faces. For each fixed $j$, convolution gives every spatial derivative of this time path on the interior. If $p+V$ agrees there on the original ball at the selected time, its spatial derivatives also agree there. Kernel support gives the asserted identity on the ball reduced by $\eta$. This uses neither time regularity of the extension nor a bound on the competitor's $\mathcal I$.

**Two norms** (`short.tex:37–112`, `theorem.tex:28–47`, `comparison.tex:69–79,326–334`). Fix $|p|\le A_1$, $Q_p\ge q_1>0$, any integer $j\ge2$, $\eta=2^{-j}$ and the stated probability kernel. For arbitrary $V$ of sufficiently small $H^{5/3}$ norm $e$, Sobolev embedding keeps all point values, averages and joining segments uniformly inside the coefficient neighborhood. No spatial curl condition is needed for this lemma. With $Z=p+SV$, $\delta_y=V(\cdot-y)-SV$, expansion gives a covariance $d\mathsf A^i(Z)\langle\delta_y\,\partial_i\delta_y\rangle$ with the appropriate row contractions, plus a remainder bounded by $C\langle|\delta_y|^2|\partial_z V(\cdot-y)|\rangle$. In particular the first order term against $\partial_iSV$ vanishes for every profile allowed here.

For $m_k=\min(1,\eta\mu_k)$, translation by the difference of two kernel points costs $O(m_k)$ on block $k$. The $L^p$ cost of $P_k\delta_y$ is at most
\[
 Ce\,m_k\mu_k^{-5/3+3(1/2-1/p)}.
\]
For $p=\infty,4,6$ the decay exponents are $1/6,11/12,2/3$. For one derivative in $L^2$ the exponent is $2/3$. Summing on either side of $j$ gives the corresponding powers of $\eta$, even in the ball. Also $\|\partial_z V\|_3\lesssim e\sum_k2^{-k/6}$. Thus the covariance in $L^2$ costs $C(|p|+e)e^2\eta^{1/6+2/3}$ and the remainder, by $(\infty,6,3)$, costs $Ce^3\eta^{5/6}$.

For $\dot H^{-1}$ use $L^{6/5}$ on the remainder with $(4,4,3)$, giving $Ce^3\eta^{11/6}$. For $b=d\mathsf A^i(Z)$ the test estimate
\[
 \|\partial_z(b\psi)\|_2\le
 \|b\|_\infty\|\partial_z\psi\|_2+\|\partial_z b\|_3\|\psi\|_6
 \lesssim (|p|+e)\|\partial_z\psi\|_2
\]
uses the spatial derivative bound $Ce$ in $L^3$. Remove $b$ by duality before handling the derivative. Order the two inputs $k\le l$. Moving an upper derivative to the lower input introduces a total derivative bounded in $\dot H^{-1}$ by the product in $L^2$. All such terms sum at cost $(\sum_k\|P_k\delta_y\|_4)^2\lesssim e^2\eta^{11/6}$. A lower derivative costs $Ce^2m_km_l\,2^{-2k/3-7l/6}$ by $(2,3)$. Dividing the numerical factor by $\eta^{11/6}$ gives exactly
\[
 \begin{cases}
 2^{-(j-l)/6-(l-k)/3}, &k\le l\le j,\\
 2^{-(j-k)/3-7(l-j)/6}, &k\le j<l,\\
 2^{-2(k-j)/3-7(l-j)/6}, &j<k\le l .
 \end{cases}
\]
The last is stronger than the upper bound printed at lines 103–106. All sums are geometric with constants independent of $j$. Finite block sums converge in the preceding norms and products converge distributionally. This includes diagonal inputs with arbitrarily low output and both orders of differentiation. Neither symmetry nor a flat frequency region for the smoothing kernel entered.

**Sharp test.** For a plane $p=(a,0)$ with $0<a<1$ in an admissible family and a nonzero real $\psi\in C^\infty_c(\mathbb R^3)$ set
\[
 V(z)=\alpha\eta^{1/6}(\psi,\nabla\psi)(z/\eta)
\]
with small fixed $\alpha>0$. The spatial row is the gradient of $\alpha\eta^{7/6}\psi(z/\eta)$, the norm $e\simeq_\psi\alpha$ is uniform, and $Q$ stays positive. Writing $K\psi=\kappa*\psi$ at unit scale and $B(\psi)=|\nabla\psi|^2-\psi\Delta\psi$, the top row above gives
\[
 f_j^0(z)=\alpha^2\eta^{-2/3}
 \big[2a(K B(\psi)-B(K\psi))+O(\alpha\eta^{1/6})\big](z/\eta).
\]
The error in brackets is uniformly bounded as indicated on a fixed compact support. The integral of $K B(\psi)-B(K\psi)$ is $2(\|\nabla\psi\|_2^2-\|\nabla K\psi\|_2^2)>0$ by strict averaging of translates. The leading output therefore reaches zero frequency. Its homogeneous negative norm is finite in dimension three, as is that of the scaled remainder by $L^{6/5}$. Dilation costs $\eta^{3/2}$ and $\eta^{5/2}$ respectively in $L^2$ and $\dot H^{-1}$, giving both stated powers as lower bounds for small $\eta$. This tests the trace lemma itself. On a local null wave $\phi=f(z^1-\tau)$ both the original and spatially smoothed slopes remain parallel to the same null covector and the interior error vanishes. Affine slopes give zero as well.

## Recovery, propagation and continuation

**Window** (`short.tex:126–188`). For $\mathcal H=\dot H^{-1}$ use $|\xi|\lesssim\mu_l$ on the support even when $l=0$. The multiplier estimate is $d_l^*(v)\lesssim2^{8l/3}\|v\|_{\mathcal H}$. The recovered weighted supremum through $\sigma_1j$ thus has the stated $o(1)$ bound for any fixed gaps as in lines 133–136. At $\theta=16/9$ no admissible $\sigma_0$ remains. Above $\sigma_1j$, $l-\sigma_0j\ge(1-\sigma_0/\sigma_1)l$ controls the middle weight. Rapid multiplier decay gives the stated $2^{-j/32}H^{5/3+1/32}$ estimate and hence the last weight. A single band near $\sigma_0j$ can have fixed small $H^{5/3}$ norm while the weighted trace grows like $\sqrt j$. Thus smoothing alone gives no uniform middle bound for general competitors.

**Propagation on a smooth interval** (`short.tex:189–212`, `sources.tex:294–302,366–383`, `propagation.tex:12–44,621–630`, `counting.tex:53–91,212–233`). Work from zero on either closed half-segment $K$ of length $0<h\le h_j$. Assume temporarily $E\le\varepsilon$, $X=\mathcal I(q,K)\le1$. At $\gamma=2/3$ the auxiliary envelope with slopes $\nu_\pm=1/8$ has gaps $5/24,13/24$, so the earlier bounds apply uniformly. From the diagonal contribution to $\mathfrak D_l(K)$,
\[
 c_l=2^{2l/3}\mathfrak D_l(K)\ge 2^{2l/3} b_l(K)
 \ge\sup_K d_l^*(q(t)).
\]
The centered envelope bounds $c_l^2$ by the convolution of $d_n^*(v)^2$ with $2^{-|n-l|/4}$. This supplies the $\ell^2$ bound with separate maximizing times. A collection of disjoint time bursts in distinct bands would invalidate interchanging the supremum and sum on arbitrary paths. No such interchange is needed. For each of the three weights separately the quotient at $l,n$ is bounded by $\sqrt{1+|l-n|}\,2^{|l-n|/32}$, hence also for their maximum. The weighted convolution kernel becomes $(1+|l-n|)2^{-3|l-n|/16}$. Applying this after propagation avoids using unbounded weights in the earlier lemma.

**Fixed count and returns** (`short.tex:213–253`, `rays.tex:69–74`, `transfer.tex:26–52`, `counting.tex:70–134,170–210,277–294`). At output $\lambda=2^l$, $l\ge1$, the transferred field includes $\lambda q$, with both signs in the wave construction (`operators.tex:28–36`, `waves.tex:14–27`). Squaring and dividing by $\lambda$ yields the mass bound with $\lambda^{1-2\gamma}=\lambda^{-1/3}$ and $N\log(1+\lambda h/N)$. The fixed $k_l=\lfloor2l/3\rfloor$ gives $N\lesssim1+\lambda^{1/3}(h+\mathcal J_{k_l})$ and the logarithm is $O(1+l)$. The ball costs $O(hb_0^2)$. Weighted Cauchy–Schwarz on the positive convolution for $2^{-k/2}\Lambda_k$ gives $\mathcal J_k\lesssim\sum_n2^{-|n-k|/2}X_n$ with the entire tail.

Write $R=R_j(v)$, $Y=\max_{n\le\sigma_0 j}(1+n)X_n$ and $\beta=\sigma_0-2\sigma_2/3>0$. For $l\le\sigma_2 j$ we have $1+l\lesssim(1+n)(1+|n-k_l|)$, including the floor at $l=0,1$. Therefore
\[
 (1+l)\mathcal J_{k_l}\lesssim
 Y\sum_n (1+|n-k_l|)2^{-|n-k_l|/2}
 +(1+\sigma_2j)2^{-\beta j/2}X\lesssim Y+1 .
\]
Together with $(1+l)h\lesssim1$ and $(1+l)2^{-l/3}\lesssim1$ this gives $X_l\lesssim c_l^2(1+Y)$. Restricted to $l\le\sigma_0j$, $(1+l)c_l^2\lesssim R^2$, hence $Y\le C R^2(1+Y)$. Absorb at $C R^2\le1/2$. The sum up to $\sigma_2j$ now costs $O(\|c\|_2^2)$. For larger $l$ use $\mathcal J_{k_l}\lesssim X\le1$ to obtain
\[
 \sum_{l>\sigma_2j}X_l
 \lesssim R^2\sum_{l>\sigma_2j}(1+l)2^{-(l-j)/16}
 \lesssim R^2(1+j)2^{-(\sigma_2-1)j/16}.
\]
This controls all returns beyond the smoothing scale. Both strict gaps matter in these numerical bounds. There is no appeal to the positive-$\Delta$ improvement or to the extra weighted $\ell^6$ assumption.

**Existence and uniqueness** (`short.tex:169–178,253–264`, `geometry.tex:60–65,156–168`, `smooth.tex:10–16,48–58,272–306,452–467,495–506`). Start with smooth compatible data, including an arbitrary height constant. Choose the temporary threshold small enough for the earlier propagation, counting, variation and integer bounds. Decrease the trace radius last so the improved $E,X$ are at most $\varepsilon/2,1/2$ and the spatial supremum is at most one quarter the local construction radius. This ensures the $3Q_p/4$ margin and permits the initial local construction. On compact smooth intervals the mass density series converges uniformly by Bernstein from $H^3$, so both temporary quantities are continuous in the moving face. First contact is impossible. Integer estimates at orders zero and three bound $\|q(t)\|_{H^3}\le C\|v\|_{H^3}$ on each existing segment. Restarting at any such face gives at least $c_*/(1+C\|v\|_{H^3})$ of time for this fixed datum. A finite maximal end at or before $h_j$ in either direction is impossible by overlap uniqueness. Smooth uniqueness on common intervals follows from the same local statement. Add the masses of the two halves. Only the individual restart time used the high norm.

## Both comparisons at equality

**Inputs to the variation bound** (`comparison.tex:15–35,40–67,81–137,141–232`, `counting.tex:53–68,189–233`, `energy.tex:27–34,48–98`, `geometry.tex:140–152`). The strict proposition of §14 cannot be invoked at equality. Its variation lemma does include equality. For an exact background on either half, $H_{2/3}(K)\lesssim E$ and $\kappa=h^{1/3}H_{2/3}(K)^2\lesssim E^2$. The two graph factors and the normal field use reciprocals $(8,8,12)/28$ with a shift $+1/28$ on the lowest index and $-1/28$ on the highest. Each exponent occurs in the available list and the normal row has reciprocal at least $11/28>1/3$ for its ball. The unshifted frequency powers $7a_i/3-(2/3,2/3,1)_i$ all vanish. Shifting yields $2^{-(\max-\min)/12}$, bounded by $2^{-(|i-j|+|l-j|)/24}$ for graph indices $i,l$ and normal index $j$. Summation costs $\|c(K)\|_2^2$ by convolution, retaining $h^{1/3}$. This checks the possibly critical use of §12 in §14.

The signed Jacobi potential is dominated by the positive coordinate square of $\Theta$. For $Z=a_q(v'-c_*)$ with the initial spatial primitive chosen in $L^6$, $d(a_q^{\pm1})$ costs $O((|p|+E)E)$ in $L^3$ by $\sum_l2^{-l/6}$ and the solved time equation. Thus the energy conversion holds in both directions. The preliminary finiteness argument in §14 allows constants of the smooth graph. The final estimate absorbs $C\kappa$ after bounding the potential term, with $e^{C\mathcal I}$ bounded. The source is $\mathcal L_q v'=\partial_\alpha(a_qH^{\alpha\beta}\partial_\beta v')$ in coordinates. The wave energy uses $2S(T,e_0)d\mu_g$ and graph volume $\varrho\,dt\,dx$ with the shift retained. No extra density enters the vertical source.

**First increment** (`short.tex:266–291`, `comparison.tex:240–322`, `smooth.tex:48–58,274–288,420–434`). Interpolate heights and velocities linearly at a common plane. Convexity gives the same small $R_j$ along the path. Orders zero and five give a uniform $H^5$ bound for this fixed pair by the mass bound. For parameter step $\delta$ let $z=dv'$ be the exact slope increment over background $q$. In $\partial_t z=A^i(q)\partial_i z+B_1z$, the coefficients through two spatial derivatives are bounded by this pair's norms, as is $\partial_t\mathsf M(q)$. The symmetric energy through order two gives
\[
 \sup_{I_j}(\|z\|_{H^2}+\|\partial_t z\|_2)\le C_{\rm pair,j}\delta .
\]
The flux derivative is $A_q=a_qH$ and its Taylor remainder after differentiation costs $C(|z||\partial z|+|z|^2|\partial q|)$, including the time row. Using one undifferentiated $z$ in $L^\infty$ or $L^3$, all differentiated factors in $L^2$ and any other $z$ in $L^\infty$ gives $C_{\rm pair,j}\delta^2$ in both $L^1_tL^2_x$ and $L^1_tL^{6/5}_x$. The variation bound yields $C\delta\|v^1-v^0\|_2+C_{\rm pair,j}\delta^2$. On $N$ equal steps the second term totals $C_{\rm pair,j}/N$. Taking $N\to\infty$ at fixed $j$ and fixed pair leaves a uniform $L^2$ comparison at radius $c_2$.

**Terminal increment and order of limits** (`short.tex:293–324`, `comparison.tex:326–422`). Reduce the original radius so every background at every $s\in I_j$ has $R_j(q(s))\le c_2/2$. The initial slope difference alone must have finite $\dot H^{-1}$ norm. For each step the primitive $v'(0)$ can be taken in $L^2$ modulo constants by inverting its spatial gradient, and $v'\in C H^1$ by time integration. With $\pi_q(v')=-A_q^{0\beta}\partial_\beta v'$,
\[
 \|z(t)\|_{\dot H^{-1}}\simeq\|v'(t)\|_2+\|\pi_q(v')(t)\|_{\dot H^{-1}} .
\]
Indeed $A_q$ and $1/A_q^{00}$ have uniform multiplier bounds by the same $L^\infty$ and spatial $L^3$ derivative test, and $\|\partial_x v'\|_{\dot H^{-1}}=\|v'\|_2$.

For fixed $s\ne0$ and compact smooth real $f,g_*$, set $f_1=-(g_*+A_q^{0i}(s)\partial_i f)/A_q^{00}(s)$. The test trace has finite $R_j$ and $L^2$ size $O(N_*)$ for $N_*=\|\partial_x f\|_2+\|g_*\|_2$. Fix $\epsilon_0>0$ for these tests and background so the terminal segment stays inside $c_2$. Both restarted solutions reach zero since $|s|\le h_j$, and uniqueness identifies the background. Their height quotient $w$ for $0<\epsilon\le\epsilon_0$ has $\sup\|dw\|_2\lesssim N_*$ by the first comparison. Its $L^1L^{6/5}$ source costs $O((\epsilon/\epsilon_0)^2/\epsilon)$ by the first increment on this fixed terminal segment. Only that vanishing error may depend on the individual tests through higher norms.

The time row of $wA_qdv'-v'A_qdw$ is $v'\pi_q(w)-w\pi_q(v')$. The spatial current is integrable by $H^1$ and energy. Integration from zero to $s$, also for $s<0$, pairs $v'(s)g_*-f\pi_q(v')(s)$ against $dx$. The initial pairing costs $CN_*\|z(0)\|_{\dot H^{-1}}$. The $w\mathcal L_qv'$ term costs $C_{\rm pair,j}\delta^2 N_*$ and the $v'\mathcal L_qw$ term tends to zero by $L^6,L^{6/5}$ at fixed step, tests and $s$. The terminal expression is independent of $\epsilon$. First send $\epsilon$ to zero, then take the two test suprema separately. The resulting constant is uniform in $s$ and the path position, with $s=0$ immediate. Finally sum slope increments and send $N\to\infty$. This keeps different momenta separate and gives the claimed homogeneous comparison down to zero radius.

## Physical restart and scope of §1

**Coordinate transfer** (`short.tex:327–345`, `geometry.tex:34–65`, `comparison.tex:506–522`). At a translated face $t=0$, the trace is $C_p^{-T}V(D_p^{-1}x)$, with time row $n_p^{-1}(V_0-\beta_p\cdot V')$ and compatible spatial gradient. On slices $dx=(\det D_p)dz$ and $\xi_z=D_p^T\xi_x$. Uniform bounds for both matrices and inverses give equivalence for $L^2,\dot H^{-1}$ even near zero. Each dyadic output intersects only boundedly many neighboring inputs in the other chart including the ball. The weight quotient above controls the resulting shift in $R_j$. Shear adds a translation at fixed time, $dt=n_p\,d\tau$ and $0<c\le n_p\le1$. Thus physical durations up to $h_j$ work. Reducing the radius for the coordinate constants gives $C_{\rm ph}R_j(V)\le c_{\rm ph}/2$ under the printed hypothesis. The comparison is for smooth compatible traces at one plane.

**Closing scope** (`main.tex:17,21–33,36–53`, `introduction.tex:193–218`, `theorem.tex:49–99`, `counting.tex:333–357`, `completion.tex:19–39,190–219,336–369`, `short.tex:3–11,114–124,343–345`). The close distinguishes the smoothing error and two short smooth comparisons from uniqueness for general competitors, physical assembly and the claimed flow. This matches the submitted results. The unrestricted equality case is open. In particular the instantaneous defect is still to be converted into a localized comparison with an actual evolution.

One falsifiable next test is to construct compatible extensions at successive faces with controlled $R_j$ and a localized discrepancy $D_j$ measured in $\dot H^{-1}$ on the shrinking balls, obtaining for a step of length $d\le h_j$
\[
 D_j(\tau+d)\le C D_j(\tau)+C d\,2^{-11j/6}
\]
while maintaining the recovery threshold $D_j\le2^{-\theta j}$ on a fixed small time interval. Such a statement would need a precise definition of the local norm, agreement on the reduced domains, control of the restarted traces and an iteration absorbing the growth in the number of steps. It is a proposed test outside this submission. No claim status is changed.

## Raw input digests

| File | SHA256 |
|---|---|
| main.tex | D0D01FE3888B3F2367DEAFE3DBEA1890AD4A488AFBB1634961194711C11FE8B2 |
| references.tex | 8A60E3F5EC123C01BEB0AC3C776070A633A9C88B291AD20FD6949343D80584E0 |
| sections/comparison.tex | 19407752ACB024358FF52361C7BC60EDA18277A39FBFA432448E99E763D5A90D |
| sections/completion.tex | 61C5D58601873A634003940E82D807CFD863CE0D5A2A02EB99B240BC70F832B6 |
| sections/counting.tex | 740662B9B540B3206A293E6FD5D117EB0E451A1D50A03871DC0193E640C5AAA6 |
| sections/dispersion.tex | 6EC186B244487A32A000A658F0E44891E7530229E7BBF1B348C6C87B1E97F23E |
| sections/energy.tex | 64824FCC7B0689E2A6D83305E36BB3A06B30EA88AB387385FD60EC0198E9A15A |
| sections/geometry.tex | 13622645D6242A7455BA0A327CA405A9AAA0D4B455EBDF43A0B345541A9A6596 |
| sections/introduction.tex | E2DD8F948DA1BF2E9A72F6484F7F849E29FE83AA740257D19DF8123F9B42A614 |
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
