# L51-02 · Mass from one original face

27 December 2026 · [Card](L51.md) · [Article, edition 09](../review/2026-12-27-publication-09-final/main.tex)

**Result.** Given the card's admissible partitions, the strict
bound and both improvements follow on a smooth exact graph. The
gap occurs only in summing the excess count. Keep (2), (3) and
(8) below before imposing any smallness on a weighted trace.
All article locators refer to the sections of edition 09.
No external estimate enters.

## Hypotheses and the energy entering the count

Take $|p|\le A_1$, $Q_p\ge q_1>0$, $P=d_X\phi=p+C_p^Tq$,
$q=dF\in C(J,H^\infty)$ in the chart of §2, geometry.tex:38–75.
The graph is a smooth solution of eq:graph on a closed interval
$0<|J|\le1$ in normalized time. The slices are the physical ones,
$\partial_t=nT+\beta_{\rm sh}$ and
$dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$. Use positive
component norms with $dt,dx$. Set $r=1+\gamma\in[5/3,7/4]$,
$\Delta=r-5/3$, $\vartheta=2r-3=1/3+2\Delta$ and choose **either**
initial face $t_0$ of $J$. Write $e=\|q(t_0)\|_{H^r}$, using
$e_a$ for the frame columns. Start with the temporary bounds
$$
 E=\sup_J\|q(t)\|_{H^r}\le\varepsilon_0,\qquad
 \mathcal I(q,J)=\int_J B^2\,dt\le1 .
$$
The block quantization is spatial in $x$, $\mu_j=2^j$,
$\mathsf S_j=\chi(-\mathrm i\partial_x/\mu_j)$, $\mathsf S_{-1}=0$,
$P_j=\mathsf S_j-\mathsf S_{j-1}$ and $q_j=P_jq$.
Thus $B^2=\sum_{j\ge0}\mu_j d_j^2$ with $d_j=\|q_j(t)\|_\infty$.
The $H^r$ equivalence with the block square norm is uniform in $r$
by Plancherel, finite overlap and $\sum P_j=1$. In particular
$\sum d_j\lesssim E$ by Bernstein and $r-3/2\ge1/6$. Choose
$\varepsilon_0$ within the §2 coefficient ball, uniformly in the
planes. Then $Q(P)\ge3Q_p/4$ and $-H_q^{00}\ge1/2$.

Here are the energy checks relevant to using §6.
The full connection comes from §2 eq:transport and eq:frame-control.
For $v=s_l=\mathsf S_l q$, $v_-=s_{l-1}$ and $\partial=\partial_\alpha$,
the transported matrix derivative
$D_l=\partial Y_l+(U_v\otimes\partial v)Y_l$ satisfies
$$
 D_l-(I-U_v\otimes q_l)D_{l-1}
 =\big(a_{v_-}^2 H_v q_l\otimes\partial v_-
        -a_v^2 H_v\partial v\otimes q_l\big)Y_{l-1}.
$$
After normalization the difference costs $C d_l\Lambda_l$.
Its sum is bounded by $CB^2$ by convolution with $2^{-|l-k|/2}$
on $\sqrt{\mu_k}d_k$. This controls $\mathbf D_\alpha e_a$ in
every slot. The multiplier term in §3 eq:divergence tests
only $S^{\alpha\beta}\,{}^{(e_0)}\pi_{\alpha\beta}/2$ before
the minus sign. This alone would leave the curls of
$\Theta(\cdot,e_b)$ undetermined.

For the time slot use $\partial_t s_l=\mathsf S_l(A^i(q)\partial_iq)$
from eq:solved. For $k>l$, move $\partial_i$ to the kernel or to
$A^i(q)$. The $L^1$ derivative kernel and $L^{3/2}$ value kernel
both cost $C\mu_l$ with $\|\partial_x A^i(q)\|_3\lesssim E$.
For $k\le l$ the cost is $C\mu_k d_k$ on the input. Together
these give $\|\partial_t s_l\|_\infty\lesssim\Lambda_l$.
The second differentiation uses sources.tex:32–50,
$$
 \partial_t^2 q=\partial_i(A^iA^h\partial_hq)
  +dA^i[\partial_tq]\partial_iq-dA^i[\partial_iq]\partial_tq .
$$
Both time rows project the exact evolution. No smoothed slope
is assumed to solve eq:graph.

For example, the spacetime commutator in propagation.tex:227–238,
335–358, on the appropriate half of $J$ at $a=\mu_j^{-1}\le|J|$,
$j\ge1$, is
$$
 [e_c,\mathcal T]w(y)=\int
 \left((e_c^y+e_c^{y'})\mathcal K+
  (\operatorname{div}_{\mathbf g} e_c)(y')\mathcal K\right)
       (w(y')-w(y))\,dV_{\mathbf g}(y').
$$
For $\mathcal K=Z_1-\alpha(y)Z_0$ the derivative includes
$-(e_c\alpha) Z_0$. The mean vanishes in graph volume. The kernel
is bounded by $Ca^{-4}(B(t)^2+B(t')^2+A_a(t))$, where
$A_a(t)=a^{-1}\mathcal I(q,[t,t+\iota a/8]_*)$ on half $\iota$.
At fixed displacement on the support the three time integrals
cost at most $(1+1+1/8)\mathcal I(q,J)$. The support has
four-volume $O(a^4)$. Thus eq:displacements gives an
$L^1_tL^2_x$ cost $C\mathcal I(q,J)\mathfrak D_j(J)$.
This commutator uses differences inside $J$. The ball and
$a>|J|$ use direct flat comparison in §6.

Use §4 eq:displacement-sizes and §6 eq:propagation-norms. For
every closed subinterval $K\subseteq J$ of length $d>0$ put
$$
 \begin{aligned}
 b_l(K)&=\mu_l\sup_K\|q_l\|_2+
                \sum_{\alpha=0}^3\sup_K\|\partial_\alpha q_l\|_2,\\
 c_j(K)&=\mu_j^\gamma\mathfrak D_j(K)
 =\sum_l \mu_l^\gamma b_l(K)
 \begin{cases}
 2^{-(1-\gamma)(j-l)},&l\le j,\\
 2^{-\gamma(l-j)},&l>j .
 \end{cases}
 \end{aligned}                                                     \tag{1}
$$
The weighted ratio costs at most $2^{|j-l|/8}$ for the centered
weights $2^{-|l-j_*|/8}$. Hence the commutator sum on $\ell^2$
costs $C\mathcal I(q,J)H_{\gamma,\omega}(J)$ since
$1-\gamma-1/8\ge1/8$, $\gamma-1/8\ge13/24$.
For the spatial reconstruction commutator in §5
eq:commutator-kernel, the two exponents before these weights
are $3/2-\gamma$ and $1+2\gamma$. In particular the high
input $l>j+3$ returning to the ball or any low output costs
$C\mu_j^{3/2}K_A\mu_l^{-1-\gamma}\|P_lv\|_2$ by $L^1$ on the
product prior to projection. Multiplication by
$\mu_j^{\gamma+(\gamma-1/2)}$ gives the second exponent on
$\mu_l^\gamma\|P_lv\|_2$. Neither commutator requires a gap
depending on $\Delta$.

The unit weights have $\kappa\ge1/4$. Apply §6 eq:propagation
with them and eq:propagated-envelope with the centered weights
on **all of $J$**, setting $j_*=j$ in turn. The exponential
cost is bounded by the temporary mass hypothesis. With
$a_l^0=\mu_l^r\|P_lq(t_0)\|_2$, this gives
$$
 \begin{aligned}
 E+H_{\gamma,1}(J)+W_{\gamma,1}(J)&\lesssim e,\\
 c_j(K)\le c_j(J)&\lesssim C_j,\qquad
 C_j^2=\sum_{l\ge0}2^{-|j-l|/4}(a_l^0)^2,\qquad
 \|C\|_{\ell^2}\lesssim e .
 \end{aligned}                                                     \tag{2}
$$
The slope and all first derivative blocks are included in (1).
The time supremum precedes square summation. No face of $K$
needs small data. Independently $\|c(K)\|_2\lesssim H_{\gamma,1}(K)$
by (1).

## Observations on measurable times and arbitrary outputs

Fix the profiles, the scale constant $C_0=2$ of §8 and the list
$p_t=2$, $1/p_t=1/3$ or $28/p_t\in\{7,8,9,11,12,13\}$, with
$1/p_x=1/2-1/p_t$. Choose the §11 source subdivision, then its
band and profile, then its threshold as in eq:transfer-absorb.
Take a common threshold for this list. Choose the optical
piece budget and $\varepsilon_0$ within these bounds and the
§§2–6 thresholds above. The integer in the source subdivision
is fixed before the optical partitions.

Write $X_j=\mu_j\|q_j\|_{L^2_KL^\infty_x}^2$, $X=\sum_j X_j$.
Assume the card's cuts are admissible for §11 with the original
common interior launch on each piece and both signs. At each
$j\ge1$, $\lambda=2^j$, use either the fixed or the optimized
count. The hypotheses on a common $K$ are
$$
 \begin{aligned}
 N_{j,k_j}&\lesssim 1+\lambda^{1/3}(d+\mathcal J_{k_j}(K)),
       \qquad k_j=\lfloor 2j/3\rfloor,\\
 N_j&\lesssim 1+\lambda^{1/3} R_j,\qquad
 R_j\ge0,\qquad \|R\|_{3/2}\lesssim d^{1/3}X^{2/3}.
 \end{aligned}
$$
In the fixed bound the additive $X$ is absorbed by $1$.
In particular $N_j\lesssim1+(\lambda d)^{1/3}$ in the optimized
bound. These are the only partition inputs.

For $S'\subseteq K$ measurable put $d'=|S'|$. Use
$(Y,L_K)=(V_j,\mathfrak D_j(K))$ of §11 or
$(G,\mathcal E_K(G))$ for any locally $C^1$ complex one-form
through the faces, with finite
$\mathcal E_K(G)=\sup_K\|G\|_2+
\|(\mathbf D^\alpha G_\alpha,dG)\|_{L^1_K L^2_x}$.
There is no restriction on input support. Apply §11
eq:transfer-goal on each piece with its own intersection with
$S'$, using $L_I\le L_K$. For either count $N$ and any fixed
smooth output profile $\Pi=\pi(D_x/\lambda)$ of §11,
$$
 \begin{aligned}
 \|\Pi Y\|_{L^2_{S'}L^\infty_x}^2
 &\lesssim \lambda^2 N\log(1+\lambda d'/N)L_K^2,\\
 \|\Pi Y\|_{L^{p_t}_{S'}L^{p_x}_x}
 &\lesssim\lambda^{2/p_t}\min(N,\lambda d')^{1/p_t}L_K
       \qquad(p_t>2).
 \end{aligned}                                                     \tag{3}
$$
Indeed add squares and use concavity of $\log(1+y)$, or add
ordinary $p_t$ powers using $\sum_I\min(1,\lambda|S'\cap I|)
\le\min(N,\lambda d')$. Shared faces are null sets. Only the
original fields are added, so there is no sum of comparison waves
from different intervals. At zero use $P_0$ and $\lambda=1$,
with cost $C(d')^{1/p_t}L_K$ before squaring by §11's last paragraph.

For $S'=K$ the optimized second line costs
$C d^{a/3}\min(1,(\lambda d)^{2a/3})\lambda^{7a/3}L_K$,
$a=1/p_t$. This formula includes the ball. For
$w,\Theta,\partial q,\Theta(\cdot,e_b)$, full summation
with cost $C d^{a/3}H_{\gamma,1}(K)$ follows when $7a/3\le\gamma$.
Indeed for $z=p_x<\infty$ telescope $\int|\mathsf S_j Z|^z$
for a fixed field $Z$. Taylor remainders and the ball cost
$C\|Z\|_z^{z-2}\sum_j\|P_j Z\|_z^2$. In the linear term use
annular inversion to write $P_jZ$ as a spatial divergence with
cost $C\mu_j^{-1}$ and integrate by parts. The resulting sum
is bounded by the same expression by summing
$2^{l-j}\|P_lZ\|_z\|P_jZ\|_z$ over $l<j$. Divide and use the
triangle inequality in $L^{p_t/2}_K$. This includes $a=8/28$
at $\gamma=2/3$. At $a=1/3$ there remains $1/9$ at that order.
No full $L^3_K L^6_x$ bound follows this way.

## The mass bound

Take $S'=K$. Divide the last entry of $P_j V_j$ by $\lambda$
before squaring and multiplying by $\lambda$. By (2)–(3),
$$
 X_0\lesssim d C_0^2,\qquad
 X_j\lesssim\lambda^{-\vartheta} c_j(K)^2
     N_j\log(1+\lambda d/N_j)\quad(j\ge1).                          \tag{4}
$$
Here $C_0$ with the block index means the envelope at zero.
The power is $1-2\gamma=3-2r$. For a time subset use $d'$
in the logarithm, keeping the count from $K$.

For any output set $U\subseteq\mathbb N_0$ put
$g_\vartheta(y)=y^{-\vartheta}\log(1+y)$,
$z_j=\sqrt{1+j}\,\mu_j^{-\Delta} C_j$. In (4) bound the
logarithm by $\log(1+\lambda d)$, then split the count. The
constant part costs $C d^\vartheta\sum_{j\in U}g_\vartheta(\mu_jd)C_j^2$
including the ball since $\log(1+d)\simeq d$. The excess costs
$$
 C\sum_{j\in U,\ j\ge1}
 R_j \mu_j^{-2\Delta}\log(1+\mu_j d)C_j^2 .
$$
On bounding the logarithm by $C(1+j)$, Hölder with $3/2,3$
gives
$$
 d^{-\vartheta}\sum_{j\in U}X_j\lesssim
 \sum_{j\in U}g_\vartheta(\mu_j d)C_j^2+
 d^{(1-\vartheta)/3}(d^{-\vartheta}X)^{2/3}
                 \|z\|_{\ell^6(U)}^2 .                            \tag{5}
$$
The mass on the right is the **full** mass, even for a single
output. The first coefficient is uniformly bounded since
$1/3\le\vartheta\le1/2$. On the squared sequences,
$$
 z_j^2\le\sum_l(1+|j-l|)2^{-|j-l|/12}
                  (1+l)\mu_l^{10/3}\|P_lq(t_0)\|_2^2 .
$$
Indeed $2\Delta\le1/6$ leaves at least $1/12$ of the decay in
(2). Convolution on $\ell^3$ yields $\|z\|_6\lesssim Z_0$ with
$Z_0=\|(\sqrt{1+l}\,\mu_l^{5/3}\|P_lq(t_0)\|_2)_l\|_6$.
The diagonal gives the reverse comparison. At $\Delta=0$,
(5) for all outputs and Young's inequality give
$X\lesssim d^{1/3}e^2+d Z_0^6$ under the temporary hypotheses.
This explains why the sufficient weight is in $\ell^6$ in
addition to the original $\ell^2$ trace. For example the sparse
sequence $a_{2^m}^0=2^{-m/2}$ at equality has finite unweighted
square norm and infinite $Z_0$. A bound for all unweighted
traces is missing. No equality flow theorem is used here.

For the strict estimate keep the logarithm on the excess until
using
$$
 \lambda^{-2\Delta}\log(1+\lambda d)
 \le C\Delta^{-1}d^{2\Delta}.
$$
At $y=\lambda d\le1$ use $\log(1+y)\le y$. Above one use
$\log(1+y)\le\log 2+(y^{2\Delta}-1)/(2\Delta)$.
Thus (4) directly gives a second subset estimate
$$
 d^{-\vartheta}\sum_{j\in U}X_j
 \lesssim \|C\|_{\ell^2(U)}^2+
      \Delta^{-1} X^{2/3}\|C\|_{\ell^6(U)}^2 .                    \tag{6}
$$
For fixed positive gap this alone supplies normalized tails on
every $K$ for a Cauchy family of traces. For outputs $j>L$
split (2) at $l=L/2$. The low part of the squared sum costs
$C2^{-L/8}e^2$, and the rest costs the squared input tail times
a fixed constant. These go to zero uniformly by compactness of
the trace family with its limit. One cannot deduce such tails
for an arbitrary bounded family by this argument.

For all outputs $\|C\|_6\le\|C\|_2\lesssim e$. The term
$C\Delta^{-1}d^\vartheta e^2 X^{2/3}$ is at most
$X/2+C'\Delta^{-3}d^{3\vartheta}e^6$ by Young's inequality.
Consequently
$$
 X\lesssim d^{2r-3}e^2+\Delta^{-3}d^{1+6\Delta}e^6 .               \tag{7}
$$
This argument includes zero data and zero mass without division.

**Continuity.** All constants in (2) and (7) are now fixed
independently of $\Delta$, apart from the displayed power.
Exhaust $J$ from $t_0$ in the chosen direction. On each segment
where the temporary bounds hold, apply the argument with this
segment as both $J$ and $K$. If $e\le c\sqrt\Delta$, the two
upper bounds are $C_E c\sqrt\Delta$ and $C_X(c^2\Delta+c^6)$.
Choose $c$ so that even at $\Delta=1/12$ they are at most
$\varepsilon_0/2$ and $1/2$, also $c\sqrt\Delta<\varepsilon_0$.
The initial values are $e,0$. The running supremum is continuous
by $H^r$ continuity. For a given smooth branch Bernstein gives
$\sum_{j>L}\mu_j d_j(t)^2\lesssim 2^{-2L}\sup_J\|q\|_{H^3}^2$,
so $B^2$ is continuous and the integral continuous in the moving
face. First contact with either threshold is excluded. Reapply
(1)–(7) on $J$ for every $K$ with the same $t_0$ and $e$.
The §2 margin persists. On two halves from an interior data slice
apply this separately, adding masses across the slice.

For $e>0$ the excess relative to $d^\vartheta e^2$ is at most
$C\Delta^{-3}d^{2\vartheta}e^4$. The threshold $c\sqrt\Delta$
permits $C c^4/\Delta$ here. Taking $e\le c\Delta^{3/4}$
makes the coefficient uniform. High Sobolev norms were used for
legitimacy and continuity only. The estimates hold uniformly for
smooth **exact** solutions with these initial bounds, independently
of approximation index. They give no continuation of the
regularized equation used in a construction.

## The short comparison input

At $\gamma=2/3$ work under the temporary bounds alone. Put
$k_l=\lfloor 2l/3\rfloor$. In
$\Lambda_k/\sqrt{\mu_k}=\sum_n 2^{-|n-k|/2}\sqrt{\mu_n}d_n$
use Cauchy–Schwarz with this summable kernel, then integrate.
Use (3)–(4) with the **fixed** count, $c_l(K)\lesssim C_l$
and $\log(1+\mu_ld)\lesssim 1+l$. This gives
$$
 \mathcal J_k(K)\lesssim\sum_n2^{-|n-k|/2}X_n,\qquad
 X_l\lesssim(1+l)C_l^2
       \big(\mu_l^{-1/3}+d+\mathcal J_{k_l}(K)\big) .              \tag{8}
$$
The second bound includes $l=0$ directly. For the window of
[L32](../tex/uniqueness.tex), eq:path-window, take
$d\le(1+j)^{-1}$, $2/3<a<1$, $1<b<3a/2$,
$v=q(t_0)$ and
$$
 \omega_{jl}=\max(1,\sqrt{1+l}\,2^{-(l-aj)_+/32},2^{(l-j)_+/32}),
 \qquad R_j(v)=\|v\|_{H^{5/3}}+\sup_l\omega_{jl}a_l^0 .
$$
Here $R_j(v)$ is a trace size, separate from the count sequence.
Apply the weight **after** (2). The quotient is at most
$\sqrt{1+|l-n|}\,2^{|l-n|/32}$, so $\sup_l\omega_{jl} C_l
\lesssim R_j(v)$. For $Y=\max_{l\le aj}(1+l)X_l$,
the first part of (8) at $l\le bj$ gives
$\mathcal J_{k_l}(K)\lesssim Y/(1+l)+2^{-(a-2b/3)j/2} X$.
Use $1+l\lesssim(1+n)(1+|n-k_l|)$ for $n\le aj$.
Thus $X_l\lesssim C_l^2(1+Y)$ up to $bj$, whence
$Y\lesssim R_j(v)^2(1+Y)$. Above $bj$ sum the bound
$C(1+l)2^{-(l-j)/16}R_j(v)^2$, using $X\le1$.
For small $R_j(v)$ this gives $X\lesssim R_j(v)^2$ and (2)
also propagates $R_j$ uniformly. This argument applies to the
**exact smooth launches** once supplied, with no $Z_0$ hypothesis
on the competitor. The strict reference alone has
$\sup_l\sqrt{1+l}\,\mu_l^{5/3}\sup_J\|P_lq\|_2
\lesssim\Delta^{-1/2}e$ by (2).

## Stress test and subsequent uses

The following rechecks [L25](../tex/counting.tex):631–697 for
the **scalar** positive estimates. It allows the cutoff to
change even from piece to piece. On unit time let $A=3/2$,
$L\ge2$, $0<\delta_*<1/4$,
$$
 S_i=\delta_*64^{i-L},\qquad n_1=0,\qquad
 n_{i+1}=\left\lceil A n_i+\tfrac12\log_2(1/S_i)\right\rceil,
 \qquad R=1+n_L .
$$
Use $\Delta=0$ or $1/R$ for $L$ sufficiently large. Assign
constant numbers $\mu_{n_i}d_{n_i}^2=S_i$ and
$(a_{n_i}^0)^2=(\mu_{n_i}^{\gamma}b_{n_i})^2=S_i^{1/3}/(1+n_i)$,
zero elsewhere. With $c_j$ defined by (1), the bounds on $c,C$
in (2) hold by convolution and Cauchy–Schwarz with the centered
weights. The ball obeys (4).
For $i>1$, set $j=n_i$, $\lambda=2^j$, $P_*=\mu_{n_{i-1}}$.
Every admissible piece of length $t$ with $M\ge P_*$
satisfies $t\lesssim\lambda/P_*^2$ from the first cost.
For $M<P_*$ the second cost gives
$t\lesssim P_*/(\lambda S_{i-1})$ since
$\Lambda_k\ge M\sqrt{S_{i-1}/P_*}$.
Both bounds are $O(\lambda^{-1/3} S_{i-1}^{-2/3})$ by the
recursion. Since $t/\log(1+\lambda t)$ increases and the
logarithm at this upper length dominates $1+j$,
$$
 \frac{t S_i}{\log(1+\lambda t)}
 \lesssim\lambda^{-1/3}\frac{S_i^{1/3}}{1+j}
 \lesssim\lambda^{-\vartheta} c_j^2 .
$$
Here $S_i/S_{i-1}=64$ and $\lambda^{2\Delta}\le4$.
Hence (4) holds on the pieces, and adding and using concavity
gives (4) for their union.

Take $\delta_*$ fixed small, or $\delta_*=A^{-vL}$ with
$0<v<3/2$. Then $1+n_i\simeq_v L A^{i-2}$ for $i\ge2$ by
iteration, as the first increment is comparable to $L$ and
every later increment is $O_v(L)$ apart from the factor $A$
on $n_i$. Thus $R\simeq_v L A^L$. Summing geometrically from
the last term gives
$\sum_l(a_l^0)^2\simeq_v\delta_*^{1/3}/R$ because $A/4<1$
and the first term costs proportionally $O_v(L(A/4)^{L-1})$.
Also $X\simeq Z_0^6\simeq\delta_*$. At equality fixed mass
can coexist with vanishing unweighted trace. For $\Delta=1/R$
and any $\xi<3/4$ take $\max(0,6\xi-3)<v<3/2$. Then the trace
norm is $o(\Delta^\xi)$ but the mass ratio to its square grows
as $R\delta_*^{2/3}\to\infty$. Thus the positive estimates
alone cannot justify a uniform quadratic bound at $c\sqrt\Delta$.
No graph evolution or saturation of actual waves is asserted.

The comparison with [L25](../tex/counting.tex), eq:cnt-times,
eq:cnt-block, eq:cnt-finite and eq:cnt-trace through eq:cnt-gap,
and [L36-01](L36-01-mass.md) (6)–(9) agrees at weight $1/2$.
The strict subset estimate (6) suffices for completion. The
logarithmic modulus at equality is outside the frozen scope.
The dependencies checked against [L36-05](L36-05-result.md)
are as follows.

* [L26](../tex/higher.tex):420–441,561–624 and
  [L28](../tex/jacobi.tex):105–113,153–217 use (1) and (3)
  under temporary bounds. The Jacobi test starts at $(8,8,12)/28$,
  transfers $1/28$ from the highest input to the lowest and
  retains $2^{-(\max-\min)/12}$ on the three indices. The two
  graph minima pay $d^{2\Delta}$ since $2a/3\ge\Delta$. Invert
  the projected spatial gradient on the test annulus. Its ball
  uses the $L^6_x$ representative separately. None of these
  steps uses a full $L^3_K L^6_x$ bound on a differentiated slope.
* [L27](../tex/construction.tex):582–647 uses (2), (7)
  **after** passage to an exact smooth solution on every
  existing segment. Integer control and smooth restart are
  additional inputs. [L29](../tex/comparison.tex):77–113,287–306
  allows $c\sqrt\Delta$ with a fixed reduction for restart.
  For smooth approximations at a closed threshold use the
  contractive, compatible spatial data cutoff of
  [L31](../tex/completion.tex):295–308. The given profile
  $\chi$ need not be contractive.
* [L31](../tex/completion.tex):206–291,513–533 and
  [L35](../tex/flow.tex):401–439 need the output tails and
  the local $c_j(K)$ in (4) to change order. For $5/3<b<2$
  use $\mu_j^{b-1}\mathfrak D_j(K)$ when the higher energy is
  available. The resulting coefficient after dividing by
  $d^{2b-3}$ is bounded by
  $C y^{3-2b}(1+y^{1/3})\log(1+y)$ at $y=\mu_j d$.
  [L34](../tex/assembly.tex):369–380,625–632 uses
  $c\Delta^{3/4}$ for uniform chart constants.
* [L32](../tex/uniqueness.tex):493–582,840–849 and
  [L33](../tex/local.tex):712–766 use the temporary estimates
  in (8) and the strict reference bound. Existence of these
  short comparison solutions and stability in the weak norms
  remain separate steps.

No unsupported implication appeared in the stated strict mass
claim given the partitions. The first open unweighted inference
at $r=5/3$ is $X\lesssim d^{1/3}e^2$ under the temporary
hypotheses. The scalar test limits this summation argument only.
