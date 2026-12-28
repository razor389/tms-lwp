# A5-01 · Interval count and the first absorption

21 December 2026 · [Card](A5.md) · [Initial energy](A5-01-return.md) · [Result](A5-01.md)

## Normalized graph and local input

Use the affine graph of [A2-01-frame (R1)](A2-01-frame.md) with
$|p|\le A_1$, $Q_p=1+m^{-1}(p,p)\ge q_1>0$,
$m=\operatorname{diag}(-1,1,1,1)$ and $\ell=C^{-T}p$.
On the closed normalized time interval $J=[t_0,t_1]$, $0<|J|\le1$,
assume the smooth solution satisfies
$$
 \begin{gathered}
 q=dF\in C_J H^\infty_x,\qquad
 \mathbf g=m+\ell\otimes q+q\otimes\ell+q\otimes q,\qquad
 \mathbf g^{\alpha\beta}\partial_\alpha q_\beta=0,\qquad
 \Theta_{\alpha\beta}=a_q\partial_\alpha q_\beta,\quad
 a_q=Q(p+C^Tq)^{-1/2},\\
 e=\sup_J\|q\|_{H^{7/4}}\ll1,\qquad e_0=\|q(t_0)\|_{H^{7/4}} .
 \end{gathered}
$$
Here $Q(w)=1+m^{-1}(w,w)$. Norms use $dt,dx$ and positive component
squares. All constants allow the plane bounds and the fixed profiles,
uniformly in the plane, interval, cutoffs and higher graph norms.

Write $P_k=S_k-S_{k-1}$ for the inhomogeneous spatial blocks of
A2, $S_{-1}=0$, and put
$$
 B_\sigma^2(t)=\sum_{k\ge0}2^{2\sigma k}\|P_k q(t)\|_\infty^2,\qquad
 X_{\sigma,I}=\int_I B_\sigma^2dt,\qquad B=B_{1/2},\quad X_I=X_{1/2,I}.
$$
For $1/2\le\sigma\le2/3$ this is finite on $J$ by
$B_\sigma(t)\lesssim\|q(t)\|_{H^{\sigma+3/2}}$ from Bernstein and
finite overlap. Higher norms enter only here for finiteness.
In particular the arguments below are for the full solution.
Cutting off the series for the mass before applying a slab theorem
for the full graph would require another justification.

Fix $j\ge1$, $\lambda=2^j$, $\alpha=(1-\sigma)/(1+\sigma)$.
By [A4-01-graph (G1)](A4-01-graph.md) there are common small
thresholds for $e$ and $\delta>0$ in this entire range of $\sigma$.
On each closed subinterval $I$ with $|I|,X_{\sigma,I}\le
\delta\lambda^{-\alpha}$ and any measurable observation set
$D_I\subset I$ of measure $d_I$, for $\mathsf U=\partial_i q$
($i$ spatial) or $\Theta$,
$$
 \begin{aligned}
 \|P_j\mathsf U\|_{L^2_{D_I} L^\infty_x}^2
    &\lesssim e^2\lambda^{1/2}\log(1+\lambda d_I),\\
 \|P_j\mathsf U\|_{L^3_{D_I} L^6_x}^3
    &\lesssim e^3\lambda^{-1/4}\min(1,\lambda d_I).
 \end{aligned} \tag{S1}
$$
The comparison in A4 already includes both temporal signs at
optical scale $M\simeq\lambda^{1/(1+\sigma)}$. Only spatial outputs
enter (S1).

## Additive partition

Let $h=\delta\lambda^{-\alpha}$. Partition by the strictly
increasing continuous function
$A(t)=\int_{t_0}^t(1+B_\sigma(l)^2)\,dl$ into successive increments
of size $h$ and a possible final smaller one. The number of intervals is
$$
 m_j=\left\lceil\frac{|J|+X_{\sigma,J}}h\right\rceil
    \le 1+\delta^{-1}\lambda^\alpha(|J|+X_{\sigma,J}).
$$
Each interval has both quantities at most $h$. Every partition
with these two bounds needs at least
$\max(1,|J|/h,X_{\sigma,J}/h)$ intervals. Thus the count is
within a fixed factor of necessary for these budgets. Each frequency
has its own partition. No solution or approximate wave is restarted.

For a test of the count let $B_\sigma^2$ consist of $m'$ disjoint
pulses of masses $x_l$ on intervals of widths $d_l\ll h$, supported
in $J$. The construction uses the same count with
$X_{\sigma,J}=\sum_l x_l$ for every choice of positions and widths.
For $x_l=h/m'$ and $|J|\le h$ it needs at most two intervals even
as $m'$ grows. A single pulse of mass $L_0 h$ with $L_0\gg1$
forces at least $L_0$ intervals even as its width decreases.
Equal time cuts alone miss the second example. These are tests
of the measure argument, without asserting realizability by graphs.

For any measurable $D\subset J$ write $d=|D|$, $D_I=D\cap I$.
First remove a spatial derivative on the annulus. For each component
$\beta=0,1,2,3$,
$$
 P_j q_\beta=\lambda^{-1}\sum_{i=1}^3
   R_i(D_x/\lambda)P_j\partial_i q_\beta,\qquad
 R_i(\xi)=-i\,\xi_i|\xi|^{-2}\chi_1(\xi).
$$
The smooth compactly supported annular $\chi_1$ equals one on the
support of the scaled $P_j$ symbol, and the imaginary unit in $R_i$
uses the phase $e^{ix\cdot\xi}$. The rescaled convolution kernels
have uniformly bounded $L^1$ norms. This also reconstructs
$\partial_tF$. The estimate never inverts a time derivative.

Sum (S1) over disjoint interiors, with the norm in space taken
before the time integral. The endpoints have time measure zero.
By concavity in $d_I$,
$$
 \begin{aligned}
 \|P_j q\|_{L^2_D L^\infty_x}^2
 &\lesssim e^2\lambda^{-3/2}m_j\log(1+\lambda d/m_j),\\
 \|P_j\Theta\|_{L^3_D L^6_x}^3
 &\lesssim e^3\lambda^{-1/4}\min(m_j,\lambda d).
 \end{aligned} \tag{S2}
$$
The partition counts mass on the containing interval, including
any gaps in $D$. At $j=0$ use
$\sup_J\|q\|_2+\sup_J\|\Theta\|_2\lesssim e$ and Bernstein,
at costs $Ce d^{1/2}$ and $Ce d^{1/3}$ respectively. For $\Theta$
the solved time equation of [A2-01-frame](A2-01-frame.md) gives this slice bound.

Taking $D=J$, $|J|\le1$, and
$m_j\lesssim_\delta\lambda^\alpha(1+X_{\sigma,J})$ proves [(A5)](A5.md),
$$
 \boxed{\begin{aligned}
 \|P_j q\|_{L^2_J L^\infty_x}
 &\lesssim e(1+X_{\sigma,J})^{1/2}
             \lambda^{-3/4+\alpha/2}\sqrt{\log(2+\lambda)},\\
 \|P_j\Theta\|_{L^3_J L^6_x}
 &\lesssim e(1+X_{\sigma,J})^{1/3}\lambda^{-1/12+\alpha/3}.
 \end{aligned}} \tag{S3}
$$

## First absorption

At $\sigma=1/2$, $\alpha=1/3$. Tonelli and (S3) give
$$
 \begin{aligned}
 X_J&=\sum_{j\ge0}2^j\|P_j q\|_{L^2_J L^\infty_x}^2\\
 &\le Ce^2|J|+Ce^2(1+X_J)\sum_{j\ge1}2^{-j/6}\log(2+2^j)
 \le C_1 e^2(1+X_J).
 \end{aligned}
$$
The power is $1-3/2+1/3=-1/6$. The series converges and the full
$X_J$ is finite before the inequality. Decrease the threshold for
$e$ so $C_1 e^2\le1/2$. Then
$$
 \boxed{X_J\le2C_1 e^2\le1.} \tag{S4}
$$
This step has used no initial-energy estimate. The [return to
$t_0$](A5-01-return.md) can now use the whole interval in (W3)
and the thin averages.

## Iterating after the return to the initial slice

For the rest of the argument use [the return (R9)](A5-01-return.md),
which needs only the preceding steps and the earlier audited inputs.
In particular $e+\sqrt{X_J}\lesssim e_0$. Define
$$
 \chi(\sigma)=\frac34-\frac{1-\sigma}{2(1+\sigma)},\qquad
 \tau(\sigma)=\frac1{12}-\frac{1-\sigma}{3(1+\sigma)}
             =\frac23\chi(\sigma)-\frac5{12}.
$$
If $X_{\sigma,J}^{1/2}\lesssim e_0$, the first line of (S3)
gives for $\sigma'<\chi(\sigma)$, $\sigma'\ge1/2$,
$$
 X_{\sigma',J}
 \lesssim e_0^2\left(1+\sum_{j\ge1}(1+j)2^{-2(\chi(\sigma)-\sigma')j}\right).
 \tag{S5}
$$
The strict gap absorbs the logarithm. For each fixed positive gap
the right side is $O(e_0^2)$, by summing the differentiated geometric
series. No new optical threshold is chosen at later steps.

| Input $\sigma$ | $\alpha$ | $\chi(\sigma)$ | Next $\sigma'$ | Gap | $-\tau(\sigma)$ |
|---|---|---|---|---|---|
| $1/2$ | $1/3$ | $7/12$ | $4/7$ | $1/84$ | $1/36$ |
| $4/7$ | $3/11$ | $27/44$ | $11/18$ | $1/396$ | $1/132$ |
| $11/18$ | $7/29$ | $73/116$ | — | — | $-1/348$ |

Starting at (S4) with (R9), apply the first two rows in order.
Then (S3) with the third row gives for all $j\ge0$,
$$
 \begin{aligned}
 X_{4/7,J}^{1/2}+X_{11/18,J}^{1/2}&\lesssim e_0,\\
 \|P_j q\|_{L^2_J L^\infty_x}
 &\lesssim e_0(1+j)^{1/2}2^{-73j/116},\\
 \|P_j\Theta\|_{L^3_J L^6_x}
 &\lesssim e_0\,2^{-j/348}.
 \end{aligned} \tag{S6}
$$
The third exponent is $-1/12+7/87=-1/348$. The bottom estimates
use the unit ball throughout. In particular
$\sum_{j\ge0}\|P_j\Theta\|_{L^3_J L^6_x}\lesssim e_0$ by the
geometric tail. Its sum represents $\Theta$ because the spatial
partial sums converge distributionally, for instance by the
uniform slice $H^{3/4}$ bound. This proves the normalized spacetime
part of [L1-01 (1)](L1-01.md). The [coordinate comparison](A5-01-coordinates.md)
returns it to the original variables.

For the specific index $11/18$ one can also insert $\sigma'=\sigma$
in the summation leading to (S5) before assuming any quantitative
bound on $X_{\sigma,J}$. This gives
$X_{\sigma,J}\le C_\sigma e^2(1+X_{\sigma,J})$ with
$\chi(\sigma)-\sigma=73/116-11/18=19/1044>0$.
The smooth Sobolev hypothesis supplies finiteness, so this direct
absorption is valid after decreasing the threshold for that fixed
index. The successive proof above uses only finiteness at $1/2$
to start. Neither summation gives equality at the fixed point of
$\chi$ without an additional argument.
