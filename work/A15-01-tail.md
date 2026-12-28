# A15-01 · Low outputs and the frequency square sum

21 December 2026 · [Duality](A15-01-dual.md) · [Fractional energy](A15-01-fractional.md) · [Pairs](A15-01-pairs.md) · [Result](A15-01.md)

Use the original $I=[-R,R]$ and the smooth real even spatial
cutoffs $S_j=\rho(2^{-j}D_x)$ of [A14](A14-01.md),
$S_{-1}=0$, $P_j=S_j-S_{j-1}$. Write
$$
 \|u\|_{X_a(K)}^2=\sum_{k\ge0}2^{2ak}
                 \sup_{t\in K}\|P_k u(t)\|_{L^2_x}^2 ,
 \qquad X_a=X_a(I).
$$
All norms are positive component norms. Constants allow $A,q_*$
and the profiles, plus the displayed orders.

## The direct cutoff estimate

For $i>J_0$ set $h_i=\|P_iq[D]\|_2$ and
$\Delta_i q=q^{(i)}-q^{(i-1)}$. By (N8) and
[A14 (D2)](A14-01-data.md), for integer $m\ge1$,
$$
 \|P_k\Delta_i q\|_{C_I L^2}
 \lesssim_m h_i\begin{cases}
       2^{k-i},&0\le k\le i,\\
       2^{-m(k-i)},&k>i .
       \end{cases} \tag{T1}
$$
Indeed $\|P_k u\|_2\le C2^k\|u\|_{\dot H^{-1}}$ by the upper
support bound, including $k=0$. High outputs use $m$ spatial
derivatives of the full solution difference. Both time signs
are already included. For $-1<a<m$ multiply by $2^{ak}$.
The two kernels against $2^{ai}h_i$ have exponents $1+a$
below input and $-(m-a)$ above. Take the triangle inequality
on each output before the $\ell^2$ sum. Young costs
$(1-2^{-(1+a)})^{-1}+(2^{m-a}-1)^{-1}$.

Thus, for real $D\in\mathcal H^s$ in the given bounded family,
$s=7/4$, $J_0\le J<n\le\infty$, $S_\infty=1$, we obtain
$$
 \boxed{\displaystyle
 \|q^{(n)}-q^{(J)}\|_{X_a}
   \simeq_a \|(S_n-S_J)q[D]\|_{H^a}
   \simeq_a\left(\sum_{J<i\le n}2^{2ai}h_i^2\right)^{1/2},
   \qquad -1<a\le0.} \tag{T2}
$$
The lower bound evaluates at time zero. The input equivalence
follows from [A14 (T1)](A14-01-tail.md). On each transition shell there
are at most two nonnegative weights adding to one, and any
partial sum has square between the sum of their retained
squares and twice that sum. At $n=\infty$ take the limit by
A13 convergence in $X_s$ and Plancherel. This proves the card's
two comparisons without (F1). We next include $a=-1$ and
remove the requirement of consecutive cutoffs.

## A two-sided frequency estimate for vertical waves

Fix $0<e<1/44$ and any smooth physical background of (L1).
For a homogeneous vertical wave $z$ with initial data $(f,g)$
at $t_0$, let $G_0=(g,\partial_x f)$, using $g$ here only as
the velocity datum. Suppose first the data are projected by
$P_j$, with $H_j=\|P_jG_0\|_2$. Denote this wave by $z_j$.
Then
$$
 \boxed{\displaystyle
 \|P_k dz_j\|_{C_I L^2}\lesssim_e H_j
   \begin{cases}
       2^{(1+e)(k-j)},&0\le k<j,\\
       2^{-e(k-j)},&k\ge j .
   \end{cases}} \tag{T3}
$$
For $k\ge j$ this follows immediately from (F1), also when
$j=0$. For $k<j$ we have $j\ge1$. Use a real Schwartz test
array $\psi$ of $L^2$ norm at most one, $u=P_k\psi$. At any
observation time $t$ prescribe a homogeneous wave $w$ by
$$
 w(t)=-B^{-1}u_0,\qquad
 \pi_w(t)=-\partial_b(u_b+\beta^b u_0) .
$$
These smooth Sobolev data are allowed by (L4). With (L2),
integration by parts gives exactly
$$
 \int (z_j\pi_w-w\pi_{z_j})(t)\,dx
      =\int dz_j(t)\cdot u\,dx . \tag{T4}
$$
The dot denotes the positive coordinate pairing. Both terms
involving $\beta$ are needed. By (F7) and Bernstein on the
input of this terminal test,
$\|\partial_x w(t)\|_{H^e}+\|\pi_w(t)\|_{H^e}
\lesssim_e2^{(1+e)k}$. The momentum conversion uses the first
estimate of (F7). Thus (F1) on the interval back to $t_0$
and (F7) give
$$
 \|\pi_w(t_0)\|_{H^e}
 +\sum_{\beta=0}^3\|\partial_x(A^{0\beta}w)(t_0)\|_{H^e}
       \lesssim_e 2^{(1+e)k}.
$$
Use (N3) to evaluate (T4) at $t_0$. The initial $P_j f$
has norm at most $C2^{-j}H_j$, and $P_jG_0$ costs $H_j$.
Restrict $\pi_w(t_0)$ and $A^{0\beta}w(t_0)$ to the same
input annulus by Plancherel. This gives the factors $2^{-ej}$
and $2^{-(1+e)j}$ respectively. Their products with the
initial norms prove the first row of (T3) by duality. No
estimate of an inverse derivative on the output ball was used.

Sum (T3) first over inputs on each output, then in the output
square norm. The weighted kernel in $d=k-j$ is
$$
 K_{a,e}(d)=
 \begin{cases}
 2^{(1+e+a)d},&d<0,\\
 2^{-(e-a)d},&d\ge0.
 \end{cases}
$$
Consequently for arbitrary smooth Sobolev initial data,
$$
 \|dz\|_{X_a}\lesssim_{a,e}\|G_0\|_{H^a},
 \qquad -1-e<a<e. \tag{T5}
$$
The input pieces add to the solution by linearity and (L5)
on the fixed graph, first in $C_I L^2$ for the gradients.
Apply the estimate to finite sums, pass on finite output
sets and then enlarge those sets. There is no claim that
the exact waves retain the initial supports.

## Transfer to a smooth segment

Use $D^\theta=D^0+\theta E$ as in (N6), with no homogeneous
negative input condition. For the exact step $z=\phi^{\theta+h}
-\phi^\theta$ compare with $hZ^\theta$, where $Z^\theta$ is
the homogeneous vertical wave at $\phi^\theta$ with data $E$.
They have the same initial height and velocity. At this step
only, constants may use the fixed smooth segment. We have
$$
 \|d(z-hZ^\theta)\|_{C_I L^2}\le C_{\rm seg}h^{3/2}.
 \tag{T6}
$$
In fact A13 (3) gives $\|dz\|_{C_I L^2}\lesssim h\|q[E]\|_2$
and A13 (2) gives uniform-in-$\theta$ bounds for each higher
order on the segment. Interpolate with order 16 to get
$\|dz\|_{C_I H^4}\le C_{\rm seg}h^{3/4}$. For a time
derivative of $dz$ subtract the solved equations
[A14 (B1)](A14-01-background.md). A changed spatial derivative
or changed coefficient supplies this same small factor in
$C_I(L^2\cap L^\infty)$ by spatial embedding. Differentiating
the quadratic remainder in (N6) once now costs at most
$C_{\rm seg}h^{3/2}$ in $L^1_I L^2$ since two differences
remain. Apply (L5) to the zero-data error to obtain (T6).
This use of $L^1 L^2$ controls the error on finite output
sets. The homogeneous estimate (N8) instead kept the time
boundary term.

Restrict the output norm to $k\le K$. Apply (T5) to $h Z^\theta$,
(T6) to the remainder, and add over $1/h$ equal steps. For
$-1-e<a<e$ the result is
$$
 \left(\sum_{k\le K}2^{2ak}\|P_k(q^1-q^0)\|_{C_I L^2}^2\right)^{1/2}
    \lesssim_{a,e}\|q[E]\|_{H^a}+C_{{\rm seg},K,a}h^{1/2}.
$$
Take $h\downarrow0$ before $K\to\infty$. All high constants
disappear. This proves
$$
 \boxed{\displaystyle
 \|q^1-q^0\|_{X_a}\lesssim_a\|q[E]\|_{H^a},\qquad
                -1-1/44<a<1/44 .} \tag{T7}
$$
Choose $e<1/44$ so $\max(a,-1-a,0)<e$.
For the single annular increment $E=P_iD$ the same transfer
on each fixed output separately gives (T3) with $j=i$,
$H_j=h_i$ and $dz_j$ replaced by $\Delta_i q$. Thus (T2)
holds throughout $-1-1/44<a\le0$, using the same partial sums
and limit. Neither end of the open interval in (T7) follows
by taking a limit of these constants.
