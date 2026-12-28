# D55 · Comparison of two smooth graphs

24 December 2026 · [Question](D55.md) · [Theorem](../review/D55.pdf#page=420) · [Reader](../review/D55.html#sec:segment) · [TeX](../tex/segment.tex)

## Scope

[Theorem 39.1](../review/D55.pdf#page=420) compares the solutions
of [Theorem 32.1](../review/D55.pdf#page=261) on $I=[-1,1]$ in a
single fixed chart [(2.3)](../review/D55.pdf#page=6), with the
same bounds $|p|\le A_1$, $Q_p\ge q_1>0$. The ordinary pairs
$D,\widetilde D$ are in every $\mathcal H^m=H^m\times H^{m-1}$
for integer $m\ge1$. Only the two perturbation slopes in
$H^{4/3}$ need be small. For $D_*=D-\widetilde D$ and a closed
subinterval $K\subset I$ of length $0<h\le1$,
$$
\begin{aligned}
 &\sup_I\|\Delta F[t]\|_{\mathcal H^{1/2}}
 +h^{-1/20}\|\Delta F\|_{L^{20/3}_K L^5_x}
 +h^{-3/56}\|\Delta F\|_{L^8_K L^{14/3}_x}\\
 &\qquad+h^{-1/12}\mathcal W_K(\Delta F)
       \lesssim\|D_*\|_{\mathcal H^{1/2}} .
\end{aligned}
$$
The fourth norm is [(37.1)](../review/D55.pdf#page=384).
All constants here are uniform in the two higher norms, smooth
frequency truncations of the data, $K$ and its position relative
to zero. The time exponents are sharp. This is a comparison of
smooth graphs in one chart. Passing to rough data and the
uniqueness class of Theorem 1.1 still require further arguments.

## Differentiating the solution

The [smooth variation](../review/D55.pdf#page=421) solves the
vertical divergence equation with ordinary data $D_*$.
For a second derivation of the quotient from
[D18a](D18-segment.md), take $C(q)=D(\varrho U_q)$ from
[(38.4)](../review/D55.pdf#page=401). Write $G$ for the quotient
along the data segment, $W=dG$, $z_l=q_\theta+l\eta W$.
The exact quotient uses $\overline C=\int_0^1 C(z_l)\,dl$.
The positive time and spatial blocks of the symmetrizer survive
averaging. The current uses the negative $B^{00}$ in
[(39.8)](../review/D55.pdf#page=423), and the spatial rows
preserve compatibility. No minimal equation for $z_l$ is needed.

The remainder $R=G-v_\theta$ has zero data and
$$
 P_{V,\theta}R=-\eta\partial_\alpha
     \int_0^1 (1-l)\big(DC(z_l)[W]W\big)^\alpha\,dl .
$$
For $r=\max(m,2)$ the quotient energy gives a bound for $W$ in
$H^r$ and $\partial_t W$ in $H^{r-1}$. The chain rule on the
two exact endpoint slopes treats the time derivative of $DC$.
The product $H^r\cdot H^{r-1}\subset H^{r-1}$ includes $r=2$
by $L^4\cdot L^4\subset L^2$ on the differentiated term.
This proves [(39.4)](../review/D55.pdf#page=421) with constant
$C_{m,M}$ using slope order $r+3$ on the fixed path. The bound
is quadratic in the difference of the initial slopes in $H^r$.

Reversing the parameter step gives the derivative at both ends
and the Lipschitz bound [(39.13)](../review/D55.pdf#page=425).
The Riemann sum error is bounded by a constant times the mesh.
In agreement with [D18b](D18-derivative.md), this high norm
constant disappears after identifying the integral.

## Uniform bounds and the order of operations

- [Theorem 38.1](../review/D55.pdf#page=400) applies first from
  zero on the two halves, then on any $K$ using the propagated
  data. The two terms in the second component of
  [(39.15)](../review/D55.pdf#page=426) both depend on the graph.
  Integrate the ordinary vertical traces. Restarting the data
  segment at $s\in K$ gives [(39.17)](../review/D55.pdf#page=426)
  with opposite weights at scale $h$ on the two data entries.
- The stronger simultaneous result [Proposition 39.3](../review/D55.pdf#page=427)
  uses the normal trace supremum in each block and the projected
  full density source on the two halves. Apply [(37.15)](../review/D55.pdf#page=389)
  on each observation interval. The source contribution carries
  $A_{S,k}(K)\lesssim h^{1/20}$ and is dominated by the same
  square-summable sequence for every $K$. This obtains
  [(39.21)](../review/D55.pdf#page=428) directly at half order,
  without propagation at neighboring orders.
- A bound on $a^{-1}$ alone does not justify the transfer after
  projection. The factor $\mu_k^{1/3}/\mu_j^{1/3}$ can grow in
  returns to the ball. Use [(21.4)](../review/D55.pdf#page=86)
  on the coefficient, frequency subtraction and output Bernstein
  to obtain [(39.24)](../review/D55.pdf#page=430). The two decays
  $7/12,5/6$ agree with [D18c](D18-vertical.md). The ordinary
  trace map costs the smaller of the two bounds at orders zero and
  one, hence $2^{-|j-k|/2}$ in either direction.
- Choose observation intervals independently at finitely many
  outputs before taking the limit of the Riemann sums. Then take
  the independent suprema and increase the list. Adding fourth
  powers before squares gives [(39.30)](../review/D55.pdf#page=434).
  The pulse test there only rules out an inference from interval
  estimates to a bound using the measure alone.

## Sharpness and review

The [exact pair](../review/D55.pdf#page=432) is prescribed at any
$s\in K$, with a dyadic height perturbation of half-order size
$\delta=e\lambda^{-11/6}$ and $\lambda h$ between one and two.
Solve from $s$ and then from zero. The smooth uniqueness argument
on [page 270](../review/D55.pdf#page=270) identifies the two
constructions on the overlap. The trace estimate in both directions
gives $\|D_*\|_{\mathcal H^{1/2}}\simeq\delta$. Bernstein on
the projected velocity preserves the height lower bound for
time $c/\lambda$ on the longer side. This gives
[(39.29)](../review/D55.pdf#page=433) around any sufficiently
small smooth solution, extending the plane comparison of
[D18d](D18-sharpness.md). There is no conclusion about the minimum
Sobolev order for nonlinear well-posedness.

Independent derivations addressed the current, projection estimates
and sharpness. Two fresh AI referee readings checked the assembled
proof against §§1–38. The proposition now explicitly retains the
slope hypothesis. The scale-$h$ argument also gives both mixed
bounds by [(38.27)](../review/D55.pdf#page=414). No new external
estimate was imported. The [checks](../tools/check.py) test signs,
finite differences, powers and files. Human review remains pending.

The next step [D56](D56.md) starts with [(39.31)](../review/D55.pdf#page=435).
Control of the full source at half order does not give the
frequency separation required for other orders.
