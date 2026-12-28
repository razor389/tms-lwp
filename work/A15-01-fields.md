# A15-01 · Low output for differentiated graph fields

21 December 2026 · [Slopes](A15-01-tail.md) · [Pairs](A15-01-pairs.md) · [Sharpness](A15-01-tests.md) · [Result](A15-01.md)

Let $U=\Delta q$ for any two A13 solutions on the common
physical interval, with the first line of (L1), including solutions
at different cutoffs. Write
$\mathscr F=(\partial q,\Theta,\mathbf\Gamma,k)$, with all
spacetime slots of ordinary $\partial q$ and with $k$ the
second form of the time slices. Spatial projections below use
an index $k$ only in frequency formulas. We prove
$$
 \|\Delta\mathscr F\|_{X_{a-1}(K)}
       \lesssim\|U\|_{X_a(K)},\qquad
 -3/4\le a\le 5/4,\quad K\subset I
 \tag{G1}
$$
for closed subintervals, with uniform constants over these orders.
The endpoints here serve different purposes. The lower one is
sharp by [the acceleration test](A15-01-tests.md). The upper
one overlaps the estimates of A14 for cutoffs.

## Product estimate with a decaying error

By [A13 (C5)–(C7)](A13-01-charts.md) all entries are sums of
$C(q)\partial_j q_\beta$ with $j$ spatial and smooth coefficients
on the compact range. In particular for $q=(v,W)$,
$D_W=1+|W|^2$ and $\Pi=v/\sqrt Q$,
$$
 \partial_t v=
 \left(\frac{Q}{D_W}\delta_{ij}-\frac{W_iW_j}{D_W}\right)
          \partial_iW_j+\frac{2vW_i}{D_W}\partial_i v,
 \quad
 \Theta_{ij}=\frac{\partial_iW_j}{\sqrt Q},\qquad
 k_{ij}=\frac{\Pi}{\sqrt{D_W}}\,\partial_iW_j .
$$
Use smooth extensions of the coefficients before differencing
off the compact range. For one term and superscripts $+,-$
on the solutions,
$$
 \Delta F=C(q^+)\partial_j U_\beta+B U,\qquad
 B=\partial_j q^-_\beta\int_0^1 DC(q^-+\theta U)\,d\theta .
$$
The product $B U$ contracts the corresponding covector slots.
Uniformly on $I$,
$$
 \|C(q^+)-C(0)\|_{H^{7/4}}+
 \|C(q^+)\|_{C^{1/4}}+\|B\|_{H^{3/4}}\lesssim1. \tag{G2}
$$
Indeed $B$ and the spatial derivative of $C(q^+)$ are smooth
bounded coefficients of the pair times one spatial derivative
of a slope. In the difference characterization of $H^{3/4}$
used in [F6](A15-01-fractional.md), the term with a coefficient
increment costs $C|h|\|\partial_x(q^+,q^-)\|_4^2$ in $L^2$ by
integration along the translation and Hölder. This is summable
at zero and bounded by the slope norms since
$H^{3/4}\subset L^4$. For the other term use the given
$H^{3/4}$ bound of the derivative. Subtract the constant for
the $L^2$ coefficient bound. The spatial Hölder estimate follows
by summing frequency increments as in (F4).

For $k\ge0$ define
$$
 E_k=P_k\Delta F-C(q^+)P_k\partial_j U_\beta
      =[P_k,C(q^+)]\partial_j U_\beta+P_k(BU).
$$
At each fixed time we claim
$$
 \boxed{\displaystyle
 2^{(a-1)k}\|E_k(t)\|_2\lesssim
             2^{-k/4}\|U(t)\|_{H^a},\qquad -3/4\le a\le5/4.}
 \tag{G3}
$$
Put $u_\ell=\|P_\ell U(t)\|_2$ and use finite annular overlap.
The following costs are before multiplication by the weight.

* For $|\ell-k|\le4$ integrate the $1/4$ moment of the
  projection kernel for the commutator. This costs
  $C2^{-k/4}2^\ell u_\ell$. The product costs
  $C\|B\|_4 2^{3\ell/4}u_\ell$ by Bernstein. These bounds
  include $k=0$.
* For $\ell<k-4$, $P_kP_\ell=0$. Only coefficient frequencies
  $b$ with $|b-k|\le4$ can contribute to the projected
  products by the triangle inequality for Fourier supports.
  Put those coefficients in $L^2$ by (G2) and the input
  block in $L^\infty$. Together these terms cost
  $$
    C\sum_{\ell<k-4}
     (2^{-7k/4}2^{5\ell/2}+2^{-3k/4}2^{3\ell/2})u_\ell
       \lesssim 2^{(3/4-a)k}\|U(t)\|_{H^a}
  $$
  since $3/2-a\ge1/4$.
* For $\ell>k+4$ again only the projected products remain.
  Now $|b-\ell|\le4$ is necessary. Use $L^2\cdot L^2$ into
  $L^1$ followed by the output kernel bound $C2^{3k/2}$
  into $L^2$. With
  $$
    b_\ell^*=\sum_{|b-\ell|\le4}
      \big(2^{7b/4}\|P_b(C(q^+)-C(0))\|_2+
                      2^{3b/4}\|P_b B\|_2\big)
  $$
  one has $\|(b_\ell^*)\|_{\ell^2}\lesssim1$ by (G2).
  The sum costs
  $$
   C2^{3k/2}\sum_{\ell>k+4}
                  2^{-(3/4+a)\ell}b_\ell^*\,2^{a\ell}u_\ell
      \lesssim 2^{(3/4-a)k}\|U(t)\|_{H^a} .
  $$
  At $a=-3/4$ it is important to take Cauchy–Schwarz at the
  given time, before the supremum. No geometric decay in
  $\ell-k$ remains at that endpoint.

These estimates prove (G3), first on finite sums and then by
the spatial Sobolev convergence of the products, since the
actual slopes have order $7/4$. Take the time supremum and
then sum squares over $k$. Plancherel gives
$\|U\|_{C_K H^a}\lesssim\|U\|_{X_a(K)}$, and the main term costs
$C2^k\|P_k U\|_{C_K L^2}$ at every output. This proves (G1).
In particular (P1) controls the differentiated differences of
arbitrary pairs for $-3/4\le a<1/44$.

## Consecutive tails and spatial observation

Now let $U=q^{(n)}-q^{(J)}$, $d_{\rm in}=(S_n-S_J)q[D]$,
$J_0\le J<n\le\infty$. On $-3/4\le a\le5/4$ the proof of
[T1–T2](A15-01-tail.md) with $m=3$ gives the slope upper
bound uniformly, since $1+a\ge1/4$. Thus
$$
 \|\Delta\mathscr F\|_{X_{a-1}}+
 \|\Delta\phi\|_{X_{a+1}}
           \lesssim \|d_{\rm in}\|_{H^a}. \tag{G4}
$$
For the height use its gradient at outputs $k\ge1$.
The ball has zero initial difference since $J\ge1$, so integrate
the ball projection of the velocity on $I$. The spatial rows
of $\Delta\partial q(0)$ give the reverse for $\Delta\partial q$
since $d_{\rm in}$ is supported above $2^J$.

Write $K=[0,2^{-J}]$ or $[-2^{-J},0]$, and put
$\Theta_{\rm sp}=(\Theta_{ij})_{i,j=1}^3$. We show, after a
possible increase of the threshold to $J_1(A,q_*)\ge J_0$,
$$
 \|d_{\rm in}\|_{H^a}\lesssim\|\Delta\phi\|_{X_{a+1}(K)},\qquad
 \|d_{\rm in}\|_{H^a}\lesssim
               \|\Delta\Theta_{\rm sp}\|_{X_{a-1}(K)} . \tag{G5}
$$
As in [A14 (R2)](A14-01-recovery.md), integrate
$\partial_t U_{\rm sp}=\partial_x U_0$ from zero to
$\pm\delta 2^{-k}$ separately at each $k\ge J$.
The first-order remainder costs
$C\delta^2 2^{-k}\|P_k\partial_t U_0\|_{C_K L^2}$ for the
spatial slope. Divide by $\delta$ using the lower annular
gradient bound for the linear term, weight by $2^{ak}$ and
sum squares in norm. Together with the initial spatial rows,
$$
 \|d_{\rm in}\|_{H^a}
 \le C\delta^{-1}\left(\sum_{k\ge J}
       2^{2ak}\|P_k U_{\rm sp}\|_{C_K L^2}^2\right)^{1/2}
       +C\delta\|\Delta\partial q\|_{X_{a-1}(K)} .
$$
Absorb the last term by (G4) with a fixed small $\delta$.
The remaining sum gives the height comparison and is bounded
by the analogous sum of projected spatial gradients with
weight $a-1$. For the latter use (G3) at $k\ge J$ with
$C=Q^{-1/2}$ bounded below. The main term now controls the
gradient and the error costs at most
$C'2^{-J/4}\|d_{\rm in}\|_{H^a}$ by (T1) and (G3).
This is absorbed by choosing $J_1$ large enough, uniformly
throughout the displayed compact order interval.

For $5/4<a<s$ the upper bounds follow from A14 (T3)–(T4).
For the reverse repeat A14 (R2)–(R5) on $K$ with order $a$.
In (R3) the individual cutoff graphs remain smooth and only
the order $s$ input bound is needed. In (R4) the two powers
needed for summation are $a-1-1/8>0$ and $(m-1)/2-(a-1)>0$
for integer $m>2a$. Thus (R5) gives a remainder
$C_a\|d_{\rm in}\|_{H^{a-1/16}}$. Interpolate between the
already established order $5/4$ and $a$ to absorb it, or use
order $5/4$ directly when $a-1/16\le5/4$. The infinite label
passes by A13. Together with [A14 (2)–(3)](A14-01.md) this
extends the cutoff comparisons to all $a\ge-3/4$ with
$D\in\mathcal H^{\max(a,s)}$. Higher orders allow constants
depending on $a$ but no further increase of $J_1$.
