# L15-03c · A fixed weight and one input scale

24 December 2026 · Independent check of [L15-03b (R1)](L15-03b-audit.md) only

**Supported in both directions** for the full array and for its trace
in column zero, with either density. Fix any admissible plane,
$C_0>0$, $0<\theta\le1$ and one weight as in (R1), including zero
gaps. Use the smooth graphs, smallness, intervals, $dx,dt$ and
positive norms of [L15](L15.md). Write $g_j=\omega_j2^{\gamma j}$,
$m_{jk}=\min(1,\theta2^{k-j})$. The best constant over these graphs
and intervals is comparable to
$\sup_{k\ge0}\|(g_jm_{jk}/g_k)_j\|_2$ using only $A_1,q_1,\chi,C_0$.

For the upper bound apply (S1), Minkowski in $j$ and Tonelli.
The integrand after removing $B^2$ is bounded by a constant times
$$
 \left(\sum_k(g_k\alpha_k)^2\sum_j(g_jm_{jk}/g_k)^2\right)^{1/2}.
$$
This also follows from L15-02b (6), (1) with $\beta$ in place of
$\alpha$. The shift supremum stays outside each time integral.

For the lower bound set $M=2^k$, $y=Mx$, $A=\eta M^{1/2-\gamma}$,
$F(0)=0$, $\partial_tF(0)=AV(y)$ in $(t,x)=C_pX$. Choose the fixed
real Schwartz profile of the translation module with Fourier support
in $1<|\xi|<2$. Then $\|q(0)\|_{H^{1+\gamma}}\lesssim_V\eta$.
The frame series with radius $2M$ realizes compatible exact slopes
$q=dF\in C(J,H^\infty)$ on either half of $|t|\le(\log 2)/(4M)$,
with $\sup_J E_t\lesssim_V\eta$ and $Q\ge Q_p/2$ for small $\eta$.
Its coefficient bounds are uniform on the compact plane family.

At the face put $V_{k-1}=0$, $V_k=Z=\chi(D_y)V$, $V_{k+1}=V$.
These cutoff values also hold at $k=0$ since $\mathsf S_{-1}=0$.
The solved rows give $\partial_t q_{\rm sp}=AM\partial_y V$ and
$\partial_t q_{\rm t}=2A^2MV\ell_{\rm sp}\cdot\partial_y V$.
Every new connection term contains $q_l$, hence only $l=k,k+1$
enter even when the latter time row returns to the ball. With
$a_0=Q_p^{-1/2}$, the recurrence and Lorentzian skew projection give
$$
 (\mathbf D_0 e_0)^i=-\tfrac12 a_0^2 A^2 M
 \sum_{l=k}^{k+1}(V_l-V_{l-1})\partial_{y_i}(V_l+V_{l-1})
 +O_V(A^3M).
$$
The mixed entries add because $(dt)^\sharp=-\partial_t$ at zero
slope. The leading spatial rows are killed by skew projection.
Thus $-2\Theta(\mathbf D_{e_0}e_0,e_0)$ gives, for the normalized
trace $U(t,y)=(F_{\rm src})_{\mathrm{trace},0}(t,y/M)/(A^3M^2)$,
$$
 U(0)=a_0^3 H+R,\qquad
 H=\partial_y V\cdot(V\partial_y V+V\partial_y Z-Z\partial_y V),
 \qquad \|R\|_\infty\lesssim_V A .
$$
All coefficient errors are $O_V(A)$, including $\varrho_q-1$.
The modulated bump in the translation module gives $H\ne0$ since
the limiting profile is $v|\partial_y v|^2$, $v=\cos(3y_1/2)$.

**Arbitrarily small shifts.** Choose $\varphi\in C_c^\infty$ with
$\langle\partial_1 H,\varphi\rangle>0$, possible by Schwartz decay.
For $0<d\le d_*\le C_0$ sufficiently small,
$\langle H(\cdot+d\mathbf e_1)-H,\varphi\rangle\ge cd$.
Moving the difference to $\varphi$ costs at most
$d\|\partial_1\varphi\|_1\|R\|_\infty$ for the error, and
$d\|\partial_1\varphi\|_2\|U(t)-U(0)\|_2$ for the change in time.
Since $a_0$ is uniformly bounded below, take $\eta$ small, then
one positive closed interval $I$ adjacent to zero by $L^2$ continuity.
The pairing remains $\gtrsim d$ throughout $I$ for **all** such $d$.
Taking $d=d_*m_{jk}$ gives an allowed spatial shift $d\mathbf e_1/M$
at each $j$. Rescaling $dx=M^{-3}dy$ yields
$$
 \mathcal D_I(\theta/\mu_j)\gtrsim |I| A^3 M^{1/2}m_{jk},\qquad
 \int_I B^2 E_{\gamma,\omega}\,dt\lesssim |I| A^3 M^{1/2}g_k .
$$
For the second bound shrink $I$ if needed by continuity. At zero
$B^2\lesssim A^2M$, $\alpha_k+\alpha_{k+1}\lesssim AM^{-1/2}$
and $g_{k+1}\le2g_k$. The length may depend on the weight and scale.
Squaring with weights and then varying $k$ proves the lower bound.

No unsupported line found. A bare $O(A)$ bound for a translated
remainder would lose the lower bound at $d\ll A$. The pairing above
recovers the factor $d$ independently of (R5)'s stronger error norm.
Each column is finite since $g_j\le2^{\gamma j}$ and $\gamma<1$.
Each smooth graph also has $\mathcal D_I(\theta/\mu_j)=O_J(2^{-j})$
by the segment formula, and a zero budget forces $q=0$ throughout $I$.
Infinity means unbounded ratios across examples, as for $g_j=1$
and $k\to\infty$. No propagation enters.

| Checked version | Locator | SHA-256 prefix |
|---|---|---|
| [Claim](L15-03b-audit.md) | (R1), (R5) | 3D8AADAC540E |
| [Card](L15.md) | (L15.1)–(L15.2) | 6F7706F66371 |
| [Frame](../tex/frame.tex) | eq:frame-solved, eq:frame-recurrence, eq:frame-normalization, §3.1 | B24472725A08 |
| [Source](../tex/source.tex) | eq:src-slots, eq:src-main | 002E316EA05A |
| [Translations](../tex/translations.tex) | eq:tr-path, eq:tr-data through eq:tr-trace | 1738BD775796 |
| [Weights](L15-02-weights.md) | (S1) | DF9151E8A2C3 |
| [Square sums](L15-02b-square.md) | (1), (6) | 344F5F47912A |
