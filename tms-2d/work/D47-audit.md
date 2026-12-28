# D47 · Spacetime bounds from the initial slope

24 December 2026 · [Question](D47.md) · [§31](../review/D47.pdf#page=247) · [TeX](../tex/initialbounds.tex) · [Next calculation](D48.md)

## Result

[Theorem 31.1](../review/D47.pdf#page=247) gives
[(30.32)](../review/D47.pdf#page=246) and
[(1.7)](../review/D47.pdf#page=5) on a given smooth exact
timelike graph in the [normalized harmonic chart](../review/D47.pdf#page=6).
Take $|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$,
$0<|J|\le1$ and $t_0$ either face. The sole small data
condition is $a=\|q(t_0)\|_{H^{4/3}}\le c$. Then
$Q(p+C_p^T q)\ge Q_p/2$. For every closed subinterval
$K\subset J$ of length $h>0$, $1/3\le\sigma\le7/8$,
$E_{\sigma,0}=\|q(t_0)\|_{H^{1+\sigma}}$ and
$V=(w,\Theta,\partial q)$,
$$
\begin{aligned}
 H_\sigma+W_\sigma+\|\Theta\|_{X_\sigma}&\lesssim E_{\sigma,0},\\
 \|q\|_{Y_{\sigma+1/6}(K)}+\|V\|_{Y_{\sigma-5/6}(K)}
       &\lesssim h^{1/12} E_{\sigma,0},\\
 \|B\|_{L^4(K)}&\lesssim h^{1/12}a,\qquad
 \mathcal I(K)\lesssim h^{2/3}a^2 .
\end{aligned}
$$
Here $w_{ab}=\Theta(e_a,e_b)$, the projections are spatial
and the arrays include the time entries. All norms are
positive with $dt,dx$. Constants depend on the fixed compact
plane family, cutoffs and profiles. They are uniform in both
time directions, $\sigma$, intervals, higher norms and
truncations of the output sums.

## Deductions from the earlier sections

1. On each interval $J_s$ from $t_0$ of length $s>0$, impose
   temporarily $E(s)\le e_*$ and $\mathcal I(J_s)\le m_*$.
   These conditions involve only $q$. [Section 11](../review/D47.pdf#page=34)
   constructs the frame there by operations on each slice.
   The two conditions allow [(29.2)](../review/D47.pdf#page=206).
   Take the time suprema in [(21.1)](../review/D47.pdf#page=85)
   over the whole $J_s$. Use [(28.6)](../review/D47.pdf#page=183)
   to control the square sum of $\Omega_j=\lambda^\sigma D_j$.
   The two tails have uniform rates $1/8$ and $1/3$ or better.
2. Keep this sequence for all pieces of $K\subset J_s$.
   At $\lambda=2^j\ge2$ partition by $(1+B^2)dt$ at mass
   $\delta\lambda^{-1/3}$. In [(31.4)](../review/D47.pdf#page=249)
   the exact count is the ceiling of
   $\delta^{-1}\lambda^{1/3}(h+m_K)$, $m_K=\mathcal I(K)$.
   Cut only at multiples strictly below the total. A short
   positive last piece counts once. Apply [(30.4)](../review/D47.pdf#page=226)
   on each piece. For $U_j=(P_jV,\lambda q_j)$ the sum of
   fourth powers gives
   $$
    \lambda^{\sigma-5/6}\|U_j\|_{L^4_KL^\infty_x}
       \lesssim_\delta \Omega_j\min\{h^{1/4}\lambda^{1/6},
                      (\lambda^{-1/3}+h+m_K)^{1/4}\}.
   $$
   The ball uses spatial Bernstein with $h_0$ for all
   derivatives of $q$, including $P_0\partial_t q$.
3. Split at $\lambda h=1$. Square after each time norm.
   The coefficient is at most $C(h^{1/3}+m_K)^{1/4}$.
   At $\sigma=1/3$ use the triangle inequality in $L^2(K)$
   for $B^2=\sum_l\mu_l\|q_l(t)\|_\infty^2$. This uses
   precisely the square sum of the slope block norms at
   weight $1/2$. Equation [(31.8)](../review/D47.pdf#page=250)
   becomes
   $$
    m_K\le C a^2 h^{2/3}+C a^2 h^{1/2}\sqrt{m_K}
       \le \tfrac12 m_K+C'(a^2h^{2/3}+a^4h).
   $$
   Since $a,h\le1$, the last term is controlled by the
   desired bound. This absorbs the unknown mass directly.
   [D13c](D13-count.md) first bounds $m_K$ with the
   temporary threshold and then substitutes a second time.
4. [Moving the face](../review/D47.pdf#page=251) now gives
   $E(s)\le C_E a$ and $\mathcal I(J_s)\le C_I s^{2/3}a^2$.
   Fix the earlier thresholds and $\delta$ first. Take $c$
   with $C_E c<e_*/2$ and $C_I c^2<m_*/2$. A first contact
   is impossible. The bound
   $\sum_{l>L}\mu_l\|q_l(t)\|_\infty^2\lesssim
   2^{-L}\sup_J\|q\|_{H^2}^2$ is used solely for continuity
   of the integrated norm. The frame and the sequences
   need no prior construction on the whole of $J$.

## Tests of the count

The quantifier on $K$ in the card is read as in (30.32).
The length is that of a closed interval. Even with $B=0$
two components of small total length separated by more than
the allowed interval length can require two intervals when
the ceiling using their total length gives one.

The first unjustified Lorentz step would be adding fourth
powers of $L^{4,2}$ on disjoint pieces. The union estimate
[(19.7)](../review/D47.pdf#page=76) adds squares. In
[(31.10)–(31.11)](../review/D47.pdf#page=252) an atom at
a shared face is assigned to just one piece. The two closed
traces remain available for the equation. Using $S$ equal
to the sum of the restricted window masses, a split in the
distribution integral gives the logarithmic exponent
$1/\alpha-1/4$ for $1\le\alpha\le4$.
For a measure of growth order $\kappa$, the weighted
$L^4$ bound [(31.12)](../review/D47.pdf#page=253) has
time power $\kappa/4-d$ for $0\le d\le(\kappa-1/3)_+/4$.

[Corollary 31.2](../review/D47.pdf#page=255) gives absolute
sums even in $L^{4,1}$ for $0<d<1/6$. At $\sigma=7/8$,
$d=1/8$ the exponents of $\lambda h$ for the ordinary
fourth norm are $1/8$ and $-1/24$. The resulting bound
$h^{1/8}E_{7/8,0}$ yields
$\|\partial q\|_{L^1_KL^\infty_x}\lesssim h^{7/8} E_{7/8,0}$.
The latter norm of the data may grow in a sequence of
smooth approximations.

| Test | What it establishes |
|---|---|
| [One sector at $h=1/\lambda$](../review/D47.pdf#page=256) | The exact solutions of [§30](../review/D47.pdf#page=240) attain both $Y$ powers, the mass power, the intermediate weights and the continuation power. Use $h^{\kappa-1}dt$ on the interval to test the growth estimate. |
| [Many separated annuli on one exact graph](../review/D47.pdf#page=257) | For $d=0$ the absolute sum costs $\sqrt{1+\log(1/h)}$ beyond $h^{1/4}$. Existence here uses only [(21.9)](../review/D47.pdf#page=89). Variation of each block over $h=c_0/(\sqrt M\,16^M)$ is small compared with its own initial size. |
| [Many concentrations on a unit interval](../review/D47.pdf#page=258) | The numerical grid bounds and the scalar budget allow the entire $\lambda^{1/12}$ count cost and the logarithm in [(31.13)](../review/D47.pdf#page=254). Multiple active scales defeat absolute summation at $d=1/6$ for these inequalities. Their realization on exact graphs is open. |

Thus the time exponents and the lower weight logarithm are
tested on solutions. The upper weight and long interval tests
concern deductions available from the estimates alone.
No necessity of the Sobolev order $7/3$ for well-posedness follows.

## Review and next dependency

Independent derivations covered the energy and continuity
argument, the exact examples and the Lorentz count. Three
fresh referee passes checked these parts separately. The
interval qualification, treatment of boundary atoms, zero
blocks, and separation of exact from numerical examples
are incorporated above. No remaining objection to the
deduction from the stated inputs was identified. No new
external estimate enters this step. The detailed manuscript
and its dependencies await human verification.

The [PDF](../review/D47.pdf) was printed from the local
[reader](../review/D47.html) built from the [expanded TeX](../review/D47.tex).
Native LaTeX compilation remains untested. The project checks
cover arithmetic, finite identities and consistency of the
files, without certifying a proof.

[D48](D48.md) begins with the smooth coordinate energy bound
[(31.22)](../review/D47.pdf#page=260) and tests construction
on the common interval in (31.21). The estimates in §31 apply
to exact smooth solutions. The regularized evolution must
first be justified and passed to a limit. Rough construction,
stability, uniqueness and continuous dependence remain separate.
