# D32 · Recovering a spatial test on the graph

23 December 2026 · [Question](D32.md) · [PDF](../review/D32.pdf#page=56) · [Reader](../review/D32.html#sec:recovery) · [Expanded TeX](../review/D32.tex) · [Next](D33.md)

## Scope and dependencies

[Proposition 16.1](../review/D32.pdf#page=56) gives (15.18)
on a given smooth exact graph under (11.1). The only data
on the locally $C^1$ one-form are one $L^2_x$ trace and
$\mathcal LG\in L^1_JL^2_x$ on the full slab as in
Proposition 12.1. The latter gives $E_G<\infty$.
In (16.2) the geometric term is bounded by
$C_\psi d_*(U_j(t)+Z_P)E_G$, where
$d_*=\min(\varepsilon r^{1/3},\sqrt r\min_W B)\le Z_P$.
The remaining integral is over the part of the chosen side
of length $2r$ and contains only $\|\mathcal LG\|_2$.
There is no short interval condition (2.6) or smallness
requirement on $\mathcal I(J)$. The first use of (2.6)
in this section is in the next question (16.21).

| Step | Location | Inputs |
|---|---|---|
| Frozen product, boundary term, exact source | [pp. 56–57](../review/D32.pdf#page=56) | (15.2)–(15.4), (15.9)–(15.10), §14.2 |
| Weighted row, tilt, kernel comparison | [pp. 57–58](../review/D32.pdf#page=57) | (13.6), (13.9)–(13.12), (13.16)–(13.18), (13.21), (15.13) |
| Full and subtracted columns, coordinate correction | [pp. 58–59](../review/D32.pdf#page=58) | (11.2), (14.6)–(14.7), (16.5)–(16.10) |
| Coordinate divergence defect | [p. 59](../review/D32.pdf#page=59) | §12.1, (15.3), (16.3) |
| Local square integrals and the operator bound | [pp. 59–61](../review/D32.pdf#page=59) | (11.4), (11.12), (13.5), (13.9), (13.13)–(13.14), (13.17) |
| Joint sum in time and scale | [pp. 61–62](../review/D32.pdf#page=61) | (11.3), (15.1), (15.12), (16.13)–(16.16) |

The support box, reference profiles and constants are fixed
for both orientations after fixing $\psi$ and the time cutoff.
The direction changes at the midpoint and the two values are
kept separate there. The partial frame $A=e^{(j)}(P)$ is held
fixed in the integral. No differentiation through this choice
is used. No paper estimate is imported. The calculations in
[D09b](D09-recovery.md) and [D09c](D09-tilt.md) were used
as leads for the frame calculation. The direct coordinate
proof and the joint square sum go beyond those bounds.

## Independent sign check in coordinates

Use $\eta_A^\mu=A^Tdx^\mu$, $a_*=H_v^{00}$, and let
$M_v=\varrho_v A^T$, $M(P)=\varrho(P)e(P)^T$. Write the
source of (16.13) directly in divergence form,
$$
 \mathcal S_0=\partial_\mu(\mathsf B^\mu G),\qquad
 \mathsf B^\mu G=
 \big(\varrho H_q^{\mu\nu}G_\nu,\,
           \varrho_v A^T(dx^\mu\wedge G)A\big).
$$
The derivative is at $R$. Thus
$\mathsf B^\mu+\mathsf D^\mu=\mathsf P(\eta_A^\mu)M_v$.
In coordinates the full curl has constant coefficients.
Integrating $\mathsf H_{A,r}\mathcal S_0$ on the active
side gives boundary matrix $\mathsf J(\eta_A^0)\mathsf B^0/a_*$
against $\psi_r$. The two factors $-\iota$ come from the
active trace and the outward conormal. The regular matrix
is $-\mathsf R_\mu\mathsf B^\mu$, where $\mathsf R_\mu$
is the scaled regular derivative in (16.3). In (16.14) the
two checks reduce to
$$
\begin{aligned}
 M(P)-\mathsf J(\eta_A^0)\mathsf B^0/a_*&=T_0,\\
 \mathsf R_\mu\mathsf B^\mu
   &=\Psi_{A,r}M_v-\mathsf R_\mu\mathsf D^\mu .
\end{aligned}
$$
The second equality uses (15.8) off the testing slice.
This also checks the two densities in $T_1$ with respect
to $dh$. Normalizing the direct trace by $M_v^{-1}$ gives
$$
 M_v^{-1}\frac{\mathsf J(\eta_A^0)}{a_*}\mathsf B^0
   = I_3-\frac{dx^0\otimes\mathsf L^{0\cdot}}{\varrho_v H_v^{00}},
 \qquad
 \mathsf L=\varrho_v H_v-\varrho H_q .
$$
Its $00$ entry is $\varrho H_q^{00}/(\varrho_v H_v^{00})$.
On an affine graph with $q=0$ the two densities are one,
the frames agree, and both $T_0$ and $T_1$ vanish.

There are two different cancellations here. For the frame
column (16.5), the cofactor row in (16.7) loses its term
linear in $\zeta_0$. The coordinate matrix above may retain
such a term. For example let $v=0$, $\ell_0=0$, $\ell_1\ne0$
and vary $q$ by $\zeta_0dt$. At zero the variation of
$\varrho H_q^{01}$ is $\ell_1\zeta_0$, by differentiating
(2.4). This is an algebraic test of the coefficient.
The coordinate proof avoids connection errors by keeping
$\varrho H_q G$ under the divergence.

## First failed shortcut in the subtracted estimate

In (16.11) take $c=w(R)-w(P)$. The first false step in
passing to coordinates would be to replace $w(R_0)$ by
$c(P,R_0)$ in (16.12) without adding
$(P_r^\psi E_*)(P)w(P)$, $E_*=e^{-T}$.
The coframe correction alone cannot be bounded in $L^2_x$
by a finite multiple of $M_c(t)$, even with the graph and
scale fixed, whenever $q(t)\ne0$ and $\psi\ne0$.

Indeed $E_*(t)-I_3\in L^2_x$ by (11.11), uniform
invertibility and $\sum_{k\ge0}\|P_k q(t)\|_2<\infty$.
If it vanished identically, orthonormality in (2.4) would
give $(\ell+q)^{\otimes2}=\ell^{\otimes2}$ on the slice.
Continuity on the connected plane and square integrability
would force $q=0$. The Fourier multiplier of $P_r^\psi$
is nonzero almost everywhere. For a direct check, the
Fourier transform of a nonzero compactly supported test is
entire and nonzero at some real point. Fix the second
coordinate of that point and discard the discrete zero set
in the first variable. At every remaining first coordinate
the zeros in the second variable are again discrete.
Apply Fubini. Since constants are annihilated, there is a
constant column $b$ and a bounded ball $B_0$ with
$\|(P_r^\psi E_*)b\|_{L^2(B_0)}>0$.

Choose $R_*>0$ so that $B_0+B_{C_0r}(0)\subset B_{R_*}(0)$.
For $n\ge1$ put
$$
 \chi_n(x)=\eta\left(\frac{\log(|x|/R_*)}{n}\right),\qquad
 w_n=b\chi_n,\qquad G_n=E_* w_n ,
$$
where $\eta$ is smooth, one on $(-\infty,0]$ and zero on
$[1,\infty)$, and extend $\chi_n$ by one at zero.
Each $G_n$ is admissible by smoothness and compact spatial
support. The frame entries of $G_n$ are constant in time and
$$
 \|\nabla_x\chi_n\|_2^2=\frac{2\pi}{n}\|\eta'\|_2^2,\qquad
 M_c(t)\le C_0 r |b|\,\|\nabla_x\chi_n\|_2 .
$$
On $B_0$ the frame average and $\mathcal U$ vanish because
$w_n$ is constant throughout the displacement region.
The coframe correction there equals $(P_r^\psi E_*)b$ for
every $n$. This proves the failure. The example concerns
the coframe correction for arbitrary one-forms on the given
graph. It leaves bounds involving $E_G$ or a separate source
norm intact and asserts nothing about a column restricted
by the Codazzi equations.

## Why the two square sums converge

Fix the graph, interval $J$, one half $J'$, one-form $G$
and the tests for every $j$ with $j\ge1$, $2^{-j}\le c_*|J|$.
Take the time supremum **inside** the square sums over
cells and scales. Grid origins may vary with the scale.
Adding the right side of (16.17) in squares over $j$
would repeat the same bound infinitely often. Return to
the three integrals of (16.14) before summation.

* For a coefficient on an output square of side $r$,
the normalized local $L^2$ bound at fixed displacement
controls the spatial operator by (16.16). An input of size
$(\delta r)^{-1}$ on a disk of radius $\delta r$ tests this
step with coefficient $\delta^{-1}$ on the same translated
disk for $0<\delta<1/4$. On an output disk of radius $r/2$
the output is of order $r^{-1}$ at $\tau=0$. The operator
cost stays of order one although the coefficient supremum
diverges.
* The linear errors use $r\min_W\Lambda_j$ from (13.5) with
an arbitrary comparison time, while the quadratic ones cost
$d d_*$ with $d=\varepsilon r^{1/3}$. The two minimizing
times need not agree. Enlarging one cell costs bounded
overlap at each scale, even at a grid boundary. The squared
costs sum by (11.3) and $\sum_{j\ge1}2^{-2j/3}<\infty$.
* Spatially decompose the single input $(\varrho f,\Omega)$
before applying the matrix at $P$. The low input gains
$(2^n r)^2$ by spatial affine cancellation of $\mathsf H_A$,
including the block $n=0$. Above $r^{-1}$, inversion on the
input annulus and two integrations by parts give
$(2^n r)^{-2}$. There is no time integration by parts
at this step. Summing in $\ell^1$ over the enlarged cells
first gives the $\ell^2$ bound in cells. The remaining
convolution in the scale difference is summable. Use
Minkowski to bound the $\ell^2_n L^1_t L^2_x$ norm by
$L^1_t\ell^2_n L^2_x$, followed by spatial Plancherel.

This argument permits either direction and arbitrary curl.
There is no input restriction on $G$, output projection,
or angular decomposition. The scalar profile after composition
with $A$ does not need spatial cancellation on each slice.
The gain in (16.20) uses the source kernel in the original
coordinates. The joint sum is for the remainder only.

## Review and handoff

Independent derivations checked the frame subtraction, the
tilt and the simultaneous summation. Fresh referee passes
supported §§16.1–3 and the coframe test, the coordinate
calculation through (16.17), and the additional Corollary 16.2
through (16.20). The [consistency checks](../tools/check.py)
compare the regular derivative with a direct flux calculation
using a symmetric Hessian with mixed entries and test 162
oriented boundary entries with rational arithmetic. A discrete
translated concentration tests the square integral at equality.
These are internal checks and do not certify the proposed
well-posedness theorem.

The first pending formula in the manuscript is
[(16.21)](../review/D32.pdf#page=62). [D33](D33.md)
asks for the change of the principal term under an annular
output projection. The estimate for projected one-forms,
propagation and the nonlinear argument are still pending
in this draft.
