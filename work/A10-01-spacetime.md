# A10-01 · Spacetime tails and continuity

21 December 2026 · [Blocks](A10-01-background.md) · [Graph limit](A10-01-graph.md) · [Tests](A10-01-tests.md) · [Result](A10-01.md)

Use the original $dt,dx$ norms on $I=[-1,1]$, $s=7/4$ and
$\beta=11/18$. In this note $\beta$ is an exponent.
For any tensor in positive component norms set
$$
 \|U\|_{\mathcal Y}=\sum_{k\ge0}\|P_k U\|_{L^3_I L^6_x},\qquad
 \|U\|_{\mathcal Z}^2=
 \int_I\sum_{k\ge0}2^{2\beta k}\|P_k U(t)\|_\infty^2\,dt .
$$
Thus $\mathcal Z=L^2_I B^\beta_{\infty,2}$, and the sum in
$\mathcal Y$ is outside both spacetime integrals.

## Strong convergence

By [B1](A10-01-background.md) and [G5–G6](A10-01-graph.md)
the individual estimates pass to the constructed $r$ and
$\Theta$ at every $k$. Indeed $C_I L^2$ convergence costs
only $C2^{3k/2}$ and $C2^k$ respectively at that fixed output
by Bernstein on this finite interval. With $E$ the initial
$H^s$ slope size, the tails above $K\ge0$ obey
$$
 \begin{aligned}
 \left(\sum_{k>K}2^{2\beta k}
      \|P_k r\|_{L^2_I L^\infty}^2\right)^{1/2}
   &\lesssim E\sqrt{1+K}\,2^{-19K/1044},\\
 \sum_{k>K}\|P_k\Theta\|_{L^3_I L^6}
   &\lesssim E2^{-K/348}.
 \end{aligned} \tag{S1}
$$
Use Tonelli on the first sum and $73/116-\beta=19/1044$.
This also holds for all truncations with a profile constant.
It proves strong convergence in both norms, including for any
sequence of admissible planes and data converging as in
[T7](A10-01-tail.md). The low ball requires no spatial inversion.

## A uniform estimate at lower input regularity

For two constructed solutions write $\Delta$ for the difference,
$e_a=\|r[D^a]\|_{H^s}$, $E=\max e_a$, $e_-=\min e_a$, and
$P=\max |p^a|$. Define
$$
 h_0=\|r[\Delta D]\|_2+|\Delta p|(P+e_-)e_-,\quad
 z=\min(1,h_0/E),\quad
 \sigma_*=(1+\sqrt{17})/8 .
$$
For each fixed $5/8<\sigma<\sigma_*$ put
$\gamma=2\sigma/3-5/12>0$. Then
$$
 \boxed{\begin{aligned}
 \|\Delta r\|_{\mathcal Z}&\lesssim_\sigma
       E z^{(\sigma-\beta)/(\sigma+3/2)},\\
 \|\Delta\Theta\|_{\mathcal Y}&\lesssim_\sigma E z^{\gamma/s}.
 \end{aligned}} \tag{S2}
$$
If $E=0$ both left sides vanish, and if $h_0=0$ this follows from
[A9 (2)](A9-01.md) by taking the strong slope limit, then using
(G2) for identical planes or zero perturbations. For $h_0\ge E$
use (S1) and the unit block of (B1). Assume $0<z=h_0/E<1$.

First, the [A5 iteration (S5)](A5-01-slabs.md) gives
$\|P_k r^a\|_{L^2_I L^\infty}\lesssim_\sigma e_a 2^{-\sigma k}$.
Indeed starting at $\sigma_0=11/18$ take
$$
 \sigma_{j+1}=\tfrac12(\sigma_j+\chi(\sigma_j)),\qquad
 \chi(x)=\tfrac34-\frac{1-x}{2(1+x)} .
$$
The sequence increases to the positive fixed point $\sigma_*<2/3$.
At each finite step the gap to $\chi(\sigma_j)$ is positive,
so the squared block sum is bounded by $C_j e_a^2$ with the
same smallness threshold. Take finitely many steps to exceed
$\sigma$. Apply the two time directions and affine return of
(B1), then pass at fixed output to the constructed solutions.
No bound at $\sigma_*$ is used.

By the smooth low estimate A9 (2) passed to the limit at common
cutoffs, $\|\Delta r\|_{C_I L^2}\lesssim h_0$. Consequently
$$
 \begin{aligned}
 \|P_k\Delta r\|_{C_I L^2}&\lesssim E\min(z,2^{-sk}),\\
 \|P_k\Delta r\|_{L^2_I L^\infty}&\lesssim_\sigma
                  E\min(z2^{3k/2},2^{-\sigma k}).
 \end{aligned} \tag{S3}
$$
Split the weighted square sum in the second line at
$2^k=z^{-1/(\sigma+3/2)}$, rounding down the index. Both
geometric sums give the first bound of (S2). For a spatial
derivative, Bernstein and mixed Hölder give
$$
 \begin{aligned}
 \|P_k\partial_x\Delta r\|_{L^3_I L^6}
 &\lesssim 2^k\|P_k\Delta r\|_{C_I L^2}^{1/3}
                   \|P_k\Delta r\|_{L^2_I L^\infty}^{2/3}\\
 &\lesssim_\sigma E\,2^{(1-2\sigma/3)k}
                           \min(z,2^{-sk})^{1/3}.
 \end{aligned}
$$
Split at $2^k=z^{-1/s}$ and sum absolutely, using
$1-2\sigma/3-s/3=-\gamma$. Also sum the first line of (S3)
with weight $2^{13k/8}$ for the bounded spatial Hölder norm
$C^{1/8}$, using Bernstein and the bound on translations by
$C\min(1,2^k|y|)$ times the block supremum. This yields
$$
 \|\partial_x\Delta r\|_{\mathcal Y}\lesssim_\sigma E z^{\gamma/s},
 \qquad
 \|\Delta r\|_{C_I C^{1/8}}\lesssim E z^{1/14}. \tag{S4}
$$
In particular $\|\partial_x r^a\|_{\mathcal Y}\lesssim_\sigma e_a$
by the same one-solution calculation with $z=1$.

## Returning the coefficient of the second form

By (G1)–(G2) write $\Theta=A(p+r)\partial_x r$ with a smooth
even matrix on the common margin. For any bounded coefficient
$B\in C_I C^{1/8}$ and $U\in\mathcal Y$,
$$
 \|BU\|_{\mathcal Y}\lesssim\|B\|_{C_I C^{1/8}}\|U\|_{\mathcal Y}.
 \tag{S5}
$$
Indeed $U=\sum P_j U$ in $L^3_I L^6_x$ by absolute summability
and distributional reconstruction. The term $B P_kU$ sums
directly. The kernel moment in $[P_k,B]U$ costs
$C2^{-k/8}\|B\|_{C_I C^{1/8}}\|U\|_{L^3_I L^6}$, including $k=0$.

Order the solutions so $e_1=e_-$. Write $\mathsf A_a=A(p^a+r^a)$.
All cross evaluations at $p^a+r^b$ have $Q\ge q_1/2$ by the
common smallness. Extend $A$ by an even smooth cutoff in $Q$
and $|q|^2$ equal to one on this bounded range, zero for
$Q\le q_1/4$ or large $|q|$. The extension has bounded first
and second derivatives with $|DA(q)|\lesssim |q|$.
Splitting at $p^0+r^1$ gives
$$
 \|\mathsf A_1-\mathsf A_0\|_{C_I C^{1/8}}
 \lesssim |\Delta p|(P+e_-)+E z^{1/14}. \tag{S6}
$$
For the plane term use $|DA|$ for its supremum and
$C|\Delta p|[r^1]_{C^{1/8}}$ for its seminorm by the second
derivative bound. For the perturbation term use the integral
of $DA$ times $\Delta r$ and (S4), with
$\|r^a\|_{C_I C^{1/8}}\lesssim e_a$. The extension avoids
any timelike segment requirement on distant planes.
Finally
$$
 \Delta\Theta=\mathsf A_0\partial_x\Delta r+(\mathsf A_1-\mathsf A_0)\partial_x r^1 .
$$
By (S4)–(S6) this costs at most
$C_\sigma(E z^{\gamma/s}+h_0+e_- E z^{1/14})$ in $\mathcal Y$.
Since $0<\gamma/s<1/14$ this proves (S2).

Thus on the small ball both spacetime norms have a uniform
modulus. For data truncation $h_0\lesssim 2^{-sJ}e$ where
$e=\|r[D]\|_{H^s}$. In this application take $\delta$ small
enough that $S_JD$ is in the common comparison range. Equivalently
apply the smooth proof to $S_nD,S_JD$ with the margin in the
[tail estimate](A10-01-tail.md) and let $n\to\infty$.
For this passage either power $b$ in (S2) satisfies
$E\min(1,h_0/E)^b\le E^{1-b}h_0^b$, even for a very small
truncated input size $E>0$.
The uniform spacetime conclusion differs from the top slope norm
as [the examples](A10-01-tests.md) show. No optimality of the
exponents in (S2) is asserted.
