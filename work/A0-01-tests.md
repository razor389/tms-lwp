# A0-01 · A cutoff test on exact graphs

21 December 2026 · [Question](A0.md) · [Positive estimates](A0-01.md) · [Phase conventions](A0-01-phase.md)

If the profile in (A0) may be the characteristic function of the
data annulus, the full matrix fails to approach the stated multiplier.
There is also no uniformly bounded projected right inverse with
that input cutoff. We test the two edges separately. All examples
are on the smooth Sobolev branch on short slabs, independent of
any endpoint existence theorem.

## Exact realization of a concentrated tail

Take $p=(0,1,0,0)$, $A_1=2$, $q_1=1$ in (D1), so
$\ell=(0,L,0,0)$, $L=1/\sqrt2$. Use
$$
 \sigma=1/2,\qquad M=2^{2j},\qquad\lambda=M^{3/2},\qquad
 \varepsilon=M^{-1/8},\qquad \tau=\varepsilon M^{-1/4}=M^{-3/8}.
$$
Prescribe in normalized coordinates
$$
 F(0,x)=\tau M^{-1}H(Mx),\qquad F_t(0,x)=0,
$$
where $H$ is real Schwartz with Fourier support in $4<|\xi|<8$,
$H(0)=0$, $\partial_x H(0)=e_1$. For example multiply
$\sin(6x^1)/6$ by a real even Schwartz function equal to one at
zero with Fourier support in the unit ball. Then
$\|q(0)\|_{H^{7/4}}\simeq \tau M^{1/4}=\varepsilon$,
$B_\sigma(0)\simeq\tau M^\sigma$ and
$\|\widehat q(0)\|_1\lesssim\tau$.

Here is a direct construction to justify the smooth test. Use the
solved system of [(D1)](A0-01-phase.md) on each time half, reversing
time by changing the sign of the matrices on the negative half.
The constant linear part has real symmetric matrices $H^i(0)$,
since $(q_{0,t},q_{{\rm sp},t})=(\operatorname{div}_x q_{\rm sp},
\partial_x q_0)$ there. Its Fourier group is unitary. On
$0\le t\le1/(2M)$ in elapsed time put $R_t=M^{-1}-t$ and use the norm
$$
 \sup_t\|e^{R_t|\xi|}\widehat q(t)\|_{L^1_\xi\cap L^2_\xi}
 +\int\||\xi|e^{R_t|\xi|}\widehat q(t)\|_{L^1_\xi}\,dt .
$$
The free and Duhamel bounds cost at most twice the corresponding
weighted data norm and integrated weighted forcing norm, respectively,
by $\int_s^{1/(2M)}|\xi|e^{-(t-s)|\xi|}dt\le1$.
The nonlinear forcing $(H^i(q)-H^i(0))\partial_i q$ is quadratic
in this estimate. Expand the analytic matrices, put one
undifferentiated factor in the weighted $L^1_\xi\cap L^2_\xi$,
the differentiated factor in integrated weighted $L^1_\xi$ and
all others in uniform weighted $L^1_\xi$. The exponential weight
is submultiplicative under convolution. Young's inequality sums
the resulting series on a small ball and gives the Lipschitz
bound with one power of the radius by differencing each factor.
The initial weighted norm is $O(\tau)$ by support and scaling,
so contraction gives a real solution of norm $O(\tau)$.
The positive lower bound on $R_t$ and Duhamel give spatial
$H^\infty$ continuity, and the equation recovers all time
derivatives. Integrating $q_0$ from the given height recovers
$F$ since $\partial_t q_i=\partial_i q_0$. This gives a minimal
graph with $Q(d\phi)=Q_p(1+O(\tau))$.

By continuity shrink to a symmetric closed interval of positive
length with $e\simeq\varepsilon$, $B_\sigma(t)^2$ between
$3/4$ and $5/4$ of its initial value, and both budgets (D1) for
$\delta=\varepsilon$. Thus $t_*=0$ is a common good anchor.
There $a=da=0$, $h=F$, $U_\epsilon=x\cdot\xi$ and
$C_\epsilon=L\xi_1$ for **both** signs. In particular
$\lambda\|h\|_\infty\simeq K_0=\lambda\tau/M=M^{1/8}\to\infty$.
With $\mathcal F$ unitary and $\chi_\lambda=\chi(\cdot/\lambda)$,
$$
 T_\epsilon(0)=P_\kappa\mathcal F^{-1}\chi_\lambda,\qquad
 P_\kappa w=w\circ\kappa,\qquad \kappa(x)=x+Lh(x)e_1.
$$
The map is a global diffeomorphism with derivative $I_3+O(\tau)$.
Both $P_\kappa^*P_\kappa-I$ and $P_\kappa P_\kappa^*-I$ have
$L^2$ norm $O(\tau)$ by change of variables.

## Nearly parallel packets at the two edges

Let $W$ be Schwartz of $L^2$ norm one with Fourier support in
the unit ball. At $d=A_0$ or $d=a_0$ put
$$
 \begin{aligned}
 r&=M^{-1}K_0^{-3/4},\qquad
 w(x)=r^{-3/2}W(x/r)\exp(i d\lambda(1-L\tau/2)x^1),\\
 A&=D\kappa(0)=I_3+L\tau e_1\otimes e_1,\qquad w_A(x)=w(Ax).
 \end{aligned}
$$
The packet fits inside the concentration since $Mr\to0$.
Here $\lambda\tau r=K_0^{1/4}\to\infty$, so its frequency spread
$r^{-1}$ is much smaller than the displacement. Indeed the two
centers lie at $d\lambda(1-L\tau/2)$ and
$d\lambda(1+L\tau/2-L^2\tau^2/2)$ on the same axis. Their
separation is comparable to $\lambda\tau\gg M$ with angular
width $O((\lambda r)^{-1})=o(\tau)$.

Taylor expansion gives $|\kappa(x)-Ax|\lesssim\tau M|x|^2$ globally.
All intermediate maps on the straight segment from $A$ to $\kappa$
fix zero and have derivative $I_3+O(\tau)$. Change variables
along them and use the Schwartz moments to obtain
$$
 \|P_\kappa w-w_A\|_2\lesssim
 \tau M\||x|^2\partial_x w\|_2
 \lesssim\lambda\tau M r^2=K_0^{-1/2}.
$$
Thus $\|w_A\|_2=1+O(\tau)$ and
$\|P_\kappa^*w_A-w\|_2\lesssim\tau+K_0^{-1/2}$.

Let $\Pi$ project sharply to the spatial data band and take
$\chi=\mathbf1_{\{a_0\le|\zeta|\le A_0\}}$.
For large $j$ the following support assertions are exact.

* At $d=A_0$, $\Pi w=w$ and $\Pi w_A=0$. The first diagonal entry
  of $\mathcal B_0\mathcal A_0^*$ is $2P_\kappa\Pi P_\kappa^*$.
  On $w_A$ it gives $2w_A+o_{L^2}(1)$ while the proposed $2\Pi$
  vanishes. The matrix error has lower limit at least two.
* At $d=a_0$, $\Pi w=0$ and $\Pi w_A=w_A$. The band vector
  $(w_A,0)$ has image under $\mathcal A_0^*$ of norm
  $\sqrt2\|\Pi P_\kappa^*w_A\|_2=o(1)$. A uniformly bounded right
  inverse for the projected map would give a uniform lower bound
  for this adjoint on unit band vectors by duality.

For the smooth plateau profile, both packets see $\chi=1+O(\tau)$
at either edge. The outside input frequencies remain available.

## Rate versus convergence

A continuous plateau alone need not give the square-root rate.
Use a fixed continuous annular profile equal to
$1-(|\zeta|-A_0)^{1/8}$ just above $A_0$, continuing it to zero
away from that edge. In the outer test the actual first entry is
$2w_A+O_{L^2}(\tau+K_0^{-1/2})$ since $\chi=1$ on the support of
$\widehat w$ in rescaled frequency. The flat multiplier differs
from two by at least $c\tau^{1/8}$ throughout the rescaled support
of $\widehat w_A$. Here $\tau^{1/8}=M^{-3/64}$ dominates both the
approximation error and $(e+\delta)^{1/2}\simeq M^{-1/16}$.

For any fixed continuous annular $\chi$, qualitative convergence
does follow. Approximate $\chi^2$ uniformly by smooth profiles
supported on a common larger annulus. In the exact matrix product
put the profile between the operators with a smooth cutoff equal
to one on that annulus. Their norms are uniformly bounded by
[(1)](A0-01.md), so the cost of this replacement and the flat
one is at most a fixed multiple of the uniform error. For each
approximant apply the signed column proof with (P4). Send
$e+\delta$ to zero first, then the uniform error to zero.

Finally the smooth result is a statement about the **composition**.
To test a single operator use the same construction with a cosine
envelope giving $H(0)=1$. At the anchor take a normalized packet
$\lambda^{3/2}W_1(\lambda x)$ with $\widehat W_1$ smooth supported
strictly inside the unit-scale plateau. In scaled space
$\lambda\kappa(y/\lambda)=y+L K_0 H(My/\lambda)e_1$ escapes to
infinity uniformly on each bounded set. The pullback converges
locally to zero in these variables, and its norm tends to one.
By truncating $W_1$ in space the inner product tends to zero.
Thus the distance to the flat output tends to $\sqrt2$ even
with the smooth profile. This also tests why the paired phase
estimate cannot use smallness of $\lambda h$.

## A time derivative in the hypotheses

There is a separate failure if one keeps only [(P1)](A0-01-operator.md)
for $h$ in the trace argument. At fixed $M,\lambda$ take
$U_\epsilon=x\cdot\xi-\epsilon t|\xi|$, $C_\epsilon=L\xi_1$ and
$$
 h=e M^{-5/4}H(Mx)\sin(M^{5/4}t/e).
$$
These symbols meet the spatial tail and coarse phase bounds as
$e\downarrow0$. At $t=0$ the time row of the signed column gains
$-L H(Mx)\xi_1/\lambda$. Hence the $(2,1)$ entry of the product is
$-2L H(Mx)(D_{x^1}/\lambda)\chi(D_x/\lambda)^2$, a nonzero
operator independent of $e$. This tests only the enlarged symbol
class. The example violates the $\partial_t h$ bound of (D2),
which is available on the actual graphs.
