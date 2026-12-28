# A7-01 · Recovering homogeneous graph derivatives at every order

21 December 2026 · [Card](A7.md) · [Current](A7-01-current.md) · [Tests](A7-01-tests.md) · [Result](A7-01.md)

Use [the graph and notation of (C1)–(C8)](A7-01-current.md).
Here $m$ denotes an integer derivative order. On a fixed slice put
$$
 V_r=\mathcal U^{r-1},\quad r\ge1,\qquad
 X_m=\|q\|_{\dot H^m_z}=\|\partial_z^m q\|_2 ,
$$
using ordered spatial derivatives, with all four slope components.
All unqualified $\partial$ derivatives include the time slots.
We prove the following strengthening of [L2-01 (11)–(12)](L2-01.md)
for the single coefficient ball of A6 and $e_\tau\le1$,
$$
 \boxed{\displaystyle \|V_m\|_2\simeq_m X_m,\qquad m\ge1 .} \tag{J1}
$$
Only constants depend on the order. In particular there is no
smallness condition of the form $C_m e_\tau\ll1$ in (J1).
The proof of the lower bound averages along straight spatial segments
within the slice. It uses no optical foliation.

## Time slots and the first nonlinear error

Write $W_\lambda=U^\rho h_{\lambda\rho}$. The determinant derivative
$\partial_\lambda\log\varrho=W_\lambda$ and (C1) give
$$
 \mathbf D_\lambda\Theta_{\alpha\delta}
 =a_Z\big(\partial_\lambda h_{\alpha\delta}
   -W_\lambda h_{\alpha\delta}-W_\alpha h_{\lambda\delta}
   -W_\delta h_{\lambda\alpha}\big). \tag{J2}
$$
In particular $|\partial U|\lesssim |h|$. Differentiating once more
gives
$|V_3-a_Z\partial^3 q|\lesssim|\partial q||\partial^2 q|+|\partial q|^3$.
The array $\partial^r q$ in a comparison with $V_r$ uses the first
slot and the $r-1$ derivative slots on the last slope component.

For $j+|\beta|=r\ge1$ use
$\partial_\tau q=H^i(q)\partial_i q$ from [A6 (E1)](A6-01-energy.md).
The one-factor term of $\partial_\tau^j\partial_z^\beta q$ is
$$
 H^{i_1}\cdots H^{i_j}
 \partial_{i_1}\cdots\partial_{i_j}\partial_z^\beta q .
$$
The order of multiplication is retained, with the spatial indices
summed. All other terms are smooth bounded coefficients in $q$
times products of $d\ge2$ spatial derivatives of orders
$r_i\ge1$ with $\sum_i r_i=r$. Indeed a derivative on a coefficient
adds a first derivative of $q$. A time derivative on a spatial
factor uses the product rule on $H^i\partial_i q$. Differentiating
a jet covariantly adds the ordinary derivative and one connection
term on each old slot. By (C1), this has the same counting rule.
Thus $V_r$ has the same expansion with its one-factor term multiplied
by $a_Z$. This covers the pure time derivative $\partial_\tau^4F$
when $r=3$. In the slots where all $r$ derivatives are spatial,
the one-factor term is just $a_Z\partial_z^r q$.

In the two-factor errors at least one coefficient comes from
$U$, $\partial_q a_Z$ or $\partial_q H^i$, each of size
$O(|p|+|q|)$ by (C1) and (E1). Differentiating such a coefficient
in an already two-factor product gives at least three factors.
This proves the stated size by induction. For $l=2,3$ it gives
in particular
$$
 \begin{aligned}
 |\partial^l q|&\lesssim|\partial_z^l q|+R_l,\qquad
 |V_l-a_Z\partial^l q|\lesssim R_l,\\
 R_2&=|\partial_z q|^2,\qquad
 R_3=|\partial_z q|\,|\partial_z^2 q|+|\partial_z q|^3 .
 \end{aligned}
$$

By [A6 (E2)](A6-01-energy.md) with endpoints $\infty,2$ and
exponents $2m/r_i$, a product of total order $m$ has $L^2$ norm
at most $C_m\|q\|_\infty^{d-1}X_m$. This proves the upper bound
in (J1) and
$$
 \|V_m-a_Z\partial^m q\|_2
 \lesssim_m (|p|+\|q\|_\infty)\|q\|_\infty X_m,\qquad m\ge2 .
 \tag{J3}
$$
The same bound holds for the multi-factor errors in the time
substitution. For $m=1$ the spatial rows of $\Theta$ recover
$\partial_z q$ directly. For $m=2,3$ one can absorb (J3) in the
spatial rows with one fixed threshold since $a_Z$ is bounded below.
This verifies (10)–(11) of L2. [The null profiles](A7-01-tests.md)
test the loss of one slope factor away from the zero plane.

## An independent check of the inhomogeneous conversion

For $m\ge2$, $d\ge2$ take
$p_i=2m/r_i$ and $s_i=r_i+3/2-3/p_i$ in the above products.
Then $\sum_i1/p_i=1/2$ and $7/4\le s_i<m$
since $1\le r_i\le m-1$. By spatial Sobolev and interpolation
between $H^{7/4}$ and $H^m$ the product costs
$$
 C_m e_\tau^{d-\theta}\|q\|_{H^m}^\theta,\qquad
 \theta=\frac{\sum_i(s_i-7/4)}{m-7/4}
        =1-\frac{d-1}{4m-7}\in[0,1).
$$
Young's inequality bounds this by
$\varepsilon\|q\|_{H^m}+C_{m,\varepsilon}e_\tau^{4m-6}$
since $(d-\theta)/(1-\theta)=4m-6$. At $m=2$ use $\theta=0$
directly. Choose $\varepsilon$ after counting the finitely many
terms for this order. Use $\|q\|_{H^m}\lesssim_m X_m+\|q\|_2$
and $e_\tau\le1$. Recovering the spatial rows and using (C7) gives
$$
 \|q\|_{H^m}\lesssim_m e_\tau+\mathcal E_{m-1},\qquad
 \mathcal E_{m-1}\lesssim_m\|q\|_{H^m}. \tag{J4}
$$
Thus [L2-01 (12)](L2-01.md) holds independently of the refinement
below.

## Homogeneous lower bound

Take $m\ge2$ and $X_m>0$. The zero case follows by the upper bound.
For this slice only rescale $q(z)$ to $q(\lambda z)$ with
$\lambda=X_m^{-1/(m-3/2)}$, and each $V_r$ to
$\lambda^r V_r(\lambda z)$. We suppress tildes in the scaled argument.
Now $X_m=1$. All the expansions just proved are homogeneous in
this scaling. The following three bounds survive with a constant
independent of $\lambda$,
$$
 \|q\|_\infty+\|q\|_{\dot H^{3/2}}+
 \sup_x\int_{\mathbb R^3}\frac{|\partial_z q(z)|}{|x-z|^2}\,dz
 \lesssim 1 . \tag{J5}
$$
Each quantity is invariant. Before rescaling the first two are
bounded by $C e_\tau$. For the third use Hölder on the unit ball
about $x$ with exponents $4,4/3$ and outside it with $2,2$.
Indeed $\|\partial_z q\|_4+\|\partial_z q\|_2\lesssim e_\tau$.
We do not assume a bound on the rescaled inhomogeneous norm.

Define $p_r=2m/r$ for $1\le r\le m$ and $a_r=(2m-1)/r$
for $1\le r<m$. Then
$$
 \|V_r\|_{a_r}\lesssim_m 1,\qquad 1\le r<m. \tag{J6}
$$
For each derivative factor of order $1\le s\le r$, spatial Sobolev
at index $\sigma_s=s+3/2-3/a_s$ gives
$\|\partial_z^s q\|_{a_s}\lesssim_m\|q\|_{\dot H^{\sigma_s}}$.
Here $3/2\le\sigma_s<m$ since
$\sigma_s=3/2+s(1-3/(2m-1))$ and $s\le m-1$.
The case $m=2$ uses $a_1=3$. Interpolate by Fourier Hölder between
(J5) and $X_m=1$, then multiply using $\sum_i1/a_{r_i}=1/a_r$.

For fixed $x$ the directional average of
$\int_0^\infty|\partial_z q(x+s\omega)|\,ds$ is bounded by (J5)
in polar coordinates. Thus a set of directions of at least half
the sphere has this integral bounded by a common constant.
For these directions use the exact spatial connection identity
$$
 \partial_i (V_r)_{\alpha,I'}=(V_{r+1})_{\alpha,i I'}
       +\sum_{\text{slots }a}\mathbf\Gamma^\sigma_{ia}
             (V_r)_{\text{slot }a\text{ replaced by }\sigma}.
$$
The sum is over positions. In particular
$|\mathbf\Gamma_i|\lesssim|\partial_z q|$ in the scaled variables.
Along a segment in such a direction, backwards Gronwall gives
$$
 |V_r(x)|\le C_m\left(|V_r(x+s\omega)|+
                         \int_0^s|V_{r+1}(x+t\omega)|\,dt\right) .
$$
Average over the good directions and $R<s<2R$ for any $R>0$.
Enlarge the positive integrals to the full sphere. This yields
$$
 |V_r|\lesssim_m R^{-3}\mathbf1_{|z|\le2R}*|V_r|
          +\big(|z|^{-2}\mathbf1_{|z|\le2R}\big)*|V_{r+1}| .
$$
The kernels now have no dependence on the chosen directions.
By Young's convolution inequality and (J6), for $Z_r=\|V_r\|_{p_r}$,
$$
 Z_r\lesssim_m R^{-3(1/a_r-1/p_r)}
          +R^{1-3/(2m)} Z_{r+1},\qquad 1\le r<m . \tag{J7}
$$
The first kernel uses $1/b_1=1+1/p_r-1/a_r$. The second uses
$1/b_2=1-1/(2m)$, so $2b_2<3$ even at $m=2$.

Suppose a sequence with these uniform bounds and $X_m=1$ has
$Z_m\to0$. Applying (J7) first at fixed $R$ and then sending
$R\to\infty$ gives $Z_{m-1}\to0$ and successively all $Z_r\to0$.
On the other hand, $\partial_i q_\beta=a_Z^{-1}(V_1)_{i\beta}$
and $\mathbf\Gamma_i=U\otimes\partial_i q$. Differentiate the
first identity spatially $m-1$ more times, using the displayed
connection identity and the chain rule. This expresses
$\partial_z^m q$ as bounded coefficients times products of the
$V_{r_i}$ of total order $\sum_i r_i=m$, with one-factor terms
allowed. Each derivative either raises an order by one or adds
a $V_1$. Hence by Hölder
$$
 1=X_m\lesssim_m\sum_{d=1}^m\ \sum_{\substack{r_1+\cdots+r_d=m\\r_i\ge1}}
                          \prod_i Z_{r_i},
$$
a contradiction. The lower bound on $Z_m$ is uniform in the family.
Undo the scaling, under which $\|V_m\|_2$ and $X_m$ have identical
powers. This proves (J1).

## Cubic terms and the energy coefficient

At $m>2$, take $0\le i\le m-2$. For each product in $V_{i+1}$
use (E2) with endpoints $\infty,6$ and exponents $6(i+1)/r_j$
on the factors. The total of the high fractions is one and all
extra factors cost $\|q\|_\infty$. Apply (E2) again with endpoints
$6,6$ to $\partial_z q$ at order $m-2$. Thus
$$
 \|\mathcal U^i\|_6\lesssim_m\|\partial_z^{i+1} q\|_6
 \lesssim_m\|\Theta\|_6^{1-i/(m-2)} X_m^{i/(m-2)} .
$$
The low endpoint uses $\partial_z q=a_Z^{-1}\Theta_{{\rm sp},\cdot}$,
the high one $\|\partial_z^{m-1}q\|_6\lesssim X_m$.
In (C4) at $k=m-1$ the three derivative counts sum to $m-2$.
Spatial Hölder with $6,6,6$ gives
$$
 \|P^{m-1}\|_2+\|C^{m-1}\|_2\lesssim_m\|\Theta\|_6^2 X_m . \tag{J8}
$$
At $m=2$ use (C3) and $\|\Theta\|_6\lesssim\|\partial_z q\|_6
\lesssim X_2$ on just one of the three factors.
Together (J4), (J8) and (C8) give the proposed integral inequality
on [A7](A7.md). In fact (J1) and (C7) yield the stronger conclusion
$$
 \boxed{|\mathcal E_{m-1}'|\lesssim_m
          (B^2+\|\Theta\|_6^2)\mathcal E_{m-1},\qquad m\ge1 .} \tag{J9}
$$
At $m=1$ use $P^0=C^0=0$. All constants are uniform in the interval,
plane and higher solution norms. This is a statement for the
covariant energy only.
