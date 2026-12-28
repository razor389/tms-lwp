# A14-01 · Recovering the discarded data from spatial observations

21 December 2026 · [Tail](A14-01-tail.md) · [Tests](A14-01-tests.md) · [Result](A14-01.md)

Use (D1)–(D3), (T1)–(T4), with $s=7/4$, $l\ge s$ real,
$D\in\mathcal H^l$, $J_0\le J<n\le\infty$. Require also
$J_0\ge1$. Write $U=\Delta q=(U_0,U_{\rm sp})$,
$d_{\rm in}=U(0)$, $r=l-1$. The spatial entries
$\Theta_{ab}$ here are those of the graph second form
evaluated on the coordinate vectors $\partial_a,\partial_b$
tangent to $\Sigma_t$. The second form of $\Sigma_t$ itself
is $k$. All sums use positive component squares in $dx$ and
the physical Fourier projections. Write $\partial_x$ for
ordinary spatial derivatives. We prove, on the given $I$,
$$
 \boxed{\displaystyle
 \|d_{\rm in}\|_{H^l}\simeq_l
 \|\Delta\phi\|_{X_{l+1}}\simeq_l
 \|\Delta(\Theta_{ab})_{a,b=1}^3\|_{X_{l-1}} .} \tag{R1}
$$
Only the last lower bound will require an increase of $J_0$
at the fixed order $s$. In particular (R1) also gives the
reverse for the full $\Theta$ by (T3).

## Recovering the velocity

The input $d_{\rm in}$ has no frequencies below $2^J$, so
the outputs $k\ge J$ alone measure its $H^l$ norm by (T1).
For each such $k$ let $\tau_k=\delta 2^{-k}$, $0<\delta\le1$.
Then $\tau_k\le R$ by (D1). Since $\partial_t U_{\rm sp}=
\partial_x U_0$,
$$
 \begin{aligned}
 P_k U_{\rm sp}(\tau_k)-P_k U_{\rm sp}(0)
   ={}&\tau_k\partial_x P_k U_0(0)\\
    &+\int_0^{\tau_k}(\tau_k-t)
                         \partial_x P_k\partial_t U_0(t)\,dt .
 \end{aligned}
$$
The identity uses the time regularity in A13. The same estimate
follows at $-\tau_k$ by reversing the integral, with the original
velocity convention. Upper and lower annular bounds in $L^2$
give
$$
 2^{lk}\|P_k U_0(0)\|_2\lesssim
 \delta^{-1}2^{lk}\|P_k U_{\rm sp}\|_{C_I L^2}
  +\delta 2^{(l-1)k}\|P_k\partial_t U_0\|_{C_I L^2}.
$$
Take the square sum and add the direct spatial estimate at
zero. By (T3) the last term costs $C_l\delta\|d_{\rm in}\|_{H^l}$.
Choose $\delta$ at this order so the coefficient is at most
$1/2$ and absorb. This changes no data threshold. We get
$$
 \|d_{\rm in}\|_{H^l}
 \lesssim_l\left(\sum_{k\ge J}2^{2lk}
                   \|P_k U_{\rm sp}\|_{C_I L^2}^2\right)^{1/2}
 \lesssim_l\|\partial_x U_{\rm sp}\|_{X_r}. \tag{R2}
$$
Alternatively $U_{\rm sp}=\partial_x\Delta\phi$ bounds the middle
expression by $C_l\|\Delta\phi\|_{X_{l+1}}$, proving the height
comparison by (T4). The use of different times at different
outputs is allowed by the placement of the supremum in $X_r$.

## Passing through the graph coefficient

Work first with finite $n$. Put $\omega=1/8$,
$f_i=Q(q^{(i)})^{-1/2}$, $W_i=\Delta_i q$.
These scalar coefficients are bounded above and below uniformly,
and bounded in $C_I C_x^\omega$ by the $H^s$ slope bound and
the timelike margin. Indeed Fourier Cauchy–Schwarz with weight
$\langle\xi\rangle^\omega$ gives the spatial Hölder estimate
since $s>3/2+\omega$. A smooth extension away from the compact
range may be used in differences. We will use
$$
 \begin{aligned}
 \|f_n-f_i\|_{C_I L^\infty}&\lesssim 2^{-\omega i},\\
 \|f_i-f_{i-1}\|_{C_I L^2}&\lesssim h_i,\\
 \|\partial_x q^{(i-1)}\|_{C_I L^\infty}
       &\lesssim 2^{(1-\omega)i}.
 \end{aligned} \tag{R3}
$$
For the first, interpolate (D2) at zero and order two and embed
$H^{3/2+\omega}\subset L^\infty$. The sum over $j>i$ costs
$C\sum_{j>i}2^{(3/2+\omega)j}h_j\lesssim A2^{-\omega i}$
by (T1) at $s$. The second is (D2) directly. For the third
use A13 (2) at order $s+1-\omega=5/2+\omega$ on data cut
off at $i-1$, then the same embedding on one derivative.

Write $\Theta_{\rm sp}=(\Theta_{ab})_{1\le a,b\le3}$. At input
increment $i$ and output $k$ form the error
$$
 \begin{aligned}
 E_{ki}&=P_k\Delta_i\Theta_{\rm sp}-
                    f_n P_k\partial_x W_{i,\rm sp}\\
       &=[P_k,f_i]\partial_x W_{i,\rm sp}
          +(f_i-f_n)P_k\partial_x W_{i,\rm sp}\\
       &\quad+P_k\big((f_i-f_{i-1})\partial_x q^{(i-1)}_{\rm sp}\big).
 \end{aligned}
$$
The commutator acts on $L^2$ at cost $C2^{-\omega k}$ by
integrating the $\omega$-moment of the absolute convolution
kernel against the uniform Hölder difference, also for $k=0$.
By (R3), (D2), and then separately by (D2)–(D3) on high outputs,
$$
 \begin{aligned}
 \|E_{ki}\|_{C_I L^2}&\lesssim
      (2^{-\omega k}+2^{-\omega i})2^i h_i,\\
 \|E_{ki}\|_{C_I L^2}&\lesssim_m
      2^{-(m-1)(k-i)}2^i h_i\qquad(k>i).
 \end{aligned} \tag{R4}
$$
For the second line use the **first** defining line for $E_{ki}$.
The coefficient $f_n$ stays outside the projection, so none of
its high derivatives are needed.

Choose integer $m>2l$. Use the first bound for $k\le i$ and
the geometric mean for $k>i$. With $d=k-i$ this gives
$$
 2^{rk}\|E_{ki}\|_{C_I L^2}\lesssim_l
  2^{(l-\omega/2)i}h_i
  \begin{cases}
   2^{(r-\omega)d},&d\le0,\\
   2^{-((m-1)/2-r)d},&d>0 .
  \end{cases}
$$
Here $r>\omega$ and $(m-1)/2>r$. The sum of $E_{ki}$ over $J<i\le n$ equals the
error between $P_k\Delta\Theta_{\rm sp}$ and
$f_n P_k\partial_x U_{\rm sp}$. Take the triangle inequality
on each output and then Young in $\ell^2$. The pointwise
lower bound for $f_n$ and (T1) give
$$
 \|\partial_x U_{\rm sp}\|_{X_r}
   \lesssim_l\|\Delta\Theta_{\rm sp}\|_{X_r}
                    +\|d_{\rm in}\|_{H^{l-1/16}} . \tag{R5}
$$

## One cutoff threshold for all orders

Combine (R2) and (R5) first at $l=s$.
The lower-order term costs $C_s2^{-J/16}\|d_{\rm in}\|_{H^s}$
by support. Increase $J_0(A,q_*)$ so $C_s2^{-J_0/16}\le1/2$.
The constants in (D2), (D3) and (R2)–(R5) were uniform for
all labels above the original threshold. This proves (R1) at
$s$. At $l>s$ use
$$
 \|d_{\rm in}\|_{H^{l-1/16}}
     \le\varepsilon\|d_{\rm in}\|_{H^l}
          +C_{l,\varepsilon}\|d_{\rm in}\|_{H^s},
$$
by splitting the Fourier weights at a fixed large radius.
Absorb the first term with an order-dependent $\varepsilon$.
Apply the established $s$ estimate to the last term and use
$\|\Delta\Theta_{\rm sp}\|_{X_{s-1}}\le
\|\Delta\Theta_{\rm sp}\|_{X_{l-1}}$. This completes the lower
bound without any further increase in $J_0$. The upper bounds
are (T3)–(T4). Take $n\to\infty$ by A13 strong convergence.
