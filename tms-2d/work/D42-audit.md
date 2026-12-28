# D42 · The commutator with a thin average

24 December 2026 · [Question](D42.md) · [Section 26](../review/D42.pdf#page=148) · [TeX](../tex/thincomm.tex) · [Next question](D43.md)

## Result and scope

[Proposition 26.1](../review/D42.pdf#page=148) proves
[(25.29)](../review/D42.pdf#page=147). The power of the
thickness depends on where the absolute value is taken.

| Quantity | Optimal factor in a uniform bound | Witness |
|---|---|---|
| Pointwise kernel and integral of its absolute value | $\eta^{-1}$ on the segment minimum, keeping both endpoints as in (25.29) | [Proposition 26.3](../review/D42.pdf#page=156) |
| $L^1_tL^2_x$ commutator on a Codazzi component at one radius relative to $\mathcal I(J)\mathfrak d(r)$ | $\eta^{-1/2}$ | [Proposition 26.4](../review/D42.pdf#page=158) |
| Square sum with weight $\mu_j^\sigma$ relative to $\mathcal I(J)H_\sigma$ | $\max(1,\eta^{\sigma-1/2})$ | [Signed moment](../review/D42.pdf#page=161) |

Use a smooth exact graph in the normalized harmonic chart
of [§21](../review/D42.pdf#page=84). The plane satisfies
$|p|\le A_1$, $Q_p\ge q_1>0$, and
$E=\sup_J\|q\|_{H^{4/3}}\le e_*$, $0<|J|\le1$,
$\mathcal I(J)=\int_J B^2\le1$. Assume $0<\eta<1/16$
and $E(|\ell_0|+E)\le c\eta$. Work at
$j\in\mathcal A=\{j\ge1:8\eta r_j\le|J|\}$,
$r=r_j=2^{-j}$, $d=\eta r$. Both signs use their
respective closed halves up to and including the midpoint.
Differentiation at a face is one-sided. The constants
are uniform in the interval, scales, signs, higher norms
and $1/3\le\sigma\le7/8$, with fixed plane bounds, profiles
and spatial cutoffs.

## Kernel and the failed direct estimate

For $P=(t,x)$, $R=(s,y)=P+(\tau,z)$ put
$\mathcal W=B(t)^2+B(s)^2$, $f=\psi-\alpha(P)\psi_0$,
$K=k(\iota\vartheta^0/\eta) f(\vartheta_{\rm sp})$.
The average $\mathcal T$ has kernel $K/(d r^2)$ relative to
$dV_{\mathbf g}(R)=\varrho(R)\,ds\,dy=n\,ds\,d\mu_g$.
By (24.10) the integration in $R$ stays strictly between
the two faces. The adjoint in this volume is
$-e_c-\operatorname{div}_{\mathbf g}e_c$.
With $\Xi_c=(e_c^P+e_c^R)\vartheta$,
[(26.3)](../review/D42.pdf#page=149) gives
$$
 d r^2\mathcal C_c^\iota
 =(\iota/\eta)k'f\,\Xi_c^0+k\,\partial f\cdot(\Xi_c)_{\rm sp}
   +K(\operatorname{div}_{\mathbf g}e_c)(R)-(e_c\alpha)k\psi_0 .
$$
Only the first term needs the segment minimum. By (24.7),
$|\tau|/r\le3\eta$ pays for the two endpoint terms.
The others cost $C\mathcal W$ by (24.2), (11.2) and (25.28).
In particular
$$
 \int |\mathcal C_c^\iota|\,dV_{\mathbf g}
 \lesssim\eta^{-1}B(t)^2+
 d^{-1}\int_{d/2}^{3d} B(t+\iota v)^2\,dv .
$$
The last integral retains the translated endpoint.

Since $\mathcal T1=0$, the commutator has zero integral.
We can substitute $\delta_h w(P)=w(P+h)-w(P)$ in every
term. Put $D_l=\mathfrak d(r_l)$ as in
[(23.1)](../review/D42.pdf#page=104) and
$N_{c,j}^\iota=\|[e_c,\mathcal T]w\|_{L^1(J^\iota,L^2_x)}$,
$w=\Theta(e_a,e_b)$. At fixed $h$ use (23.2) and
$\int_{J^\iota\cap(J-\tau)}\mathcal W\,dt\le2\mathcal I(J)$.
The direct bound is $C\eta^{-1}\mathcal I(J)D_j$.
Inferring its necessity from a large absolute kernel fails
because the first term differentiates the time profile.

## Signed estimate

[The spatial test](../review/D42.pdf#page=150) controls one
time derivative at fixed $s$ against spatial kernels supported
in $|y-x|\le r$ of size $M/r^2$ and derivative at most
$M(\mu_l+\beta(y))/r^2$, $\|\beta\|_2\le1$, $l\ge j$.
The cost in $L^2_x$ is $CM\mu_l D_l$.
Use the solved expression $w=A^i\partial_i q$ with the full
coefficient $A^i=A^i(q,e)$. The frame recurrence (11.7)
in $L^2$ and Gram formula (22.5) give
$\|\partial A^i\|_2+\|\partial\varrho\|_2\lesssim E$.
For $Q^+=q-s_l$ the derivative of $A^i\partial_iQ^+$
is a spatial divergence of $A^i\partial_s Q^+$ plus
$(\partial_s A^i)\partial_iQ^+-(\partial_i A^i)\partial_s Q^+$.
These products and $\beta\partial_s Q^+$ use the spatial
box from $L^1$ to $L^2$ at cost $C/r$. The low inputs,
including the ball, use Bernstein. No truncation of the
equation or frequency support of the frame is assumed.

In [(26.7)](../review/D42.pdf#page=151) keep every term
at $P$ and decompose only the full column at $R$.
Write $\Xi_c^0=\sum_{l\ge j}\xi_l$,
$\mathcal B_l(s)=\mu_l^{-1/2}\Lambda_l(s)$ and
$I_l=\|\mathcal B_l\|_{L^2(J)}$. Then
$\sum_l I_l^2\lesssim\mathcal I(J)$ by (11.3).
For $l>j$ the projection of the normal supplies
$s_l(R)-s_j(P)$, of size $O(r\Lambda_j(s))$ by (13.2)
and the tail. The Gram increment has two copies of $q_l$.
After extracting one copy the remaining row costs
$C r\Lambda_j(s)$ and its derivative at fixed $P$ costs
$C\Lambda_l(s)$. Thus with $a_{jl}=(r\mu_l)^{-1/2}$,
$$
\begin{aligned}
 \mathcal V_l&=|\xi_l|+\mu_l^{-1}|\partial_R\xi_l|
       \lesssim a_{jl}\mathcal B_j(s)\mathcal B_l(s),\\
 \|\mathcal V_l(P,P+h)\delta_h w(P)\|_{L^2_x}
   &\lesssim a_{jl}\mathcal B_j(s)
       (\mathcal B_l(s)+\mathcal B_l(t))D_l .
\end{aligned}
$$
For the second bound split $w$ at $l$ at both endpoints.
The high part costs $C D_l$ in $L^2$. For the low part
put $\mathcal V_l$ in $L^2_x$ at fixed $h$ as in
[(26.10)](../review/D42.pdf#page=152).
At $l=j$ use $\mathcal V_j\lesssim\mathcal W$,
including the derivative of the moving projection (13.15).

For $d\mu_l>1$ keep the factor $\eta^{-1}$. Below that
threshold use [(26.12)](../review/D42.pdf#page=153),
$(\iota/\eta)k'f=r\partial_s K+O(1)$ on the box by
the small time row (24.11). The slope condition involves
only the time entry of the tilt. Integrate by parts at
fixed $P,y$. A derivative on $\xi_l$ costs $r\mu_l$.
A derivative on $w$ costs the same by the spatial test
with $L=r^{-2}K\xi_l\varrho$, using (25.9) and
$\partial_y\varrho\in L^2$. The derivative on the density
uses Cauchy in $y$, then (23.2) at fixed $z$. The
$r^{-1}$ in (26.13) cancels the factor $r$.
At fixed $\tau$ use Cauchy in $t$ for the two weights
before integrating $\tau$. This gives
[(26.14)](../review/D42.pdf#page=154),
$$
 N_{c,j}^\iota\lesssim\mathcal I(J)D_j+
 I_j\sum_{l>j}I_l p_{l-j}D_l,\qquad
 p_n=\min(2^{n/2},\eta^{-1}2^{-n/2}).
$$
Sum $p_n$ directly for one radius. For the weighted result
use $\sup_n 2^{-\sigma n}p_n\le\max(1,\eta^{\sigma-1/2})$,
Cauchy in $l$ against $\mu_l^\sigma D_l$, then the square
sum in $j$. Replacing $I_j I_l$ prematurely by
$\mathcal I(J)$ would give the logarithm at $\sigma=1/2$
of the earlier [D12e majorant](D12-source.md).

## Sharpness on exact graphs

The common calculation in [(26.16)](../review/D42.pdf#page=155)
is the time row of the frame projected to the original
plane. To quadratic order in a slope of size $a$ it is
$\delta_c^0+Q_p^{-1}T_c(q)$, where
$$
 T_c(q)=\sum_l\left((s_{l-1})_0+\tfrac12(q_l)_0\right)(q_l)_c .
$$
The transition contributes the current partial slope and the
Gram factor removes half the diagonal. Orthogonality by
itself determines only the symmetric part after lowering.
In both tests the linear blocks through $j$ vanish. The
moving projection error is cubic. Use the smooth construction
of [§21.4](../review/D42.pdf#page=88) on every allowed plane.

**Absolute kernel.** Take $J=[-4d,4d]$, $P=(0,0)$ and
$a=c_*\eta r^{1/3}$. Use $F(0,x)=a r H(x/r)$ and
$q_{\rm t}(0,x)=a g(x/r)$ with $\widehat g$ smooth,
even, nonnegative, supported in $2<|\xi|<3$, $\xi_1\xi_2>0$,
$g(0)=1$. Define $\partial_i H_i=g$ by Fourier division
away from the axes. For $H=H_i$ the ordered sum in direction
$i$ telescopes to $g^2/2$ at unit amplitude. As a function
of $b$ in $H=H_1+b H_2$ each spatial difference at a fixed
$Z_*\ne0$ with $\psi(Z_*)\ne0$ is affine and nontrivial.
Avoid both roots. The time difference is always nonzero.
On an open patch where $k'\psi$ stays away from zero,
[(26.20)](../review/D42.pdf#page=157) gives the required
size for all columns simultaneously. For each sign the
volume is comparable to $d r^2$ by (24.12). The two signs
use disjoint physical patches. Here $B(s)^2\simeq a^2/r$
on the whole interval.

**Signed integral.** In [(26.22)](../review/D42.pdf#page=158)
use zero height and velocity
$a(g(x/r)+M^{-1/2}G(x/r)\cos(\lambda x^i))$,
$\lambda=M/r$, $G$ of low compact Fourier support,
$0<\eta M\le(\log 2)/16$. Take $M$ large dyadic, then
$a$ small after $r,M,\eta$. The series error
$O(a^2)$ in $C^1_s H^4_y$ is summable in every norm
of (26.24) with constants allowed to depend on the fixed
parameters before $a$ is decreased. The resulting bounds
are $\mathcal I(J)\lesssim\eta a^2$, $D_j\lesssim a\sqrt M$
and $H_\sigma\lesssim a\sqrt M\,\lambda^\sigma$.

The ordered mixed term is the low velocity times the high
$c$ component. Pair $c=0$ with $w_{ii}$ and $c=i$ with
$w_{0i}$. At $X=x/r$, $\beta=\lambda s$, the two spatial
moments are respectively $-1/2$ and $+1/2$ times
$\mathcal P(X)\sin\beta\cos\beta$ with error
$O_{C^1_\beta}(M^{-1/2})$. Fourier positivity gives
$\mathcal P(0)=\int\psi gG^2>0$. In
[(26.27)](../review/D42.pdf#page=161) integrate $k'$ by
parts before estimating the error. This reverses both
signs for either orientation, even as $\eta M$ tends to
zero. The two outputs therefore add in the difference
forming the commutator part of the $0i$ curl. Each costs
at least $c'\eta M a^3$ in $L^1_tL^2_x$. Taking
$M\simeq\eta^{-1}$ or keeping one large $M$ fixed as in
[§26.14](../review/D42.pdf#page=162) proves the powers
in the table. No uniform expansion at fixed amplitude as
the carrier tends to infinity enters this argument.

## Review and boundaries

Three independent AI derivations addressed the geometry,
the signed upper bound and the concentration tests. Three
fresh AI referee passes supported the upper estimates,
the ordered quadratic term and absolute test, and the
signed lower bounds under the stated smooth inputs.
The final text specifies the translated endpoint integral,
the distinct sign patches and a numerical range for $c_0$.
It also records the two-axis variant with mixed harmonics
at $M(Z^1\pm Z^2)$. No new external estimate was imported.

The [finite tests](../tools/check.py) check ordered
projections, both frequency weights, spatial moments and
the temporal sign. The [162-page PDF](../review/D42.pdf)
was printed from the [offline reader](../review/D42.html).
The section and subsection starts through §25 agree with
D41. Native LaTeX compilation remains untested. The AI
reviews and consistency checks leave human verification open.

[D43](D43.md) starts at [(26.28)](../review/D42.pdf#page=162).
The full divergence and curl include the averaged source
and coframe correction. Sharpness for the scalar commutator
alone gives no conclusion about energy propagation or
the nonlinear regularity threshold.
