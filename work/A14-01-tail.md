# A14-01 · Summation at the output and the physical tail

21 December 2026 · [Data](A14-01-data.md) · [Recovery](A14-01-recovery.md) · [Tests](A14-01-tests.md) · [Result](A14-01.md)

Use the choices of (D1) and the mixed difference estimates
(D2)–(D3). In this note $n$ in a superscript or summation limit
is a cutoff index. Take $J_0\le J<n\le\infty$ and use $\Delta$
for the label $n$ minus $J$, $S_\infty=1$. Denote by
$\phi^{(i)}$ the physical graph for data $S_iD$, and put
$q^{(i)}=d\phi^{(i)}$, $\mathscr F^{(i)}=(\partial q^{(i)},
\Theta^{(i)},\mathbf\Gamma^{(i)},k^{(i)})$. Use
$$
 d_{\rm in}=(S_n-S_J)q[D],\quad
 c_i(a)=2^{ai}h_i,\qquad h_i=\|P_iq[D]\|_2,\qquad
 \|U\|_{X_a}^2=\sum_{k\ge0}2^{2ak}\sup_{t\in I}\|P_k U(t)\|_2^2 .
$$
The projections are spatial in the original graph coordinates.
The component sums are positive in $dx$. All constants allow
$A,q_*$ and the profiles.

## Multipliers and output kernels

At each $2^b\le|\xi|<2^{b+1}$, $b\ge0$, the only possible
nonzero multipliers are $P_b,P_{b+1}$, with values
$\rho(2^{-b}\xi),1-\rho(2^{-b}\xi)$. Below the unit radius only
$P_0$ contributes. On any subset of the labels the sum of squares
lies between one half and one times the square of the sum, by
nonnegativity and multiplicity two. This treats both edges even
when only one multiplier contributes and its value is arbitrarily
small. On each support $2^i\simeq\langle\xi\rangle$. Thus
Plancherel gives for every real $a$ with finite right side
$$
 \|d_{\rm in}\|_{H^a}\simeq_a
       \|(\mathbf1_{J<i\le n}c_i(a))_i\|_{\ell^2}. \tag{T1}
$$
Also $\operatorname{supp}\widehat d_{\rm in}$ lies at
$|\xi|\ge2^J$ with zero multiplier on the closed inner ball.

Take $a>0$ and integer $m>\max(1,a)$. Use $b=0$ for $\mathscr U=q$
and $b=1$ for $\mathscr U=\mathscr F$, requiring $a>b$ in each case.
For one **input** increment $\Delta_i$, (D2)–(D3) imply at each
**output** $k$
$$
 \begin{aligned}
 2^{(a-b)k}\|P_k\Delta_i\mathscr U\|_{C_I L^2}
   &\lesssim_m K_b(k-i)c_i(a),\\
 K_b(d)&=\begin{cases}
       2^{(a-b)d},&d\le0,\\
       2^{-(m-a)d},&d>0 .
          \end{cases}
 \end{aligned} \tag{T2}
$$
Below and at $i$, use the zeroth bound $C2^{bi}h_i$.
In particular for $q$ this is [A13 (3)](A13-01.md) by
exhaustion and includes the output ball. Above $i$ use spatial
derivatives of order $m-b$ with the factor $C_m2^{-(m-b)k}$.
Both signs of time are already covered by each single $C_I L^2$
bound.

Telescope finitely many solutions and use the triangle inequality
on each output before taking the $\ell^2$ norm. Young costs
$$
 \|K_b\|_1=\frac{1}{1-2^{-(a-b)}}+\frac{1}{2^{m-a}-1}.
$$
There is no presumption of orthogonality between distinct solution
increments. All support arguments concern input data or the
individual output projections. With (T1), this proves
$$
 \begin{aligned}
 \|\Delta q\|_{X_a}&\simeq_a\|d_{\rm in}\|_{H^a}
        &&(a>0),\\
 \|\Delta\partial q\|_{X_{a-1}}&\simeq_a\|d_{\rm in}\|_{H^a},\qquad
 \|\Delta\mathscr F\|_{X_{a-1}}\lesssim_a\|d_{\rm in}\|_{H^a}
        &&(a>1).
 \end{aligned} \tag{T3}
$$
Here one may take $m=\lfloor a\rfloor+2$. For the two lower
bounds evaluate at zero. The spatial rows of $\partial q$
include $\partial_x d_{\rm in}$ in the difference, whose
$H^{a-1}$ norm controls the $H^a$ norm of $d_{\rm in}$ by the
inner support and $2^J\ge1$. The $X$ norms dominate each
corresponding time trace by the full partition estimate in (T1).

For $n=\infty$, $D\in\mathcal H^l$, $l\ge s$, take $a\le l$.
Smooth data $S_nD$ converge in $\mathcal H^l$, so [A13 (2)](A13-01.md)
gives strong convergence in all the required $X$ norms, and
the initial norms converge by Plancherel. This proves (T1)–(T3)
also for the exact graph at the upper end. No limiting argument
uses uniform decay of tails on a whole ball of data.

## Height and a bound for general pairs

For $0<a\le l$ one also has
$$
 \|\Delta\phi\|_{X_{a+1}}\lesssim_a\|d_{\rm in}\|_{H^a}. \tag{T4}
$$
For high outputs use $2^k\|P_k\Delta\phi(t)\|_2
\lesssim\|P_k\Delta q(t)\|_2$. For the ball the initial
height difference costs $2^{-J}\|d_{\rm in}\|_2$ by support.
Integrate the velocity difference in $L^2$ using (3) of A13
to pay at most $C R\|d_{\rm in}\|_2$. The stronger reverse for
height at $a=l\ge s$ is in [R1](A14-01-recovery.md).

Let $D^0,D^1$ now be two different admissible data at order
$l\ge s$. For their untruncated solutions write $\delta$ for
the second minus the first. For each $J\ge J_0$ use the last
estimate of [the physical calculation](A14-01-data.md) on the
two solutions at the **same** label $J$, with
$h=\|S_J(q[D^1]-q[D^0])\|_2$. The single-increment bound (T2)
then has $i=J$ and $c_i(l)=2^{lJ}h$. Take its output square
sum. Applying (T3) on either side of this comparison gives
$$
 \boxed{\begin{aligned}
 &\|\delta q\|_{X_l}+\|\delta\mathscr F\|_{X_{l-1}}\\
 &\quad\lesssim_l\inf_{J\ge J_0}\left(
 2^{lJ}\|S_J(q[D^1]-q[D^0])\|_2+
       \sum_{\epsilon=0}^1\|(1-S_J)q[D^\epsilon]\|_{H^l}
                                    \right).
 \end{aligned}} \tag{T5}
$$
For $A>0$, $0<q_*\le1$ there is no $H^l$ Lipschitz estimate for
unrestricted pairs by [A13 (T3)](A13-01-tests.md). In (T5)
the two tails are separate. At $a=b$ the low kernel in (T2)
is constant, so this summation alone does not reach that index.
