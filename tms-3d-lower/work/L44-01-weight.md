# L44-01 · Weighted reconstruction and the coefficient tails

26 December 2026 · [L44](L44.md) · Independent derivation before review of the integrated section

**Verdict.** The coefficient, product, commutator and reconstruction
claims hold with both gaps zero, including the inverse on all four
rows. The powers left in the two off-diagonal sums are at least
$1/2$ and $1+\gamma$. The unit ball is essential. The first failed
extension is the absolute differentiated source bound (10) below.
The issue of propagation from one trace remains separate.

## Slices, hypotheses and maps

Use the smooth exact graph of §2 in $y=C_p X=(t,x)$,
$X=(\tau,z)$, $t=n_p\tau$, $|p|\le A_1$, $Q_p\ge q_1>0$.
The chart preserves the physical slices and keeps the shift. Let
$q=dF\in C(J,H^\infty)$, $0<|J|\le1$ closed,
$5/3\le r=1+\gamma\le7/4$, $\delta=r-3/2$,
$E_t=\|q(t)\|_{H^r}$, $E=\sup_J E_t\le\varepsilon$.
Use the §2 threshold so $Q(p+C_p^T v)\ge3Q_p/4$ and
$-H_v^{00}\ge1/2$ throughout the slope ball. Put
$L_p=|p|+E$, $\delta_p=L_p E$. The volume is
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$,
$\varrho_q=a_0/a_q$. All norms here use positive component lengths
and Lebesgue measure. Constants use $A_1,q_1$, the fixed cutoff
and the indicated bounds on any auxiliary coefficient. They are
uniform in the plane, exponent, weights, frequency, cutoff level,
interval, time direction and higher norms. There is no mass bound.

Take any nonempty closed subinterval $I\subseteq J$, including a
singleton. All estimates may use $\sup_I E_t$ for $E$. Use the
spatial projections of §1 in $x$ with $\mu_j=2^j$, $j\ge0$,
$q_j=P_jq$, $s_j=\mathsf S_jq$, $s_{-1}=0$. For all $j,k$ take
$$
 0<\omega_j\le1,\qquad
 \frac{\omega_j}{\omega_k}\le
 2^{\nu_+(j-k)_++\nu_-(k-j)_+},\qquad
 0\le\nu_+\le1-\gamma,\quad 0\le\nu_-\le\gamma.
$$
Write $\|v\|_{X_{a,\omega}(I)}
=\|(\omega_j\mu_j^a\sup_I\|P_jv(t)\|_2)_j\|_{\ell^2}$
and $\|d\|_{\gamma,\omega}=\|(\omega_j\mu_j^\gamma d_j)_j\|_{\ell^2}$.

On a spatial row array $Z=(Z_{i\beta})$ set
$$
 \begin{aligned}
 (\mathsf R_v Z)_{i\beta}&=Z_{i\beta},&
 (\mathsf R_v Z)_{0i}&=Z_{i0},&
 (\mathsf R_v Z)_{00}&=-\frac{2H_v^{0i}Z_{i0}+H_v^{ij}Z_{ij}}{H_v^{00}}.
 \end{aligned}
$$
Closedness and the exact trace equation give
$\partial q=\mathsf R_q\partial_xq$. With $e$ the successive
projection frame of §2 and $\vartheta=e^{-1}$, define
$$
 \begin{aligned}
 \mathsf F(q,e)Z&=a_q e^T(\mathsf R_q Z)e,&
 \mathsf T(q,e)W&=\vartheta^T W\vartheta,&
 \mathsf G(q,e)W&=a_q^{-1}\vartheta^T W\vartheta .
 \end{aligned}                                                     \tag{1}
$$
Then $w=\mathsf F\partial_x q$, $\Theta=\mathsf T w=a_q\partial q$,
$\partial q=\mathsf G w$. At a cutoff the same formulas define
algebraic maps. The actual time derivative is always
$\partial_t s_l=\mathsf S_l\partial_t q$.

## Two scaled derivatives at each increment

Take a coefficient $A(v,e)$ with bounded derivatives through order
three on a fixed neighborhood of $(0,I_4)$, uniformly in $p$.
$C^3$ there suffices. Write $A_*=A(0,I_4)$,
$A_l=A(s_l,e^{(l)})$, $A_{-1}=A_*$ and $A_\infty=A(q,e)$.
Use $D_A=1$ in general. Use $D_A=L_p$ when the slope differential
at fixed frame satisfies $\|d_v A(0,I_4)\|\lesssim |p|$.
Write $K_A=D_A E$. This criterion includes every map in (1).

At a fixed $t$ put $f_l=\mu_l^r\|q_l\|_2$, $d_l=\|q_l\|_\infty$.
Plancherel and Bernstein give
$\|f\|_{\ell^2}\lesssim E_t$, $d_l\lesssim\mu_l^{-\delta}f_l$ and
$\sum_l d_l\lesssim E_t$. For $z=2,\infty$ put
$$
 |h|_{l,z}=\sum_{|\alpha|\le2}
  \frac{\mu_l^{-|\alpha|}}{\alpha!}\|\partial_x^\alpha h\|_z .
$$
The product inequality $|uv|_{l,z}\le |u|_{l,\infty}|v|_{l,z}$
follows from Leibniz with compatible operator norms. These norms
decrease as $l$ increases. Thus for $k\le l$,
$|q_k|_{l,z}\lesssim\|q_k\|_z$, $|s_k|_{l,\infty}\lesssim E_t$,
$|U_{s_k}|_{l,\infty}\lesssim |p|+E_t$ by the chain rule and
$U_0=m^{-1}\ell$.

Use $Y_{-1}=I_4$,
$Y_k=(I_4-U_{s_k}\otimes q_k)Y_{k-1}$ and
$\mathcal C(v,Y)=Y(m^{-1}Y^T\mathbf g_vY)^{-1/2}$. In the scaled
supremum norm at $l$ the sum of the deviations of the factors
through $k\le l$ is $O((|p|+E_t)E_t)$. Expanding the product gives
$|Y_k-I_4|_{l,\infty}\lesssim (|p|+E_t)E_t$. This also controls
all segments joining the two successive arguments $(s_k,Y_k)$.
The normalization is smooth there by its series near the identity.

Let $\mathcal B(v,Y)=A(v,\mathcal C(v,Y))$. If $(v_\sigma,Y_\sigma)$
interpolates linearly between $(s_{l-1},Y_{l-1})$ and $(s_l,Y_l)$,
the exact factorization and bounds are
$$
 \begin{aligned}
 M_l h&=\int_0^1 d\mathcal B_{(v_\sigma,Y_\sigma)}
   [h,-(U_{s_l}\otimes h)Y_{l-1}]\,d\sigma,\\
 A_l-A_{l-1}&=M_l q_l,\qquad
 |M_l|_{l,\infty}\lesssim D_A,\qquad
 |A_l-A_{l-1}|_{l,z}\lesssim D_A\|q_l\|_z .
 \end{aligned}                                                     \tag{2}
$$
Indeed $d_Y\mathcal B$ is bounded and its term contains $U_{s_l}$.
For the improved class $d_v\mathcal B$ is $O(|p|+E_t)$ along the
segment. To check this, $d_v\mathbf g_v[h]=
h\otimes(\ell+v)+(\ell+v)\otimes h$, hence
$d_vH_v[h]=-H_v(d_v\mathbf g_v[h])H_v$ and the slope differential
of $\mathcal C$ at fixed $Y$ have this bound. Use the criterion
on $A$ and the distance $O(E_t)$ of the arguments from $(0,I_4)$.
Every positive scaled spatial derivative through order two of
either argument costs $O(E_t)$. Differentiating the differential
therefore preserves the improved factor even when the undifferentiated
bound used cancellation at the plane. This uses at most three
coefficient derivatives.

In particular the frame and its inverse have no direct slope
dependence as functions of the frame variable. The density and
both powers $a_v^{\pm1}$ use
$d\log\varrho_v[h]=-d\log a_v[h]=h(U_v)$ from the determinant.
The solved row uses $d_vH_v$ with the denominator separated from
zero. Thus $\mathsf F$ has the gains of the row and $a_v$,
$\mathsf T$ that of the inverse frame, and $\mathsf G$ those of the
inverse frame and $a_v^{-1}$. The column coefficient
$W\mapsto\vartheta^T W_{\cdot b}$ has the same gain. At $p=0$
all these increments have $D_A=E$, giving $K_A=E^2$ after summation.
The assertion for a general smooth coefficient uses $K_A=E$.

## Summation on a slice and the later high pass

For $j\le l$ take the value in (2). For $j>l$ the output is
annular, so two spatial derivatives cost at most
$C(\mu_l/\mu_j)^2$ after inversion. Thus
$$
 \mu_j^r\|P_j(A_l-A_{l-1})\|_2\lesssim D_A f_l
 \begin{cases}
 2^{-r(l-j)},&j\le l,\\
 2^{-(2-r)(j-l)},&j>l .
 \end{cases}                                                       \tag{3}
$$
There is no support assumption on an increment. The first line
allows all high returns to $j=0$. The kernel has uniformly bounded
$\ell^1$ norm since $2-r\ge1/4$. Convolution in $\ell^2$ and
the same estimate for tails give convergence in $H^r$ after
subtracting the plane constant. The pointwise sum converges uniformly
by (2) and agrees with the frame limit. Also
$\sum_l\mu_l^{-\delta}\min(1,\mu_l |h|)\lesssim |h|^\delta$
by splitting at $\mu_l=|h|^{-1}$. Applying (2) in supremum to
the two values and the first derivative gives, uniformly for
$-1\le m\le\infty$,
$$
 \sup_I\big(\|A_m-A_*\|_{H^r}+\|A_m-A_*\|_\infty+
                         [A_m]_{C^\delta_x}\big)\lesssim K_A .
                                                                    \tag{4}
$$
Here the time supremum is taken **after** the slice estimate. No
bound on $\|(\sup_I f_l)_l\|_{\ell^2}$ by $E$ entered (4).

For later use let $a=\mu_j^{-1}$, $j\ge4$,
$b_l(I)=\mu_l\sup_I\|q_l\|_2+\sum_{\alpha=0}^3\sup_I
\|\partial_\alpha q_l\|_2$ and
$D_j(I)=\sum_l\min(1,a\mu_l)b_l(I)$. For every truncation as above,
$$
 \begin{aligned}
 \|\partial_x A_m(t)\|_3&\lesssim K_A,\\
 \|(1-\mathsf S_{j-4})A_m(t)\|_2
 &\lesssim D_A\sum_{l\le m}\min(1,(a\mu_l)^2)\|q_l(t)\|_2
 \lesssim D_A a D_j(I),\qquad t\in I .
 \end{aligned}                                                     \tag{5}
$$
For the first line interpolate $\partial_x(A_l-A_{l-1})$ in
$L^2,L^\infty$ using (2) and Bernstein only on $q_l$. This gives
$C D_A\mu_l^{3/2}\|q_l\|_2$, summable by the bound for $f$.
For the second line the constant vanishes. The multiplier is
bounded by $C\min(1,a^2|\xi|^2)$ with a fixed cost for the gap
of four. Apply (2), then $\min(1,x^2)\le x\min(1,x)$.
In L24 the fields $G^{(b)},w,\Theta,\partial q$ use respectively
the column coefficient, the identity, $\mathsf T,\mathsf G$ on
$w$, or their compositions with $\mathsf F$ on $\partial_xq$.
All permit $D_A=L_p$. L24 writes $r$ for $a$ in (5). The term
$\lambda q$ there requires spatial inversion on the observation
annulus. It is outside this multiplication argument.

## Weighted commutator

Fix $A=A_m$, $v\in C(I,H^\infty)$ and $v_k=P_kv$.
Use $[P_j,A]v=P_j(Av)-A P_jv$. Mixed Hölder
with $A-A_*$ in $L^\infty_{t,x}$ and $v_k$ in $L^\infty_I L^2_x$
alone costs $O(K_A)$ times the input, with no frequency gain.
For $|j-k|\le3$ instead integrate
$A(t,x-h)-A(t,x)$ against the kernel of $P_j$ and $v_k(t,x-h)$.
The absolute kernel moment of order $\delta$ is
$O(\mu_j^{-\delta})$ by scaling, including $j=0$. Use (4).

For $|j-k|\ge4$ one has $P_jv_k=0$. Write $h=\max(j,k)$,
$l=\min(j,k)$. In $P_j(Av_k)$ the low part
$\mathsf S_{h-4}A$ gives zero. Its frequencies and those of the
smaller band each have modulus at most $\mu_h/8$ and the larger
band starts at $\mu_h/2$. The remaining coefficient has $L^2$
norm at most $C K_A\mu_h^{-r}$ by (4), with the constant removed.
For $j>k$ put $v_k$ in $L^\infty_x$ at cost $\mu_k^{3/2}$.
For $k>j$ the product is in $L^1_x$ and the output kernel in
$L^2_x$ at cost $\mu_j^{3/2}$. Thus both directions cost
$C K_A\mu_h^{-r}\mu_l^{3/2}\|v_k(t)\|_2$, also for output zero.

These are spatial bounds. With the unitary transform a cap of
aperture $\theta$ on an annulus of size $\mu$ has Fourier volume
$O(\mu^3\theta^2)$ by $\rho^2d\rho\,d\omega$. Cauchy–Schwarz
gives the single-cap Bernstein factor $C\mu^{3/2}\theta$.
Summing over $O(\theta^{-2})$ bounded-overlap caps costs
$O(\theta^{-1})$ by Cauchy–Schwarz and Plancherel, giving the
factor above. The $L^1$ to $L^2$ cost follows also by duality.
No wave sign, characteristic flux or time subdivision is used.

Consequently for $V_k=\sup_I\|v_k(t)\|_2$ one has
$$
 \begin{aligned}
 \omega_j\mu_j^{\gamma+\delta}\sup_I\|[P_j,A]v_k\|_2
 &\lesssim K_A D(j-k)\omega_k\mu_k^\gamma V_k,\\
 D(n)&=
 \begin{cases}
 2^{-(3/2-\gamma-\nu_+)n},&n\ge4,\\
 1,&|n|\le3,\\
 2^{(1+2\gamma-\nu_-)n},&n\le-4 .
 \end{cases}
 \end{aligned}                                                     \tag{6}
$$
The first exponent is at least $1/2$ and the last at least
$1+\gamma$ even at simultaneous equality. The expansion of $v$
converges in $C(I,L^2)$ without weights by smoothness, and $A$ is
bounded. No lower bound on $\inf_j\omega_j$ is required. Sum over
$k$ after each pair's time supremum, then use the $\ell^1$ kernel
on $\ell^2$ after zero extension. Adding $(A-A_*)P_jv$ at order
$\gamma$ yields
$$
 \|(\omega_j\mu_j^{\gamma+\delta}\sup_I\|[P_j,A]v\|_2)_j\|_{\ell^2}
 +\|(A-A_*)v\|_{X_{\gamma,\omega}(I)}
 \lesssim K_A\|v\|_{X_{\gamma,\omega}(I)} .                        \tag{7}
$$
The strict gaps in §4 still apply to displacement summation.
Its kernel lacks the two separated-frequency estimates used in (6).

## Recovery including one low trace

The constant parts of (1) are uniformly bounded. Apply (7) to
the forward map, the two inverse maps, $a_q^{\pm1}$ and the solved
row. Restricting the full derivative to spatial rows costs at most
one. The actual arrays used here lie in $C(I,H^\infty)$ by smooth
convergence of the frame with bounded derivatives and the exact
solved equation. This proves
$$
 \|w\|_{X_{\gamma,\omega}(I)}
 \simeq\|\Theta\|_{X_{\gamma,\omega}(I)}
 \simeq\|\partial q\|_{X_{\gamma,\omega}(I)}
 \simeq\|\partial_xq\|_{X_{\gamma,\omega}(I)} .
$$
At $j\ge1$, $\mu_j\|q_j(t)\|_2\simeq\|\partial_xq_j(t)\|_2$ by
the annulus. The upper bound for the derivative holds also at
$j=0$. Given any $t_*\in I$, integration in either direction gives
$$
 \omega_0\sup_I\|P_0q\|_2\le
 \omega_0\|P_0q(t_*)\|_2+|I|\omega_0\sup_I\|P_0\partial_tq\|_2 .
$$
Since $|I|\le1$ and there are only four derivative rows, the
triangle inequality and the preceding equivalences give
$$
 \|b(I)\|_{\gamma,\omega}\simeq\|q\|_{X_{r,\omega}(I)}
 \simeq \omega_0\|P_0q(t_*)\|_2+\|w\|_{X_{\gamma,\omega}(I)} .
                                                                    \tag{8}
$$
The same proof works with $I=\{t_*\}$ and $E=E_{t_*}$. Only
the unit ball has been propagated. For example, the next estimate
in the outline,
$$
 \mu_j^r\sup_I\|q_j\|_2\ \lesssim\
 \left(\sum_{l\ge0}2^{-|j-l|/4}\mu_l^{2r}\|q_l(t_*)\|_2^2\right)^{1/2}
                                                                    \tag{9}
$$
for an initial face under the temporary mass bound, still needs a
separate argument.

## Tests kept outside the article

**Norm order.** For $\omega=1$, take $M$ indices separated by
four or more, $L^2$-normalized Schwartz functions supported in
Fourier space near $\mu_j(1,0,0)$ where the $P_j$ symbol has
modulus at least $1/2$, and smooth time bumps of maximum one with
disjoint supports. Sum the products with amplitudes $\mu_j^{-r}$.
The $C H^r$ norm is bounded, while $X_{r,1}\simeq\sqrt M$ by
finite band overlap. This saturates the elementary cost for
$O(M)$ occupied bands. It tests a norm exchange on smooth paths.
It makes no assertion about the dynamics in (9).

**Realization for the tests.** Work at $p=0$, $F(0)=0$,
$q(0)=V\,dt$ with real Schwartz $V$ of Fourier radius $R>0$ and
$e_*=\|V\|_{H^r}$ small. The following direct series avoids any
use of a later existence result. The flat part of the solved
system is $\partial_t(q_{\rm t},q_{\rm sp})=
(\operatorname{div}q_{\rm sp},\partial_x q_{\rm t})$, whose
Fourier evolution is unitary. Expand $A^i(q)-A^i(0)$ in
homogeneous powers of degree $m\ge1$ with coefficients bounded
by $C^m$, by the rational formulas of §2. Products in $H^r$
cost a fixed constant per factor, by Fourier convolution and
$\|\widehat f\|_1\lesssim\|f\|_{H^r}$.

Use the flat evolution of the data in degree one. In degree $n>1$
integrate the flat evolution against the degree $n$ nonlinear
source from the earlier degrees, starting from zero. The support
radius is at most $nR$ by addition. For $Q_n(s)$ the supremum of
the degree $n$ slope norm in $H^r$ over $|t|\le s$, induction gives
$$
 Q_n(s)\le c(e_*/c)^n n^{-2}\exp(nRs)
$$
with a sufficiently small fixed $c>0$. Indeed for positive
$n_0+\cdots+n_m=n$ the cost in the integrand is at most
$C^m n_0R\prod_i Q_{n_i}$, with index $n_0$ differentiated.
Integration of the exponentials pays $n_0/n\le1$.
The sum of $\prod_i n_i^{-2}$ is at most $C_1^m n^{-2}$ by
splitting the two-factor convolution at its midpoint and iterating.
Choose $\sum_{m\ge1}(CC_1c)^m\le1$. For $e_*$ small the sum
converges through every spatial order on $|t|\le\min(1,R^{-1})$
by the support bound. The equation gives time smoothness. Spatial
compatibility follows by taking $F(t)=\int_0^t q_{\rm t}(s)\,ds$
and using the spatial rows. This is an exact graph with
$E\lesssim e_*$, $Q\ge3/4$ on each half interval.

**Ball.** Choose a real Schwartz function $\psi$ with $\psi(0)=1$
and small Fourier radius, and set $V=\alpha\sigma^{3/2}\psi(\sigma x)$,
$0<\sigma<1$, $\alpha>0$ small. The series with $R=\sigma$ gives
$\sup_{[0,1]}\|\partial_xq\|_{H^r}\lesssim\alpha\sigma$ by
the factor $n\sigma$ in degree $n$. Since
$\omega_j\mu_j^\gamma\le\omega_0\mu_j$, summing
$\mu_j^{2(1-r)}$ and using the row equivalence gives
$\|w\|_{X_{\gamma,\omega}([0,1])}\lesssim\omega_0\alpha\sigma$.
On the other hand $\omega_0\|P_0q(0)\|_2\simeq\omega_0\alpha$.
Even full time observation here cannot replace the low trace.

**Two velocity scales.** Take $\lambda=2^j\to\infty$,
$\alpha=\lambda^{-1}$ and
$$
 V=\rho+W,\qquad \rho=\alpha\psi(x),\qquad
 W=d\,\psi(x/h)\cos(\kappa\lambda x_1),\qquad
 d h^{3/2}=\alpha\lambda^{-r}.
$$
Choose $1/4<\kappa<1/2$ so close to $1/2$ that
$\chi(\xi)-\chi(2\xi)>1/2$ near $\pm 2\kappa(1,0,0)$.
Choose the Fourier radius of $\psi$ sufficiently small for the
following supports whenever $1/\lambda\le h\le1$. Products of up
to three factors with at most one $W$ (also differentiated)
miss $P_j$ entirely. The doubled lobes of $\rho W^2$ lie in the
indicated regions after division by $\lambda$, the central lobe
misses the band, and
$\|P_j(\rho W^2)\|_2\simeq\alpha d^2h^{3/2}$.
Indeed expand the cosine squared and rescale the profile. Its
norm has a uniform lower bound near the origin since $\psi(0)=1$.
On the doubled lobes $|\xi_1|\simeq\lambda$.
The data have $e_*\simeq\alpha$ and $R=\lambda$ suffices above.

At $t=0$ every $Y_l$ is diagonal with the spatial axes fixed,
since $s_l$ and $q_l$ are purely temporal. Thus the normalized
frame is $\operatorname{diag}(a,1,1,1)$, $a=(1-V^2)^{-1/2}$.
The solved row gives $w_{00}=w_{ij}=0$ and
$w_{0i}=a^2\partial_i V$. First take $h=\lambda^{-1}$,
$d=\alpha\lambda^{-\delta}$. On this face
$$
 ([P_j,\mathsf G]w)_{01}
   =-[P_j,V^2](a^2\partial_1V)
   =-\tfrac13\partial_1P_j(V^3)+O_{L^2}(\alpha^5).
$$
Here $\|\partial_x V\|_2\lesssim\alpha$ and $P_j\partial_1V=0$.
The doubled lobes cost $\asymp\lambda\alpha d^2h^{3/2}$, and
the $W^3$ term costs at most $C\lambda d^3h^{3/2}$. The resulting
norm is comparable to $\alpha^3\lambda^{-\gamma-\delta}$.
This saturates (7) for the inverse on actual $w$ at a singleton,
since $K_{\mathsf G}\simeq\alpha^2$ and
$\|w\|_{X_{\gamma,1}(\{0\})}\simeq\alpha$.

**Differentiating the source.** The tempting estimate is
$$
 \lambda^\gamma \|C_j\|_{L^1_I L^2_x}
 \stackrel{?}{\lesssim}\mathcal I(q,I)\|b(I)\|_{\gamma,1},
 \qquad C_{j,b}=\sum_{a,c,\beta}m^{ca}
 [P_j,e_c^\beta]\partial_\beta w_{ab}.                            \tag{10}
$$
Now choose $d=\alpha\lambda^{-1/2}$,
$h=\lambda^{-2(\gamma+1/2)/3}$, so $\lambda h\to\infty$.
Then $B(0)^2\simeq\alpha^2$ by the low block and finite band
overlap for $W$. Only the time commutator contributes to
$C_{j,0}(0)=-[P_j,a]\partial_t w_{00}(0)$. For the trace source
$\mathcal S^{\rm tr}_0$ of §4 and $\Delta_x=\sum_i\partial_i^2$
one has on this face
$$
 \partial_t w_{00}
 =a^{-1}\big(\partial_i(a^2\partial_iV)-\mathcal S^{\rm tr}_0\big)
 =a\Delta_x V+2a^3V|\partial_xV|^2-a^{-1}\mathcal S^{\rm tr}_0 .
$$
The full frame derivative bound gives
$\|\mathcal S^{\rm tr}_0\|_2\lesssim B^2\|\partial_x V\|_2
\lesssim\alpha^3$. Also
$\||\partial_x V|^2\|_2\lesssim\alpha^2$ by
$\|\partial_x W\|_\infty\lesssim\alpha\lambda^{1/2}$ and
$\|\partial_x W\|_2\lesssim\alpha\lambda^{-\gamma}$, treating
the low factor in supremum. Since
$\|\Delta_x V\|_2\lesssim\alpha\lambda^{1-\gamma}$,
$a=1+V^2/2+O(\alpha^4)$ and
$\|[P_j,a]\|_{2\to2}\lesssim\|a-1\|_\infty\lesssim\alpha^2$,
expansion gives
$$
 C_{j,0}(0)=-\tfrac12 P_j(V^2\Delta_xV)
      +O_{L^2}(\alpha^5\lambda^{1-\gamma}).
$$
Here $P_j\Delta_x V=0$. In the product the terms
$W^2\Delta_x V$ cost at most $C\alpha^3\lambda^{-\gamma}$.
The remaining contribution is $-P_j(\rho W\Delta_xW)$.
Replacing $\Delta_xW$ by $-\kappa^2\lambda^2W$ costs
$O((\lambda h)^{-1}\lambda^2\alpha d^2 h^{3/2})$ by the
product rule. The doubled lobes give
$$
 \|C_{j,0}(0)\|_2\simeq\lambda^2\alpha d^2h^{3/2}
          =\alpha^3\lambda^{1/2-\gamma}.
$$
All errors are smaller with the chosen $\alpha$.
For each $\lambda$ take a sufficiently short positive interval
$I$ with face zero. Smoothness preserves this lower bound up
to a fixed factor and $B^2\lesssim\alpha^2$. It gives
$\|b(I)\|_{\gamma,1}\lesssim\alpha$ by (8) and continuity of the
block suprema at a singleton, using the summable higher norm tail
for that fixed graph. Thus the ratio in (10) is at least
$c\sqrt\lambda$ even at zero tilt. This concerns the absolute
source. No conclusion on signed work or on (9) follows.

## Reviewed versions and comparison

SHA-256 prefixes checked 26 December 2026. The derivation uses
the frozen first four sections and elementary analysis only.
The later integrated text was outside this check.

| Item | SHA-256 prefix | Locator |
|---|---|---|
| [L44](L44.md) | 586D63353AC2 | First calculation and reconstruction |
| [Frozen §1](../review/2026-12-26-publication-02-final/sections/theorem.tex) | 7BA10FD03844 | eq:blocks, eq:paths |
| [Outline](../review/2026-12-26-publication-02-final/sections/introduction.tex) | 34558A85E1F4 | eq:envelope-outline, target only |
| [Frozen §2](../review/2026-12-26-publication-02-final/sections/geometry.tex) | 13622645D624 | eq:chart, eq:coefficients, eq:slices, eq:connection, eq:solved, eq:smooth-class, prop:frame |
| [Frozen §3](../review/2026-12-26-publication-02-final/sections/energy.tex) | 64824FCC7B06 | subsec:columns, eq:scalar-source |
| [Frozen §4](../review/2026-12-26-publication-02-final/sections/sources.tex) | F56409F9D2C0 | eq:scalar-system, eq:algebraic-row, eq:displacement-sizes, eq:weight-gaps |
| [L17](../tex/reconstruction.tex), 25 December | A3C6ECB7473C | Lemma 1, eq:rec-maps through eq:rec-kernel, eq:rec-failed for the test |
| [L24](../tex/transfer.tex), 25 December | CD946C94DD26 | eq:trf-size, eq:trf-budget, eq:trf-tails |

Comparison after the reconstruction calculation gives the same
two powers as L17 by retaining the entire high pass in (6).
The direct $L^2,L^\infty$ interpolation on the increments in
(5) avoids applying a band-limited estimate to the composed
coefficient. It supplies both lines of L24 eq:trf-tails.
The counterexamples here use only horizontal graphs with a
shrinking amplitude in the two-scale tests. The broader tilted
sharpness claims of the standalone module were outside this check.
