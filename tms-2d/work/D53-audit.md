# D53 · The retarded estimate and completion

24 December 2026 · [Question](D53.md) · [Manuscript](../review/D53.pdf#page=384) · [Reader](../review/D53.html#sec:retarded) · [TeX](../tex/retarded.tex)

## Result on a given smooth graph

The calculation supports [(36.43)](../review/D53.pdf#page=383) and
both directions of the forced estimate. The chart is
[(2.3)](../review/D53.pdf#page=6) with $|p|\le A_1$, $Q_p\ge q_1>0$.
Assume [(11.1)](../review/D53.pdf#page=34) with sufficiently small
$\varepsilon$, $0<|J|\le1$, $\mathcal I(J)\le1$. Use closed subintervals
$K\subset J$ with $h=|K|>0$, $s\in K$. The constants allow dependence
on the chart bounds, fixed exponents and cutoffs. All estimates are
uniform in higher graph norms, frequencies and endpoints.

For $G=\varrho\square_{\mathbf g}z\in R'(K)$, $D=(z,\pi_z)(s)$,
[Theorem 37.1](../review/D53.pdf#page=384) gives
$$
 \sup_K\|(z,\pi_z)\|_{\mathcal H^{1/2}}
   +h^{-1/12}\mathcal W_K(z)+h^{-\alpha_O}\|z\|_O
 \lesssim\|D\|_{\mathcal H^{1/2}}+h^{\alpha_R}\|G\|_{R'} .
$$
Here $\mathcal W_K$ is the square sum norm of the weighted
fourth norms in [(37.1)](../review/D53.pdf#page=384). Both $R,O$
may be chosen independently in [(36.20)](../review/D53.pdf#page=370).
The principal cases are $S=L^{20/3}L^5$, $S_0=L^8 L^{14/3}$
with $dt\,dx$ and time outermost. Their respective source powers
in the state are $1/20,3/56$. In $\mathcal W_K$ they are
$2/15,23/168$. The [mixed powers](../review/D53.pdf#page=390)
are $1/10,29/280,3/28$, with the middle value in either mixed case.
The estimates apply to sums of sources by linearity.

## The moving interval

For a fixed source interval $E$ write
$F_E(t)=U(t,s)D_E(G)=\int_E U(t,l)(0,-G(l))\,dl$.
The Bochner integral exists in order zero since $H^1\subset L^b$
for $R=L^m L^b$ under consideration. In the pairing of
[(36.8)](../review/D53.pdf#page=363) the minus produces
$+\int_E\!\int G\,\mathcal P U(l,t)Y\,dx\,dl$ against a terminal
state $Y$. Full duality gives an order $1/2$ state.
For $G_k=P_kG$ the projection acts on the entire density.
Testing it on the reflected frequency support at order $1-d$,
then propagating the resulting state at order $d=0,1$, gives
[(37.6)](../review/D53.pdf#page=385) from
[(36.42)](../review/D53.pdf#page=383). Both signs of the free
wave enter. The cost is the smaller of
$(2^j/2^k)^{1/2}$ and its reciprocal, even at either ball.
A second convolution at an intermediate frequency would
introduce an unnecessary $1+|j-k|$.

A bound uniform over fixed $E$ alone cannot be evaluated at
$E=E_t$ inside $L^4_t$. Unit fourth norms of normalized disjoint
indicators can have a maximum of fourth norm $N^{1/4}$ for $N$
indicators. The repair uses additivity and restricted source norms.
Take $g_k=\|G_k\|_{R'}$. If it vanishes, omit this input.
[Divide](../review/D53.pdf#page=387) by the average of normalized
time measure and normalized $m'$-power source mass.
The time component forces shrinkage through gaps, the density
has no atoms and each division point has one owner. Any source
interval is covered by its maximal contained cells, at most two
per generation. At depth $n$ the two partial boundary pieces
left over cost at most $C2^{-n/m'}g_k$ times the fixed weight
in the projected state. Bernstein at fixed output gives convergence
in the projected height as well. Pass to the limit for each finite
disjoint collection before taking the supremum. Continuous dependence
on endpoints makes this a countable supremum.

In [(37.11)](../review/D53.pdf#page=387), move $L^4_t$ inside
the cell $\ell^v$ for $v\le4$. The resulting series costs
$\sum_n2^{n(1/v-1/m')}$. Taking $v=4$ yields decays $3/5$ and
$5/8$ for the two pairs. This agrees with the disjoint target
children in [D16c](D16-retarded.md) and works simultaneously
for arbitrary source subintervals. Use $E_t$ between $s$ and $t$,
with the extra minus for $t<s$ and zero at $t=s$.
[(37.15)](../review/D53.pdf#page=389) follows by summing the
projected solutions. The inputs sum by Plancherel and the dual
in [(36.36)](../review/D53.pdf#page=378), the outputs by geometric
convolution. The time supremum stays inside the square sum.
Applying the same bounds to omitted input lists gives vanishing
tails. At $S_0'$ the two strict powers in
[(36.34)](../review/D53.pdf#page=376) even give absolute output
summability for zero data.

## The variation exponent

For each observation time and each source interval $E$, the
operator from $R'$ to the unprojected half-order state has exactly
the dual free norm on $E$. This is [(37.23)](../review/D53.pdf#page=392)
with the Euclidean pair norm. [Theorem 36.3](../review/D53.pdf#page=370)
therefore gives size $|E|^{\alpha_R}$ even for a trace outside $E$.
For $1/v_R=1/m'+\alpha_R=1/2+2/b$ apply Hölder over disjoint intervals.
On $N$ equal intervals select independent compact smooth near-maximizers,
each of source norm $N^{-1/m'}$. Their sum has norm one and variation
at least $c h^{\alpha_R}N^{1/v-1/v_R}$. This proves the sharp threshold
$v_S=10/9$, $v_{S_0}=14/13$ for the state. The variation is taken in
the source endpoint at a fixed observation time.

For the fourth norm the direct use of the local length gain gives
$2^{n(1/v_R-1/m'-\alpha_R)}=1$ and leaves a divergent sum.
The repair in [(37.25)](../review/D53.pdf#page=393) uses the local
input weight $A_{R,k}(I)$ while keeping $M_j(K)$ on the output.
Put $\mu=2^k$, $L=2^{-n}h$, $a=4/m$, $\sigma=1/2-2/b$.
By [(31.1)](../review/D53.pdf#page=247) and
[(36.22)](../review/D53.pdf#page=371), after division by $L^{\alpha_R}$
the two bounds on this input weight are
$$
 (\mu L)^\sigma\quad(\mu L\le1),\qquad
 (\mu L)^{-\alpha_R}+L^{a/12}(\mu L)^{\sigma-a/6}
                      \quad(\mu L>1).
$$
For $b>4$ the low branch sums by $\sigma>0$. Both high terms
sum, including for $S$ where $\sigma-a/6=0$.
For $b=4$, integrate the response to individual source times.
Bernstein from $4/3$ to $2$ pays precisely the input half derivative.
The endpoint estimate [(37.27)](../review/D53.pdf#page=394)
preserves the time power. At a single frequency
[(37.24)](../review/D53.pdf#page=393) keeps the geometric kernel
but uses $h^{\alpha_R}$ in place of $A_{R,k}(K)$.
Sharpness of this variation exponent in the fourth norm for $b>4$
remains open.

## Completion and signs

[Continuity](../review/D53.pdf#page=390) follows from increments
of the primitive pulled back to $s$ and joint strong continuity
of $U$. Smooth approximation gives both rows of
[(36.5)](../review/D53.pdf#page=361) in distributions.
The time boundary term in the weak equation is minus the jump of
the pairing of the momentum density with the test. The two
derivatives belong to $C_K H^{-1/2}$ and $L^{m'}_K H^{-3/2}$,
respectively. Compare [D16d](D16-completion.md).

Subtract the zero-data particular solution before applying
[Theorem 36.2](../review/D53.pdf#page=367). A distributional solution
whose height belongs to $L^1_t L^2_x$ on one interior interval
has a continuous order-zero state on all of $K$. If a single recovered
pair is of order $1/2$ then the solution is the completed one from
that pair. There is no spacetime assumption on the difference.

[Scaled traces](../review/D53.pdf#page=395) use a split of both
free test inputs at $h^{-1}$ and the scaled energy for the low
input. For divergence forcing $G_0+\partial_\alpha J^\alpha$
the adjusted state uses $\Pi=\pi_z+J^0$. The two additional terms
are precisely [(37.31)](../review/D53.pdf#page=396), including
$-\partial_i(\beta^i J^0)$. This extends the trace argument of
[D16f](D16-trace.md) through order one with the stated source
norms. The plane kink example has a jump in ordinary momentum.

## Sharpness and independent review

The [compact pulse](../review/D53.pdf#page=397) has zero data
at $s$ and support on the longer side at $\lambda h\simeq1$.
Harmonicity writes its density as $\mathsf a^{\alpha\beta}
\partial_{\alpha\beta}z$. Dilation gives source cost at most
$C\lambda^{\alpha_R}$, and the half-order trace is bounded below.
The same test works on either nonempty side using that side's length.
This extends [D16e](D16-tests.md) from the plane to each graph.
For coincident annuli, [(37.34)](../review/D53.pdf#page=398)
uses only the $O(\varepsilon)$ size of the coefficient perturbation
on the prescribed test. The projected error is absorbed in the three
lower bounds. Optimal decay for separated annuli is undecided.
These are tests of the linear forced problem.

Independent derivations addressed time truncation and weak completion.
Separate review tested concentration on the graph. A fresh referee
read the assembled argument and suggested the refinement at $v_R$.
A further independent calculation checked that endpoint including
$b=4$. No external analytic estimate was imported. The
[checks](../tools/check.py) test interval covers, generation powers,
variation and the mixed exponents. They do not certify the proof.
Human verification of the argument and its inputs is pending.

The next step [D54](D54.md) begins with [(37.35)](../review/D53.pdf#page=399)
and the potential bound [(37.36)](../review/D53.pdf#page=399).
Neither the Jacobi equation nor comparison of two evolving
backgrounds is assumed in the retarded estimate.
