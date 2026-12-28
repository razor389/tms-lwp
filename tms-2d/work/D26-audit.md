# D26 · Audit of the optical construction and wave error

23 December 2026 · [Question](D26.md) · [Draft](../review/D26.pdf) · [TeX](../review/D26.tex) · [Reader](../review/D26.html)

## Scope

For a **given smooth exact graph** on the full plane under
[(2.6)](../review/D26.pdf#page=5), Sections 5–7 construct the
future phase at a common interior slice and verify (4.6) and
(4.8) through both time faces. The comparison wave has the
trace bounds (4.3) and an $O_\chi(\delta)$ error from the
two-sign input space to $L^1_I L^2_x$. The operator input is
[Corollary 3.3](../review/D26.pdf#page=11) with the
[D25 audit](D25-audit.md). No external PDE estimate enters.
The lifespan and the $H^{7/3}\times H^{4/3}$ Cauchy theorem
remain proposed. The draft has yet to derive the slab bounds
from data.

| Proof location | Dependency checked |
|---|---|
| [§5, pp. 14–16](../review/D26.pdf#page=14) | [D06a (1)–(7)](D06-graph.md). An independent weighted calculation (5.5) treats the coefficient error and all returns to low output. |
| [§6.1, pp. 16–17](../review/D26.pdf#page=16) | [D06b (2)](D06-flow.md). Future root, affine and normalized generators, coarea, ray map and phase. |
| [§§6.2–6.3, pp. 17–18](../review/D26.pdf#page=17) | [D06b (3)–(5)](D06-flow.md). Full covariant Hessian, both connection terms, Gauss trace and continuation. |
| [§6.4, pp. 18–19](../review/D26.pdf#page=18) | [D06b (6)–(8)](D06-flow.md). Joint induction in scaled spatial and label derivatives. |
| [§§7.1–7.2, pp. 20–21](../review/D26.pdf#page=20) | [D06c (1)–(6)](D06-correction.md). Unscaled first angular derivative, time slots and two defects. |
| [§7.3, pp. 21–22](../review/D26.pdf#page=21) | [D05b §5](D05-trace.md), [D06c (7)](D06-correction.md) and [D24b §§1–2](D24-waves.md). Full-output bound and both signs. |
| [§§7.4–7.5, pp. 22–23](../review/D26.pdf#page=22) | Refinement (7.9) for the same phases and its sum for separate waves. |

## Decisive estimates

Write $M=M_c$ here, with $A_0,A_c,\alpha_c$ as in (5.1).

1. The time derivative $q_t=\mathsf A^i(q)\partial_iq$ must
be solved before smoothing. In (5.7) the order
$\mathsf A^i\mathsf A^j$ in the divergence is essential.
Bounding a pair of differentiated inputs at $\mu\gg M$ by
one block in $L^2_x$ and one in $L^\infty_x$ leaves
$M\varepsilon B\mu^{1/6}$, which cannot be summed. Instead
the weighted mean square in (5.5) costs $C\varepsilon^2M^{4/3}$
and the weighted first-order coefficient error is at most
$C\varepsilon M^{-1/3}A_0$. This gives $|J|_{11}\lesssim A_0$
even when $B\ll\varepsilon$. The pure time slot of $\partial J$
retains the extra term. The [tilted data in D06d §§2–3](D06-tests.md)
test the failed stronger pointwise bound by $CM^{3/2}B$ alone.

2. The sign in (6.5) follows by commuting on the covector
$Y_\beta$. In coordinates, differentiating
$S_{\alpha\beta}=\partial_\alpha Y_\beta-\mathcal C J_{\alpha\beta}$
cancels $\partial_\alpha J_{\beta\rho}-\partial_\rho J_{\alpha\beta}$.
The remaining two connection terms in (6.6) have positive signs.
For a local coarse jet with $\ell=v=0$, $\eta=(1,0)$ and
only $J_{00}=a_0,J_{22}=b_0,J_{02}=J_{20}=c_0$ possibly nonzero
at the initial slice, the $22$ transport entry is $c_0^2-a_0b_0$.
Indeed the future time root there expands as
$-1+(v_0+v_1)^2/2+O(|v|^4)$ and $V\mathcal C=a_0$.
This checks the sign without imposing a trace condition on $J$.

3. The Hessian bound improves from $2C_1K$ to $3C_1K/2$.
The position derivative bound improves from $3/4$ to below
$1/2$ on both sides of $t_*$. In (6.11) a top label derivative
may be replaced by a spatial derivative of the same order.
The integral of $M/P_*$ is bounded by one. Applying this
coefficient to a free identity matrix in the label equation
would lose the smallness of $B^*-I_2$. It multiplies a positive
derivative of that difference.

4. The order-eleven bound on $S$ pays for the order-ten
estimate of $\partial_t S$ through
$\partial_t S=\mathcal T S-w\cdot\partial_x S$.
An independent identity is
$$
 \partial_t S_{i\beta}-\partial_i S_{0\beta}
 =(\partial_i\mathcal C)J_{0\beta}
        -(\partial_t\mathcal C)J_{i\beta},\qquad
 S_{00}=-w^i S_{i0}.
$$
The unscaled derivative of $d\mathcal C$ costs $P_*K+A_c$.
The weaker $P_*E_1$ estimate would require $d_I A_c(t)$ small
pointwise, which the two integral hypotheses do not supply.

5. The projected null covector is $Y+\mathcal C\,dh_c$.
Its squared norm is $-a_q^2(Vh_c)^2$. Restore $h_c\,d\mathcal C$
before applying the wave operator. The exact trace of
$\mathcal C\partial^2(a+h_c)$ vanishes. Formula (7.6) gives
$i\sigma\mathcal W-\lambda\mathcal P$ with
$\eta=\sigma\xi/\lambda$. The factors $H_q,a_q^2,h_c,dh_c$
are output multipliers throughout. There is no restriction
on the spatial output.

## Refinement and tests

Choose $B(t_*)^2\le X_0/d_I$ with $X_0=\mathcal I(I)$.
This also gives the required average for $B+\varepsilon$.
In the differentiated Hessian equation the only source free
of $S$ is bounded by $C A_0^2$. Gronwall with the previously
controlled coefficient $E_1+M/P_*$ gives
$|S|_{11}\lesssim A_0(t_*)+M X_0$. The extra term for the
third derivative of $a$ occurs in the operator only through
$h_c\,\partial^2\mathcal C$. Writing $D_B=(Md_I X_0)^{1/2}$,
its integrated cost is bounded by
$$
 C\varepsilon^2 M^{1/3}\int_I\alpha_c\,dt
       \lesssim\varepsilon^2 M^{-2/3}D_B.
$$
Consequently (7.9) costs $C_\chi(D_B+\lambda X_0/M)$ without
an additive $\varepsilon^2 d_I$ in $X_0$. On a subdivision
Cauchy–Schwarz sums the square roots. The resulting sum of
separate residuals omits trace jumps.

- On a tilted affine plane $q=0$ the normalized phase is flat,
  although $\mathcal C=\ell_0|\eta|+\ell_{\rm sp}\cdot\eta$
  can be nonzero. For a parallel null profile both defects
  vanish as checked in §7.2. The opposite direction in
  [D06d §1](D06-tests.md) distinguishes the two signs of the
  correction. These profile tests are algebraic.
- Take $\lambda=M^{3/2}$, $d_I=\delta M^{-1/2}$ and
  $B=\varepsilon M^{1/6}$ on disjoint bursts of total duration
  $\delta\varepsilon^{-2}M^{-5/6}$ and zero elsewhere, for
  sufficiently large dyadic $M$ with dyadic $\lambda$.
  Then $X_0=d_I$, $D_B=\delta$, $\lambda X_0/M=\delta$, yet
  $d_I\sup A_c=\delta\varepsilon M^{1/6}$. Restricting to
  a single burst of the stated total duration keeps the last
  error term $\lambda X_0/M$ unchanged. This tests budget
  inequalities without asserting that arbitrary profiles are
  realized by a solution.
- At $M=1$ we have $\lambda=2$. The ball projection, weighted
  kernel moments and all cutoff ratios are bounded. When
  $d_I\ll M^{-1}$ the anchor estimate controls $d_I K$
  directly, and $P_*$ stays close to one.

Independent derivations treated the time slots, ray flow and
wave operator separately. Three fresh referee passes found no
gap under the explicit inputs, including the refinement.
The final text uses the referee's direct Gronwall calculation
for (7.9). The additional sum in §7.5 was checked directly by
the coordinator. Exact jet and concentration tests, source
and link checks complement this review. The PDF uses the
offline reader. A native TeX build and human mathematical
verification remain pending.

## Next proof

[D27](D27.md) starts with [(7.10)](../review/D26.pdf#page=23),
the arc length of the strip $|\Delta\widetilde u|\le\nu$ for
$\nu\ge\lambda^{-1}$. The first derivatives in (7.2) alone do
not justify the square-root width near a double zero. The
next application is the measurable-set spacetime estimate
for $(\lambda\psi_f,d\psi_f)$.
