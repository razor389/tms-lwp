# D59 · Higher spacetime estimates and smooth truncations

24 December 2026 · [Question](D59.md) · [Theorem](../review/D59.pdf#page=503) · [Reader](../review/D59.html#sec:truncations) · [TeX](../tex/truncations.tex)

## Result and scope

[Theorem 43.1](../review/D59.pdf#page=503) gives [(42.18)](../review/D59.pdf#page=502)
for the smooth solutions of [Theorem 32.1](../review/D59.pdf#page=261)
in any one normalized harmonic chart [(2.3)](../review/D59.pdf#page=6)
with $|p|\le A_1$, $Q_p\ge q_1>0$. On $I=[-1,1]$ write
$q=dF$, $q[D]=(D_1,\partial_xD_0)$ and $E=\|q[D]\|_{H^{4/3}}$.
For all integers $m\ge1$, $L_m^\circ=\|q[D]\|_{\dot H^m}$,
$\lambda=\mu_i=2^i$, $i\ge1$,
$$
 \lambda^m\sup_I\|P_iq\|_2+
 \sup_K\frac{\lambda^{m-5/6}}{\mathcal M_i(h,E)}
                 \|P_i q\|_{L^4_K L^\infty_x}
       \lesssim_m L_m^\circ ,
 \qquad
 \mathcal M_i(h,E)^4=
 \min(h\lambda^{2/3},\lambda^{-1/3}+h+E^2 h^{2/3}).
$$
Take all closed intervals $K\subset I$ of length $0<h\le1$.
Use $dt\,dx$ with time outermost. At $i=0$ use $\|q[D]\|_2$
on the right. Smallness of $E$ depends only on the plane
bounds, cutoffs and profiles. The constant may depend on $m$.
No height smallness or bounds on higher norms enter the threshold.

[Theorem 43.2](../review/D59.pdf#page=512) uses only exact smooth
solutions $F^l$ from $\mathsf S_l D$ for a pair
$D\in\mathcal H^s=H^s\times H^{s-1}$, $s\ge7/3$ real. Include
$l=\infty$ only for smooth Sobolev data. Use $F^{-1}=0$.
The [norms](../review/D59.pdf#page=511) include height, spatial
gradient and ordinary velocity, with the interval and trace
suprema inside each output and the square sum outside.
The tails vanish at top order. [Proposition 43.3](../review/D59.pdf#page=516)
improves the common interval weight for fixed data. These
statements use earlier manuscript estimates. There is no
new external import.

## From the one-forms to coordinate derivatives

- Start with [(32.2)](../review/D59.pdf#page=261) and
  [(33.24)](../review/D59.pdf#page=301). Add the two masses
  across zero. For $W=\mathbf D^{m-1}\Theta$ contract the
  ordered derivative slots and the last slot against frame
  columns after commuting. Before contraction the trace and
  curl vanish for $m=1$ and have the cubic expansion
  [(33.4)](../review/D59.pdf#page=288) otherwise. The full
  frame bound [(11.2)](../review/D59.pdf#page=34) controls each
  differentiated column, including skew and time entries.
  By [(33.6)–(33.7)](../review/D59.pdf#page=290) and
  [(33.11)–(33.12)](../review/D59.pdf#page=293), the list $G$
  of coordinate one-forms has slice $L^2$ cost $C_mL_m^\circ$
  and divergence and exterior derivative cost
  $C_m B(t)^2 L_m^\circ$. Use smoothness through both faces,
  [Proposition 12.1](../review/D59.pdf#page=39) and
  [(17.1)](../review/D59.pdf#page=65). At the ball apply the
  energy estimate directly to $q$, which is closed and has
  zero graph divergence.
- Divide by the mass of $(1+B^2)dt$ at scale
  $\delta\lambda^{-1/3}$. With the final piece the number
  is at most $1+\delta^{-1}\lambda^{1/3}(h+\mathcal I(K))$.
  Each closed piece satisfies [(2.6)](../review/D59.pdf#page=7).
  For a finite positive Borel measure $\mu$ on $K$, restrict
  it to the pieces counting each shared endpoint once. Keep
  the sources in $dt$ on the closed pieces. Apply
  [Theorem 19.1](../review/D59.pdf#page=75) to the output
  and add fourth powers. With $m_r(\mu)$ the largest mass of
  an interval of length $r=\lambda^{-1}$ (supremum), the cost
  before inversion is $C_m\lambda\mathcal T^{1/4}L_m^\circ$,
  where
$$
 \mathcal T=\min\{\mu(K),[1+\lambda^{1/3}(h+\mathcal I(K))]m_r(\mu)\}.
$$
  Using only $\mu(K)=h$ for Lebesgue measure costs
  $\lambda h^{1/4}$, losing $\lambda^{1/6}$ at $h=1$.
  Dropping the total mass would lose the gain for $h\lambda\ll1$.
- Invert all contracted slots and use [(33.8)–(33.9)](../review/D59.pdf#page=291)
  with the solved row [(5.4)](../review/D59.pdf#page=16).
  The principal coefficient $A$ has
  $[A]_{C^{1/3}_x}\lesssim_m (|p|+E)E$ by the increments in
  [(21.4)–(21.5)](../review/D59.pdf#page=86). The derivative
  in the frame variable is paired with $U_{s_l}$, supplying
  the tilt factor there too. The $k=2$ coefficient is
  $O_m(|p|+E)$. There are no products for $m=1$.

For each product of $k\ge2$ differentiated slopes with
$a_j\ge1$, $\sum a_j=m$, put
$$
 \rho=1+\frac1{3(k-1)},\quad \sigma_j=a_j+1-\frac{2}{3k},
 \quad \theta_j=\frac{\sigma_j-\rho}{m-\rho}.
$$
Then $\rho<\sigma_j<m$, $\rho\le4/3$ and $\sum\theta_j=1$.
The homogeneous dyadic split [(43.10)](../review/D59.pdf#page=507)
at $2^{l(m-\rho)}=L_m^\circ/E$ gives the $L^{3k}$ bound for
each factor. Hölder gives $E^{k-1}L_m^\circ$ in $L^3$.
Taking $\rho=4/3$ for all $k$ would give $\sum\theta_j<1$
for $k>2$. This fails to retain one top norm when
$L_m^\circ/E$ tends to zero.

In [(43.11)](../review/D59.pdf#page=508) both
$\||z|^{1/3}K_\lambda\|_2$ and $\|K_\lambda\|_{3/2}$
cost $\lambda^{2/3}$. Use the first on $[P_i,A]G$ and the
second on the full lower product with its coefficient inside
$P_i$. Replacing the coefficient by a low frequency truncation
without an error estimate would miss high inputs returning
to this output. The total error is at most
$C_m (|p|+E)E\lambda^{2/3} L_m^\circ$ on each slice.
Since $\mu(K)\le(1+\lambda h)m_r(\mu)$, this error fits the
observation estimate directly. Inversion of all ordered
spatial derivatives costs $\lambda^{-m}$ on the annulus.
This proves [(43.12)](../review/D59.pdf#page=509) and avoids
any $m$-dependent smallness condition.

## Summation for the truncations

Choose a single $\epsilon_*$ between $C_SE$ and $1$, where
$C_S$ bounds all data cutoffs. Decrease the threshold once
so all smooth data segments in use satisfy the smooth theorems.
Take $M_i(h)=\mathcal M_i(h,\epsilon_*)$. For $m\ge2$ integer
with $d=m+1-s>0$ put
$$
 g_j=\|P_j q[D]\|_{H^{s-1}},\qquad
 A_l^2=\sum_{j\le l}2^{-2d(l-j)}g_j^2,\qquad
 T_N^2=A_N^2+\sum_{j>N}g_j^2 .
$$

- Below the input, [Theorem 41.1](../review/D59.pdf#page=463)
  at order zero and [Corollary 41.3](../review/D59.pdf#page=486)
  give [(43.21)](../review/D59.pdf#page=513). In the velocity
  majorant the required inequality is
  $2^{-|i-k|}\mu_k\le\mu_i$. This gives
  $\mathcal W_{i,s}(f)\lesssim_s\mu_i^s\|D_*\|_{\mathcal H^0}$
  for smooth differences. At order zero the estimate alone
  cannot be square summed over outputs with independent times.
  Use finite overlap on the input difference, giving squared
  weights $2^{-2s(j-i)}$ for $j>i$.
- Above the input use [(43.23)](../review/D59.pdf#page=514)
  on each smooth graph separately and invert the spatial
  gradient on annuli. For $i>l$ the cost for the single
  increment is $C_{m,s}2^{-d(i-l)}A_l$. At $d=0$ even one
  fixed nonzero input gives a nonsummable majorant.
  For $i\le l$ the cost is $C_s2^{-s(l-i)}\|P_lD\|_{\mathcal H^s}$.
  On the ball integrate the projected velocity, keeping
  $\|P_0D_0\|_2$ for the individual height. For example
  $D_0=a\psi(x/R)$, $D_1=0$, with fixed annular Schwartz
  $\psi$ and $R\gg1$, has $E\simeq |a|$ while the low height
  costs order $|a|R$.
- For $l>i$ split at $F^i$ before summing. For $i\le N$ compare
  the two truncations directly on their input tail. For $i>N$
  the squared cost from $j\le N$ is bounded by
  $C_{m,s}2^{-2d(i-N)}A_N^2$. The remaining geometric sums
  prove [(43.19)](../review/D59.pdf#page=512),
$$
 \sum_{i\ge0}\sup_{r,l\ge N}\mathcal W_{i,s}(F^r-F^l)^2
 +\sum_{i>N}\sup_l\mathcal W_{i,s}(F^l)^2
 \lesssim_{m,s}T_N^2 .
$$
All orthogonality is on the data. Each output can choose its
own levels and intervals. Dominated convergence and
[(43.25)](../review/D59.pdf#page=515) give $T_N\to0$ uniformly
on any convergent data sequence.

## Common interval bound and its limits

For $b_j=\|P_jq[D]\|_{H^{4/3}}$ take the convex family of
smooth pairs $Y$ with $\|P_jq[Y]\|_{H^{4/3}}\le C_S b_j$.
Finite overlap costs a further fixed factor in the threshold.
The family contains all truncations, their data segments and
sharp spatial frequency cutoffs of its members. The mass
supremum $R(h)$ in [(43.28)](../review/D59.pdf#page=517)
is finite by Section 32 before the improvement.

In $\mathcal M_i^4$ replace $E^2h^{2/3}$ by $R(h)$ to obtain
$\mathcal N_i^4$. For every smooth segment, the individual
weight [(36.22)](../review/D59.pdf#page=371) is dominated on
each interval. Reapply [(41.34)](../review/D59.pdf#page=478),
[(41.35)](../review/D59.pdf#page=479),
[(41.37)](../review/D59.pdf#page=480) and
[(39.14)](../review/D59.pdf#page=425). For the velocity,
translations in [(41.46)](../review/D59.pdf#page=487) preserve
length. The lower bound $h^{1/4}$ and the squared weight ratio
$2^{|i-j|/3}$ suffice in [(41.48)](../review/D59.pdf#page=488)
and the [neighboring absorption](../review/D59.pdf#page=489).
The new weight therefore works for comparison as well as for
a single smooth graph.

Cut $Y$ sharply at $\mu_i$ and use $s=7/3$, $m=2$. The squared
kernel $2^{-4|i-j|/3}$ in [(43.30)](../review/D59.pdf#page=519)
leaves $2^{-|i-j|}$ after moving the weight. Time Hölder and
[(43.32)](../review/D59.pdf#page=520) give
$$
 \begin{aligned}
 \Phi_D(h)&=\sum_j b_j^2\min\{h\mu_j^{1/3},h^{1/2}\mu_j^{-1/6}+h\},\\
 R(h)&\lesssim \Phi_D(h)+h^{1/2}R(h)^{1/2}\sum b_j^2 .
 \end{aligned}
$$
Since $h\sum b_j^2\le\Phi_D(h)$ the last term can be absorbed
up to $C\Phi_D(h)$. Thus all truncations share this improved
weight. Dominated convergence gives $\Phi_D(h)=o_D(h^{2/3})$.

The [pulse test](../review/D59.pdf#page=510) takes $D_0=0$,
$D_1=\epsilon\lambda^{-1/3}\psi(\lambda x)$ with nonzero
annular projection at zero. The solved row and the order one
bound keep the projected velocity comparable to the amplitude
for $|t|\le c/\lambda$. This saturates $M_i^*$ for intervals
from zero through $h=\lambda^{-1/2}$ in either direction.
At $h=\lambda^{-1}$ the uniform time exponent $1/12$ is sharp
and the mass is at least $cE^2h^{2/3}$. The little-oh is
therefore data dependent. Longer interval optimality and
sharpness of well-posedness remain open.

## Checks and next question

Compared after derivation with [D19c](D19-orders.md), the
homogeneous product split replaces a highest-index calculation
and keeps arbitrary output, the tilt factor and $m=1$.
Compared with [D19d](D19-summation.md), ordinary order zero gives
$s$ in place of $s-1/6$ below the input. Squaring the data
weights directly avoids summing an entire chain of increments.

Two independent AI derivations examined the commutation and
the data summation. Three fresh AI referee passes checked
the one-form hypotheses and homogeneous estimate, the output
split and tails, and the common interval bound and saturation.
They supported the conclusions under the earlier smooth results.
The [checks](../tools/check.py) test finite arithmetic including
1,013 ordered derivative distributions, observations with atoms,
the two tails and the weight absorption. Human review remains open.

The [next calculation](D60.md) is [(43.33)](../review/D59.pdf#page=520).
It requires a limit independent of smooth approximation, with
ordinary traces, acceleration, timelike margin, the equation and
continuous dependence. Uniqueness in the stated rough class and
localization for general data are separate steps.
