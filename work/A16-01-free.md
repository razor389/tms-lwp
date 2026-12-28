# A16-01 · Free scalar estimates with the full frame

22 December 2026 · [Forms](A16-01-slabs.md) · [Normal variation](A16-01-normal.md) · [Result](A16-01.md)

## Direct consequence of the spacetime bound

First the calculation on the [card](A16.md) is independent of
the stronger argument below. Use [A15 (F3)–(F7)](A15-01-fractional.md)
on the physical family [C1](A16-01-charts.md).
Write $w=Q^{-1/2}z$, $\square_{\mathbf g} w=-\mathcal Vw$,
$\mathcal V=\Theta_{\alpha\beta}\Theta^{\alpha\beta}$ signed.
For $0<e<9/58$, take $b_*=1/5$ in the spatial exponents
of (F4), giving $p_{b_*}=5/2$, $r_{b_*}=10$,
$\lambda_{b_*}=1/5$. Choose $5/8<\sigma'<73/116$ so close
to the upper end that
$$
 e<\eta< s+\sigma'-2-(s-\sigma')/5<9/58,\qquad s=7/4 .
$$
The last expression before $9/58$ tends to $9/58$.
The product bound (F4) uses only $\eta<1/4$ and the strict
power gaps at $0,b_*$. The restriction $b_*<e$ in A15
was used for a slice embedding after (F5). Here the two
pointwise sums on the left of (F4), formed before time
integration, give majorants $M_0,M_1$ with
$$
 \|\mathcal V(t)\|_3\lesssim M_0(t),\qquad
 \|\delta_h\mathcal V(t)\|_{5/2}\lesssim |h|^\eta M_1(t)
 \quad(0<|h|\le1),\qquad
 \|M_0\|_{L^{3/2}_I}+\|M_1\|_{L^{5/3}_I}\lesssim_e1 .
$$
Indeed the time exponents for the products come from
$1/2+1/6$ and $1/2+1/10$. The coefficient increment
costs $|h|^{1/4}$ in $L^\infty$. Applying the spatial
difference formula of (F6) at each time gives
$$
 \|\mathcal Vw\|_{H^e}\lesssim_e
      M_0\|\partial_xw\|_{H^e}+M_1\|w\|_{10}. \tag{F1}
$$
The first term uses $\delta_hw$ in $L^6$, the second uses
the translated potential. Its integral on $K$ is bounded by
$C_e|K|^{1/15}\|M_1\|_{5/3}\|w\|_{L^3_K L^{10}}$.
Use [S5–S6](A16-01-slabs.md) for this norm from $t_0$.
Then A15 (F3), Gronwall on each side of $t_0$ and the
conversion (F7) give $\|dz\|_{C_I H^e}\lesssim_e\|dz(t_0)\|_{H^e}$.
At $e=9/58$ the required choice of $\eta$ fails. We next
use a cancellation in the signed equation.

## Free scalar equation

For the rest of the calculation fix
$$
 s=7/4,\quad r=s-1=3/4,\quad \epsilon=1/128,\quad
 r_0=r-\epsilon,\qquad
 \sigma=11/18,\quad \omega=1-\sigma=7/18,\quad \alpha=7/29 .
$$
Here $r$ denotes the Sobolev order. The chart radius of
(C3) has already been fixed. Put
$$
 A^{ab}=\mathbf g^{ab}/\mathbf g^{00},\quad
 D=(\mathbf g^{00})^{-1}\square_{\mathbf g}
      =A^{ab}\partial_a\partial_b,\quad
 B(t)=1+\sum_{l\ge0}2^{\sigma l}\|P_lq(t)\|_\infty .
$$
In this calculation $a,b$ are spacetime indices. The density
matrix for the vertical equation will be written separately.
Harmonicity gives the displayed formula for $D$, in particular
$A^{00}=1$. The terms $2A^{0i}\partial_t\partial_i$ are included.
By [A13 (2)](A13-01.md),
$\|B\|_{L^2_I}+\|\partial q\|_{L^3_I L^6}\lesssim1$.

For a closed subinterval $K\subset I$ containing $t_0$, define
$$
 \|F\|_{X_l(K)}^2=\sum_{k\ge0}2^{2lk}\|P_kF\|_{C_K L^2}^2,
 \qquad Z(F)(t)=\sup_{k\ge0}2^{-\omega k}\|P_k F(t)\|_\infty .
$$
For smooth Sobolev $y$ and $l=r_0,r$ we claim
$$
 \boxed{\displaystyle
 \|dy\|_{X_l(K)}+\|Z(dy)\|_{L^2_K}
 \lesssim \|dy(t_0)\|_{H^l}+\|Dy\|_{L^1_K H^l}.} \tag{F2}
$$
The same statement without the $Z$ term holds for $0<l<1$
with order-dependent constant. The height norm at frequency
zero never occurs on the right.

## One derivative on a homogeneous wave

First let $Dy=0$, $E_i=\|dy(t_0)\|_{H^i}$ for $i=0,1$.
By [A15 (F2)](A15-01-fractional.md) the corresponding slice
norms are bounded by $C E_i$. Set
$H_{a\mu}=\mathbf D_\mu\partial_a y$ and
$G_{b,a}=H_{a\mu}Y_b^\mu$ for the four frame columns of
[A14 (B3)–(B5)](A14-01-background.md). The divergence of $H$
in the first slot is $\mathbf{Ric}^\lambda{}_\mu\partial_\lambda y$
and its curl there is a difference of two curvature commutators.
The Ricci term is retained, $\mathbf{Ric}_{a b}=-\Theta_a{}^\mu
\Theta_{\mu b}$. By Gauss and the full derivative estimate (B5),
$$
 \sum_b|\mathcal L_{\mathbf g}G_b|
    \lesssim |\Theta|^2|dy|+\mathcal B(t)|H|,
 \qquad
 \sum_b\mathcal E_K(G_b)\lesssim E_1 . \tag{F3}
$$
Indeed $\|\mathcal B\|_1\lesssim1$, $\|H\|_{C_K L^2}\lesssim E_1$
by the solved time component as in A15, and
$\|\Theta\|_{L^3 L^6}^2\|dy\|_{C L^6}|K|^{1/3}\lesssim E_1$.
All columns are $C^1$ on the fixed smooth graph.

Write $R_Y$ for the inverse frame in $H=G R_Y$, using $G$
as the matrix of these one-forms. Its spatial $C^\sigma$
norm is at most $C B(t)$. To check this, in A14 (B4) the
factors are $\operatorname{Id}-U(S_jq)\otimes P_j q$
above a fixed seed. Their partial products and inverses
are uniformly bounded, including products over subintervals
of indices, since the sum of the deviations is uniformly small.
The spatial derivative of each deviation costs at most
$C2^j\|P_j q\|_\infty$ by Bernstein and
$\|\partial_x S_jq\|_\infty\lesssim2^j$.
A translation by $h$ thus costs
$C\min(1,2^j|h|)\|P_jq\|_\infty$. Telescope and use the
smooth fixed seed. The inverse obeys the same bound by
differencing the inverse identity. Hence
$$
 \|[P_k,R_Y]G\|_\infty
       \lesssim 2^{(3/2-\sigma)k} B(t)\|G(t)\|_2 .
$$
This denotes componentwise commutation on the correct side.
Use Cauchy–Schwarz on the projection kernel with the
$|h|^\sigma$ weight. The cost in $L^2_K L^\infty$ is
$C2^{(3/2-\sigma)k}E_1$. Also
$\mathbf\Gamma\,dy\in L^2_K L^3$ at cost $C E_1$
by $\mathbf\Gamma\in L^3_I L^6$ and $dy\in C_K L^6$,
so its projection costs $C2^k E_1$ in $L^2_K L^\infty$.

Apply (S1) to $dy$ and to (F3). Recover $\partial_xdy$
from $H$ and $\mathbf\Gamma\,dy$ using the preceding bounds.
For $k\ge1$ invert one spatial derivative on that annulus.
The ball uses the order-zero estimate directly. This proves
$$
 \|P_k dy\|_{L^2_K L^\infty}
 \lesssim \sqrt{1+k}\,2^{(1+7/58)k}\min(E_0,2^{-k}E_1).
 \tag{F4}
$$
In particular this is a projected estimate for the full
ordinary gradient, including its time component.

## Summation and forcing

Project the homogeneous data in space at $j\ge0$ and write
$h_j=\|P_jdy(t_0)\|_2$. Its contribution to the minimum
in (F4) is at most $C\min(1,2^{j-k})h_j$. The same bound
holds for its output $C_K L^2$ norm by the two slice energies.
With $0<l<1$ the weighted kernel
$2^{l(k-j)}\min(1,2^{j-k})$ is summable in $k-j$.
Taking both time norms individually on each output before
Young in $\ell^2$ therefore bounds
$$
 \|dy\|_{X_l(K)}+
 \left\|\left(
 \frac{2^{(l-1-7/58)k}}{\sqrt{1+k}}
         \|P_kdy\|_{L^2_K L^\infty}\right)_{k\ge0}\right\|_{\ell^2}
       \lesssim_l \|dy(t_0)\|_{H^l}.
$$
For $l\ge r_0$ one has
$\omega-(1+7/58-l)\ge19/1044-\epsilon>0$.
This absorbs the logarithm and bounds $\|Z(dy)\|_2$ by
the square sum. Finite input sums converge by order-zero
energy, which also identifies every fixed output by Bernstein.

For $Dy=f$ integrate homogeneous waves with data $(0,f(t'))$
at $t'$ in oriented time from $t_0$ to $t$. The normalized
coefficient $A^{00}=1$ gives this jump. The moving endpoint
contributes zero to the gradient since the height of the jump
vanishes. The fixed smooth graph justification is
[A15 (F3)](A15-01-fractional.md). Each term is restricted to
the appropriate side of $t'$ and the homogeneous estimates
apply there. Take the supremum on the restricted interval
for each output. Individual jumps extended by zero need
not be continuous. Their integral is continuous by the
fixed-graph formula. Minkowski, including the outer square
sum, costs $\|f\|_{L^1_K H^l}$ in both time directions.
This proves (F2). An arbitrary closed set with gaps would
fail even on the zero graph. Multiply a free wave by a time
cutoff that changes from zero to one inside one gap.
