# L31-01 · Uniform tails on all time intervals

26 December 2026 · [Card](L31.md) · [Conventions](../notes/notation.md)

**Conclusion.** (L31.1) holds. In the squared estimate the excess
count contributes $h^{(1-\vartheta)/3}$ before any strict gain.
The constant count permits a sharp logarithmic improvement on the
weighted ball. At orders above $7/4$ a bound on the top norm changes
the optimal time power. Section 5 tests the weaker whole-half argument.

## 1. Data and first estimates

Use the chart of [L27](../tex/construction.tex) on the original slices,
$y=C_pX=(n_p\tau,D_p(z+\beta_p\tau))=(t,x)$, $|p|\le A_1$,
$Q_p=1+m^{-1}(p,p)\ge q_1>0$. For
$\phi=c_0+p\cdot X+F(C_pX)$ put $q=dF$ and $P=p+C_p^Tq$.
All space and time norms use $dx,dt$ and positive component squares.
Fix $p$ and real finite $a\ge5/3$. Write
$$
 r=\min(a,7/4),\qquad \gamma=r-1,\qquad \Delta=\gamma-2/3,
 \qquad \vartheta=2r-3=1/3+2\Delta .
$$
Take smooth compatible traces $v=(F_1,\partial_x F_0)\in H^\infty$,
$e=\|v\|_{H^r}$. Assume $e\le c\sqrt{\Delta}$ for $\Delta>0$,
or $e+Z(v)\le c$ for $\Delta=0$, with $Z$ as on the card. Use
$H^a$ convergence, adding convergence in $Z$ at equality. Choose
one $c$ for L25, L27, L29 and the fixed Fourier smallness in §3.
Constants allow the plane bounds and fixed profiles, with order
dependence indicated. The choice of $c$ is independent of $a$.

L27 gives exact smooth graphs on $I=[-1,1]$, $Q(P)\ge3Q_p/4$.
For a closed $K$ of length $h>0$ in either half $H$ let
$$
 X_j(K)=\mu_j\|P_j q\|_{L^2_K L^\infty_x}^2,\quad
 X(K)=\sum_{j\ge0}X_j(K),\quad U(K)=h^{-\vartheta}X(K).
$$
Write $X_j(w,K)$ when the field differs from $q$. The argument $K$
distinguishes these masses from the slope norms $X_b$ of the card.
Use $\mu_j=2^j$ and the card's spatial cutoffs including $P_0$.
Mixed Hölder in time and Bernstein first give
$$
 X_j(K)\lesssim h\mu_j^4\sup_I\|P_jq\|_2^2.
 \tag{1}
$$
The multiplier against the squared $X_r$ block in $h^{-\vartheta}X_j$
is $(\mu_j h)^{1-\vartheta}$, unbounded above the time scale.
With the unitary spatial transform, a cap of aperture $\delta\le1$
in the annulus has volume $O(\mu_j^3\delta^2)$ from
$d\xi=\rho^2d\rho\,d\omega$. Thus inversion costs
$C\mu_j^{3/2}\delta$ per cap against its Fourier $L^2$ norm.
On $O(\delta^{-2})$ caps, triangle and Cauchy–Schwarz cost
$C\delta^{-1}$ against the square sum controlled by bounded overlap.
This gives (1), including the fixed volume ball separately.
The estimate holds for either oscillatory sign. We use no characteristic
flux or new wave representation here. L25 already counts the two
signs, angular sum and leakage for the projected **output**.

For every such $K$, [L27, Lemma 4](../tex/construction.tex) gives
$$
 U(K)\lesssim
 e^2+
 \begin{cases}
 \Delta^{-3}h^{1+6\Delta-\vartheta}e^6 &\Delta>0,\\
 h^{1-\vartheta} Z(v)^6 &\Delta=0 .
 \end{cases}
 \tag{2}
$$
In particular $U(K)\le C(c^2+c^6)$ and $X(H)\le1$. The
strict coefficient relative to $e^2$ is controlled uniformly
for $e\lesssim\Delta^{3/4}$. At the allowed larger threshold
we retain (2) with its gap cost.

## 2. Tails before absorption

Put $A_l=\mu_l^r\|P_lv\|_2$ and define
$$
 C_j^2=\sum_{l\ge0}2^{-|j-l|/4}A_l^2,\qquad
 g_\vartheta(y)=y^{-\vartheta}\log(1+y).
$$
In [L25](../tex/counting.tex) take $\sigma=1/2$, $\beta=2/3$,
$\alpha=1/3$, $\rho_*=\vartheta$ and the initial face zero
on each half. With the full derivative row in
$b_l(K)=\mu_l\sup_K\|P_lq\|_2+
\sum_{\alpha=0}^3\sup_K\|\partial_\alpha P_lq\|_2$, use
$$
 c_j(K)=\mu_j^\gamma\sum_l\min(1,\mu_l/\mu_j)b_l(K)
 \le c_j(H)\lesssim C_j.
$$
The last step uses L25 eq:cnt-prop after the smallness improvement,
without restarting on $K$. In particular the same envelope bounds
$\mu_j^r\sup_H\|P_jq\|_2$ and
$\mu_j^\gamma\sup_H\|\partial_{t,x}P_jq\|_2$ separately.

For $j\ge1$ L25 eq:cnt-opt and eq:cnt-block give simultaneous bounds
$$
 X_j(K)\lesssim \mu_j^{-\vartheta}c_j(K)^2
 N_j\log(1+\mu_j h/N_j),\qquad
 1\le N_j\lesssim 1+\mu_j^{1/3}R_j,\qquad
 \|R\|_{3/2}\lesssim h^{1/3}X(K)^{2/3}.
$$
Here and below norms on sequences are counting norms. For any
output set $E\subseteq\mathbb N_0$, the constant count after division
by $h^\vartheta$ costs $\sum_{j\in E} g_\vartheta(\mu_j h)C_j^2$.
This includes the ball by (1) and $g_\vartheta(h)\simeq h^{1-\vartheta}$.
The excess costs
$$
 h^{-\vartheta}\sum_{j\in E,\ j\ge1}
 R_j\mu_j^{-2\Delta}\log(1+\mu_j h)C_j^2.
$$
Apply Hölder with $3/2,3$. For a positive gap,
$\sup_{y>0} y^{-2\Delta}\log(1+y)\lesssim\Delta^{-1}$ by
splitting at one. At equality use $\log(1+\mu_j h)\lesssim 1+j$.
Thus
$$
 \begin{aligned}
 h^{-\vartheta}\sum_{j\in E}X_j(K)
 &\lesssim \sum_{j\in E}g_\vartheta(\mu_j h)C_j^2
 +h^{(1-\vartheta)/3}U(K)^{2/3}D_E(h),\\
 D_E(h)&=
 \begin{cases}
  \Delta^{-1} h^{2\Delta}\|\mathbf1_E C\|_6^2 &\Delta>0,\\
  \|\mathbf1_E\sqrt{1+j}\,C_j\|_6^2 &\Delta=0 .
 \end{cases}
 \end{aligned}
 \tag{3}
$$
Indeed $-\vartheta+1/3+2\vartheta/3=(1-\vartheta)/3$.
This verifies the factor in [the earlier test (A7)](L30-03-audit.md).
The $X$ inside the count is the full mass on $K$. Absorbing a
fraction of that mass into the left side for a proper subset $E$
would be unjustified.

Explicitly, for $J\ge2$, geometric summation gives
$$
 \begin{aligned}
 \|\mathbf1_{j>J} C_j\|_2^2
 &\lesssim \sum_{l>J/2} A_l^2+2^{-J/8}e^2,\\
 \|\mathbf1_{j>J}\sqrt{1+j}\,C_j\|_6^2
 &\lesssim \|\mathbf1_{l>J/2}\sqrt{1+l}\,A_l\|_6^2
      +(1+J)2^{-J/8}Z(v)^2\qquad(\Delta=0).
 \end{aligned}
 \tag{4}
$$
The second line is Young in $\ell^3$ on the squares with kernel
$(1+|j-l|)2^{-|j-l|/4}$, restricted to $|j-l|>J/2$ for the low
inputs. In the strict case use $\ell^2\subset\ell^6$.
All right sides tend uniformly to zero on Cauchy sequences by
finite approximation. The first term of (3) uses $g_\vartheta\lesssim1$.

For the difference of two smooth solutions on this plane, (1)
and [L29, Lemma 1](../tex/comparison.tex) yield
$$
 h^{-\vartheta}\sum_{j=0}^J X_j(q^1-q^0,K)
 \lesssim h^{1-\vartheta}2^{4J}\|v^1-v^0\|_2^2 .
 \tag{5}
$$
Apply (3)–(4) to each separate high tail. For $K$ crossing zero,
split its mass additively. The sum of the two lengths raised to
$\vartheta$ is at most $2^{1-\vartheta}h^\vartheta$. For the
second terms of (2) before normalization use
$h_+^\nu+h_-^\nu\le h^\nu$ for $\nu\ge1$. Omit singleton pieces.
Taking $J$ large first and then the input distance small proves
(L31.1), uniformly down to arbitrary $h>0$. For a limit in
$C(I,L^2)$ every fixed projected term converges by Bernstein.
Finite sums followed by monotone limits pass all the bounds,
including the Cauchy estimate against the limit. No exchange
of a pointwise convergence assertion with a time supremum is needed.

## 3. Optimal time powers with a top norm bound

For fixed $a$ and $0<h\le1$ the following are upper bounds on a half.
They transfer across zero by the same split. Set
$m_h=1+\log_2(1/h)$, $\beta_a=2a-3$.

* At $a=5/3$ one has $X(K)\lesssim h^{1/3}Z(v)^2/m_h$.
  Indeed $(1+j)C_j^2\lesssim Z(v)^2$ by the weighted convolution.
  For $y\le1$, $g_\vartheta(y)\le y^{1-\vartheta}$, and for $y\ge1$
  it costs $C y^{-\vartheta}(1+\log y)$. Thus the sum of
  $g_\vartheta(2^jh)$ over $j$ is uniformly bounded, and the part
  with $j<\tfrac12\log_2(1/h)$ is exponentially small in $m_h$.
  This controls the first term in (3) by $CZ(v)^2/m_h$.
  The excess uses $h^{2/9}\lesssim 1/m_h$ and (2).
* For $5/3<a\le7/4$ use (2) with $\vartheta=\beta_a$. In particular
  the limsup of $U(K)$ as $h\downarrow0$, uniformly on the small
  ball at fixed gap, is at most $C c^2\Delta$.
* For $7/4<a<2$ one has $X(K)\lesssim_a h^{\beta_a}\|v\|_{H^a}^2$.
  For $a\ge2$ (1) and L29 eq:cmp-orders at order two give
  $X(K)\lesssim h\|v\|_{H^2}^2$.

Here is the intermediate-order calculation. Let $M_a=\|v\|_{H^a}$.
By L29 eq:cmp-orders and the solved system of L27,
$$
 \sup_I(\|q(t)\|_{H^a}+\|\partial_{t,x}q(t)\|_{H^{a-1}})
 \lesssim_a M_a .
 \tag{6}
$$
For the time row, $\partial_tq=\mathsf A^i(q)\partial_i q$,
where $\mathsf A^i$ is rational, regular near zero with uniform
plane bounds. Expand the reciprocal denominators by geometric series
about their nonzero constant parts. For terms of degree $m$ counting
the differentiated factor the coefficient sum is bounded by $C^m$,
by bounding polynomial coefficients absolutely on a fixed small
polydisc. In Fourier convolution
$\langle\sum\xi_i\rangle^{a-1}|\xi_m|
\le m^{a-1}\sum_i\langle\xi_i\rangle^a$.
One $L^2_\xi$ factor and $m-1$ factors in $L^1_\xi$ cost at most
$m^a\|q\|_{H^a}\|\widehat q\|_1^{m-1}$ up to fixed exponential
constants. Cauchy–Schwarz gives $\|\widehat q\|_1\lesssim e$
by L27 and $r\ge5/3$. The series sums with one threshold.

Consequently $b_l(H)\lesssim_a \mu_l^{1-a} M_a$ and, for $a<2$,
$c_j(H)\lesssim_a\mu_j^{r-a}M_a$ by summing below and above $j$.
For $\mu_j h\le1$ sum (1) with factor $(\mu_j h)^{1-\beta_a}$
after dividing by $h^{\beta_a}$. For $\mu_j h>1$, L25 gives
$N_j\lesssim1+(\mu_j h)^{1/3}$ from $X(K)\le1$. The remaining
sum after division costs
$$
 C_a M_a^2\sum_{\mu_j h>1}
 (\mu_j h)^{1/3-\beta_a}\log(1+\mu_j h)\lesssim_a M_a^2 .
$$
This proves the intermediate bound. It uses the original lower
threshold and allows the constant to depend on the order.

**Compact traces.** On compact sets in the stated topology, or smooth
families with compact closure there, each bound at its indicated time
scale for $a<2$ is little-oh uniformly as $h\downarrow0$, meaning
$$
 \sup_{v,K:\ |K|=h}\frac{X(K)}{h^{\beta_a}}
 \begin{cases}m_h&a=5/3,\\1&a>5/3\end{cases}
 \longrightarrow0 .
 \tag{7}
$$
For $a=r$ use (4) and (3), with the extra $m_h$ at equality handled
by $(1+j)C_j^2=o(1)$ uniformly from (4) and the preceding sum for
$g_\vartheta$. The excess vanishes by its positive power. For
$r<a<2$ first discard $\mu_j h>R$ uniformly by the last convergent
sum. For $\mu_j h\le R$ use (1) with weights at most $R^{1-\beta_a}$
against the squared $X_a$ blocks. Their tails are uniformly small
by L29 eq:cmp-uniform. Each fixed finite sum vanishes by
$1-\beta_a>0$. On a half the short-time estimate (7) and Cauchy
convergence in the whole-half mass even give Cauchy convergence in
the stronger squared scale of (7) by splitting small and large $h$.
At $a\ge2$ the analogous convergence with denominator $h$ follows
from (1) and convergence in $X_2$. The singleton in §4 rules out
little-oh at power one.

## 4. Exact smooth tests

At any allowed plane take $F_0=0$, $F_1=d_j\psi(\lambda x)$,
$\lambda=2^j$, $j$ large. Choose real Schwartz $\psi$ with
nonnegative smooth Fourier transform supported in two small opposite
balls near $\pm(1,0,0)$, even and nonzero. On their union
$\chi(\xi)-\chi(2\xi)>1/2$ by continuity. The initial time component
of $P_jq$ at the origin is at least $c_1 d_j$ for $d_j>0$.
Here
$$
 \|v\|_{H^a}\simeq_a d_j\lambda^{a-3/2},\qquad
 e\simeq d_j\lambda^{\vartheta/2},\qquad
 Z(v)\simeq \sqrt{1+j}\,e\quad(\Delta=0).
$$
The annular support has bounded overlap. For all small admissible
choices L27 supplies the exact graph on $I$, with the stated
timelike margin. Its integer estimate at order one, the solved
system and Bernstein give
$$
 \|\partial_tP_j q\|_{L^\infty_{t,x}}
 \lesssim \lambda^{3/2}\sup_I\|\partial_x q\|_2
 \lesssim d_j\lambda .
$$
Thus on either interval from zero of length $h=\kappa/\lambda$
for a fixed small $\kappa>0$ we have
$$
 X(K)\ge X_j(K)\gtrsim h\lambda d_j^2=\kappa d_j^2 .
 \tag{8}
$$
The flat linearized velocity would have both factors
$e^{\pm it|\xi|}/2$ at each label, with the same persistence by
the cosine formula. The time derivative argument verifies (8)
directly on the nonlinear graph with its shift. The data are global.
An isolated null plane wave would have infinite transverse $L^2$
and is unnecessary.

* In the strict range take $d_j=\varepsilon\sqrt\Delta\,
  \lambda^{-\vartheta/2}$ with fixed sufficiently small $\varepsilon$.
  Then $h^{-\vartheta}X(K)\gtrsim\varepsilon^2\Delta$. This tests
  every lower ball, also for $a>7/4$ where the top norms grow.
  For $7/4<a<2$ on a bounded top ball use instead
  $d_j=\varepsilon\sqrt\Delta\,\lambda^{-\beta_a/2}$.
  Then $X(K)\gtrsim_a\varepsilon^2\Delta h^{\beta_a}$.
  These tests give no necessity of the $\Delta^{-3}$ excess cost.
* At equality take $d_j=\varepsilon\lambda^{-1/6}/\sqrt{1+j}$.
  Then $h^{-1/3}X(K)\gtrsim\varepsilon^2/m_h$ and
  $h^{-1/3}X(K)/e^2\gtrsim1$. Thus the uniform logarithmic
  improvement uses the weighted size. Multiplying the amplitude by
  $(1+j)^{-1}$ makes $Z(v)^6=o(e^2)$ and retains the last ratio.
* For $a<2$ in the top ball tests multiply each $d_j$ by any
  positive sequence tending to zero and adjoin the zero trace.
  The resulting set is compact. Given any proposed extra factor
  $\eta(h)>0$ tending to zero in the uniform bound at (7)'s scale,
  the choice $\eta(\kappa/\lambda)^{1/4}$ for large $j$ defeats
  that rate by (8). For $a\ge2$ already a singleton with small
  nonzero velocity supported in Fourier space below $1/2$ has
  $X([0,h])\gtrsim h$ by continuity of its ball projection.

## 5. What whole-half and slice estimates alone imply

### 5.1. Retain the abstract counts at length one

In all three tests of this section keep smooth gradients $q$ on $I$,
the small trace conditions, (6), and Cauchy convergence of the
slopes in $C(I,L^2)$ for a Cauchy sequence of traces. Assume
uniformly vanishing $X_a$ tails as supplied by L29 eq:cmp-uniform.
Forget the PDE, the crossing rule and all count information on
shorter intervals. In the first test retain
$X(H)\le1$ and the L25 block bounds displayed before (3) **only
for $K=H$**, with some simultaneous integers $N_j$ and numbers
$R_j\ge0$ satisfying the two displayed count bounds.
This is stronger information on each half than merely a vanishing
whole-half tail. In this test (L31.1) follows for $a>11/6$ and
can fail for every $5/3\le a\le11/6$.

In fact for $a<2$ the first problematic step is
$$
 \begin{aligned}
 h^{-\vartheta}X_j(K)
 &\lesssim_a M_a^2 h^{-\vartheta}
    \min\{h\mu_j^{1-\beta_a},(1+j)\mu_j^{1/3-\beta_a}\}\\
 &\le C_a M_a^2 (1+j)^{1-\vartheta}
             \mu_j^{(1-\vartheta)/3-2(a-r)} .
 \end{aligned}
 \tag{9}
$$
Use (1), (6), $c_j(H)\lesssim_a\mu_j^{r-a}M_a$ and
$N_j\lesssim\mu_j^{1/3}$, then take the geometric mean with powers
$\vartheta,1-\vartheta$. Summability fails through $11/6$,
including a logarithmic loss at that order. Above it the sum
converges and the finite blocks use $C(I,L^2)$ convergence.
For $a\ge2$ apply the argument at any $a'\in(11/6,2)$ using the
same $r,\vartheta$. A whole-half tail tending to zero by itself
does not supply the frequency rate in (9).

For the failure fix an order through $11/6$ and a small constant
$\varepsilon>0$ meeting the given threshold with room at that order.
Use a nonconstant real Schwartz $G$ supported in Fourier space below
$1/4$, $\psi$ as in §4 and $\zeta\in C^\infty_c((-1,1))$ equal
to one on $[-1/2,1/2]$. Take indices $j$ tending to infinity
separated by at least five and define
$$
 \begin{aligned}
 \lambda&=2^j,\quad h_j=\varepsilon^{4/3}(1+j)\lambda^{-2/3},\qquad
 D_j^2=\varepsilon^2 h_j^{\vartheta-1}\lambda^{\beta_a-1},\\
 F^{[j]}(t,x)&=\varepsilon G(x)+
 D_j\lambda^{1/2-a}\psi(\lambda x)\zeta(t/h_j),\qquad
 q^{[j]}=dF^{[j]} .
 \end{aligned}
 \tag{10}
$$
Here $D_j$ denotes only this amplitude. We have $\lambda h_j\to\infty$
and $D_j^2$ is a fixed multiple of
$(1+j)^{\vartheta-1}\lambda^{2(a-r)-(1-\vartheta)/3}$, tending
to zero even at $11/6$. At equality of the lower regularity
$\sqrt{1+j}\,D_j\to0$ as well. The high trace is purely spatial.
Its $H^a$ norm is comparable to $D_j$, so the compatible traces
converge in the stipulated topology. Discard finitely many terms.
The slopes have arbitrarily small uniform size and $Q(P)\ge3Q_p/4$.

The active high indices $k=j+O(1)$ have fixed rescaled profiles.
Each time derivative costs $h_j^{-1}\le\lambda$ and the spatial
$L^2$ factor is $\lambda^{-3/2}$. For every such nonzero block,
$$
 \mu_k\sup_I\|P_kq^{[j]}\|_2+
 \sum_{\alpha=0}^3\sup_I\|\partial_\alpha P_kq^{[j]}\|_2
 \simeq_a \lambda^{1-a}D_j
 \simeq_a\mu_k\|P_k q^{[j]}(0)\|_2 .
$$
The fixed ball satisfies the same comparison to its own trace.
Thus the top $X_a$ tails and $X_{a-1}$ derivative tails, the lower
$X_r,X_\gamma$ tails and (at equality) the $Z_I$ tails all vanish
uniformly, each controlled blockwise by its trace counterpart.
The envelope $c_k(H)\lesssim C_k$ follows by Cauchy–Schwarz with
the L25 kernel $2^{-(1-\gamma)(k-l)}$ for $l\le k$ and
$2^{-\gamma(l-k)}$ otherwise, dividing by $2^{-|k-l|/8}$.
The $C(I,L^2)$ comparison against the input distance holds by
disjoint high supports for distinct indices.

On either half the low mass is comparable to $\varepsilon^2$.
For each active high output
$$
 X_k(H)\simeq D_j^2 h_j\lambda^{1-\beta_a}
 =\varepsilon^2 h_j^\vartheta .
$$
For the lower bound use $|t|\le h_j/2$, where the spatial gradient
profile is nonzero. The whole-half mass tails are therefore uniform.
In fact on every interval of length $h\le1$ the high mass costs at
most $C\varepsilon^2 h_j^{\vartheta-1}\min(h,h_j)
\lesssim\varepsilon^2 h^\vartheta$, so even the total bound (2)
holds. For the abstract whole-half counts take $R_k=\varepsilon^{4/3}$
on the bounded set of active high indices, zero elsewhere,
$N_k=1+\lfloor\mu_k^{1/3}R_k\rfloor$. Then
$\|R\|_{3/2}\lesssim X(H)^{2/3}$. For the active outputs
$c_k(H)\gtrsim\lambda^{r-a}D_j$ and the right side of the
whole-half block inequality dominates
$$
 \varepsilon^{4/3}(1+j)\lambda^{1/3-\beta_a}D_j^2
 =\varepsilon^2 h_j^\vartheta .
$$
The logarithm is comparable to $1+j$ for large $j$. Yet at
$h=h_j/2$ the high block of the difference with any other member
has normalized mass $\gtrsim\varepsilon^2$. This proves the failure
in the stated weaker test. The counts used for (10) are abstract.

### 5.2. Retain just the summed tail at length one

Replace the abstract counts by the upper bound (3) only for
$K=H$, $E=\{k>J\}$, with $U(H)\le1$ and $g_\vartheta$ replaced
by one. This is the strength of a whole-half tail after bounding
the logarithm as in [the earlier calculation](L29-02-orders.md).
For this implication the threshold is $a\ge15/8$ including equality.

Indeed at $a\ge15/8$ we have $r=7/4$, $\vartheta=1/2$ and a fixed
gap. From $C_k^2=\sum_l2^{-|k-l|/4}A_l^2$ and the $H^{15/8}$ bound,
$C_k^2\lesssim 2^{-k/4} M_a^2$. The whole tail gives
$X_j(H)\lesssim\mu_j^{-1/4}M_a^2$ by taking $J=j-1$.
For the family put $M=\sup M_a$ and
$\delta_J=\sup_{q,\,j>J}\mu_j^{15/8}\sup_I\|P_jq\|_2\to0$.
Combining with (1), for $j>J$ and $y_j=h\mu_j^{1/2}$,
$$
 h^{-1/2}X_j(K)
 \lesssim\min\{\delta_J^2 y_j^{1/2}, M^2 y_j^{-1/2}\}.
$$
Sum geometrically on either side of $y_j=M^2/\delta_J^2$ for
cost $C M\delta_J$, with zero cases immediate. This suffices
by finite output convergence.

Below $15/8$ use (10) with $h_j=\lambda^{-(1-\vartheta)}$.
Now $D_j^2=\varepsilon^2\lambda^{2(a-r)-\vartheta(1-\vartheta)}$
tends to zero with a power and $\lambda h_j\to\infty$.
All the slice, trace, compatibility and convergence verifications
in (10) are unchanged. Each active $X_k(H)$ is comparable to
$\lambda^{-2(a-r)}D_j^2\lesssim C_k^2$, so the required tail
holds by its first sum. The same comparison holds with $c_k(H)^2$.
The difference at $h_j/2$ again has normalized mass bounded below.

### 5.3. Retain only qualitative whole-half tails

If the sole whole-half mass assumption is uniform vanishing of
$\sum_{j>J}X_j(H)$, the implication holds for $a\ge2$ directly
from (1) and the $X_a$ tails. At any $a<2$ use (10) with
$h_j=\lambda^{-b}$ for $0<b<(1-\beta_a)/(1-\vartheta)$.
Then $D_j^2=\varepsilon^2\lambda^{\beta_a-1+b(1-\vartheta)}$
decays with a power, $\lambda h_j\to\infty$, and the same uniform
slice tails hold. The high mass on each half is comparable to
$\varepsilon^2 h_j^\vartheta\to0$ while its normalized size on
$[0,h_j/2]$ is bounded below. In all three negative tests the
gradients satisfy even (2) for the total mass, and none of the
tests asserts a failure on exact solutions.

## Scope and local versions

This calculation checks the mass and short-interval assertions.
It uses no result on arbitrary distributional competitors. The
unweighted boundary estimate still missing from this route is
$\sum_j X_j(H)\lesssim e^2$ at $r=5/3$ under the small smooth
bootstrap without $Z$. The examples in §4 do not disprove it.
The derivation and tests here are one independent pass, subject
to the separate L31 review.

| Local source | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L31.md) | (L31.1), (L31.2) | A8BC6C82F8AD |
| [Notation](../notes/notation.md) | Physical and normalized slopes, spatial blocks | F19C3033D2F3 |
| [L25](../tex/counting.tex) | eq:cnt-sizes, eq:cnt-opt, eq:cnt-block, eq:cnt-envelope, eq:cnt-prop, Lemma 3 | 4B6C648D4DDB |
| [L27](../tex/construction.tex) | eq:sm-chart, eq:sm-solved, Lemma 4, eq:sm-common | CF0679C22C1B |
| [L29](../tex/comparison.tex) | eq:cmp-energy, eq:cmp-orders, eq:cmp-uniform | 55FF8359763C |
| [Earlier review](L30-03-audit.md) | (A7), test only | 6B8EE44DBD1B |
| [Orders](L29-02-orders.md) | §3 whole-half estimate, lead only | FFE5C92D2806 |
