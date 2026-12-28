# M0-09 · The Jacobi source on a single smooth graph

24 December 2026 · [M0.A and C](M0.md) · [Interval count](L7-04-result.md)
· [Independent proof](M0-07-forcing.md) · [Fresh review](M0-08-audit.md)

## Claim and scope

The pairing (M0.3) holds under the mass bootstrap at $8/3$.
We can estimate the forcing in $L^1_tL^2_x$ including the absolute
value of each product. The key input is the range of finite
time exponents for the **third** factor. This leaves (M0.1)
open at $8/3$.

Use the original slices in $y=C_pX$ renamed $(t,x)$,
$|p|\le A_1$, $Q_p\ge q_1>0$, $Q(p+C_p^Tq)\ge Q_p/2$.
Let $q=dF\in C(J,H^\infty)$ on a given smooth exact graph,
$0<|J|\le1$, $J$ closed, $2/3\le\gamma\le3/4$,
$\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$ sufficiently small.
Take any closed $K\subseteq J$ of length $h>0$ with
$\mathcal I(K)\le1$. Use $dt,dx$ in component norms and
$H_\gamma(K),c_j(K)$ of [L7-04](L7-04-result.md). Let
$Z$ be locally $C^2$ up to the faces with the $L^6_x$
representative on each slice and
$$
 \mathcal E_K(dZ)=\sup_K\|dZ(t)\|_2+
                   \|\square_{\mathbf g}Z\|_{L^1_K L^2_x}<\infty .
$$
Then for $U_1,U_2$ any entries of $w,\Theta,\partial_{t,x}q$
or $\Theta(\cdot,e_b)$,
$$
 \|U_1 U_2 Z\|_{L^1_K L^2_x}\lesssim
        h^{2\gamma-1}H_\gamma(K)^2\mathcal E_K(dZ).              \tag{1}
$$
The constants depend on the plane bounds and fixed cutoffs.
They are uniform over the exponent range, higher norms, frequency
truncations, intervals and time directions. In particular by
L2, $H_\gamma(K)\lesssim \|q(s)\|_{H^{1+\gamma}}$ for either
face $s$ of $K$. If $\mathcal I(J)\le1$, the same right side
with a face of $J$ works for all $K$. For $2/3<\gamma\le3/4$
the small initial norm in L7 gives this last hypothesis.
At $2/3$ one may use the weighted version of L7 or keep the
mass as a separate hypothesis.

## A sum over three spatial inputs

Take $\sigma=1/2$ in [L7-04 (3)–(6)](L7-04-result.md).
At each frequency $\lambda=2^j\ge2$ we have
$N_j\lesssim 1+(\lambda h)^{1/3}$. This uses only the mass
on $K$ and one global input size per factor. Specifically,
for reciprocal time exponent $a\in(0,1/2)$ use
$$
 Y(a)=L^{1/a}_K L^{1/(1/2-a)}_x,\qquad
 L_j(a)=h^{a/3}\min(1,(\mu_j h)^{2a/3})\mu_j^{7a/3}.
$$
This notation $L_j(a)$ denotes a number. The estimates are
$$
 \begin{aligned}
 \|P_j U_i\|_{Y(a)}&\lesssim L_j(a)\mu_j^{-\gamma}c_j(K),
      &&i=1,2,\\
 \|P_j Z\|_{Y(a)}&\lesssim L_j(a)\mu_j^{-1}\mathcal E_K(dZ),
      &&a>1/3 .
 \end{aligned}                                                   \tag{2}
$$
Indeed for the second line apply the unrestricted one-form
estimate to $G=dZ$ with divergence $\square_{\mathbf g} Z$ and
zero curl. Invert the spatial gradient after projection with
$-\mathrm i\zeta/|\zeta|^2$, $\zeta=\xi/\mu_j$, smoothly
cut off on a larger annulus. This costs $C\mu_j^{-1}$
by the scaled kernel in $L^1_x$.

Equation (2) includes $j=0$, for which $L_0(a)=h^a$.
Use fixed-scale Bernstein on $U_i$ with input $D_0(K)$, and
on $Z$ from $L^6$ to the indicated exponent above six.
Here $\|Z\|_6\lesssim\|\partial_xZ\|_2$ on each slice.
For completeness, for compact smooth $f$ bound $|f|^4$ on
each coordinate line by $4\int |f|^3|\partial_i f|\,dx^i$.
Multiply the square roots of the three bounds and integrate.
The integral of $A(x_2,x_3)B(x_1,x_3)C(x_1,x_2)$ costs the
product of the $L^2$ norms by two applications of Cauchy–Schwarz.
Thus $\|f\|_6^6\lesssim(\|f\|_6^3\|\partial_x f\|_2)^{3/2}$.
For $Z$ use a cutoff at radius $R$. Its derivative term costs
$C\|Z\|_{L^6(R\le |x|\le2R)}\to0$. This argument excludes a
free constant at infinity.

For a triple of spatial input indices $j,l,m$ in the order
$U_1,U_2,Z$ start with
$$
 (a_1,a_2,a_3)=(2/7,2/7,3/7).
$$
Add $1/28$ at a smallest index and subtract $1/28$ at a
largest index. Break ties in a fixed order, leaving the values
unchanged when all coincide. The time reciprocals sum to one
and the spatial reciprocals to $1/2$. The last spatial exponent
belongs to $\{28/3,14,28\}$, and every time exponent is
strictly greater than two. Just a finite set of L6 thresholds
is used. No frequency localization of an intermediate product
is imposed.

Write $\epsilon=\gamma-2/3\in[0,1/12]$. For either of the
first two factors,
$$
 \mu_j^{-\epsilon}\min(1,(\mu_j h)^{2a_i/3})\le h^\epsilon
$$
since $2a_i/3\ge1/6$. For the last factor drop the minimum.
At the original reciprocals the three remaining frequency
powers in (2) vanish since $7(2/7)/3=2/3$ and $7(3/7)/3=1$.
The shift gives exactly the following bound by Hölder in
space, then time, with $d=\max(j,l,m)-\min(j,l,m)$,
$$
 \|(P_j U_1)(P_l U_2)(P_m Z)\|_{L^1_K L^2_x}
 \lesssim h^{1/3+2\epsilon}\,2^{-d/12}
       c_j(K)c_l(K)\mathcal E_K(dZ).                             \tag{3}
$$
The sum in $m\ge0$ of the kernel is at most
$C(1+|j-l|)2^{-|j-l|/12}$ by separating the intermediate indices
from the two tails. Sum by Young on the two $\ell^2$ sequences
and use [L0-04 (8)](L0-04-result.md). Thus (1) holds by absolute
summation **after** the three block estimates. The series represents
the product since smooth partial sums converge locally in measure
by spatial approximation, also for the $L^6$ representative of $Z$.
All conclusions persist under any uniformly bounded contraction
after taking the products and any one smooth spatial output
projection bounded on $L^2$, including the ball. Intermediate
high frequencies returning to the ball are included in (3).
The estimate uses both comparison signs from L6 through the
ordinary time norms. There is no assumption that independent
waves at each cut have matching traces.

## Forcing, current and pairing

Put
$$
 \mathcal V=H_q^{\alpha\mu}H_q^{\beta\nu}
              \Theta_{\alpha\beta}\Theta_{\mu\nu},
 \qquad (\square_{\mathbf g}+\mathcal V)Z=F_Z .
$$
This is the equation in [M0.A](M0.md) with its plus sign.
For clarity, for a smooth vertical variation $v$ the linearized
divergence density in the chart is a constant multiple of
$\varrho_q a_q^2 H_q^{\alpha\beta}\partial_\beta v$.
Indeed the physical derivative of $P\mapsto Q(P)^{-1/2}m^{-1}P$
is $Q^{-1/2}(m+P\otimes P)^{-1}$. Conjugate by $C_p$
and use $\varrho_q a_q^2=a_q/\sqrt{Q_p}$.
Pair the upward ambient unit normal $\nu$ with the constant
vertical vector to obtain $a_q$. With the convention
$\Theta_{\alpha\beta}=\langle\partial_{\alpha\beta}\mathrm{graph},\nu\rangle$,
the tangential derivative of $\nu$ is
$-\Theta_\alpha{}^\beta\partial_\beta\mathrm{graph}$.
Taking its covariant divergence componentwise in the ambient
space gives $-\mathcal V\nu$, since the tangent contribution
vanishes by Codazzi and zero mean curvature. Thus
$(\square_{\mathbf g}+\mathcal V)a_q=0$, and
$$
 \varrho_q^{-1}\partial_\alpha
    (\varrho_q a_q^2 H_q^{\alpha\beta}\partial_\beta v)
   =a_q(\square_{\mathbf g}+\mathcal V)(a_q v).
$$
The sign of $\mathcal V$ itself is unrestricted. The component
bound $|\mathcal V|\lesssim|\Theta|^2$ suffices for (1).

Suppose $Z$ is a smooth solution with
$F_Z\in L^1_KL^2_x$ and finite energy data at $s\in K$,
$dZ(s)\in L^2_x$, $Z(s)\in L^6_x$. Spatial decay to zero
together with a square-integrable spatial gradient suffices
for the last condition by applying the slice inequality to
$(|Z(s)|-\delta)_+$ of compact support and sending
$\delta\downarrow0$.

Here are details giving finiteness before using (1). Set
$G=dZ$, $Y=e_0$ and
$$
 S_{\alpha\beta}=G_\alpha G_\beta-\tfrac12\mathbf g_{\alpha\beta}
        H_q(G,G),\qquad
 \mathfrak j^\alpha=-S^\alpha{}_\beta Y^\beta .
$$
Use real fields, or add the currents for the real and imaginary
parts of a complex field. By [L1-01 (C1)–(C5)](L1-01-current.md),
with $T=-nH_q dt$,
$$
 \begin{aligned}
 \varrho_q\mathfrak j^0 dx&=S(T,Y)d\mu_g\simeq |G|^2 dx,\quad
 |\mathfrak j^i|\lesssim |G|^2,\\
 \partial_\alpha(\varrho_q\mathfrak j^\alpha)
 &=-\varrho_q\big(G(Y)(F_Z-\mathcal V Z)
                  +S^{\alpha\beta}\mathbf D_\alpha Y_\beta\big)
 \end{aligned}
$$
for real fields. Keep the shift in $T$. The frame derivative
is bounded by $C B^2$ and $dV_{\mathbf g}=\varrho_q dt\,dx
=n\,dt\,d\mu_g$. For this preliminary step only, the smooth
graph bounds $B,\|\mathcal V\|_\infty,\|\mathcal V\|_3$
uniformly in time with constants allowed to depend on higher
norms. In particular $\mathcal V Z(s)$, with $Z(s)$ held
fixed, belongs to $L^1_KL^2_x$.

In either direction $t=s\pm\tau$ integrate
$\varrho_q\mathfrak j^0+|Z(t)-Z(s)|^2$ on
$|x|\le R+C_*(h-\tau)$. In its $\tau$ derivative the moving
boundary term dominates the outward or inward spatial flux if
$C_*$ is sufficiently large. The derivative of the extra square
is bounded by twice the product of $|Z(t)-Z(s)|$ and $|G|$.
Writing $Z=Z(s)+(Z-Z(s))$, the interior cost is bounded by a
smooth-graph constant times the integral plus
$C(\|F_Z\|_2+\|\mathcal V Z(s)\|_2)$ times its square root.
Gronwall applied to the square root with a positive regularization,
then $R\to\infty$, shows
$\sup_K(\|G\|_2+\|Z-Z(s)\|_2)<\infty$. The slice inequality
applied to $Z-Z(s)$ now gives the $L^6$ representative throughout.
Thus $\mathcal VZ\in L^1_K L^2_x$, so (1) and the L6 current
are applicable. These preliminary constants are discarded.

Set $A=\sup_K\|dZ\|_2$, $B_F=\|F_Z\|_{L^1_K L^2_x}$,
$P=\||\Theta|^2 Z\|_{L^1_K L^2_x}$ and
$\kappa=h^{2\gamma-1}H_\gamma(K)^2$. Then
$$
 P\le C\kappa(A+B_F+P),\qquad
 A\le C(\|dZ(s)\|_2+B_F+P).
$$
The first is (1). The second is [L6-04 (10)](L6-04-result.md)
with $e^{C\mathcal I(K)}$ bounded. L2 gives
$\kappa\lesssim\varepsilon^2$, so choosing $\varepsilon$
small enough to absorb in that order gives
$$
 \begin{aligned}
 P&\lesssim \kappa(A+B_F),\\
 A+P&\lesssim\|dZ(s)\|_2+B_F,\\
 \int_{K\times\mathbb R^3}|\mathcal V Z\,e_0(Z)|\,dV_{\mathbf g}
       &\lesssim \kappa A(A+B_F).
 \end{aligned}                                                   \tag{4}
$$
The last step uses the bounded volume density and frame,
then Cauchy–Schwarz on each spatial slice. At $B_F=0$ this
proves (M0.3), even with absolute values inside, since
$H_\gamma(K)\le H_\gamma(J)$. No sign cancellation was used.

For a decaying vertical variation $v$ on the same graph,
$\|\partial_{t,x}a_q\|_3\lesssim (|p|+E)E$ by (G2)–(G3)
of L0-01 and the uniform bounds on $C_p,Q$. The derivative
of $a_q^{-1}$ has the same bound. Thus the slice inequality
and the product rule in both directions give
$\|d(a_q v)(t)\|_2\simeq\|dv(t)\|_2$ on the $L^6$ representative.
This conversion includes the time derivative. A spatially constant
addition to $v$ need not correspond to a constant addition to
$Z$. For example a constant vertical translation yields $Z=a_q$
outside the $L^6$ class on the whole space. Subtracting a fixed
vertical constant throughout is allowed in the linearized
divergence equation.

## Boundary

On any plane $q=0$ the normalized metric is $m$, the potential
vanishes and both signs of scalar propagation enter the same
energy argument. A null plane wave with rank-one null Hessian
has vanishing signed potential even if a positive norm is large.
The [review](M0-08-audit.md) tests the power $h^{2\gamma-1}$
on decaying exact graphs.

Equation (3) does not supply the estimate for the potential
alone in (M0.1). In that problem a representation on genuine
optical sheets would require the slot $b^{-2}\Theta(L,L)$
against $nb\,dt\,d\mu_\gamma\,du$, with
$L'=\mathbf g^{-1}du$, $L=bL'=T+N$. See
[M0-06](M0-06-result.md) for the missing angular trace and
[L7-02](L7-02-endpoint.md) for the two independent grid tests.
Neither a trace for the corrected phase nor a graph angular
flux refinement is used or established here. The weaker
slope weight $\sigma=1/2$ in the count suffices for (4).

This gives a linear estimate on a given graph. Localized
comparison would have to recover global observation bounds
for a suitable extension or estimate the cutoff sources and
side fluxes. The common smooth lifespan, differentiability
of a nonlinear data path, rough restart and comparison of
distinct graphs require further arguments.

## Inputs

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Question](M0.md) | A and C | BABAB7C2EDEA |
| [Conventions](../notes/notation.md) | Metric, normals, volume | F19C3033D2F3 |
| [Frame](L0-01-geometry.md) | (G1)–(G3), (G10) | C4F7A45D3F07 |
| [Input sum](L0-04-result.md) | (8) | D3AA92EC7352 |
| [Current](L1-01-current.md) | (C1)–(C5) | 5E965E162F25 |
| [Propagation](L2-04-result.md) | (1) | D13B131FD99B |
| [Observation](L6-04-result.md) | (1)–(2), (10), (18) | 314073B00788 |
| [Count](L7-04-result.md) | (3)–(6), (8) | 8BC8E2A85622 |
| [Flux](M0-06-result.md) | What is still needed on a graph | 5B80C7E86235 |
| [Product tests](L7-02-endpoint.md) | (8)–(9) | 4A7842805A0A |
