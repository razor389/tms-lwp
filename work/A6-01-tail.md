# A6-01 · Convergence at the restart order

21 December 2026 · [Construction](A6-01-limit.md) · [Result](A6-01.md)

The estimate [at two radii (L8)](A6-01-limit.md) degenerates at
$a=m=3$. We record the stronger fixed-data version of the local
lemma. It is independent of the later use of A5 on smooth graphs.

Use the same plane, margins, chart and interval $I_M$ as in (L1)–(L4).
It suffices here that $f_0\in H^4_x$, $f_1\in H^3_x$ with
$\|q^{\rm in}\|_{H^3}\le M$ and $\|q^{\rm in}\|_\infty\le d_*-\delta$.
Write
$$
 A_\mu=\|\mathbf1_{|\xi|>\mu}\langle\xi\rangle^3
                  \widehat{q^{\rm in}}(\xi)\|_{L^2_\xi},\qquad
 \mu\ge1,\qquad C_* M\mu^{-3/2}\le\delta/8
$$
where $C_*$ is a sufficiently large constant for the fixed cutoff.
For $R,R'$ satisfying (L2) and $r=\min(R,R')$, every positive
integer $b_1$ satisfies
$$
 \boxed{\displaystyle
 \|q_R-q_{R'}\|_{C(I_M;H^3)}
 \lesssim_{b_1} A_\mu+
      \|q^{\rm in}\|_{H^3}(\mu/r)^{b_1}.} \tag{H1}
$$
The implicit constant is independent of $M,\delta,\mu,R,R'$.
Choose $\mu$ first and then $r$ large. This gives strong convergence
even with just $H^3$ slope data, consistently with [the nonuniform
example](A6-01-tests.md).

## Compare smoothed data at the same radius

Keep $R$ fixed. Use $v=q_R$ and let $\widetilde v$ be the same
regularization with input $J_\mu q^{\rm in}$ and initial height
smoothed accordingly. The initial difference in $L^\infty$ after
$J_R$ is at most $C_* M\mu^{-3/2}$ by Fourier Cauchy–Schwarz.
The slack in (L3) gives the full time interval for both.
Indeed before the outer $J_R$ the second input has $H^3$ norm at
most $K_0 M$, and after it the slope is at most $d_*-5\delta/8$.
The ODE and all finite-radius estimates through order three require
only the $H^3$ norm of the input, since the solutions have bounded
Fourier support. By (L4) their $H^3$ norms are bounded by $C M$,
and $\|\widetilde v\|_{C H^4}\lesssim \mu M$.

Set $V=v-\widetilde v$. The equation is
$$
 \partial_\tau V=J_R\big(H^i(v)\partial_iJ_R V+G\big),\qquad
 G=(H^i(v)-H^i(\widetilde v))\partial_iJ_R\widetilde v .
$$
Use (E7) with $\mathsf S(v)$ on $V$. At order zero
$\|G\|_2\lesssim M\|V\|_2$, so
$$
 \|V\|_{C L^2}\lesssim \|V(0)\|_2\lesssim\mu^{-3}A_\mu,\qquad
 \|V(0)\|_{H^3}\lesssim A_\mu . \tag{H2}
$$
The constant uses $MT_M\lesssim1$.

Write $X=\|V\|_{H^3}$. In (E7) at orders one through three, the
terms with at least one derivative on $H^i(v)$ have $L^2$ cost at most
$C\|\partial_z H^i(v)\|_{H^2}\|\partial_z J_R V\|_{H^2}\lesssim M X$.
Indeed after one derivative on each factor there are at most two
left. Use $L^\infty,L^2$ or $L^4,L^4$ by (E2) and $H^2\subset L^\infty$.
The coefficient difference is a bounded matrix applied to $V$,
with the matrix obtained by integrating $D H^i$ on the segment.
The segment stays in the coefficient ball. After subtracting
$D H^i(0)$ its $H^3$ norm is at most $C M$ by (E3) and the
pointwise Lipschitz bound. Twice applying (E4) yields
$$
 \begin{aligned}
 \|H^i(v)-H^i(\widetilde v)\|_{H^3}
     &\lesssim X+M\|V\|_\infty,\\
 \|G\|_{H^3}
     &\lesssim M X+M(M+\mu)\|V\|_\infty .
 \end{aligned}
$$
Fourier Cauchy–Schwarz on the ball and complement, followed by (H2),
gives
$$
 \|V\|_\infty\lesssim\mu^{3/2}\|V\|_2+\mu^{-3/2}X
               \lesssim\mu^{-3/2}(A_\mu+X).
$$
Since $(M+\mu)\mu^{-3/2}\le d_*/(8C_*)+1$, the last source is bounded by
$C M(X+A_\mu)$. The principal commutator and matrix derivative
have the same bounds as in (E6)–(E8). The energy square root,
regularized at zero, therefore gives by Gronwall
$$
 \|q_R-\widetilde v\|_{C(I_M;H^3)}\lesssim A_\mu . \tag{H3}
$$
Apply this also at $R'$. Between the two smoothed solutions use
the proof of (L8) at $a=3$, $m=3+b_1$, with initial
$H^m$ norm at most $C_{b_1}\mu^{b_1}\|q^{\rm in}\|_{H^3}$.
It uses only the common interval bounds just verified.
Adding the three differences proves (H1).

## Exact regularity and dependence

The limit is in $C H^3$. Equation (L5) permits passage to the
integrated system in $L^2$ and the limiting right side is continuous
in $H^2$ by (E3)–(E4), extended by smooth approximation and subtraction
of constants. Thus $q\in C^1 H^2$. The recovery in (L9) gives
$F\in C H^4\cap C^1 H^3\cap C^2 H^2$ by the spatial gradient
and the time integral. The equation holds classically by Sobolev
embedding. Uniqueness and restart follow as in (L10), since
$\partial_z q,\partial_\tau q$ are continuous and bounded.

For a convergent sequence of such data at fixed plane with a common
margin and $H^3$ bound, $A_\mu$ tends to zero uniformly over the
sequence and its limit, by the triangle inequality and finitely many
initial tails. The same sufficiently large radii satisfy (L2) for
all these data. At any fixed $\mu$ compare two smoothed inputs at
the same radius. The preceding energy argument using
$\|V\|_\infty\lesssim X$ gives
$\|V\|_{C H^3}\le C_{\mu,M}\|V(0)\|_{H^3}$ independently of $R$.
Apply (H3) on the two sides, then pass to the limit in $R$ and
use the uniform small tails. This gives continuous dependence in
$C H^3$ for slopes. The time integral and the spatial gradient give
the corresponding $C H^4$ dependence for heights when the initial
heights converge in $H^4$. These statements are local at order
three of the slope. No dependence assertion at order $7/4$ is used.

## A fixed datum with slow convergence

Even for a single datum at precisely this regularity, (H1) need
not give power decay. Take $F_0=0$, $R_j=16^j$ and a nonzero real
Schwartz $h$ supported in Fourier space in $5/2<|\xi|<7/2$. Set
$$
 q^{\rm in}_0(z)=\varepsilon\sum_{j\ge1}
               j^{-1}R_j^{-3/2}h(R_j z),\qquad
 f_1(x)=n_p q^{\rm in}_0(D_p x) .
$$
The spatial components vanish. Both signs of the frequencies
are retained. Disjoint supports make the squared $H^3$ norm
comparable to $\varepsilon^2\sum_j j^{-2}$. Small $\varepsilon$
gives (L2) for all radii. At $\tau=0$, $J_{4R_j}-J_{R_j}$ retains
exactly term $j$, with $H^3$ size comparable to $\varepsilon/j$.
This excludes every positive power rate in $R_j$ for convergence
to the limit in $C H^3$ by the triangle inequality. The example
uses $H^3$ data outside the smooth Sobolev class of (L8) at $m>3$.
