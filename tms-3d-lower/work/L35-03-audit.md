# L35-03 · Independent review of physical comparison and continuation

26 December 2026 · [Card](L35.md) · [Calculation](L35-02-balls.md)
· [Manuscript](../tex/flow.tex)

**Verdict.** I find (L35.3) and (L35.4) supported, including
weighted equality. Both proofs of (7) in L35-02 and the two
cutoff launches in the manuscript work. The compact continuity,
fixed lower order persistence and time interval assertions of
L35-02 §§5–6 and manuscript Lemma 1 are supported. I derived
the near and far plane estimates and checked the lower order
restart before reading L35-02. The inputs below are the reviewed
local modules and elementary estimates. The final question of
manuscript §8 remains open.

## 1. Traces, constants and cone speed

Work in $X=(\tau,z)$ with $P=d_X\phi=(v,w)$, $Q=1+|w|^2-v^2$,
$\mathbf g=m+P\otimes P$, $H=\mathbf g^{-1}$. Use positive
component norms in $d\tau,dz$. Let $a=s-1\ge5/3$ be finite,
$r=\min(a,7/4)$, $\Delta=r-5/3$, $\rho=r-3/2$. Take real
$H^{a+1}\times H^a$ data with $G=(\phi_1,\partial_z\phi_0)$,
$Q(G)\ge q_0>0$, $A_r(G)\le M$. In $A_r$ use $H^r$ and
add $Z$ at equality, as in eq:fl-data. Use eq:fl-norms and
eq:fl-mass, with $\mu_j=2^j$, $w_j=\sqrt{1+j}$, $j\ge0$.
In particular the
weighted comparison of unequal traces uses two admissible
inputs. The constructed graph has $Q\ge3q_0/4$ by L34.

Write $\eta_r=\Delta^{3/4}$ and $\varepsilon_r=\sqrt\Delta$
for $\Delta>0$ and take both to be one at equality. The
manuscript's $\epsilon_r$ is $\eta_r$. Take any dyadic
$R\le1/2$ with $C_0 R^\rho(M+1)\le c_0\eta_r$ and
$J=[-R/2,R/2]$. By L34 Lemmas 2–3, L31 Lemmas 1–2 and
the chart in eq:fl-chart, the physical cell perturbations
on $|\sigma|\le1/2$ have $A_r$ and supremum norm bounded by
$C c_0\eta_r$. Reduce $c_0$ once for all launch allowances.
The constants use only the bounded plane family and profiles,
uniformly for $5/3\le r\le7/4$. There is no power loss from
$\eta_r\le\varepsilon_r$. For elapsed unit time $s'$ the chart
uses $(n_p s',D_p(y+\beta_p s'))$, $0<c\le n_p\le1$ and
$dx=\det D_p\,dy$. The velocity is the increasing-time
derivative in either time direction. The shift contributes
$D_p\beta_p\cdot\partial_x$ to the physical time derivative.

For $W=\phi^1-\phi^0$ the smooth current in L35-02 §1
uses graph zero, $T=-nH\,d\tau$, $n^2=Q/(1+|w|^2)$ and
$\beta_{\rm sh}=vw/(1+|w|^2)$. On the side with
$r_*=|z-z_*|$, $\omega=\partial_z r_*$ and time sign
$\epsilon=\pm1$, put $\mathfrak a=d\tau+\epsilon\,dr_*$.
Direct inversion gives
$$
 \mathfrak a(T)=\frac{1-\epsilon\beta_{\rm sh}\cdot\omega}{n}>0,
 \qquad
 \mathfrak a(T)^2-|\nabla r_*|_g^2=-H(\mathfrak a,\mathfrak a)
   =Q^{-1}(v-\epsilon w\cdot\omega)^2.
$$
Thus L30 eq:ball-side is nonnegative with measure
$\sqrt Q\,dS_z\,dh$ for elapsed time $h$ and Euclidean
spatial area $dS_z$. At equality only the derivative along
$T-\epsilon\nabla r_*/|\nabla r_*|_g$ and section derivatives
enter. The face measure for $S(T,T)$ is $d\mu_g$.

The first unsupported step of an absolute bulk argument would
be uniform control of $\|\partial_XP\|_{L^1_\tau L^\infty_z}$
by the displayed slice and mass bounds. The cap cost
$\lambda^{5/2}\theta$ in L35-02 follows from the volume
$O(\lambda^3\theta^2)$ and a derivative. Summing absolute
values over $O(\theta^{-2})$ caps removes the angular factor.
For a norm test use a fixed time slab and
$\phi=\lambda^{-3/2}\psi(\lambda z)$, $\lambda=2^j$, with
real nonzero annular Schwartz $\psi$. Then
$\|P\|_{X_r}\lesssim\lambda^{r-2}$, $Z_J(P)\lesssim
w_j\lambda^{-1/3}$ and $\mathcal I(P,K)\lesssim |K|$,
but the spatial Hessian supremum grows like $\lambda^{1/2}$.
This tests just the norm implication. For the actual equation
use L31 eq:lim-balls for estimates and L33 Lemma 7 for equality.

## 2. Arbitrary intersections

Take $\sigma,\tau\in J$, $0<d=|\tau-\sigma|<L$ and any
$B_L(z_*)$. Scale time and space by $R$ and divide the height
by $R$ at each lattice center. The slopes are unchanged.
Let $e=d/R\le1$ and denote the scaled balls by $B,B^-$,
of radii $L/R,L/R-e$. For the manuscript take the output
cell $B_2(0)$, cutoff equal to one on $B_3(0)$ and supported
in $B_c(0)$ with $c=13/4$. For L35-02 these three radii
are $1,5/2,3$. In both cases the original patch extends
through $B_c(0)$ since $4-|\tau|/R\ge7/2$ throughout $J$.

For every cell meeting the output, $\Omega=B\cap B_c(0)$
is convex and has positive volume. If $H_*$ is the difference
of the two unit heights at the input, the variance identity
and Cauchy–Schwarz on each chord give
$$
 \|H_*-\langle H_*\rangle_\Omega\|_{L^2(\Omega)}^2
 \le (\operatorname{diam}\Omega)^2
       \int_0^{1/2}(1-t)^{-3}dt\,
       \|\partial_y H_*\|_{L^2(\Omega)}^2
 \le 6c^2\|\partial_y H_*\|_{L^2(\Omega)}^2 .                 \tag{A}
$$
Indeed exchange the endpoints on half the chord, canceling
the factor $1/2$ in the variance. Changing $x$ to
$(1-t)x+ty$ costs $(1-t)^{-3}$, and integration in $y$
cancels the volume divisor. The integral is $3/2$, giving
$54$ in L35-02 (3). This works for arbitrarily small cuts.
By contrast, finitely many strictly interior balls of radii
larger than $d$ can have only finitely many tangencies after
contraction. Bounded overlap forces finiteness by volume.
Thus that proposed covering misses part of the target.

My separate comparison uses a threshold $\delta=c_1\eta_r$.
Choose $c_1$ small relative to L31 and the cutoff, then
$c_0$ small relative to $c_1$. If $|p^1-p^0|\ge\delta$,
each perturbation has size at most $\delta/4$, so inclusion
of the output cut in $\Omega$ gives constant three. Otherwise
subtract $p^0$ from both full slopes, localize the velocities
and localize each height after subtracting its own mean on
$\Omega$. On $B_c$ the absolute centered height is at most
$2c$ times the spatial gradient supremum. Its product with a
cutoff derivative thus costs $C(\delta+C c_0\eta_r)$ in $H^2$
using the local $H^1$ norm of the gradient. This controls
$A_r$. For multiplication of the slope itself, input $l$
to output $j$ costs, after weighting,
$$
 2^{-(2-r)(j-l)_+-r(l-j)_+}.
$$
Use two derivatives for $j>l$ and $L^2$ otherwise, including
the ball. Multiplication by $w_j/w_l\le\sqrt{1+|j-l|}$
preserves summability. Both launches fit L31 at order $r$.

The difference on **all of $B$** at launch now costs only
the original slope difference on $\Omega$ by (A), since the
new slopes have the same exterior plane. L31 compares on
$B^-$ for either sign. L33 identifies each auxiliary slope
on $B_{3-e}(0)\supseteq B_2(0)$ in the manuscript, including
$e=1$. The cutoff heights can differ from the originals by
constants there. The one-increment variant in L35-02 works
with the same bounds and $B_{5/2-e}(0)\supset B_1(0)$.
These restarts use unit physical time, with $L/R>e$ even
for $L<R$.

**Check of the interpolation in L35-02 (5)–(7).**
For $\alpha=v/\sqrt{1+|w|^2}$ one has
$Q=(1-\alpha^2)(1+|w|^2)$. Linear interpolation of
$(\alpha,w)$ between planes gives $|p_t|\le\sqrt{1+2A_1^2}$
and $Q_{p_t}\ge q_0/(1+A_1^2)$. In contrast the raw segment
between $(2,\pm2,0,0)$ passes through $Q=-3$. Both endpoint
slopes are realized on a ball by cutting the velocities to
zero before cutting the affine heights, as in §4 there.
Choose the launch constants for the enlarged family first.
For the interpolated full velocity $v_t$,
$$
 \partial_t v_t=(\alpha_1-\alpha_0)\sqrt{1+|w_t|^2}
       +\alpha_t\frac{w_t\cdot(w_1-w_0)}{\sqrt{1+|w_t|^2}} .
$$
It costs $C|D|$ pointwise for the actual slope difference $D$.
The maps for velocity and its parameter derivative are smooth
on bounded sets. Telescoping at the planes plus truncated
perturbations puts one input block in $L^2$, with at most
$C2^{2l}$ for two spatial derivatives by kernel bounds.
The same convolution as above proves (5). The spatial row
is linear, so (A) gives the $L^2(B)$ cost in (6) while
the global $A_r$ cost is $C/m$. Taking $m$ large enough
allows every modified launch. All comparisons start at the
same face and the sum of their factors $1/m$ is one.

In either proof the norms on both faces acquire $R^{3/2}$.
Square and sum using the output cover and bounded input
overlap. Integrate the velocity difference on the fixed
final ball using the estimate at intermediate times.
This proves (L35.3), with $d=0$ immediate. For an affine
pair with nonzero slope difference the ratio is
$((L-d)/L)^{3/2}$ and the height increment has
size $d|\Delta v|$. To test the speed, the wave
$c(z_1+\epsilon\tau)+\delta f(z_1+\epsilon\tau)$ has
$Q=1$ and zero divergence. Cut the initial height and
velocity off outside $B_3$, taking $c$ small and then
$\delta$ small for the fixed profile and common bounds.
L33 identifies the graph on $B_{3-d}$ at $\epsilon d$.
For $0\le v_*<1$ and a nonzero smooth bump supported in
$(1,1+(1-v_*)d)$, the initial difference from the cut
plane vanishes on $B_1$, while the wave and its slope
enter $B_{1-v_*d}$ on sets of positive measure. Here
$0<d<R/2$ is fixed before choosing the bump.

## 3. One common radius and the higher norms

In manuscript §2 the initial size $c_*\eta_r/C_*^2$
pays for a launch from $U(s)$ and a further restart.
The solved coefficients have denominator $1+|w|^2$,
so the coefficient difference is Lipschitz on bounded
sets even between separated planes. The three curl rows
cancel. L29 eq:cmp-tail at order one with integer two
has exponents $2,4$, giving the $H^1$ cost in eq:fl-defect.
The $C^1 L^2$ paths then justify eq:fl-increment by comparison
toward a single target, also for steps away from it. The
strict upper right derivative argument applies in elapsed
time. The revised reference to L32 §6 is correct. For an
independent route in L35-02 §5, exhaustion in (L35.3)
already gives the global low frequency comparison.

At any fixed $b\ge r$ with $G\in H^b$, apply L29 to
contractive smooth approximations at the original lower
threshold. With integer $N>b$ the exponents for squared
slope blocks are $2(N-b),2(1+b)$. For the unsquared time
row they are $N+1-b,b-1$ by L31 eq:lim-time. All are positive.
This gives the tails by splitting the inputs at half the
output threshold. Index overlap holds in both directions of
the chart, including the ball, and translation at each time
preserves the slice norm. In L34 eq:asm-out the factor on the
derivative is $R^{-1}R^{3/2-(b-1)}=R^{3/2-b}$. Estimate the
two lists in eq:fl-sum separately on omitted cells. Partition
derivatives cancel only in the full sum. The height ball uses
the initial height and integration of the velocity. The
remaining blocks use spatial inversion. No change of the
smallness hypothesis to one at order $\min(b,7/4)$ occurs.

For the normalized observations fix positive length closed
intervals of length at most one. At $5/3<b<2$, with $C'_j$
from eq:fl-higher, the squared envelope in L31 eq:lim-block
times $\mu_j^{-(2r-3)}$ is bounded by
$\mu_j^{-(2b-3)}(C'_j)^2$, since both unweighted factors
are $\mu_j$ times a squared sum. L25 Lemma 1 uses the original
mass bound on each half and includes both signs in the
observation. With $y=\mu_j h$, division by $F_b(h)$ costs
$$
 y^{-(2b-3)}(1+y^{1/3})\log(1+y).
$$
It is bounded by $C_b$ at both ends. The kernel exponents
for $C'_j$ are $2-b,b-1$. At $b\ge2$ use Bernstein on
the order two square sum instead. At $b=5/3$ in eq:fl-weight
the first coefficient is summable uniformly about
$j=\log_2(1/h)$ and the second uses
$h^{2/9}(1+\log_2(1/h))\lesssim1$. Thus the $\ell^6$
tails of $w_j C_j$ suffice. These bounds pass on fixed
blocks first and then by monotone sums, uniformly for all
intervals. Splitting at zero costs at most two half bounds.

For omitted cells retain the cell square sum inside the
weighted frequency norm in eq:fl-lists. At fixed $R=2^{-k}$
the bounds on data differences in L34 Lemma 2 make the
tails in $\mathcal A_b,B_k,T_6$ uniformly small along a
convergent sequence. In eq:fl-space-time at equality use
$1+k+\log_2(R/d)=1+\log_2(1/d)$ and $d/F_b(d)\lesssim1$.
On a finite list the time Jacobian is $n_p^{-1}$ on squared
observations, with $F_b(n_p h)\le F_b(h)$. The cost
$F_{5/3}(d/R)/F_{5/3}(d)\le R^{-1/3}(1+k)$ is fixed.
The synthesis kernel at order $1/2$ is summable. The high
outputs therefore have uniform normalized tails. For
finitely many outputs the cost on differences is bounded by
$C_j d/F_b(d)$ times the squared uniform $L^2$ distance.
This verifies (L35.2) including time translations on common
subintervals. With only ordinary convergence and bounded
$Z$ at equality the unweighted energy argument on the common
slab still applies. The pulse in §6.1 has ordinary slope
size $O(\delta/w_j)$ but normalized mass bounded below by
$c\delta^2$ at $d\simeq2^{-j}$, so the stronger conclusion
would fail.

**Uniformity test.** In §6.2, $v'_c=-c(1+c^2)^{-3/2}$
gives a nonzero limiting phase shift at fixed positive time
for $c'=c+2^{-j}$. The cutoff data differences tend to zero.
On $B_1$ the exterior error of the projection is rapidly
decaying because the exact formulas agree with each
corresponding graph on $B_2$ and the slopes are uniformly
bounded. The lower bound $c_d\delta_j 2^{-aj}$ refutes
uniform continuity of the state map in the stated topology.
The earlier abstract could have suggested the same conclusion
for the interval norm alone. For $b>2$ the opposite follows
on bounded data sets with common margin and local slab.
Indeed Bernstein after division by $|K|$ and (L35.3) give
$$
 \mathcal M_b(P^1-P^0;J)^2\lesssim
   2^{4N}\|G^1-G^0\|_2^2+
   2^{-2(b-2)N}\sum_{\nu=0}^1\|P^\nu\|_{X_b(J)}^2 .
$$
Use the first term on $j<N$, including the ball, and the
second on $j\ge N$. This verifies the distinction made in
the revised abstract and eq:fl-split.

## 4. Compact intervals and termination of a branch

L33 Lemma 1 supplies canonical traces up to included faces
for the distributional competitor with a locally positive
margin and locally essentially bounded $H^{5/3}$ slopes.
The constructed solution supplies the local weighted block
supremum in Lemma 7 by the strict power gap or $Z_J$ and
compact multiplication. Equal slope traces propagate on
every common cone and the height trace fixes the constant.
This proves uniqueness in the larger class. The maximal
interval here refers to the flow in the global data topology.
For initial data $D$ and state map $\mathcal S_\sigma$,
uniqueness and time translation in both directions give
$$
 I_{\mathcal S_\sigma D}=I_D-\sigma,\qquad
 \mathcal S_h(\mathcal S_\sigma D)=\mathcal S_{\sigma+h}D
 \quad(\sigma,\sigma+h\in I_D).
$$
Each inclusion follows by translating one flow and gluing
on the overlap. The flux traces match because $P$ does.

On the compact hull of the test interval and zero the lower
norm is bounded and the infimum of $Q$ has positive minimum
by continuity into $C_0$ of the slope and into $Z$ at equality.
Take strictly larger bounds and one radius for a finite mesh
with step $<R/2$ in each direction. Continuity at successive
faces gives nearby existence and convergence on every piece.
For $X_b,Z_J$ bound the union by the sum of the piece norms
after taking the block suprema. For $\mathcal M_b^2$ sum
the piece masses and use $F_b(d_i)\le F_b(d)$ on each
nonempty subinterval. This is valid also when the compact
interval is long since the test lengths obey $d\le1$.
Taking a slightly larger compact hull gives openness of
the flow domain and joint state continuity.

For higher data the same mesh carries the higher bounds of
§3. In reverse $H^b$ for $b>5/3$ controls $Z$ by the factor
$w_j2^{-(b-5/3)j}$. Hence uniqueness and restriction to
arbitrary compact subintervals give equality of the maximal
intervals even when the lower solution is weighted. All
Sobolev orders imply spacetime smoothness by the solved
equation. For smooth data with finite norms only at the
given order, the further local smoothness argument in
L35-02 works by L27 on each compactly cut trace and finite
restarts. It supplies no global higher bound.

Finally failure of (L35.4) at a finite endpoint gives a
sequence approaching it with $A_r$ bounded and $\inf Q$
bounded away from zero. The same radius works at every
sequence point. One point within $R/2$ suffices to extend
across the endpoint. The actual state there has finite
height ball and higher norms, with no uniform bound needed.
This proves the limit in both directions.

For the unrestricted endpoint the first invalid norm
replacement in this argument would be $Z(V)\lesssim
\|V\|_{H^{5/3}}$. A single annular velocity with unit
$H^{5/3}$ norm costs order $w_j$ in $Z$. This leaves
the separate unweighted graph estimate in §8,
$$
 \mathcal I(q,K)\ \stackrel{?}{\lesssim}\,
 |K|^{1/3}\|q(0)\|_{H^{5/3}}^2 ,
$$
unresolved. The logarithmic pulse test does not disprove it.

## Versions checked

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L35.md) | (L35.1)–(L35.4) | F004FA6B44B4 |
| [Conventions](../notes/notation.md) | Physical slopes, chart and blocks | F19C3033D2F3 |
| [L25](../tex/counting.tex) | Lemmas 1–2, eq:cnt-opt, eq:cnt-block, final question | 4B6C648D4DDB |
| [L27](../tex/construction.tex) | Lemma 4, eq:sm-common | CF0679C22C1B |
| [L29](../tex/comparison.tex) | Lemma 3, eq:cmp-tail, eq:cmp-uniform | 55FF8359763C |
| [L30](../tex/balls.tex) | Lemmas 1 and 3, eq:ball-face through eq:ball-local, §5.1 | 349BA2C1F077 |
| [L31](../tex/completion.tex) | Lemmas 1–3, eq:lim-time, eq:lim-tail, eq:lim-balls, §5 | 7E3A111AEA50 |
| [L32](../tex/uniqueness.tex) | §6, eq:path-increment | 6963A4D21C4D |
| [L33](../tex/local.tex) | Lemmas 1, 4 and 7, eq:loc-solved | 3336B178A42D |
| [L34](../tex/assembly.tex) | Lemmas 1–4, eq:asm-tail, eq:asm-interval, eq:asm-logcell, §7.2 | A0A8C1491A0F |
| [Physical comparison](L35-02-balls.md) | §§1–6, (1)–(12) and tests | 0319D7B9D55E |
| [Flow](../tex/flow.tex) | Revised §§1–8, Lemmas 1–3, eq:fl-thin, eq:fl-split, eq:fl-restart | 7D2DE3FFE08C |
