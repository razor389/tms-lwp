# A17-01 · Vertical waves on a rough graph

22 December 2026 · [Tails](A17-01-tail.md) · [Comparison](A17-01-comparison.md) · [Result](A17-01.md)

Use $s=7/4$, $r=3/4$ and the open set $\mathcal U$ of
[the result](A17-01.md). Take smooth $D_n\to D$ there.
[A13 (2)](A13-01.md) gives $q_n\to q=d\phi[D]$ in $X_s$.
In particular $\sup_n T_s(h,q_n)\to0$ since the tail of
the limit tends to zero, the norm of the difference is
small for all late indices and only finitely many remain.
The same argument on the two ends of the geometric sum in
[H1](A17-01-tail.md) gives (A17) and its version with
$\mathcal H^{r+\delta}$ inputs for every $\delta>0$.
All these estimates are uniform in $t_0\in I$.

## Construction and data topology

Write $\mathcal T_{D,t_0}E=dZ_{D,t_0}[E]$ for the vertical
propagator with ordinary height and velocity data $E$ at $t_0$.
On smooth backgrounds extend the smooth input map by density
using [A16 (1)](A16-01.md). For general $D$ take its limit
along $D_n$. Indeed on unit $\mathcal H^{r+\delta}$ inputs
the high outputs of the difference are uniformly small by
(H1). The remaining outputs cost
$C2^{(1+r)K}\|q[D_n]-q[D_l]\|_{H^r}$ by
[C4](A17-01-comparison.md). First fix $K$, then take the
indices large. Completeness gives a limit in operator norm,
uniformly over starting slices. Interleaving two sequences
gives independence. This proves continuity at every $D$
also for sequences of rough backgrounds by choosing a smooth
approximation of each within $1/n$ in both data and operator
norm. In particular
$$
 \begin{aligned}
 &D\longmapsto\mathcal T_{D,t_0}
       \ \text{is continuous into }
       \mathcal L(\mathcal H^{r+\delta},X_r),\quad \delta>0,\\
 &\|\mathcal T_{D,t_0}E\|_{X_a}\lesssim_a\|q[E]\|_{H^a},
           \qquad -s\le a\le r . \tag{R1}
 \end{aligned}
$$
For the second line pass first on smooth inputs then by
density at the indicated order. This gives strong convergence
for each such input in $X_a$, uniformly in $t_0$, also along
rough backgrounds. The extensions agree by density.
(H1) passes for each $D$ and (C7) passes for every pair.

One may express the estimate entirely in terms of initial
data. Define
$$
 \mathfrak t_K(D)=\sum_{i=0}^K2^{-(K-i)/4} T_s(i-C,q[D])
$$
using slice tails and a sufficiently large fixed $C$.
In (H1) the whole sum on the right can be replaced by
$C'\mathfrak t_K(D)$ for $D\in\mathcal U$.
Indeed for $h\ge J_0$ use [A14 (2)](A14-01.md) at $s$
to compare $q$ with the solution of data $S_h D$, then
A13 (2) at $s+1$ on that solution. The A14 upper bound
on this slightly larger family uses exactly the same
[D1–D2](A14-01-data.md) and [T1–T3](A14-01-tail.md).
Increase $J_0$ once so the uniform cutoff error
$C(A+1)2^{-J_0/4}$ loses at most $q_*/8$ in $Q$.
The inhomogeneous norms on the segments are at most $A+1$
and all enlarged bounds thus hold. We get
$$
 \begin{aligned}
 T_s(h,q)&\lesssim T_s(h,q[D])+2^{-h}\|S_h q[D]\|_{H^{s+1}}\\
 &\lesssim \sum_{i=0}^h 2^{-(h-i)}T_s(i-C,q[D]).
 \end{aligned}
$$
The second line uses the input blocks through $h+2$,
charging the final ones at $i=h$. For the finitely many
smaller or shifted negative thresholds use A13 (2) at $s$
and a larger $C$. Convolve the two geometric kernels,
absorbing fixed shifts. Thus (C4) at low outputs and the
two high tails with $\delta=1$ give, for every $K\ge0$,
$$
 \|\mathcal T_{D',t_0}-\mathcal T_{D,t_0}\|_{\mathcal L(\mathcal H^s,X_r)}
 \lesssim 2^{sK}\|q[D']-q[D]\|_{H^r}
   +2^{-2K/9}+\mathfrak t_K(D)+\|q[D']-q[D]\|_{H^s}.
 \tag{R1a}
$$
Here $\mathfrak t_K(D')$ was bounded by the last two
data terms. The low-output estimate passes on each finite
set of blocks by the smooth approximation just proved.

Recover the height from $e_0+\int_{t_0}^t\partial_t Z\,dt'$.
On the ball this costs $C(\|e_0\|_{H^{a+1}}+\|dZ\|_{X_a})$,
using bounded frequency. On annuli use the spatial gradient
as in [A13 (E4)](A13-01-energy.md). Thus convergence holds
in $X_{a+1}$ for heights and in $C_I\mathcal H^a$ for states.
All paths here are limits of blockwise continuous paths in
the square sum, hence continuous in the slice spaces.
In particular the ordinary data are attained.
By [A16 (P1)–(P2)](A16-01-products.md),
$A(q_n)-A(q)\to0$ in $C_I H^s$, by factoring the slope
difference after smooth extension. The coefficients with
constants restored act on $H^a$, $|a|\le s$, by (P1),
the supremum bound at zero and duality. Thus
$$
 \partial_b(A(q)^{bc}\partial_c Z)=0,\qquad
 \pi_Z=-A(q)^{0c}\partial_cZ\in C_I H^a \tag{R2}
$$
in the distributional equation and with strong canonical
traces. No derivative of the rough coefficient in time
was used in this passage.

## Uniqueness with integrable derivatives of order minus one

There is a separate uniqueness statement. For any such
background, take distributional solutions of (R2) with
$dz\in L^1_I H^{-1}$, using multiplication by duality.
Prescribe $z,\pi_z$ at $t_0$ in distributions. The traces exist
since $z_t\in L^1_I H^{-1}$ and $\partial_t\pi_z=\partial_i F_z^i$
with $F_z$ in $L^1_I H^{-1}$ by (L2).
Here and below the competitors satisfy the equation in (R2)
without any continuity hypothesis on their derivatives.
It suffices to treat zero traces. Then $z\in C_I H^{-1}$,
$\pi_z\in C_I H^{-2}$ by integration.
Use the symmetric matrix from [A15 (L2)](A15-01-linear.md)
$$
 W=\binom{\pi_z}{\partial_x z},\qquad
 M=\begin{pmatrix}B^{-1}&\beta^\top\\ \beta&C\end{pmatrix},
 \qquad MW=\binom{z_t}{F_z}.
$$
The inversions hold at negative order by density and bounded
multiplication. Take a smooth terminal wave $\zeta_n$ on $q_n$
with $(\zeta_n,\pi_n)(t)=(\eta,\chi)$ arbitrary compact smooth.
Its corresponding array $W_n$ satisfies
$\|W_n\|_{C_I H^r}\lesssim_{\eta,\chi}1$ by (L2), (P1)
and A16 (1) in either direction. Put $S=S_j$ real even.
The smoothed pairing gives
$$
 \left[\langle z,S\pi_n\rangle-\langle\pi_z,S\zeta_n\rangle\right]_{t_0}^t
  =\int_{t_0}^t
    \langle W,([M,S]+S(M-M_n))W_n\rangle\,dt'. \tag{R3}
$$
Indeed the two time derivatives of the momenta are spatial
divergences. Integration by parts leaves
$\langle MW,SW_n\rangle-\langle W,SM_nW_n\rangle$.
The product rule uses the absolutely continuous primitives
in $H^{-1},H^{-2}$ paired with the fixed smoothed tests
and their time derivatives. At fixed $j$ the $S(M-M_n)$
term tends to zero in the integral since the coefficient
difference tends to zero in $C_I H^s$ and $S$ maps
$H^r$ to $H^1$ with $j$ fixed.

For the other term we need
$$
 \sup_{t'\in I}\|[M,S_j]\|_{H^r\to H^1}=o(1). \tag{R4}
$$
Separate $M(0)$, the constant value at zero slope.
Put $b_i=2^{si}\|P_i(M-M(0))\|_{C_I L^2}$, in $\ell^2$
by (P2). For $j\ge6$ and unit $H^r$ input $V$ use these costs.

* The coefficient through $j-4$ contributes only for inputs
  in a fixed annular enlargement of $j$, since $S_j$ is
  exactly one in the lower ball and zero above its support.
  Use the first kernel moment $C2^{-j}$, the output $H^1$
  cost $C2^j$ and $\|\partial_xP_i M\|_\infty\lesssim
  2^{(5/2-s)i}b_i$ with the constant separated.
  This costs $C\sum_{i\le j-4}2^{-r(j-i)}b_i$.
* For $i>j-4$ outside the projection, the product with
  $S_j V$ has upper support $C2^i$ and
  $\|S_j V\|_\infty\lesssim 2^{(3/2-r)j}$.
  It costs $C2^{-r(i-j)}b_i$ in $H^1$.
* Inside the projection only $S_{i+6} V$ can contribute.
  Use the same supremum estimate there and pay $C2^j$ for
  the output $H^1$ norm. This costs $C2^{j-i}b_i$
  including high inputs returning to the ball.

All three sums tend to zero by their geometric weights.
In (R3) take a limsup in $n$ and then let $j\to\infty$.
The left side tends to
$\langle z(t),\chi\rangle-\langle\pi_z(t),\eta\rangle$.
The right side vanishes by (R4) and $\|W\|_{L^1 H^{-1}}<\infty$.
This proves uniqueness for the stated class on the full $I$.
It applies to the constructed states at $-1\le a\le r$.
For $-s\le a<-1$ the construction in (R1) still gives a
canonical approximation limit. This argument leaves uniqueness
in the larger distributional classes open.
