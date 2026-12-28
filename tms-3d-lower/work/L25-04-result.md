# L25-04 · Interval count and mass from one trace

25 December 2026 · [Card](L25.md) · [Manuscript](../tex/counting.tex)
· [Offline review copy](../review/2026-12-25-counting.html)
· [Independent count](L25-01-count.md) · [Trace](L25-02-trace.md)
· [Fresh audit](L25-03-audit.md)

**Verdict.** Accept (L25.1)–(L25.3) and Lemmas 1–4. This is
an a priori estimate on one given smooth exact graph. The
primary application at $\sigma=1/2$ gives a strict improvement
for $8/3<s\le11/4$. Higher regularity, construction, stability
and rough uniqueness require subsequent arguments. The
unrestricted endpoint is open.

## The count

Use the [chart and hypotheses](../tex/counting.tex) of §1 with
$|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$,
$0<|J|\le1$, original slices, $dt,dx$ and positive component
norms. Set $\gamma=s-2\in[2/3,3/4]$, $\mu_l=2^l$ including
the ball, $\lambda=\mu_j$, $M=\mu_k$ and $h=|K|$ for a closed
positive length $K\subseteq J$. Take $1/2\le\sigma<1$,
$\beta=(1+\sigma)^{-1}$, $\alpha=2\beta-1$,
$\gamma_\sigma=\sigma+\alpha/2$, $r_\sigma=2/(1-\beta)$,
$\Delta=\gamma-\gamma_\sigma\ge0$, $\rho_*=2(\gamma-\sigma)$.
Then $\sigma\le(1+\sqrt{17})/8$.

First take $E=\sup_J\|q\|_{H^{1+\gamma}}$ small,
$\mathcal I_\sigma(J)\le1$ and
$X=\mathcal I_\sigma(K)=\sum_l\mu_l^{2\sigma}\|P_lq\|_{L^2_K L^\infty_x}^2$.
With $\Lambda_k,\mathcal J_k$ as in L24,
$A_k=M^{2\sigma-1}\mathcal J_k(K)$ has $\sum_k A_k\lesssim X$
by convolution. Cut from either face at a fixed small cost
in $(M^2/\lambda+\lambda\Lambda_k^2/M^2+B^2)dt$.
The product of the first two integrals is $D^2$ on each
piece, and $M(1+M|I|)\le2\lambda$. L24 therefore applies,
including both signs, the angular sum and the original
interior anchor on restrictions. No new trace is chosen for
the slope.

At positive mass take the last $k\le j$ with
$F_{jk}=2^{3k-2j}h/\mathcal J_k(K)\le1$, using zero if
the set is empty. A missing crossing or one ending at $k=j$
costs $O(1)$ pieces. Use $k=0$ also at zero mass. Otherwise
$1/16<F_{jk}\le1$ by the factor $4$ to $16$ between
successive $k$. For fixed $k$ this permits at most two $j$
since increasing $j$ divides the ratio by four. On these
crossings put $R_j=h^{1-\beta}A_k^\beta$, and elsewhere zero.
Thus
$$
 N_j\lesssim1+\lambda^\alpha R_j,\qquad
 \|R\|_{\ell^{1/\beta}}\lesssim h^{1-\beta} X^\beta .
$$

## Summing the original fields

For $c_j=\lambda^\gamma D_j(K)$ the sum of L24 squared,
followed by concavity, gives
$$
 X_j\lesssim\lambda^{-\rho_*}c_j^2N_j\log(1+\lambda h/N_j).
$$
Here $X_j$ is the $j$th summand of $X$.
The ball costs $O(h b_0(K)^2)$. For the actual fields $V_j$
and arbitrary one-forms, L25 eq:cnt-times distinguishes ordinary
$L^{p_t}$ accumulation above two from $L^{p_t,2}$.
For $n_*=\min(N,\lambda h)$ the ordinary factor
$\lambda^{2/p_t} n_*^{1/p_t}$ suffices. For the latter we
retain $\min(N,1+\log(\lambda h/n_*))^{1/2-1/p_t}$ as well.
The separated levels in L25-01 test the failed ordinary sum
of Lorentz powers. For the fixed curvature and differentiated
slope fields one can sum the ordinary estimates even at
$\gamma=(2+\alpha)/p_t$ by spatial square summation.
At $\gamma=2/3,\sigma=1/2,p_t=3$ there is still a power $1/9$
in that estimate.

Put $z_j=\sqrt{1+j}\lambda^{-\Delta}c_j$. Pay
$\lambda^{-\rho_*}\log(1+\lambda h)\lesssim h^{\rho_*}$
for the constant count and use $\beta+2/r_\sigma=1$ for the rest.
The result is
$$
 X\lesssim h^{\rho_*}H_\gamma(K)^2+
                h^{1-\beta}X^\beta\|z\|_{\ell^{r_\sigma}}^2 .
$$
With $t_0$ either face, $e=\|q(t_0)\|_{H^{1+\gamma}}$,
$a_l^0=\mu_l^{1+\gamma}\|P_lq(t_0)\|_2$ and
$Z=\|(\sqrt{1+l}\,\mu_l^{-\Delta}a_l^0)_l\|_{\ell^{r_\sigma}}$,
the unit weights and $2^{-|l-j|/8}$ in L19 give
$$
 E+H_\gamma(J)+W_\gamma(J)\lesssim e,\qquad
 c_j^2\lesssim\sum_l 2^{-|l-j|/4}(a_l^0)^2,\qquad
 \|z\|_{\ell^{r_\sigma}}\lesssim Z .
$$
Indeed $2\Delta\le1/6$ leaves at least $1/12$ of decay on
the squares. The capped square sum in §5 is sufficient but
stronger at equality.

## Thresholds and tests

For $\Delta>0$, retaining $\lambda^{-2\Delta}\log(1+\lambda h)$
before Hölder gives
$$
 X\lesssim h^{\rho_*}e^2+
 \Delta^{-1/(1-\beta)}h^{1+2\Delta/(1-\beta)}e^{r_\sigma}.         \tag{1}
$$
At equality replace the second term by $hZ^{r_\sigma}$.
The bootstrap improves both thresholds by a factor two with
$e\le c\sqrt\Delta$ in the strict case, or $e+Z\le c$ at
equality. The initial mass is zero. The slope supremum and mass
are continuous in the moving face in either direction.
The small slope gives $Q\ge3Q_p/4$. After exhausting $J$,
the estimates apply to every $K$ with that same trace.
Constants are uniform in higher norms, interval and cutoffs
of the sums. For a gap-independent quadratic constant in (1)
take $e\le c\Delta^{1/(2\beta)}$. In particular at $\sigma=1/2$
the second term is $\Delta^{-3}h^{1+6\Delta}e^6$ and this
threshold is $c\Delta^{3/4}$.

The short scaled exact graph in L25-01 tests the first power
of $h$. L23's single-interval logarithm survives. Neither
forces saturation across pieces. L25 §6 and L25-03 test
both threshold powers for the **scalar inequalities**.
With $R=1+n_L$, $\Delta=1/R$, the sparse array has
$X\simeq\delta$, $H_\gamma^2\simeq\delta^{1-\beta}/R$ even
allowing changing cutoffs. At fixed small mass this tests
$\sqrt\Delta$. Varying $\delta$ as in §6 tests the quadratic
threshold. These arrays have no prescribed Cauchy evolution.

At equality Lemma 4 gives a restricted unweighted result with
explicit significance, window and depth dependence. This
extends the B1 calculation to the allowed $\sigma$. The
[separate B1 verdict](M0.B1-06-result.md) refines the necessary
time length at $\sigma=1/2$. The first open endpoint bound
under the two temporary hypotheses is
$$
 \mathcal I(J)\stackrel{?}{\lesssim} H_{2/3}(J)^2 .
$$
The next primary step is the [higher current](L26.md),
beginning with (L26.1). No unproved endpoint assertion enters it.
The offline copy matches the 447 formulas and 40 labels. Native
TeX layout remains unchecked.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L25.md) | (L25.1)–(L25.3) | 7AC6EBBE6EA7 |
| [Count](L25-01-count.md) | Positive sums and tests | 163C7D3C82D2 |
| [Trace](L25-02-trace.md) | (1)–(12) | C920013ECB4F |
| [Audit](L25-03-audit.md) | Independent crossing, continuity and tests | 093537BC024B |
| [L19](../tex/propagation.tex) | Lemma 3 | 38C7D1A39BB5 |
| [L24](../tex/transfer.tex) | eq:trf-budget, eq:trf-goal | CD946C94DD26 |
| [L25](../tex/counting.tex) | eq:cnt-opt, eq:cnt-positive, eq:cnt-gap, eq:cnt-chain | 4B6C648D4DDB |
