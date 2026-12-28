# D18b · Differentiation and integration in the data

23 December 2026 · [Statement and equations](D18-segment.md) · [Symmetrizer](D14-energy.md)

## 1. A bound at fixed smoothness

Use D18a §§2–3, with $r=m-1$ and $M$ as there. Consider
on $I$ the smooth system
$$
 \partial_t Z=A^i(q^\circ)\partial_i Z+B Z+f .
$$
Here $q^\circ$ denotes either of the exact slopes $q,q'$,
and $B Z$ is either $DA^i(q)[Z]\partial_i q$ or
$A_1^i[Z]\partial_i q$. In the second case the derivative
is averaged as in D18a (6). For $0\le l\le r+2$ integer,
$$
 \sup_I\|Z(t)\|_{H^l}
       \lesssim_{m,M}\|Z(0)\|_{H^l}+\|f\|_{L^1_I H^l}. \tag{1}
$$
For the proof use the symmetrizer $\mathsf S(q^\circ)$ of
D14a (4) and the symmetric $\mathsf B^i=\mathsf S A^i$.
With $Z_\alpha=\partial_x^\alpha Z$,
$$
\begin{aligned}
 \mathcal E_l&=\sum_{|\alpha|\le l}
            \int Z_\alpha^T\mathsf S Z_\alpha\,dx
              \simeq\|Z\|_{H^l}^2,\\
 \mathcal E_l'&=\sum_{|\alpha|\le l}\int
    \big(Z_\alpha^T(\partial_t\mathsf S-\partial_i\mathsf B^i) Z_\alpha
              +2 Z_\alpha^T\mathsf S f_\alpha\big)\,dx ,\\
 f_\alpha&=\partial_x^\alpha(BZ+f)+
     \sum_{0<\beta\le\alpha}\binom\alpha\beta
       \partial_x^\beta A^i(q^\circ)\partial_i Z_{\alpha-\beta}.
\end{aligned}
$$
The integration by parts uses spatial exhaustion and
finite Sobolev norms. In particular the commutator is
empty at order zero and never uses more than $l$
derivatives of $Z$. The time derivative of $\mathsf S$
is $D\mathsf S(q^\circ)[A^i(q^\circ)\partial_i q^\circ]$.

By D18a (5) and $H^2_x\subset L^\infty_x$, all slope
derivatives through order $r+3$ in space are bounded
in $L^\infty$. This applies also to the intermediate
slopes by convexity. Composition gives bounds in
$W^{r+2,\infty}$ for $A^i,B$, uniformly in $\eta,\theta$.
Thus
$|\mathcal E_l'|\lesssim_{m,M}
  \mathcal E_l+\mathcal E_l^{1/2}\|f\|_{H^l}$.
Integrate the inequality for $(\mathcal E_l+\epsilon^2)^{1/2}$
in either direction, then let $\epsilon$ decrease to zero.
This proves (1).

## 2. The height and the parameter endpoints

Apply (1) to D18a (6) at order $r+2$ to get
$$
 \sup_I\|W\|_{H^{r+2}}\lesssim_{m,M}\|q[D_*]\|_{H^{r+2}} .
$$
The right side of D18a (8) has $H^r$ norm at most
$C_{m,M}|\eta|\|W\|_{H^{r+2}}^2$ at each time.
Indeed after distributing derivatives place one $W$
in $W^{r,\infty}$ and the other in $H^{r+1}$.
The coefficient with $\partial_i q$ is bounded in
$W^{r,\infty}$. Use (1) at order $r$ with zero data.
This controls $dR$. Since $R(0)=0$, integrating its
time component in $L^2$ gives the missing ball in the
height estimate. Together these prove D18a (4), including
$m=1$. In particular the derivative has the full ordinary
data $D_*$, including the prescribed height.

Take the quotient at $\theta+\eta$ with step $-\eta$.
It is the same function $G$. Subtracting the two bounds
D18a (4) gives
$$
 \sup_I\|v_{\theta+\eta}[t]-v_\theta[t]\|_{\mathcal H^m}
      \lesssim_{m,M} |\eta|\|q[D_*]\|_{H^{r+2}}^2 .
$$
This includes both one-sided limits. On a partition of
$[0,1]$ the differences of the nonlinear solutions telescope.
The sum of the errors from replacing the increments by
the left endpoint derivative times the step is bounded
by the mesh size times $C_{m,M}\|q[D_*]\|_{H^{r+2}}^2$.
It follows in every $C(I,\mathcal H^m)$ that
$$
                  \Delta F[t]=\int_0^1 v_\theta[t]\,d\theta .
                  \tag{2}
$$
In particular (2) gives the same identity for the heights
in both mixed spaces by spatial embedding with $m=2$.
The norms controlling this passage can depend on the
segment. They no longer occur in (2).

## 3. The estimate at half a derivative

Apply D17a (1) on each half of $I$ from zero. With the
ordinary traces in D17b (3) this gives
$$
 \sup_{t\in I}\|v_\theta[t]\|_{\mathcal H^{1/2}}
                       \lesssim\|D_*\|_{\mathcal H^{1/2}} .
$$
Use it again with $J=K$ in D17a, prescribing data at
any one $s\in K$. The hypothesis at either face now
holds since $\sup_I\|q_\theta\|_{H^{4/3}}\lesssim c$
by D14a (2). This covers observation intervals that
avoid zero and those that cross zero. The normal data are
$$
 (w_\theta,\pi_{w_\theta})
    =(a_\theta v_\theta,\ a_\theta^{-1}\pi^V_{v_\theta}
                                  +v_\theta\pi_{a_\theta}) .
$$
These momenta include the shift of the particular graph.
D17b (3) estimates them uniformly, and $a_\theta^{-1}$
is bounded for the return from $w_\theta$ to $v_\theta$
in either mixed norm. Therefore
$$
 h^{-1/20}\|v_\theta\|_{S(K)}
     +h^{-3/56}\|v_\theta\|_{S_0(K)}
              \lesssim\|D_*\|_{\mathcal H^{1/2}} .
$$
Integrate with (2) and use Minkowski to obtain D18a (1).
The integrated fields in (2) are vertical and have
ordinary velocities. In particular no single normal
momentum for two different metrics is being used.

In the block estimate the spatial projection acts on
$a_\theta^{-1}w_\theta$. The pointwise bound on
$a_\theta^{-1}$ alone does not justify transferring that
estimate. We treat the multiplication in D18c.
