# D14b · The local limit and continuation

22 December 2026 · [Energy](D14-energy.md) · [Absolute sums](D13-count.md)

## 1. A local interval for arbitrary smooth data in the ball

For this step assume only $\|q^{\rm in}\|_\infty\le d_*/2$
in addition to smooth Sobolev regularity and compatibility.
Set $M=1+\|q^{\rm in}\|_{H^3}$. Start D14a §3 with
$J=J_R$ and $v_R(0)=J_R q^{\rm in}$. Fourier Cauchy–Schwarz
in dimension two gives
$$
 \|\partial_x v\|_\infty\lesssim\|v\|_{H^3},\qquad
 \|(I-J_R)q^{\rm in}\|_\infty\lesssim R^{-2}M .
$$
Take $R$ large enough that $\|v_R(0)\|_\infty\le5d_*/8$.
Positivity of the smoothing kernel is unnecessary.

On $\|v\|_{H^3}\le A$ in the coefficient ball the smoothed
vector field is bounded by $C R^3 A$ and Lipschitz with
constant $C R^3(1+A)$ in $H^3$. Indeed the outer $J_R$
maps $L^2$ to $H^3$ at cost $C R^3$. For the product
difference use the $L^\infty$ difference of the coefficients
and $\|\partial_x J_Rv\|_2\lesssim A$ on one term, and a
single derivative of the difference in $L^2$ on the other.
On a closed ball of continuous $H^3$ paths about the initial
value, with radius small enough to stay in the coefficient
ball, time integration times these two bounds gives a self-map
and contraction for sufficiently short time. This also gives
restart for fixed $R$ under uniform norm and interior bounds.
The support stays in $|\xi|\le2R$ by the integral equation.

Bootstrap $\|v_R\|_{H^3}\le C_0 M$ and
$\|v_R\|_\infty\le7d_*/8$. D14a (5) and the equation give
$$
 \|v_R(t)\|_{H^3}\le CM e^{C C_0 M |t|},\qquad
 \|v_R(t)-v_R(0)\|_\infty\le C C_0 M |t|.
$$
Choose $C_0>4C$, then $c_*$ small to improve these two
bootstrap bounds to $C_0 M/2$ and $3d_*/4$ on
$I_*=[-c_*/M,c_*/M]$. Continuity and restart cover $I_*$.
Since $\int_{I_*}\|\partial_xv_R\|_\infty\,dt\lesssim1$,
D14a (5) now implies for all integers $m\ge0$,
$$
 \sup_{I_*}\|v_R\|_{H^m}\lesssim_m\|q^{\rm in}\|_{H^m}.
 \tag{1}
$$

## 2. The constraint and the residual

The spatial curl stays zero. The other rows of $dv_R$
as a spacetime one-form need not vanish, since
$$
 \partial_t(v_R)_i=\partial_i J_R^2(v_R)_{\rm t}.
 \tag{2}
$$
In particular D13 cannot be invoked here. For the exact
system the residual of $v=v_R$ is
$$
\begin{aligned}
 f_R&=\partial_t v-\mathsf A^i(v)\partial_i v\\
    &=(J_R-I)(\mathsf A^i(v)\partial_i J_Rv)
                      +\mathsf A^i(v)\partial_i(J_R-I)v,\\
 \|f_R\|_{C_{I_*}L^2}&\le C(M)R^{-2}.
\end{aligned} \tag{3}
$$
Indeed the cutoff error from $H^2$ to $L^2$ costs $O(R^{-2})$.
Two derivatives on the coefficient in the first product
use $L^2$ against $\partial_i J_Rv$ in $L^\infty$. With one
derivative on the coefficient use $L^\infty$ against $L^2$.
The other terms use (1) directly.

For $v,v'$ two such solutions, regularized or exact, with
residuals $f,f'$, let $z=v-v'$, $U(v)=\|\partial_xv\|_\infty$
in this proof, and $D_v(z)=\langle z,\mathsf S(v)z\rangle^{1/2}$.
Subtraction and the order zero calculation in D14a (6)
with principal part $\mathsf A^i(v)\partial_i z$ give almost
everywhere in time
$$
 |\partial_t D_v(z)|\lesssim (U(v)+U(v'))\|z\|_2+\|f-f'\|_2.
 \tag{4}
$$
Here $\|\partial_t v\|_\infty\lesssim U(v)$ holds in both
systems and the coefficient difference times $\partial_i v'$
costs $C U(v')\|z\|_2$. Regularize the square root at zero.
Equations (3)–(4) imply the Cauchy property in $C_{I_*}L^2$.

## 3. Comparison below both cutoffs

One can recover the factor lost to the derivative in (3).
For $r=\min(R,R')$ put $P=\chi(2D_x/r)$ and now let
$$
 z=P(v_R-v_{R'}),\qquad W=J_Rv_R-J_{R'}v_{R'} .
$$
As $PJ_R=PJ_{R'}=P$, we have $PW=z$, $z(0)=0$ and
$$
\begin{aligned}
 \partial_t z={}&\mathsf A^i(v_R)\partial_i z+
    [P,\mathsf A^i(v_R)]\partial_i W\\
   &+P\big((\mathsf A^i(v_R)-\mathsf A^i(v_{R'}))
                                   \partial_i J_{R'}v_{R'}\big).
\end{aligned} \tag{5}
$$
Integrating by parts in the kernel gives
$\|[P,A]\partial_i W\|_2\lesssim\|\partial_x A\|_\infty\|W\|_2$
since $\|K_r\|_1+\||x|\partial_x K_r\|_1\lesssim1$ for the
kernel of $P$. The last term costs
$C U(v_{R'})\|v_R-v_{R'}\|_2$. Either $W$ or $v_R-v_{R'}$
has $L^2$ norm at most
$\|z\|_2+C_m r^{-m}\|q^{\rm in}\|_{H^m}$ by (1) applied
above $r/2$. Thus the order zero energy for (5) and the
integral bound on both $U$'s give the same tail bound for
$z$. Interpolating with (1) gives
$$
 \|v_R-v_{R'}\|_{C_{I_*}H^a}
 \lesssim_m r^{a-m}\|q^{\rm in}\|_{H^m},
 \qquad 0\le a\le m . \tag{6}
$$
Use $m>a$ for convergence. D14d tests both powers.

## 4. Reconstruction and restart

The limit $q$ lies in $C_{I_*}H^m$ at every order. Pass
to the time integral of the equation by (3) and strong
convergence one or more orders higher. The limit has data
$q^{\rm in}$ and satisfies $\partial_t q=\mathsf A^i(q)\partial_i q$.
All spatial derivatives of the right side are continuous
into $L^2$ by the product rule, using two extra orders for
$L^\infty$. Repeated time differentiation gives smoothness.
Define
$$
 F(t,x)=F_0(x)+\int_0^t q_{\rm t}(s,x)\,ds .
$$
The exact lower rows give $\partial_i F=q_i$, and the first
row yields minimality. Uniform convergence preserves the
interior bound and the timelike margin. For exact solutions
(4) proves uniqueness from any common slice in the smooth
Sobolev class in the ball. The prescribed height fixes the
constant.

Consider a compact existing interval $J$ from zero of length
at most one, in either direction. By D13a (1) and spatial
Sobolev embedding,
$$
 \sup_J\|q\|_\infty\lesssim\sup_J\|q\|_{H^{4/3}}
 \lesssim E_{1/3,0}.
$$
Take $c$ small enough that this is at most $d_*/2$, including
at time zero for the first construction. D13c (4) gives
$\int_J\|\partial q\|_\infty\,dt\lesssim |J|^{7/8} E_{7/8,0}$.
Thus D14a (5) gives
$$
 \sup_J\|q\|_{H^3}\le C\|q^{\rm in}\|_{H^3}
       \exp(C E_{7/8,0})=:M_* . \tag{7}
$$
For these fixed smooth data $M_*$ is finite independently of
$J$. If either maximal time in the ball had distance at most
one from zero, take an interior time within
$c_*/(2(1+M_*))$ of it. Restart §1 there with the exact
compatible data, pass to the limit and use uniqueness on
the overlap. This extends across the proposed endpoint,
including equality at distance one. Only the individual
restart radius uses the higher norms.

On each closed half D13a (1) now gives D14a (2). Inverting
the spatial derivatives on each annulus gives a multiplier
of kernel norm $O(\mu_j^{-1})$ from $P_j q_{\rm sp}$ to
$P_j F$, by a smooth auxiliary cutoff. On the ball integrate
$q_{\rm t}$ from zero in $L^2$, then apply Bernstein with
time factor $h^{1/4}\le h^{1/12}$. This proves D14a (3).
No uniform comparison of distinct smooth data on $[-1,1]$
follows from the constants of (4).
