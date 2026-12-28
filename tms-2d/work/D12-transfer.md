# D12d · Spatial testing and the two time directions

22 December 2026 · [Basic argument](D12-propagation.md) · [Field increments](D11-increments.md)

## 1. Testing one time derivative

We keep D12a (1), (9) and D12b (1). The proof in D12c
is complete independently of this part. We now show that
the comparison error in D12b (3) satisfies
$$
 R_j^\iota\lesssim\eta\mathfrak d_j . \tag{1}
$$
We also give a comparison for which the pure time shift
drops out of the transfer of energy at the midpoint.

The following spatial test will be used at several levels.
Fix $r=2^{-j}$ and $l\ge j$. For a kernel $L(x,y)$ supported
in $|y-x|\le C_0r$ suppose
$$
 |L|\le M r^{-2},\qquad
 |\partial_y L|\le M r^{-2}(\mu_l+\beta(y)),
 \qquad\|\beta\|_{L^2_y}\le C_0 . \tag{2}
$$
Here $M\ge0$, $\beta\ge0$ and $y$ differentiations keep $x$
fixed. Use smooth kernels or compactly supported kernels with
these weak derivatives. Uniformly for $s\in J$,
$$
 \left\|\int L(x,y)\partial_t w(s,y)\,dy\right\|_{L^2_x}
       \lesssim M\mu_l\mathfrak d_l . \tag{3}
$$
The kernel is held fixed during the time differentiation.
It may depend on other times. The positive box
$r^{-2}\mathbf1_{|y-x|\le C_0r}$ acts from $L^2$ to $L^2$
at cost $C$ and from $L^1$ to $L^2$ at cost $C/r$.
The same conclusions hold for profiles decaying like
$(1+|y-x|/r)^{-4}$ in (2) in place of the box.

To prove this, write
$w=A\partial_x q$ using the solved second form and frame,
with $A=A(q,Y_\infty)$ smooth. Use $A_l=A(s_l,Y_l)$ so
$w^{[l]}=A_l\partial_x s_l$ as in D11b.
The low part of (3) follows from D11b (4),
$$
 \|\partial_t w^{[l]}(s)\|_2
     \lesssim\sum_{m\le l}\mu_m b_m\le\mu_l\mathfrak d_l .
$$
For the remainder use
$$
 w-w^{[l]}=(A-A_l)\partial_x s_l+A\partial_x(q-s_l).
$$
The coefficient increment calculation preceding D11b (5)
gives
$$
 \mu_l\|A-A_l\|_2+\|\partial_t(A-A_l)\|_2
       \lesssim\sum_{m>l} b_m .
$$
The time derivative of the first product thus costs at most
$C\mu_l\mathfrak d_l$ in $L^2$ by D11b (5).
Also $\|\partial A\|_2\lesssim E$. Indeed
$\|\partial s_k\|_2\lesssim E$ by the solved equation on the
full graph. D11b (2), with $q_k$ in $L^\infty$, gives
$\|D_k\|_2\lesssim E\sum_{m\le k}\|q_m\|_\infty\lesssim E^2$.
The definition of $D_k$ bounds $\partial Y_k$ in $L^2$
and the limit follows by smooth local convergence.

For the last product put $Q^+=q-s_l$. Its time derivative
in the product rule gives the decomposition
$$
 \partial_t(A\partial_i Q^+)
  =(\partial_t A)\partial_i Q^+-(\partial_i A)\partial_t Q^+
       +\partial_i(A\partial_t Q^+).
$$
The first two terms cost $CE\sum_{m>l}b_m$ in $L^1$.
Integrate the last term by parts against $L$. Its derivative
bound costs $C M(\mu_l+r^{-1})\sum_{m>l}b_m$ by the two
box bounds, using $\beta\partial_t Q^+$ in $L^1$.
This proves (3) since $r^{-1}\le\mu_l$. The argument
includes high inputs returning to a low spatial output.

## 2. The graph kernel and the flat time average

Define $P_r^\psi$ by the spatial convolution in D12b and
$$
 U_j^\iota(t)=\int k(s)P_r^\psi w(t+\iota d s)\,ds,\qquad d=\eta r.
$$
In particular $U_j=P_r^\psi w(t)$. We claim
$$
 \sup_{J^\iota}\|F_j^\iota-U_j^\iota\|_2
                 \lesssim\delta_p\mathfrak d_j,
 \qquad
 \sup_{J^\iota}\|U_j^\iota-U_j\|_2
                 \lesssim\eta\mathfrak d_j . \tag{4}
$$
The last bound follows by integrating (3) with $l=j$ and
the fixed spatial kernel for a time at most $2d$.
For the first bound use $R=(t+\tau,y)$ and form the kernel
difference with respect to $d\tau\,dy$,
$$
 L_\tau=(K_\psi-\alpha K_{\psi_0})\varrho(R)
        -(d r^2)^{-1} k(\iota\tau/d)\psi((y-x)/r).
$$
It acts on $w(t,y)$ at cost $C\delta_p\mathfrak d_j$
after time integration, by D12b (5) and subtraction of
$w(t,x)$. On $w(t+\tau,y)-w(t,y)$ we use (3).
For each admissible $|\tau|\le3d$, $L_\tau$ satisfies
(2) at $l=j$ with $M=C\delta_p/(\eta d)$.

Indeed $\vartheta-h/r=O(\delta_p)$ and the derivative of
this difference in $y$ is $O(\delta_p/r)$.
The time argument of $k$ differs by $O(\delta_p/\eta)$
and its spatial derivative is $O(\delta_p/(\eta r))$,
since the flat time argument is constant in $y$.
Differentiating the difference of the smooth profiles now
costs at most $C\delta_p/(\eta r)$ before the common size
factor. The correction coefficient is bounded by
$CE^2r^{2/3}$, independent of $y$. The density term uses
$\|\partial_x\varrho(t+\tau)\|_2\lesssim (|p|+E)E=\delta_p$
by the formula for $\mathbf g_q$. Divide its absolute
derivative by $\delta_p$ for the $\beta$ in (2) when
$\delta_p>0$. For $\delta_p=0$ the difference is zero.
Apply (3) at each intermediate time with $L_\tau$ fixed.
The two integrations cost
$$
 C\frac{\delta_p}{\eta d}\int_{|\tau|\le3d}
          |\tau|\,r^{-1}\mathfrak d_j\,d\tau
      \lesssim\delta_p\mathfrak d_j .
$$
This proves (4), hence (1). For $|J|<8d$ use (3) for
the Schwartz kernel of $P_j$ to get
$\sup_J\|P_j(w(t)-w(t_0))\|_2\lesssim\eta\mathfrak d_j$.

## 3. Comparison with the flat first order system

For one column of $w$ let
$$
 A(\xi)=\begin{pmatrix}0&\xi^T\\\xi&0_{2\times2}\end{pmatrix},
 \qquad
 \mathcal R=\partial_t w-i A(D_x)w,\qquad D_x=-i\partial_x .
$$
Here $A(\xi)$ is the flat symbol, independent of the
coefficient of §1. We have
$$
 \|\mathcal R\|_{X_{\sigma-1}}\lesssim\delta_p W_\sigma .
 \tag{5}
$$
Indeed take the divergence and the two $0i$ curl equations
from $\mathcal P_e w=\mathcal S$. At $e=I_3$ their time
matrix is $\operatorname{diag}(-1,1,1)$ and the homogeneous
equations give $\partial_t w_0=\partial_i w_i$,
$\partial_t w_i=\partial_i w_0$. At the true frame the
time matrix is uniformly invertible. Thus $\mathcal R$
is a sum of $D^i(e)\partial_i w$ with $D^i(I_3)=0$ and a
bounded matrix times $\mathcal S$.
We have $\|\mathbf D e\|_2\lesssim E^2$ by the bound on
$D_k$ in §1 and the Gram formula of D11b §1. Thus the
source term is a sum of $L^\infty_J L^2_x$ coefficients of
size $O(E^2)$ times entries of the full array $w$.
Also $\|\partial_x D^i(e)\|_2\lesssim\delta_p$ by
$\partial_x e=\mathbf D_x e-\mathbf\Gamma_x e$ and
$\mathbf\Gamma=U_q\otimes\partial q$ in components.

The two product estimates needed here are
$$
 \|a V\|_{X_{\sigma-1}}\lesssim\|a\|_{L^\infty_J L^2_x}
                                     \|V\|_{X_\sigma},
 \qquad
 \|D^i(e)V\|_{X_\sigma}\lesssim\delta_p\|V\|_{X_\sigma}.
 \tag{6}
$$
For the first, $\|P_j(a P_l V)\|_2$ costs at most
$C\min(\mu_j,\mu_l)\|a\|_2\|P_l V\|_2$ by the output
$L^1$ to $L^2$ bound or Bernstein on the input. The
weighted tails are $2^{-(1-\sigma)(j-l)}$ at $j\ge l$
and $2^{-\sigma(l-j)}$ at $j<l$. Sum after the separate
time suprema.

For the second, the coefficient bounds of D11a (5)
for $D^i(e)$ hold with $\delta_p$ in place of $E$.
To check the extra factor, write $e^{(k)}-e^{(k-1)}$
using the transition and the Gram correction.
The transition change contains $U_{s_k}\otimes q_k$.
The Gram correction is quadratic in $q_k$ by D08a (8)
and the smooth inverse square root. At spatial derivative
orders $0\le a\le2$ the factor $U_{s_k}$ costs
$C\mu_k^a(|p|+E)$ and an extra $q_k$ costs
$C\mu_k^a E$ in $L^\infty$. All other smooth factors cost
$C\mu_k^a$. Hence the increment of $D^i(e^{(k)})$ costs
$C\mu_k^a(|p|+E)\|q_k\|_2$ in $L^2$, or the same with
$\|q_k\|_\infty$ in $L^\infty$. Sum as in D11a (5)–(7),
using also $\|D^i(e)\|_\infty\lesssim\delta_p$. This proves
(6). Writing $D^i\partial_i w=\partial_i(D^i w)-(\partial_iD^i)w$
now gives (5), with the full column array on the right.

## 4. Transfer at the midpoint by equality of norms

On $J^\iota$ compare to
$$
 V_j^\iota(t)=P_r^\psi\int k(s)
                       e^{i\iota d s A(D_x)}w(t)\,ds .
$$
The real symmetric symbol has eigenvalues $0,\pm|\xi|$.
The two integrated matrices are diagonal in the same
orthonormal eigenbasis, with conjugate eigenvalues because
$k$ is real. Their action on the same input has equal Euclidean
norms. On the output annulus the real part of every eigenvalue
of the integrated matrix is at least $\cos(1/4)$ since
$2d|\xi|\le4\eta\le1/4$. Plancherel and D12c (1) give
$$
 \|P_j w(t)\|_2\lesssim\|V_j^+(t)\|_2
       =\|V_j^-(t)\|_2\le\|U_j(t)\|_2 . \tag{7}
$$
The comparison matrices can be applied on any slice.
The equality holds even when the vectors differ.

By the flat evolution integral starting at $t$, in either
direction,
$$
 \sup_{J^\iota}\|U_j^\iota-V_j^\iota\|_2
     \le 2d\sup_J\|P_r^\psi\mathcal R(t)\|_2 .
$$
After weighting by $\mu_j^\sigma$ and taking $\ell^2$,
this costs at most $C\eta\|\mathcal R\|_{X_{\sigma-1}}$.
Indeed the symbol on the input block $l$ costs at most
$C2^{-2|j-l|}$ by D12c §1, including the ball.
The additional weight ratio
$2^{(\sigma-1)(j-l)}$ leaves two summable tails.
On the shorter intervals $|J|<8d$ unitarity gives directly
$$
 \sup_J\|P_jw(t)\|_2\le\|P_jw(t_0)\|_2+
                           8d\sup_J\|P_j\mathcal R(t)\|_2 .
$$
This has the same error after summation.

For $8d\le|J|$ use the two currents of D12c §2 with
$V_j^{\iota_0},V_j^{\iota_1}$ in the respective comparisons.
At $t_m$ pass between them by (7). At $t_0$ use the last
inequality of (7) and at the final observation use the first.
Both errors $\|F_j^\iota-V_j^\iota\|_2$ are still charged.
By (4)–(5) their combined weighted cost is at most
$C\delta_p(H_\sigma+\eta W_\sigma)$. Also
$W_\sigma\lesssim H_\sigma$ by D11a §3 applied to
$w=A\partial_x q$. Using D11a for the ball, we obtain
$$
 W_\sigma\lesssim E_{\sigma,0}+\delta_p H_\sigma+
 \sum_{\iota=\pm1}
 \left(\sum_{j\ge1,\ 8\eta r_j\le|J|}
        \mu_j^{2\sigma}(Z_j^\iota)^2\right)^{1/2}. \tag{8}
$$
The term $\eta^\sigma H_\sigma$ in D12c (3) has disappeared.
This argument compares norms at the common time. Equality
of the two averages as vectors would be false.
