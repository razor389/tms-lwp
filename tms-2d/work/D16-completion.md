# D16d · Completion and uniqueness on the smooth background

22 December 2026 · [Energy and equations](D16-energy.md) · [Forcing](D16-retarded.md)

## 1. Recovering the time derivative

Keep D16a (1)–(4) and the spatial norms of D16b.
The coefficients $c,c^{-1},\beta^i,a^{ij}$ there multiply
$H^\theta$ uniformly for $-1\le\theta\le1$. Indeed, for
any of them, denoted by $A$, the composition bound is
$$
 \|A\|_\infty\lesssim1,\qquad
 \|\partial_x A\|_3\lesssim\|\partial_x q\|_3
 \lesssim\|q\|_{H^{4/3}}\le E .
$$
D16b (1) gives both $H^{1/3}\subset L^3$ here and
$H^1\subset L^6$ in the product rule. Thus multiplication
is bounded on $L^2,H^1$. At $0<\theta<1$, for any smooth
$v$ the two bounds give
$$
 \|P_j(A P_k v)\|_{H^\theta}
 \lesssim\min\big(2^{\theta(j-k)},2^{-(1-\theta)(j-k)}\big)
                                     \|P_k v\|_{H^\theta} .
$$
Sum by the geometric convolution, then use duality at
negative orders. Constants for intermediate orders may
depend on $\theta$. These multipliers act continuously in
time by smoothness of the fixed graph and the product
bounds. In particular
$$
 \|(z,\partial_t z)\|_{\mathcal H^{1/2}}
          \simeq\|(z,\pi_z)\|_{\mathcal H^{1/2}} \tag{1}
$$
by both directions of D16a (4), first row. This also holds
at orders zero and one. Equation (1) concerns scalar waves
and their own momentum.

## 2. Completion

The free bounds D16a (7) and D16b (5) extend $U(t,s)$
at orders $0,1/2,1$, consistently on intersections, with
the composition law. For fixed $s$ the action on each
state is continuous in $t$ by smooth approximation. For
the dependence on $s$ use
$$
 (U(t,s')-U(t,s))D
       =U(t,s')\big(D-U(s',s)D\big).
$$
Uniform boundedness makes this convergence uniform in
$t$. The same statements hold up to the endpoints.

Fix $K\ni s_0$ and let $G=\varrho f\in R'(K)$.
For $D\in\mathcal H^{1/2}$ define
$$
 Z(t)=U(t,s_0)\big(D+\epsilon_t D_{A_t}(G)\big),\quad
 A_t=[\min(t,s_0),\max(t,s_0)],\quad
 \epsilon_t=\operatorname{sgn}(t-s_0), \tag{2}
$$
where $D_A$ is defined by D16c (2). Increments of the
parenthesis cost at most $C\|\mathbf1_{[s,t]}G\|_{R'}$
for $s\le t$ by D16c (3) and additivity, also across
$s_0$. This proves strong continuity in $\mathcal H^{1/2}$.

Approximate $D$ by smooth Sobolev states and $G$ by
smooth compactly supported functions, which are dense
since both dual exponents are finite. On these data
(2) agrees with the smooth solution. D16c (8) on
differences gives convergence in the block square sums,
including $\ell^2_j L^4_K L^\infty_x$ with the weights of
D16b (3). At each fixed block the limit is the projection
of (2), by trace convergence and Bernstein. D16b (2)
identifies the mixed-norm limits with the same height.
This proves D16a (2) and D16c (1), (8) on the completed
spaces.

Both rows of D16a (4) pass to the limit in distributions.
Indeed, writing $R=L^p L^b$, the embedding $H^1\subset L^b$
gives $G\in L^{p'}_K H^{-1}$. The products in D16a (4)
use §1 at orders $\pm1/2$. Thus
$$
 \partial_t z\in C_K H^{-1/2},\qquad
 \partial_t\pi_z\in L^{p'}_K H^{-3/2} .
$$
The first row identifies the momentum, and the second
gives $\square_{\mathbf g}z=f$. No assertion of convergence
of the background metrics is used.

## 3. Testing against a free solution

For an independent uniqueness argument consider an
interval $I\subset J$ with nonempty interior. Suppose
$Z=(z,\pi)$ solves D16a (4) distributionally with
$$
 Z\in L^1_{\rm loc}(I^\circ,\mathcal H^0),\qquad
 G\in L^1_{\rm loc}(I^\circ,H^{-1}).
$$
Then $Z\in W^{1,1}_{\rm loc}(I^\circ,\mathcal H^{-1})$.
Indeed $\partial_i z$ and $\pi$ are locally integrable
in time in $H^{-1}$, §1 controls their products, and
the second row has one more spatial divergence. Take
the resulting continuous representative at order $-1$.

If $Y=(y,\pi_y)$ is any free smooth Sobolev state, the
product rule in the pairing of $\mathcal H^{-1}$ and
$\mathcal H^2$ gives
$$
 \Omega(Z(t),Y(t))-\Omega(Z(s),Y(s))
              =\int_s^t\langle G(\tau),y(\tau)\rangle\,d\tau .
 \tag{3}
$$
Indeed $Y$ and its time derivative are continuous at
order two. Use the two equations for $Z$ in the indicated
Sobolev spaces, with spatial integration by parts in
duality. The cancellations in D16a (5) apply term for
term. By continuity (3) extends to a face whenever the
order $-1$ trace is continuous there and $G$ is integrable
up to it.

On $K$ the difference of any two solutions in the class
of D16a has $G=0$ and zero trace at $s_0$. Test (3) at
any other time against arbitrary smooth Sobolev terminal
data. Nondegeneracy gives uniqueness, without assuming
a spacetime estimate on the difference. The same argument
gives, from any interior $s$ with $Z(s)\in\mathcal H^0$,
$$
 Z(t)=U(t,s)Z(s)+\int_s^t U(t,r)(0,-G(r))\,dr . \tag{4}
$$
Indeed the right side is continuous at order zero by §2
and has the same pairings by D16a (5) and density.
This proves (4) in the interior and gives continuous
order-zero traces up to both faces if $G\in L^1_I H^{-1}$.
D16f obtains these traces even when initially only the
height is known.
