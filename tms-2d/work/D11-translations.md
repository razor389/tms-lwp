# D11c · Translations of the field and its source

22 December 2026 · [Increments](D11-increments.md) · [Original translations](D02-01.md)

## 1. Translation at every smaller scale

Assume D11a (1) and use $w,F_{\rm src},b_l$ as in D11b.
Thus $F_{\rm src}$ denotes either $\mathcal S$ or $\varrho\mathcal S$.
For $j\ge0$ and $0<\theta\le1$ define
$$
 \Omega_j(\theta)=\sum_{l\ge0}2^{\sigma(j-l)}
        \min(1,\theta 2^{l-j})h_l,\qquad
 \mathfrak d_j(\theta)=r_j^\sigma\Omega_j(\theta).
$$
For a constant spacetime displacement $h=(\tau,z)$ put
$\delta_h V(t,x)=V(t+\tau,x+z)-V(t,x)$.

**Proposition.** For all subintervals $I\subset J$,
$|h|\le C_0\theta r_j$, and $1/3\le\sigma\le7/8$, one has
$$
\begin{aligned}
 \|(\Omega_j(\theta))_{j\ge0}\|_{\ell^2}
        &\lesssim \theta^\sigma H_\sigma,\\
 \sup_{t,t+\tau\in I}\|\delta_h w(t)\|_2
        &\lesssim \mathfrak d_j(\theta),\\
 \int_{I\cap(I-\tau)}\|\delta_h F_{\rm src}(t)\|_2\,dt
        &\lesssim \mathfrak d_j(\theta)\int_I B^2\,dt,\\
 \|\delta_{(0,z)}F_{\rm src}(t)\|_2
        &\lesssim \mathfrak d_j(\theta) B(t)^2\qquad(t\in J).
\end{aligned} \tag{1}
$$
An empty intersection contributes zero. The constants may
depend on $C_0$ and the fixed choices in D11a. The sequence
$h_l$ is computed once on $J$. In particular it is independent
of the interval $I$ and of the displacement. The third line
fixes $h$ before taking the integral. These conclusions give
D02 (5)–(6) with $B^2$ alone.

## 2. Summation with the original approximants

Put $a=\theta r_j$ and $\omega_l(a)=\min(1,a\mu_l)$. Then
$$
 \mathfrak d_j(\theta)=\sum_{l\ge0}\omega_l(a)b_l .
$$
The kernel taking $h_l$ to $\Omega_j(\theta)$ is, for
$n=l-j$, the minimum of $\theta 2^{(1-\sigma)n}$ and
$2^{-\sigma n}$. Split at $n=\log_2(1/\theta)$.
Both geometric sums are bounded by $C\theta^\sigma$
since $\sigma\ge1/3$, $1-\sigma\ge1/8$. Extend by zero
below the unit ball and use discrete Young. This proves
the first line of (1), uniformly even as $\theta$ decreases
to zero.

For any one increment $V$ and $a\mu_l\le1$, integrate the
derivative on the segment between the arguments. In the
space norm translation by a constant preserves $L^2$.
For the time integral each $t\mapsto t+s\tau$, $0\le s\le1$,
takes $I\cap(I-\tau)$ into $I$ with Jacobian one. This
uses that $I$ is an interval, for either sign of $\tau$.
For $a\mu_l>1$ estimate the two values. Thus
$$
 \int_{I\cap(I-\tau)}\|\delta_h V(t)\|_2\,dt
    \lesssim \omega_l(a)\int_I [V]_{l,2}\,dt .
$$
The corresponding time supremum uses $\sup_I [V]_{l,2}$.
For $\tau=0$ the argument is on the given slice and needs
only spatial derivatives. Apply these two variants to D11b
(4) and its spatial version for the second and last lines
of (1).

For the third line it remains to sum the last term in D11b
(4). On each slice put $\alpha_m=\mu_m\|q_m(t)\|_2$.
We have $\alpha_m\le b_m$ and $\alpha_m\lesssim E\mu_m^{-1/3}$.
The weights $\omega_l(a)$ are increasing. Hence
$$
\begin{aligned}
 \sum_{l\ge0}\omega_l(a)\mathcal T_l(t)
    &=\sum_{m\ge1}(\alpha_m)^2\sum_{0\le l<m}\omega_l(a)\\
    &\lesssim E\sum_{m\ge1} m\,2^{-m/3}\omega_m(a)b_m
      \lesssim E\mathfrak d_j(\theta).
\end{aligned} \tag{2}
$$
One can avoid the factor $m$ altogether. By Cauchy–Schwarz,
$\mathcal T_l\lesssim E\mu_l^{-1/3}\sum_{m>l}b_m$.
Use $\omega_l(a)\le \omega_m(a)$ for $l<m$ and sum $2^{-l/3}$.
Either proof permits the time integral with exactly $B(t)^2$.
The telescoping series converge absolutely in the required
norms by the same bounds with $\omega_l=1$. The estimates hold
through both time faces without extension. This completes
the first proof.

## 3. A second proof by changing the time rows

There is a different family of approximants for which the
full scaled bound with just $B^2 b_l$ holds at each level.
We give this proof since it avoids a bound for the second
time derivative of a projected slope.

For a fixed final level $l$ put $V_l^0=J^i(s_l)\partial_i s_l$.
In the **explicit rows** on the right of D11b (2) at all
$k\le l$ use
$$
 Z_{i,k}^{[l]}=\partial_i s_k,\qquad
 Z_{0,k}^{[l]}=S_k V_l^0,\qquad Z_{\alpha,-1}^{[l]}=0 . \tag{3}
$$
Replace $\partial_\alpha v,\partial_\alpha v_-$ by
$Z_{\alpha,k}^{[l]},Z_{\alpha,k-1}^{[l]}$.
Starting at zero gives an array $\widehat D_k^{[l]}$.
Keep every other factor in the recurrence unchanged.
Define
$$
 \widehat F_l=\mathfrak A(s_l,Y_l)
                   [\widehat D_l^{[l]},\Theta^{[l]}],\qquad
 \widehat F_{-1}=0 .
$$
These are algebraic approximations to the source. In general
$S_k V_l^0\ne\partial_t s_k$. All differentiations of the
functions in (3) use the true $\partial_t s_l=S_l\partial_t q$.
As $l$ increases, $V_l^0\to\partial_t q$ in every fixed
spatial Sobolev norm by smoothness. In the difference from
the true recurrence each row error is thus $o(1)$ in $L^2$
uniformly in $k\le l$ and time. Each carries a factor bounded
by $C d_k$, and the transition products are bounded.
Consequently
$$
 \|\widehat D_l^{[l]}-D_l\|_{C_JL^2_x}
       \lesssim E\|V_l^0-\partial_t q\|_{C_JL^2_x}=o(1).
$$
Smooth boundedness of $\Theta^{[l]}$ for this graph
proves $\widehat F_l\to F_{\rm src}$ in $C_J L^2_x$.
Higher norms enter only this identification.

## 4. The retained rows

Fix a time. Write $c_n=\mu_n^{1/2}d_n$ and define
$$
 c'_k=\sum_{n\ge0}2^{-|n-k|/2}c_n,\qquad
 c''_k=\sum_{n\ge0}2^{-|n-k|/2}c'_n,\qquad
 p'_k=\mu_k^{1/2}c'_k,\quad p''_k=\mu_k^{1/2}c''_k .
$$
Both sequences $c',c''$ have $\ell^2$ norm at most $CB$.
Also $p'_k,p''_k\lesssim L_k$ by convolving the pointwise
bound $c_n\lesssim E\mu_n^{1/6}$. By the proof of D11a (4)
we have $\|\partial s_k\|_\infty\lesssim p'_k$. Therefore
for $k\le l$,
$$
 [q_k]_{l,\infty}\lesssim p'_k/\mu_k,\qquad
 [Z_{\alpha,k}^{[l]}]_{l,\infty}\lesssim p''_k . \tag{4}
$$
The first uses $\partial q_k=\partial s_k-\partial s_{k-1}$.
For the spatial rows the second follows from Bernstein,
including the mixed derivative. To see it for the time row,
write $A=J^i(s_l)$. The bounds
$$
 [A]_{l,\infty}\lesssim1,\qquad
 [\partial_i A]_{l,2}\lesssim E,\qquad
 [\partial_i A]_{l,\infty}\lesssim L_l
$$
use D11a (4), spatial Bernstein and the chain rule. In the
middle bound use $\|\partial_t s_l\|_2\lesssim E$ from the
solved equation on the original graph, then spend $\mu_l$
on the additional spatial derivative.

Expand $\partial_i s_l$ into blocks at $n\le l$. For $n\le k$
the cost in $[S_k(A\partial_i q_n)]_{l,\infty}$ is $C p'_n$.
For $k<n\le l$ write
$$
 S_k(A\partial_i q_n)=\partial_i S_k(Aq_n)-S_k((\partial_i A)q_n).
$$
The two costs are $C\mu_k p'_n/\mu_n$ and
$C\mu_k E p'_n/\mu_n$, the latter by $L^2$ to $L^\infty$.
After summation this is (4). The argument commutes only
constant derivatives through $S_k$.

For $m\le l$ summing the recurrence now gives
$$
 [\widehat D_m^{[l]}]_{l,\infty}\lesssim\min(B^2,E L_l).
 \tag{5}
$$
Indeed at scale $l$ the transition differs from identity by
at most $C p'_k/\mu_k$ in the scaled norm. These costs sum to
$O(E)$ by the second branch of $L_k$. The additive terms
cost $C(p'_k/\mu_k)(p''_k+p''_{k-1})$ with the missing term
at $k=0$ set to zero. Their sum is $O(B^2)$ by Cauchy–Schwarz
on $c',c''$, and also $O(E L_l)$. All estimates in the
scaled norms use the product rule with the identity transition
kept separate.

## 5. Changing the final level

Subtract $\widehat D_{l-1}^{[l-1]}$ from $\widehat D_l^{[l]}$
in two steps. The last transition at fixed $l$ costs
$$
 [\widehat D_l^{[l]}-\widehat D_{l-1}^{[l]}]_{l,2}
           \lesssim \mu_l^{-1}b_l L_l
$$
by placing $q_l$ in scaled $L^2$ and using (4)–(5). For $l=0$
this suffices. For $l\ge1$ the remaining change is in the
time rows at $k<l$. We claim
$$
 [S_k(V_l^0-V_{l-1}^0)]_{l,2}
    \lesssim\mu_l^{-1} b_l(\mu_k+L_l). \tag{6}
$$
The coefficient increment times $\partial_i s_{l-1}$
costs $C\mu_l^{-1}b_l L_l$. In $S_k(J^i(s_l)\partial_i q_l)$
integrate by parts as in §4, now taking $q_l$ in scaled
$L^2$ and $\partial_i J^i(s_l)$ in scaled $L^\infty$.
The derivative on $S_k$ costs $\mu_k$. This gives (6)
also at the ball.

The difference of the two recurrences through $l-1$ is
linear in these row changes. Multiply (6) by $C p'_k/\mu_k$
and sum, including the row at $k-1$ in the same bound,
$$
 [\widehat D_{l-1}^{[l]}-\widehat D_{l-1}^{[l-1]}]_{l,2}
 \lesssim \mu_l^{-1} b_l
             \sum_{k<l}\frac{p'_k}{\mu_k}(\mu_k+L_l)
 \lesssim \mu_l^{-1} b_l L_l .
$$
Here $\sum_{k<l} p'_k\lesssim L_l$ and
$\sum_k p'_k/\mu_k\lesssim E$. Thus the same bound holds
for the full increment. Using (5) and D11b (5) in the product for
$\widehat F_l$ gives
$$
 [\widehat F_l-\widehat F_{l-1}]_{l,2}
 \lesssim b_l\big(\mu_l^{-1}B^2 L_l+\mu_l^{-1}L_l^2+B^2\big)
 \lesssim b_l B^2 . \tag{7}
$$
Apply the segment argument in §2 directly to (7) to recover
(1). In this proof (6) pays for every earlier time row that
changes when a new scale is added. Using only the final
transition would omit those terms.
