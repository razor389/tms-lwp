# L10-01 · Completion, time flux and comparison at a fixed final time

24 December 2026 · Independent calculation for [L10](L10.md) · Review pending

## Result and quantifiers

(L10.1)–(L10.3) hold at every $s>8/3$ for sufficiently small
lower slope norm. Uniqueness includes all timelike distributional
solutions with the same traces in the continuous slope class.
The estimates also give strong convergence in the mass norm.
At $s=8/3$ this argument uses a weighted data space, with a
condition on competing traces specified below.

Use the [plane chart](../notes/notation.md) $y=C_pX$ renamed $(t,x)$,
$|p|\le A_1$, $Q_p\ge q_1>0$, $I=[-1,1]$. The unknown is
$q=dF$, $P=p+C_p^T q$. Take real compatible data
$v=(F_1,\partial_x F_0)\in H^a(\mathbb R^3)$ with
$$
 a=s-1,\qquad \gamma=\min(s-2,3/4),\qquad \rho=1+\gamma,\qquad
 \delta_*=\gamma-1/2,\qquad e(v)=\|v\|_{H^\rho}.
$$
Use positive norms of all four components in $dx,dt$. Let
$D_x=-\mathrm i\partial_x$, $\mu_j=2^j$,
$\mathsf S_j=\chi(D_x/\mu_j)$ with the fixed real even smooth
cutoff, $P_0=\mathsf S_0$, $P_j=\mathsf S_j-\mathsf S_{j-1}$ for
$j\ge1$. Set
$$
 \begin{aligned}
 Z(v)&=\|(\sqrt{1+j}\,\mu_j^{5/3}\|P_jv\|_2)_j\|_{\ell^6},\\
 \mathfrak a_\gamma(v)&=e(v)+\mathbf 1_{\{\gamma=2/3\}}Z(v),\\
 X_a(q)&=\|(\mu_j^a\sup_I\|P_jq\|_2)_j\|_{\ell^2},\qquad
 Z_I(q)=\|(\sqrt{1+j}\,\mu_j^{5/3}\sup_I\|P_jq\|_2)_j\|_{\ell^6}.
 \end{aligned}
$$
Omit every indicated endpoint term in the strict range. Require
$\mathfrak a_\gamma(v)\le\epsilon$. Data convergence means $H^a$
convergence, with $Z$ convergence of the difference at equality.
The solution map is continuous into $X_a$, additionally into $Z_I$
at equality, and into $C(I,H^a)$. For $F_0\in H^s$ use the extra
initial height ball, with convergence there, to obtain continuity
into $C(I,H^s)\cap C^1(I,H^{s-1})$. Otherwise recover the height
modulo a constant. For the same plane,
$$
 \sup_I\|q^1-q^0\|_2\le C\|v^1-v^0\|_2,\qquad
 X_a(q)\le C_a\|v\|_{H^a},\qquad Q(P)\ge3Q_p/4 .                 \tag{F1}
$$

At a strict exponent the competing perturbation slope need only
be $C_tH^\rho$, even if $a>\rho$. At equality take $C_tH^{5/3}$
and, for instance, continuity also in $Z$. The precise weaker
sufficient hypothesis for the global comparison here is a small
uniform $Z$ bound in a relative neighborhood of each time of
agreement, with no weighted modulus required. No mass, extra
time derivative or approximation hypothesis is made on competitors.

Constants allow $A_1,q_1$, the fixed profiles, indicated orders
and a lower bound on $\gamma-2/3$ in strict estimates. The data
threshold may decrease by fixed factors for comparison, chart
transfer and restart. It is independent of higher norms, time
direction, cutoff, mesh, plane in the family and order above the
lower norm. Only estimates from the reviewed smooth theory listed
at the end are used. In particular we use the uniform slope
comparison of [L9-04 (3)](L9-04-result.md). Its proof uses a
Jacobi estimate on exact smooth graphs. No Jacobi or frame
estimate on a competing rough solution will be required. In the
smooth argument a multiplier deformation tensor alone would miss
the curl terms $\Theta_{\nu\beta}\mathbf D_\mu e_a^\beta-
\Theta_{\mu\beta}\mathbf D_\nu e_a^\beta$ of $\Theta(\cdot,e_a)$.
The use of the full connection in [L9-01](L9-01-construction.md)
is confined here to the reviewed smooth input.

## Completion at fixed plane

For a compatible smooth trace $v\in H^\infty$ write $q=\mathcal U(\cdot)v$.
For $m$ an integer strictly above $a$, let
$d_l=\mu_l^a\|P_l v\|_2$, $d_j^{\rm out}=\mu_j^a\sup_I\|P_j q\|_2$.
The exact solution from $\mathsf S_jv$ has $\dot H^m$ norm controlled
by $\|\mathsf S_jv\|_{\dot H^m}$, and the difference is controlled
in $C_tL^2_x$ by $\|(1-\mathsf S_j)v\|_2$.
This uses [L9-04 (2)–(5)](L9-04-result.md) on two genuine solutions.
The cutoff preserves compatibility, and grows $\mathfrak a_\gamma$
by at most $C_\chi=\max(1,\|\chi\|_\infty)$ by Plancherel. On
$j\ge1$ invert $m$ derivatives at output $j$ on the smoother
solution. The two input sums from telescoping give
$$
 d_j^{\rm out}\lesssim_m
 \sum_{l\ge j}2^{-a(l-j)}d_l+
 \sum_{0\le l\le j}2^{-(m-a)(j-l)}d_l .                            \tag{F2}
$$
At $j=0$ use $\sup_I\|q\|_2\lesssim\|v\|_2\le\sum_l2^{-al}d_l$.
There is no inverse derivative on the ball. The first kernel
would lose summability at $a=0$, the second at $m=a$.

With $(w_j,r)=(1,2)$, or $(\sqrt{1+j},6)$ at $a=5/3$, multiplying
by $w_j$ costs a ratio at most $\sqrt{1+|j-l|}$. For
$0<c<\min(a,m-a)/2$ and $L\ge2$, Young's inequality gives
$$
 \|(w_jd_j^{\rm out})_{j\ge L}\|_r\lesssim_{a,m,c}
    \|(w_ld_l)_{l\ge L/2}\|_r+2^{-cL}\|(w_ld_l)_l\|_r .          \tag{F3}
$$
Indeed $l<L/2$ forces $j-l>L/2$. For any convergent sequence of
data the right hand sides tend to zero uniformly as $L\to\infty$,
by convergence of the block sequences and finite tails of each
fixed element. Thus both tails of any pair of outputs are small.
For $j<L$ the difference costs at most
$C\|v^1-v^0\|_2\|(w_j\mu_j^a)_{j<L}\|_r$ by (3) of L9-04.
Fix $L$ before letting the data distance go to zero.

Approximate by smooth compatible data, for instance $\mathsf S_jv$,
which converge by dominated convergence on blocks. Spatial
gradients remain gradients, using primitives modulo constants.
For any convergent approximations all sufficiently late inputs
meet the smooth hypotheses with spare room. The preceding argument
makes the solutions Cauchy. Plancherel, finite overlap and the
block sum one give $\sup_I\|q\|_{H^a}\lesssim_a X_a(q)$.
The resulting continuous Sobolev limit therefore identifies every
block, and (F3) gives convergence in the stated norms. Interleaving
two sequences gives independence. Passing (F1)–(F3) blockwise
and repeating the finite and tail comparison on rough inputs
proves continuous dependence. In particular
$$
 Z_I(q)\lesssim Z(v)\quad(\gamma=2/3),\qquad
 \sup_I\mathfrak a_\gamma(q(t))\le C_*\mathfrak a_\gamma(v) .    \tag{F4}
$$
Uniform weighted tails and continuity on finitely many blocks
also give continuity in $Z$ in time. On a uniformly small
weighted data ball, $H^{5/3}$ convergence alone still gives
$X_{5/3}$ convergence by the unweighted part of (F3).

Write $P_v=p+C_p^Tv$, $a_v=Q(P_v)^{-1/2}$,
$\mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v$,
$H_v=\mathbf g_v^{-1}$, $\ell=C_p^{-T}p$. The determinant and
the transformed flux are
$$
 \varrho_v=\sqrt{Q(P_v)/Q_p},\qquad
 dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g,\qquad
 \mathcal P(v)=C_p a_v m^{-1}P_v,\qquad d\mathcal P_v=a_v H_v .
$$
For the derivative, the rank-one inverse in physical coordinates
is $m^{-1}-a_v^2(m^{-1}P_v)\otimes(m^{-1}P_v)$. Conjugate by
$C_p,C_p^T$. The physical coordinate divergence becomes
$\partial_\alpha\mathcal P^\alpha(q)$ since the chart is
constant linear. There is no extra volume density in this flux.
The smooth convergence in $C_tH^a$ implies uniform convergence
in $t,x$ by $\rho>3/2$, so the margin in (F1) passes throughout
$I$. On the small coefficient ball $\mathcal P(q)-\mathcal P(0)$
converges in $C_tL^2_x$. Thus both the divergence equation and
the spacetime curl pass in distributions.

Set $F(t)=F_0+\int_0^t q_{\rm t}(r)\,dr$ with the subscript
$\mathrm t$ denoting the time component. The mixed curl and the
spatial trace give $\partial_xF=q_{\rm sp}$, and
$\partial_t F(0)=F_1$. A different primitive gives only a fixed
constant. For $F_0\in H^s$,
$$
 \sup_I\|P_0 F\|_2\le\|P_0F_0\|_2+\sup_I\|P_0 q_{\rm t}\|_2,\qquad
 \mu_j\|P_j F(t)\|_2\lesssim\|P_j q_{\rm sp}(t)\|_2\quad(j\ge1).
$$
Hence $\|F\|_{X_s(I)}\lesssim_s\|P_0F_0\|_2+X_a(q)$.
The same bounds on differences and the formula for $\partial_t F$
give the asserted continuity, including convergence of the two
traces. At equality the weighted slope convergence is a separate
part of the initial topology.

## Time flux and the cutoff error

Here let $v$ be **any** compatible distributional solution slope
in $C(J,H^\rho)$ on a compact time interval with
$E=\sup_J\|v\|_{H^\rho}$ sufficiently small. This applies to
the constructed slopes and locally at a time of agreement for
a competitor. The coefficient ball can be chosen convex with
$Q(P_v)\ge Q_p/2$, $-H_v^{00}\ge1/2$ and bounded derivatives,
including all $\mathsf S_j v$ by Sobolev and Plancherel.
Consider the signed time flux and the spatial components
$$
 \mathcal M(v)=(\mathcal P^0(v)-\mathcal P^0(0),v_{\rm sp}),\qquad
 d\mathcal M_v=
 \begin{pmatrix} a_v H_v^{00}& a_v H_v^{0l}\\ 0&I_3\end{pmatrix}.
$$
The first entry is negative and uniformly separated from zero.
The sign follows also from $T=-nH_v\,dt$, $n^{-2}=-H_v^{00}$.
Fixing the spatial components, strict monotonicity gives inversion
on the image. The inverse derivative is bounded and continuous
in $L^\infty_x$ along this path.

For each spatial flux apply spatial smoothing to $v$ and use
convergence in $C_tL^\infty_x$ and $C_tH^1_x$. The ordinary chain
rule passes to $\partial_i\mathcal P^\alpha(v)=
a_v H_v^{\alpha\beta}\partial_i v_\beta$ in $C_tL^2_x$.
The divergence and mixed curl hence give
$$
 \partial_t\mathcal M(v)=
 (-\partial_i\mathcal P^i(v),\partial_x v_{\rm t})\in C(J,L^2).
$$
The constant subtraction puts $\mathcal M(v)$ itself in $C_tL^2$.
Integrating the distributional equality gives $C^1(J,L^2)$
with one-sided derivatives at closed ends. For a time increment
$h$ the difference of the two values of $\mathcal M$ equals
$$
 \left(\int_0^1 d\mathcal M_{v(t)+r(v(t+h)-v(t))}\,dr\right)
                  (v(t+h)-v(t)).
$$
This averaged matrix retains its triangular form and lower bound.
Its inverse converges in $L^\infty_x$ to $(d\mathcal M_{v(t)})^{-1}$.
Dividing by $h$ thus recovers $v\in C^1(J,L^2)$ and
$$
 \partial_t v=\mathsf A^i(v)\partial_i v,\qquad
 \mathsf A^i(v)=
 \begin{pmatrix}
 -2H_v^{0i}/H_v^{00}&-H_v^{il}/H_v^{00}\\
 \delta^i_k&0
 \end{pmatrix},\qquad k,l\in\{1,2,3\}.                           \tag{F5}
$$
Both off-diagonal contributions in the trace coincide by mixed
curl. Dropping the shift would change the first row. The argument
reverses by the same chain rules for a compatible slope satisfying
(F5). This passage uses the original nonlinear flux.

For $z_j=\mathsf S_j v$ the velocity defect is exactly
$$
 \begin{aligned}
 f_j&=\partial_t z_j-\mathsf A^i(z_j)\partial_i z_j\\
    &=[\mathsf S_j,\mathsf A^i(v)]\partial_i v
       +(\mathsf A^i(v)-\mathsf A^i(z_j))\partial_i z_j,\\
 \|f_j\|_{C(J,L^2)}&\lesssim
        (|p|+E)E^2\mu_j^{-\nu},\qquad \nu=2\gamma-\tfrac12
                                           \in[5/6,1].             \tag{F6}
 \end{aligned}
$$
Here $z_j\in C^1(J,H^\infty)$ for fixed $j$. The spatial curl
and mixed curl are preserved. The lower three defects vanish.
The fixed spatial Fourier cutoff commutes with $\partial_t$.
The product in (F5) is an ordinary pointwise
product, with no paraproduct or spectral truncation of its output
before applying $\mathsf S_j$. In particular $z_j$ need not
solve the divergence equation.

To verify (F6), differentiating the inverse metric in the state
gives $|d\mathsf A|\lesssim |p|+E$ on the segments involved.
Let $K_j(y)=\mu_j^3 K(\mu_j y)$ be the spatial kernel. The first
term integrates
$$
 K_j(y)\big(\mathsf A^i(v(x-y))-\mathsf A^i(v(x))\big)
                 \partial_i v(x-y)
$$
in $dy$, while $v-z_j$ in the second uses the same translation
difference because $\int K_j=1$. Decompose the slope difference
at input $k$ and the differentiated slope at input $l$.
For $P_kv$ the translation difference costs
$C\min(1,\mu_k|y|)$ in $L^2$ or $L^\infty$ by smooth enlarged
cutoffs. Its integral against $|K_j|$ costs
$C\min(1,2^{k-j})$. The derivative costs $C\mu_l$, also with
the extra $\mathsf S_j$ on that input. Put the lower frequency
in $L^\infty_x$, using $\mu_{\min(k,l)}^{3/2}$. With
$d_k(t)=\mu_k^\rho\|P_k v(t)\|_2$, after removing $C(|p|+E)$
the full bound is
$$
 \begin{aligned}
 &\sum_{k,l\ge0}
 \min(1,2^{k-j})\,\frac{\mu_{\min(k,l)}^{3/2}\mu_l}
                   {\mu_k^\rho\mu_l^\rho}\,d_k(t)d_l(t)\\
 &=\sum_{k,l\ge0}\min(1,2^{k-j})\mu_k^{-\nu}d_k(t)d_l(t)
 \begin{cases}
  2^{-\gamma(l-k)},&k\le l,\\
  2^{-(3/2-\gamma)(k-l)},& k>l .
 \end{cases}
 \end{aligned}
$$
Since $0<\nu\le1$ the first two factors on the last line are
at most $\mu_j^{-\nu}$. Young and $\sum_k d_k(t)^2\lesssim E^2$
give the estimate **before** taking the time supremum. This covers
both signs of spatial frequency, the ball and arbitrary return
to low output by comparable high inputs. No half-wave splitting
or space-time summation over propagation intervals enters here.

We use also a consequence for individual time derivatives.
Use $P_l=\mathsf S_l-\mathsf S_{l-1}$ and add the two commutator
bounds by the triangle inequality, with only the ball at $l=0$.
Then
$$
 \begin{aligned}
 \mu_l^\gamma\|P_l\partial_t v(t)\|_2
 &\le \mu_l^\gamma\|\mathsf A^i(v)\partial_i P_l v\|_2
        +\mu_l^\gamma\|[P_l,\mathsf A^i(v)]\partial_i v\|_2\\
 &\lesssim d_l(t)+(|p|+E)E^2\,\mu_l^{-\delta_*}.                 \tag{F7}
 \end{aligned}
$$
In particular uniform tails for $\mu_l^\rho\sup_J\|P_lv\|_2$
in $\ell^2$, or weighted $\ell^6$ at equality, give the same
tails one order down for all coordinate derivatives, with the
supremum still inside the sum. The solved equation gives convergence
in $C_tL^2$ of $\partial_t q$ under the data convergence above,
so the derivative converges also in $X_\gamma$. No such block
supremum bound was assumed to derive (F6) for the competitor.

## Mass on either side of the trace

Return to $v=q(0)$. Let $K$ be a closed interval of length
$h>0$ in either $[-1,0]$ or $[0,1]$. Write
$$
 \mathcal I_\sigma(q,K)=
 \sum_{j\ge0}\mu_j^{2\sigma}\|P_jq\|_{L^2(K,L^\infty_x)}^2,\qquad
 \mathcal I=\mathcal I_{1/2},\qquad \vartheta=2\gamma-1 .
$$
For each block convergence in $C_tL^2$ gives convergence in
$C_tL^\infty_x$ by Bernstein. Fatou and [L7-04 (1)](L7-04-result.md)
therefore give
$$
 \mathcal I(q,K)\lesssim
 h^\vartheta e(v)^2+\mathbf 1_{\{\gamma=2/3\}} h Z(v)^6 .           \tag{F8}
$$
At equality use approximations convergent also in $Z$. Fatou
alone would give no control of escaping mass in the approximations.

For $\gamma>2/3$ take $\eta=(\gamma-2/3)/2$, $\sigma=1/2+\eta$.
L7 uses $\gamma_\sigma=\sigma+(1-\sigma)/(2(1+\sigma))$ with
$0<\gamma_\sigma'=1-(1+\sigma)^{-2}<1$, so
$\gamma-\gamma_\sigma\ge(\gamma-2/3)/2$. With the threshold
chosen also for this new gap, the same smooth graphs have
$$
 \mathcal I_{\ge L}(q,K):=\sum_{j\ge L}\mu_j
                     \|P_jq\|_{L^2(K,L^\infty)}^2
 \lesssim 2^{-2\eta L}h^{\vartheta-2\eta} e(v)^2 .
$$
This gives strong mass convergence on both halves in the strict
range. At equality any $\eta>0$ loses the required L7 inequality
on $\gamma_\sigma$.

Here is a tail proof retaining $h^\vartheta$, including equality.
On a smooth graph put
$$
 b_l(K)=\mu_l\sup_K\|P_l q\|_2+
           \sum_{\alpha=0}^3\sup_K\|P_l\partial_\alpha q\|_2,
 \qquad c_j(K)=\mu_j^\gamma\sum_l\min(1,\mu_l/\mu_j)b_l(K).
$$
The kernel on $\mu_l^\gamma b_l$ is $2^{-(1-\gamma)(j-l)}$
for $l\le j$ and $2^{-\gamma(l-j)}$ for $l>j$. Thus (F2)–(F3)
at order $\rho$ and (F7) give uniformly vanishing $\ell^2$ tails
of $c$, and uniformly vanishing $\ell^6$ tails of
$$
 z_j^*=\sqrt{1+j}\,2^{-j(\gamma-2/3)}c_j .
$$
For the latter use the bounded weight and $\ell^2\subset\ell^6$
in the strict case. At equality apply the ratio argument of (F3)
to the kernel above and the weighted bound in (F7). These tail
statements concern a convergent data sequence and are uniform in
$K$ since one can use each whole half on the right.

Restrict the first step of [L7-04 (7)](L7-04-result.md) to
$j\ge L\ge1$ at $\sigma=1/2$. The unit contribution to the count
costs $C\mu_j^{-\vartheta}\log(1+\mu_j h)c_j^2
\lesssim h^\vartheta c_j^2$. The excess contributes
$CR_j(z_j^*)^2$ by $1/3-\vartheta=-2(\gamma-2/3)$.
The same L7 count has
$\|R\|_{\ell^{3/2}}\lesssim h^{1/3}\mathcal I(q,K)^{2/3}$
under its smooth small mass bound. Hölder in the restricted sum
now gives
$$
 \mathcal I_{\ge L}(q,K)
 \lesssim h^\vartheta\|c_{\ge L}\|_2^2+
      h^{1/3}\mathcal I(q,K)^{2/3}\|z^*_{\ge L}\|_6^2.              \tag{F9}
$$
The norms on the right are sequence norms. By (F8),
$1/3+2\vartheta/3\ge\vartheta$ suffices to make (F9)
$o_{L\to\infty}(1)h^\vartheta$ uniformly. For the finitely many
low blocks of a difference the cost is at most
$C_L h\|q^1-q^0\|_{C_tL^2_x}^2$, including the ball.
These estimates first give the Cauchy property on smooth sequences.
Fatou for the difference against each fixed approximant and the
same tail bounds passed to the limit give
$$
 \sup_K h^{-\vartheta}\mathcal I(q_b-q,K)\longrightarrow0
                                                                   \tag{F10}
$$
for convergent data, including rough data by (F3), (F7) and
approximation. In particular the mass on each half converges,
by the triangle inequality for its square root. A crossing
interval splits into two contributions at zero. All L7 counts
are internal to each smooth graph. No propagation interval is
shared between two compared evolutions.

## One comparison for each increment

Let $\epsilon_0$ be an allowed smooth comparison radius in
$\mathfrak a_\gamma$, and take $C_*\ge1$ in (F4) also valid
for all smooth inputs of this size. Fix $r>0$ so
$C_* C_\chi r<\epsilon_0/2$, further decreasing it for the
coefficient ball in (F5)–(F6). Take the original data so small
that $\sup_I\mathfrak a_\gamma(q)<r/4$. Suppose on the closed
interval $J_t$ between $0$ and $t$, $|t|\le1$, the competing
slope $v$ satisfies $\sup_{J_t}\mathfrak a_\gamma(v)\le r$.
Use $z=z_j=\mathsf S_jv$ and denote the intermediate time of
(L10.3) by $r'$ to keep $u$ reserved for optical functions.
For $Y_j(r')=\mathcal U(t-r')z(r')$ the two smooth traces
$$
 z(r'+d),\qquad \mathcal U(d)z(r')
$$
are compatible, with $\mathfrak a_\gamma$ sizes at most
$C_\chi r$ and $C_*C_\chi r$ respectively. Here $r',r'+d\in J_t$.
The spatial primitive at restart need only be fixed modulo
constants. On the common evolution interval from $r'+d$ to $t$
smooth uniqueness, e.g. [L9-01 (C10)](L9-01-construction.md),
gives
$$
 Y_j(r')=\mathcal U(t-r'-d)\mathcal U(d)z(r').
$$
Indeed every intermediate time lies within one unit of $r'$
and of $r'+d$, even when stepping away from the target. Apply
[L9-04 (3)](L9-04-result.md) over this remaining interval to obtain
$$
 \|Y_j(r'+d)-Y_j(r')\|_2
 \le C\|z(r'+d)-\mathcal U(d)z(r')\|_2 .
$$
For fixed $j,r'$ the right hand difference is
$d f_j(r')+o_{j,r'}(|d|)$ in $L^2$ before taking the norm.
This follows by ordinary time differentiation of $z$ and of one
smooth solution at its initial time. Thus $Y_j$ is continuous and
$$
 \limsup_{d\to0}\frac{\|Y_j(r'+d)-Y_j(r')\|_2}{|d|}
      \le C\|f_j(r')\|_2 ,                                        \tag{F11}
$$
using only available sides at the endpoints.

For $t\ne0$ write $\varepsilon_t=\operatorname{sgn}(t)$ and
$0\le \theta\le |t|$. The continuous function
$$
 \|Y_j(\varepsilon_t \theta)-Y_j(0)\|_2
   - C\int_0^\theta\|f_j(\varepsilon_t r')\|_2\,dr'-\kappa\theta
$$
has upper right derivative at most $-\kappa$ for every
$\theta<|t|$ and every $\kappa>0$. If its endpoint value exceeded
its initial value, a global minimum would occur before the
endpoint, contradicting this derivative inequality. Let
$\kappa\downarrow0$. Together with the trivial case $t=0$ this
proves the second inequality of (L10.3) in either direction,
$$
 \|z_j(t)-\mathcal U(t)z_j(0)\|_2
 \le C\int_{J_t}\|f_j(r')\|_2\,dr'
 \lesssim |t| (|p|+E)E^2\mu_j^{-\nu}.                             \tag{F12}
$$
The constant appears once. Direct comparison with the preceding
step of a partition would give $C^N$ after $N$ steps. The same
proof of the integral inequality works for any compatible
$C^1_tH^\infty$ path small with this restart margin and the
corresponding defect in (F5).

Taking $j\to\infty$ in (F12) gives (L10.2) and hence equality
with the constructed solution. The cutoff is applied to the
actual trace, and the right side limit in (L10.2) is the one
from (F1)–(F3). A translated initial time gives the same result.
For any interval of definition in $I$ containing zero, the times
of equality form a relatively closed set by $L^2$ continuity.
At each such time both slopes have the same small trace in
$H^\rho$. They stay below $r$ in $\mathfrak a_\gamma$ on a
relative neighborhood by continuity in the strict case. At
equality it suffices that the competitor have $Z\le r/2$ on
such a neighborhood, since the $H^\rho$ part can be kept below
$r/2$. Weighted continuity implies this, as does a uniform
small weighted bound there. An essential bound suffices by
continuity of every finite block sum. On either side apply
(F12) to **both** slopes, with their common trace on the new
face. This proves relative openness and equality on the entire
interval. The height difference with equal slopes is a spacetime
constant, fixed by the height trace. No flow property of an
arbitrary distributional competitor has been assumed.

## Physical time, slopes and varying planes

In physical coordinates $X=(\tau,z)$ write $\phi=c_0+p\cdot X+f$
and $V=d_X f$. With $D_p=(I_3+p_{\rm sp}p_{\rm sp}^T)^{1/2}$,
$\beta_p=p_0D_p^{-2}p_{\rm sp}$, $n_p=\sqrt{Q_p}/\det D_p$,
$$
 \begin{aligned}
 f(\tau,z)&=F(n_p\tau,D_p(z+\beta_p\tau)),&
 V&=C_p^T q\circ C_p,\\
 F_0&=f_0\circ D_p^{-1},&
 v&=\big(n_p^{-1}(f_1-\beta_p\cdot\partial_z f_0),
          D_p^{-T}\partial_z f_0\big)\circ D_p^{-1}.
 \end{aligned}
$$
Here $f_1=\partial_\tau f(0)$, $V_{\rm t}=n_p q_{\rm t}\circ C_p+
\beta_p\cdot\partial_z f$, and $0<c\le n_p\le1$. The physical
half length is $1/n_p$. Changing the physical origin to
$\tau_0$ adds $p_0\tau_0$ to the affine constant and translates
the previous normalized spatial argument by $D_p\beta_p\tau_0$.
The Jacobians are $dt=n_p\,d\tau$, $dx=(\det D_p)\,dz$ on
each slice. Spatial frequencies satisfy $\xi_z=D_p^T\xi_x$,
so an output block meets only $|j-l|\le C$, including balls.
Use the bounded $L^1$ kernels after the slice map, then finite
overlap, to transfer all slope norms, the weighted bounds and
the mass of the **perturbation**, with $h=n_p |K_{\rm phys}|$.
This also transfers (F1) at fixed plane. With physical initial
norms sufficiently small all these bounds have spare room
uniformly in the family.

For two constructed physical solutions, possibly on different
planes, let $W=\phi^1-\phi^0$. For any concentric physical balls,
$\tau,\tau_0\in[-1,1]$, $d=|\tau-\tau_0|<R$, one has
$$
 \begin{aligned}
 \|d_XW(\tau)\|_{L^2(B_{R-d})}
    &\lesssim\|d_XW(\tau_0)\|_{L^2(B_R)},\\
 \|W(\tau)-W(\tau_0)\|_{L^2(B_{R-d})}
    &\lesssim d\,\|d_XW(\tau_0)\|_{L^2(B_R)} .                     \tag{F13}
 \end{aligned}
$$
Indeed take independent smooth approximations on the two fixed
planes and use [L9-04 (4)](L9-04-result.md) with its physical
smallness threshold. The slope convergence is strong on every
ball. Integrating the time component at fixed physical position
gives convergence of height increments there independently of
the additive constants. The constant in (F13) is uniform in
radius, center, tilt and smooth approximants. The affine slope
difference generally has infinite global $L^2$ norm.

For the perturbations write $\Delta p=p^1-p^0$. On the common
physical interval we obtain
$$
 \sup_{|\tau|\le1}\|V^1(\tau)-V^0(\tau)\|_2\lesssim
   \|V^1(0)-V^0(0)\|_2+|\Delta p|\|V^0(0)\|_{H^1}.                \tag{F14}
$$
First take smooth solutions. The physical version of (F5) at
plane $p$ has the same lower rows, and its first row for index
$i$ is
$$
 \left(2P_\tau P_i,\quad
         Q(P)\delta^{il}-P_iP_l\right)/(1+|P_{\rm sp}|^2),
 \qquad P=p+V,\qquad P_\tau=P(\partial_\tau).
$$
This follows by inserting the physical rank-one inverse into
(F5). The coefficients are Lipschitz in $p$ on bounded sets by
this formula. The fixed-plane smooth physical comparison follows
from L9-04 (3) by the chart with a translated time origin.
Therefore the integral argument of (F11)–(F12) holds for the
physical perturbation flow on any interval of length at most
one, with physical slopes and physical defect. Apply it at $p^1$
to the path $V^0$, small at every possible starting time even
in this new chart by (F4) and uniform equivalence. The defect
costs at most $C|\Delta p|\|\partial_z V^0\|_2$ per time.
Use L9-04 (2) at orders zero and one, then compare the exact
flows at $p^1$ from $V^0(0)$ and $V^1(0)$ by (3). This proves
(F14) and passage to rough data follows at each fixed pair.
The argument also works for the two normalized perturbations
as functions of their respective renamed coordinates on $I$,
since the coefficients of (F5) vary smoothly in $p$ on the
small ball. For distant planes use boundedness divided by
their positive separation, and for close planes use the
enlarged compact family $Q_p\ge q_1/2$ on the segment.

Thus convergence of the planes and physical perturbation data
gives joint continuity on the common physical interval. Indeed
the high tails of the initial normalized slopes are uniformly
small by finite overlap in the chart. Apply (F3), (F7), (F9)
and transfer back by the same finite overlap. The low physical
blocks converge by (F14), so this gives the same slope, mass
and weighted conclusions, with the same height ball argument
for $f$. The affine part is kept separately throughout.

## Tilt and escape to high frequency

Choose a plane with $\ell_{\rm sp}\ne0$. For instance, in a
family admitting $p=(1,3/4,0,0)$, one has $Q_p=9/16$,
$n_p=3/5$, $\beta_p=(12/25,0,0)$ and $\ell=(16/15,3/5,0,0)$.
Take a nonzero real Schwartz function $H$ whose Fourier support
lies in $3\le|\xi|\le4$.
At $\lambda=2^j$ take smooth compatible data
$$
 v=(w,0),\qquad w(x)=\eta_j\lambda^{-\delta_*}H(\lambda x),
 \qquad F_0=0 .
$$
Then $e(v)\simeq\eta_j$, $\mathsf S_jv=0$. At $\gamma=2/3$,
$Z(v)\simeq\sqrt{1+j}\,\eta_j$ by Plancherel and finite
overlap. Use $\eta_j=\eta>0$ small in the strict case and
$\eta_j=\eta/\sqrt{1+j}$ at equality. The smooth solutions
exist on $I$ by L9. At the initial face,
$H_{(w,0)}^{0i}=w\ell_i+O(w^2)$,
$H_{(w,0)}^{00}=-1+O(w)$. Consequently the time component in
(F6) has principal term
$$
 \mathsf S_j(2w\ell_{\rm sp}\cdot\partial_xw)=
 \eta_j^2\lambda^{1-2\delta_*}
       (\ell_{\rm sp}\cdot\partial_x\mathsf S_0(H^2))(\lambda x).
$$
The profile has positive $L^2$ norm since $\widehat{H^2}(0)>0$.
The remainder costs $C\eta_j^3\lambda^{-1/2-3\delta_*}$ in
$L^2$. Thus $\|f_j(0)\|_2\simeq\eta_j^2\lambda^{-\nu}$
for large $j$, showing sharpness of (F6) relative to the slice
size. The quadratic term comes from the nonzero tilt and both
signs returning below the input frequencies. At equality these
data tend to zero in $H^{5/3}$ while $Z(v)\simeq\eta$, so the
solutions cannot converge to zero in $Z_I$. With
$\eta_j=\eta(1+j)^{-1/4}$ the trace still tends to zero in
$H^{5/3}$ while $Z(v)$ grows without bound. This latter test
concerns traces alone. It refutes a uniform embedding for
restart, and gives no example of nonuniqueness.

## Boundaries and versions

The first unsupported endpoint implication in this argument
would be a small uniform $Z$ bound on nearby competing traces
from $C_tH^{5/3}$ and one small weighted trace. For general
rough data outside the global perturbation ball the missing
local step in this calculation is
$$
 \|d_X(\widetilde\phi-\phi)(\tau)\|_{L^2(B_{R-d})}
 \stackrel{?}{\lesssim}
 \|d_X(\widetilde\phi-\phi)(\tau_0)\|_{L^2(B_R)}
$$
on a sufficiently short cone, when only the traces in that
region are controlled and $\widetilde\phi$ is a rough competitor.
Equation (F13) treats two constructed graphs. To repeat (F11)
locally one must provide compatible small extensions at each
intermediate face and keep the error of these extensions outside
the shrinking comparison ball. No general patching assertion
is used here.

All references are local. The signs, residual and trace tests
above are internal checks. Independent review of this derivation
is pending.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L10.md) | (L10.1)–(L10.3), equality tests | 626F9E01A53E |
| [Conventions](../notes/notation.md) | Plane chart, spatial blocks | F19C3033D2F3 |
| [KRS conventions](../../notes/notation.md) | Graph, slice, frame signs | CC6E497A2751 |
| [Frame](L0-01-geometry.md) | (G1)–(G3) | C4F7A45D3F07 |
| [Mass](L7-04-result.md) | (1), count in (5), sum (7)–(8), variable weight | 8BC8E2A85622 |
| [System](L9-01-construction.md) | (C1), (C10)–(C11), chart transfer | 97745D9A1C3D |
| [Comparison](L9-02-comparison.md) | (1)–(3), (7), physical cones | 1EE5B2996E5D |
| [Audit](L9-03-audit.md) | (R7), (R11), proposed L10 test | 27CBEF976556 |
| [Smooth flow](L9-04-result.md) | (1)–(5), physical comparison | D3BEFDE71535 |
