# A0-01 · Fixed-time operator bounds and change of frequency

21 December 2026 · [Trace proof](A0-01.md) · [Phase estimates](A0-01-phase.md) · [Earlier operator proof](O1-01-operator.md)

## Hypotheses and claims

Fix any $t\in I$ and either sign. Use $\Phi=U+h C$ in actual
frequency, with the sign already included as in (D8). We use only
the real degree-one $U,C$ bounds (D8)–(D9), the spatial tail
bounds in (D2), and $\lambda/M\lesssim M^{11/18}$, $M\lesssim\lambda$.
Write $\rho_0=C_0 eM^{-1/4}$ with a fixed sufficiently large $C_0$.
Take $e>0$, the case $e=0$ being flat. In particular the actual $h$
belongs to the class of real tails $H_0$ with
$$
 \||\zeta|^{11/4}\widehat H_0\|_2\le C_0 e,\qquad
 \int(M+|\zeta|)|\widehat H_0(\zeta)|\,d\zeta\le\rho_0 . \tag{P1}
$$
This class is closed under Fourier multiplication by real even
functions valued in $[0,1]$. It requires no bound on a second
derivative in $L^\infty$.

Use the unitary convention and the measures $dx,d\xi$ with
$d\xi=r^2\,dr\,d\omega$. Put $z_x=Mh(x)/\rho_0$, $z_y=Mh(y)/\rho_0$.
For a smooth amplitude $A(x,y,z,w,\xi)$ supported on a fixed compact
annulus in $\xi/\lambda$ and bounded on fixed enlargements of the
actual $z,w$ ranges, define $[A]_{15}$ with derivatives through total
order 15 in
$$
 M^{-1}\partial_x,\ M^{-1}\partial_y,\ \partial_z,\ \partial_w,\
 M\partial_\xi .
$$
The kernel
$$
 \mathcal K[A]\big(x,y\big)=(2\pi)^{-3}\int
   e^{i(\Phi(x,\xi)-\Phi(y,\xi))}
       A(x,y,z_x,z_y,\xi)\,d\xi
$$
satisfies
$$
 \boxed{\quad\|\mathcal K[A]\|_{L^2_y\to L^2_x}\lesssim[A]_{15}.\quad} \tag{P2}
$$
For a one-point amplitude $a(x,z,\xi)$ in the corresponding class,
$$
 T[a]f(x)=(2\pi)^{-3/2}\int e^{i\Phi(x,\xi)}a(x,z_x,\xi)f(\xi)\,d\xi,
 \qquad \|T[a]\|_{L^2_\xi\to L^2_x}\lesssim[a]_{15}. \tag{P3}
$$
All output frequencies are included. For any fixed smooth annular
$G$ we also show, writing $G_\lambda(\xi)=G(\xi/\lambda)$,
$$
 \boxed{\quad\|\mathcal K[G_\lambda]-G(D_x/\lambda)\|_{2\to2}
                    \lesssim_G e+\delta .\quad} \tag{P4}
$$
Here $D_x=-i\partial_x$. All constants are uniform in the slab
parameters and finite Sobolev norms above the specified orders.

## Local estimate with no differentiated amplitude

Let $\Omega$ be a fixed enlarged input annulus dilated by $\lambda$.
Use a smooth spatial bump $\alpha_i$ on a cube of side $O(M^{-1})$,
equal to one on the unit grid cube after scaling by $M$. Define
$S_{i,H_0}$ to be the integral (P3) with $H_0$ in place of $h$,
amplitude $\alpha_i(x)\mathbf1_\Omega(\xi)$. Take
$\mathcal B=\sup_{i,H_0}\|S_{i,H_0}\|_{2\to2}$ over translates and
(P1), with $U,C$ held fixed. It is finite at fixed $\lambda$ by
the Hilbert–Schmidt bound $C(\lambda/M)^{3/2}$. On an angular cap
of aperture $\vartheta$ this crude bound gains $\vartheta$.
Summing the cap norms against square-summed data on $O(\vartheta^{-2})$
caps loses that factor. We instead sum separated input pairs.

In $S_{i,H_0}^*S_{i,H_0}$ use dyadic cubes in the two frequency
variables $\xi,\xi'$ with the same grid. At side $M$ pair all
neighbors including cubes with touching closures. Otherwise use
the largest side $d=2^lM$, $l\ge0$, at which the cubes are
nonneighbors and their parents are neighbors. This partitions the
pairs up to null sets. There are boundedly many partners per cube
in either index at a given scale, including the bottom. Thus
Cauchy–Schwarz on the two cube indices bounds the scale cost by a
constant times the largest pair norm. The neighboring bottom pairs
cost $C$ by the absolute kernel bound $CM^{-3}$ on inputs of
volume $O(M^3)$.

For the other pairs $|\xi-\xi'|\simeq d$, $M\le d\lesssim\lambda$.
Write $q_d=d/M$, $\kappa=d q_d^{-1/5}\ge M$. Smooth $H_0$ to $H_s$
with a real even Fourier multiplier between zero and one equal to
one below $\kappa$ and zero above $2\kappa$. Then
$$
 \|H_s\|_\infty\lesssim\rho_0/M,\quad
 \|\partial_x^k H_s\|_\infty\lesssim_k\rho_0\kappa^{k-1}\ (k\ge1),
 \quad\|H_0-H_s\|_2\lesssim e\kappa^{-11/4}.
$$
For $F=(U+H_s C)(x,\xi)-(U+H_s C)(x,\xi')$, (D9) gives
$$
 |\partial_x F-(\xi-\xi')|\lesssim(D+D^2+\rho_0)d,\qquad
 |\partial_x^k F|\lesssim_k d\,\kappa^{k-1},\qquad 1\le k\le17 .
$$
Integrate one frequency derivative along the segment, splitting
at zero if necessary by continuity of the degree-one functions.
The $C$ terms use bounded $\partial_\xi C$ and
$|\partial_x^k\partial_\xi C|\lesssim M^k$, including the term
$H_s\partial_x\partial_\xi C$ of size $O(\rho_0)$.
The gradient is bounded below by $c d$ for small $e,\delta$.
Integrate by parts 16 times in $x$ using
$\partial_x F\cdot\partial_x/(i|\partial_x F|^2)$.
A derivative of order $k$ on its coefficient costs $C_k\kappa^k/d$,
and a derivative on the bump costs $CM$. The smoothed pair kernel
therefore costs $CM^{-3}(\kappa/d)^{16}$. Schur on the two frequency
cubes costs
$$
 C q_d^3(\kappa/d)^{16}=C q_d^{-1/5}. \tag{P5}
$$

Return to $H_0$ along $H_\theta=H_s+\theta(H_0-H_s)$, $0\le\theta\le1$.
Differentiating the paired exponential produces up to a unit factor
$$
 (H_0-H_s)(x)\big(C(x,\xi)-C(x,\xi')\big).
$$
Subtract $C(x,\xi_c)$ from both entries using a common center
within $O(d)$ of the two cubes, extending at zero by continuity.
Each difference is $O(d)$. Each resulting term factors as a product
of two local operators, one adjointed. The unchanged one costs at
most $\mathcal B$ since $H_\theta$ satisfies (P1) and its input cube
restriction is an orthogonal projection. The changed one costs at
most its Hilbert–Schmidt norm
$$
 C d^{3/2}d\|H_0-H_s\|_2
 \lesssim e d^{5/2}\kappa^{-11/4}
 =e M^{-1/4} q_d^{3/10}. \tag{P6}
$$
The power of $q_d$ is positive. The geometric sum stops at
$q_d\lesssim\lambda/M$, so it costs at most
$Ce M^{-1/4+3\sigma/10}\le Ce M^{-1/15}$.
Integrate in $\theta$, sum this and (P5) over scales and take
the supremum. The inequality
$\mathcal B^2\lesssim1+e M^{-1/15}\mathcal B$ gives $\mathcal B\lesssim1$.
Only the bare integral was used inside the supremum. In the earlier
[P5 calculation](O1-01-operator.md) the choice
$\kappa=d q_d^{-1/20}$ gives $q_d^{-9/80}$ in (P6) and requires
more than 60 integrations in (P5). Both choices are summable
in the stated range.

## Global kernel and one-point estimates

Partition $x,y$ into disjoint cubes of side $M^{-1}$ with centers
$x_i,x_j$ and let $R=|x_i-x_j|$. For each pair first use
independent variables $X'=M(x-x_i)$, $Y'=M(y-x_j)$, $z,w$ on a
fixed enlarged box. Write
$$
 \Delta=U(x,\xi)-U(y,\xi)+(\rho_0/M)(z C(x,\xi)-w C(y,\xi)).
$$
When $MR$ exceeds a sufficiently large fixed constant, (D8) gives
$$
 |\partial_\xi\Delta|\gtrsim R,\qquad
 |\partial_{X',Y',z,w}^{\le10}(M\partial_\xi)^j\Delta|
     \lesssim MR,\qquad 1\le j\le6 . \tag{P7}
$$
Indeed integrate $\partial_x\partial_\xi U$ along $[y,x]$ to get
the leading $x-y$ with $O((D+D^2)R)$ error. The two correction terms
cost $O(\rho_0/M)$ for one unscaled frequency derivative. For the
higher upper bounds the same segment formula uses up to ten scaled
spatial derivatives and five more scaled frequency derivatives
on $\partial_x\partial_\xi U$. The correction uses
$[\partial_\xi C]_{15}$. No derivative lands on the actual tail.

With $\mathfrak v=R^{-1}\partial_\xi\Delta$, integrate
by parts five times in $\xi$ using
$\mathfrak v\cdot(M\partial_\xi)/(iMR|\mathfrak v|^2)$. After extracting $(MR)^{-5}$
the coefficient of the paired exponential has ten bounded derivatives
in the eight box variables at cost $C[A]_{15}$ by (P7).
For nearby pairs take the original amplitude with no such integration.
Multiply the resulting coefficient by smooth box cutoffs equal to
one on the required ranges and expand it in a Fourier series in
those eight variables. Ten derivatives give coefficient suprema
in $\xi$ bounded by $C[A]_{15}\langle n\rangle^{-10}$,
$n\in\mathbb Z^8$, apart from the extracted factor. This sum
converges absolutely.

Now substitute $z_x,z_y$. Each Fourier factor is a product of
bounded multipliers in $x$ and $y$ separately. Its coefficient
is a frequency multiplier between the local operators
$S_{i,h},S_{j,h}^*$ restricted to the output cubes, using $\Omega$
large enough to contain its support. Their bounded norms give
pair cost $C[A]_{15}(1+MR)^{-5}$. Both row and column sums converge
on $\mathbb Z^3$, proving (P2) by discrete Schur. One can first
restrict to finite unions of cubes and exhaust space. Apply (P2)
there to $a(x,z,\xi)\overline{a(y,w,\xi)}$ in $T[a]T[a]^*$,
then exhaust again, proving (P3) with linear seminorm cost.
The same bounds allow outside bounded multipliers on either side
and integrals of such products with finite total norm.

## Change of frequency with a rough chord

For $x_\theta=y+\theta(x-y)$ set
$$
 \begin{aligned}
 J_h(x,y)&=\int_0^1\partial_x h(x_\theta)\,d\theta,\\
 B_c(x,y,w,J,\xi)&=
 \int_0^1\left(\partial_x U(x_\theta,\xi)-\xi+
           \frac{\rho_0 w}{M}\partial_x C(x_\theta,\xi)\right)\,d\theta
       +J C(x,\xi).
 \end{aligned} \tag{P8}
$$
At $w=z_y$, $J=J_h$ the phase difference is exactly
$(x-y)\cdot(\xi+B_c)$. First allow $w$ in its enlarged bounded
range and $J\in\mathbb R^3$ in an independent fixed small box.
By (D8)–(D9) and homogeneity,
$$
 |\partial_\xi B_c|+|B_c|/|\xi|
       \lesssim D+D^2+\rho_0+|J| .
$$
The $\partial_\xi C$ coefficient can be order one. Choose the
box first using the fixed affine bounds and then decrease $e,\delta$
so the actual chord lies in the box and the right side with its
constant is below $1/2$. The Lipschitz bound on $B_c$ holds also
across the origin by continuity and splitting the segment there.
Thus $\xi\mapsto\xi+B_c$ is globally bi-Lipschitz and onto by
contraction, with positive Jacobian off zero. Pull the flat kernel
back by this change for each fixed $x,y$ at the actual parameters.
The difference in (P4) is the kernel with paired exponential and
amplitude
$$
 A_c=G(\xi/\lambda)
     -G((\xi+B_c)/\lambda)\det(I_3+\partial_\xi B_c) . \tag{P9}
$$
All terms have support in a common fixed enlarged annulus in
$\xi/\lambda$, also for the independent parameters.

Uniformly there, through 15 scaled derivatives in the variables
of (P2) **holding $J$ fixed**,
$$
 [B_c/\lambda]_{15}+[\partial_\xi B_c]_{15}
       \lesssim e+\delta+|J|.
$$
In fact the segment differentiations introduce only bounded weights.
The derivative from the determinant on the term with $w$ uses
$M^{-1}\partial_x\partial_\xi C$, covered by
$[\partial_\xi C]_{16}$. For $\partial_x C/(M\lambda)$ use
$C=\xi\cdot\partial_\xi C$ and the same order 16 bound.
The terms from $U$ use the first line of
(D8). The dependence on $J$ is affine in both displayed symbols,
with bounded linear coefficients. Consequently $[A_c|_{J=0}]_{15}
\lesssim_G e+\delta$ by the fundamental theorem of calculus on
the profile and the determinant polynomial. For $1\le k\le8$,
$[\partial_J^k A_c]_{15}\lesssim_G1$ by the same argument, using
at most 23 derivatives of $G$. This uses no smallness of a
$J$ derivative.

Taylor expand (P9) at $J=0$ through degree seven. For the constant
term use (P2) directly. Each entry of the actual $J_h$ is
$$
 (2\pi)^{-3/2}\int_0^1\!\int i\zeta_j\,\widehat h(\zeta)
 e^{i\theta x\cdot\zeta}e^{i(1-\theta)y\cdot\zeta}\,d\zeta\,d\theta .
$$
The coefficient mass is $O(\rho_0)$ by (P1), and each exponential
multiplies on one side only. Thus degree $k=1,\ldots,7$ costs
$O_G(\rho_0^k)$ by (P2) and integration of the operator norm bounds.

For the integral remainder substitute the actual parameters and
differentiate only in frequency. The amplitude through five
$M\partial_\xi$ derivatives costs $C_G\rho_0^8$. By (P8) the
phase gradient in $\xi$ has size at least $|x-y|/2$, and its
scaled frequency derivatives through order five are bounded by
$C|x-y|$. Five integrations by parts when $M|x-y|\ge1$ and
the volume estimate otherwise bound the kernel by
$$
 C_G\rho_0^8\lambda^3(1+M|x-y|)^{-5}.
$$
The Schur cost is
$$
 C_G\rho_0^8(\lambda/M)^3
      \lesssim_G e^8 M^{3\sigma-2}
      \le C_G e^8 M^{-1/6}. \tag{P10}
$$
This proves (P4) with no differentiation in $x,y$ of the actual
chord. In particular the argument applies at any initialization
time, without using a flat spatial phase there.

## Comparison with the interpolation argument

For the linear bound we used the differentiated smallness in
[(D6)](A0-01-phase.md). One can instead start from the proposed
[L1-01-optics (O1)–(O6)](L1-01-optics.md) including the first
mixed derivative bound before (O6). Then the two errors in the
first line of (D8) are $O(e+\delta)$ in value, with bounded
scaled derivatives through order 30. Indeed for the first error
a scaled derivative of positive momentum order on $d\mathscr U$
costs $P^{-1}$ in (O5), absorbing the unscaled first derivative.
These assertions use at most order 31 of those unit-annulus
bounds. At each point interpolate on scaled coordinate balls of
radius $r=(e+\delta)^{1/30}$ in a fixed enlarged annulus. The
order $k\le15$ bound is $C_k((e+\delta)r^{-k}+r^{30-k})$ by
Taylor expansion, since the coefficients of a polynomial of
bounded degree on a unit ball are controlled by its supremum.
The scaled frequency radius fits on the enlargement by
$M/\lambda\lesssim1$. This gives $O((e+\delta)^{1/2})$ through
order 15 for the two errors, and hence the same rate for (P4).
In (P5)–(P7) only the undifferentiated mixed derivative needs to
be close to identity. This verifies the quantitative test also
under the earlier, weaker symbol estimates.
