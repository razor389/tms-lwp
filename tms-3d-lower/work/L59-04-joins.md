# L59-04 · One initial face, local observation and the two lower thresholds

27 December 2026 · [Assignment](L59.md) · [Edition 17](../review/2026-12-27-publication-17-final/main.tex) · Coordinator calculation

I checked the implications at §§11–12 and their use at the closed lower index and on the physical lattice. The following derivation uses the precise conclusions of §§2–10. Those lemmas and the rest of the construction are under separate review.

## 1. Quantifiers for the observation

Fix the plane family and cutoff in (1.2). In $t=n_p\tau$, $x=D_p(z+\beta_p\tau)$ use a smooth exact slope $q=dF$ as in (2.10), $r=1+\gamma$, $2/3\le\gamma\le3/4$. Impose (12.3) temporarily on $0<|J|\le1$. Section 4 below removes this condition at positive gap. Norms in the comparison are in $dx$ and $dt$, the geometric average in $\varrho\,dt\,dx=n\,dt\,d\mu_g$.

Fix $j\ge1$, $\lambda=2^j$, $a=\lambda^{-1}$, the output profile $\pi$ and one of the reciprocals $\alpha=1/p_t$ in §12, $1/p_x=1/2-\alpha$. Start on a closed optical piece $I$ of length $d_I$ with $1\le M=2^k\le\lambda$ and
$$
 M(1+Md_I)\le2\lambda,\quad
 E,\ D=(Md_I\mathcal J_k(I))^{1/2},\
 \mathcal V=(\lambda/M)\mathcal J_k(I),\ \mathcal I(q,I)\le\eta .
$$
The scalar inputs are (9.9)–(9.10) on the whole piece from **any** launch time and (10.7) on **any** measurable subset. Both use the same $t_*$ in (7.5) even when data are prescribed on a half of a smaller interval. Since $\eta\le1$, (10.1) holds with $C_1=1$. Near stationarity in (10.5) the extra cap area costs at most a constant times $\mathcal V/(\lambda S_0)$ by $S_0\le3|t-s|$. Thus the angular proof uses the forcing budget beyond its role in the integrated wave residual. Both Cauchy signs are lifted by the direct sum.

### Spatial recovery and the conservative row

For a closed subinterval $P\subseteq I$ with $|P|\ge a$ the two halves have room for (6.12). For grid cells $C$ of size $a$ meeting $P$,
$$
 \sum_C\omega_C^2\lesssim\int_P a\Lambda_j^2\,dt
 \lesssim\mathcal I(q,P).
$$
Use the minimum on each enlarged cell and bounded overlap. At its minimizing slice freeze the slope at $v$ and frame at $A$ as in (11.5). The relative density current has time component $|q-v|^2/(2Q_p)+O(E|q-v|^2)$ by Taylor expansion of $\varrho$ and subtraction of $(q_0-v_0)\partial_{q_0}$ of the remainder. Its divergence vanishes by closedness and the equation. With the weight $\Gamma_x$ the differential inequality has coefficient $O(a^{-1})$ over at most $9a$. Partial summation in (11.6) contributes the last coefficient of size $O(|p|+E)$ and adjacent differences with sum $O(E)$. The identity $\mathsf S_l\mathsf S_j=\mathsf S_l$ for $l<j$ uses only the two radii in (1.2).

At fixed evaluation point $x$ use $M^\alpha$ for the frozen matrices. Define $U=\Pi Z$, $R^\alpha=\Pi((\mathcal M^\alpha-M^\alpha)Z)$. Projection gives
$$
 \partial_t(M^0 U+R^0)+\partial_l(M^l U+R^l)=\Pi\mathcal H .
$$
Hence for $U'=U+(M^0)^{-1}R^0$ the extra source in (11.10) is a spatial divergence. The $R^0$ error occurs at both ends. Since $|\tau|\le a$ the frozen propagator and its scaled spatial derivative have uniformly integrable enlarged kernels. The shifted end is averaged with density $O(a^{-1})$. At the plane the longitudinal eigenvalues of the negative spatial generator are $\pm|\eta|$, the two transverse eigenvalues are zero. On $1/4\le|\eta|\le3$ in (11.11) the spatial factor is at least $|\eta|^2\cos(3/4)$ and all time factors have real part at least $\cos(3/16)$. Smallness of $E$ therefore suffices uniformly for this inverse. Its cutoff acts by a kernel majorant even for $p_x=\infty$.

## 2. Which source can be absorbed

For an arbitrary form $G$ the connection appears in both $m^{cb}e_c(G(e_b))$ and $e_c(G(e_b))-e_b(G(e_c))$. The commutator in (6.14) includes the divergence at the input. For fixed displacement integrate its three coefficients in time first, then integrate the displacement. This gives (11.13) by (6.15) and the full frame bound. On the flat average at the launch time the longitudinal inverse costs $\sup |p_*(a\xi)|/(a|\xi|)$ and the transverse part costs
$$
 C a\int\zeta(v)\|\Omega_{\rm sp}(s+\iota av)\|_2\,dv
 \le C\mathcal F_G(P).
$$
Both constants are independent of the sharp data band. In particular a source of size $h^{-1}$ in $L^2_x$ on a time interval of length $h\ll a$ costs at most $C$ here. Estimating it by its point value times $a$ could give an unbounded $a/h$. The two discarded ends cost $C(b_0^2+b_1^{-2})E_G(P)$. In (9.9) the retained wave has leakage at most $\eta_* b_0^{-2}\|d_s\|_2$ on the full complementary output. Its constant is band dependent, multiplying $E_G(P)$.

Let $S$ be the supremum in §11.3 at the fixed graph and frequency, finite by Bernstein and the small-set behavior of (10.6). For $R=G_*-d\psi$ the time-oriented argument uses (3.2) from $s$ in both directions on each half. The exact source is $\mathfrak L G_*-(\square_{\mathbf g}\psi,0)$. Thus the recursive call is to the **same** supremum with all spatial inputs allowed. Divide the source integral into $N$ equal parts. The squares summed over the $2N$ halves give $2\mathcal F_G(K)^2/N$ on the repeated piece sources and $2N\beta_*^2 E_G(K)^2$ on the energy terms. Small pieces use Bernstein with no recursion. Consequently
$$
 S\le C_{\rm band}\sqrt{2N}
 +C\left(\sqrt{2/N}+\sqrt{2N}\,\beta_*\right) S,\qquad
 \beta_*=C(b_0^2+b_1^{-2}+\delta_p+\mathcal I(q,I))
             +C_{\rm band}(E+D+\mathcal V).                     \tag{1}
$$
Choose $N$ with the first coefficient below $1/8$, the band with its discarded part below $1/8$ after all factors, then $\eta$ with the remainder below $1/8$, including $\eta_*\le b_0^2$. This is possible since $\delta_p=(|p|+E)E$ and $|p|\le A_1$. The source coefficient is band independent. The source partition never enters $N_{j,k}$ in §12.

For the graph projection the input in (11.21) is $Z=w_{\cdot b}-w^0_{\cdot b}$ with $w^0=\mathsf S_{j-4}w(t)$ held constant in time for $j\ge4$, zero otherwise. The product rule leaves $(\partial_\alpha C^\alpha)Z$, bounded by $CB^2|Z|$ since each coefficient is a linear combination of $\varrho e_c^\alpha$. The frozen last source is killed by $\Pi$. In the actual average of $w^0$ the two kernels in the difference both have zero mean. Hence one can subtract the same value at the observation point before projecting. These two cancellations use different facts. A constant slope error estimate on the whole column would lose its low frequencies.

For the product outside the average the discarded coefficient has $L^2$ size at most $C(|p|+E)a\mathfrak D_j(K)$ by $\min(1,x^2)\le x\min(1,x)$ and the two spatial derivatives in §5. The low product has support at most $\lambda/4$. For the rest integrate by parts in the low column, writing $w=\mathsf F(q,e)\partial_x(q-v)$. The two costs of $\Gamma_x^{-1/2}\partial k_0$ in $L^2$ and $\Gamma_x^{-1/2}k_0$ in $L^6$ are respectively $a^{3/2-4+3/2}$ and $a^{3/2-3+1/2}$. This gives $\|w^0\|_\infty\lesssim a^{-1}\omega_C$ using $\|\partial_x\mathsf F\|_3\lesssim1$. Sum squares on cells using (11.12), then apply (1) on the two halves to the columns of (6.17). The shifted interval there stays in $K$. The spatial gradient recovers $\lambda\Pi q$ with a smooth annular inverse. The ball follows directly from the $L^2$ slope rows. This accounts for every projection in (11.2).

## 3. Counting on an interval, observing on a measurable set

Take the minimum threshold from (1) for the finite list of exponents and profiles. Fix $K\subseteq J$ closed of length $d>0$, write $X=\mathcal I(q,K)$ and $J_k=\mathcal J_k(K)$. The cost of an interval is the integral of $M^2/\lambda+(\lambda/M^2)\Lambda_k^2+B^2$. A cut at $\eta_c\le\min(1,\eta)$ gives $D^2=U\mathcal V\le\eta_c^2/4$ and $M(1+Md_I)/\lambda\le1+\eta_c$. Additivity gives (12.5), even for mass concentrated in many disjoint bursts. No count of components of an arbitrary observation set is involved.

For $X>0$ each $J_k>0$, $1/2\le J_{k+1}/J_k\le2$, so $A_k=2^{3k}d/J_k$ has ratio between 4 and 16. At $k=0$ when $A_0>4^j$, both costs are at most $d/\lambda$. At $k=j$ when $A_j\le4^j$, both are at most $J_j\lesssim X$. Take zero excess in these cases and for $X=0$. Otherwise $A_k\le4^j<A_{k+1}$ gives $1/16<U/\mathcal V\le1$. Therefore
$$
 U+\mathcal V\lesssim U^{1/3}\mathcal V^{2/3}
 =\lambda^{1/3}d^{1/3}J_k^{2/3},\qquad
 \sum_j R_j^{3/2}\le2d^{1/2}\sum_k J_k\lesssim d^{1/2}X .          \tag{2}
$$
Here $R_j=d^{1/3}J_k^{2/3}$ in the interior case. Even at ratio 16 the upper boundary is excluded so at most two powers of four occur. The last inequality uses (7.3).

For $S'\subseteq K$ measurable, apply (11.2) on each interval observing its intersection with $S'$. Square at two and use concavity of $\log(1+x)$, or sum $1/\alpha$ powers above two. This gives exactly $N\log(1+\lambda |S'|/N)$ and $\min(N,\lambda|S'|)$ respectively after factoring out the frequency power. The launches need no matching of phases since the observed fields are the original ones. For $S'=K$ and $\lambda d\ge1$, (2) gives $N\lesssim(\lambda d)^{1/3}$. Below this threshold the gain from the length restores $\lambda^{3\alpha}d^\alpha$ in the finite exponent case. For the slope, dividing the squared estimate for $\lambda P_jq$ by $\lambda$ leaves $\lambda^{1-2\gamma}=\lambda^{-\rho}$ against $c_j(K)^2$. The ball costs $d b_0(K)^2$.

## 4. Improvement without a new trace

The envelope in (6.31) is formed on $J$ at its prescribed face $t_0$. It uses $\nu_\pm=1/8$ so that $1-\gamma-\nu_+\ge1/8$ and $\gamma-\nu_-\ge13/24$. Hence $c_j(K)\le c_j(J)\lesssim C_j$, $\|C\|_2\lesssim e$ with $e=\|q(t_0)\|_{H^r}$. The analogous unit weight gives $E+H_\gamma(J)+W_\gamma(J)\lesssim e$. In particular the bound on $H_\gamma$ already contains the supremum of each differentiated block.

For $0<\Delta=r-5/3\le1/12$, insert $1+\lambda^{1/3}R_j$ for the count up to a constant and majorize the logarithm by $\log(1+\lambda d)$. The two suprema in $\lambda$ cost $O(d^\rho)$ at power $-\rho$ and $O(\Delta^{-1}d^{2\Delta})$ at power $-2\Delta$. Combining (2) with Hölder in frequency gives for any subset $\mathcal A$
$$
 \sum_{\mathcal A} X_j \lesssim d^\rho\left(
 \|C\|_{\ell^2(\mathcal A)}^2+\Delta^{-1}X^{2/3}\|C\|_{\ell^6(\mathcal A)}^2\right).
$$
The right side uses the full $X$. With all indices, absorb $X/2$ by Young's inequality and use $3\rho=1+6\Delta$,
$$
 X\lesssim d^\rho e^2+\Delta^{-3}d^{1+6\Delta} e^6.              \tag{3}
$$
Take $\varepsilon$ small for the finite list, weight gap, chart ball and timelike improvement. Choose $c$ last. On a growing interval from either $t_0$, $e\le c\sqrt\Delta$ gives $E\le C c\sqrt\Delta\le\varepsilon/2$ and $X\le C(c^2\Delta+c^6)\le1/2$ whenever (12.3) holds. Smoothness of the given solution gives continuity at the moving end by the uniformly convergent Bernstein bound on $B^2$ from any order above two. Thus (12.3) holds on $J$. Apply (3) now with $K$ arbitrary, keeping the original envelope. This verifies the desired implication assuming the listed inputs.

## 5. Uses across the two regularity ranges

* **Integer restart.** Apply the smooth local construction of §13 before using (3). The normalized spatial symmetrizer is positive at zero. In contrast the physical spatial inverse on $p=(2,2,0,0)$ has eigenvalue $-3$ in the tilt direction even though $Q_p=1$. The homogeneous integer comparison rescales $D_d$ to one. For $d\ge2$ the first descent exponent $1-3/(2d)\ge1/4$ stays positive. The lower threshold is independent of $d$. The exact solution's $H^3$ norm can set the local step, while (3) and (13.3) prevent its divergence on either unit half. One continues using the original face in (3).
* **Jacobi estimate at either order.** Under (12.3) the optimized count gives (12.9). For the graph, graph and normal factors use $(8,8,12)/28$, increase the reciprocal at the least index by $1/28$ and decrease the greatest by $1/28$. This uses precisely the finite set in §12, and $11/28>1/3$ permits $L^6$ inversion on the ball of the normal field. For the other two factors $2\alpha/3\ge1/6>\gamma-2/3$ absorbs the extra power of the interval length. The product has cost $d^{2\gamma-1}$ with gain $2^{-(\max-\min)/12}$, bounded by the product of two kernels of rate $1/24$ centered at the normal index. Thus the sum costs $H_\gamma(K)^2$ times the normal energy. The nonzero curl version of (11.2) allowed all input frequencies before using it for this exact differential.
* **Closed lower index.** For $r=5/3$ use (12.7), (12.10) and (12.13) under (12.3). No $\Delta^{-1}$ estimate is available. The weights of (16.9) are put on the already propagated envelope, with squared ratio bounded by $(1+|l-n|)2^{|l-n|/16}$. The remaining convolution rate is $3/16$. On $l\le\sigma_2 j$ the distance of $\lfloor2l/3\rfloor$ from the upper edge of the weighted window is at least $(\sigma_0-2\sigma_2/3)j>0$. The bounded quantity $(1+l)h_j$ and this exponential separation give $Y\lesssim R_j(v)^2(1+Y)$ there for the maximum over $l\le\sigma_0j$. Above $\sigma_2j$ summation costs $O((1+j)2^{-(\sigma_2-1)j/16})$. Both are uniform for small $R_j(v)$. In (17.13) the middle weight on the competitor is recovered only up to a possible first contact. The exponent $8\sigma_1/3-\theta$ is negative. The first-contact iteration uses $a_*\log_2 C_4<11/6-\theta$ and pays the factor $C_4$ only once per short segment. This can be arranged after fixing the local comparison constant. Thus no spacetime bound on a competing slope has entered.
* **Slab and restart.** With $\Delta>0$ fixed, the subset estimate before (3) gives vanishing high tails on a convergent family by its $\ell^2$ tails, $X\le1$ and the exponential envelope. This supplies the mass tail needed for (15.5), independent of the real order derivative tails (14.21), (15.7). At (18.7) choose a common dyadic $R$ after all lower-order constraints, with sufficient slack for $2c\Delta^{3/4}$. This is possible since $r-3/2>0$. The ratio of the sixth-order term to the quadratic one in (3) is at most $(2c)^4$ in each adjusted chart. Hence the physical square sum and the omitted cell limits use only the lower smallness. Lemma 50 and (19.6) do not require a second choice of $R$ from higher norms.

I found no unsupported implication in these joins. This calculation does not independently reprove the wave kernel, the collar extension or the convergence of the regularized solutions. The distinct tests in the other reports remain necessary.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [theorem](../review/2026-12-27-publication-17-final/sections/theorem.tex) | (1.2)–(1.6) | 7BA10FD03844 |
| [introduction](../review/2026-12-27-publication-17-final/sections/introduction.tex) | overview and envelope | 702644CE278D |
| [geometry](../review/2026-12-27-publication-17-final/sections/geometry.tex) | chart, connection and frame | 13622645D624 |
| [energy](../review/2026-12-27-publication-17-final/sections/energy.tex) | one-form energy and area | 64824FCC7B06 |
| [sources](../review/2026-12-27-publication-17-final/sections/sources.tex) | increments and weight gaps | F56409F9D2C0 |
| [reconstruction](../review/2026-12-27-publication-17-final/sections/reconstruction.tex) | coefficient costs | 49DC7541BDA3 |
| [propagation](../review/2026-12-27-publication-17-final/sections/propagation.tex) | average, columns and envelope | 45392886B548 |
| [rays](../review/2026-12-27-publication-17-final/sections/rays.tex) | scales and anchor | BCADC91BEE7B |
| [operators](../review/2026-12-27-publication-17-final/sections/operators.tex) | fixed time and pair bound | 399F9EAFDD49 |
| [waves](../review/2026-12-27-publication-17-final/sections/waves.tex) | both Cauchy rows and forcing | 5A7BA2934920 |
| [dispersion](../review/2026-12-27-publication-17-final/sections/dispersion.tex) | equal-sign kernel and observation | 6EC186B24448 |
| [transfer](../review/2026-12-27-publication-17-final/sections/transfer.tex) | §11 in full | 5B2DAD19D718 |
| [counting](../review/2026-12-27-publication-17-final/sections/counting.tex) | §12 in full | 740662B9B540 |
| [smooth](../review/2026-12-27-publication-17-final/sections/smooth.tex) | integer and restart constants | 98B7E6FD008C |
| [comparison](../review/2026-12-27-publication-17-final/sections/comparison.tex) | three factors, real orders | 19407752ACB0 |
| [completion](../review/2026-12-27-publication-17-final/sections/completion.tex) | strong limits | 61C5D5860187 |
| [short](../review/2026-12-27-publication-17-final/sections/short.tex) | lower trace launch | E49073CD95F2 |
| [cones](../review/2026-12-27-publication-17-final/sections/cones.tex) | local competitor | 000FA001E00B |
| [assembly](../review/2026-12-27-publication-17-final/sections/assembly.tex) | choice of radius | 93D1647589AA |
| [flow](../review/2026-12-27-publication-17-final/sections/flow.tex) | slack in the data limit | A80940747C9A |
