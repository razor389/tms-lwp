# D03b · Propagation at half a derivative

22 December 2026 · [Question](D03.md) · [Scalar estimate](D03-scalar.md) · [Conventions](../notes/notation.md)

## 1. The scalar problem

Consider the smooth normalized graph of D03a on a closed interval $|J|\le1$.
Use the D02 bounds on $J$, in particular
$$
 \sup_J\|q\|_{H^{4/3}}+\|B\|_{L^4_J}+
 \|(\partial q,\Theta)\|_{X_{1/3}}+\|(\partial q,\Theta)\|_{Y_{-1/2}}
 \le \epsilon
$$
for small $\epsilon$. By D02 (1) one can take $\epsilon=C\|q(t_*)\|_{H^{4/3}}$
from either face $t_*$, or from an interior time by using both directions.
The spatial block norms $X_\sigma,Y_\sigma$ are the weighted square sums in
D02 §1 with respective block norms $L^\infty_J L^2$ and $L^4_J L^\infty$.
Assume D01a–b and D03a. All constants below are independent of higher smooth norms.

Write $H=H_q$, $\varrho=\sqrt{|\det\mathbf g|}$, $a=a_q$. Use the canonical state
$$
 Z_z=(z,\pi_z),\qquad \pi_z=-\varrho H^{0\beta}\partial_\beta z
   =\sqrt{\det g}\,Tz,\qquad
 \mathcal H^\theta=H^\theta_x\times H^{\theta-1}_x .
$$
In particular $\pi_z$ includes the shift. Set
$$
 S=L^{20/3}_J L^5_x,\qquad S_0=L^8_J L^{14/3}_x .
$$
For $R=L^p_JL^r_x$ let $R'=L^{p'}_JL^{r'}_x$ be its dual for $dt\,dx$.
For any $s_0\in J$ and $\square_{\mathbf g}z=f$ we claim, for either $R=S,S_0$,
$$
 \boxed{\quad
 \sup_J\|Z_z\|_{\mathcal H^{1/2}}+\|z\|_S+\|z\|_{S_0}
 \lesssim \|Z_z(s_0)\|_{\mathcal H^{1/2}}+\|\varrho f\|_{R'} .
 \quad} \tag{1}
$$
This is a smooth estimate and extends by completion for the fixed smooth metric.
The same trace and spacetime bounds will control smooth vertical variations.

## 2. Two orders of energy

Let $U(t,s)$ be homogeneous evolution on canonical states. To construct it on
smooth Sobolev data, solve for $G=dz$ by the system
$$
 \partial_tG=\mathsf A^i(q)\partial_iG+(f/H^{00},0,0)^T .
$$
Use the matrices and positive symmetrizer of D02 §9. Recover $G_0(s)$ from the
momentum using $-\varrho H^{00}\simeq1$. Integrate $z_t=G_0$ and use the two
lower rows to recover $G_i=\partial_i z$. The upper row then gives the wave
equation in harmonic coordinates. For clarity, regularize the principal term
as in D02 (16) with the fixed smooth coefficients, smoothing also the data and
forcing. The commutator with the symmetrizer costs $O(R^{-1})$ at cutoff $R$
as in D02 (17). Commuting any integer number $m$ of spatial derivatives now
bounds the energy derivative by $C_{m,q}(\|G\|_{H^m}^2+\|f\|_{H^m}^2)$.
These constants may use finitely many smooth coefficient norms. Thus the
regularized evolutions exist on all of $J$. Their residuals in $C_J L^2$ tend
to zero by the $H^2$ bound and the high frequency tail estimate after (17).
The energy with prescribed coefficients for the difference at order zero, then
interpolation, give a limit in each $C_J H^m$ and uniqueness in either direction.

For $f=0$ the current D01b (2) on $J$ gives
$\sup_J\|dz\|_2\lesssim\|dz(s)\|_2$ since $\int_J B^2\le1$.
Integrating $z_t$ also controls $\|z(t)\|_2$. This proves uniform boundedness
of $U(t,s)$ on $\mathcal H^1$ for all $t,s\in J$.

For real waves with $\square_{\mathbf g}z=f$, $\square_{\mathbf g}y=h$, set
$$
 \Omega(Z_z,Z_y)=\int (z\pi_y-\pi_z y)\,dx,\qquad
 \frac{d}{dt}\Omega(Z_z,Z_y)=\int\varrho(fy-zh)\,dx . \tag{2}
$$
Indeed $(\pi_z)_t=\partial_i(\varrho H^{i\beta}\partial_\beta z)-\varrho f$,
and the terms with first derivatives cancel by symmetry after integration by
parts. Thus the adjoint in $\Omega$ of $U(t,s)$ is $U(s,t)$.
The dual of $\mathcal H^\theta$ in this pairing is $\mathcal H^{1-\theta}$
by the inhomogeneous Fourier weights. Testing against arbitrary smooth terminal
states at order one proves
$$
 \|U(t,s)D\|_{\mathcal H^b}\lesssim\|D\|_{\mathcal H^b},\qquad b=0,1. \tag{3}
$$
The low block of the height is necessary for this argument. No time reflection
symmetry of the coefficients is being assumed.

## 3. Input and output blocks

Fix smooth canonical data $D$ at $s_0$. For output $j\ge1$, $\lambda=2^j$,
partition $J$ by successive masses $\delta\lambda^{-1/3}$ of $(1+B^2)dt$,
leaving at most one shorter piece. There are at most $C_\delta\lambda^{1/3}$
pieces. On each use D03a (1) with (3) at order zero. A second bound uses D01b
(1) on the whole form $dz$, followed by inversion of the spatial gradient on
the output annulus. More precisely $P_j z$ is $\lambda^{-1}$ times a sum of
fixed rescaled annular multipliers applied to $\partial_i z$. Both divergence
and curl vanish for $dz$ in this step. Add fourth powers to obtain
$$
 \|P_jz\|_{L^4_J L^\infty}\lesssim
 \lambda^{5/6}\min(\|D\|_{\mathcal H^0},\lambda^{-1}\|D\|_{\mathcal H^1}).
 \tag{4}
$$
Here $5/6=3/4+1/12$. For $j=0$ use (3) and Bernstein at $\lambda=1$.

Apply (3)–(4) to each input $P_kD$, projecting the two **canonical** components.
With $\mu_k=2^k$, put $a_k=\|P_kD\|_{\mathcal H^{1/2}}$ and
$d_j=\sum_{k\ge0}2^{-|j-k|/2}a_k$. Then
$$
 \sup_J\|P_jZ_z\|_{\mathcal H^{1/2}}
    +\lambda^{-1/3}\|P_j z\|_{L^4_J L^\infty}\lesssim d_j,\qquad
 \|d\|_{\ell^2}\lesssim\|D\|_{\mathcal H^{1/2}} . \tag{5}
$$
Indeed $\|P_kD\|_{\mathcal H^b}\lesssim\mu_k^{b-1/2}a_k$.
Both entries on the left have the same two bounds, with factors
$(\lambda/\mu_k)^{1/2}$ and $(\mu_k/\lambda)^{1/2}$. Use the smaller and sum
by the discrete convolution inequality. Finite overlap and Plancherel give
the last bound and the energy part of (1). This argument places no frequency
support condition on the propagated input.

## 4. Two exact spatial sums

Here is the summation fact used below. For finitely many spatial blocks $f_j$
on the indicated annuli with a ball at zero and $2\le r<\infty$,
$$
 \left\|\sum_j f_j\right\|_r^2\lesssim_r \sum_j\|f_j\|_r^2 . \tag{6}
$$
To see it, put $u_j=\sum_{k\le j}f_k$, $u_{-1}=0$, $M=\max_j\|u_j\|_r$.
In $|u_j|^r-|u_{j-1}|^r$ the integrated terms beyond the linear term are
bounded by $C_r M^{r-2}\|f_j\|_r^2$ by Taylor's inequality, Hölder and
$\|f_j\|_r\le2M$. For $j\ge1$ write $f_j$ as the spatial divergence of an
annular antiderivative with norm at most $C2^{-j}\|f_j\|_r$. Integrate by
parts in the linear term. Differentiating $|u_{j-1}|^{r-2}\overline u_{j-1}$
costs at most $C_r M^{r-2}\sum_{k<j}2^k\|f_k\|_r$ in $L^{r'}$ by Bernstein.
The linear term vanishes at zero. Summation up to a maximizing index, using
the geometric kernel $2^{k-j}$ for $k<j$, proves (6) by division if $M>0$.
The estimate also applies to tails. For outer time exponent at least two,
Minkowski moves the square sum outside. In particular Bernstein and (6) give
$H^{1-2/r}\subset L^r$.

Interpolate (5) on each block, using weight $3/5$ on $L^4 L^\infty$ and
$2/5$ on $L^\infty L^2$. The power is
$(3/5)(1/3)-(2/5)(1/2)=0$. For the second form use D02 (1) with weight
$2/5$ on $Y_{-1/2}$ and $3/5$ on $X_{1/3}$. Its power is
$(2/5)(1/2)-(3/5)(1/3)=0$. Hölder in the block index followed by (6) gives
$$
 \|z\|_{L^{20/3}_J L^5}\lesssim\|D\|_{\mathcal H^{1/2}},\qquad
 \|\Theta\|_{L^{10}_J L^{10/3}}\lesssim\epsilon . \tag{7}
$$
The two square sums are essential at these powers. Interpolating the first
with the $L^\infty_J L^4$ energy bound using weight $5/7$ on the first gives
$L^{28/3}_J L^{14/3}$, which embeds into $S_0$ since $|J|\le1$.
Smooth density and the uniform bounds extend the free evolution with continuous
$\mathcal H^{1/2}$ traces.

## 5. Forcing in either direction

For a measurable subset $A\subset J$ define a state at $s_0$ by
$$
 \Omega(D_A,Y)=\int_A\!\int \varrho f(\tau,x)
                    (U(\tau,s_0)Y)_1(x)\,dx\,d\tau,\qquad
 \|D_A\|_{\mathcal H^{1/2}}\lesssim\|\mathbf1_A\varrho f\|_{R'} .
 \tag{8}
$$
The subscript $1$ here means the first component, the height. This follows
from the free bounds and self-duality at half order. For smooth forcing (2)
identifies $D_A$ with the integral of $U(s_0,\tau)(0,-\varrho f(\tau))$.
The solution with zero data is $U(t,s_0)D_{[s_0,t]}$ with oriented integration,
as follows by differentiating the integral. Its energy is bounded by (8)
even with variable upper limit. Traces are continuous by absolute continuity
of the forcing norm and strong continuity of the free evolution.

To bound the height in $S$, treat each side of $s_0$ separately. On the
forward side divide the interval recursively into equal masses for the
measure with density $\|\varrho f(\tau)\|_{r'}^{p'}$ plus a constant with
the same total mass. Omit a side of zero norm. The constant ensures shrinking
intervals. Each pair $\tau<t$ off the dividing lines first separates into
left and right siblings at one level. Use (8) on each left sibling and
the free estimate in $S$ on its right sibling. At depth $l$ the $2^l$
parents have disjoint right siblings and the forcing on each left sibling
has norm at most $C2^{-l/p'}\|\varrho f\|_{R'}$. The sum at that depth
therefore costs at most
$$
 C 2^{l(3/20-1/p')}\|\varrho f\|_{R'} .
$$
This is summable for both choices of $R$. For smooth forcing the rectangles
recover the oriented integral almost everywhere by partitioning the source
time, with vanishing diagonal remainder by (8). For the backward side reverse
the siblings and the sign. Density proves the estimate for general forcing.
The $S_0$ bound follows again from $S$ and energy. This proves (1) without a
Sobolev assumption on the forcing at individual times.

## 6. Normal variation and the signed potential

Let $v$ denote a vertical variation with the plane and chart fixed. The
ambient constant vertical vector is $Z=E_q U_q+a\nu_q$. Differentiating
the metric identities in the conventions in a slope direction $h$ gives
$$
 d\varrho_q[h]=\varrho h(U_q),\qquad
 dU_q[h]=a^2 Hh-h(U_q)U_q,\qquad
 d(\varrho U)_q[h]=\varrho a^2 Hh .
$$
In particular $\partial_\mu(\varrho U_q^\mu)=\varrho a^2 H^{\mu\nu}
\partial_{\mu\nu}F=0$. Differentiating this equation gives
$$
 \partial_\mu(\varrho a^2 H^{\mu\nu}\partial_\nu v)=0 . \tag{9}
$$
Resolve the ambient derivative of $Z$ into tangent and normal components.
With the upward convention of the graph this yields
$$
 \mathbf D_\alpha U_q^\beta=a\Theta_\alpha{}^\beta,\qquad
 \partial_\alpha a=-\Theta_{\alpha\beta} U_q^\beta .
$$
Codazzi follows by commuting the two ambient derivatives of the tangent
columns of $X$ and taking the normal component. Its contraction gives
$\mathbf D^\alpha\Theta_{\alpha\beta}=\partial_\beta(\operatorname{tr}_{\mathbf g}\Theta)=0$.
Hence $\square_{\mathbf g}a=-a\mathcal V$ with
$\mathcal V=\Theta_{\alpha\beta}\Theta^{\alpha\beta}$. For $w=av$ the
left side of (9) equals
$\varrho(a\square_{\mathbf g}w-w\square_{\mathbf g}a)$, so
$$
 (\square_{\mathbf g}+\mathcal V)w=0 .
$$

Keep the signed contraction in the equation. In absolute value boundedness
of $H$ gives $|\mathcal V|\lesssim|\Theta|^2$ for a positive component norm.
By (7) and Hölder,
$$
 \|\varrho\mathcal Vw\|_{L^{20/17}_J L^{5/4}}
 \lesssim |J|^{1/2}\|\Theta\|_{L^{10}_J L^{10/3}}^2\|w\|_S
 \lesssim |J|^{1/2}\epsilon^2\|w\|_S . \tag{10}
$$
The spatial reciprocals add to $4/5$ and the time reciprocals to $7/20$,
leaving $17/20-7/20=1/2$. Absorb the last term in (1) by smallness of
$\epsilon$. This treats both signs of time and allows either sign of the potential.

**The original pair.** If one also has D02 (1) at $\sigma=3/8$, the
$Y$ weight $3/7$ gives $\Theta$ in $L^{28/3}_J L^{7/2}$ with block
power $5/14-3/8=-1/56$. This implies
$$
 \|\varrho\mathcal V w\|_{S_0'}
 \lesssim |J|^{1/2}\|\Theta\|_{L^8_J L^{7/2}}^2\|w\|_{S_0}.
$$
Even $\sigma=5/14$ suffices for this route by (6). At $1/3$ its block
power becomes $+1/42$. That loss is why we used (7) and (10).

**Limit of this interpolation.** Suppose the same block estimates were
available at slope order $1+\gamma$ with loss $5/6$. Test the absolute
product of two second forms and two half-order waves, the second wave
coming from duality. Give each factor a separate weight $\theta_i$ on
$L^4 L^\infty$ in interpolation with $L^\infty L^2$. Requiring a
nonpositive block power for each factor gives $\theta_i\le3/5$ for each
wave and $\theta_i\le6\gamma/5$ for each second form. The spatial Hölder
condition for this product requires
$$
 \sum_{i=1}^4(1-\theta_i)/2=1,\qquad
 2=\sum_{i=1}^4\theta_i\le6/5+12\gamma/5 .
$$
Thus $\gamma\ge1/3$. This explains the pairs in (7) and the boundary
of this use of Hölder. It gives no obstruction to an estimate exploiting
the signed contraction or to well-posedness by other means.

## 7. Conversion of traces

The vertical momentum and the normal momentum satisfy
$$
\begin{aligned}
 \pi_v^V&=-\varrho a^2 H^{0\beta}\partial_\beta v,\qquad
 \pi_a=-\varrho H^{0\beta}\partial_\beta a,\\
 \pi_w&=a^{-1}\pi_v^V+v\pi_a,\qquad
 \pi_v^V=a\pi_w-w\pi_a .
\end{aligned} \tag{11}
$$
The algebraic coefficients here, including $a^{-1}$ and the reciprocals
of the time coefficients, are bounded with spatial gradient in $L^3$
uniformly by the chain rule, $H^{1/3}\subset L^3$ and small slope.
They multiply $H^1$ by $H^1\subset L^6$, and $L^2$ directly. Splitting
both input and output into blocks as in (5) gives boundedness on $H^{1/2}$
and duality gives it on $H^{-1/2}$. In addition
$\sup_J\|\pi_a\|_2\lesssim\epsilon$ by the derivative formula for $a$
and the bound on $\Theta$, including time components. Thus
$$
 \|v\pi_a\|_{H^{-1/2}}\lesssim\|v\|_4\|\pi_a\|_2
 \lesssim\epsilon\|v\|_{H^{1/2}} .
$$
The same holds with $w$. Solving the triangular momentum relation for
$v_t$ uses only the above multipliers and $\partial_i v\in H^{-1/2}$.
Thus the states $(v,\pi_v^V),(w,\pi_w),(v,v_t),(w,w_t)$ have equivalent
$\mathcal H^{1/2}$ norms. On the unperturbed plane $\pi_w=a v_t$ and
$\pi_v^V=a^2v_t$ in normalized coordinates, as required.

For every smooth Sobolev solution of (9), (1) and (10) therefore give
$$
 \boxed{\quad
 \sup_J\|(v,v_t)(t)\|_{\mathcal H^{1/2}}+\|v\|_S+\|v\|_{S_0}
  \lesssim\|(v,v_t)(s_0)\|_{\mathcal H^{1/2}} .
 \quad} \tag{12}
$$
Here we used $a\simeq1$ also in the spacetime norms. To apply (12) to finite
differences one still has to justify differentiating the nonlinear evolution.
