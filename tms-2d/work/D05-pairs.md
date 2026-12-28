# D05c · Independent checks by separation of frequencies

22 December 2026 · [Original calculation](D01-waves.md) · [Weighted proof](D05-weight.md)

## 1. The local question and the tail class

These checks of the annular local estimate are independent of the
positive weight in D05a. We first reproduce the choice of smoothing
scale in D01a §5. Then we give a direct kernel calculation at a
different scale. For either proof the remaining steps are D05a §5
and D05b. Set $\eta_0=\varepsilon+\delta$ and fix the same sign and time,
keeping $U,C_{\rm ph}$ fixed
as the tail varies. None of the varied tails has to arise from a
solution of the equation.

Take the real class
$$
 \||\zeta|^{7/3}\widehat h_0\|_2\le C_0\varepsilon,\qquad
 \int(M+|\zeta|)|\widehat h_0(\zeta)|\,d\zeta\le\rho,\qquad
 \rho=C_0\varepsilon M^{-1/3}.
$$
It contains $h$ by D01a (2) on increasing $C_0$.
Both inequalities are convex. Real even frequency multipliers taking
values in $[0,1]$ preserve the class, as does interpolation with the
original tail. For a spatial cube of side $M^{-1}$ let $\alpha_Q$ be
a real smooth cutoff equal to one there, supported on a fixed dilate
with bounded scaled derivatives. For a fixed enlarged annulus
$\Omega_\lambda=\lambda\Omega$ put
$$
 S_{Q,h_0}f(x)=\frac{\alpha_Q(x)}{2\pi}
     \int_{\Omega_\lambda} e^{i(U(x,\xi)+h_0(x)C_{\rm ph}(x,\xi))}
           f(\xi)\,d\xi,\qquad
 \mathfrak B=\sup_{Q,h_0}\|S_{Q,h_0}\|_{2\to2}.
$$
At fixed scale $\mathfrak B\lesssim_\Omega\lambda/M$ by the
Hilbert–Schmidt norm. Our target is $\mathfrak B\lesssim_\Omega1$.

## 2. The pair bound of D01a

Form $S_{Q,h_0}^* S_{Q,h_0}$. Its kernel is an integral over $x$
with amplitude $(2\pi)^{-2}\alpha_Q^2$ and the difference of the two
phases, restricted to $\xi,\xi'\in\Omega_\lambda$.
Use a single dyadic grid in frequency. When the side-$M$ squares
containing $\xi,\xi'$ touch or coincide, use that pair. Otherwise
choose the largest dyadic side $d\ge M$ at which the two squares are
separated, meaning their closures are disjoint. Their parents touch
or coincide. Such a side exists since any two fixed points eventually
belong to touching or coincident squares. This partitions the product
space up to null sets, with only a bounded number of partners per
square at each side. For a fixed side, pairing against two $L^2$
functions and applying Cauchy–Schwarz to their square restrictions
bounds the full contribution by a constant times the largest block
norm. No factor for the total number of angular patches occurs.
The first, touching pairs cost $O(1)$ by a kernel bound $C M^{-2}$
and the area bound $M^2$ on both sides.

On a separated rectangle $|\xi-\xi'|\simeq d$, put
$D=d/M$ and $\kappa=MD^{4/5}$. Smooth $h_0$ to $h_s$ by a multiplier
as in §1 equal to one on $|\zeta|\le\kappa$ and zero above $2\kappa$.
Then
$$
 \|h_s\|_\infty\lesssim\rho/M,\qquad
 \|\partial_x^k h_s\|_\infty\lesssim_k\rho\kappa^{k-1}\quad(k\ge1),
 \qquad
 \|h_0-h_s\|_2\lesssim\varepsilon\kappa^{-7/3}. \tag{1}
$$
The first two follow from the weighted Fourier integral and the last
from Plancherel on the tail of the difference.

Let $F_s$ be the phase at $\xi$ minus that at $\xi'$ for $h_s$.
For an integer $N$ the required bounds are
$$
 |\partial_x F_s-(\xi-\xi')|\lesssim(\eta_0+\rho)d,\qquad
 |\partial_x^k F_s|\lesssim_k d\kappa^{k-1}\quad(1\le k\le N+1).
 \tag{2}
$$
Integrate $\partial_\xi\partial_x U-I_2$ and $\partial_\xi C_{\rm ph}$
on the frequency segment, splitting at zero if necessary. Degree one
gives continuous extension of each undifferentiated difference through
zero, also after spatial differentiation. The first matrix takes
up to $N$ scaled spatial derivatives and the second up to $N+1$.
Indeed, for the correction, the term with no derivative on $h_s$
costs $C_k(\rho/M)d M^k$. With $a\ge1$ derivatives on $h_s$ the
cost is at most $C_k\rho\kappa^{a-1}d M^{k-a}$. Since $M\le\kappa$
both have the required size. These higher derivative inputs for
large $N$ are from D01a (8) at the indicated orders. The sharper
$\delta+\rho$ in D01a §5 follows if one uses the bound on
$B^*-I_2$ from D01a (5) at order zero.

Take $\omega=(\xi-\xi')/|\xi-\xi'|$ and differentiate in $x$
along $\omega$. Then $\partial_\omega F_s\gtrsim d$ and the
$k$-th derivative of its reciprocal costs $C_k\kappa^k/d$ through
$k=N$. Each integration by parts costs $C_N\kappa/d$, also when
the derivative falls on the cutoff. The kernel costs at most
$C_N M^{-2}(\kappa/d)^N$. By Schur on two frequency squares of
area at most $d^2$ the block costs
$$
 C_N D^{\,2-N/5}. \tag{3}
$$
This is $C D^{-6/5}$ for the original $N=16$. Already $N=11$
gives a summable $D^{-1/5}$.

## 3. Return to the actual tail

Let $h_\theta=h_s+\theta(h_0-h_s)$, $0\le\theta\le1$. Along this path
differentiating the paired exponential inserts, up to sign,
$$
 i(h_0-h_s)(x)\big(C_{\rm ph}(x,\xi)-C_{\rm ph}(x,\xi')\big).
$$
Subtract the same $C_{\rm ph}(x,\xi_c)$ in both terms with $\xi_c$
in the first frequency square. Each centered difference is $O(d)$
by the same frequency segment argument. Thus the differentiated
operator on the rectangle is a sum of two products. In each product
one factor, possibly adjointed, is a restriction of $S_{Q,h_\theta}$
and costs at most $\mathfrak B$. The other has the extra factor
$(h_0-h_s)(C_{\rm ph}(x,\xi)-C_{\rm ph}(x,\xi_c))$ or its counterpart
in $\xi'$. Its Hilbert–Schmidt norm costs at most
$$
 C d(d^2)^{1/2}\|h_0-h_s\|_2
 \lesssim \varepsilon d^2\kappa^{-7/3}
 =\varepsilon M^{-1/3} D^{2/15}. \tag{4}
$$
The finite rectangles and compact spatial support justify integration
along the path before any summation.

There are dyadic sides only through $D\lesssim\lambda/M\le 2 M^{1/2}$.
Hence the sum of the costs in (4) is
$O(\varepsilon M^{-1/3+(1/2)(2/15)})=O(\varepsilon M^{-4/15})$.
By (3), the touching contribution and the partner count,
$$
 \mathfrak B^2\lesssim 1+\varepsilon M^{-4/15}\mathfrak B .
$$
The supremum was already finite, so this proves the uniform local
bound. The position of $\mathfrak B$ matters. It is used only on
the unchanged restricted factor.

## 4. A direct Schur estimate at the endpoint

A third way to bound the local operator uses smoothing at the actual
frequency separation. We give details because an absolute kernel
estimate at the smoothing scale of §2 loses a power.

Dilate unitarily in position and frequency by $X=Mx$, $\zeta=\xi/M$.
The transformed input is $M f(M\zeta)$ and the output is
$M^{-1}(S_{Q,h_0} f)(X/M)$. Use
$$
\begin{aligned}
 R&=\lambda/M,\qquad H(X)=Mh_0(X/M),\\
 U_0(X,\zeta)&=U(X/M,M\zeta),\qquad
 C_1(X,\zeta)=M^{-1}C_{\rm ph}(X/M,M\zeta).
\end{aligned}
$$
The phase is $U_0+H C_1$, the spatial cutoff has fixed size and the
frequency annulus has radius comparable to $R$. In these variables
$$
 \||\tau|^{7/3}\widehat H(\tau)\|_2+
 \|(1+|\tau|)\widehat H(\tau)\|_1\lesssim\rho,\qquad
 \rho R^{2/3}\lesssim\varepsilon . \tag{5}
$$
The first term scales by $M^{-1/3}$ from the original homogeneous norm.
For $D=|\zeta-\zeta'|\ge1$ put $\omega=(\zeta-\zeta')/D$. Divide the
differences of $U_0,C_1$ by $D$, denoting them by $U_\Delta,C_\Delta$.
From the segment argument, through just three and four scaled spatial
derivatives of the two matrices in D05a (2), respectively,
$$
 \|\partial_X U_\Delta-\omega\|_{C_X^3}\lesssim\eta_0,\qquad
 \|C_\Delta\|_{C_X^4}\lesssim1 .
$$

For a smoothing radius $s_*\ge1$ in frequency let $H_{s_*}$ denote the
smooth low pass of $H$ as in §2. In the rescaled kernel of
$S_{Q,h_0}^* S_{Q,h_0}$ in frequency space, the absolute error replacing $H$ by
$H_{s_*}$ is at most
$$
 C D\|H-H_{s_*}\|_2\lesssim \rho D s_*^{-7/3}.
$$
Use the bounded spatial support and take the difference of $C_1$
before applying the absolute value. A shell of separation comparable
to $D$ has area $O(D^2)$ in either frequency variable. If
$s_*=D^{4/5}$, the resulting Schur majorant summed over dyadic shells
through $C R$ is $O(\rho R^{17/15})$, as large as a constant times
$\varepsilon R^{7/15}$. This bound fails to give uniformity. In
§3 the restricted factorization avoided this loss.

Take instead $s_*=D$. The kernel error is now $O(\rho D^{-4/3})$.
For the smoothed kernel use the direction $\omega$ in $X$, with primes
denoting derivatives in this direction. Put
$v=(U_\Delta+H_D C_\Delta)'$. We have $v\ge1/2$ by (5) and smallness.
On the fixed spatial support,
$$
\begin{aligned}
 \|\partial_X^2 H_D\|_2&\lesssim\rho,\qquad
 \|\partial_X^2 H_D\|_\infty+\|\partial_X^3H_D\|_2
        \lesssim \rho D^{2/3},\\
 \|\partial_X^4 H_D\|_2&\lesssim\rho D^{5/3}.
\end{aligned}
$$
Below frequency one use the Fourier integral in (5) and the fixed
volume, which avoids any low-frequency $L^2$ assumption on $H$.
For the higher frequencies use the homogeneous norm and the support up
to $2D$. The supremum of the second derivative uses Cauchy–Schwarz
with $\||\tau|^{-1/3}\|_{L^2(|\tau|\le2D)}\lesssim D^{2/3}$.

It follows that
$$
 \|v'\|_2\lesssim1,\qquad
 \|v'\|_\infty+\|v''\|_2\lesssim1+\rho D^{2/3},\qquad
 \|v'''\|_1\lesssim1+\rho D^{5/3}.
$$
The three integrations by parts now cost $D^{-3}$ times the $L^1$
norm of three applications of $a\mapsto(a/v)'$ to the cutoff product.
The worst terms have numerators $v'''$, $v'v''$, $(v')^3$.
The second costs $\|v'\|_2\|v''\|_2$ and the last costs
$\|v'\|_\infty\|v'\|_2^2$. Terms with fewer derivatives obey the same
upper bound by the fixed volume. Thus the smoothed kernel and the
return together are bounded by
$$
 C(D^{-3}+\rho D^{-4/3})\quad(D\ge1).
$$
For $D<1$ use the volume bound. Schur in frequency costs
$$
 C\left(1+\sum_{1\le2^k\lesssim R}
             (2^{-k}+\rho\,2^{2k/3})\right)
 \lesssim 1+\rho R^{2/3}\lesssim1 . \tag{6}
$$
This proves the local estimate with no supremum on the right.
For a slope order $1+\gamma$ with $0<\gamma<1$ the corresponding rough cost would be
$\varepsilon M^{-\gamma}R^{1-\gamma}$, of order
$\varepsilon M^{(1-3\gamma)/2}$. The endpoint is exactly neutral
for this argument, while D05a §4 uses a different criterion.
