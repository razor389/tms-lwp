# D03c · The flow near an affine graph

22 December 2026 · [Stability](D03-stability.md) · [Smooth lifespan](D02-01.md) · [Conventions](../notes/notation.md)

## 1. Conditional conclusion

Keep a single affine plane and its normalized harmonic graph chart fixed,
with the compact plane bounds of the conventions. For a height $F$ use
ordinary traces $F[t]=(F(t),\partial_t F(t))$. Define
$$
 D=(F_0,F_1),\qquad \mathfrak b(D)=\|(F_1,\partial_xF_0)\|_{H^{4/3}},\qquad
 \mathcal H^s=H^s\times H^{s-1}.
$$
Assume D01a–b, D02 and D03a–b. For $7/3\le s\le19/8$ there is $c>0$,
uniform over the specified planes, such that data in $\mathcal H^s$ with
$\mathfrak b(D)<c$ have a solution on $[-1,1]$ of
$$
 \partial_\mu(\varrho U_q^\mu)=0,\qquad q=dF,\qquad F[0]=D . \tag{1}
$$
This equation is distributional, with the coefficients of the conventions.
It is the vertical equation on the normalized graph. We obtain a continuous
map into $C([-1,1],\mathcal H^s)$ for the ordinary traces. The graph remains
timelike with $Q(p+C^Tq)\ge Q_p/2$. The solution is unique among timelike
solutions of (1) with $F\in C H^s$, $\partial_t F\in C H^{s-1}$ on the same
interval. This uniqueness assertion requires a separate argument after
constructing the limit.

For two solutions from this data set put $\Delta F=F-\widetilde F$.
With $S,S_0$ as in D03b on either unit half $J$, we claim
$$
 \boxed{\quad
 \sup_J\|\Delta F[t]\|_{\mathcal H^{1/2}}
 +\|\Delta F\|_{S}+\|\Delta F\|_{S_0}
 \lesssim \|D-\widetilde D\|_{\mathcal H^{1/2}} .
 \quad} \tag{2}
$$
Smallness concerns the initial perturbation slope. No smallness is needed on
the $L^2$ norm of the height. Localization to arbitrary timelike data remains
separate.

## 2. Differentiation for smooth data

First take smooth Sobolev data, meaning membership in every $\mathcal H^m$
for positive integers $m$. Write $\Phi_t(D)=F[t]$ for the smooth solution.
By D02 §9 this solution exists on $[-1,1]$ if $\mathfrak b(D)\le c_{\rm sm}$.
Choose $c_{\rm sm}$ so the D03b hypotheses also hold on either half.
For smooth data in this ball take the straight line
$D_\theta=\widetilde D+\theta(D-\widetilde D)$, $0\le\theta\le1$.
Convexity gives a common smooth lifespan. Write $F_\theta$ for the solution
and $q_\theta=dF_\theta$. Estimates D02 (15), (17) give uniform bounds in every
$C H^m$ for $q_\theta$ over this fixed segment. They may depend on the high
norms of the endpoints. Integrating the time component controls the low
height for the same purpose.

With $\mathsf A^i$ from D02 §9, the slope quotient
$R_h=(q_{\theta+h}-q_\theta)/h$ satisfies
$$
 \partial_t R_h=\mathsf A^i(q_{\theta+h})\partial_i R_h+
 \int_0^1 d\mathsf A^i(q_\theta+\alpha hR_h)[R_h]\,d\alpha\,
              \partial_i q_\theta . \tag{3}
$$
Its initial value is independent of $h,\theta$. All coefficients and their
derivatives of fixed order are bounded on the segment, uniformly in $h$.
Indeed the intermediate slopes in the integral are convex combinations of
the two slopes. The symmetric energy of D02 §9, with prescribed coefficients
and a bounded linear term, gives $\sup_t\|R_h\|_{H^{m+1}}\le C_m$ for every
integer $m\ge0$. Here and below $C_m$ can depend on the segment.

Replace both arguments of the matrices in (3) by $q_\theta$. The error in
$C H^m$ is $O_m(|h|)$ by the mean value formula and the higher bounds just
obtained. For instance the principal error contains $hR_h$ times a smooth
coefficient times $\partial_i R_h$. Thus the difference of two quotients
has zero initial value and forcing $O_m(|h|+|h'|)$ in the same linear system.
Energy gives a limit with error $O_m(|h|)$ in $C H^m$. Recover the height
quotient by integrating its velocity with initial height $F_0-\widetilde F_0$.
Its limit $v_\theta$ solves D03b (9) by differentiating (1), with ordinary
data $D-\widetilde D$. This includes one-sided limits at the ends.

Apply D03b (12) to $v_\theta$. For $M$ equal steps in $\theta$, sum the
increments of $F_\theta$. Each equals $M^{-1}v_\theta$ at its starting
parameter, up to $O_m(M^{-2})$ in the ordinary trace norm of order $m$.
Take $m\ge3$ to control all norms in (2). Sending $M$ to infinity removes
the error and every constant depending on higher norms. This proves (2)
for smooth data with threshold $c_{\rm sm}$.

## 3. Summability in the top norm

Set $s_+=2+7/8=23/8$. Let $C_S\ge1$ bound all $S_l$ on the Sobolev spaces.
Choose $c$ so $C_S c<c_{\rm sm}$, allowing further decreases in §5.
Let $F^l[t]=\Phi_t(S_l D)$, $F^{-1}=0$, and $\Delta_l F=F^l-F^{l-1}$.
Put $c_l=\|P_lD\|_{\mathcal H^s}$ for $l\ge0$. Finite overlap gives
$\|c_l\|_{\ell^2}\lesssim\|D\|_{\mathcal H^s}$. By D02 (1) at $\sigma=7/8$,
$$
 \sup_t\|F^l[t]\|_{\mathcal H^{s_+}}
 \lesssim \|S_lD\|_{\mathcal H^{s_+}}
 \lesssim 2^{(s_+-s)l}\widetilde c_l,\qquad
 \widetilde c_l=\sum_{a\le l,\ a\ge0}2^{-(s_+-s)(l-a)}c_a . \tag{4}
$$
The $L^2$ height follows by integrating the velocity, and the remaining
terms are controlled by the slope. This uses high order propagation from
smooth truncated data under smallness only at the lowest slope order.

For spatial output $k$, (2) on the consecutive data and (4) respectively
give
$$
 \sup_t\|P_k\Delta_l F[t]\|_{\mathcal H^s}
 \lesssim
 \begin{cases}
  2^{-(s-1/2)(l-k)}c_l,& k\le l,\\
  2^{-(s_+-s)(k-l)}\widetilde c_l,&k>l .
 \end{cases} \tag{5}
$$
In the first case the initial difference is $P_lD$ and the output conversion
costs $2^{(s-1/2)k}$. In the second, apply (4) to both heights before
projection, using $2^{-(s_+-s)}\widetilde c_{l-1}\le\widetilde c_l$ for $l>0$.
The ball is included. Both geometric kernels are summable and
$s_+-s\ge1/2$. Hence for $L\le M$,
$$
 \left(\sum_k\sup_t
  \left\|P_k\sum_{l=L}^M\Delta_l F[t]\right\|_{\mathcal H^s}^2\right)^{1/2}
 \lesssim\left(\sum_{l\ge L}(c_l^2+\widetilde c_l^2)\right)^{1/2}.
$$
The right side tends to zero as $L\to\infty$. Plancherel gives convergence
of the ordinary traces in $C\mathcal H^s$ on the closed interval. Integration
identifies the limiting velocity. For smooth $D$ this limit is $\Phi_t(D)$
by (2). For all data the slopes converge in $C H^{s-1}$ and uniformly in
space and time. The coefficient margin and (1) pass to the limit, the latter
against compactly supported tests. In particular
$\sup_t\|q(t)\|_{H^{4/3}}\le C_0\mathfrak b(D)$ by the lowest D02 bound,
enlarging $C_0$ to cover both smooth and limiting solutions.

For data converging in $\mathcal H^s$, the sequences $c_l$ converge in
$\ell^2$ by the reverse triangle inequality on each block, as do
$\widetilde c_l$ by convolution. Thus the tails above are uniformly small.
For fixed $l$, (2) gives convergence of the truncated flows at half order.
The uniform bound (4) for fixed $l$ implies convergence at order $s$ by
interpolation. This proves continuity of the constructed flow. Passing
(2) to the limit is justified by the trace convergence and Sobolev embedding.
In particular any sequence of smooth data converging in $\mathcal H^s$
to data in the open ball gives the same limit.

## 4. A defect bound for a distributional solution

Let $G$ be any competing solution in the class of §1 and put $q=dG$ in
this section. On a closed time segment from zero assume
$E=\sup\|q(t)\|_{H^{4/3}}\le d_{\rm cmp}$ for a sufficiently small $d_{\rm cmp}$.
First justify using the solved equation. Write $\mathcal J(v)=\varrho_v U_v$.
The vector
$$
 M=(-\mathcal J^0(q)+\mathcal J^0(0),q_1,q_2),\qquad
 \partial_t M=(\partial_i\mathcal J^i(q),\partial_1 q_{\rm t},\partial_2 q_{\rm t})
$$
belongs to $C L^2$ with derivative in $C L^2$ by (1), the gradient
constraint and the spatial chain rule. Hence $M$ is $C^1$ into $L^2$.
The derivative of $-\mathcal J^0$ with respect to $q_{\rm t}$ is
$-\varrho a^2 H^{00}\gtrsim1$ by D03b §6. The map $q\mapsto M$ has a smooth
inverse near zero uniformly over the plane family. Both $q$ and $M$ are
continuous in time into $L^\infty$. Taking time difference quotients of
the inverse, the averaged derivative converges uniformly in space, so
$q\in C^1 L^2$ and the time chain rule holds.

By $d\mathcal J=\varrho a^2 H$ and equality of mixed derivatives, (1)
now reads $\partial_t q=\mathsf A^i(q)\partial_iq$ in $C L^2$. Write
$A^i$ for the first row of $\mathsf A^i$ and set
$$
 V(q)=(q_{\rm t},A^i(q)\partial_i q),\qquad
 A^i(q)\partial_iq
 =-\frac{2H^{0i}\partial_i q_{\rm t}+H^{ij}\partial_i q_j}{H^{00}} .
$$
Thus $\partial_t G[t]=V(q(t))$. D03b §7 gives the multiplier bounds on
$H^{\pm1/2}$ and also on $H^{1/3}$, using the same order zero and order one
bounds with geometric factors of exponents $1/3$ and $2/3$. The matrices
$\mathsf A^i(q)$ vary continuously in $L^\infty$ and their spatial gradients
in $L^3$ by the chain rule. Applying those multiplier bounds to coefficient
differences gives continuity of $\partial_t q$ in $H^{1/3}$. Consequently
$$
 \|\partial_t q\|_{H^{1/3}}+\|V(q)\|_{\mathcal H^{4/3}}\lesssim E,\qquad
 \|V(q)-V(r)\|_{\mathcal H^{1/2}}\lesssim\|q-r\|_{H^{1/2}} . \tag{6}
$$
In the second inequality $r$ is any other slope in the small coefficient
ball in $H^{4/3}$. For the term $A^i(q)\partial_i(q-r)$ use the negative
order multiplier. For the other term use
$$
 \|(A^i(q)-A^i(r))\partial_i r\|_{H^{-1/2}}
 \lesssim\|q-r\|_4\|\partial_x r\|_2 .
$$
All bounds hold on a fixed slightly larger ball when $d_{\rm cmp}$ is small.

Smooth the ordinary trace in space, $X_j(t)=S_jG[t]$. It is $C^1$ in
time into every integer Sobolev space for fixed $j$. Its defect satisfies
$$
\begin{aligned}
 X_j'(t)-V(S_j q(t))&=(0,R_j(t)),\\
 \|R_j(t)\|_{H^{-1/2}}
 &\le\|(S_j-1)V(q(t))\|_{\mathcal H^{1/2}}
      +\|V(q(t))-V(S_jq(t))\|_{\mathcal H^{1/2}}\\
 &\lesssim E\,2^{-5j/6}.
\end{aligned} \tag{7}
$$
Indeed the loss from $4/3$ to $1/2$ in (6) is exactly $5/6$ for both
terms. The first component of the defect is zero since the time derivative
commutes with the fixed spatial cutoff.

## 5. Transport to one terminal time

Choose $d_{\rm cmp}$ so $C_S d_{\rm cmp}$ and $C_0 C_S d_{\rm cmp}$ are strictly below $c_{\rm sm}$
and within the coefficient ball for (6). Then both $X_j(t)$ and the
ordinary traces of its exact smooth restarts of duration at most one are
admissible inputs for (2). In (6) the slope size of these restarts is at
most $C_0 C_S E$ by D02. All constants below are uniform in $j$.

For the competing trajectory, integrate the $H^{1/3}$ bound on $\partial_t q$
and interpolate with the $H^{4/3}$ bound. This gives
$$
 \|q(t+h)-q(t)\|_{H^{1/2}}\lesssim E |h|^{5/6}.
$$
The same holds for the restarted slopes. Thus (6) bounds the variation
of the time derivative of either state over a step by $CE|h|^{5/6}$ in
$\mathcal H^{1/2}$, using $S_j V(q)$ for the smoothed trajectory. Integrating
and using (7) for the derivative difference at the starting point gives
$$
 \|X_j(t+h)-\Phi_h(X_j(t))\|_{\mathcal H^{1/2}}
 \lesssim E |h|(2^{-5j/6}+|h|^{5/6}). \tag{8}
$$

Fix a terminal time $t_*$ on the segment, of either sign. For $m$ steps
$h=t_*/m$, $t_l=lh$, compare the states
$$
 Y_l=\Phi_{t_*-t_l}(X_j(t_l)).
$$
By smooth uniqueness and time translation,
$Y_l=\Phi_{t_*-t_{l+1}}(\Phi_h(X_j(t_l)))$. Apply the smooth estimate (2)
to this last evolution and the evolution defining $Y_{l+1}$. Each difference
costs at most a fixed multiple of (8). All $Y_l$ are evaluated on the
same time slice, so the Lipschitz constant enters just once. Summing gives
$$
 \|X_j(t_*)-\Phi_{t_*}(S_jD)\|_{\mathcal H^{1/2}}
 \lesssim E |t_*|\big(2^{-5j/6}+(|t_*|/m)^{5/6}\big). \tag{9}
$$
First send $m$ to infinity and then $j$ to infinity. By §3 the two terms on
the left converge to $G[t_*]$ and $F[t_*]$. Equality in the weaker space
identifies the two traces.

Finally decrease $c$ so $C_0 c<d_{\rm cmp}/2$ and $c<d_{\rm cmp}/2$. By continuity of
the competing slope the assumed bound by $d_{\rm cmp}$ holds initially. Equality
with the constructed solution improves it strictly throughout any such
segment. Extension by continuity proves equality on the entire common
interval from zero in $[-1,1]$. This proves uniqueness within the indicated
distributional class. We have made no assertion about less regular weak
solutions or about solutions that are large in every fixed normalized chart.
