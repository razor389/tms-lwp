# A16-01 · Both endpoints of the slope comparison

22 December 2026 · [Energy](A16-01-energy.md) · [Tests](A16-01-tests.md) · [Result](A16-01.md)

Let $s=7/4$, $r=3/4$, $\epsilon=1/128$, $r_0=r-\epsilon$.
Use $X_a=X_a(I)$ of (F2), with $I=[-R,R]$.
For a homogeneous vertical wave $z$ on the smooth physical
family of (C1), put $G_0=dz(t_0)$ at any $t_0\in I$.
We take smooth Sobolev data and claim
$$
 \boxed{\displaystyle
 \|dz\|_{X_a}\lesssim_a\|G_0\|_{H^a},
                      \qquad -s\le a\le r .} \tag{T1}
$$
Constants allow $A,q_*$ and fixed cutoffs. The upper endpoint
is [E1](A16-01-energy.md). For the lower endpoint a direct
summation of the input-output bound of A15 would cost a
constant for every input above a given output. We separate
the free wave from the remainder before this summation.

## Terminal tests on one graph

Denote $A_{\rm v}^{ab}=Q^{-1/2}\mathbf g^{ab}$,
$B_{\rm v}=Q^{-1/2}n^{-2}$ and
$\pi_z=-A_{\rm v}^{0b}\partial_b z=B_{\rm v}
(\partial_t z-\beta_{\rm sh}\cdot\partial_x z)$.
At any $t\in I$, take a real Schwartz test array $\psi$
of $L^2$ norm at most one and let
$f_k=2^{-s k}P_k\psi$. This array is a spatial test on
one slice. For the vertical test wave $\zeta$ prescribe
$$
 \zeta(t)=-B_{\rm v}^{-1}(f_k)_0,\qquad
 \pi_\zeta(t)=-\partial_i\big((f_k)_i+
                               \beta_{\rm sh}^i (f_k)_0\big).
$$
By [A15 (L2)–(L5)](A15-01-linear.md) the terminal problem
is solvable in both directions. By [A15 (N3)](A15-01-dual.md),
$$
 \int dz(t)\cdot f_k\,dx
   =\int (z\pi_\zeta-\zeta\pi_z)(t)\,dx
   =\int (z\pi_\zeta-\zeta\pi_z)(t_0)\,dx . \tag{T2}
$$
The dot here is the positive component pairing. Integration
by parts cancels the two shift contributions. The spatial
measure is $dx$ because $A_{\rm v}$ already carries the
divergence density.

Write $w=a_*\zeta=\mathcal P y$ as in (E2).
On the terminal face $d\zeta$ and $dw$ are sums of
$C(q)\partial_x f_k$ and $C(q)\partial q\,f_k$.
For the time derivative use the solved momentum, without
differentiating the prescribed terminal value in time.
The first type has $H^l$ norm at most
$C 2^{(l-r)k}$ for $l=r_0,r,1$ by (P1)–(P2).
The second has $H^r$ norm at most $C2^{-\epsilon k}$
by (P3) applied to $f_k$ or directly by
$\|f_k\|_{H^\gamma}\lesssim 2^{(\gamma-s)k}$
with $\gamma=25/16$. Hence
$$
 \|d\zeta(t)\|_{H^{r_0}}+\|dw(t)\|_{H^{r_0}}\lesssim
              2^{-\epsilon k},\qquad
 \|d\zeta(t)\|_{H^r}+\|dw(t)\|_{H^r}\lesssim1 . \tag{T3}
$$

## Decomposition at the earlier or later data slice

At $t_0$ form the array
$$
 \mathscr A_k=\big(\pi_\zeta,\,
     (\partial_x(A_{\rm v}^{0b}\zeta))_{0\le b\le3}\big)(t_0).
$$
Uniformly in $k,t,t_0,\psi$ there is a decomposition
$$
 \boxed{\displaystyle
 \mathscr A_k=\mathscr A_k^{(1)}+\mathscr A_k^{(r)},\qquad
 \|\mathscr A_k^{(1)}\|_{H^1}\lesssim2^{(1-r)k},\qquad
 \|\mathscr A_k^{(r)}\|_{H^r}\lesssim2^{-\epsilon k}.}
 \tag{T4}
$$
Indeed (E1)–(E5) started at $t$ give
$$
 \|dy\|_{X_r}\lesssim1,\qquad
 \|d(w-y)\|_{X_r}+\|Dy\|_{L^1_I H^r}+
               \|dw\|_{X_{r_0}}\lesssim2^{-\epsilon k}.
$$
Use $S_{k+5}$ on both actual data of $y$ at $t$.
For $C(q)\partial_x f_k$, the product with $S_{k+2} C(q)$
is supported below $2^{k+5}$. In the remainder the high
coefficient has $H^\gamma$ norm $O(2^{-(s-\gamma)k})$
by (P2), so (P1) gives the same gain in $H^r$ of the product.
Together with (T3) and the error $d(y-w)$ this yields
$$
 \|(1-S_{k+5})dy(t)\|_{H^r}\lesssim 2^{-\epsilon k}.
$$
Let $y^{(1)}$ be the free scalar wave with these low data
$S_{k+5}(y,\partial_t y)(t)$. Their gradient energy of order
one is at most $C2^{(1-r)k}$. Use [A15 (F2)](A15-01-fractional.md)
on $y^{(1)}$, and [A16 (F2)](A16-01-free.md) on $y-y^{(1)}$
with source $Dy$. It follows that
$$
 \|dy^{(1)}(t_0)\|_{H^1}\lesssim2^{(1-r)k},\qquad
 \|dw(t_0)-dy^{(1)}(t_0)\|_{H^r}\lesssim2^{-\epsilon k}.
$$
Finally $\mathscr A_k$ consists of $C(q)dw$ and
$C(q)\partial q\,w$. Coefficients multiply $H^1$ and $H^r$
by (P1)–(P2). The second type costs $C2^{-\epsilon k}$
in $H^r$ by (P3) and the $X_{r_0}$ estimate on $dw$.
This proves (T4).

## Summing the lower endpoint

Project the initial data of $z$ at $j\ge0$ and denote the
resulting wave by $z_j$. Set $b_j=2^{-sj}\|P_jG_0\|_2$.
For $j\le k$ use [A15 (L5)](A15-01-linear.md)
and $\|f_k\|_2\lesssim2^{-sk}$ in the first integral of
(T2), for a cost $C2^{-s(k-j)}b_j$.

For $j>k$ use the last integral of (T2). On this annulus
$\|z_j(t_0)\|_2\lesssim 2^{-j}\|P_jG_0\|_2$.
For the term with $\pi_{z_j}$ put the coefficient into
$A_{\rm v}^{0b}\zeta$ and gain $2^{-j}$ from its spatial
gradient on the same annulus. Thus both terms cost at most
$$
 C b_j\,2^{rj}\|\mathbf1_{\{2^{j-1}\le|\xi|\le2^{j+1}\}}
                       \widehat{\mathscr A_k}(\xi)\|_2 .
$$
Split by (T4). The order-one part costs
$C2^{-(1-r)(j-k)}b_j$. For the error **sum in $j$ at
fixed $k,t,\psi$** by Cauchy–Schwarz and finite overlap.
The entire error costs at most
$C2^{-\epsilon k}\|(b_j)\|_{\ell^2}$.
Only now take the supremum over $\psi,t$. Since $P_k$ is
self-adjoint, we have
$$
 \begin{aligned}
 2^{-s k}\|P_k dz\|_{C_I L^2}
 \lesssim{}&
 \sum_{j\le k}2^{-s(k-j)}b_j+
 \sum_{j>k}2^{-(1-r)(j-k)}b_j+
                 2^{-\epsilon k}\|(b_j)\|_{\ell^2}.
 \end{aligned} \tag{T5}
$$
Young for the first two sums and the square sum of the last
term prove (T1) at $-s$. This permits a different observation
time for each $k$. The ball requires no inverse gradient there.
Pass from finite input sums by (L5) on smooth data and then
exhaust finite output sets.

For $-s<a<r$ the two endpoints of (T1) on one input block
give the weighted kernel $2^{(s+a)(k-j)}$ below input and
$2^{-(r-a)(k-j)}$ above, times $2^{aj}\|P_jG_0\|_2$.
Both powers are strict, proving the remaining cases.
In particular the gradient estimate in $C_I H^e$ holds for
all $0\le e\le3/4$.

## Exact graph differences

Use the original data family and cutoff family of
[A15](A15-01.md). For any smooth data segment in its
enlarged class, (T1) transfers to the exact slope difference
with the initial slope difference on the right.
Indeed use [A15 (T6)](A15-01-tail.md) on steps $h=1/m$.
On each finite output set replace a step by $h$ times the
corresponding vertical wave at a cost $C_{\rm seg,out}h^{3/2}$.
Sum, take $m\to\infty$ first, then exhaust the outputs.
The surviving constant is that of (T1) alone.

For arbitrary original data $D^0,D^1$ and $U=q^1-q^0$,
$$
 \boxed{\displaystyle
 \|U\|_{X_a(I)}\simeq_{a,A,q_*}\|U(t_0)\|_{H^a},
       \qquad -7/4\le a\le3/4,\quad t_0\in I .} \tag{T6}
$$
To verify the transfer at both ends, at time zero use
[A15 (P2)](A15-01-pairs.md) since the $H^{-2}$ distance
is bounded by the $H^a$ distance. Sufficiently close data
therefore have a common smooth cutoff with the whole segment
in the enlarged family for all large labels.
Apply the preceding estimate, then pass by A13 convergence
in $X_s$. Distant pairs are controlled by their separate
$X_s$ bounds divided by the fixed distance threshold.
Use [A15 (P1)](A15-01-pairs.md) for the restart argument
with the new time-zero estimate. The bounded states and
positive margin give a single restart radius, and
[A13 (S4)](A13-01-stability.md) identifies solutions on
overlaps. In both directions the number of steps is bounded
and squared suprema on the pieces control that on the union.
The reverse follows at the starting slice by Plancherel.

For $J_0\le J<n<\infty$ the straight segment between
$S_JD,S_nD$ lies in the enlarged family by convexity of
the norm and [A14 (D1)](A14-01-data.md), since all slopes
on it are uniformly close to the original datum.
This proves the upper bound with $\|(S_n-S_J)q[D]\|_{H^a}$
at both endpoints. The reverse follows at zero, and
$n=\infty$ follows by A13. With A15 (2) this gives the
cutoff comparison for all $a\ge-s$ with data in
$\mathcal H^{\max(a,s)}$.

Finally [A15 (G1)](A15-01-fields.md) applies throughout
$-3/4\le a\le3/4$ to bound differences of
$(\partial q,\Theta,\mathbf\Gamma,k)$ in $X_{a-1}$
by the right side of (T6). The cutoff observations of A15 (5)
are unchanged. The homogeneous negative estimate of A15 (3)
still requires a finite input difference in that norm.
