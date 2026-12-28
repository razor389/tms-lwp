# A10-01 · The actual truncation error in the slope norm

21 December 2026 · [Card](A10.md) · [Data path](A10-01-path.md) · [Tests](A10-01-tests.md) · [Result](A10-01.md)

Take $s=7/4$, $I=[-1,1]$, real $l\ge s$, integer $M>l$.
The plane satisfies $|p|\le A_1$, $Q_p\ge q_1>0$.
For $D=(f_0,f_1)\in H^{l+1}\times H^l$ write
$r[D]=(f_1,\partial_x f_0)$ and $e=\|r[D]\|_{H^s}$.
Use the project cutoffs $S_i=\rho(2^{-i}D_x)$ with $\rho$
smooth real even, one on $|\xi|\le1$ and zero at $|\xi|\ge2$,
$S_{-1}=0$ and $P_i=S_i-S_{i-1}$. Put $L_\rho=\max(1,\|\rho\|_\infty)$.
Assume $e<\delta$, $L_\rho\delta$ below the common threshold of
[the background calculation](A10-01-background.md), including
[A7 (1)](A7-01.md) and [A9 (1)–(2)](A9-01.md).
The slopes $r^{(i)}$ come from the **exact** solutions at $S_iD$,
$r^{(-1)}=0$. Only the data are truncated. Use $dx$ and positive
component sums. Define
$$
 \|v\|_{X_l}^2=\sum_{k\ge0}2^{2lk}\sup_{t\in I}\|P_kv(t)\|_2^2,\quad
 c_i=2^{li}\|P_i r[D]\|_2,\qquad
 a_i=\sum_{j=0}^i2^{-(M-l)(i-j)}c_j .
$$
Then for all integers $-1\le J<n$,
$$
 \boxed{\displaystyle
 \|r^{(n)}-r^{(J)}\|_{X_l}
 \simeq_{l,M}\|\mathbf1_{J<i\le n}c_i\|_{\ell_i^2}
 \simeq_l\|(S_n-S_J)r[D]\|_{H^l}.} \tag{T1}
$$
All constants allow the plane bounds and profiles. In particular
(A10) holds, and the right side there can use $c_i$ in place
of $a_i$. The estimate for $a_i$ has a shorter independent proof.

## What follows from two smooth bounds

Write $w_i=r^{(i)}-r^{(i-1)}$. By A9 on the same plane and A7
at $M$ separately for the two exact solutions,
$$
 \|w_i\|_{C_I L^2}\lesssim 2^{-li}c_i,\qquad
 \|w_i\|_{C_I H^M}\lesssim_M
       \sum_{j=0}^i2^{(M-l)j}c_j=2^{(M-l)i}a_i .
 \tag{T2}
$$
The second estimate telescopes the inputs. Their $H^s$ norms
are bounded by $L_\rho e$ on both sides of each step. No
projection commutes through a nonlinear equation.
At output $k\ge0$ use the first estimate for $k\le i$, including
the ball, and the second with factor $C_M2^{-Mk}$ for $k>i$.
Since $c_i\le a_i$,
$$
 2^{lk}\|P_k w_i\|_{C_I L^2}\lesssim_M K_{k-i}a_i,\qquad
 K_d=\begin{cases}
 2^{ld},&d\le0,\\
 2^{-(M-l)d},&d>0 .
 \end{cases} \tag{T3}
$$
The norms already cover both signs on the single interval $I$.
Sum the increments by the triangle inequality on each output,
then take the square sum over outputs. Young's inequality costs
$\|K\|_1=(1-2^{-l})^{-1}+(2^{M-l}-1)^{-1}$.
Also $\|a\|_2\lesssim_{l,M}\|c\|_2\lesssim_l\|r[D]\|_{H^l}$ by
another geometric sum and Plancherel with finite annular overlap.
This proves
$$
 \sup_{n>J}\|r^{(n)}-r^{(J)}\|_{X_l}
 \lesssim_{l,M}\|\mathbf1_{i>J}a_i\|_2. \tag{T4}
$$
No disjointness of outputs from different $i$ was used.

More precisely let $C,A$ be the $\ell^2$ norms of $c_i,a_i$
on $J<i\le n$. For $C>0$ use the first estimate in (T2) up to
$k-i\le D_0=\lfloor M^{-1}\log_2(A/C)\rfloor$ and the second
above. The result costs
$$
 C_{l,M}\big(2^{lD_0}C+2^{-(M-l)D_0}A\big)
 \lesssim_{l,M} C^{1-l/M}A^{l/M}.
$$
For $C=0$ every increment vanishes. The failed inference from
(T2) alone would be
$\|w_i\|_{C_IH^M}\lesssim_M2^{(M-l)i}c_i$.
The sum from the lower frequencies in $a_i$ need not be
comparable to $c_i$. [A compatible gradient example](A10-01-tests.md)
shows the obstruction even with the bounds at every integer order.

## Improvement on exact solutions

The two inputs to $w_i$ are supported in the ball of radius
$2^{i+1}$. Use [D1](A10-01-path.md) on this pair with
$\Lambda=2^i$ and the plane held fixed. It yields
$$
 \|w_i\|_{C_I H^M}\lesssim_M 2^{Mi}\|P_i r[D]\|_2
                             =2^{(M-l)i}c_i . \tag{T5}
$$
This time the higher estimate is directly on the difference.
Consequently (T3) holds with $c_i$ throughout and gives the
upper bound in (T1), including $i=0$. No part of (D1) uses
(T4) or a limiting solution.

For the lower bound take the slice $t=0$. The inhomogeneous
partition sums to one with at most two adjacent nonzero
multipliers at each frequency. Thus $X_l$ controls $C_IH^l$
on continuous paths by Plancherel. If the multipliers with
$J<i\le n$ contain just one nonzero term at $\xi$, its square
is the squared modulus of their sum. If they contain both,
their sum is one and their squares sum to a quantity bounded
above and below by profile constants. This also covers the full
partition at $J=-1$. On their supports
$2^{li}\simeq_l\langle\xi\rangle^l$. Integration proves the
second equivalence of (T1) and the lower bound. Neither positivity
nor monotonicity of $\rho$ is required.

## Strong limit and dependence on both data and plane

First (T4) gives a limit $r$ in $C_IH^l$. On finite sums of
output blocks take $n\to\infty$, then increase the output range.
This proves convergence in $X_l$ with (T4). The same argument
for the upper estimate in (T1) and evaluation at zero give
$$
 \|r-r^{(J)}\|_{X_l}
 \simeq_{l,M}\|(1-S_J)r[D]\|_{H^l}
 \simeq_l\|\mathbf1_{i>J}c_i\|_2 . \tag{T6}
$$
In particular $\|r\|_{X_l}\lesssim_l\|r[D]\|_{H^l}$ by taking
$J=-1$, $M=\lfloor l\rfloor+1$. The limits at different $l$
agree in $C_I L^2$. The same smooth sequence recovers the
height and the graph identities by [G5–G6](A10-01-graph.md).

Take two data and plane pairs as above with respective slopes
$r^a$, let $\Delta$ denote the difference, and put
$$
 e_a=\|r[D^a]\|_{H^s},\quad e_-=\min_a e_a,\quad
 P=\max_a|p^a|,\qquad
 h_0=\|r[\Delta D]\|_2+|\Delta p|(P+e_-)e_- .
$$
At common cutoff $J\ge0$ the corresponding expression for
$S_JD^a$ is bounded by $C_\rho h_0$. Applying (D1) at $2^J$,
the weighted output at $k$ of the truncated difference is
bounded by $C_M h_0 2^{lk}\min(1,2^{M(J-k)})$.
The square sum followed by (T6) gives
$$
 \boxed{\displaystyle
 \|\Delta r\|_{X_l}\lesssim_l
 \inf_{J\ge0}\left(2^{lJ}h_0+
       \sum_{a=0}^1\|(1-S_J)r[D^a]\|_{H^l}\right).} \tag{T7}
$$
A sequence converging in the plane family times $\mathcal H^l$
has uniformly small data tails as $J\to\infty$ by boundedness
of $1-S_J$ and strong convergence on each fixed input. Fix $J$
to control these tails before taking the data limit. This proves
joint continuity in $X_l$ and by (G5)–(G6) in the height and
geometric norms. Even (T4) alone suffices for qualitative
continuity. Indeed convergence in $H^l$ of the initial slopes
gives convergence of $c$ and then $a$ in $\ell^2$, and the
fixed-$J$ comparison follows by A9 in $C_I L^2$ and A7 at
$M>l$ separately, using the summable majorant
$C_{J,M}2^{-(M-l)k}$ for weighted outputs $k>J$.

For smooth inputs the constructed slope equals the original
smooth slope by A9 against its truncations and convergence of
the initial slopes in $L^2$. The heights then agree by (G5).
Consequently any strongly convergent smooth approximations,
even with varying admissible planes, eventually lie in the open
set and converge to the same constructed solution by continuity.
This also gives independence of the approximating profile on
any common domain. This reasoning makes no comparison with an
arbitrary distributional competitor.
