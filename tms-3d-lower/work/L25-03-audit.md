# L25-03 · Independent check of the counts and the return to a trace

25 December 2026

**Verdicts.** I support (L25.1), (L25.2), (L25.3), the ordinary
and Lorentz estimates, and Lemmas 1–4 of the manuscript on the
specified smooth graph. The stronger estimate (10) in L25-02
also follows under its bootstrap. The two smallness powers have
different conclusions. The sharpness tests for them are numerical.
The first time power has a separate exact graph test.
The unrestricted unweighted endpoint remains unresolved.

I obtained the count by the first crossing, the observation sums
and the trace inequalities before reading the two drafts. I checked
the chain and the tests separately. Only the reviewed modules listed
below and elementary estimates enter the argument.

## Scope and hypotheses of the comparison

Fix $|p|\le A_1$, $Q_p\ge q_1>0$. Work in the slice-preserving
chart $y=C_p X'=(t,x)$ of L13 with
$\phi=c_0+p\cdot X'+F(C_p X')$, $q=dF\in C(J,H^\infty)$ on a given
smooth exact timelike graph, $0<|J|\le1$. Use the card's blocks
including the ball, $dx,dt$, positive component norms,
$2/3\le\gamma\le3/4$, $1/2\le\sigma<1$ and every closed
$K\subseteq J$, $0<h=|K|$. The count and positive sum use small
$E=\sup_J\|q\|_{H^{1+\gamma}}$ and $X=\mathcal I_\sigma(K)\le1$.
The return to data first assumes both bounds on all of $J$.
Constants allow the plane bounds, fixed symbols, profiles and
exponents. For $\gamma\ge\gamma_\sigma$ the range of $\sigma$ is
$[1/2,(1+\sqrt{17})/8]$ and the sequence constants can be uniform.

For the exact and coarse slopes $v=q,d\mathsf S_kF$,
$\|v\|_\infty\lesssim\sum_l\|q_l\|_\infty\lesssim E$ by the
$\ell^2$ tail $2^{-l(\gamma-1/2)}$. Hence
$|Q(p+C_p^Tv)-Q_p|\lesssim E(|p|+E)$ and the threshold gives
$Q\ge3Q_p/4$, $-H_v^{00}\ge1/2$. The normal is $T_v=-n_vH_vdt$.
Keep the shift and $dV_{\mathbf g}=(a_0/a_q)\,dt\,dx=n\,dt\,d\mu_g$.
The frame columns of L13 satisfy
$\|\mathbf D e\|_{L^1_KL^\infty_x}\lesssim\mathcal I(K)\le X$.
This uses all slots, including the time derivative. In the L19
residual check of L25-02 the high return identity moves
$\partial_i$ outside the projection. The resulting bracket is in
$L^{6/5}$ by $L^3_x\cdot L^2_x$ multiplication and the output kernel costs
$C\lambda$ in $L^{3/2}$. The other term costs the same derivative
on the output. For $l\le j$ apply spatial Bernstein to the input
after $\partial_\alpha$, also for $\alpha=0$. The coefficient
difference therefore costs $C E(|p|+E)\lambda D_j$ in total.

For $j\ge1$, $\lambda=2^j$, $M=2^k$, $0\le k\le j$, abbreviate
$U=M^2d/\lambda$, $V=(\lambda/M)\mathcal J_k(I)$ on a piece $I$
of length $d$. Then $D^2=UV$ and $M(1+Md)/\lambda=M/\lambda+U$.
The cuts at a small fixed increment of $U+V+\mathcal I(I)$ give
L24 with $C_0=2$, including $(E M^{1/2-\gamma})^2V\ll1$ for L23.
Choose L24's internal source count first, the band and smooth
plateau next, finally the thresholds including L22's
$C_{\rm band}(E+D)\le a_*^2$ for lower band ratio $a_*<1/4$.
One can take the minimum threshold for a fixed finite list of pairs.

Continuity gives an interior $t_*$ with
$d\Lambda_k(t_*)^2\le2M\mathcal J_k(I)$, including zero mass.
Keep this anchor and the parent budgets on every restriction.
With $v=d\mathsf S_kF$, $L'_v=H_vdu$, $b_v^{-1}=-T_vu$,
$b_vL'_v=T_v+N_v$, the future sign gives
$u=x\cdot\omega-(t-t_*)$ on the plane. For $H=F-\mathsf S_kF$
and $c=(\ell+v)(L'_v)$, the ambient pairing with the upward
normal is $-a_q L'_vH$. This gives the negative square for
$du+c\,dH$ and requires restoring $H\,dc$ for $d(u+cH)$.
In the wave row the $c\,\partial^2F$ trace vanishes on the
exact graph. This checks the signs in L25-01. L22 controls
the full leakage and the integrated operator error by the
stated band constants, the latter times $D+V$. L16 retains
$e^{C\mathcal I(I)}$.

For both phases $\epsilon\rho(u+cH)(t,x,\epsilon\xi/\rho)$,
$d\xi=\rho^2d\rho\,d\omega$, the packet aperture is
$\min(1,(\lambda d)^{-1/2})$ and the radius
$\max(\lambda^{-1},\sqrt{d/\lambda})\lesssim M^{-1}$.
L23 sums angular squares inside the same-sign kernel and controls
each sign separately. For a mask of aperture $\theta$ its bound
$C\lambda^3\min(\theta^2,(1+\lambda|t-s|)^{-1})$ integrates to
at most $C\lambda^2\log(1+\lambda d\theta^2)$.
Opposite signs can coincide on the plane at $t+s=2t_*$.
For a parallel profile the phase correction on a tilt remains a
function of the null coordinate, as in L23 §1. No new optical
sheet or flux estimate is used. L24 selects a curl trace on each
long half-piece and uses Bernstein in the short case. Its output
is a smooth spatial projection of the original fields and includes
stationary modes, high returns and both face errors.

## Simultaneous count

Write $x_l=\mu_l^\sigma\|q_l(t)\|_\infty$, $X_l=\int_K x_l^2$,
$A_k=M^{2\sigma-2}\int_K\Lambda_k^2$. The kernel on $x_l$ for
$M^{\sigma-1}\Lambda_k$ is
$2^{-(1-\sigma)(k-l)_+-\sigma(l-k)_+}$. Young before time
integration gives $\sum_k A_k\lesssim_\sigma X$, with all cross
terms retained. The additive measure is strictly increasing in
accumulated time by its length term, even through separated bursts.
Thus $N_{j,k}\lesssim1+\mathcal I(K)+h M^2/\lambda+
\lambda M^{-2\sigma}A_k$. The floor of $\beta j$ gives
$C_\sigma(1+\lambda^\alpha(h+X))$.

If $X=0$ take $k=0$. Otherwise set
$s_k=\sqrt h\,M^2/\|\Lambda_k\|_{L^2_K}$, so $U/V=(s_k/\lambda)^2$
on $K$. Since $\Lambda_{k+1}/\Lambda_k$ is between one and two
where defined, $2\le s_{k+1}/s_k\le4$. Take the first
$k\le j$ with $s_k\ge\lambda$. At $k=0$ both costs are bounded by
$h/\lambda$. If there is no crossing, at $k=j$ both cost at most
$\lambda^{1-2\sigma}A_j\lesssim_\sigma1$. Set $R_j=0$ in these
cases and at zero mass. Otherwise $(s_{k-1},s_k]$ contains at
most two dyadic outputs, and $1\le U/V<16$. The manuscript takes
the last cutoff with $s_k\le\lambda$, giving $1/16<U/V\le1$ with the
same multiplicity. The half-open endpoint matters.
At either crossing $U+V\lesssim U^{1-\beta}V^\beta$ and therefore
$$
 R_j=h^{1-\beta}A_k^\beta,\qquad
 \sum_{j\ge1}R_j^{1/\beta}\le2h^{(1-\beta)/\beta}\sum_k A_k,
 \qquad N_j\lesssim1+\lambda^\alpha R_j\lesssim1+(\lambda h)^\alpha .
$$
The powers use $2(1-\beta)=2\sigma\beta$, $1-\beta\ge\alpha$.
The last inequality is uniform in the indicated compact range.

## Time and frequency sums

Use either $L_K=D_j(K)$ for $V_j$ in the manuscript or
$L_K=\sup_K\|G\|_2+\|(\mathbf D^\nu G_\nu,dG)\|_{L^1_K L^2_x}$
for a locally $C^1$ complex one-form through the faces with
finite right side. The latter includes every spatial curl and
all input frequencies. In either case $L_I\le L_K$.
For any measurable observation subset of length $h'>0$ let
$d_I$ be the length seen on piece $I$. Keep the source norm on
the containing interval. The pieces overlap only on a null set
for $dt$. At time exponent two use
$$
 \sum_I\log(1+\lambda d_I)\le N\log(1+\lambda h'/N)
 \le\lambda h' .
$$
The squared bound costs $\lambda^2 L_K^2$ times this sum.
Dividing the row $\lambda P_jq$ by $\lambda$ gives (L25.2).
The ball costs $(h')^{1/p_t}L_K$ by Bernstein and the solved
time row, with $D_0=\sum_l b_l$ including the undifferentiated slope.

For $2<p_t<\infty$, $1/p_t+1/p_x=1/2$, sum ordinary $p_t$th powers.
With $n_*=\min(N,\lambda h')$ the norm costs
$C_{p_t}\lambda^{2/p_t} n_*^{1/p_t}L_K$. For $L^{p_t,2}$ let $f^*$ be
the rearranged spatial norm. Its squared cost uses
$(2/p_t)\int_0^{h'} (s^{1/p_t}f^*(s))^2\,ds/s$.
The slice supremum $C\lambda^{3/p_t}L_K$ suffices up to $n_*/\lambda$.
On the remainder Hölder costs $\log(\lambda h'/n_*)^{1/2-1/p_t}$
times the ordinary norm. Alternatively, for $n_*=N$ use the
subadditive distribution power $2/p_t$ to sum Lorentz squares.
This proves the minimum in the manuscript. Independent flat
inputs with lengths $4^i/\lambda$ in L25-01 give disjoint level
ranges of relative width depending on $p_t$, each contributing
$\gtrsim_{p_t}\lambda^{4/p_t}$ to the Lorentz square. They test the
summation step only.

For fixed fields and $h'=h$, the full spatial sum at
$\gamma=(2+\alpha)/p_t$ also works. For $z=p_x$ the Taylor
remainder in the telescoping argument costs
$C_z\|Z\|_z^{z-2}\|P_jZ\|_z^2$. In the linear term the inverse
spatial derivative on the annular output gives $2^{-j}$ and
the differentiated lower sum costs $\sum_{l<j}2^l\|P_lZ\|_z$.
The resulting convolution is summable, including $l=0$.
Use the $L^{p_t/2}$ triangle inequality after the spatial estimate.
At $\sigma=1/2,\gamma=2/3,p_t=3$ the dyadic exponent is still
$1/9$. The mixed Hölder attempt in L25-01 (1) loses
$(\lambda d)^{1-2/p_t}$ in the long-piece slope square.

## Positive sum and continuity

For $\gamma\ge\gamma_\sigma$ write $\rho_*=2(\gamma-\sigma)$,
$r=r_\sigma$. The kernel from $\mu_l^\gamma b_l$ to $c_j$ is
$2^{-(1-\gamma)(j-l)_+-\gamma(l-j)_+}$. Thus
$\|c\|_2\lesssim H_\gamma(K)$ after the separate suprema.
An interchange of sum and supremum would already fail for
disjoint unit time peaks in distinct entries. The ball contributes
$O(h b_0^2)$. On the constant count use
$\lambda^{-\rho_*}\log(1+\lambda h)\lesssim h^{\rho_*}$.
On the excess use $\alpha-\rho_*=-2\Delta$ and $\log(1+\lambda h)
\lesssim1+j$. This gives
$$
 X\lesssim h^{\rho_*} H_\gamma(K)^2+\sum_{j\ge1}R_j z_j^2,\qquad
 z_j=\sqrt{1+j}\,\lambda^{-\Delta} c_j .
$$
Hölder with $\beta+2/r=1$ proves (L25.3). Young gives an
additional $C h\|z\|_r^r$ after absorption.

On $J$ under the temporary bounds L19 with unit and centered
weights $2^{-|l-j|/8}$ has margin at least $1/8$. Its exponential
is bounded since $\mathcal I(J)\le1$. The row kernel divided by
the centered weight belongs to $\ell^2$ uniformly. Thus for either
initial face and all $K$, even those missing that face,
$$
 E+H_\gamma(J)+W_\gamma(J)\lesssim e_{\rm in},\qquad
 c_j(K)^2\lesssim\sum_l 2^{-|l-j|/4}(a_l^0)^2 .
$$
Putting the weights into the latter costs at most
$(1+|j-l|)2^{-|j-l|/12}$ since $\Delta\le1/12$. Young in
$\ell^{r/2}$ gives the term $C h Z_{\rm in}^r$. L25-01 obtains
the same estimate by applying L19 at $\gamma_\sigma$.
Replacing $1+j$ by $1+\log_+(\mu_j h)$ still costs a first
moment of the kernel. The capped square weights have successive
ratio at most $\sqrt{9/8}<2^{1/8}$. Restoring their common
denominator before monotone convergence is valid. Truncations of
$a_l^0=(1+l)^{-3/4}$ distinguish the two conditions since $r>4$.

At $\Delta>0$, keeping the logarithm gives
$\sup_{\lambda\ge1}\lambda^{-2\Delta}\log(1+\lambda h)
\lesssim h^{2\Delta}/\Delta$ by the maximum of $y^{-2\Delta}\log y$
above one and the linear bound below. The excess after absorption is
$$
 C h^{1+2\Delta/(1-\beta)}\Delta^{-1/(1-\beta)}e_{\rm in}^r.
$$
It is $O(c^r)$ for $e_{\rm in}\le c\sqrt\Delta$. Its ratio to
$h^{\rho_*}e_{\rm in}^2$ for nonzero data is at most
$C(e_{\rm in}^{2\beta}/\Delta)^{1/(1-\beta)}$. Thus the uniform
quadratic conclusion holds at $c\Delta^{1/(2\beta)}$.
At equality retain both terms and take $e_{\rm in},Z_{\rm in}$
small. In all cases one may target a prescribed $0<\eta\le1$
by reducing $c$. On each closed interval $t_0\pm[0,s]$ in $J$,
the bounds $E\le\varepsilon$, $\mathcal I_\sigma\le\eta$ improve
to $\varepsilon/2,\eta/2$. At $s=0$ the values are
$e_{\rm in},0$. Uniform high Sobolev bounds give a summable
Bernstein majorant for continuity only. A first equality even
at the opposite face is impossible. No prescribed lifespan,
comparison theorem or limiting solution follows from this step.

## Generalized chain and earlier initial indices

At equality put $r_j'=1+j$, $Y_j=h^{-\alpha}X_j$ and
$g_*(y)=y^{-\alpha}\log(1+y)$. For $z'=M/\lambda^\beta$ the two
scaled costs are $h(z')^2,(z')^{-2\sigma} A_k$. Taking
$z'\simeq(r_j')^{-A}$ gives the powers $1-2A,1+2\sigma A$,
with a finite clipped range. At $\sigma=1/2$ the three-entry test
has $c_{j_i}^2\simeq R^{-1/2}$, so the next entry pays the factor
$R^{A+1/2}$ twice and $R^{-1-2A}\le R^{1/2-2A}$ at the end.
This defeats an inference from a single fixed shift.

For the optimized cutoff, with the crossing term omitted at the
boundaries,
$$
 Y_j\lesssim c_j^2\big[g_*(2^j h)+r_j'h^{1-\beta-\alpha}A_k^\beta\big],
 \qquad A_k\lesssim\sum_l2^{-(1-\sigma)|k-l|}X_l .
$$
Since $1-\beta-\alpha\ge0$ this gives $Y_l\lesssim(1+l)c_l^2$.
Use $c_l\le1$ from L19. For $k\le j$ the convolution costs
$O(h^\alpha R)$ with $R=1+j$. If $h\le R^{-8}$ the second
term in brackets is bounded, since
$1+\beta-8(1-\beta)(1-\alpha)\le-1/9$.

For larger $h$ use $a=1/\beta$, $B_i'=a(a^i-1)/(a-1)$,
$p_i'=(1+B_i')/2$. If $Y_j>L c_j^2$ then starting at $j_0=j$
and subsequently using $X_{j_i}\ge L R^{-B_i'}$ forces
$A_k\gtrsim L^aR^{-a(1+B_i')}$ whenever
$g_*(2^{j_i}h)\le R^{-B_i'}$ and $j_i\le2j$.
The tail beyond $B_{i+1}'\log_2 R/(1-\sigma)$ costs
$O(R^{-B_{i+1}'})$ by total mass. Within the window the kernel
has uniformly bounded sum. Since $a\ge3/2$, one fixed large $L$
gives a successor $X_{j_{i+1}}\ge L R^{-B_{i+1}'}$ at every step.
The crossing gives $2^{2ak-2j_i} h/A_k\in(1/16,1]$,
so $|k-\beta j_i|\lesssim a^{i+1}\log_2 R$.

These displacements sum with ratio $a^{-2}$ relative to the
last error. Thus $|j_i-\beta^i j|\lesssim a^i\log_2 R$.
For $R\ge C_2((d_*+1)a^{2d_*}+m_*a^{d_*})$ the ratio
$R/(a^{2d_*}\log_2R)$ is uniformly large when $C_2$ is large.
At each prospective step this ensures $j_i\ge\beta^i j/2$ and
$g_*(2^{j_i}h)\lesssim R^{1+8\alpha}2^{-\alpha j_i}\le R^{-B_i'}$.
Now $c_{j_i}^2\gtrsim L R^{-2p_i'}$ for $i\ge1$.
The centered squared envelope outside $8p_i'\log_2 R$ contributes
$O(R^{-2p_i'})$. Its summable interior gives an individual
$a_{n_i}^0\ge R^{-p_i'}$. Increase $C_2$ so the total relative
location error is at most $1/20$. Then $n_i\ge m_*$,
$2a^i(1+n_i)\ge R$, $\log(2+n_i)\gtrsim\log R$, and
$$
 \frac{19}{21}\frac{8}{9+\sqrt{17}}
 \le n_{i+1}/n_i\le \frac{21}{19}\frac23 .
$$
This lies in $[1/2,4/5]$. The claimed windows and amplitudes
follow. Absence of a chain gives the stated bound for every
output by using the crude estimate below the cutoff. A trace
covered by the specified $N$ intervals cannot contain $N+1$
such indices since successive gaps exceed their diameters.
The exclusion persists when moving only the terminal face.

**L25-02 (10).** For $\sigma=1/2$, $F_j=Y_j/c_j^2$ with the
zero convention satisfies (8) for every cutoff. When $h<2^{-j/4}$
the optimized error is $O((1+j)^{5/3} h^{2/9})$ and beats any
fixed inverse power. Otherwise use the draft's $S_j,b$ and round
$\lambda^{2/3}A(1+j)b$ down. In $[5j/8,17j/24]$ the distance
to the nearer exterior is at least $11j/120$. After division by
$b$ the exterior costs $O((1+j)2^{-29j/960})$. In the interior
the coefficient is at most $C/A$ times $\max_{l\in S_j}F_l$.
For $l\in S_j$, $g_l\lesssim (1+j)2^{-j/12}$ and the lower range
of the maximum defining $V_l$ is included in that for $V_j$,
with weight ratio at most $2^P$. Thus the comparison $T_l\le C_PT_j$
is independent of $A$. Choose $A$ before the induction constant,
covering the finitely many small indices. The final substitution
of (5) costs $O(2^{-j/40})$ in $c_l^2$ for $n>9j/10$, and only
a polynomial moment on the remainder. This proves (10) and its
time and amplitude consequences. The alternate descent (11) uses
$B_i+1+p_i=B_{i+1}$ and the fixed reduction of $\sup c_l^2$
to pay the successor constant. Its numerical test (12) gives
$F_{j_L}\simeq_\delta h^{2/3}(1+j_L)^3\|a^0\|_2^4$ as claimed.

## Tests and the first unsupported implication

For the short exact graph test in L25-01, L13 §3.1 at unit
frequency gives the linear velocity plus $O(a^2)$ on a common
short interval by homogeneity of each term. Choose real band
velocity with nonzero projected linear trace. Continuity preserves
a lower bound $c a$ there. Scaling the height by $\lambda^{-1}$
at $(\lambda t,\lambda x)$ gives $e_{\rm in}\simeq a\lambda^{\gamma-1/2}$
and $X_j\gtrsim a^2\lambda^{2\sigma-1}\simeq h^{\rho_*}e_{\rm in}^2$
at $h=d_0/\lambda$. One may decrease $a$ at each frequency.
L23 §3.2 supplies the single-interval logarithm on longer pieces.
Neither example forces the logarithm to accumulate.

In the manuscript's sparse numerical model the preceding entry
at $P=2^{n_{i-1}}$ gives $\lambda\simeq P^a S_{i-1}^{-1/2}$.
For $M<P$ the wave cost alone bounds $d$ by
$C P^{2\sigma}/(\lambda S_{i-1})$. For $M\ge P$ the length
cost gives $C\lambda/P^2$. Both are $O(\lambda^{-\alpha}S_{i-1}^{-\beta})$.
Evaluating the increasing function $d/\log(1+\lambda d)$ at this
upper length costs at most that length times $C/(1+j)$.
Since $S_i/S_{i-1}=64$ and $2^{2\Delta j}\le4$, every admissible
piece passes the scalar test, even for changing cutoffs. Bernstein
costs a bounded ratio $\sqrt{1+j}\,S_i^{\beta/2}2^{-j(1/2+\sigma-\gamma)}$.
The geometric envelope holds by Cauchy–Schwarz on the exact kernel.

If $\log(1/\delta)=O(L)$ then $R=1+n_L\simeq L a^L$.
Relative to the final energy entry the earlier entries cost
$O((a/64^{1-\beta})^{L-i})$ for $i\ge2$ and an extra factor
$O(L)$ for $i=1$. Thus $X\simeq Z_{\rm in}^{r_\sigma}\simeq\delta$,
$H_\gamma^2\simeq\delta^{1-\beta}/R$.
At $\Delta=1/R$ this yields the stated power obstruction.
More generally choose $u_L\to\infty$, $u_L\le\sqrt{La^L}$ and
$\delta=(u_L/(La^L))^{1/\beta}$. Then
$$
 H_\gamma\simeq\Delta^{1/(2\beta)}u_L^{(1-\beta)/(2\beta)},\qquad
 X/H_\gamma^2\simeq u_L .
$$
For a separate strict mass test fix $0<\eta\le1/4$ and
$\delta=3\eta/4$. Then $\eta/2<X\le64\delta/63<\eta$ and
$H_\gamma\simeq_\eta\sqrt\Delta$. This excludes a power below
$1/2$ for a numerical implication improving $\eta$ to $\eta/2$.
Positive gaps here require fixed $\gamma_\sigma<3/4$.

The dense test L25-01 (17) uses $\log(1+n)\simeq\delta^{-r}$
at fixed mass threshold. On the upper half of the index range
the count lower bound overwhelms the additive constant, forcing
$\|R\|_{\ell^z}\gtrsim\delta^{r\beta} n^{1/z-\beta}$ for $0<z<1/\beta$.
The weighted decreasing sequence is $\delta(1+l)^{-1/r}$
through $n$, so the weaker Lorentz sums with second index $v>r$
tend to zero. In (18) the energy ratios from $i\ge1$ decrease by
the power $U(1-\beta)-1>0$ per step backwards. These tests concern
the positive scalar inequalities. None constructs a graph.

At $\sigma=1/2,\gamma=2/3$ the first missing conclusion on the
smooth graph under $E\le\varepsilon$, $\mathcal I(J)\le1$ is
$$
 \sum_{j\ge0}\mu_j\|P_jq\|_{L^2_JL^\infty_x}^2
 \stackrel{?}{\lesssim} H_{2/3}(J)^2 .
$$
The excess sum has the uncontrolled factor $1+j$. The sparse
family rules out removing it by an implication from the scalar
budgets and envelopes alone.

**A sufficient group estimate, unresolved.** At any equality it
would suffice to treat crossings with $h>R^{-8}$, $R=1+j$.
Use the original cuts and form consecutive groups of size
$m=\lceil R h^{1-\beta-\alpha}A_k^\beta\rceil$, leaving one
possible remainder. Test only full groups of size $m>1$ for
$$
 \sum_{I\in\mathcal G}\|\lambda P_jq\|_{L^2_I L^\infty_x}^2
 \stackrel{?}{\lesssim}\lambda^2 R D_j(K)^2 .
$$
For $m=1$ this is L24. Since $m\lesssim R$ and
$N_j\lesssim1+(\lambda h)^\alpha m/R$, such a bound and L24 on
the remainder would give
$X_j\lesssim[\lambda^{-\alpha} R^2+h^\alpha]c_j^2
\lesssim h^\alpha c_j^2$. Short lengths and boundary cutoffs
were already handled. At $\sigma=1/2$ the required group size
is $\lceil(1+j)\mathcal J_k(K)^{2/3}\rceil$. The estimate must
use a single graph evolution across the cuts.

## Versions checked

The first three entries are the card and derivations. L7 and B1
were consulted only for comparison. Project checks are with the
coordinator.

| Source | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L25.md) | (L25.1)–(L25.3) and trace questions | 7AC6EBBE6EA7 |
| [Count](L25-01-count.md) | (1)–(18), angular and concentration tests | 163C7D3C82D2 |
| [Trace](L25-02-trace.md) | (1)–(12), alternate shifts and refinement | C920013ECB4F |
| [Manuscript](../tex/counting.tex) | §§1–6, Lemmas 1–4, sparse test | 4B6C648D4DDB |
| [Notation](../notes/notation.md) | Plane chart and blocks | F19C3033D2F3 |
| [L13](../tex/frame.tex) | Lemma 1 and §3.1 | B24472725A08 |
| [L16](../tex/current.tex) | eq:cur-energy, eq:cur-codazzi | 726E074326D3 |
| [L19](../tex/propagation.tex) | eq:pr-coeff, eq:pr-move, eq:pr-weights, eq:pr-after, eq:pr-env | 38C7D1A39BB5 |
| [L20](../tex/rays.tex) | Lemmas 1–2, eq:ray-lapse | 652A7846F055 |
| [L21](../tex/fixedtime.tex) | eq:ft-defect, eq:ft-sign, Lemma 1 | D1B68587F49D |
| [L22](../tex/error.tex) | eq:err-lift, eq:err-leak, eq:err-wave | 8433DCA10741 |
| [L23](../tex/dispersion.tex) | Lemmas 1–2 and §3.2 | DB6E57711D97 |
| [L24](../tex/transfer.tex) | eq:trf-budget, eq:trf-goal, eq:trf-absorb, eq:trf-slope | CD946C94DD26 |
| [L7](L7-04-result.md) | (1)–(9), comparison | 8BC8E2A85622 |
| [B1](M0.B1-04-result.md) | (1)–(4), comparison | EFA6717DDDEB |
