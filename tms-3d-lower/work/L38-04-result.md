# L38-04 · Sharp stability on a common plane

26 December 2026 · [Card](L38.md) · [Physical theorem](../tex/overview.tex)
· [Next](L39.md)

**Verdict.** Accept (L38.1) for the strict range, with the
time supremum inside each block, and also the finite-difference
bound. The loss of one derivative is sharp at every fixed plane
with the stated lower norm control. At weighted equality the same
comparison holds with the corresponding weight on the variation.
There are weaker sufficient input norms below. The full
unweighted variation question there remains open.

The [ambient column](L38-01-energy.md) and the
[normal calculation](L38-02b-normal.md) give two derivations.
They have separate [column](L38-03b-energy.md) and
[normal](L38-03-audit.md) audits. The [sharpness tests](L38-02-sharp.md)
have their own [review](L38-03a-sharp.md).

## Estimates

Use L27's fixed chart $(t,x)=C_p X$, $|p|\le A_1$,
$Q_p\ge q_1>0$, $q=dF$, $P=p+C_p^Tq$, $Q(P)\ge3Q_p/4$,
$a_q=Q(P)^{-1/2}$, $H=\mathbf g^{-1}$, $\Theta=a_q\partial q$.
Keep $T=-nHdt$, $\partial_t=nT+\beta_{\rm sh}$,
$dV_{\mathbf g}=(a_0/a_q)\,dt\,dx=n\,dt\,d\mu_g$,
and positive $dx,dt$ norms. Take $I=[-1,1]$,
$r=1+\gamma$, $2/3\le\gamma\le3/4$, $\Delta=\gamma-2/3$,
$\epsilon_r=\sqrt\Delta$ if $\Delta>0$ and $1$ otherwise.
Define
$$
 x_j^s(f,K)=2^{sj}\sup_K\|P_j f\|_2,\quad
 \|f\|_{Y_s[K]}=\|x^s\|_{\ell^2}
 +\mathbf1_{\{\Delta=0\}}\|(\sqrt{1+j}\,x_j^s)_j\|_{\ell^6}.
$$
The ball is included. Write $X_s(K)$ for the first norm,
$Y_s$ at a single time. Assume $\|q(0)\|_{Y_r}\le c\epsilon_r$
with a sufficiently small uniform $c$. For a smooth exact
graph as in L38 and $L_q v=\partial_\alpha
(a_qH^{\alpha\beta}\partial_\beta v)$ we have
$$
 \begin{aligned}
 \|dv\|_{Y_\gamma[I]}&\lesssim
      \|dv(0)\|_{Y_\gamma}+\|L_q v\|_{L^1_IY_\gamma},\\
 \|q^1-q^0\|_{Y_\gamma[I]}&\lesssim
      \|q^1(0)-q^0(0)\|_{Y_\gamma}.
 \end{aligned}                                                        \tag{1}
$$
The first line uses smooth Sobolev gradients, including the
solutions with compact smooth Cauchy traces. Choose a single
height constant for the $L^6$ representative. The second
holds for the constructed solutions of L31 at the same plane
under the common threshold, including rough data. Constants
depend on the plane bounds and profiles, uniformly in $\gamma$,
both time directions, higher norms and truncations. At equality
both estimates also hold with $X_a$ on the left and $H^a$
on the right for each $0<a<2/3$, at cost
$C(a^{-1}+(2/3-a)^{-1})$.

## How the derivative is recovered

The two methods agree on the homogeneous and finite-difference
statements. In the first method the auxiliary tangent component
$X$ is determined by the successive normal additions of L38-01
(5). With $Z_v=a_q v$,
$$
 \begin{gathered}
 W_\alpha=\partial_\alpha Z_v+\Theta_{\alpha\beta}X^\beta,
 \qquad R_{\alpha\beta}=\mathbf D_\alpha X_\beta-Z_v\Theta_{\alpha\beta},\\
 \mathbf D^\alpha W_\alpha=\Theta^{\alpha\beta}R_{\alpha\beta},
 \qquad
 (dW)_{\alpha\beta}=\Theta_\beta{}^\nu R_{\alpha\nu}
                              -\Theta_\alpha{}^\nu R_{\beta\nu}.
 \end{gathered}
$$
Here $X$ denotes the auxiliary vector only. Codazzi removes
differentiated $\Theta$ and the divergence uses the signed
Jacobi potential. The increment of $R$ contains a new slope
block times the derivative of the previous vertical component,
and a new normal coefficient times a truncated slope derivative.
The truncation is differentiated in time. L38-01 (8) bounds
both increments of the source and their derivatives, including
the frame terms. Its §§5–6 propagate and observe this column
using L18–19 and L24. This proof uses homogeneity at the
commuted time row.

For the forced estimate use L38-02b. Write
$D=(H^{00})^{-1}\square_{\mathbf g}$, $V=(H^{00})^{-1}
H^{\alpha\mu}H^{\beta\nu}\Theta_{\alpha\beta}\Theta_{\mu\nu}$.
The ambient normal obeys $D\nu=-V\nu$. Take
$\nu_j=\nu(\mathsf S_j q)$, $h_j=\nu\cdot\nu_j$
in the ambient metric, $c_j'=h_j-1=-(\nu-\nu_j)^2/2$
with the signed square, and solve
$a_qv=\mathcal P y=\sum_j h_j P_j y$. Then
$$
 \begin{aligned}
 \mathcal P Dy&=(H^{00})^{-1}L_qv-\mathcal R(y),\\
 \mathcal R(y)&=\sum_j\left\{c_j'[D,P_j]y+
 \mathscr B_j P_j y+2(H^{00})^{-1}H(dc_j',dP_j y)\right\},\\
 \mathscr B_j&=\nu\cdot D\nu_j+
          2(H^{00})^{-1}H^{\alpha\beta}
                     \partial_\alpha\nu\cdot\partial_\beta\nu_j .
 \end{aligned}                                                        \tag{2}
$$
The full $V$ cancels. The double time commutator vanishes by
normalization. This retains the terms from the original flux
$-a_q H^{0\beta}\partial_\beta v$. By contrast the direct
slice estimate for $\mathcal V Z_v$, L38-02 (13), fails on
smooth graphs by a factor at least of order
$\lambda^{\gamma-1/2}$. This failure concerns a slice.

On either half $K$ let $E=\|q\|_{Y_r[K]}+
\|\partial q\|_{Y_\gamma[K]}$, $b=\sqrt{\mathcal I(K)}$ and
$\mathcal Z^2=\sum_j2^{-j}\|P_jdy\|_{L^2_KL^\infty_x}^2$.
The estimates L38-02b (3), (10)–(12) give
$$
 \begin{aligned}
 \|dy\|_{Y_\gamma[K]}+\epsilon_r\mathcal Z
     &\lesssim\|dy(0)\|_{Y_\gamma}+\|Dy\|_{L^1_KY_\gamma},\\
 \|\mathcal R(y)\|_{L^1_KY_\gamma}
     &\lesssim(b^2+E b)\|dy\|_{Y_\gamma[K]}+E b\mathcal Z .
 \end{aligned}
$$
L25 and L31 give $E\lesssim c\epsilon_r$, $b\lesssim c+c^3$.
Thus the last term is absorbable even as $\Delta\downarrow0$
at the strict threshold. The free estimate uses the covariant
Hessian and the three-factor estimate L38-02b (4) with all
wave factors present. For the observation at equality the
square root of the optimized excess count lies in $\ell^3$,
paired with the weighted $\ell^6$ variation bound.
All operator inversions have uniform cost in the asserted
norms. The smooth straight segment in the data has Taylor
flux divergence $O_{\rm pair}(\delta^2)$ in $L^1_I H^2$
per increment $\delta$. Sum (1) for these increments before
letting the mesh vanish. L31 permits passage to rough solutions
on each finite set of outputs, then take the increasing limit.
The argument does not assume differentiability of that flow.

## Sharpness and additional input norms

At equality put $0\le\alpha<1/6$, $\delta=1/6-\alpha$,
$B_m^*=\{j:2^m\le1+j<2^{m+1}\}$. Use
$$
 \begin{aligned}
 \|f\|_{X_{\gamma,\alpha}(I)}
 &=\|((1+j)^\alpha x_j^\gamma(f,I))_j\|_{\ell^2},\\
 \|f\|_{G_\alpha}
 &=\left\|\left(2^{(\alpha+1/3)m}
   \|(2^{\gamma j}\|P_j f\|_2)_{j\in B_m^*}\|_{\ell^6}\right)_m
                                                    \right\|_{\ell^2}.
 \end{aligned}
$$
One may replace the output in (1) by $X_{\gamma,\alpha}$
and each input by $G_\alpha$, at cost $C\delta^{-1/3}$.
Indeed the [normal audit §5](L38-03-audit.md) applies (1)
to batches of $\lceil1/\delta\rceil$ successive groups.
For output batches at or above the input batch, the
sixth-to-second norm conversion costs $O(\delta^{-1/3})$
times geometric decay in the batch distance after conversion
of the input. For strictly lower batches the L28 estimate on
individual input groups gives summable decay. This uses no
orthogonality of propagated waves. At $\alpha=0$ the resulting
input lies strictly between $Y_\gamma$ and $H^\gamma$.
For $Y_\gamma$ input use (1) directly and Hölder with
$\|((1+j)^{\alpha-1/2})_j\|_{\ell^3}\lesssim\delta^{-1/3}$.

At every fixed admissible plane and $0<|t_*|\le1$, no
uniform estimate with $H^{a}$ output, $a>\gamma$, holds
for homogeneous variations or data differences, even for
an arbitrarily high fixed Sobolev norm on their initial
difference alone. For the examples the individual graphs
are controlled only in the card's norms. Locally use the
exact tilted null wavetrain
$w\cdot(t,x)+f(\omega\cdot x-c(w)t)$ of L38-02 (5), cut
the two traces off and compare on shrinking balls.
A change of the low slope changes the speed to first order.
A single frequency gives ratio at least
$c_*\delta_j2^{(a-\gamma)j}$ with fixed $\delta_j>0$
at strict order and $\delta_j$ proportional to $(1+j)^{-1/2}$
at weighted equality. For $\gamma<a\le r$ this also excludes
a uniform Hölder exponent strictly larger than $r-a$ for
finite differences. Spatial interpolation of the strict
comparison and the top bound attains $r-a$ for $\gamma<a<r$.

At equality a superposition in **one** null direction and
the exact opposite branch correction L38-02 (10) keep the
variation of the traces purely low. With
$J\le j\le J^2$ separated by four, amplitudes proportional to
$(\log J)^{-1/6}(1+j)^{-2/3}$ force growth $(\log J)^{1/3}$
at $\alpha=1/6$. At $0<\delta\ll1$ take
$J=\lceil\exp(1/\delta)\rceil$. The resulting lower bound
is $c_*\delta^{-1/3}$, also for $G_\alpha$ input since the
low direction has fixed smooth compact traces. For each finite
family take the parameter to zero only after fixing $J$.
Thus the output logarithmic power and the growth of the
constant above are sharp. These tests leave $\alpha=0$
with unweighted input undecided.

## Remaining question

At $\Delta=0$ the graph data are still weighted. Can (1)
use **unweighted** $H^{2/3}$ on the variation and
$X_{2/3}$ on its output? A sufficient replacement for the
positive observation step in this proof is
$$
 \|\mathcal R(y)\|_{L^1_KH^{2/3}}
 \stackrel{?}{\le} o_{c\to0}(1)
 \left(\|dy\|_{X_{2/3}(K)}+\|Dy\|_{L^1_KH^{2/3}}\right) .            \tag{3}
$$
Keep the signed sum in (2). The count norm alone fails the
sequence test L38-01 (20), even on one input. That test gives
no graph counterexample. See the separate
[restricted calculation](M0.B1-10-stability.md) for the role
of the initial frequency configuration. The strict theorem
and (1) require no endpoint conjecture. Global comparison
in physical coordinates is the next L-series test.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L38.md) | (L38.1), steps 1–4 | D1300C4EAE11 |
| [Auxiliary column](L38-01-energy.md) | §§1–8 | 2FD37FB184F7 |
| [Sharpness](L38-02-sharp.md) | §§1–6 | 4EEE747F0B66 |
| [Normal](L38-02b-normal.md) | §§1–6, (1)–(13) | AAE96CADC374 |
| [Normal audit](L38-03-audit.md) | §§1–6, (A), (B) | 1FF5A6107DF6 |
| [Sharpness audit](L38-03a-sharp.md) | phase, correction and scale sum | 701697668BEF |
| [Column audit](L38-03b-energy.md) | §§1–6 | 44F5942F46F0 |
| [Restricted test](M0.B1-10-stability.md) | (1)–(5), separate question | 8E17E49243CF |
