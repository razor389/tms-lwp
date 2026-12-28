# A4-01 · Annular projections of the graph

21 December 2026 · [Question](A4.md) · [One-form estimate](A4-01-oneform.md) · [Sharpness](A4-01-tests.md)

Use the normalized coordinates, smooth graph, slab (W1) and
observation weights of [A4-01-oneform](A4-01-oneform.md).
Write $s=3/4$, $\lambda=2^j\ge2$, $r=\lambda^{-1}$, and
$\mathsf f=(\Theta(\mathcal Z_a,\mathcal Z_b))_{ab}$. For
$\mathsf U=\Theta$ or $\partial_i q$ ($1\le i\le3$) and every
measurable $D\subset I$, $d=|D|$, we obtain
$$
 \boxed{\begin{aligned}
 \|P_j\mathsf U\|_{L^2_D L^\infty_x}
    &\lesssim e\lambda^{1/4}\sqrt{\log(1+\lambda d)},\\
 \|P_j\mathsf U\|_{L^3_D L^6_x}
    &\lesssim e\lambda^{-1/12}\min(1,(\lambda d)^{1/3}).
 \end{aligned}} \tag{G1}
$$
In particular this proves [L1-01 (10)](L1-01.md). Dependence on the
plane bounds and fixed profiles is as in (W2). No estimate by the
initial data, square sum of block suprema or graph spacetime estimate
is an input beyond the two budgets (W1).

## Frame components

We first prove, for the same two pairs as (W2),
$$
 \|P_j\mathsf f\|_{L^{p_1}_D L^{r_1}_x}
 \lesssim r^s W_{p_1}(d)\big((1+X_I)\Omega_j+b_j^*\big). \tag{G2}
$$
The sequences on $I$ from [A2-01 (6), (9)](A2-01.md) satisfy
$\Omega_j\lesssim e$, $b_j^*\lesssim e X_I$, and
$2^{sj}\sup_I\|P_j\mathsf f\|_2\le\Omega_j$.
For $\lambda d\le C$ with $C$ fixed, Bernstein costs
$C' r^s\Omega_j\lambda^{3/p_1} d^{1/p_1}$, as desired. This includes
every short slab, taking $C\ge c_*^{-1}$ below.

Write $p_{\rm ann}(\xi/\lambda)$ for the symbol of $P_j$.
Choose a smooth even nonnegative unit mass bump $\kappa_{\rm sp}$
in a sufficiently small ball and set $\psi=-\Delta\kappa_{\rm sp}$.
The symbol $m_\psi(\eta)=\int e^{iz\cdot\eta}\psi(z)\,dz$ equals
$|\eta|^2\int e^{iz\cdot\eta}\kappa_{\rm sp}(z)\,dz$, bounded below
on a neighborhood of the fixed annulus since the cosine is at least
$1/2$ on these supports. Thus
$$
 P_j=Q_\lambda P_r^\psi,\qquad Q_{\rm out}=p_{\rm ann}/m_\psi
$$
with zero extension off that neighborhood. This fixes the output
for (W2) before choosing its smallness thresholds. For this transfer
and the parameter expansion (W8) use the present $\psi$ independently
of the auxiliary approximation used to prove (W2). For $\lambda|I|\ge c_*^{-1}$
apply [A3-01-transfer (T8)](A3-01-transfer.md) on each closed half
$I'$ with its choice of sign and averaging in $I$. Put $D'=D\cap I'$.
We can use the same short observation argument on $D'$ if
$\lambda|D'|\le1$.

For the other halves expand **all** of $K_{\mathsf M}$ by (W8),
$\mathsf M=\mathcal Z^{(j)}$. With the fixed forms
$G_{\nu,b}=(\mathcal T_j[K_\nu]f_{cb})\zeta^c$ we have
$$
 P_j f_{ab}=Q_\lambda\mathcal R_{f,j,ab}
          +\sum_\nu Q_\lambda(A_{\nu,a}G_{\nu,b}),\qquad
 A_{\nu,a}G=\varrho^{-1}z_\nu\,G(\mathcal Z_a). \tag{G3}
$$
The factor $\varrho^{-1}$ is outside the average and the full
frame evaluates the one-form. The product bounds (W7)–(W8) give
$\|A_{\nu,a}\|_\infty\lesssim1$,
$[A_{\nu,a}]_{C^{1/2}_x}\lesssim\langle\nu\rangle B$.
For the forms, [A3-01-chord (C8)](A3-01-chord.md) gives
$$
 \begin{aligned}
 \sup_{I'}\|G_{\nu,b}\|_2
 &\lesssim_\psi\langle\nu\rangle^{-22}r^s\Omega_j,\\
 \mathcal E_{I'}(G_{\nu,b})
 &\lesssim_\psi\langle\nu\rangle^{-22}r^s
                 ((1+X_I)\Omega_j+b_j^*).
 \end{aligned}
$$
Consequently (W2) on the interval $I'$ observed on $D'$ estimates
$\sum_\nu A_{\nu,a}Q_\lambda G_{\nu,b}$ by the right side of
(G2) with $|D'|$. This uses the $(3,6)$ comparison directly.

The remaining terms of (G3) are
$Q_\lambda\mathcal R_{f,j}$ and the sum of
$[Q_\lambda,A_{\nu,a}]G_{\nu,b}$. Their joint bounds on $I'$ are
$$
 \begin{array}{c|c}
 \text{norm}&\text{bound up to a fixed constant}\\ \hline
 L^\infty_t L^2_x &r^s\Omega_j\\
 L^2_t L^\infty_x &\lambda r^s\sqrt{X_I}\,\Omega_j\\
 L^3_t L^6_x &\lambda^{2/3}r^s X_I^{1/3}\Omega_j .
 \end{array} \tag{G4}
$$
For the commutators apply (W9) and sum
$\sum_{\nu\in\mathbb Z^{16}}\langle\nu\rangle^{-21}<\infty$.
For the transfer error use (T8) in $L^2 L^2$ followed by the
$C\lambda^{3/2}$ spatial bound, since $\lambda^{3/2}r^{5/4}=\lambda r^s$.
For its slice supremum use (T8) as an identity before projection.
Subtract $\mathsf f(t,x)$ under the spatial integral using
$\int\psi=0$, then [A2-01 (6)](A2-01.md) gives the bound
$C r^s\Omega_j$ by constant translations. The other term has the
same bound by the series and the first form estimate. The last
row of (G4) follows by interpolation of the preceding two, with
no logarithm. Since $\lambda |D'|\ge1$, (G4) fits (G2).
Summing the two half-interval bounds in $p_1$-th powers proves (G2).

## Reconstruction in normalized graph coordinates

The graph identity $\Theta_{\alpha\beta}=a_q\partial_\alpha q_\beta$
and duality give $\mathsf U=A\mathsf f$ with
$$
 A_{\alpha\beta}^{ab}=\zeta^a_\alpha\zeta^b_\beta
 \quad\text{or}\quad
 A_{\beta}^{ab}=a_q^{-1}\zeta_i^a\zeta_\beta^b .
$$
There is no change of slices. By [A2-01 (4)](A2-01.md) and the
$H^{3/4}\to L^4$ inequality in [A2-01-frame](A2-01-frame.md),
$$
 \|A\|_\infty\lesssim1,\quad [A]_{C^{1/2}_x}\lesssim B,\quad
 \|\partial_x A\|_4+\|\mathsf f\|_4+\|\mathsf U\|_{H^s}\lesssim e .
$$
Here the last norm also follows directly from the solved time slots
and the multiplier bound in A2. For $\lambda d\le1$ apply Bernstein
to $P_j\mathsf U$ directly. Otherwise the main term $A P_j\mathsf f$
has the desired estimates by (G2). For the full commutator and the
kernel $k_j$ of $P_j$, use
$$
 \begin{aligned}
 \|[P_j,A]\mathsf f\|_\infty
 &\le \||z|^{1/2}k_j\|_{4/3}[A]_{C^{1/2}_x}\|\mathsf f\|_4
 \lesssim e\lambda^{1/4}B,\\
 \|[P_j,A]\mathsf f\|_2
 &\le \||z| k_j\|_1\|\partial_x A\|_4\|\mathsf f\|_4
 \lesssim e^2\lambda^{-1}.
 \end{aligned} \tag{G5}
$$
For the second line integrate $A(x-z)-A(x)$ along the segment and
use Hölder on the two translated inputs. The half moment in the
first line has scale $\lambda^{3/4-1/2}$. These are absolute
kernel bounds, so both comparable high inputs projecting to low
frequencies and the unrestricted product $A P_j\mathsf f$ are
covered. The costs are $Ce\lambda^{1/4}\sqrt{X_I}$ in $L^2 L^\infty$
and, by interpolation, $Ce^{4/3}\lambda^{-1/6} X_I^{1/3}$ in
$L^3 L^6$. They fit (G1) since $e,X_I\le1$ and $\lambda d\ge1$.
Interpolating the entire first line of (G1) with the energy would
leave $\log(1+\lambda d)^{1/3}$ in the finite pair. Only errors
were interpolated in (G4)–(G5).
