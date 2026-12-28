# D25 · Audit of the first manuscript sections

23 December 2026 · [Question](D25.md) · [Draft](../review/D25.pdf) · [TeX](../review/D25.tex) · [Reader](../review/D25.html)

## Status and reading order

The fixed-time comparison in Lemma 3.1 and the signed trace
comparison in Proposition 4.1 have proofs under their explicit
phase and tail hypotheses. Section 4.3 checks the implication
from a coarse optical estimate, with that estimate and the
integrated wave error deferred. Theorem 1.1 and Proposition 1.2
are proposed statements for review. The [D24 guide](../review/D24.pdf)
tracks the larger argument. There is no external PDE estimate
in the fixed-time proof.

| Draft | Scope and cross-check |
|---|---|
| [§1, pp. 2–3](../review/D25.pdf#page=2) | [D24a §§1–2](D24-theorem.md), [D21a (2)](D21-flux.md), [D21c (3)](D21-traces.md), [D24f](D24-physical.md). Proposed theorem, scaled stability (1.5), separate ordinary estimate (1.6) and target slope estimate (1.7). |
| [§2, pp. 4–5](../review/D25.pdf#page=4) | [Conventions](../notes/notation.md) and [D06a §§1–2](D06-graph.md). Signed Gauss identity, affine chart, short interval and the Sobolev part of the tail bound. |
| [§3.1, p. 6](../review/D25.pdf#page=6) | [D05a (1)–(4)](D05-weight.md). Operators (3.4), uniform bounds (3.5), independent endpoint variables and one sign. |
| [§§3.2–3.4, pp. 7–9](../review/D25.pdf#page=7) | [D05a §§3–5](D05-weight.md). Chord map, local absorption (3.9), separated representation (3.10) and bounds between cubes (3.14). |
| [§3.5, pp. 9–11](../review/D25.pdf#page=9) | [D05b §§1–2](D05-trace.md) and [D05a (10)](D05-weight.md). Flat comparison, remainder (3.17), sharp cutoff test and single column. |
| [§§4.1–4.2, pp. 11–12](../review/D25.pdf#page=11) | [D05b §§3–4](D05-trace.md) and the trace part of [D24b (3)](D24-waves.md). Both signs, full spatial output and exact compressed inversion. |
| [§4.3, pp. 12–13](../review/D25.pdf#page=12) | [D06b (1)–(4)](D06-flow.md) and [D06c (1), (5)–(6)](D06-correction.md). Conditional verification of the derivatives in (3.3) and (4.1). |

## Calculations and adverse tests

1. The normalized chart is a constant change of variables
preserving the slices. Its determinant is $\sqrt{Q_p}$.
The transformed current is $\varrho U_q$ with
$\varrho=Q_p^{-1/2}a_q^{-1}$. The vertical projection of
$E_vV$ onto the actual graph has squared norm
$-a_q^2(Vh_c)^2$. The omitted normal component is spacelike.
There is no use of a zero shift or of minimality for $a$.

2. For the tail the square of the radial weight integrates to
$3\pi M_c^{-2/3}$. A slice with fixed rescaled Fourier support
in $3<|\xi|/M_c<4$ and height
$\varepsilon M_c^{-4/3}f(M_c x)$ has bounded slope budget but
$\lambda\|h_c\|_\infty\simeq_f\varepsilon M_c^{1/6}$.
Expanding the exponential directly in $\lambda h_c$ fails this
test. The kernel identity (3.8) uses the actual phase throughout.

3. The frequency displacement is a vector. In the shear
$U=x\cdot(I_2+\alpha e_1e_2^T)\xi$ its value is
$\alpha\xi_2 e_1$. Euler's identity is written in components
in §3.2 to avoid transposing it under the label-first convention
of §4.3. The determinant is unchanged by transposition.

4. At each point of a chord the smooth spatial factor is
expanded in two variables. Three derivatives yield an absolutely
summable sequence even with the frequency supremum taken before
the sum. Each mode separates into two endpoint modulations. The
actual gradient term is restored by the finite measure (3.12).
If the representation sizes of $s_1,d_1$ are at most $1/10$,
the coefficient of the squared norm is at most
$$
 (1+1/10)(1-1/10)^{-2}-1=29/81<1/2.
$$
The Hilbert–Schmidt bound is finite before absorption. Using
only a pointwise bound on the Jacobian error in place of the
separated representation would leave the operator estimate open.

5. Between distant cubes the proof uses three integrations
in frequency and seven derivatives for the six box variables.
Set the endpoint values only after taking these derivatives.
The chord term in (3.15) consumes one additional derivative of
$\partial_\xi C_{\rm ph}$. The constant, polynomial and remainder
bounds in (3.16) use respectively eleven, thirteen and seven
derivatives of $G$. The fourth-order integral remainder costs
$$
 \tau^4\lambda^2 M_c^{-2}
  =C_0^4\varepsilon^4(\lambda^2/M_c^3)M_c^{-1/3},
 \qquad \lambda^2/M_c^3\in\{1,2,4\}.
$$
The case $j=1$ is included. A sharp annular indicator in the
comparison itself gives order-one error under arbitrarily small
frequency dilation, as in Remark 3.2.

6. Spatial mixed derivatives alone miss the term $t|\xi|$ in
$U_\sigma$. The explicit time row in (4.1) controls that
possibility. Differentiating the true exponential gives the
column $(1,-\partial_t\Phi_\sigma/\lambda,
i\partial_x\Phi_\sigma/\lambda)^T$ times $\chi$.
The input direct sum eliminates mixed signs in
$\mathcal B_t\mathcal A_t^*$. Cancellation of odd entries follows
after the two flat comparisons. Reversing the product would
introduce cross terms. The inverse on the band has leading norm
$1/(2\min(1,c_1^2))$. Uniformity as $c_1\to0$ fails on the
plane. The approximation controls all output frequencies, while
the exact equality applies only to the projected top two rows.

## Independent checks and derivative count

Independent derivations treated the positive weight and the
signed trace separately. Fresh referee passes checked the
operator argument, the graph and statement, and the general
amplitude estimate. The resulting revisions specify the common
data class for both stability estimates, the smallness and
constant dependence in §2.3 and the component form of Euler's
identity. The referees found no gap in the stated conditional
fixed-time claims. These are internal mathematical checks.
Human review of the proof remains open.

The [three-page supplement](../review/D25-orders.pdf) gives a
separate refinement for general two-point amplitudes. The
[calculation](D25-orders.md) gives a uniform bound at order five.
At order four the block sum decays as $(1+R)^{-2}$. A referee
observed that the direct frequency integration gains two powers
past $R=\lambda/M_c$. Summing both regimes gives
$$
 \|\mathcal K[A]\|_{2\to2}\lesssim [A]_4\log(2+\lambda/M_c).
$$
Disjoint separation shells in the flat example give matching
growth. The phase hypotheses are unchanged. The derivative
threshold here has no implication for the sharp Sobolev order
of the nonlinear equation.

## First remaining proof in the manuscript

It remains to construct the common-anchor solution with (4.6),
in particular
$$
 |\mathbf D_{\mathbf g_v}^2\mathcal U|_{11}\lesssim K,\qquad
 |\partial_\eta\partial_x\mathcal U-I_2|_{11}\lesssim\delta .
$$
[D26](D26.md) begins with the pure time derivatives of $a$ and
then tests the full Hessian transport on the coarse graph.
The next application is (4.8) on the true graph. The graph
calculations in D06 and D05b §5 are the leads for that step.

The local print has 13 pages and a linked contents page. The
offline reader and source checks cover math rendering, equation
references and links. No native TeX build was available. These
file checks give no mathematical certification.
