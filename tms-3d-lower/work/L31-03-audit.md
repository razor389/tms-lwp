# L31-03 · Independent review of strong completion

26 December 2026 · [Card](L31.md) · [Manuscript](../tex/completion.tex)
· [Mass](L31-01-mass.md) · [Flow](L31-02-flow.md)

I derived the interval estimate, the derivative sum, the comparison
passages and the single-annulus tests from the card and reviewed
modules before reading the three drafts. I found no unsupported
inference in (L31.1)–(L31.2) or the three manuscript lemmas.

| Claim | Verdict under the listed inputs |
|---|---|
| Lemma 1, Mass §§1–2, Flow §§1–4 | Supported with one threshold. The top time derivative holds in $X_{a-1}$ for every stated $a$. The strict majorant retains gap dependence. |
| Lemma 2, Flow §§5–6 | Supported for constructed limits. Strong homogeneous comparison requires initial cancellation in that topology. The two physical planes can differ on balls. |
| Lemma 3, Mass §§3–4, Flow §7 | Supported, including the logarithm, the higher powers on bounded top balls and the compact-family refinement below slope order two. |
| Manuscript §5.1, Mass §5, Flow §3 | The whole-half shortcuts fail in the ranges tested. The three distinct thresholds in Mass §5 are supported for the specified norm implications. The negative tests there are gradients without a graph equation. |
| Flow §8 | Supported for the L13 frame, with the mixed tail and all time slots. |
| Manuscript §6, Flow §9 | Comparison against an arbitrary distributional competitor is unresolved here. The next tests are (A9)–(A10) below. |

## 1. Premises, coefficients and suprema

Use $X=(\tau,z)$, $m=\operatorname{diag}(-1,1,1,1)$,
$Q(P)=1+m^{-1}(P,P)$, $|p|\le A_1$, $Q_p\ge q_1>0$.
In $y=C_p X=(n_p\tau,D_p(z+\beta_p\tau))=(t,x)$ of L27 set
$\phi=c_0+p\cdot X+F(y)$, $q=dF$, $P_w=p+C_p^T w$,
$P=d_X\phi=P_q$. The chart preserves the slices. Write
$H_w=C_p(m+P_w\otimes P_w)^{-1}C_p^T$, $a_w=Q(P_w)^{-1/2}$.
Then $\mathbf g=H_q^{-1}$, $T=-n H_qdt$, $n=(-H_q^{00})^{-1/2}$,
$\partial_t=nT+n^2H_q^{0i}\partial_i$ and
$dV_{\mathbf g}=n\,dt\,d\mu_g=(a_0/a_q)\,dt\,dx$.
All block norms use positive component lengths and $dx,dt$.

Fix $p$ and finite $a\ge5/3$. Set $r=\min(a,7/4)$,
$\gamma=r-1$, $\Delta=\gamma-2/3$, $\vartheta=2r-3$.
On $I=[-1,1]$ let $\mu_j=2^j$, $j\ge0$, with the inhomogeneous
spatial blocks of the card. Write $d_j^b(w)=\mu_j^b\sup_I\|P_j w\|_2$,
omitting the supremum for traces. Take any real compatible
$v=(F_1,\partial_xF_0)\in H^a$, $e=\|v\|_{H^r}$,
$Z(v)=\|(\sqrt{1+j}\,d_j^{5/3}(v))_j\|_6$ in sequence norms.
Use $e\le c\sqrt\Delta$ if $\Delta>0$, $e+Z(v)\le c$ otherwise.
Convergence is in $H^a$, adding $Z$ of differences only at equality.
One reduction of $c$ for L13, L25, L27, L29, the coefficient ball
after convolution and the chart factors in L30 suffices. The reductions
use only $A_1,q_1$ and fixed profiles. Start with smooth $H^\infty$
slopes and the exact graphs of L27, with $Q(P)\ge3Q_p/4$.

For $b=r,a$ choose an integer $k>b$. L29 gives
$$
 d_j^b(q)^2\lesssim_k
 \sum_{l\le j}2^{-2(k-b)(j-l)}d_l^b(v)^2+
 \sum_{l>j}2^{-2(1+b)(l-j)}d_l^b(v)^2 .                       \tag{A1}
$$
In the second sum the extra power comes from testing the initial
high-pass remainder in $\dot H^{-1}$ and projecting at the output.
The factor even at $j=0$ is $O(\mu_l^{-1})$ before squaring.
For $j\ge J$, $l<J/2$ costs an exponentially small tail of the
kernel and $l\ge J/2$ costs the input tail. Use $k=2$ for $b=r$,
or $k=3$ simultaneously for $5/3\le b\le2$. L29 also gives
$\sup_I\|[q]\|_2\lesssim\|[v]\|_2$ on a common plane, where brackets
denote differences. This handles every fixed finite set of outputs.

The trace and curl equations give the time row
$-(2H_q^{0i}\partial_i q_{\rm t}+H_q^{ij}\partial_i q_j^{\rm sp})/H_q^{00}$
and spatial rows $\partial_i q_{\rm t}$ of $\partial_t q$.
Write the array as $\mathcal F(q)=\mathsf A^i(q)\partial_i q$.
Put $S_l=\mathsf S_l q$, $S_{-1}=0$, $Q_l=P_lq$.
The exact increment equals
$$
 \mathcal F(S_l)-\mathcal F(S_{l-1})
 =\int_0^1\big(\mathsf A^i(W)\partial_i Q_l+
       d\mathsf A^i_W[Q_l]\partial_iW\big)\,ds,\qquad
 W=S_{l-1}+sQ_l .
$$
The bounded convolution kernels and small $e$ keep $W$ uniformly
inside the smooth coefficient region. Each spatial derivative of
order $m'$ on $W$ in $L^\infty$ costs $C_{m'}\mu_l^{m'}e$.
Place the designated $Q_l$ in $L^2$. For an integer $0\le m'\le k$
the differentiated increment costs
$C_k\mu_l^{1+m'}\sup_I\|Q_l\|_2$. Sum after projection at $j$,
using the better of orders zero and $k$ on annuli. This gives
$$
 d_j^{b-1}(\partial_tq)\lesssim_k
 \sum_{l<j}2^{-(k+1-b)(j-l)}d_l^b(q)+
 \sum_{l\ge j}2^{-(b-1)(l-j)}d_l^b(q).                         \tag{A2}
$$
Both kernels are summable, with the second covering the entire
return to the ball. The spatial rows follow by Bernstein.
This proves the top derivative bound and uniform tails with the
time supremum inside every sum. Mass (6) also follows by Fourier
convolution. With $m'$ factors the differentiated factor times
the output weight is bounded by
$(m')^{a-1}\sum_i\langle\xi_i\rangle^a$. The $m'-1$ remaining
Fourier $L^1$ factors cost $(Ce)^{m'-1}$ since $r\ge5/3$.
The geometric series for the rational coefficients absorbs this
with a threshold independent of the polynomial factor $(m')^a$.

## 2. Local count before summing a tail

Let $H$ be either closed half with data at zero, $K\subset H$ any
closed interval, $0<h=|K|\le1$. Put $X_j=\mu_j\|P_jq\|_{L^2_KL^\infty_x}^2$,
$X=\sum_jX_j$, $U=h^{-\vartheta}X$.
L27 gives
$$
 U\lesssim e^2+
 \begin{cases}
 \Delta^{-3} h^{1+6\Delta-\vartheta}e^6&\Delta>0,\\
 h^{1-\vartheta}Z(v)^6&\Delta=0.
 \end{cases}                                                   \tag{A3}
$$
Thus $U\lesssim c^2+c^6$, and $X(H)\le1$. The strict excess
relative to $e^2$ at $h=1$, $e=c\sqrt\Delta$ is $c^4/\Delta$.
The displayed majorant is uniformly quadratic for
$e\lesssim\Delta^{3/4}$. These are tests of that majorant only.

Use L25 at $\sigma=1/2$ with $b_l(K)=\mu_l\sup_K\|P_lq\|_2+
\sum_\alpha\sup_K\|P_l\partial_\alpha q\|_2$,
$D_j(K)=\sum_l\min(1,\mu_l/\mu_j)b_l(K)$ and $c_j(K)=\mu_j^\gamma D_j(K)$.
The zero face of $H$ gives $c_j(K)\le c_j(H)\lesssim C_j$, where
$$
 C_j^2=\sum_l2^{-|j-l|/4}d_l^r(v)^2,\qquad
 z_j=\sqrt{1+j}\,\mu_j^{-\Delta} C_j .
$$
Taking $l=j$ controls each derivative block as well. The kernel
for $z_j^2$ on $(1+l)d_l^{5/3}(v)^2$ is bounded by
$(1+|j-l|)2^{-|j-l|/12}$ since $2\Delta\le1/6$.
At equality its exponential is $2^{-|j-l|/4}$. Young on the
squares in $\ell^3$ gives $\|z\|_6\lesssim Z(v)$ there, including
$Z_I(q)$ and the same weight one derivative lower on $\partial q$.
For $\Delta>0$ use $\|z\|_6\lesssim\Delta^{-1/2}\|C\|_2$.
Cutting the kernels at distance $J/2$ gives the errors
$O(2^{-J/8}e^2)$ in the squared $C$ tail and
$O((1+J)2^{-J/8}Z(v)^2)$ in the squared endpoint $z$ tail
from $l<J/2$. The other contributions vanish uniformly for Cauchy
traces at fixed order by approximation by a finite set.

For $j\ge1$ the L25 projected observation, including both signs
and the angular sum, gives $\mu_j^{-\vartheta}c_j(K)^2$ times
$N_j\log(1+\mu_jh/N_j)$ as a majorant of $X_j$ up to constants.
The counts on this $K$ satisfy $1\le N_j\lesssim1+\mu_j^{1/3}R_j$,
$\|R\|_{3/2}\lesssim h^{1/3}X^{2/3}$. Keep the constant part of
the count separate. Set $g_\vartheta(y)=y^{-\vartheta}\log(1+y)$.
For every set of output indices $E$ I obtain
$$
 \begin{aligned}
 h^{-\vartheta}\sum_{j\in E}X_j
 &\lesssim\sum_{j\in E}g_\vartheta(\mu_jh)C_j^2\\
 &\quad+h^{(1-\vartheta)/3}U^{2/3}
 \big\|\mathbf1_E\mu_j^{-\Delta}\sqrt{\log(1+\mu_jh)}\,C_j\big\|_6^2 .
 \end{aligned}                                                  \tag{A4}
$$
Indeed $X_0\lesssim h C_0^2$ and $\log(1+h)\simeq h$.
The excess uses Hölder with $3/2,3$, the frequency power
$1/3-\vartheta=-2\Delta$ and
$h^{-\vartheta+1/3}X^{2/3}=h^{(1-\vartheta)/3}U^{2/3}$.
The last norm squared costs $C\|\mathbf1_E z\|_6^2$, or
$C\Delta^{-1} h^{2\Delta}\|\mathbf1_E C\|_6^2$ at positive gap
by maximizing $y^{-2\Delta}\log(1+y)$. This verifies the squared
power in L30 (A7). The full $U$ is controlled by (A3). Absorbing
part of $X$ into a proper subset of the outputs would fail.

Use boundedness of $g_\vartheta$, take $E=\{j\ge J\}$ and apply
the two individual tails to a difference. For $j<J$, Bernstein and
L29 cost $C h^{1-\vartheta}2^{4J}\|[v]\|_2^2$ in normalized mass.
Take $J$ first, then the input distance small. For crossing intervals
the two squared masses add. The lengths obey
$h_-^\vartheta+h_+^\vartheta\le 2^{1-\vartheta}h^\vartheta$
and $h_-^\nu+h_+^\nu\le h^\nu$ for $\nu\ge1$. Omit singleton
parts. This proves (L31.1) in both directions, including windows
chosen after the pair of approximations.

## 3. Completion and comparison

Spatial curl passes in $H^{a-1}$ under $H^a$ convergence.
At equality test any Cauchy sequence
against a fixed member on finite weighted sums first and then take
the increasing limit. This proves completeness and preservation of
the closed threshold. A canonical primitive has Fourier transform
$-\mathrm i \xi^T\widehat v_{\rm sp}/|\xi|^2$, integrable since
$|\xi|^{-1}\langle\xi\rangle^{-a}\in L^2_\xi$ in three dimensions.
The gradient is $v_{\rm sp}$ and continuous, and any other primitive
differs by a constant. A common real even smooth cutoff
$0\le\eta(\xi/2^m)\le1$, compactly supported and one on the unit
ball before dilation, commutes with the gradient and the $P_j$.
It contracts both trace norms, preserves the constant and converges
by dominated convergence. The fixed profile $\chi$ need not contract.

By (A1), the tail argument and L29, the slopes are Cauchy in $X_a$
and also $Z_I$ at equality. Bounded overlap and $\sum_jP_j=1$
give convergence in $C(I,H^a)$ and uniformly by Sobolev embedding.
Finite time derivative blocks converge since
$$
 \|[\mathcal F(q)]\|_2\lesssim\|\partial_x[q]\|_2+
            \|[q]\|_\infty\|\partial_x q^0\|_2 .
$$
Use (A2) on the tails. Integrating from zero identifies the
$C^1(I,H^{a-1})$ limit, with one-sided derivatives at the two faces.
For each fixed $K$ every finite projected mass passes by Bernstein
from $C(I,L^2)$. Increase the finite set against a fixed approximant
in the uniform Cauchy estimate and then take the supremum in $K$.
This proves strong convergence in $\mathcal M_\gamma$ and passes
(A3). Interleaving proves independence. Selecting one smooth input
within $1/m$ in the initial and corresponding output norms for the
$m$th converging datum proves continuity. The weighted time traces
are continuous by uniform tails and the finite blocks.

The chart flux $\mathcal P(w)=C_p a_w m^{-1}P_w$ has derivative
$a_w H_w$. The constant chart Jacobian $\sqrt{Q_p}$ cancels in
the divergence equation. Subtract $\mathcal P(0)$ before passing
in $C(I,L^2)$. First derivatives pass there by the product rule
and uniform coefficient convergence. Thus $dq=0$,
$\partial_\alpha\mathcal P^\alpha(q)=0$ and
$H_q^{\alpha\beta}\partial_\alpha q_\beta=0$ hold for the limit.
The margin passes uniformly. With $q(0)=v$,
$$
 F(t)=F_0+\int_0^t q_{\rm t}(s)\,ds,\qquad
 dF=q,\qquad
 \partial_\tau(\phi-c_0-p\cdot X)(0,z)
   =n_pF_1(D_pz)+\beta_p\cdot\partial_z(F_0(D_pz)).              \tag{A5}
$$
The spatial equality follows from mixed curl. The height retains
one constant. Annular inversion costs $2/\mu_j$ on the spatial
slope, while $P_0F$ needs its initial block plus the time integral.
These bounds on differences give the claimed $X_{a+1}$ continuity
and $C H^{a+1}\cap C^1 H^a$ conclusion. For the compact test
$R^{-3/2}\psi(x/R)$ the $H^b$ gradient costs $O_b(R^{-1})$
for every fixed $b\ge0$, but the ball tends in norm to $\|\psi\|_2$.
The same obstruction holds for the annular dilation in Flow §4.
The singular example $|\xi|^{-2}\eta(4\xi)$ has finite gradient
norm near zero by $\int_0^1 d\rho<\infty$, while the primitive
requires $\int_0^1 \rho^{-2}\,d\rho$. A constant cannot change this.

For $[v]\in\dot H^{-1}$ use the same cutoff on both data. L29
Lemma 2 passes first on $1/B<|\xi|<B$ by $C(I,L^2)$ convergence,
then by exhaustion at each time, giving the stated uniform
$\dot H^{-1}$ bound. Individually the traces may have infinite
negative norm. Moreover
$$
 \partial_t q=\partial_i(\mathsf A^i(0)q)
       +(\mathsf A^i(q)-\mathsf A^i(0))\partial_iq .
$$
The second term is continuous in $L^1\cap L^2$ in time and under
the strong limits. This space embeds in $\dot H^{-1}$ by splitting
at one, since $|\xi|^{-2}$ is locally integrable. Thus $q(t)-v$
is strongly continuous there also under approximation. For paired
convergence in $C(I,\dot H^{-1})$ it is necessary and sufficient,
given the positive convergence, that the trace differences converge
there. A common cutoff suffices. Velocities $\rho^2\Psi(\rho x)$
at frequency $\rho\downarrow0$ have positive size $O(\rho^{1/2})$
and negative size comparable to $\rho^{-1/2}$.

Flow (10) gives the same continuity. Its first component has sign
$-\partial_i[\mathcal P^i]$, and the time entry of the averaged
Jacobian is strictly negative. The remaining rows have spatial
identity. The matrix and its inverse converge in the multiplier
norm of L29 since $\|\partial_xq\|_3\lesssim
\sum_j\mu_j^{3/2}\|P_jq\|_2\lesssim\|q\|_{H^r}$.
Testing against $\dot H^1$ uses the $L^6$ representative in L28.
This argument alone would add $C|t|\|[v]\|_2$ to the sharp estimate.

For physical comparisons $0<n_p\le1$, $dx=\det D_p\,dz$,
$dt=n_p\,d\tau$, $\xi_z=D_p^T\xi_x$. Both $D_p,C_p$ and their
inverses have uniform bounds. A bounded index overlap in each
direction includes the ball and preserves comparability of $1+j$.
The time-dependent shift preserves slice norms. The same multipliers
have modulus at most one in physical variables. Thus one choice of
$c$ ensures the physical L30 threshold at the common $\gamma$.
For two fixed planes retain $p^1-p^0$ on every ball. The remaining
slopes converge globally in $C_\tau L^2_z$ on $[-1,1]$.
Apply L30 at any $\tau_0,\tau$ in that interval, $d_*=|\tau-\tau_0|<R$.
Restrict the limit on $B_R,B_{R-d_*}$ and integrate the physical
time component at fixed $z$ on the latter ball. This passes both
inequalities, including the factor $d_*$, in either direction.
No global norm of a nonzero affine slope difference is taken.

## 4. Short-time rates and exact tests

For $0<h\le1$, set $m_h=\log_2(1/h)$ and $\beta_a=2a-3$.
At $a=5/3$, $g_{1/3}(\mu_jh)\lesssim
(1+|j-m_h|)2^{-|j-m_h|/3}$ by the small and large argument
bounds on the logarithm. Multiply (A4) by $1+m_h$ and use
$(1+m_h)/(1+j)\le1+|j-m_h|$ in the first term. The excess
costs $C(1+m_h)h^{2/9}\|\mathbf1_E z\|_6^2$ by (A3).
This proves the endpoint rate with $Z(v)^2$. Also $e\lesssim Z(v)$
there by Hölder on the squared trace blocks using
$\sum_l(1+l)^{-3/2}<\infty$.

For $5/3<a<2$, put $C'_j=\mu_j^{a-1}D_j(I)$. The kernel on
$\mu_l^{a-1}b_l(I)$ is $2^{-(2-a)(j-l)}$ for $l\le j$ and
$2^{-(a-1)(l-j)}$ otherwise. Equations (A1)–(A2) give
$\|C'\|_2\lesssim(2-a)^{-1}\|v\|_{H^a}$.
The identity $\mu_j^{-\vartheta}c_j(K)^2=\mu_j D_j(K)^2$
allows replacement by $\mu_j^{-\beta_a}(C'_j)^2$ as an upper bound.
With the original L25 count $N_j\lesssim1+(\mu_jh)^{1/3}$ the
remaining factor after division by $h^{\beta_a}$ satisfies
$$
 \sup_{y>0} y^{-\beta_a}(1+y^{1/3})\log(1+y)
      \lesssim 1+(a-5/3)^{-1}.                                  \tag{A6}
$$
Below one use $\beta_a<1$, above one use
$\beta_a-1/3=2(a-5/3)$. This verifies the displayed manuscript
constant including $(2-a)^{-2}$. The ball costs $O(h e^2)$.
Mass §3 alternatively bounds each $C'_j$ by its slice estimate,
then sums geometrically below and above $y=1$.
For $a\ge2$, $\sum_j X_j\lesssim h \|q\|_{X_2(I)}^2$ by Bernstein and
(A1) at order two.

As a check on Flow (14), the difference of two translated
coefficients costs $C(|p|+E)$ times the slope difference for
$E=\sup_I\|q(t)\|_{H^r}$ by L27. Put the lower block in
$L^\infty_x$ and the higher in $L^2_x$. At $r=7/4$ the
translation and first kernel moment give the matrix
$$
 \min(1,2^{k-j})\mu_{\min(k,l)}^{3/2}\mu_l\mu_k^{-r}\mu_l^{-r}
 =\min(1,2^{k-j})\mu_k^{-1}2^{-3|k-l|/4}
 \le\mu_j^{-1}2^{-3|k-l|/4}.
$$
The equality holds on both triangles including $j=0$. Summing on a
slice against two $\ell^2$ inputs and taking suprema costs
$C(|p|+E)E^2\mu_j^{-1}$. The $X_{a-1}$ sum of this bound converges
for $a<2$ with ratio $2^{-2(2-a)}$ in squares. This checks the
alternative derivative estimate. At and above two use (A2).

For compact data below order two, discard the uniform $z$ or $C'$
tails in the normalized estimates and use $O(h)$ on each finite
set of outputs. This proves the little-oh assertion including
the logarithm. Splitting at zero preserves the estimates since
the time factors are increasing. It also proves the stronger
Cauchy assertion of Mass §3 by splitting small lengths from lengths
bounded below and using whole-half convergence on the latter.

For sharpness take $F_0=0$, $F_1=d\,\psi(\lambda x)$ with
$\lambda=2^j$ and an even nonnegative Fourier bump near the two
opposite unit vectors. The block profile equals one at those
vectors and exceeds $1/2$ nearby. The $H^b$ cost at fixed order
is comparable to $d\lambda^{b-3/2}$. For $a<2$ take
$d=\delta_j\lambda^{3/2-a}$, with $\delta_j=\delta/\sqrt{1+j}$
at equality and $\delta_j=\delta$ otherwise. For small $\delta$
at the given order L27 supplies exact global-in-space smooth
graphs at every allowed tilt. Its integer estimate at order one
and the solved system give
$$
 \sup_I\|P_j\partial_t q\|_\infty
 \lesssim\lambda^{3/2}\sup_I\|\partial_xq\|_2
 \lesssim d\lambda .
$$
Thus the initial projected value at least $c_1d$ persists up to
a factor two for $|t|\le h=\kappa/\lambda$ with fixed small
$\kappa$. On either interval from zero,
$X_j\gtrsim h\lambda d^2\simeq_a h^{\beta_a}\delta_j^2$.
This verifies both sharp rates. For $a>7/4$ with only the $H^r$
size bounded, use $7/4$ in the profile in place of $a$.
At equality the unweighted size tends to zero while $Z(v)\simeq\delta$.
An additional factor $(1+j)^{-1}$ in amplitude makes $Z(v)^6=o(e^2)$
and preserves the lower ratio relative to $h^{1/3}e^2$.
For any proposed extra factor $\eta(h)\downarrow0$ on all compact
families, multiply the top examples by $\eta(\kappa/\lambda)^{1/4}$
and include the zero trace. The normalized mass still exceeds
that factor by an unbounded ratio. At $a\ge2$, continuity of a
single nonzero initial block gives a positive linear lower bound.

## 5. Which whole-half implications fail

The first failed shortcut replaces the local tail in (A4) by a
quantity $T_J=o(1)$ on $H$. Dividing by $h^\vartheta$ gives
$h^{-\vartheta}T_J$ while the slice bound gives
$(h\mu_j)^{1-\vartheta}d_j^r(q)^2$. Both can be large on one
time scale. In the manuscript example the mass at length
$H_*=\lambda^{-1+\eta}$ is comparable to $H_*^\vartheta$.
Its ratio to the squared slice size is $\lambda^{\eta-\vartheta}$
which vanishes for $0<\eta<1/3$. Flow §3 uses length $j^2/\lambda$
and slice amplitude $j^{-(1-\vartheta)}$, so
$(\lambda h)^{1-\vartheta}$ cancels the squared amplitude exactly.
At equality even the weighted amplitude is $O(j^{-1/6})$.

For the sharper Mass §5 tests keep (6) of that note, vanishing
$X_a$ tails and $C(I,L^2)$ convergence for Cauchy traces.
The following three conclusions concern only the retained assumptions.

1. With abstract L25 counts on $H$, for $a<2$ the slice estimate
   gives $c_j(H)\lesssim_a\mu_j^{r-a}\|v\|_{H^a}$. The count
   gives $N_j\lesssim\mu_j^{1/3}$. Writing $M=\sup\|v\|_{H^a}$,
   the smaller bound for $X_j(K)/M^2$ is at most a constant times
   $\min(h\mu_j^{1-\beta_a},(1+j)\mu_j^{1/3-\beta_a})$.
   Interpolating with powers $\vartheta,1-\vartheta$ and dividing
   by $h^\vartheta$ leaves
   $(1+j)^{1-\vartheta}\mu_j^{(1-\vartheta)/3-2(a-r)}$.
   Summability requires $a>11/6$. Larger orders above this
   calculation can use any fixed order strictly between $11/6$
   and two.
2. Keep only the summed upper bound of Mass §5.2 at length one.
   At $a\ge15/8$, $C_k^2\lesssim2^{-k/4}M^2$ since
   $2(a-r)\ge1/4$ and $|k-l|+l\ge k$. Summing this geometric
   majorant, including the strict excess at the fixed gap, gives
   $X_j(H)\lesssim\mu_j^{-1/4}M^2$. Set
   $\delta_J=\sup_{q,j>J}d_j^{15/8}(q)\to0$.
   For $y=h\mu_j^{1/2}$ the two bounds on $h^{-1/2} X_j(K)$
   are $C\delta_J^2 y^{1/2}$ and $CM^2 y^{-1/2}$.
   Sum at either side of $y=M^2/\delta_J^2$ to get
   $O(M\delta_J)$, with zero cases immediate. This includes
   equality at $15/8$.
3. For a qualitative vanishing whole-half tail, $a\ge2$ suffices
   by $X_a$ tails and Bernstein alone.

In every positive case finite blocks use $C(I,L^2)$ convergence.
For a simultaneous check of the negative ranges take the gradients
of the heights
$$
 \varepsilon G(x)+D\lambda^{1/2-a}\psi(\lambda x)\zeta(t/d),
 \qquad D^2=\varepsilon^2 d^{\vartheta-1}\lambda^{\beta_a-1},      \tag{A7}
$$
with the low profile and annular support of Mass (10), separated
indices and cutoff one near zero. Use fixed small $\varepsilon$.
When $\lambda d\to\infty$ every time derivative costs at most
$C\lambda$. The high $X_a$ and derivative $X_{a-1}$ sizes are
$O(D)$, comparable to the initial high spatial slope cost, with
weighted cost $O(\sqrt{1+j}D)$ at equality. Each active high
block has whole-half mass comparable to
$d\lambda^{1-\beta_a}D^2=\varepsilon^2d^\vartheta$ and this order
already on $[0,d/2]$ and $[-d/2,0]$. On every interval it costs at
most $C\varepsilon^2 d^{\vartheta-1}\min(h,d)$, allowing (A3)
thanks to the common low profile. The separated high supports
give the $L^2$ comparison to the difference of the traces.

| Information retained | Choice of $d$ | Dependence of $D^2$ on $j$ up to fixed factors |
|---|---|---|
| Abstract counts | $\varepsilon^{4/3}(1+j)\lambda^{-2/3}$ | $(1+j)^{\vartheta-1}\lambda^{2(a-r)-(1-\vartheta)/3}$ |
| Summed upper tail | $\lambda^{-(1-\vartheta)}$ | $\lambda^{2(a-r)-\vartheta(1-\vartheta)}$ |
| Qualitative tail | $\lambda^{-b}$, $0<b<(1-\beta_a)/(1-\vartheta)$ | $\lambda^{\beta_a-1+b(1-\vartheta)}$ |

Thus $D\to0$ in turn for $a\le11/6$, $a<15/8$, $a<2$,
including the first borderline by the polynomial factor.
At $a=5/3$ the decay absorbs the added weight in every case.
For the first row put $R_k=\varepsilon^{4/3}$ on the bounded
active high set and zero elsewhere. The low mass pays
$\|R\|_{3/2}\lesssim X(H)^{2/3}$. Taking
$N_k=1+\lfloor\mu_k^{1/3}R_k\rfloor$ gives logarithm comparable
to $1+j$ there. Since $c_k(H)\gtrsim\lambda^{r-a}D$,
the whole-half majorant dominates
$\varepsilon^{4/3}(1+j)\lambda^{1/3-\beta_a}D^2$,
exactly the high mass scale. In the second row the high mass is
$\lambda^{-2(a-r)}D^2$ up to constants, bounded by the corresponding
initial envelope square. In all rows the whole-half high tails
vanish uniformly, but the normalized difference on $[0,d/2]$
retains a block of size at least $c'\varepsilon^2$ in squares.
These examples retain curl and the small timelike margin. They
make no assertion about the actual crossing rule or exact solutions.

## 6. Frame limit and first further test

With $\ell=C_p^{-T}p$, $U_q=H_q(\ell+q)$, the L13 formulas
$\Theta=a_q\partial q$ and
$\mathbf\Gamma^\sigma_{\alpha\beta}=U_q^\sigma\partial_\alpha q_\beta$
give convergence in $C(I,L^2)$. For the normalized columns $e_a$
the update of $Y_j$ and smooth Gram normalization cost at most
$C\|P_jq\|_\infty$ per step. Summing by Cauchy–Schwarz gives
the uniform tail $Ce\,2^{-(\gamma-1/2)l}$ beyond $l$.
The finite array $K_l=\mathbf D^{\mathsf S_l q}e^{(l)}$
converges uniformly including its time slot by finite truncation
and (A2). L13 on each half and time Cauchy–Schwarz give
$$
 h^{-\vartheta}\|\mathbf D e-K_l\|_{L^1_KL^\infty_x}
 \lesssim U^{1/2}
       \left(h^{-\vartheta}\sum_{j>l}X_j\right)^{1/2}.             \tag{A8}
$$
Here $\mathbf D e$ denotes the full frame derivative. Split crossing
intervals and use (A4). Finite-array differences cost their supremum
times $h^{1-\vartheta}$. Thus the arrays converge in the stated
interval norm, and $\partial e+\mathbf\Gamma e$ identifies the
distributional limit by the uniform frame convergence. The full
first mass in (A8) is essential to this argument. A symmetric
deformation estimate alone would miss even the spatial rotation
$x^1\partial_2-x^2\partial_1$ on the horizontal plane.

For a small distributional competitor $w\in C(J,H^r)$ with
$dw=0$ and $\partial_\alpha\mathcal P^\alpha(w)=0$, the first
additional passage to check is
$$
 \partial_t w=\mathsf A^i(w)\partial_iw\quad\text{in }C(J,L^2).    \tag{A9}
$$
Test this via time difference quotients of the signed variables
$(\mathcal P^0(w)-\mathcal P^0(0),w_{\rm sp})$ using the negative
time entry $a_wH_w^{00}$ before inverting. The first quantitative
test of manuscript §6 is, with $w_j=\mathsf S_jw$,
$E=\sup_J\|w\|_{H^r}$,
$$
 \sup_J\|\partial_t w_j-\mathsf A^i(w_j)\partial_i w_j\|_2
 \stackrel{?}{\lesssim}(|p|+E)E^2\mu_j^{-(2\gamma-1/2)}.           \tag{A10}
$$
The coefficient in this question is evaluated on $w_j$. A check
using Flow (14) must also account for the difference from
$\mathsf A^i(w)$. The further comparison against a constructed
solution on shrinking physical balls would require passage from
such a residual to agreement. L30 applies to two smooth graphs.
No arbitrary competitor, dependence on a moving plane, physical
covering or unweighted endpoint result enters this audit.

## Local versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L31.md) | (L31.1)–(L31.2) and requested tests | A8BC6C82F8AD |
| [Conventions](../notes/notation.md) | Physical and normalized slopes, spatial blocks | F19C3033D2F3 |
| [Manuscript](../tex/completion.tex) | §§1–6, Lemmas 1–3, eq:lim-chart through eq:lim-array, sec:lim-next | 7E3A111AEA50 |
| [Mass](L31-01-mass.md) | §§1–5, (1)–(10), all three whole-half tests | 08CADE069538 |
| [Flow](L31-02-flow.md) | §§1–9, (1)–(14), frame passage and boundary | 70DA3EB7CA7C |
| [L13](../tex/frame.tex) | eq:frame-symbols, eq:frame-definition, eq:frame-main, eq:frame-tail | B24472725A08 |
| [L25](../tex/counting.tex) | eq:cnt-sizes, eq:cnt-opt, eq:cnt-block, eq:cnt-envelope, eq:cnt-prop | 4B6C648D4DDB |
| [L27](../tex/construction.tex) | eq:sm-chart, eq:sm-data, eq:sm-solved, eq:sm-size, eq:sm-common | CF0679C22C1B |
| [L28](../tex/jacobi.tex) | Lemma 1 proof, the representative | 6EC8BB96984C |
| [L29](../tex/comparison.tex) | eq:cmp-flux, eq:cmp-energy, eq:cmp-dual, eq:cmp-mult, eq:cmp-tail, eq:cmp-uniform | 55FF8359763C |
| [L30](../tex/balls.tex) | eq:ball-norm, eq:ball-target, Lemma 3 | 349BA2C1F077 |
| [Earlier orders](L29-02-orders.md) | §3, whole-half estimate, comparison only | FFE5C92D2806 |
| [Earlier audit](L30-03-audit.md) | §5, (A7), comparison only | 6B8EE44DBD1B |
