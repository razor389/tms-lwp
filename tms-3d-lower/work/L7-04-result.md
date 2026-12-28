# L7-04 · Spacetime control from either face

24 December 2026 · [Card](L7.md) · [Conventions](../notes/notation.md)
· [Independent count](L7-01-count.md) · [M0.B](L7-02-endpoint.md)
· [Fresh review](L7-03-audit.md)

## Result

On a given smooth exact graph, (L7.1)–(L7.2) hold. The strict
improvement in (L7.3) holds for $\gamma>\sigma+\alpha/2$.
In particular at optical weight $\sigma=1/2$ the unweighted
initial slope suffices for **every** $2/3<\gamma\le3/4$.
There is a stronger estimate at equality with a separate
sequence norm. Unweighted (L7.3) at equality and (L7.4) on
exact graphs remain open.

Use the slice-preserving chart $y=C_p X$ renamed $(t,x)$,
$|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$,
$0<|J|\le1$, $J$ closed, $s=2+\gamma$, $2/3\le\gamma\le3/4$.
Write $q_l=P_l q$, $\mu_l=2^l$, including $l=0$. Use $dt,dx$,
positive component norms, and for any closed interval $K\subseteq J$
of length $h>0$ set
$$
 \begin{aligned}
 b_l(K)&=\mu_l\sup_K\|q_l\|_2+
             \sum_{\nu=0}^3\sup_K\|\partial_\nu q_l\|_2,\qquad
 H_\gamma(K)=\|(\mu_l^\gamma b_l(K))_l\|_{\ell^2},\\
 D_j(K)&=\sum_l\min(1,\mu_l/\mu_j)b_l(K),\qquad
 c_j(K)=\mu_j^\gamma D_j(K),\\
 B_\sigma^2&=\sum_l\mu_l^{2\sigma}\|q_l(t)\|_\infty^2,\qquad
 \mathcal I_\sigma(K)=\int_K B_\sigma^2\,dt,\qquad
 \mathcal I=\mathcal I_{1/2}.
 \end{aligned}
$$
Use the [L0 frame](L0-01-geometry.md) for $w_{ab}=\Theta(e_a,e_b)$,
$W_\gamma=\|w\|_{X_\gamma(J)}$ with the spatial block norm in the
conventions. Write
$$
 \beta=\frac1{1+\sigma},\quad \alpha=2\beta-1,\quad
 \gamma_\sigma=\sigma+\alpha/2,\quad
 r_\sigma=\frac2{1-\beta},\qquad 1/2\le\sigma<1 .
$$
Take either face $t_0$ of $J$, and set
$$
 e_{\rm in}=\|q(t_0)\|_{H^{1+\gamma}},\qquad
 Z_{\rm in}=\left\|\left(\sqrt{1+l}\,\mu_l^{1+\gamma_\sigma}
                 \|q_l(t_0)\|_2\right)_l\right\|_{\ell^{r_\sigma}} .
$$
Use $Z_{\rm in}$ only when $\gamma\ge\gamma_\sigma$.

* For $\gamma>\gamma_\sigma$ and $e_{\rm in}$ sufficiently small,
  $H_\gamma(J)+W_\gamma\lesssim e_{\rm in}$ and
  $\mathcal I_\sigma(K)\lesssim h^{2(\gamma-\sigma)}e_{\rm in}^2$.
* For $\gamma=\gamma_\sigma$ assume instead that $e_{\rm in}$ and
  $Z_{\rm in}$ are sufficiently small. The same propagation holds and
  $$
    \mathcal I_\sigma(K)
     \lesssim h^{2(\gamma-\sigma)}e_{\rm in}^2+h Z_{\rm in}^{r_\sigma}.
                                                                  \tag{1}
  $$
  At $s=8/3$, $\sigma=1/2$ this adds a sixth-power sum with
  weight $(1+l)^3$ on the $H^{5/3}$ blocks. A square sum with
  weight $1+l$ also suffices and is stronger.

In both statements the slope stays small with
$Q(p+C_p^Tq)\ge 3Q_p/4$. Constants and thresholds may depend on
the plane bounds, fixed cutoffs, $C_0\ge2$, $\sigma$, fixed norm
exponents, and on a lower bound for the strictly positive gap
when invoking the unweighted assertion. There is no dependence
on higher norms, sequence truncations, frequency, interval lengths,
time direction or the chosen smooth graph. The assertions are
a priori estimates on the interval of smooth existence.

## The comparison budget

For now suppose $E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$
small enough for L2 and L6. By [L0-01 (G1)–(G3)](L0-01-geometry.md)
the chart and its inverse are uniformly bounded,
$\|q\|_\infty\le C E$ and $|Q(p+C_p^Tq)-Q_p|\le C(E+E^2)$.
Choose $\varepsilon$ to make the latter at most $q_1/4$.
The source and geometric estimates in L6 hold on these same
slices. For $j\ge1$, $\lambda=2^j$, $0\le k\le j$, $M=2^k$ set
$$
 \begin{aligned}
 \Lambda_k&=\sum_l\min(M,\mu_l)\|q_l\|_\infty,\qquad
 \mathcal J_k(I)=\int_I\Lambda_k^2/M\,dt,\\
 A_k(I)&=M^{2\sigma-1}\mathcal J_k(I),\quad
 U_k(I)=M^2|I|/\lambda,\quad
 V_k^{\rm cost}(I)=(\lambda/M)\mathcal J_k(I).
 \end{aligned}
$$
Put $x_l=\mu_l^\sigma\|q_l(t)\|_\infty$. The square root
of the integrand of $A_k$ is exactly
$$
 M^{\sigma-1}\Lambda_k
 =\sum_{l\le k}2^{-(1-\sigma)(k-l)}x_l+
   \sum_{l>k}2^{-\sigma(l-k)}x_l .
$$
Young on sequences followed by integration gives
$$
 \sum_{k\ge0} A_k(I)\lesssim_\sigma\mathcal I_\sigma(I),\qquad
 \tfrac12\mathcal J_k(I)\le\mathcal J_{k+1}(I)\le2\mathcal J_k(I).
                                                                  \tag{2}
$$
The ratio uses $\Lambda_k\le\Lambda_{k+1}\le2\Lambda_k$.
In particular $\mathcal J_k\lesssim_\sigma M^{1-2\sigma}\mathcal I_\sigma$.
The constants lose summability as $\sigma\uparrow1$.

For any fixed $k$ the measure on $K$ with mass on $I$ given by
$$
 U_k(I)+V_k^{\rm cost}(I)+\mathcal I(I)
$$
is additive with continuous strictly increasing accumulation from
either end. If this mass is at most $c_0\le\min(1,\eta_0)$, then
$M(1+M|I|)/\lambda=M/\lambda+U_k(I)\le2$ and
$D^2=M|I|\mathcal J_k(I)=U_k(I)V_k^{\rm cost}(I)\le c_0^2$.
Thus all [L6](L6-04-result.md) budgets hold. Cutting at increments
$c_0$ and retaining only positive lengths gives closed pieces with
disjoint interiors. In each choose an interior $t_*$ with
$|I|\Lambda_k(t_*)^2\le2M\mathcal J_k(I)$ by averaging, also
when the integral vanishes. This choice is common to both signs
and all restrictions in L6. The coarse metric is
$\mathbf g_{d\mathsf S_kF}$, with future branch
$L'=H_{d\mathsf S_k F}du$, $L=bL'=T_{d\mathsf S_k F}+N_{d\mathsf S_k F}$.
The [L4 comparison](L4-04-result.md) uses aperture
$\min(1,(\lambda|I|)^{-1/2})$ and radius
$\max(\lambda^{-1},\sqrt{|I|/\lambda})\lesssim M^{-1}$.
Only the observations of the given field are summed. No
comparison wave is propagated through a change of anchor.

In particular the choice $k=\lfloor\beta j\rfloor$ gives
$U_k(I)\le\lambda^\alpha |I|$ and
$V_k^{\rm cost}(I)\lesssim_\sigma\lambda M^{-2\sigma}
\mathcal I_\sigma(I)\lesssim_\sigma\lambda^\alpha\mathcal I_\sigma(I)$
since $1-2\sigma\beta=2\beta-1$. Also
$\mathcal I(I)\le\mathcal I_\sigma(I)$. This proves (L7.1)
after choosing $c$ small. Cutting at increments $c\lambda^{-\alpha}$
of time plus $\mathcal I_\sigma$ costs at most
$1+c^{-1}\lambda^\alpha(h+\mathcal I_\sigma(K))$ pieces.
This argument permits many separated bursts as well as one
arbitrarily large value of the integrand.

## Summing the observations

Write $V_j=((\Theta(\cdot,e_b))_{b=0}^3,w,\Theta,\partial q,\lambda q)$,
$\partial=\partial_{t,x}$. Use smooth spatial output $P_j$ or
a fixed smooth profile in $1/2\le|\xi|/\lambda\le2$. For any
admissible partition into $N_j$ pieces, [L6-04 (1)–(2), (19)](L6-04-result.md)
on each piece gives
$$
 \begin{aligned}
 \lambda^{2\sigma}\|q_j\|_{L^2_K L^\infty_x}^2
 &\lesssim\lambda^{2\sigma}\sum_I
    \log(1+\lambda|I|)D_j(I)^2\\
 &\le\lambda^{2\sigma-2\gamma}c_j(K)^2
       N_j\log(1+\lambda h/N_j),\\
 \|P_jV_j\|_{L^{p_t}_K L^{p_x}_x}
 &\lesssim\lambda^{2/p_t}\min(N_j,\lambda h)^{1/p_t}D_j(K),
 \quad 2<p_t<\infty,\quad 1/p_t+1/p_x=1/2 .
 \end{aligned}                                                    \tag{3}
$$
The first line uses the row $\lambda q$ and divides by
$\lambda$ before squaring. The second uses concavity. The third
uses $\sum_I\min(1,\lambda|I|)\le\min(N_j,\lambda h)$ after
adding $p_t$-th powers. Endpoints have zero $dt$ measure. Thus
(L7.2) follows, with $N_j\log(1+\lambda h/N_j)\le\lambda h$
at short lengths. For an arbitrary locally $C^1$ one-form $G$
up to the faces with finite
$$
 \mathcal E_K(G)=\sup_K\|G\|_2+
   \|(\mathbf D^\alpha G_\alpha,dG)\|_{L^1_K L^2_x}
$$
the same third line holds with $G,\mathcal E_K(G)$ in place of
$V_j,D_j(K)$. The first observation for $P_jG$ costs
$\lambda\sqrt{N_j\log(1+\lambda h/N_j)}\mathcal E_K(G)$.
All spatial curl slots are included. The unit ball in both cases
uses fixed-scale Bernstein with cost $C h^{1/p_t}$ also at $p_t=2$.

The third line for the time Lorentz norm $L^{p_t,2}$ allows
the extra factor
$$
 C_{p_t}\min\{N_j^{1/2-1/p_t},
           (1+\log_+(\lambda h/N_j))^{1/2-1/p_t}\}.
$$
Indeed for $\lambda h\le N_j$ use the spatial Bernstein bound
from [L6-04 (18)](L6-04-result.md) or the full energy. Otherwise
the time supremum costs $C\lambda^{3/p_t}$ per input norm.
Split the decreasing rearrangement of the spatial norm at
$N_j/\lambda$. The earlier part costs $C\lambda^{2/p_t}N_j^{1/p_t}$
by the supremum. On the rest use Hölder for
$t^{1/p_t}f^*(t)$ in $dt/t$ with the ordinary $p_t$ bound.
Alternatively sum the local Lorentz squares by subadditivity
of the distribution function raised to $2/p_t$. See the
[independent count](L7-01-count.md) for tests of these summations.

## Choosing a different coarse scale at each output

Assume $X=\mathcal I_\sigma(K)\le1$. The additive cut argument
at any $k\le j$ gives
$$
 N_{j,k}\le1+c_0^{-1}\left(\mathcal I(K)+
      \frac{M^2}{\lambda}h+\frac{\lambda}{M}\mathcal J_k(K)\right).
                                                                  \tag{4}
$$
There is a choice $k=k(j)$ and a nonnegative sequence $R_j$ with
$$
 N_j\le C(1+\lambda^\alpha R_j),\qquad
 \|(R_j)_{j\ge1}\|_{\ell^{1/\beta}}\lesssim_\sigma h^{1-\beta} X^\beta .
                                                                  \tag{5}
$$
To see this, compare the last two costs of (4). When $X>0$
the ratio of the first of these to the second is
$$
 F_{jk}=\frac{2^{3k-2j}h}{\mathcal J_k(K)}.
$$
By (2) it increases by factors between four and sixteen as $k$
increases by one. If $F_{j0}>1$ take $k=0$. Both costs are at
most $h/\lambda$. If $F_{jj}\le1$ take $k=j$. Both are then
at most $\mathcal J_j(K)\lesssim_\sigma1$. Use $R_j=0$ in
these cases and also when $X=0$, taking $k=0$ then.
Otherwise take the last $k$ with $F_{jk}\le1$. We have
$1/16<F_{jk}\le1$. Each $k$ arises this way for at most two
integers $j$, since increasing $j$ by one divides the ratio by four.
At the selected index both costs are bounded by a constant times
$$
 U_k(K)^{1-\beta}\big(V_k^{\rm cost}(K)\big)^\beta
 =\lambda^\alpha h^{1-\beta} A_k(K)^\beta.
$$
Here the power of $M$ is $2(1-\beta)-2\sigma\beta=0$.
Use $R_j=h^{1-\beta}A_k(K)^\beta$ in this case and sum by (2).
This proves (5). A different argument in
[L7-02](L7-02-endpoint.md) at $\sigma=1/2$ allows the cutoff
to change also within a time partition.

In particular $1-\beta\ge\alpha$ for $\sigma\ge1/2$, so
**even before improving the bootstrap**
$$
 N_j\lesssim_\sigma 1+(\lambda h)^\alpha,\qquad
 \|P_j V_j\|_{L^{p_t}_K L^{p_x}_x}
 \lesssim h^{\alpha/p_t}
    \min(1,(\lambda h)^{(1-\alpha)/p_t})
       \lambda^{(2+\alpha)/p_t-\gamma}c_j(K).
                                                                  \tag{6}
$$
This uses $\min(N_j,\lambda h)$ in (3). The corresponding
one-form bound uses $\mathcal E_K(G)$ for $\lambda^{-\gamma}c_j(K)$.
For $\sigma=1/2$ one can see the count directly by taking
$M\simeq(\lambda^2/h)^{1/3}$ for $\lambda h\ge1$ and
$M=\lambda$ otherwise, since $\mathcal J_k(K)\lesssim1$.
In particular no graph estimate at a weight above $1/2$ is
needed for that choice.

## The positive sum

The exact kernel on $a_l=\mu_l^\gamma b_l(K)$ for $c_j(K)$ is
$$
 2^{-(1-\gamma)(j-l)}\quad(l\le j),\qquad
 2^{-\gamma(l-j)}\quad(l>j).
$$
In particular $\|c(K)\|_{\ell^2}\lesssim H_\gamma(K)$ by
Young, as in [L0-04 (8)](L0-04-result.md). Both directions
decay geometrically, including the ball. No supremum is moved
across the sum.

Suppose $\gamma\ge\gamma_\sigma$, put
$\Delta=\gamma-\gamma_\sigma$, $\vartheta=2(\gamma-\sigma)
=\alpha+2\Delta\in(0,1)$, and let
$z_j=\sqrt{1+j}\lambda^{-\Delta}c_j(K)$. For $X\le1$,
(3) and (5) give
$$
 \begin{aligned}
 X&\lesssim h^\vartheta H_\gamma(K)^2+\sum_{j\ge1} R_j z_j^2\\
  &\lesssim h^\vartheta H_\gamma(K)^2
      +h^{1-\beta}X^\beta\|z\|_{\ell^{r_\sigma}}^2,\\
 X&\lesssim h^\vartheta H_\gamma(K)^2+
                  h\|z\|_{\ell^{r_\sigma}}^{r_\sigma}.            \tag{7}
 \end{aligned}
$$
Indeed the ball costs $C h b_0(K)^2$. Bound the logarithm by
$\log(1+\lambda h)$, keeping it with the constant term in the
count to use $\lambda^{-\vartheta}\log(1+\lambda h)\lesssim
h^\vartheta$. For the rest use $\log(1+\lambda h)\lesssim1+j$
and $\alpha-\vartheta=-2\Delta$. Apply Hölder since
$\beta+2/r_\sigma=1$, then Young to absorb $X/2$.
In the strict case one also gets (L7.3) directly from the
**first** line since $\sup_j R_j\lesssim1$ and
$\sup_{j\ge1}(1+j)2^{-2\Delta j}\lesssim1+\Delta^{-1}$.
Thus the right side in that test is quadratic even before
assuming small initial data. At equality this supremum is infinite.

## Return to the trace

Assume temporarily $E\le\varepsilon$ and
$\mathcal I_\sigma(J)\le\eta\le1$. By (1), (9)–(10) of
[L2-04](L2-04-result.md) with $\mathcal I(J)\le\eta$,
$$
 E\lesssim H_\gamma(J),\qquad
 H_\gamma(J)+W_\gamma\lesssim e_{\rm in},\qquad
 \|z\|_{\ell^{r_\sigma}}\lesssim Z_{\rm in}.                       \tag{8}
$$
For the first bound use the slope term and the upper and lower
square bounds for smooth spatial blocks, which follow from
Plancherel, finite overlap and their sum one.
For the last estimate, L2 also applies with $\gamma_\sigma$
in place of $\gamma$, since $2/3\le\gamma_\sigma\le\gamma$ and
the slope is small there. Choose the L2 weights
$2^{-\nu|l-m|}$ for $0<\nu<1/4$ fixed, separately at each $m$.
The gap in L2 is at least $1/4-\nu$. Keeping only index $m$ on
the left and majorizing the right square norm by an absolute
sum yields
$$
 \mu_m^{\gamma_\sigma} b_m(J)\lesssim
 \sum_l 2^{-\nu|l-m|}\mu_l^{1+\gamma_\sigma}\|q_l(t_0)\|_2 .
$$
Compose with the kernel above at $\gamma_\sigma$, using
$b_m(K)\le b_m(J)$. The ratio of the polynomial weights is at
most $\sqrt{1+|j-l|}$, which preserves summability on both
geometric kernels. Young proves (8).
In the strict case $Z_{\rm in}\lesssim_\Delta e_{\rm in}$ by
the same bounded weight as in (7) and $\ell^2\subset\ell^{r_\sigma}$.

For the capped alternative in L7.B take
$\omega_l=((8+\min(l,L))/(8+L))^{1/2}$. Each forward step
has ratio at most $\sqrt{9/8}<2^{1/8}$, a backward step at
most one. Thus $\kappa\ge1/8$ in L2. Multiply back by
$\sqrt{8+L}$ and pass by monotone convergence. This propagates
the weighted square norm, and (3) with $N_j\lesssim\lambda^\alpha$
gives the quadratic bound with that norm at equality.
The conditions differ already on positive input sequences
$\mu_l^{1+\gamma_\sigma}\|q_l(t_0)\|_2$ of order
$(1+l)^{-3/4}$. They are in $\ell^2$, and after multiplication
by $\sqrt{1+l}$ they belong to $\ell^{r_\sigma}$ since
$r_\sigma>4$, while their weighted square sum diverges.

Fix the profiles for the finite set of estimates under use,
$C_0$ and L6 thresholds, the L2 gaps, then the common small
$\varepsilon$ for the coefficient ball and these estimates.
Fix $0<\eta\le1$. Equations (7)–(8) give
$$
 E\le C e_{\rm in},\qquad
 \mathcal I_\sigma(K)\le C(h^\vartheta e_{\rm in}^2+h Z_{\rm in}^{r_\sigma}).
$$
Choose the data so the first upper bound is at most
$\varepsilon/2$ and the second at $h=1$ is at most $\eta/2$.
For $\Delta>0$ smallness of $e_{\rm in}$ alone suffices and
$h\le h^\vartheta$. This gives strict improvement. The same
constants work on every interval starting at $t_0$. Both
bootstrap quantities are continuous along these intervals,
the second by uniform convergence using the smooth higher norms
and Bernstein. Their initial values are $e_{\rm in},0$.
There is no first exit through either threshold or through
$Q=Q_p/2$. This works from either face and proves (1).
Using any subinterval $K$ in the resulting bounds does not
require restarting the bootstrap there.

## Finite time exponents and the older restriction

Under the assumptions for (6) put $d_*=(2+\alpha)/p_t$.
Equation (6) gives absolute summation when $\gamma>d_*$ by
Cauchy–Schwarz and geometric decay. At $\gamma=d_*$ the
ordinary mixed norm of each fixed field in
$((\Theta(\cdot,e_b))_b,w,\Theta,\partial q)$ is still bounded
by $C h^{\alpha/p_t}H_\gamma(K)$. Indeed for $2\le z<\infty$
one has $\|f\|_z^2\lesssim_z\sum_j\|P_jf\|_z^2$ here.
To verify it, telescope $\int|\mathsf S_j f|^z$ from the ball.
Taylor expansion about $\mathsf S_{j-1} f$ costs
$C_z\|f\|_z^{z-2}\|P_j f\|_z^2$ for the integrated remainder.
In the linear term represent $P_jf$ as $\lambda^{-1}$ times
a spatial divergence of smooth annular multipliers on $P_j f$,
using $-\mathrm i\zeta/|\zeta|^2$ at $\zeta=\xi/\lambda$.
Integrate by parts onto the first derivative of the power.
The cost is
$$
 C_z\|f\|_z^{z-2}\|P_jf\|_z
          \sum_{l<j}2^{l-j}\|P_l f\|_z .
$$
The ball costs $C_z\|f\|_z^{z-2}\|P_0 f\|_z^2$. Use Young
and divide, with zero norm trivial. The integrations hold by
$L^z$ approximation from smooth compact inputs, since all
finite pieces are bounded operators and $\mathsf S_j f\to f$
in $L^z$. The fields are in these spaces by smooth Sobolev
regularity, (G2) of L0-01 and bounded coefficients. Apply
Minkowski in $L^{p_t/2}_K$ after this spatial inequality.

For $p_t=3$ the strict absolute sum has second condition
$\gamma>(2+\alpha)/3$ in addition to $\gamma>\gamma_\sigma$.
These two thresholds, increasing and decreasing respectively
in $\sigma$, meet at
$$
 6\sigma_*^2+\sigma_*-3=0,\quad
 \sigma_*=(\sqrt{73}-1)/12,\qquad
 2+\gamma_*=(25-\sqrt{73})/6 .
$$
The positive sum at this joint equality requires the additional
input in (1) by our argument. With it the spatial square bound
does give $L^3_KL^6_x$ there. For $\gamma>\gamma_*$ both
strict inequalities can be used at $\sigma_*$. At $11/4$
one can also use $\sigma=11/18$, giving gaps $19/1044$ and
$1/348$. At $8/3$ the choice $\sigma=1/2$ gives a power
$\lambda^{1/9}$ in (6) at $p_t=3$, or $\lambda^{2/9}$ after
squaring at unit length. This calculation concerns one way
of bounding the potential. See the [separate product argument](M0-09-result.md)
for a different use of (6).

## M0.B and equality in the numerical estimates

Here is a second test, complementary to the sparse examples of
[L7-02](L7-02-endpoint.md). Fix $\gamma=\gamma_\sigma$ in
range, $r=r_\sigma$, $J=[0,1]$, and small $\delta>0$.
Take nonnegative **numbers**, constant in time, at all indices
$0\le l\le n$, zero above them,
$$
 a_l=\mu_l^\gamma b_l=\delta(1+l)^{-1/2-1/r},
 \qquad x_l^2=\frac{\delta^r}{1+l},\qquad
 d_l=\mu_l^{-\sigma}x_l .
$$
Form all budgets with $d_l$ replacing $\|q_l\|_\infty$.
On every admissible piece of length $d$ at every $k\le j\le n$,
$j\ge1$, use $M^{2\sigma-1}\mathcal J_k\ge d x_k^2$ and the
length cap. Thus
$$
 d\le C\min\left(\frac{\lambda}{M^2},
          \frac{M^{2\sigma}(1+j)}{\lambda\delta^r}\right)
 \le C\lambda^{-\alpha}\left(\frac{1+j}{\delta^r}\right)^\beta
 =:d_*' .
$$
Take powers $1-\beta,\beta$ respectively for the second inequality.
Since $d/\log(1+\lambda d)$ increases and
$\log(1+\lambda d_*')\gtrsim 1+j$, this gives
$$
 \frac{d x_j^2}{\log(1+\lambda d)}
 \lesssim\lambda^{-\alpha}(\delta^r)^{1-\beta}(1+j)^{\beta-2}
 =\lambda^{2\sigma-2\gamma}a_j^2
 \le\lambda^{2\sigma-2\gamma}c_j^2.                             \tag{9}
$$
This includes arbitrarily short intervals. The ball has
$x_0\le b_0$, and $x_j\lesssim\lambda^{\sigma+1/2-\gamma}a_j$
by exponential growth of that frequency factor. Thus the
corresponding slope Bernstein tests also hold. Even the scalar
positive-measure variant of (9) follows by using
$m_T/m_{1/\lambda}\le 1+\lambda d_*'$ and monotonicity of
$u/\log(1+u)$.

For fixed small $\eta>0$ take $n$ to be the first integer with
$\sum_l x_l^2\ge\eta/2$. For small $\delta$ the sum is at most
$\eta$, while $\log(1+n)\simeq\eta/\delta^r$.
Then $\|a\|_{\ell^2}\lesssim\delta\to0$. Also $c_n\lesssim a_n$
by the geometric kernel, so $x_n^2/c_n^2\gtrsim
\delta^{r-2}(1+n)^{2/r}\to\infty$.
The decreasing sequence $\sqrt{1+l}\,a_l$ has
$\ell^{r,v}$ quasi-norm comparable to
$\delta(1+\log(1+n))^{1/v}$ for $r\le v\le\infty$.
This follows by summing the $v$-th powers of
$(1+l)^{1/r}\sqrt{1+l}\,a_l$ against $(1+l)^{-1}$,
or taking the supremum. The norm tends to zero for every $v>r$.
The strong $r$-power sum stays comparable to $\eta$. If a
vanishing strong norm is desired instead, one may take target
mass $\eta=\delta$ in the construction. The ratio to
$\|a\|_{\ell^2}^2$ then still diverges.

Thus the scalar inequalities alone do not imply an unweighted
bound or allow this weakening of the sequence hypothesis.
These arrays prescribe neither functions satisfying the graph
equation nor matching Cauchy traces. The independent restarts
of L7-02 (8)–(9) have a separate limitation of the same kind.
The first missing positive estimate at $8/3$ remains
$$
 \sum_j\mu_j\|q_j\|_{L^2_J L^\infty_x}^2
       \stackrel{?}{\lesssim} H_{2/3}(J)^2
$$
for the **same exact graph** under the small mass bootstrap.
A proof would require more information than (9) and the count.
Nothing here constructs a graph or proves uniqueness or
continuous dependence for rough data.

## Local versions and comparisons

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L7.md) | A–C | B359D4E548DC |
| [Conventions](../notes/notation.md) | Normalized chart, blocks | F19C3033D2F3 |
| [Frame](L0-01-geometry.md) | (G1)–(G5) | C4F7A45D3F07 |
| [Sequence estimate](L0-04-result.md) | (8) | D3AA92EC7352 |
| [Trace](L2-04-result.md) | (1), (9)–(10) | D13B131FD99B |
| [Comparison](L4-04-result.md) | (1) and signs, aperture and radius | 490EEDC2A1A4 |
| [Observation](L6-04-result.md) | (1)–(2), (18)–(19) | 314073B00788 |
| [M0](M0.md) | Conditional count and B | BABAB7C2EDEA |
| [Adaptive partitions](L7-02-endpoint.md) | (1)–(9) | 4A7842805A0A |
| [Earlier powers](../../work/M1-02.md) | The independent cost of the time partition | CFB57C4F2015 |
| [Two-dimensional comparison](../../tms-2d/tex/initialbounds.tex) | eq:ibcount, eq:ibimprove | 4DDFF4849CBF |
| [Shared arithmetic](../../tools/scales.py) | $s=8/3$, $\sigma=1/2$ | 3C2D7010F297 |
