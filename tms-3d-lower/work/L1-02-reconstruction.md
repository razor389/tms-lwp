# L1.02 · Spatial commutators and reconstruction

24 December 2026 · [Card](L1.md) · [Conventions](../notes/notation.md)
· [L0](L0-04-result.md) · [Current](L1-01-current.md)

## Result on the given graph

Both (L1.2) and (L1.3) hold. The unprojected slope mass suffices
for the ball. One can also integrate the inverse map directly and
remove the exponential from (L1.3) on $|J|\le1$. For the three
geometric maps below the right side of (L1.2) gains a factor
$|p|+E$. No assumption on $\mathcal I(J)$ is needed.

Use the slice-preserving chart $y=C_p X$ of the conventions,
renamed $(t,x)$, with $|p|\le A_1$, $Q_p\ge q_1>0$. Let
$q=dF\in C(J,H^\infty(\mathbb R^3))$ come from a smooth exact
minimal graph on a closed interval $0<|J|\le1$. Set
$$
 E_t=\|q(t)\|_{H^{1+\gamma}},\qquad E=\sup_J E_t\le\varepsilon,
 \qquad 2/3\le\gamma\le3/4,\qquad \delta=\gamma-1/2.
$$
Use positive component norms in $dx$, all four columns of the L0
frame, and inward limits at either time face. Constants and the
smallness threshold are uniform in this range of $\gamma$, the
plane family, intervals, frequency levels, truncations and higher
graph norms. They may depend on $A_1,q_1$, the fixed multiplier
profiles and uniform smooth bounds for the maps. The estimates
apply to every smooth exact approximant under these hypotheses.

The spatial operators are $\mathsf S_l=\chi(D_x/\mu_l)$,
$D_x=-i\partial_x$, $\mu_l=2^l$, $P_l=\mathsf S_l-\mathsf S_{l-1}$,
$\mathsf S_{-1}=0$ as in the conventions. Multiplication is pointwise.
There is no paradifferential replacement of the graph equation.

## Exact maps

Write $R_{\alpha\beta}=\partial_\alpha q_\beta$. With $q_{\rm t}$
and $q_{{\rm sp},i}$ denoting entries of the slope, its spatial rows
are $\partial_i q$ and its full time row is
$$
 R_{0i}=\partial_i q_{\rm t},\qquad
 R_{00}=-\frac{2H_q^{0i}\partial_i q_{\rm t}
               +H_q^{ij}\partial_i q_{{\rm sp},j}}{H_q^{00}} .
 \tag{B1}
$$
This uses $dq=0$ and $H_q^{\alpha\beta}R_{\alpha\beta}=0$.
Here $H_v=\mathbf g_v^{-1}$,
$\mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v$,
$\ell=C_p^{-T}p$. Thus the mixed terms and the time tilt remain
in the formula. L0 gives $-H_q^{00}\simeq1$ and $Q(p+C_p^Tq)\ge Q_p/2$.
With $a_v=Q(p+C_p^Tv)^{-1/2}$ and $\vartheta=e^{-1}$, define
$$
 \begin{aligned}
 w&=\mathsf F(q,e)\partial_x q=a_q e^T R e,\\
 \Theta&=\mathsf T(q,e)w=\vartheta^T w\vartheta,\\
 \partial q&=\mathsf G(q,e)w=a_q^{-1}\vartheta^T w\vartheta .
 \end{aligned} \tag{B2}
$$
The first map uses (B1) only for the exact graph. No cutoff slope
is assumed to satisfy a solved evolution.

## Coefficients from the actual frame

For a fixed smooth matrix $A(q,e)$ with bounded derivatives near
$(0,I_4)$ set $A_*=A(0,I_4)$. Use $D_A(t)=1$ in general and
$D_A(t)=|p|+E_t$ for (B2), $e$, $e^{-1}$ and
$\varrho_q=Q_p^{-1/2}/a_q$. Write $D_A$ for the corresponding
constant with $E$ in place of $E_t$. We prove
$$
 \|A-A_*\|_{H^{1+\gamma}}+\|A-A_*\|_\infty+[A]_{C^\delta_x}
       \lesssim D_A(t) E_t,\qquad
 \|P_j(A-A_*)\|_2\lesssim D_A(t) E_t\,\mu_j^{-1-\gamma}.
 \tag{B3}
$$

On this slice put $q_l=P_l q$, $s_l=\mathsf S_l q$,
$d_l=\|q_l\|_\infty$, $f_l=\mu_l^{1+\gamma}\|q_l\|_2$.
Finite overlap and three-dimensional Bernstein give
$\|f\|_{\ell^2}\lesssim E_t$, $d_l\lesssim\mu_l^{-\delta} f_l$,
$\sum d_l\lesssim E_t$. Use the scaled spatial norm
$$
 |V|_{l,r}=\sum_{|\nu|\le2}\mu_l^{-|\nu|}
                  \|\partial_x^\nu V\|_r/\nu! .
$$
The product rule gives the product bound with one factor in
$|\,\cdot\,|_{l,r}$ and the rest in $|\,\cdot\,|_{l,\infty}$
using submultiplicative matrix norms. For $i\le l$ we have
$|q_i|_{l,\infty}\lesssim d_i$ and $|s_i|_{l,\infty}\lesssim E_t$.

By [L0 geometry, (G6)–(G10)](L0-01-geometry.md) start at
$s_{-1}=0$, $Y_{-1}=I_4$ and use
$$
 \begin{aligned}
 Y_i&=(I_4-U_{s_i}\otimes q_i)Y_{i-1},\qquad U_v=H_v(\ell+v),\\
 e^{(i)}&=\mathcal C(s_i,Y_i),\qquad
 \mathcal C(v,Y)=Y(m^{-1}Y^T\mathbf g_vY)^{-1/2}.
 \end{aligned}
$$
The inverse square root uses the smooth branch near $I_4$.
Since $|\ell|\lesssim |p|$, we have
$|U_{s_i}|_{l,\infty}\lesssim |p|+E_t$ by the chain rule.
Thus the transition product is bounded by
$\exp(C(|p|+E_t)\sum d_i)$ in the scaled norm and
$|Y_i-I_4|_{l,\infty}\lesssim (|p|+E_t)E_t$ by telescoping.

Write $Z_i=(s_i,Y_i)$, $\Psi(v,Y)=A(v,\mathcal C(v,Y))$
and $A_i=\Psi(Z_i)$. For rows $h$ put
$\mathsf R_l h=(h,-U_{s_l}\otimes(hY_{l-1}))$.
Then $\Delta Z_l=Z_l-Z_{l-1}=\mathsf R_l q_l$ and
$$
 A_l-A_{l-1}=M_l q_l,\qquad
 M_l=\int_0^1 d\Psi_{Z_{l-1}+\tau\Delta Z_l}\,\mathsf R_l\,d\tau .
$$
The segments stay in a fixed smoothness neighborhood.
We have $|M_l|_{l,\infty}\lesssim D_A(t)$. For the refined bound,
the $Y$ derivative is paired with $U_{s_l}$. At fixed $Y$,
the $v$ derivative passes through $\mathbf g_v,H_v,a_v$, also in
(B1). Their first derivatives are $O(|p|+E_t)$ for $|v|\lesssim E_t$
by differentiation of the metric, its inverse and
$d\log a_v[h]=-h(U_v)$. The last identity follows from
$|\det\mathbf g_v|=Q(p+C_p^Tv)/Q_p$. Every positive spatial
derivative on $M_l$ retains a differentiated argument with scaled
size $O(E_t)$. Spatial Bernstein therefore gives
$$
 |A_l-A_{l-1}|_{l,r}\lesssim D_A(t)\|q_l\|_r,\qquad r=2,\infty.
 \tag{B4}
$$

For $j\le l$ use the value in (B4), including the ball. For
$j>l$ invert the spatial Laplacian on the output annulus. Thus
$$
 \mu_j^{1+\gamma}\|P_j(A-A_*)\|_2
 \lesssim D_A(t)\sum_{l\ge0}
 \min\big(2^{(1+\gamma)(j-l)},2^{-(1-\gamma)(j-l)}\big) f_l .
$$
The kernel is uniformly in $\ell^1$. Young's inequality, Plancherel
and finite overlap prove the Sobolev and block bounds. The limit
is $A(q,e)$ by L0 and absolute summation of (B4). For the spatial
difference sum
$C D_A(t)E_t\sum_l \min(1,\mu_l|z|)\mu_l^{-\delta}$
by (B4), splitting at $\mu_l|z|=1$. This is at most
$C D_A(t) E_t |z|^\delta$, uniformly for $1/6\le\delta\le1/4$.
Summing the values gives the supremum bound. This proves (B3)
without assuming Fourier support for nonlinear increments.

## The commutator sum

Write $v_k=P_k v$ and $[P_j,A]v=P_j(Av)-A P_jv$. At each time
$$
 \|[P_j,A]v_k\|_2\lesssim D_A(t)E_t\|v_k\|_2
 \begin{cases}
 \mu_j^{-1-\gamma}\mu_k^{3/2} & k\le j-4,\\
 \mu_j^{-\delta} & |k-j|\le3,\\
 \mu_j^{3/2}\mu_k^{-1-\gamma} & k\ge j+4 .
 \end{cases} \tag{B5}
$$
In the middle range the convolution kernel $K_j(z)$ multiplies
$(A(x-z)-A(x))v_k(x-z)$. Use (B3) and
$\int |K_j(z)||z|^\delta\,dz\lesssim\mu_j^{-\delta}$,
including $K_0$. In either separated range $P_j v_k=0$.
With $h=\max(j,k)$, subtraction of input and output frequencies
forces the coefficient frequency into
$[3\mu_h/8,17\mu_h/8]$ in modulus. Indeed the larger frequency
is in $[\mu_h/2,2\mu_h]$ and the smaller is at most $\mu_h/8$,
also if it lies in the ball. Only $P_m(A-A_*)$ with $|m-h|\le2$
occur. For $k\le j-4$ combine (B3) with
$\|v_k\|_\infty\lesssim\mu_k^{3/2}\|v_k\|_2$.
For $k\ge j+4$ the product is bounded in $L^1$ by the two
$L^2$ norms. The output kernel costs $\|K_j\|_2\lesssim\mu_j^{3/2}$.
In particular two high inputs returning to $j=0$ cost
$C D_A(t)E_t\mu_k^{-1-\gamma}\|v_k\|_2$.

Take suprema first at fixed $j,k$. After weighting by
$\mu_j^{\gamma+\delta}$ and extracting
$\mu_k^\gamma\sup_J\|v_k\|_2$, the respective kernels are bounded by
$$
 C\,2^{-(3/2-\gamma)(j-k)},\qquad C,\qquad
 C\,2^{-(1+2\gamma)(k-j)}
$$
on the three indicated ranges. Both tails are uniformly summable.
Zero extension and discrete Young give
$$
 \left\|\left(\mu_j^{\gamma+\delta}
             \sup_J\|[P_j,A]v\|_2\right)_{j\ge0}\right\|_{\ell^2}
       \lesssim D_A E\,\|v\|_{X_\gamma(J)} . \tag{B6}
$$
The input series converges uniformly in $L^2$ by Cauchy–Schwarz
with $(\mu_k^{-\gamma})_k$. At one fixed time omit the suprema,
replace $D_A E$ by $D_A(t) E_t$ and use
$\|v(t)\|_{H^\gamma}$ on the right. Indeed the multipliers have
finite overlap and sum to one, giving both sides of the norm
equivalence by Plancherel. This proves (L1.2).

Adding $(A-A_*)P_jv$ to the commutator and using (B3) gives
$$
 \|(A-A_*)v\|_{X_\gamma}\lesssim D_A E\,\|v\|_{X_\gamma}.
 \tag{B7}
$$
The corresponding single-slice estimate holds as well. Multiplication
by $A$ costs $C$ in either norm when $A_*$ is uniformly bounded.

## Reconstruction and the ball

Let $E_{\gamma,0}=\|q(t_0)\|_{H^{1+\gamma}}$ for either face.
The first map in (B2) and (B7) give
$\|w(t_0)\|_{H^\gamma}\lesssim E_{\gamma,0}$. The other two give
$$
 \|\Theta\|_{X_\gamma}+\|\partial q\|_{X_\gamma}
     \lesssim W_\gamma:=\|w\|_{X_\gamma}.
$$
The derivative here includes $\partial_t$. In particular
$\partial_t q_l=P_l\partial_t q$ also at both faces. For
$l\ge1$, $\mu_l\|q_l\|_2\le2\|\partial_x q_l\|_2$ by support.
Consequently, with the separate suprema retained,
$$
 \begin{aligned}
 b_l&=\mu_l\sup_J\|q_l\|_2+\sum_{\alpha=0}^3\sup_J\|\partial_\alpha q_l\|_2,\\
 H_\gamma=\|(\mu_l^\gamma b_l)_l\|_{\ell^2}
 &\lesssim \sup_J\|P_0 q\|_2+\|\partial q\|_{X_\gamma}.
 \end{aligned}
$$
For the undifferentiated ball $\mathcal Lq=0$ and [L1.A,
(C5)](L1-01-current.md) gives
$\sup_J\|P_0 q\|_2\lesssim e^{C\mathcal I(J)}\|q(t_0)\|_2$,
enough for (L1.3). In fact by (B2) as in (C11) there,
$$
 \sup_J\|P_0 q\|_2\le\|P_0 q(t_0)\|_2
          + |J|\sup_J\|P_0\partial_t q\|_2
       \lesssim E_{\gamma,0}+|J|W_\gamma .
$$
This proves even without the current
$$
 H_\gamma+\|\Theta\|_{X_\gamma}
 \lesssim E_{\gamma,0}+W_\gamma . \tag{B8}
$$
In the other direction (B1), (B2), spatial Bernstein and (B7)
give $W_\gamma+H_\gamma\lesssim\|q\|_{X_{1+\gamma}}$.
No exchange of $\sup_J$ with the square sum was used. In particular
[L0, (9)](L0-04-result.md) concerns integrated source differences
and gives no such exchange. The global estimate for $W_\gamma$
in the [handoff](L1.md) remains open here.

## Addendum I · Spatial tests and short intervals

Set $\delta_p=E(|p|+E)$ and
$D_j=\sum_{l\ge0}\min(1,\mu_l/\mu_j)b_l$. By [L0, (8)](L0-04-result.md)
with $\theta=1$, $\|(\mu_j^\gamma D_j)_j\|_{\ell^2}\lesssim H_\gamma$.
Keep the $b_l$ on $J$ throughout. For any $s,t\in J$ write $I$
for the closed interval they span. We claim
$$
 \left|\|P_jw(t)\|_2-\|P_jw(s)\|_2\right|
 \lesssim \big(\delta_p+\mathcal I(I)
                      +\delta_p|I|\mu_j^{1-\delta}\big)D_j .
 \tag{B9}
$$
The last cost is $O(\delta_p D_j)$ up to $|I|\le\mu_j^{-1+\delta}$.

### The full connection

Spatial Bernstein gives $\|\partial_x q_l\|_3\lesssim
\mu_l^{-\delta} f_l$. By summation, (B1) and boundedness of
$\mathsf S_l$ on $L^3$, $\|\partial q\|_3+\sup_l\|\partial s_l\|_3
\lesssim E_t$ including time. In [L0, (6)](L0-04-result.md)
each inhomogeneous term in $\mathbf D^{s_l}_\alpha Y_l$ costs
$C d_l E_t$ in $L^3$ for every $\alpha$, since the other factor
is $\partial_\alpha s_l$ or $\partial_\alpha s_{l-1}$.
The transition products are bounded. Summation, the Gram
derivative [L0 geometry, (G9)](L0-01-geometry.md) and convergence
give $\|\mathbf D e\|_3\lesssim E_t^2$. Thus
$$
 \partial_\alpha e=\mathbf D_\alpha e
           -(U_q\otimes\partial_\alpha q)e,\qquad
 \|\partial e\|_3+\|\partial\varrho_q\|_3+\|\partial\mathsf F\|_3
       \lesssim \delta_p .
 \tag{B10}
$$
Here $d\log\varrho_v[h]=h(U_v)$, and the derivative of $\mathsf F$
at fixed frame has size $O(|p|+E)$ by (B1). All four rows of
(B10) use the full connection. The deformation tensor in the
multiplier term [L1.A, (C1)](L1-01-current.md) only sees its
symmetric part after lowering the vector index. It would leave
the skew part and other columns in (B10) uncontrolled.

### A fixed spatial kernel

For $r=\mu_j^{-1}$ let $H_r(z)=r^{-3}(1+|z|/r)^{-6}$.
At any time freeze a smooth kernel $\mathcal K$ acting in $dy$ on
the slice such that, for $\beta\ge0$ and $\|\beta\|_3\le1$,
$$
 |\mathcal K(x,y)|\le M H_r(x-y),\qquad
 |\partial_y\mathcal K(x,y)|
       \le M H_r(x-y)(r^{-1}+\beta(y)).
$$
For $C$ a smooth matrix on the graph with
$d_C=\|C\|_\infty+\|\partial C\|_3<\infty$ on this slice,
$$
 \|\mathcal K\partial_\alpha(C\partial_i q)\|_2
       \lesssim M d_C\,\mu_j D_j,\qquad 0\le\alpha\le3 .
 \tag{B11}
$$
Indeed for input $l$ expand
$(\partial_\alpha C)\partial_i q_l+C\partial_i\partial_\alpha q_l$.
When $l\le j$, use
$\|\partial_i q_l\|_6+\|\partial_i\partial_\alpha q_l\|_2
\lesssim\mu_l b_l$ and $\|H_r\|_1\lesssim1$.
When $l>j$, integrate only $\partial_i$ in the second term by
parts, obtaining
$$
 \int\!\left(\mathcal K(\partial_\alpha C)\partial_i q_l
   -\mathcal K(\partial_i C)\partial_\alpha q_l
   -(\partial_{y^i}\mathcal K)C\partial_\alpha q_l\right)\,dy .
$$
The $r^{-1}$ part costs $CMd_C\mu_j b_l$ using $\|H_r\|_1$.
For $\partial C$ or $\beta C$ use $L^3\cdot L^2\subset L^{6/5}$
and $\|H_r\|_{3/2}\lesssim\mu_j$ for the same cost. The integration
by parts follows first with a spatial cutoff, whose derivative costs
$O(R^{-1})$ in the $L^1$ kernel bound at cutoff radius $R$.
Summation uses $\mu_j D_j=\sum_l\min(\mu_l,\mu_j)b_l$.
This includes the output ball. In the time row it is
$\partial_t q_l=P_l\partial_t q$ throughout. No time derivative
is transferred to a kernel.

Two useful tests follow. On columns use the skew-adjoint flat
operator
$$
 (\mathcal D z)_0=\sum_i\partial_i z_i,\qquad
 (\mathcal D z)_i=\partial_i z_0,\qquad
 \mathcal D=\mathrm i
 \begin{pmatrix}0&D_x^T\\D_x&0_{3\times3}\end{pmatrix}.
$$
Then
$$
 \|\mathcal K\partial_\alpha w\|_2\lesssim M\mu_j D_j,\qquad
 \|\mathcal K(\partial_t-\mathcal D)w\|_2
        \lesssim M\delta_p\mu_j D_j . \tag{B12}
$$
For the first apply (B11) to (B2). For the second put
$w_*=\mathsf F(0,I_4)\partial_x q$. The difference uses (B11)
with $d_C\lesssim\delta_p$ by (B3), (B10). In $w_*/a_0$,
$a_0=Q_p^{-1/2}$, only $R_{00}$ changes from (B1), becoming
$\sum_i\partial_i q_{{\rm sp},i}$. Thus the only possibly nonzero
entries of $(\partial_t-\mathcal D)w_*/a_0$ are $0i,i0$, both
$$
 \partial_i\left(\partial_t q_{\rm t}
                       -\sum_h\partial_h q_{{\rm sp},h}\right).
$$
This uses $dq=0$ in the time and spatial rows. The parentheses
are a coefficient difference from (B1) times $\partial_x q$ with
$d_C\lesssim\delta_p$ by the same metric derivative bounds.
This proves (B12) on the original equation.

### Commuted scalar entries and the current

For each $c$ we have the identity
$$
 [e_c,P_j]w(t,x)=\sum_{\alpha=0}^3
   \int (e_c^\alpha(t,x)-e_c^\alpha(t,y))
                      K_j(x-y)\partial_\alpha w(t,y)\,dy .
$$
This uses time independence of $P_j$. Each difference kernel
satisfies (B11) with $M=C\delta_p r^\delta$. Indeed (B3) and
Schwartz decay give the size and the term with derivative on
$K_j$. For the derivative on the coefficient use
$$
 \|\partial_x\mathsf S_j e\|_\infty\lesssim\delta_p r^{-1+\delta},
 \qquad \|\partial_x(e-\mathsf S_j e)\|_3
                      \lesssim\delta_p r^\delta .
$$
Apply Bernstein to $P_m(e-I_4)$ from (B3), summing
$\mu_m^{1-\delta}$ for $m\le j$ and $\mu_m^{-\delta}$ for $m>j$.
Divide the absolute high derivative by $C\delta_p r^\delta$ for
$\beta$. The zero case is immediate. With (B12) this yields
$$
 \|[e_c,P_j]w\|_2\lesssim\delta_p\mu_j^{1-\delta}D_j .
 \tag{B13}
$$

Fix a column $b$ and write $V_{ab}=P_jw_{ab}$,
$G_b=V_{ab}\vartheta^a$ in the coframe. For the scalar entries,
$$
 \begin{aligned}
 m^{ca}e_c V_{ab}
   &=P_j(m^{ca}e_c w_{ab})+m^{ca}[e_c,P_j]w_{ab},\\
 e_c V_{ab}-e_a V_{cb}
   &=P_j(e_c w_{ab}-e_a w_{cb})
       +[e_c,P_j]w_{ab}-[e_a,P_j]w_{cb}.
 \end{aligned}
$$
By [L0, (1)](L0-04-result.md) the projected scalar source is
bounded in $L^2$ by $C B^2D_j$, using
$\min(1,\mu_l/\mu_j)$ on increment $l$ by the value or one
spatial derivative. The same argument for the field by
[L0 energy, (E1)](L0-02-energy.md) gives $\|V\|_2\lesssim D_j$.
The coordinate divergence and curl subtract respectively
$m^{ca}G_b(\mathbf D_{e_c}e_a)$ and $G_b([e_c,e_a])$
from these two displays in frame components. By L0 the subtractions
cost $CB^2 D_j$. Therefore
$$
 \sum_b\|\mathcal LG_b\|_2
        \lesssim (B^2+\delta_p\mu_j^{1-\delta})D_j .
$$
Use the current $-S[G_b]^\alpha{}_\beta e_0^\beta$ and mass
$\mathcal M_j=2\sum_b\int S[G_b]\!(T,e_0)\,d\mu_g$. By
[L1.A, (C1)–(C4)](L1-01-current.md) the face integrand in $dx$
is $|V|^2+O(\delta_p)|V|^2$, using (B3), $T=-nH_qdt$,
$n=(-H_q^{00})^{-1/2}$ and $\varrho_q\,dx=n\,d\mu_g$.
The spatial cutoff error vanishes and
$$
 |\partial_t(\mathcal M_j+\epsilon^2)^{1/2}|
 \lesssim B^2\|V\|_2+\sum_b\|\mathcal LG_b\|_2
$$
almost everywhere. Integrate in either direction and pass
$\epsilon\downarrow0$. At either end the difference between
$\sqrt{\mathcal M_j}$ and $\|V\|_2$ costs $C\delta_p D_j$.
This proves (B9).

One can square-sum (B9) on the indices with
$|J|\mu_j^{1-\delta}\le1$ after taking the separate time suprema.
The cost is $C(\delta_p+\mathcal I(J))H_\gamma$ for the norm
changes. On longer intervals the same absolute estimate leaves
$$
 \delta_p|J|\left\|(\mu_j^{\gamma+1-\delta}D_j)_j\right\|_{\ell^2}.
$$
This is divergent for any nonzero $b_l$, since its $j$th weighted
entry for $j\ge l$ is at least $\mu_j^{1/2}\mu_l b_l$ before
the prefactor. Subdivision would cost order
$1+|J|\mu_j^{1-\delta}$ pieces at level $j$. This identifies a
failure of the absolute sum. It leaves the long-interval problem
open.

## Addendum II · Sharpness of reconstruction

For every admissible plane, all sufficiently large $\mu=2^j$ and
all $0<\alpha\le\alpha_*$ there is a smooth exact graph on either
half of $[-c/\mu,c/\mu]$ with
$$
 E\simeq\alpha,\qquad W_\gamma+H_\gamma\lesssim\alpha,\qquad
 \mathcal I(J)\lesssim\alpha^2\mu^{1-2\gamma}.
$$
On the common face $t=0$ the three choices
$(A,v)=(\mathsf F,\partial_x q),(\mathsf G,w),(\mathsf T,w)$
simultaneously obey
$$
 \|[P_j,A]v(0)\|_2\gtrsim
 (|p|+\alpha)\alpha^2\mu^{-\gamma-\delta}.
 \tag{B14}
$$
This tests (B6) on actual inputs to (B2). It gives no lower bound
on the change of an energy.

### Data and realization

Put $r_p=|p|+\alpha$, $\eta=\alpha\mu^{-\delta}$. First take
$q^L=\rho\,dt$ with $\rho=\pm\alpha\psi(x)$, choosing the sign of
$\ell_0$ and plus at zero. Use real Schwartz $\psi$, $\psi(0)=1$,
supported in frequency in $|\xi|<1/8$. Write $U_L=U_{q^L}$,
$a_L=a_{q^L}$. The chosen sign and $|\ell|\simeq |p|$ give
$|U_L(0)|\simeq r_p$. The spatial rows of
$\mathbf g_{q^L}U_L=\ell+q^L$ give
$U_L^{\rm sp}=(1-\rho U_L^0)\ell_{\rm sp}$. Take $\omega\in\mathbb S^2$
parallel to $\ell_{\rm sp}$ if it is nonzero and arbitrary otherwise,
oriented so that
$$
 c_\omega=U_L^0+\omega\cdot U_L^{\rm sp},\qquad
 |c_\omega(0)|\gtrsim r_p .
$$
Here and below the argument zero of low coefficients is the spatial
origin. We have $\|U_L\|_\infty\lesssim r_p$,
$\|\partial_x U_L\|_\infty\lesssim\alpha$ and
$\|\partial_x a_L\|_\infty\lesssim r_p\alpha$.

Choose real Schwartz $f$ with smooth nonnegative Fourier bumps near
$\pm r_0\omega$, $r_0$ just below $1/2$, inside $|\xi|<1/2$ and
away from zero. With $\partial_\omega=\omega\cdot\partial_x$ and
$\mathsf P=\chi(D_x)-\chi(2D_x)$ require
$$
 \mathcal B=\mathsf P((\partial_\omega f)(\partial_\omega^2 f)),
 \qquad \|\mathcal B\|_2\gtrsim1.
$$
Indeed the symbol equals one on the unit sphere and is uniformly
positive nearby. On the doubled positive bump the convolution for
$(\partial_\omega f)^2$ has a fixed sign and the final multiplier
$\tfrac12\partial_\omega$ is nonvanishing there. The two opposite
bumps return near zero and miss $\mathsf P$. Rotations of one fixed
pair give uniform bounds. Prescribe
$$
 F(0,x)=\eta\mu^{-1} f(\mu x),\qquad
 q_{\rm t}(0,x)=\rho(x)+V(x),\qquad
 V(x)=\eta(\partial_\omega f)(\mu x).
$$
Then $P_j\partial_x q(0)=0$ and
$\|q(0)\|_{H^{1+\gamma}}\simeq\alpha$ by the disjoint supports
and $\eta\mu^{1+\gamma-3/2}=\alpha$.

Use [L0 energy, (E15)](L0-02-energy.md) with $M=\mu$ and data
size $C\alpha$. This yields the asserted smooth exact realization,
$E$ and $\mathcal I$ on either half. In addition the degree $d$
term is supported in $|\xi|\le2\mu d$ and has $H^{1+\gamma}$ norm
at most $C\alpha 2^{1-d}d^{-2}\exp(2cd)$ for $c<(\log 2)/2$.
Thus $\sup_J\|q\|_{H^{2+\gamma}}\lesssim\mu\alpha$. The solved
equation gives $\sup_J\|\partial_t q\|_{H^{1+\gamma}}\lesssim\mu\alpha$
by the convergent power series of its rational coefficients near
zero and the $H^{1+\gamma}$ algebra bound. The latter follows by
putting the Fourier weight on either input in convolution and using
$\|\widehat q\|_1\lesssim E_t$ uniformly here. Integrate each
block from zero, take its supremum, then use Minkowski to obtain
$$
 \|q\|_{X_{1+\gamma}}\lesssim \|q(0)\|_{H^{1+\gamma}}
             +\int_J\|\partial_t q\|_{H^{1+\gamma}}\,dt
       \lesssim\alpha .
$$
The reverse bound following (B8) gives the claims for $W_\gamma$
and $H_\gamma$ without assuming propagation.

### The two frame slots and the scalar factor

Write $Z=(0,\omega)$ in either coordinate or frame indices,
$h=q(0)-q^L$. We have $h(Z)=V$, $h(U_L)=c_\omega V$ pointwise.
On this face
$$
 eZ=Z-U_L V+R_1,\qquad a_q=a_L(1-c_\omega V)+R_2,\qquad
 \|R_i\|_\infty+\mu^{3/2}\|R_i\|_2\lesssim\eta^2 .
 \tag{B15}
$$
For the first identity, the low step has $Y_0 Z=Z$ and Gram
matrix differing from $m$ only in the time entry, so its inverse
square root factor fixes $Z$. The remaining nonzero $q_l$ are
in a bounded number of annuli of scale comparable to $\mu$, each
of size $O(\eta)$ in $L^\infty$ and $O(\eta\mu^{-3/2})$ in $L^2$.
In $\Delta Y_l Z=-U_{s_l} q_l(Y_{l-1}Z)$ replacing $U_{s_l}$ by
$U_L$ and $Y_{l-1}Z$ by $Z$ costs a second high factor by the
finite recurrence. The Gram increment is
$-a_{s_l}^2(q_lY_{l-1})^T(q_lY_{l-1})$ by L0 geometry, hence
quadratic in those high blocks. Smooth normalization and summation
give the first expansion. The other follows by Taylor's formula
with $d\log a_v[h]=-h(U_v)$.

At this time $\|R\|_\infty\lesssim\alpha+\mu\eta$ by (B1).
The two contractions directly from the data are
$$
 R(Z,Z)=\partial_\omega V,\qquad
 R(Z,U_L)=c_\omega\partial_\omega V+U_L^0\partial_\omega\rho .
$$
For a two-tensor write the $ZZ$ entry for contraction with $Z$ in
both slots. Equation (B15) gives
$$
 w_{ZZ}=a_L(\partial_\omega V-3c_\omega V\partial_\omega V)
     +O_{L^2}(\eta^3\mu^{-1/2}+r_p\alpha\eta\mu^{-3/2}).
$$
The scalar factor contributes once and the slots twice. Terms with
two high factors in the coefficient cost
$C\eta^2\mu^{-3/2}(\alpha+\mu\eta)$, and the term involving
$\partial_\omega\rho$ costs $Cr_p\alpha\eta\mu^{-3/2}$.
For $\Theta_{ZZ}=a_q\partial_\omega V$ the coefficient of the
quadratic correction is $-1$ in place of $-3$.
Replacing $a_L,a_Lc_\omega$ by their values at zero costs at most
$C(r_p\alpha\eta+\alpha\eta^2)\mu^{-3/2}$ by the first moments
of the profiles. The constant linear term misses $P_j$. Set
$\mathcal V=\eta^2\mu\mathcal B(\mu x)$,
$d_\mu=r_p\eta^2\mu^{-1/2}$. We obtain
$$
 (P_j w)_{ZZ}=-3 a_L(0)c_\omega(0)\mathcal V
           +O_{L^2}(\mu^{-\delta}d_\mu),\qquad
 (P_j\Theta)_{ZZ}=-a_L(0)c_\omega(0)\mathcal V
           +O_{L^2}(\mu^{-\delta}d_\mu).
$$
Indeed $\eta/r_p\le\mu^{-\delta}$ and
$\alpha/(\mu\eta)=\mu^{-1+\delta}\le\mu^{-\delta}$.

Since $P_j\partial_x q=0$, the first output is the forward
commutator and $\|P_jw\|_2\lesssim d_\mu$ in all entries
by the single-slice version of (B6). From (B15),
$\vartheta Z=Z+O(r_p\eta)$ and $a_q^{-1}=a_L^{-1}+O(r_p\eta)$.
Thus the $ZZ$ entries of $[P_j,\mathsf G]w$ and
$[P_j,\mathsf T]w$ are respectively
$$
 -a_L^{-1}(P_jw)_{ZZ},\qquad (P_j\Theta)_{ZZ}-(P_jw)_{ZZ}
$$
up to $O_{L^2}(r_p\eta d_\mu)$ using $P_j R_{ZZ}=0$.
Freezing $a_L^{-1}$ on the leading profile costs at most
$C r_p\alpha d_\mu/\mu$ by its first moment. The two leading
coefficients of $\mathcal V$ are therefore $3c_\omega(0)$ and
$2a_L(0)c_\omega(0)$. All three have modulus at least $c r_p$
with uniform $c>0$. Since $\|\mathcal V\|_2\gtrsim\eta^2\mu^{-1/2}$
and $d_\mu=r_p\alpha^2\mu^{-\gamma-\delta}$, this proves (B14).
In particular increasing the gain in (B6) by any $\tau>0$ costs
at least $\mu^\tau$ in the quotient, even on the horizontal plane
with its refined coefficient $E^2$.

### An independent test of the norm order

For a test of the norms alone take disjoint time windows of length
$\mu_j^{-1}$ centered at $t_j$ in $[0,1]$ for $m$ different large
indices. Sum the heights
$$
 \alpha\mu_j^{-1-\delta}
       \zeta(\mu_j(t-t_j))\,f_1(\mu_j x)
$$
with $\zeta\in C_c^\infty((-1/2,1/2))$, $\zeta(0)=1$, and real
Schwartz $f_1$ supported in frequency on an annulus with
$\mathsf P\partial_x f_1\ne0$. The differential has
$\sup_t\|q(t)\|_{H^{1+\gamma}}\lesssim\alpha$ and
$\mathcal I\lesssim\alpha^2\sum_j\mu_j^{-2\delta}\lesssim\alpha^2$.
At the centers each selected block contributes at least $c\alpha$
to the weighted sequence, so $\|q\|_{X_{1+\gamma}}\gtrsim\alpha\sqrt m$.
This family need not solve the graph equation. It rules out
recovering the order of suprema by a norm inequality alone.

## Locators

SHA-256 prefixes identify the consulted versions. The two-dimensional
drafts supplied comparison tests. All powers above use three spatial
dimensions. The short-interval proof uses direct differentiation of
the solved map in (B11).

| File | Locator | Version |
|---|---|---|
| [Card](L1.md) | A, B and Handoff | 39C853AFA145 |
| [Local notation](../notes/notation.md) | Physical and normalized slopes, spatial blocks | F19C3033D2F3 |
| [Parent notation](../../notes/notation.md) | Graph, slice, and curvature | CC6E497A2751 |
| [Parent energy note](../../notes/energy.md) | F0 and F1 | A666B27E3CDD |
| [L0 geometry](L0-01-geometry.md) | (G2), (G6)–(G10), (G16) | C4F7A45D3F07 |
| [L0 energy](L0-02-energy.md) | (E1), (E7)–(E11), (E15) | 69B891CCC577 |
| [L0 result](L0-04-result.md) | (1), (6), (8)–(9) | D3AA92EC7352 |
| [L1 current](L1-01-current.md) | (C1)–(C5), (C11) | 5E965E162F25 |
| [Reconstruction](../../tms-2d/tex/reconstruction.tex) | eq:reconmaps, eq:reconinc, eq:reconcomm, eq:reconranges, eq:reconface, eq:reconsharp, eq:recondata, eq:reconleading, eq:reconinverse | B12A67F8A48D |
| [Face comparison](../../tms-2d/tex/facecomparison.tex) | eq:fckernel, eq:fctest, eq:fcframe, eq:fcresidual | 9142044E87D3 |
| [Propagation](../../tms-2d/tex/propagation.tex) | eq:prlinear, eq:prglobal, eq:prcomm, sec:prcurrent | 820D242E9E2E |
