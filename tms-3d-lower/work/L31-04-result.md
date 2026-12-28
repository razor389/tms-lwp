# L31-04 · Strong completion at a fixed plane

26 December 2026 · [Card](L31.md) · [Manuscript](../tex/completion.tex)
· [Offline copy](../review/2026-12-26-completion.html)
· [Mass](L31-01-mass.md) · [Flow](L31-02-flow.md)
· [Independent review](L31-03-audit.md) · [Next](L32.md)

## Verdict

Accept (L31.1)–(L31.2) and all three manuscript lemmas.
The extension of the smooth solution map is unique by
density. Uniqueness against arbitrary distributional
competitors needs an additional argument.

Use the original slices $y=C_p X=(t,x)$, $|p|\le A_1$,
$Q_p\ge q_1>0$, $I=[-1,1]$, $dx,dt$ and positive component
norms. Let $a=s-1\ge5/3$ be finite, $\gamma=\min(a-1,3/4)$,
$r=1+\gamma$, $\vartheta=2\gamma-1$, $\Delta=\gamma-2/3$.
For the compatible trace $v=(F_1,\partial_x F_0)\in H^a$ put
$$
 e=\|v\|_{H^r},\qquad
 Z(v)=\|(\sqrt{1+j}\,\mu_j^{5/3}\|P_jv\|_2)_j\|_{\ell^6}.
$$
Require $e\le c\sqrt\Delta$ in the strict case and
$e+Z(v)\le c$ at equality. Use the $H^a$ topology, with
$Z$ added at equality. One threshold serves all orders.
The resulting $q=dF$ in the chart has
$Q(p+C_p^T q)\ge3Q_p/4$ and satisfies
$$
 \begin{aligned}
 &q\in C(I,H^a)\cap C^1(I,H^{a-1}),\qquad
 Z_I(q)\lesssim Z(v)\quad(\Delta=0),\\
 &\|q\|_{X_b(I)}+\|\partial_{t,x}q\|_{X_{b-1}(I)}
                 \lesssim_b\|v\|_{H^b}\qquad (b=r,a),\\
 &\mathcal I(q,K)\lesssim h^\vartheta e^2+
 \begin{cases}
 \Delta^{-3}h^{1+6\Delta}e^6 & \Delta>0,\\
 h Z(v)^6 &\Delta=0,
 \end{cases}\qquad h=|K| .
 \end{aligned}                                                     \tag{1}
$$
All block suprema in $X_b,Z_I$ are taken before summation.
Continuity holds also in
$\sup_{K\subseteq I}h^{-\vartheta/2}\mathcal I(\cdot,K)^{1/2}$
over all positive length closed intervals. This is a statement
for fixed $p,a$.

## Passing the estimates

* L29 gives the slope tails in $X_a$ and the fixed-plane
  $L^2$ comparison. Telescope the solved time row at $s_l=
  \mathsf S_l q$. With $k>b$, $k$ integral, output $j>l$
  gains $2^{-(k+1-b)(j-l)}$ on $\mu_l^b\sup_I\|P_l q\|_2$
  by differentiating the increment $k$ times. At $j\le l$
  use the undifferentiated increment, gaining
  $2^{-(b-1)(l-j)}$ even into the ball. This proves the
  full time derivative tail. The lower order also follows
  directly from L25 propagation.
* On a half set $C_j^2=\sum_l2^{-|l-j|/4}
  \mu_l^{2r}\|P_l v\|_2^2$, $z_j=\sqrt{1+j}\mu_j^{-\Delta}C_j$,
  $X_j=\mu_j\|P_jq\|_{L^2_K L^\infty_x}^2$.
  For any output set $U$ the optimized L25 count gives
  $$
  \begin{aligned}
   h^{-\vartheta}\sum_{j\in U}X_j
   &\lesssim\sum_{j\in U}
       (\mu_j h)^{-\vartheta}\log(1+\mu_jh) C_j^2\\
   &\quad+h^{(1-\vartheta)/3}
       (h^{-\vartheta}\mathcal I(q,K))^{2/3}
                     \|(z_j)_{j\in U}\|_{\ell^6}^2 .
  \end{aligned}                                                    \tag{2}
  $$
  The second term uses the $\ell^{3/2}$ norm of the excess
  count before absorption. L27 bounds the normalized mass
  uniformly under the threshold. Both tails vanish uniformly
  on Cauchy sequences. The squared difference below $J$ costs
  at most $C h^{1-\vartheta}\mu_J^4\|[v]\|_2^2$ after
  normalization. Split intervals crossing zero at that face.
* Smooth with a common contractive multiplier preserving the
  curl and the thresholds. The limit solves the divergence
  equation by passage of $\mathcal P(q)-\mathcal P(0)$ in
  $C(I,L^2)$ and of the mixed curl. Time integration of the
  velocity recovers the height modulo one constant. Including
  $P_0 F_0$ in $L^2$ gives continuity in $X_{a+1}(I)$ for the
  height. A fixed $L^2$ height dilated to arbitrarily low
  frequencies rules out omitting that datum.

* A common cutoff on two traces passes L29's
  $\sup_I\|[q]\|_{\dot H^{-1}}\lesssim\|[v]\|_{\dot H^{-1}}$.
  Only the difference needs the negative norm. In
  $\partial_t q=\partial_i(\mathsf A^i(0)q)+
  (\mathsf A^i(q)-\mathsf A^i(0))\partial_iq$ the product
  converges in $C(I,L^1\cap L^2)$, hence in $C(I,\dot H^{-1})$
  by the Fourier split at one. Strong convergence of differences
  in the latter space requires that convergence at the trace.
  A velocity $\rho^2\Psi(\rho x)$ with fixed annular profile
  has $H^a$ size $O_a(\rho^{1/2})$ but negative size
  comparable to $\rho^{-1/2}$ as $\rho\downarrow0$.
  With the chart reserve, L30 passes on shrinking physical
  balls of speed one even at different fixed planes. Keep the
  affine difference on the balls.
* For the L13 frame use its mixed tail, bounded after
  normalization by the square roots of (2) for all indices
  and the high indices respectively. The columns converge
  uniformly and the full $\mathbf D e_a$ converge in
  $\sup_K h^{-\vartheta}\|\cdot\|_{L^1_K L^\infty_x}$,
  including the time slot. See Flow §8 and review (A8).

## Rates and failures of weaker hypotheses

For $0<h\le1$ the sharp uniform bounds on balls in the
top trace topology are
$$
 \mathcal I(q,K)\lesssim
 \begin{cases}
 h^{1/3}Z(v)^2/(1+\log_2(1/h)) & a=5/3,\\
 C_a h^{2a-3}\|v\|_{H^a}^2 & 5/3<a<2,\\
 h\|v\|_{H^2}^2 & a\ge2.
 \end{cases}                                                     \tag{3}
$$
One may take $C_a=(2-a)^{-2}(1+(a-5/3)^{-1})$.
The first two time factors admit little-oh on compact sets.
For sharpness below order two the exact smooth tests at
$\lambda=2^j$ have zero height and velocity
$\delta_j\lambda^{3/2-a}\psi(\lambda x)$ with an annular bump.
Take $\delta_j$ small and constant in the strict case,
divided by $\sqrt{1+j}$ at equality. L27 bounds
$\|P_j\partial_t q\|_\infty$ by the amplitude times $C\lambda$.
The initial value at the center survives on length
$\kappa/\lambda$ in either direction. At and above two
use one fixed block. On strict balls bounded only at the
lower order use $r$ in place of $a$, giving exactly
$\vartheta$.

Restricting a vanishing whole-half tail to $K$ and dividing
by $h^\vartheta$ need not give (2). With the slice and
convergence hypotheses of Mass §5 the three weaker
whole-half assumptions there suffice for normalized
continuity precisely for

* $a>11/6$ with the abstract block count and excess array,
* $a\ge15/8$ with the summed upper tail of Mass §5.2,
* $a\ge2$ with qualitative tails alone.

Review (A7) checks the negative ranges on smooth gradients.
These tests do not realize the graph equation or its
stopping rule. They do not contradict (1).

## First further comparison

For a small compatible distributional competitor
$w\in C(J,H^r)$ recover $\partial_t w=\mathsf A^i(w)\partial_i w$
from the signed flux. Then with $E=\sup_J\|w\|_{H^r}$ and
$w_j=\mathsf S_j w$ test
$$
 \|\partial_t w_j-\mathsf A^i(w_j)\partial_iw_j\|_{C(J,L^2)}
 \stackrel{?}{\lesssim} (|p|+E)E^2 \mu_j^{-(2\gamma-1/2)} .       \tag{4}
$$
Use [L32](L32.md) to test comparison at a fixed target.
The physical covering, moving planes and unweighted endpoint
remain separate.

## Reviewed versions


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
| [Audit](L31-03-audit.md) | §§1–6, (A1)–(A10) | 514855179EC9 |
