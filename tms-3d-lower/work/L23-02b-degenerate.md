# L23-02b · A degenerate angular direction and the unmasked operator

25 December 2026 · [Card](L23.md) · [Exact saddle construction](L23-01-cone.md)
· [Observation](L23-02-observation.md)

## Changing the velocity amplitude

This supplement addresses unrestricted $(\lambda/M)\mathcal J$.
It uses [L23-01 (S1)–(S11)](L23-01-cone.md), including the
verification of the graph, the tilt and the common interior anchor.
Keep $I=J=[0,1]$, $t_*=1/2$, $\gamma=2/3$ and the three profiles
there. I claim there is a **fixed** such graph and cutoff with
arbitrarily small $E,D$ for which each of (L23.1), (L23.2)
and both bounds (L23.3) fails along dyadic $\lambda\to\infty$.
For the operator use the positive sign, scalar row, same real
radial plateau and full angular input $\alpha=1$. In particular
the kernel assertion here concerns the unmasked row.

In (S2) replace $2$ by $\theta\in[1/2,2]$ and set
$B_*(\theta)=\theta/(A_* t_*^2\ell_1\ell_2^2)$.
Choose $A_*>0$ once by the strict anchor inequality after (S6).
All estimates up to (S11) are uniform on this compact parameter
set. Indeed the upper bootstrap uses the maximum amplitude in
(S3), the leading lower bound for $D$ uses the first profile
alone and the coefficient of $A_*$ at the anchor is unchanged.

At fixed sufficiently large $M$, the solution depends continuously
on $\theta$ at every fixed Sobolev order for slopes. Use the
subtraction estimate in (S3) for the exact solutions, now with
their initial difference, then interpolate with the uniform
higher bounds at this $M$. The heights converge as well by
integrating the time component. The spatial contraction in (S4)
is uniform, so the physical profiles and their finite derivatives
are continuous in the parameter by composition. Time jets use
the solved equation. The coarse rays and their jets are
continuous by the variational equations and the invertible
ray Jacobian in [the ray lemma](../tex/rays.tex). This also
gives continuity of the velocity $\widetilde w_0$ defined
after (S11) at $(0,0,\mathbf e_1)$.

At the pole, for
$f_\circ=(\partial_t+\widetilde w_0\cdot\partial_x)
 \widetilde u(0,0,\omega)$,
the value and both first derivatives vanish exactly. Its
spherical Hessian by (S10)–(S11) is
$$
 \begin{pmatrix}\theta-1&0\\0&-1\end{pmatrix}+o_M(1).
                                                                    \tag{1}
$$
The determinant changes sign. For some parameter the Hessian has
rank one because the second diagonal entry stays away from zero.
Fix that graph, $M$, anchor and velocity from now on. In local
smooth angular coordinates $(b_1,b_2)$ with orthonormal basis
at the pole and $b_2$ along the kernel, Taylor's formula gives
$$
 |f_\circ|\le C_M(b_1^2+|b_2|^3).
                                                                    \tag{2}
$$
The constants below can depend on this fixed construction.

## A coherent set for the corrected row

Let $T_0=\lambda^{-3/4}$, $L_0=\lambda T_0$. On the strip of
labels $|b_1|\le c L_0^{-1/2}$, $|b_2|\le c L_0^{-1/3}$ and
$0\le t\le T_0$,
$$
 \lambda|\widetilde u(t,t\widetilde w_0,\omega)
             -\widetilde u(0,0,\omega)|
 \le C_M(c^2+c^3+\lambda T_0^2).                               \tag{3}
$$
Here $c$ is a small constant. This follows from (2) by Taylor
expansion in graph time. At $t=T_0$ the angular area is
$\gtrsim_M L_0^{-5/6}$, exceeding the proposed $O(L_0^{-1})$
at width $1/\lambda$, since $S_0\asymp T_0$.
The frequencies satisfy $M P_M\le C_0\lambda$ eventually and
the forcing budget diverges by (S6).

There is a spatial box on which (3) persists with right side
$C_M(c+c^2+c^3+\lambda T_0^2)$.
Write $p_\circ=\partial_x\widetilde u(0,0,\omega)$ and
$p_0,p_1,p_2$ for its pole value and the two first derivatives
at the pole. These form a basis by (S10), since
$\partial_x\widetilde Z=\mathcal Z\mathsf T$ is invertible and
Euler's identity supplies the radial column. Use the spatial
displacements $X$ satisfying
$$
 \lambda|p_0\cdot X|\le c,\quad
 \lambda|p_1\cdot X|\le c L_0^{1/2},\qquad
 \lambda|p_2\cdot X|\le c L_0^{1/3}.
$$
Then $\lambda |p_\circ\cdot X|\lesssim_M
 c+c^2+c^3 L_0^{-1/6}$ by second order Taylor expansion.
In the spacetime Taylor error $|X|\lesssim_M T_0$, so the
point $(t,t\widetilde w_0+X)$ works as claimed.

Take the input to the full row to be the indicator of these
labels and a fixed radial subinterval of the plateau in
$\rho/\lambda$, weighted by
$e^{-\mathrm i\rho\widetilde u(0,0,\omega)}$ and normalized in
$L^2_\xi$. By first taking $c$ sufficiently small, then $\lambda$
large, the real part of the output is
$\gtrsim_M\lambda^{3/2}L_0^{-5/12}$ throughout the moving box.
This uses the volume element $\rho^2d\rho\,d\omega$.
The box volume on a slice is $\asymp_M\lambda^{-3}L_0^{5/6}$.
For the observation measure $\mathbf1_{[0,T_0]}dt$ we have
$m_1=\lambda^{-1}$, $m_T=T_0$. Thus
$$
 \begin{aligned}
 \|\mathcal T g\|_{L^2_tL^\infty_x}
      &\gtrsim_M \lambda L_0^{1/12},\\
 \|\mathcal T g\|_{L^{p_t,2}_t L^{p_x}_x}
      &\gtrsim_{M,p_t}\lambda^{2/p_t}L_0^{1/(6p_t)}
         \quad(2<p_t<\infty,\ 1/p_t+1/p_x=1/2).
 \end{aligned}                                                     \tag{4}
$$
In the second line integrate the lower bound on each slice and
use one dyadic level in time. Both bounds contradict (L23.3) at
unrestricted forcing. Also, along the center path, (L23.2) for
the **full** scalar kernel would imply a squared sampling bound
$C\lambda^2\log(1+L_0)$ by absolute integration in the second
time and symmetry. This contradicts the first line of (4)
already on that path. The argument avoids estimating cancellation
from outside the degenerate angular sector in the full kernel.

The original interval and anchor are essential to this test.
The claim concerns restrictions of its corrected family to the
indicated observations. A new anchor on a shorter interval,
a different phase, or propagation of the actual graph slope
has different hypotheses. In particular this does not obstruct
the D3 grid or decide the endpoint problem.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Angular construction](L23-01-cone.md) | (S1)–(S11) | E2A8E866EAA1 |
| [Observation](L23-02-observation.md) | (1)–(7) | E8B7CED835BF |
| [Rays](../tex/rays.tex) | Sections 2–3 | 652A7846F055 |
