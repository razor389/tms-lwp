# L39-03 · Physical comparison and weighted reconstruction

26 December 2026 · [Card](L39.md) · [Calculation under review](L39-01-physical.md)
· [Conventions](../notes/notation.md)

**Assessment.** Both estimates in L39-01 (1), the height estimate
and the grouped estimate (8) are supported under the finite
difference assertions of L38-04, including the stated dependence
on the order. The separated trace test in L39-01 §6 detects the
loss in a procedure that applies L38 to each cell separately.
I found no unsupported step in the proposed transfer. Section 6
below identifies the first missing estimate for the unweighted
strengthening.

Take the two constructed L35 solutions with common bounds in
eq:fl-data, finite $s\ge8/3$, $r=\min(s-1,7/4)$, $\gamma=r-1$,
$\rho=r-3/2$, $\Delta=r-5/3$. All tests use original slices,
positive $d\tau,dz$ norms and spatial blocks including zero.
Write $V_*=G^1-G^0$, $W=\phi^1-\phi^0$ and
$x_j^b(U)=2^{bj}\sup\|P_jU\|_2$ on the interval in question
or a single slice. The norms are $X_b=\|x^b\|_2$ and
$Y_b=X_b+\mathbf1_{\Delta=0}\|w x^b\|_6$, $w_j=\sqrt{1+j}$.
Individual data have the L35 weight at equality throughout.
Use one fixed $R=2^{-k}$ depending on $M,q_0,r$ and profiles,
$J=[-R/2,R/2]$. In particular
$$
 \|d_XW\|_{Y_\gamma[J]}\lesssim_{M,q_0,r}\|V_*\|_{Y_\gamma}.
$$
The constants allow this choice of $R$. The estimate restricts
to every smaller slab from zero.

## 1. Independent test before reading the calculation

In $y=z/R$ let $V^\nu=G^\nu(R\,\cdot)$ and $V_0^\nu=P_0V^\nu$.
I split the launches using
$$
 h_i^2=\sum_{\nu=0,1}\|V_0^\nu\|_{H^2(B_8(i))}^2,\qquad
 \sum_i h_i^2\lesssim R^{-3}M^2 .
$$
Indeed $V_0^\nu$ has frequencies at most two and the balls
have bounded overlap. Keep each $h_i$ larger than a small
threshold on its own, taking plane $G^0(Ri)$. Partition the
others into separated sets with small sum of $h_i^2$ per
set and plane zero. The high part must be small for **any**
such partition. The test for this is a bounded map on
$\ell_l^6(\ell_D^2)$ for the slope cutoffs over sets $D$,
before applying the common-plane estimate. At high input
$n\ge1$ the available weighted size is exactly
$$
 w_n x_n^r(V^\nu)=
 R^\rho (w_n/w_{k+n})w_{k+n}x_{k+n}^r(G^\nu).
$$
For low input in a singleton, the centered derivatives and
the high tail in supremum norm cost $O(R^\rho M)$, by
Bernstein or Fourier Cauchy–Schwarz as below. This test
permits infinitely many occupied cells with no condition
on distances between distinct sets.

The linear estimate for evaluation of $V_*$ at a cell center
fails. With zero height use $A\psi(2^j z)$ in the velocity,
$A=\epsilon 2^{-\rho j}$, divided also by $w_j$ at equality,
and $\psi$ compact smooth with $\psi(0)\ne0$. Its $H^r$
cost is $O(A2^{\rho j})$ and the extra trace cost at equality
is $O(w_j A2^{\rho j})$. The ratio of its $Y_\gamma$ norm to
the sample is $O(w_j2^{(\gamma-3/2)j})\to0$. The margin is
uniform for small $\epsilon$. For choosing the plane only,
splitting the Fourier integral of $V_*$ at
$((2M+1)/\|V_*\|_2)^{1/r}$ gives
$$
 \|V_*\|_\infty\lesssim(2M+1)^{3/(2r)}\|V_*\|_2^{\rho/r}
$$
when the denominator is nonzero. If the small tolerance fails,
all asserted input norms dominate a positive lower bound
depending only on the fixed parameters. L35 eq:fl-flow and
eq:fl-equality bound the individual paths in $Y_r[J]$ by
$C(1+R^{-r})M$. The unit gap $r-\gamma=1$ also absorbs
$(1+j)^\alpha$, uniformly for $0\le\alpha\le1/6$.

## 2. Localization, admissibility and infinite sets

L39-01 lines 62–123 use mean subtraction before multiplying
the perturbation height. At one compatible input $V_n=P_nV$
let $A_n$ be a primitive of its spatial part. In the spatial
row the extra term on $B_8(i)$ is
$(\partial_y\eta_i)(A_n-\langle A_n\rangle_i)$.
Poincaré gives its local $L^2$ cost from the spatial slope.
For $n\ge1$ the Fourier primitive also has global $L^2$ cost
$\le 2^{1-n}\|V_n\|_2$. Subtracting each local mean is an
orthogonal projection off constants on that ball.
For the main term at $l<n$, write $V_n=\operatorname{div} B_n$
componentwise with symbol $-\mathrm i\xi/|\xi|^2$ for $B_n$.
Then
$$
 P_l(\eta_i V_n)=
 \operatorname{div} P_l(\eta_i B_n)-P_l((\partial_y\eta_i)B_n).
$$
Sum within each set before estimating the projections.
Disjoint supports there and bounded overlap across sets give
the cost $C(2^l+1)2^{-n}\|V_n\|_2$ in $\ell_D^2L^2$.
For $l>n$ two derivatives before projection cost $C2^{2n}$,
including derivatives on the primitive since $\partial A_n$
is the spatial row. These arguments also give the ball and
diagonal bounds. This reproduces (3) with kernel
$$
 K_b(e)=2^{-(2-b)e_+-(1+b)(-e)_+}.
$$
It has uniformly summable polynomial moments for
$0\le b\le7/4$. For the high tail in (4) sum directly on the
terms $P_nV^\nu$, $n\ge1$, so no idempotence of the smooth
cutoffs is assumed.

In the draft's partition the nonzero-plane criterion uses
$|G^0(Ri)|>\tau_0$. The high tail in supremum costs
$C R^\rho M$ by summing $2^{-\rho n}$, and
$$
 \|\partial_y^m V^\nu_0\|_\infty
 \lesssim R^m M
 \left(\int_{|\xi|\le2/R}|\xi|^{2m-2r}\,d\xi\right)^{1/2}
 \lesssim R^\rho M,\qquad m=1,2 .
$$
Thus $|V^0_0|\ge\tau_0/2$ throughout each such $B_1(i)$
after reducing $R$. Overlap bounds their count as in (5).
For both traces $\|V^\nu_0-p_i\|_{H^2(B_8(i))}\lesssim
R^\rho M+2\tau_0$ by centering and the tolerance. On zero
planes the combined square is precisely $h_i^2$. Choose the
group threshold $\delta$ within both L31 and L38 after the
chart costs, using $\sqrt\Delta$ at strict order and one at
equality. Choose $\tau_0$ next, then $R$ within L35. The
modulo $20$ construction with individual squares at most
$\delta^2/4$ costs at most $20^3+2\delta^{-2}\sum_i h_i^2$
zero-plane sets, including infinite final sets.

For each group the low slope contribution is bounded in
$H^2$ by $C\delta$ and $2-r\ge1/4$ gives the required trace
weight. The high contributions satisfy (4) jointly. For an
infinite set, truncate spatially to a finite list of its
centers. On each fixed input block the above derivative and
primitive estimates have vanishing spatial tails by overlap
and $L^2$ integrability. First cut the frequency tails with
(3), then use this fact on the finite input list. This proves
convergence in both trace sums. The heights converge in
$L^2$ by the same Poincaré estimate, hence in $H^{r+1}$ by
the slopes. Affine terms occur only on singletons and their
large additive constants cancel. This supplies compatible
rough data directly for L31. No spatial support of the
evolved solutions is assumed.

## 3. Physical pullback and comparison

With $p=p_D$, $|p|\lesssim M+1$, $Q_p\ge\min(1,q_0)$ and
$(t,x)=C_p(\sigma,y)$ as in L34 eq:asm-chart,
$\sigma=\tau/R$, one has
$$
 \begin{aligned}
 q(0)&=C_p^{-T}E\circ D_p^{-1},&
 q_{\rm t}(0)&=n_p^{-1}(f_1-\beta_p\cdot\partial_y f_0)
                                       \circ D_p^{-1},\\
 U&=C_p^T q\circ C_p,&
 U_{\rm t}&=(n_p q_{\rm t}+D_p\beta_p\cdot q_{\rm sp})\circ C_p .
 \end{aligned}
$$
The two shift terms cancel at launch. Here $0<c\le n_p\le1$,
$dx=\det D_p\,dy$, $dt=n_p\,d\sigma$ and
$\det C_p=\sqrt{Q_p}$. The transformed test gradient and
Jacobian in the physical divergence integral give
$R^3/\sqrt{Q_p}$ multiplying the weak integral with flux
$C_p Q(P)^{-1/2}m^{-1}P$, $P=p+U$. Before the dilation the
chart density is $\sqrt{Q(P)/Q_p}$. In physical coordinates,
$T=-n\mathbf g^{-1}d\tau$, $\partial_\tau=nT+vw/(1+|w|^2)$,
$n^2=Q(P)/(1+|w|^2)$ and $n\,d\tau\,d\mu_g=\sqrt{Q(P)}\,d\tau\,dz$
for $P=(v,w)$. L31 bounds the perturbation and gives
$Q(P)\ge3Q_p/4$. The norms use the positive coordinate
measures. On a slice $\xi_y=D_p^T\xi_x$ gives finite index
overlap in both directions including zero. The shift preserves
slice norms. Each time supremum uses
$n_p[-1/2,1/2]\subset[-1,1]$ separately. This proves (6)
from L38-04 for the constructed solutions. The cost
$a^{-1}+(2/3-a)^{-1}$ enters once, for $0<a<2/3$ at equality.

Use L35 as the reference for L33 Lemma 7. At equality the
weighted sixth norm bounds the weighted block supremum.
At strict order use $\sup_j w_j2^{-\Delta j}<\infty$.
Multiplication by each compact spatial cutoff is bounded
by the same two-derivative and divergence argument used in
§2. L31 and the fixed chart and dilation give the auxiliary
solution locally in $H^{5/3}$ including the affine part.
Both solutions have the required margin and time traces.
Slope equality at zero on $B_{4R}(Ri)$ therefore propagates
to $B_{4R-|\tau|}(Ri)$, with either sign of $\tau$ and the
allowed one-sided neighborhoods at the faces. The sets
contain the supports of the partition factors for all of $J$.
The constants in the local heights need never agree across
cells. The difference formula in (7) holds before projection.

## 4. Reconstruction, height and the grouped input

For $\Pi_D$ as in (7), $\sum_D|\partial^m\Pi_D(y)|^2\le C_m$
for $m=0,1,2$. At each input $n$, Cauchy–Schwarz in $D$,
then $L^2_y$, then the time supremum, yields the cost
$(\sum_D\sup_\sigma\|P_nU_D\|_2^2)^{1/2}$. The two derivative
and divergence arguments give exactly $K_b(l-n)$, including
high inputs returning to the ball. The divergence inversion
uses individual components and requires no curl condition.
No disjointness is used after projection. For the weighted
term with $N$ groups,
$$
 \|A\|_{\ell_l^6\ell_D^2}\le\|A\|_{\ell_D^2\ell_l^6}
 \le N^{1/3}\|A\|_{\ell_l^6\ell_D^2}.
$$
The first inequality is Minkowski on squares. The second
uses Hölder across groups followed by $\ell_D^2\subset\ell_D^6$.
Apply these on output and input of (6), respectively. The
finite cost in (5) is uniform in the data locations and
higher norms. Pure square norms commute.

The scaled input ball costs $CR^{-3/2}\|V_*\|_2$. Output
indices $j>k$ carry $R^{3/2-b}$ times the scaled block at
$j-k$, with $w_j/w_{j-k}\le w_k$. At $j\le k$ the cost per
block is $C2^{bj}R^{3/2}\sup_\sigma\|U\|_2$ for the scaled
sum $U$. This last supremum is bounded by $C X_b$ by
Plancherel and finite overlap. There are only $k+1$ low
outputs at the fixed radius. There is no additional
singularity as $a\downarrow0$. For $W$ itself, integrate the
physical velocity from zero on the ball, at cost
$\|P_0W(0)\|_2+(R/2)\sup_J\|P_0\partial_\tau W\|_2$.
For $j\ge1$ the lower Fourier radius gives
$2^j x_j^b(W)\le2x_j^b(\partial_zW)$. This proves the
height statement with its separate low datum.

For (8), on $B_m^*=\{j:2^m\le1+j<2^{m+1}\}$, Hölder gives
$\|x^\gamma\|_{\ell^2(B_m^*)}\le2^{m/3}\|x^\gamma\|_{\ell^6(B_m^*)}$.
Thus $G_\alpha$ controls $H^\gamma$ uniformly. Translation
by $h$ on block indices, extended by zero outside the range,
changes $m$ by at most $1+\log_2(1+|h|)$. The ratio of the
weights $2^{(\alpha+1/3)m}$ costs at most
$(2+2|h|)^{1/2}$. Sum by triangle in each receiving sixth norm,
then Young over $m$. The extra factor is at most
$C(1+\log(1+|h|))$. This applies to (3), finite chart overlap
and fixed dilation. Commute the squares in $D,m$, using the
$N^{1/3}$ bound within each $B_m^*$. The output kernel in
(7) only incurs $(1+|l-n|)^\alpha$. Hence the sole order
loss is $(1/6-\alpha)^{-1/3}$ from L38-03 §5 (A), as
incorporated in L38-04.

## 5. Concentration and sharpness checks

In L39-01 lines 322–358 the disjoint bumps at frequencies
$j_m=2k+4m$ have weighted $\gamma$ size $O(t_N)$ per bump
and weighted $r$ size $O(2^{j_m}t_N)$ with exponentially
summable tails in the index. The global sixth sums cost
$Ct_N N^{1/6}$ and $C t_N 2^{j_N}$ respectively, and
$w^{-1}\in\ell^3$ controls the ordinary squares. Thus
$t_N=\epsilon 2^{-j_N}$ keeps the upper bound and margin.
The local block $j_m-k$ has cost at least $c_Rt_N$ since the
annular symbol is nonzero on an open set and the compact
bump has nonzero transform there somewhere. The separate
cell square costs at least $c_Rt_N\sqrt N$. For separate
comparisons in every cell the first false line would be
$$
 \left(\sum_i\|\mathcal L_{\{i\}}(V_*(R\,\cdot))\|_{Y_\gamma}^2
 \right)^{1/2}\lesssim_R\|V_*\|_{Y_\gamma}.
$$
The ratio grows by at least $c_RN^{1/3}$. Here $N$ counts
the test cells. The number of groups in (5) remains bounded.
For simultaneous equal frequencies, disjointness before
projection gives the upper $\sqrt N$ cost. On fixed multiples
of the scaled ball at each center, the projected cross terms
relative to the amplitude are bounded by
$C_A2^{-A(j-k)}\sum_{n\ne0}|n|^{-A}$ for $A>1$. The lower
cost is then comparable for sufficiently large $j-k$.
These are compatible trace tests. They explain the need to
group before applying the nonlinear estimate.

The auxiliary flat check in lines 360–382 has the stated
normalization. For either sign the radial derivative factor
is $\pm\mathrm i\lambda'$ and the squared radial weight
$(\lambda')^6 d\lambda'\,d\omega$ is bounded by
$C\lambda^2|\xi|^2 d\xi$ on the shell. Angular Cauchy–Schwarz
gains $\vartheta$ and triangle over $O(\vartheta^{-2})$
disjoint caps consumes this gain. With $L=bL'$ the squared
coarea factor is $nb\,b^{-2}=n/b$. This check makes no
variable-coefficient operator assumption.

**Additional physical test.** One can check the upper limit
of (8) using only finite differences. Take plane zero, a
small fixed spatial tilt $c>0$ and $v_c=(1+c^2)^{-1/2}$.
Use the local height $cz_1+f(z_1-v_c\tau)$ with $f(0)=0$,
$f'=\sum_{j\in\mathcal J}d_j2^{-rj}\cos(2^j\,\cdot)$ and
$d_j>0$ on finite sets of positive indices separated by four. As in
L35 eq:fl-tilt, $Q=(1+c^2)(1+cf'/(1+c^2))^2$ and the
Hessian is the square of a null covector times $f''$.
Cut the full height and velocity traces off with a fixed
smooth profile equal to one on $B_4$ and supported in $B_5$.
Take $\|d\|_2+\mathbf1_{\Delta=0}\|wd\|_6\le2\epsilon$.
Fourier translation as in L38-02 §3 gives $A_r\lesssim c+\epsilon$
and a uniform margin. Choose $c,\epsilon$ within the L31 and
L38 thresholds with room. The L31 and L35 solutions agree
on $J$ by uniqueness, and L33 identifies the explicit waves
on $B_3$ for either sign of time.

At fixed $0<|\tau_*|\le R/2$, change $c$ by $h$ with
$0<|h|2^{\max\mathcal J}\le c_*$ small. In the spatial
slope quotient the symbol of $P_j$ at $j\in\mathcal J$ is
one at $\pm2^j(1,0,0)$ and zero on all other model modes.
The retained difference of cosines divided by $h$ and multiplied
by $d_j2^{-rj}$ has $L^2(B_1)$ norm at least
$c_{\tau_*,c}d_j2^{-\gamma j}$ for large $j$, by
$v_c'=-c(1+c^2)^{-3/2}$ and averaging the squared sine.
The replacement error is $O_A(2^{-Aj})$ for every $A$ by
kernel tails, uniformly in $h$. Indeed the full quotient is
bounded in $L^2$ by exhaustion in L35 eq:fl-balls, and the
explicit quotient is bounded pointwise by
$C(1+\sum_j d_j2^{-\gamma j})$ for all spatial points.

To keep the velocity trace fixed, compare the second solution
with the launch deleting just its velocity change. The cost
in the **quotient** in $Y_\gamma[J]$ is
$C\epsilon 2^{-\min\mathcal J}$ by L38-04 (1) at plane zero,
since the removed trace divided by $h$ is a bounded multiple
of the cutoff $f'$ and $r-\gamma=1$. The common low direction
is now a fixed compact smooth height with zero velocity.
One index and $|h|\simeq2^{-j}$ force the lower ratio
$c_{\tau_*,c}d_j2^{(b-\gamma)j}$ at output $H^b$ for
$b>\gamma$, with $d_j=\epsilon$ at strict order or
$\epsilon/w_j$ at equality.

At equality take $\mathcal J=[J_0,J_0^2]\cap4\mathbb N$,
$D=\sum_{\mathcal J}(1+j)^{-1}\simeq\log J_0$ and
$d_j=\epsilon D^{-1/6}(1+j)^{-2/3}$. Then $\|wd\|_6=\epsilon$
and $\|d\|_2\le\epsilon$ for large $J_0$. On these outputs,
the velocity correction in $X_{\gamma,\alpha}$ costs at
most $C\epsilon 2^{-J_0}D^{1/3}$ by Hölder for $\alpha\le1/6$.
The main quotient costs at least
$c_{\tau_*,c}\epsilon D^{1/3}(1+J_0^2)^{-(1/6-\alpha)}$.
The projection tails are negligible after this summation.
This diverges at $1/6$, and $J_0=\lceil\exp(1/(1/6-\alpha))\rceil$
forces the order loss in (8) near $1/6$. The fixed initial
direction has bounded $G_\alpha$ uniformly. These examples use
only the lower orders for uniform background control.

## 6. Remaining question

At $\Delta=0$, replacing the second line of (1) by the same
bound at $a=2/3$ would first need, in place of (6),
$$
 \|q_D^1-q_D^0\|_{X_{2/3}([-1,1])}
 \lesssim\|q_D^1(0)-q_D^0(0)\|_{H^{2/3}}
$$
uniformly on the same weighted L31 backgrounds. The exponent
gap in the high-output kernel of L38-02b lines 517–543 then
vanishes. Neither a limit in $a$ nor $G_0$ in (8) supplies
this line. A sufficient test is the signed remainder bound
in L38-04 (3) on each half. The physical multipliers here
would allow the unweighted transfer if that comparison were
available. The other separate question concerns fractional
restriction norms on arbitrary shrinking balls. Only equality
on cones entered this reconstruction, with L35 providing
quantitative $L^2$ comparison. The estimate uses $\gamma=3/4$
for $s>11/4$.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L39.md) | (L39.1), steps 1–3 | BB7328C85D19 |
| [Draft](L39-01-physical.md) | Lines 6–394, (1)–(8) | 6A88ABE208D0 |
| [Notation](../notes/notation.md) | Charts, signs, blocks | F19C3033D2F3 |
| [Completion](../tex/completion.tex) | Lemma 1, eq:lim-chart, eq:lim-flux, eq:lim-small, eq:lim-regularity | 7E3A111AEA50 |
| [Cones](../tex/local.tex) | §§1–2, Lemmas 1 and 7 | 3336B178A42D |
| [Assembly](../tex/assembly.tex) | §§2–5, eq:asm-disjoint, eq:asm-chart, eq:asm-pull, eq:asm-out | A0A8C1491A0F |
| [Flow](../tex/flow.tex) | Lemma 1, eq:fl-data through eq:fl-balls, eq:fl-height, §6.2 | 7D2DE3FFE08C |
| [Overview](../tex/overview.tex) | §1, eq:ov-geometry, Theorem 1 | 8081BFC7CF03 |
| [One plane](L38-04-result.md) | (1), grouped estimate and (3) | 4306F178054A |
| [Normal estimate](L38-02b-normal.md) | Lines 517–543 | AAE96CADC374 |
| [Grouped comparison](L38-03-audit.md) | §5 (A)–(B), §6 | 1FF5A6107DF6 |
| [Tests](L38-02-sharp.md) | §§1–5, (5)–(9), (12) | 4EEE747F0B66 |
| [Sharpness audit](L38-03a-sharp.md) | §§1–3 | 701697668BEF |
