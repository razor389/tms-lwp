# A16-01 · Products and a spatial commutator

22 December 2026 · [Free estimates](A16-01-free.md) · [Normal variation](A16-01-normal.md) · [Result](A16-01.md)

Keep (C1) and the notation of [F2](A16-01-free.md).
In particular
$$
 s=7/4,\quad r=3/4,\quad r_0=r-1/128,\quad
 \sigma=11/18,\quad \omega=1-\sigma,\quad
 B=1+\sum_{j\ge0}2^{\sigma j}\|P_j q\|_\infty,\quad
 Z(F)=\sup_j2^{-\omega j}\|P_j F\|_\infty .
$$
The last two quantities are evaluated on a slice. In addition
to (C1), [A13 (2)](A13-01.md) gives
$\|q\|_{X_s(I)}+\|\partial q\|_{X_r(I)}+\|B\|_{L^2_I}\lesssim1$,
where all ordinary spacetime derivatives are included.
We distinguish this array from the exterior derivative, which
vanishes for the exact slope.

## Slice and path products

We use the following estimates both with $\mathsf H^l=H^l$
on a slice and with $\mathsf H^l=X_l(K)$ on a closed
subinterval. For $l>0$ and $\gamma=25/16$,
$$
 \begin{aligned}
 \|fg\|_{\mathsf H^l}
  &\lesssim_l \|f\|_\infty\|g\|_{\mathsf H^l}
                       +\|g\|_\infty\|f\|_{\mathsf H^l},\\
 \|fg\|_{\mathsf H^l}
  &\lesssim_l \|f\|_{\mathsf H^\gamma}\|g\|_{\mathsf H^l}
                     \qquad(0<l\le\gamma).
 \end{aligned} \tag{P1}
$$
Here the unqualified supremum is also over the time interval
in the path version. Constants in $f$ may be separated and
charged by their absolute values. The second bound holds
also for $\gamma=s$. Indeed telescope $S_j f S_j g$ from
the ball, putting one increment in $L^2$ and the lower
partial sum in $L^\infty$. The output lies below $j+C$
in frequency index. After taking suprema the weight gives
a summable kernel $2^{l(k-j)}$ on $k\le j+C$. This proves
the first bound. For the second, if the $f$ increment is
higher, the lower $g$ sum in $L^\infty$ costs at most
$C_l2^{(\gamma-l)j}\|g\|_{\mathsf H^l}$ by Bernstein and
Cauchy–Schwarz, including $l=3/2$ since $\gamma>3/2$.
In the other ordering sum $f$ absolutely. These arguments
also prove the bounds on finite output sets before passage
to the limit. At $l=0$ only the ordinary slice $L^2$
multiplier by $L^\infty$ is used.

For any smooth coefficient $C(q)$ on the compact slope range,
use a fixed smooth extension with bounded derivatives before
composing with intermediate cutoffs. Then
$$
 \|C(q)-C(0)\|_{X_s}+\|\partial C(q)\|_{X_r}\lesssim1,\qquad
 \|C(q)(t)\|_{C^\sigma_x}\lesssim B(t). \tag{P2}
$$
The same bounds hold for $S_mq$ in place of $q$ or for
coefficients of the pair $(q,S_mq)$, uniformly in $m$.
To see the composition bound, telescope from zero through
$S_j q$. Each increment is $P_jq$ times a bounded average
of first derivatives of $C$. Its $L^2$ norm after $d$
spatial derivatives is at most
$C_d 2^{dj}\|P_j q\|_2$ by the chain rule and
$\|\partial_x^a S_jq\|_\infty\lesssim_a2^{aj}$.
Thus at output $k$ there is also a factor
$2^{-d(k-j)}$ above input using $d>s$.
Sum with the two geometric kernels at order $s$.
For time derivatives use (P1) with $\partial_t q$ in $X_r$.
The Hölder bound follows by summing spatial increments
$\min(1,2^j|h|)\|P_j q\|_\infty$ and the chain rule.

For scalar $y$, use its $L^6$ height representative. If
$l=r_0$ or $r$, then
$$
 \|P_0y\|_{W^{1,\infty}_x}+
 \|(1-P_0)y\|_{H^\gamma}\lesssim\|\partial_x y\|_{H^l}.
 \tag{P3}
$$
The first term uses the Sobolev bound in $L^6$ and Bernstein,
the second uses $\gamma\le1+l$ away from zero. This holds
also with a time supremum in the first term and path norms
in the second and on the right. A factor $P_0y$ multiplies
$\mathsf H^r$ at that cost by finite frequency overlap at
high input and the uniform $L^\infty$ bound on the ball.
In particular $\|(\partial C(q))y\|_{\mathsf H^r}
\lesssim\|\partial_x y\|_{\mathsf H^{r_0}}$.
All formulas include the mixed time slot of the coefficient.

## Projected first derivatives

For a smooth coefficient $C$ as above and
$F=C(q,S_mq)\partial q$ or $C(q,S_mq)S_m\partial q$,
$$
 \|F\|_{H^r}\lesssim1,\qquad Z(F)\lesssim B(t). \tag{P4}
$$
For the second estimate first take $F=\partial_x q$ by
Bernstein. The solved graph equation
[A14 (B1)](A14-01-background.md) gives
$\partial_t q=H^i(q)\partial_i q$. Commute each multiplier
through $P_j$. A $C^\sigma$ difference under the kernel and
Hölder give
$$
 \|[P_j,C]f\|_\infty\lesssim 2^{(3/4-\sigma)j}B(t)\|f\|_4 .
$$
Apply this to $\partial_x q$ and then to the resulting
array $\partial q$ or its low cutoff, all uniformly in $L^4$
by $H^r\subset L^4$. This proves (P4), since $3/4-\sigma<\omega$.
The first estimate follows from (P1)–(P2).

## Commutator for the normalized scalar operator

Let $D=A^{ab}\partial_a\partial_b$ of (F2).
For $R_j=P_j$ or $S_j$, $\lambda=2^j$, $l=r_0$ or $r$,
$$
 \boxed{\displaystyle
 \|[D,R_j] y\|_{H^r}\lesssim
    \lambda^{\omega+r-l}
      \big(B(t)\|dy\|_{H^l}+ Z(dy)(t)\big).} \tag{P5}
$$
The same bound holds componentwise. The normalization
$A^{00}=1$ removes the double time derivative, leaving
$[A,R_j]\partial_i F$ with $F$ a component of $dy$ and
$i$ spatial. Use (P2) for $A$.

* With $A$ replaced by $S_{j+4}A$ only $F$ below $j+9$
  can enter. The output lies in a ball of radius $C\lambda$.
  Use the $\sigma$ kernel moment, then
  $\|\partial_i S_{j+9}F\|_2\lesssim\lambda^{1-l}\|F\|_{H^l}$.
  The total cost is $C\lambda^{r-\sigma+1-l} B\|F\|_{H^l}$.
* For $P_b A$, $b>j+4$, inside the projection, only $F$
  at $|a-b|\le4$ contributes. Use
  $\|P_b A\|_\infty\lesssim 2^{-\sigma b}B$.
  The cost is at most
  $C\lambda^r B\sum_{b>j+4}2^{(1-l-\sigma)b}\|F\|_{H^l}$,
  with $1-l-\sigma<0$. This includes high inputs giving ball output.
* For $P_b A$ outside the projection, put it in $L^2$ at
  cost $C2^{-sb}$. The other factor satisfies
  $\|\partial_i R_j F\|_\infty\lesssim
  \lambda^{1+\omega}Z(F)$ by summing a geometric series.
  Each product lies below $b+C$. The cost is
  $C\sum_{b>j+4}2^{(r-s)b}\lambda^{1+\omega}Z(F)
  \lesssim\lambda^\omega Z(F)$.

This proves (P5) without placing a spatial cutoff on the
coefficient in the equation. In particular
$\|[D,S_m]q\|_{H^r}\lesssim 2^{\omega m}B(t)$ by (P4)
at $l=r$.
