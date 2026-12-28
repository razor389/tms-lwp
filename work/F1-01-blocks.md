# F1-01 · A finite frequency consequence and the first F2 error

21 December 2026 · [Weighted current](F1-01.md) · [F0 frame](F0-01.md) · [Next experiment](F2.md)

## What follows by summing absolute errors

Use the hypotheses, $\mathcal G_v$, $p_+$ and positive norms of [F1-01](F1-01.md).
Use the **ambient projection** frame of F0-01 (5)–(6). Put $q=d\phi$.
Take spatial graph-coordinate multipliers $S_j=\rho(2^{-j}D_x)$, $j\ge0$,
with a smooth radial nonincreasing cutoff, one on the unit ball and zero outside
the ball of radius two. Put $S_{-1}=0$, $P_j=S_j-S_{j-1}$, $\mu=2^j$.
Use the same $\rho$ in the frame construction. The unit block includes zero.
Use $\|\cdot\|_2$ for the slice norm, equivalent to
the component norm in $dx$. Let $\vartheta^a$ be dual to $Y_a$.
We consider either of the following decompositions,
$$
U_j=P_j\Theta
\quad\text{or}\quad
U_j=\sum_a (P_j F^a)\otimes\vartheta^a,\qquad F^a=\Theta(\cdot,Y_a).
\tag{B1}
$$
Both sum to $\Theta$. The first gives genuine symmetric Fourier blocks.
The second is annular on the input $F^a$ for $j>0$. Reconstruction by the dual
can change output support and symmetry. Contract the first slot with $L,e_A,K$
**after** forming $U_j$.

For all $\Lambda,\lambda\ge1$ on one slab with one phase,
$$
\begin{aligned}
&\sum_{2^j\le\Lambda}2^{3j/2}
\left(\sup_{t\in I}\|U_j(t)\|_2^2+
 \sup_{\tau\in\mathbb R}\int_{I\times\mathbb R^3} w_\lambda(v-\tau)
               \mathcal G_v(U_j)\,dV_{\mathbf g}\right)\\
&\qquad\lesssim \epsilon^2\left(1+X_I+
  \lambda\|np_+\|_{L^1_I L^\infty_x}
  +\epsilon\sqrt{\Lambda}\int_I B(t)\,dt\right).
\end{aligned}
\tag{B2}
$$
Constants are uniform in the two frequencies and the smooth approximation.
There is no half-wave decomposition. Both temporal signs are included, and
the orientation convention of F1-01 applies. No angular multiplier is used.

## Commuting a scalar one-form

In the first case let $U_\alpha=\Theta_{\alpha\delta}$ for a fixed coordinate
index $\delta$. In the second case let $U=F^a$ for a fixed $a$.
Write $H=\mathbf D^\alpha U_\alpha$, $C=dU$, and set
$$
a^i=2\mathbf g^{0i}/\mathbf g^{00},\qquad
d^{ik}=\mathbf g^{ik}/\mathbf g^{00},\qquad
h=H/\mathbf g^{00}-a^i C_{0i}/2 .
$$
All metric components here belong to the spacetime inverse. Harmonicity
eliminates $\mathbf g^{\alpha\beta}\mathbf\Gamma^\gamma_{\alpha\beta}$.
The equations are
$$
\partial_tU_i=\partial_iU_0+C_{0i},\qquad
\partial_tU_0+a^i\partial_i U_0+d^{ik}\partial_i U_k=h .
$$
Consequently with $[A,P_j]=A P_j-P_j A$,
$$
\begin{aligned}
\mathcal R_j(U)&=[a^i,P_j]\partial_i U_0+[d^{ik},P_j]\partial_i U_k,\\
\mathbf D^\alpha(P_jU)_\alpha
 &=\mathbf g^{00}\big(P_jh+\mathcal R_j(U)\big)+\mathbf g^{0i}P_j C_{0i},
 \qquad d(P_j U)=P_j C .
\end{aligned}
\tag{B3}
$$
The split accounts for the time derivative in the unsolved commutator
$[\mathbf g^{\alpha\beta},P_j]\partial_\alpha U_\beta$.

Throughout, $H^s$ uses graph-coordinate $dx$ at one time. A constant plus an
$H^{7/4}$ coefficient multiplies $H^s$ for $|s|\le7/4$ by the algebra property,
interpolation from $L^2$ and duality. Solving for $\partial_t^2\phi$ as in F0-01
writes $\Theta$ as smooth analytic coefficients of $q$ times $\partial_x q$.
Thus $\|\Theta\|_{H^{3/4}}\lesssim\epsilon$. The proof of F0-01 (3) applies to
the same coefficients, giving $\|S_j\Theta\|_\infty\lesssim 2^{j/2}B$.
Below we also obtain $\|F^a\|_{H^{3/4}}\lesssim\epsilon$.

### Metric commutator

For $A=a^i,d^{ik}$ the nonconstant part starts quadratically in $q$.
Hence $[A]_{C^{0,1/2}}\lesssim\epsilon B$ by summing
$\min(1,2^k|z|)\|P_k q\|_\infty$ for a spatial displacement $z$.
Put $u_k=2^{3k/4}\|P_k U\|_2$. Then
$$
2^{j/4}\|[A,P_j]\partial_i U\|_2
\lesssim\epsilon B\sum_{k\ge0}2^{-|k-j|/4}u_k .
\tag{B4}
$$
For $k\le j+4$ the kernel difference $A(x)-A(x-z)$ gains $2^{-j/2}$
from the half moment of the $P_j$ kernel. The derivative costs $2^k$,
giving $2^{(k-j)/4}u_k$ after weighting. For $k>j+4$,
$P_jP_k=0$ and $P_j((S_{k-3}A)\partial_i P_k U)=0$ by support.
The complementary coefficient has supremum norm at most $C\epsilon B2^{-k/2}$
by convolution differences. This gives $2^{(j-k)/4}u_k$, including output $j=0$.
Young's inequality and bounded overlap now give
$$
\left\|(2^{j/4}\|\mathcal R_j(U)\|_2)_j\right\|_{\ell^2}
\lesssim\epsilon B\|U\|_{H^{3/4}}\lesssim\epsilon^2 B .
\tag{B5}
$$

### Coordinate blocks

For $U=\Theta(\cdot,\partial_\delta)$ the derivative of the coordinate vector
contributes
$$
H=\mathbf g^{\alpha\beta}\mathbf\Gamma^\rho_{\beta\delta}\Theta_{\alpha\rho},
\qquad
C_{\alpha\beta}=\mathbf\Gamma^\rho_{\alpha\delta}\Theta_{\beta\rho}
                  -\mathbf\Gamma^\rho_{\beta\delta}\Theta_{\alpha\rho}.
$$
Here $\mathbf\Gamma^\rho_{\beta\delta}=\sqrt Q(\mathbf g^{-1}q)^\rho\Theta_{\beta\delta}$.
Writing $\Theta_k=P_k\Theta$, $t_k=2^{3k/4}\|\Theta_k\|_2$, component products satisfy
$$
\begin{aligned}
2^{j/4}\|P_j(\Theta\Theta)\|_2
 &\lesssim B\sum_{k\ge\max(0,j-3)}2^{(j-k)/4}t_k,\\
2^{j/4}\|\Theta\Theta_j\|_2
 &\lesssim B\left(t_j+\sum_{k>j}2^{3(j-k)/4}t_k\right).
\end{aligned}
$$
The first line puts the larger block $k$ in $L^2$ and the sum up to $k$
in $L^\infty$. The product can output anywhere below $k+3$.
The second splits at $S_j\Theta$ and uses $\|\Theta_j\|_\infty\lesssim 2^{j/2}B$
on the tail. Thus $\|(h,C)\|_{H^{1/4}}\lesssim\epsilon^2B$ after multiplying
by the $O(q)$ coefficients. Form $G_j^a=U_j(\cdot,Y_a)$ **after** projecting.
Differentiating $Y_a$ in these coordinate products yields
$\partial_\alpha Y_a^\delta=\mathbf D_\alpha Y_a^\delta-
\mathbf\Gamma^\delta_{\alpha\rho}Y_a^\rho$.
The connection term times $\Theta_j$ costs $O(\epsilon^2B)$ in
$\ell^2_j 2^{j/4}L^2_x$ by the second line. The $\mathbf D Y_a$ term costs
$O(\epsilon B^2)$ even with $2^{3j/4}$ by F0-01.

### Blocks in the F0 frame

For $U=F^a$ we have $G_j^a=U_j(\cdot,Y_a)=P_j F^a$. Now all the terms
in (B3) except $\mathcal R_j$ admit the full $3/4$ weight. The needed
refinement of [F0-01](F0-01.md) is
$$
\|Y_a-E_a\|_{H^{7/4}}\lesssim\epsilon^2,\qquad
\|\mathbf D Y_a\|_{H^{5/4}}\lesssim\epsilon B .
\tag{B6}
$$
Here and below these are spatial norms of all graph components, including
$\mathbf D_0 Y_a$. To verify (B6) use $s_j=S_jq$, $q_j=P_jq$ and put
$\|f\|_{X_j^p}=\sum_{m=0}^2 2^{-mj}\|\partial_x^m f\|_p$.
The product rule bounds $X_j^2\times X_j^\infty\to X_j^2$, and likewise
for two $X_j^\infty$ factors. Bernstein and F0-01 (3) give
$$
\|s_j\|_{X_j^\infty}\lesssim\epsilon,\quad
\|\partial_\beta s_j\|_{X_j^\infty}\lesssim 2^{j/2}B,\quad
\|q_j\|_{X_j^2}\lesssim\|q_j\|_2 .
$$
At step $k\le j$ the factor in F0-01 (5) is $I+D_k$ with
$D_k=-U(s_k)\otimes q_k$ in that note's notation for the raised slope.
The chain rule gives $\|D_k\|_{X_j^\infty}\lesssim\epsilon\|q_k\|_\infty$,
$\|\partial_\beta D_k\|_{X_j^\infty}\lesssim\epsilon 2^{k/2}B$.
Iterate with factor $1+C\epsilon\|q_k\|_\infty$ on the preceding norm
and sum the differentiated terms geometrically. This yields
$\|Y^{(j)}\|_{X_j^\infty}\lesssim 1$,
$\|\partial_\beta Y^{(j)}\|_{X_j^\infty}\lesssim\epsilon 2^{j/2}B$.

Let $\Delta_j$ denote the difference between consecutive iterates, and
use $V_j,\Pi_j,\nu_j,A_j$ from F0-01 (5)–(6).
We have $\|A_{j-1}\|_{X_j^\infty}\lesssim 2^{j/2}B$ from the projected
derivative formula. In $\Delta_j A$ use
$(\Pi_j-I)A_{j-1}=(\Pi_j-\Pi_{j-1})A_{j-1}$ and
$\Pi_j\nu_{j-1}=(\Pi_j-\Pi_{j-1})\nu_{j-1}$. Each difference of projections
is $q_j$ times a bounded $X_j^\infty$ coefficient by the integral mean value
formula. The last scalar factor $\bar m(V_{j-1},\nu_j)$ also contains $q_j$.
Therefore
$$
\|\Delta_j Y\|_{X_j^2}\lesssim\epsilon\|q_j\|_2,\qquad
\|\Delta_j A\|_{X_j^2}\lesssim 2^{j/2}B\|q_j\|_2 .
$$
For either increment the output $P_k$ costs at most
$C\min(1,2^{-2(k-j)})$ times the displayed norm, by two spatial derivatives
for $k>j$. After weighting at $s=7/4$ and $5/4$, respectively, the resulting
kernel $2^{s(k-j)}\min(1,2^{-2(k-j)})$ is summable on both sides.
Apply it to $2^{7j/4}\|q_j\|_2$ in $\ell^2$ and take the horizontal part
of $A$ in the limit. This proves (B6).

It follows that $\|F^a\|_{H^{3/4}}\lesssim\epsilon$. For $D=\mathbf D Y_a$,
$$
\|\Theta D\|_{H^{3/4}}
\lesssim \|D\|_\infty\|\Theta\|_{H^{3/4}}+B\|D\|_{H^{5/4}}
\lesssim \epsilon B^2 .
$$
For the larger input at $k$, group $\Theta_k S_k D$ and
$(S_{k-1}\Theta)P_kD$ separately. The latter uses
$\|S_{k-1}\Theta\|_\infty\lesssim2^{k/2}B$. Outputs $j\le k+3$ carry
the summable factor $2^{3(j-k)/4}$. By (3) of F1-01 and the metric multiplier
bound, $\|(h,C)\|_{H^{3/4}}\lesssim\epsilon B^2$.

## From the sources to (B2)

For either choice, let $M_j=\|U_j(t)\|_2$ and let $J_j$ be the current
formed from $G_j^a$ and $Y_0$ as in [F1-01, (3)](F1-01.md).
At every time $\|(2^{3j/4} M_j)_j\|_{\ell^2}\lesssim\epsilon$ by bounded
overlap on the projected inputs and the bounded dual frame.
The estimates above split all components of $\operatorname{div}G_j^a,dG_j^a$
into two families $R_j,D_j'$ satisfying
$$
\|(2^{j/4}\|R_j\|_2)_j\|_{\ell^2}\lesssim\epsilon^2 B,\qquad
\|(2^{3j/4}\|D_j'\|_2)_j\|_{\ell^2}\lesssim\epsilon B^2 .
$$
In the second decomposition $R_j$ consists solely of
$\mathbf g^{00}\mathcal R_j(F^a)$. All estimates hold almost everywhere in time.
Indeed the solved system puts $\partial_t U\in L^1_I H^{-1/4}_x$,
so each finite $P_j U$ is absolutely continuous into $L^2_x$.
The current identities hold locally by spatial smoothing and the product rule
(or by time regularization on compact sets). The spatial cutoff in F1-01
then passes by the slice bounds.

At fixed time (3) of F1-01 and Cauchy–Schwarz give
$$
\begin{aligned}
\sum_{2^j\le\Lambda}2^{3j/2}\|\mathbf D_\alpha J_j^\alpha\|_{L^1(d\mu_g)}
&\lesssim\sum_{2^j\le\Lambda}2^{3j/2} M_j
 \left(B^2 M_j+\|D_j'\|_2+\|R_j\|_2\right)\\
&\lesssim \epsilon^2 B^2+\epsilon^3\sqrt{\Lambda}\,B .
\end{aligned}
\tag{B7}
$$
For each $j$ separately bound the energy supremum by its value at $t_0$
plus the integral of the absolute divergence. For the weighted term apply
(4) of F1-01 at each $j$, drop the final energy and use $0\le W\le\pi/2$.
The right side is independent of the label after bounding the defect by
$\lambda\int_I\|np_+(t)\|_\infty M_j(t)^2dt$. Take the supremum in $\tau$
at each $j$ and then sum. The common initial energies cost $O(\epsilon^2)$
and (B7) is summed **inside** the time integral. This proves (B2) without
interchanging a supremum and a square sum.

Neither $W$ nor the phase directions were commuted through $P_j$.
This proof treats $\mu\ll\lambda$, $\mu\simeq\lambda$ and $\mu\gg\lambda$
together. Moving $W$ through a projection would only give the elementary
$L^2$ operator bound $C\min(1,\lambda/\mu)$ by boundedness and the kernel
first moment, using $|\partial_x v|\lesssim1$.

### Range and application

For bounded $X_I$ and $\lambda\|np_+\|_{L^1_I L^\infty_x}$ the estimate is
uniform when $\epsilon\sqrt{\Lambda}\int_I B\lesssim1$. A sufficient test is
$\epsilon^2\Lambda |I|X_I\lesssim1$. In particular when
$|I|,X_I\lesssim\lambda^{-1/3}$ this covers $\Lambda\lesssim\lambda^{2/3}$
on the slab. These are explicit hypotheses, with no assertion of a phase
construction. Splitting a longer interval to control just the last term
of (B2) takes at most $1+C\epsilon\sqrt{\Lambda}\int B$ intervals by
subdivision in the $B\,dt$ measure. Summation repeats the initial energies.

For genuine symmetric blocks put $\Theta_{\le\Lambda}=\sum_{2^j\le\Lambda}P_j\Theta$.
In the uniform range above, for $X,Y\in\{L,e_1,e_2,K\}$ one obtains
$$
\sup_\tau
\|\Theta_{\le\Lambda}(X,\cdot)\otimes\Theta_{\le\Lambda}(Y,\cdot)
\|_{L^2(w_\lambda(v-\tau)dV_{\mathbf g})}\lesssim\epsilon^2 .
$$
Indeed Bernstein bounds the lower block $j$ in $L^\infty_{t,x}$ by
$C2^{3j/4}b_j$ with $b_j=2^{3j/4}\sup_t\|\Theta_j(t)\|_2$.
The higher block $k$ in the weighted norm costs $2^{-3k/4}c_k$, where
$c_k^2$ is its weighted summand in (B2). Both sequences have $\ell^2$
norm $O(\epsilon)$, so sum $2^{-3(k-j)/4}b_j c_k$ and reverse the ordering.
This controls the corresponding quadratic Gauss expression on the truncated
tensor. It neither bounds the omitted high frequencies nor identifies that
quadratic expression with $P_{\le\Lambda}\mathbf R$ or the curvature of a
smoothed graph.

## First unsummed term and a failed estimate

Use the second decomposition in (B1). By (B3), (B6) and (3)–(4) of F1-01
the only contribution to the **weighted** inequality still costing
$\sqrt{\Lambda}$ is the following signed integral with the same $\tau$ for all $j$,
$$
\mathcal C_{\Lambda,\tau}
=-\sum_{2^j\le\Lambda}\sum_a 2^{3j/2}
\int W_\lambda(v-\tau)\,\mathbf g^{00}\,
  (P_j F^a)(Y_0)\,\mathcal R_j(F^a)\,dV_{\mathbf g}.
\tag{B8}
$$
The minus sign comes from the divergence of $J_j$.
For the common-label flux one only needs an upper bound, with a sufficiently
small multiple of that flux absorbable. A cancellation between blocks with
a common label would not automatically give the stronger order in (B2).

**Slice obstruction.** One cannot replace (B5) by an absolute
$\ell^2_j 2^{3j/4} L^2_x$ bound of size $C\epsilon B^2$ using the slice
norms and graph equation alone. The following test concerns Cauchy jets.
It imposes no common lifespan claim. Use the standard coordinate seeds.
At $t=0$ take
$$
\phi=0,\qquad \partial_t\phi=f_M(x)
=\delta\left(\chi(x)+M^{-1/4}a(Mx)\right),\qquad M=2^j\to\infty .
$$
Here $\chi$ is smooth compactly supported and one near zero,
$0\ne a\in C_c^\infty(\mathbb R^3)$ is real, and $\delta>0$ is fixed and small.
Rescaling gives $\|q\|_{H^{7/4}}\lesssim\delta$ and
$B\lesssim\delta M^{1/4}$ by dyadic scaling. Write $f=f_M$. Then $Q=1-f^2$
is bounded below, the equation gives $\partial_t^2\phi=0$, and the only
nonzero entries of $\Theta$ are $\Theta_{0i}=\Theta_{i0}=\partial_i f/\sqrt Q$.
Since $a^i=0$ and $d^{ik}=-Q\delta^{ik}$, for $U=\Theta(\cdot,\partial_t)$,
$$
\mathcal R_j(U)=[f^2,P_j]\operatorname{div}_x(\partial_x f/\sqrt Q).
$$
The same formula for $F^0$ inserts a coefficient $m_f$ inside the divergence,
since (5) of F0-01 gives $Y_0=m_f\partial_t$, $Y_i=\partial_i$ on this slice.
In fact $m_f=1+O(\delta^2)$ and
$\|m_f-m_{\delta\chi}\|_\infty\lesssim\delta^2 M^{-1/4}$.
To see this, $\sum_k\|P_k(a(M\cdot))\|_\infty\lesssim\|\widehat a\|_1$
by bounded overlap. Subtract the products in (5) one factor at a time,
using the Lipschitz bound for the raised slope and $\sum_k\|P_k f\|_\infty
\lesssim\delta$.

Let $P$ have symbol $\rho(\xi)-\rho(2\xi)$. Locally uniformly in $y$,
$$
\frac{\mathcal R_j(F^0)(y/M)}{\delta^3 M^{3/2}}
\longrightarrow
\frac{2m_{\delta\chi}(0)}{\sqrt{1-\delta^2}}\,[a,P]\Delta a(y).
\tag{B9}
$$
Indeed for the kernel $K_j$ of $P_j$ write $[f^2,P_j]\operatorname{div}_x A$
as the integral against $A(z)=m_f(z)\partial_x f(z)/\sqrt{Q(z)}$ of
$$
\nabla K_j(x-z)(f(x)^2-f(z)^2)+K_j(x-z)\nabla f^2(z).
$$
This moves derivatives off $m_f$. The distant $\nabla\chi$ contribution
decays faster than any power by the Schwartz tails. At $z=w/M$ on the
fixed support of $\nabla a$, the difference of squares has leading term
$2\delta^2 M^{-1/4}(a(y)-a(w))$, the derivative contributes $M$, and
$\partial_x f(z)=\delta M^{3/4}\nabla a(w)$. This proves (B9).
The coordinate version replaces $m_{\delta\chi}(0)$ by one.
The limit is nonzero since, for unitary Fourier normalization,
$$
\int [a,P]\Delta a\,dy
=-\int|\xi|^2(\rho(\xi)-\rho(2\xi))|\widehat a(\xi)|^2\,d\xi<0 .
$$
Here $P$ kills the zero frequency and $\widehat a$ cannot vanish on the
whole open annulus. Thus $M^{3/4}\|\mathcal R_j(F^0)\|_2\gtrsim\delta^3 M^{3/4}$,
whereas $\epsilon B^2\lesssim\delta^3 M^{1/2}$ for a slice budget
$\epsilon\simeq\delta$.

On these jets the integrand of (B8) vanishes on the slice.
For the temporal seed $(P_jF^0)(Y_0)=0$. For a spatial seed $F^i_k=0$
for all spatial $k$, hence $\mathcal R_j(F^i)=0$. The test defeats a
separate norm estimate and leaves the signed spacetime question open.

**Review.** The energy derivation and independent referee checked the solved
system, both product estimates, the frame increment argument, frequency sums
and order of suprema. The referee supplied the temporal-slope test and checked
its extension to the ambient frame. Continue with [F2](F2.md).
