# L53 · The three factors and the forced vertical equation

27 December 2026 · Independent derivation for [L53](L53.md)

I use the partial article of 27 December 2026 through §13
([edition 11](../review/2026-12-27-publication-11.html)).
All labels below refer to that version. This calculation concerns
existing smooth graphs and locally classical variations.

## 1. Mixed Hölder on the actual interval

Use [§2](../publication/sections/geometry.tex), `eq:chart`,
`eq:coefficients` and `eq:smooth-class`. Fix $|p|\le A_1$,
$Q_p\ge q_1>0$ and a smooth exact graph with $q=dF$ in the
slice-preserving plane chart. Take $5/3\le r=1+\gamma\le7/4$.
On a closed $K\subseteq J$ assume $0<h=|K|\le1$,
$E_K=\sup_K\|q\|_{H^r}\le\varepsilon$ and $\mathcal I(q,K)\le1$.
Apply [§12](../publication/sections/counting.tex) with **$J=K$**.
Constants are uniform in $\gamma,h$ and the higher graph norms,
allowing the fixed plane bounds, cutoff and §12 finite exponent list.
All mixed norms use time first in the notation, Lebesgue $dt,dx$
and positive component lengths.

Let $U$ be any fixed entry of $\partial_{t,x}q,\Theta$,
$G^{(b)}=\Theta(\cdot,e_b)$ or $w_{ab}=\Theta(e_a,e_b)$.
Let $Z$ be locally $C^2$ up to both faces with $Z(t)\in L^6_x$
for each $t$, and put
$$
 D_Z=\mathcal E_K(dZ)
   =\sup_{t\in K}\|dZ(t)\|_2+\|\square_{\mathbf g}Z\|_{L^1_K L^2_x}
   <\infty .
$$
In [§11](../publication/sections/transfer.tex), `prop:transfer`
requires a locally $C^1$ one-form through the faces with finite
$\mathcal E_K$. Here $\mathfrak L(dZ)=(\square_{\mathbf g}Z,0)$,
so $Z$ needs no global higher norm or $L^2_x$ height.

Write $a=1/p_t$, $1/p_x=1/2-a$ and
$\|Y\|_{(a)}=\|Y\|_{L^{p_t}_K L^{p_x}_x}$.
Three equal exponents $a=1/3$ would give the correct Hölder pair,
but `eq:count-finite` then charges $\mu_i^{7/9-\gamma}$ on a
high graph factor when $\mu_i h\ge1$. This grows for the entire
range of $\gamma$ when the other two indices stay fixed.

Use `lem:count`, `lem:count-observe` and `eq:count-envelope`.
For $\mu_j=2^j$, $j\ge1$, each observation is an **output**
projection of §11. Each frequency has its own partition and
the comparison uses both signs on each piece. For $p_t>2$
the $p_t$-th powers over the disjoint interiors sum with factor
$$
 \mu_j^2\sum_I\min(1,\mu_j|I|)
 \le\mu_j^2\min(N_j,\mu_j h),\qquad
 N_j\lesssim 1+(\mu_j h)^{1/3},
$$
after bounding each input cost by its cost on $K$. Taking the
$a$-th power gives
$\mathcal W_j(a,h)=\mu_j^{7a/3}h^{a/3}\min(1,(\mu_j h)^{2a/3})$
as an upper bound up to constants. No common refinement of the
three time partitions is needed.

Put $c_i=\mu_i^\gamma\mathfrak D_i(K)$ as in `eq:count-mass`.
With $\mathfrak D_i$ and $H_{\gamma,1}$ from
[§6](../publication/sections/propagation.tex), `eq:propagation-norms`,
the bounds are
$$
 \begin{aligned}
 \|P_iU\|_{(a)}&\lesssim\mu_i^{-\gamma}\mathcal W_i(a,h)c_i,
       &&28a\in\{7,8,9\},\\
 \|P_jZ\|_{(a)}&\lesssim\mu_j^{-1}\mathcal W_j(a,h)D_Z,
       &&28a\in\{11,12,13\},\\
 \|c\|_{\ell^2}&\lesssim H_{\gamma,1}(K)
       \lesssim\|q(t_*)\|_{H^r}\le E_K
       &&\text{for either face }t_*\text{ of }K .
 \end{aligned} \tag{1}
$$
For $j\ge1$ first observe $P_j\partial_x Z$ with **all** input
frequencies of $dZ$. Then apply $\mu_j^{-1}$ times the multiplier
with smooth symbol $-\mathrm i\eta^T/|\eta|^2$ enlarged off the
annulus by a compact cutoff away from zero, $\eta=\xi/\mu_j$.
Its rescaled kernels have bounded $L^1_x$ norm before the factor
$\mu_j^{-1}$. The ball $i=0$ for $U$ uses the final estimate of
§11. For $j=0$, $p_x\ge28/3>6$, whence
$\|P_0 Z(t)\|_{p_x}\lesssim\|Z(t)\|_6\lesssim\|\partial_x Z(t)\|_2$.
This gives $\mathcal W_0=h^a$. An $L^2_x$ estimate of the height
on the ball would fail already for $R^{-1/2}z(x/R)$ with fixed
nonzero Schwartz $z$ of compact Fourier support and $R\to\infty$.

Order the indices of $P_iU_1,P_lU_2,P_jZ$ from smallest to
largest, breaking ties in the written order. Give these positions
the numbers $\delta=1,0,-1$, respectively. For a factor at index
$k$ choose
$$
 (d,a)=
 \begin{cases}
 (\gamma,(8+\delta)/28)&\text{for a graph factor},\\
 (1,(12+\delta)/28)&\text{for the scalar}.
 \end{cases}
$$
Then $\sum a=1$ and $\sum(1/2-a)=1/2$. For $y=\mu_k h$,
$$
 \mu_k^{-d}\mathcal W_k(a,h)
 =h^{d-2a} y^{7a/3-d}\min(1,y^{2a/3})
 \le h^{d-2a}y^{\delta/12}.
$$
Indeed $7a/3-d=\delta/12-(\gamma-2/3)$ on the graph and
$\delta/12$ on the scalar. For $y\le1$ add $2a/3\ge1/6$
to either exponent. This proves the inequality for every rank,
including ties across the transition $y=1$.

Hölder in space and then in time gives the individual cost
$$
 C h^{2\gamma-1}c_i c_l D_Z
 2^{-(\max(i,l,j)-\min(i,l,j))/12}.
$$
Set $\kappa_m=2^{-|m|/24}$ on $\mathbb Z$ and extend $c$ by
zero. The last factor is bounded by $\kappa_{i-j}\kappa_{l-j}$.
Thus the sum costs at most $C h^{2\gamma-1}D_Z
\|\kappa*c\|_{\ell^2}^2$. By (1),
$$
 \boxed{\displaystyle
 \sum_{i,l,j\ge0}\|(P_iU_1)(P_lU_2)(P_jZ)\|_{L^1_K L^2_x}
 \lesssim h^{2\gamma-1}H_{\gamma,1}(K)^2 D_Z .} \tag{2}
$$
This is an absolute sum with no output localization of the
product. Opposite frequencies returning to the ball, parallel
directions and transverse interactions have the same bound.
There is no square sum of $D_Z$ over $j$. The estimate on $c$
already includes the separate time supremum in each input block.

## 2. The sign and finiteness from one trace

Write $\mathcal P=\Theta_{\alpha\beta}\Theta^{\alpha\beta}$,
$a_q=Q(p+C_p^Tq)^{-1/2}$ and $H=\mathbf g^{-1}$. In the frame
of `prop:frame`,
$$
 \mathcal P=w_{00}^2-2\sum_{i=1}^3 w_{0i}^2+
              \sum_{i,l=1}^3 w_{il}^2 .
$$
Rectangular partial sums of the three inputs converge to their
product in distributions. For example the low passes converge
in $L^6_x$ on each slice, with uniform bounds by smoothness of
the graph, bounded frames and the $L^6$ estimate for $Z$. Thus
(2) gives
$$
 \|\mathcal P Z\|_{L^1_K L^2_x}
 \lesssim h^{2\gamma-1}H_{\gamma,1}(K)^2D_Z. \tag{3}
$$
The sign is retained in the equation. The upper bound uses
absolute values only after the frame expansion.

For a locally $C^2$ variation through both faces suppose
$$
 \mathcal L_q v=\partial_\alpha(a_q H^{\alpha\beta}\partial_\beta v)
     =f\in L^1_KL^2_x,\qquad dv(s)\in L^2_x
 \quad(s\in K).
$$
There is no global height assumption. By `eq:slices`,
`eq:jacobi` and $\varrho a_q=a_0=Q_p^{-1/2}$,
$$
 \square_{\mathbf g}v=a_q^{-1}\big(f-2H(da_q,dv)\big).
$$
At this point the entire scalar source need not yet be
integrable. Repeat the local exhaustion of
[§3](../publication/sections/energy.tex), `lem:energy`, on $G=dv$.
Use $T=-nHdt$, $\partial_t=nT+\beta_{\rm sh}$,
$n=(-H^{00})^{-1/2}$, $\beta_{\rm sh}^i=n^2 H^{0i}$,
$dV_{\mathbf g}=n\,dt\,d\mu_g=\varrho\,dt\,dx$.
For $S=G\otimes G-\tfrac12\mathbf g H(G,G)$ and
$\mathfrak j^\alpha=-S^\alpha{}_\beta e_0^\beta$ put
$D=2\varrho\mathfrak j^0$, $V=2\varrho\mathfrak j^{\rm sp}$.
By `eq:stress`, `eq:divergence` and `eq:speed`,
$$
 \begin{aligned}
 D\,dx&=2S(T,e_0)\,d\mu_g\simeq |dv|^2 dx,\\
 |V|&\le (|\beta_{\rm sh}|+n\|g^{-1}\|_{\rm op}^{1/2})D\le2D,\\
 |\partial_tD+\partial_i V^i|
 &\lesssim (B^2+\|da_q\|_\infty)D+|f|\sqrt D .
 \end{aligned}
$$
For $t=s+\epsilon\sigma$, $\epsilon=\pm1$, $\sigma\ge0$ within
$K$, integrate against the nonincreasing cutoff
$\vartheta(|x|-R+2\sigma)$ of §3. Its boundary term
$\vartheta'(2D+\epsilon V\cdot x/|x|)$ is nonpositive.
The square root of the localized energy plus a positive
regularizer satisfies the §3 Gronwall inequality with coefficient
$C(B^2+\|da_q\|_\infty)$. The latter is integrable for the fixed
smooth graph by `eq:solved`. Remove the regularizer and take
$R\to\infty$ to get $\sup_K\|dv(t)\|_2<\infty$. This is the
only use of this Gronwall constant. Now the scalar source of $v$
is globally integrable and `lem:energy` gives $dv\in C(K,L^2)$.

Let $c$ be the unique spatial constant with $v(s)-c\in L^6_x$.
Indeed for the averages $c_R$ on $B_R$, scaled Sobolev and
Poincaré give $\|v(s)-c_R\|_{L^6(B_R)}
\lesssim\|\partial_xv(s)\|_2$. Comparing two radii on the
smaller ball shows $|c_R-c_{R'}|\lesssim
R^{-1/2}\|\partial_xv(s)\|_2$ for $R'\ge R$. Pass to the limit.
As $v(t)-v(s)=\int_s^t\partial_t v\,dt'$ belongs to $H^1_x$,
the same $c$ works at every time, with $v-c\in C(K,L^6)$.
Sobolev gives $\|v(t)-c\|_6\lesssim\|\partial_xv(t)\|_2$.

By `eq:solved`, the coefficient ball of §2 and
[§13](../publication/sections/smooth.tex), `eq:integer-rays`,
$$
 \|a_q^{\pm1}\|_\infty\lesssim1,\qquad
 \|d(a_q^{\pm1})\|_3\lesssim\|\partial_xq\|_3\lesssim E_K .
$$
Thus for $Z=a_q(v-c)$,
$\|dZ(t)\|_2\simeq\|dv(t)\|_2$ by the product rule and Sobolev
in both directions, including the time component. This also gives
$Z\in C(K,L^6)$ and $dZ\in C(K,L^2)$. The Jacobi identity reads
$$
 (\square_{\mathbf g}+\mathcal P)Z=f .
$$
For finiteness alone,
$\|\mathcal P Z\|_{L^1_KL^2_x}
\lesssim h\sup_K\|\Theta\|_6^2\sup_K\|Z\|_6<\infty$
by graph smoothness. Hence $D_Z<\infty$ **before** using (3).
Conversely for a locally $C^2$ solution of this Jacobi equation
with $dZ(s)\in L^2$, $Z(s)\in L^6$, start with $v=a_q^{-1}Z$.
Its trace derivative is finite by the same coefficient estimate
and the unique constant is $c=0$.

Apply `eq:energy` to $dZ$ with scalar source $f-\mathcal P Z$
and zero curl. From $\mathcal I(q,K)\le1$ and (3),
$$
 D_Z\le C\big(\|dZ(s)\|_2+\|f\|_{L^1_KL^2_x}\big)
       +C h^{2\gamma-1}H_{\gamma,1}(K)^2D_Z .
$$
By (1) the last coefficient is at most $1/2$ for uniformly
small $\varepsilon$. Thus with $A=\|dv(s)\|_2+\|f\|_{L^1_K L^2_x}$
we have in either orientation
$$
 \sup_K\|dv(t)\|_2+D_Z\lesssim A,\qquad
 \|\mathcal P Z\|_{L^1_KL^2_x}
       \lesssim h^{2\gamma-1}H_{\gamma,1}(K)^2 A . \tag{4}
$$
For normal data replace $\|dv(s)\|_2$ by $\|dZ(s)\|_2$.
The potential pairs against any $Y\in L^\infty_K L^2_x$
with the second cost in (4) times $\|Y\|_{L^\infty_K L^2_x}$,
also with $dV_{\mathbf g}$ by bounded $\varrho$. No estimate
on the potential alone enters the absorption. For `prop:smooth`
reduce the uniform constant in $e_{\rm in}\le c\sqrt\Delta$
so `eq:count-result` puts both half intervals in this regime.
At $\Delta=0$ the calculation is conditional on the temporary
graph bounds and uses no additional trace weight.

## 3. Tests

**Concentration at three equal indices.** Take $p=0$,
$h=2^{-m}$, $m\ge1$ and $\alpha=\epsilon_0 h^{\gamma-1/2}$
with $\epsilon_0>0$ fixed small. Choose a real Schwartz function
$f_0$ such that $z=\partial_1^2 f_0$ and
$z_*=(\chi(D_x)-\chi(2D_x))z$ are nonzero at the same point.
For instance take even nonnegative Fourier bumps close to
$\pm(1,0,0)$ and evaluate at zero. Solve on $[0,1]$ with height
data $(\alpha f_0,0)$ by `prop:smooth` at the fixed $r=7/4$.
Denote the solution by $F^\alpha$ and its slope by $q^\alpha$.
Every fixed integer Sobolev norm of $q^\alpha$ is $O(\alpha)$
by `eq:smooth-bounds`. Define
$$
 F_h(t,x)=hF^\alpha(t/h,x/h),\qquad
 Z_h(t,x)=h^{-1/2}z(x/h),\qquad K=[0,h].
$$
The graph is exact by scaling. Its $E_K$ at the tested $r$
is $O(\alpha h^{3/2-r})=O(\epsilon_0)$. For its slope the
block suprema in space are $O(\alpha\min(1,(\mu_i h)^{-2}))$
by convolution and two scaled spatial derivatives on annuli.
Thus $\mathcal I(q_h,K)\lesssim\alpha^2$, (1) gives
$H_{\gamma,1}(K)\lesssim\epsilon_0$, and $D_{Z_h}\lesssim1$
since $\|\partial_x^2 Z_h\|_2=O(h^{-1})$.

Take both graph factors equal to $\partial_1(q_h)_1^{\rm sp}$.
At $t=0$ their $m$-th blocks are $\alpha h^{-1}z_*(x/h)$.
For $0\le t\le c h$ these change by $O(c\alpha h^{-1})$ in
$L^\infty$ by `eq:solved` and the fixed higher bounds before
scaling. Since $P_m Z_h=h^{-1/2}z_*(x/h)$, the single tied term
on a fixed small rescaled ball has cost at least
$$
 c' h\, h^{3/2}\alpha^2 h^{-2} h^{-1/2}
   =c'\epsilon_0^2 h^{2\gamma-1}.
$$
This tests the power in (2) even on exact graphs. The scalar
test allows its wave source as in the statement.

**Separate Fourier check.** The proof of (2) uses no angular
decomposition or characteristic flux. To check the cost of an
alternative on the flat plane, take [§8](../publication/sections/operators.tex)
`eq:op-pair` and [§9](../publication/sections/waves.tex)
`eq:wave-rows` at anchor zero. For a cap $\kappa$ of aperture
$\theta$, either sign $\epsilon=\pm1$ has phase
$\epsilon\rho u$ with $u=x\cdot(\epsilon\omega)-t$,
$L'=L=T+N$, $n=b=1$. The scalar row uses
$(2\pi)^{-3/2}\lambda^{-1}\vartheta(\rho/\lambda)f_\epsilon(\rho\omega)
\rho^2\,d\rho\,d\omega$ on $\rho\asymp\lambda$.
One derivative supplies $\mathrm i\epsilon\rho\,du$.
For $k=0,1$ the radial Plancherel cost for the row of order $k$
is bounded by
$$
 C\lambda^{-1}
 \|\rho^{2+k}f_\epsilon(\rho\omega)\|_{L^2_{\rho\asymp\lambda}(d\rho)}
 \le C'\lambda^k\|f_\epsilon(\rho\omega)\|_{L^2(\rho^2d\rho)} .
$$
With a multiplier $Y$ coarea requires
$\sup_{\omega,\tau}\|Y\|_{L^2(\{u=\tau\},nb\,dt\,d\mu_\gamma)}$,
using $dV_{\mathbf g}=nb\,dt\,d\mu_\gamma\,du$ on regular levels.
Minkowski and Cauchy–Schwarz in the cap give cost
$C\lambda^k\theta\|1_\kappa f_\epsilon\|_{L^2_\xi}$ times this
flux for the spacetime $L^2$ norm. Representing $Z$ would require
$Y=(P_iU_1)(P_lU_2)$, while representing either graph factor as
a gradient row would require the other projected graph factor
times $P_j Z$. These are full products for arbitrary entries.
Summing $O(\theta^{-2})$ bounded-overlap caps by the triangle
inequality and Cauchy–Schwarz costs $\theta^{-1}$, removing the
cap gain. Unit $L^2_\xi$ input constant on a smaller cap and
radial band where $\vartheta=1$ gives scalar size
$\asymp\lambda^{1/2}\theta$ and time derivative size
$\asymp\lambda^{3/2}\theta$ at the origin by direct integration.
This flat test supplies no representation of a general graph
entry or sheet estimate. The mixed norms avoid both requirements.

## 4. Boundary

Equations (2)–(4) close the one-graph step. The first separate
comparison obligation is to deduce, for two smooth solutions at
the same plane and with small traces as in §13,
$$
 \sup_{|t|\le1}\|q^{(1)}(t)-q^{(0)}(t)\|_2
 \lesssim\|q^{(1)}(0)-q^{(0)}(0)\|_2 .
$$
This requires controlling the nonlinear remainder along the path.
The negative comparison, tails and completion lie outside this
derivation. An independent referee check of the integrated section
is still needed.
