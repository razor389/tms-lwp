# D18d · Observation intervals and sharp powers

23 December 2026 · [Proposition](D18-segment.md) · [Smooth graph energy](D14-covariant.md)

## 1. Concentration at any prescribed time

For each allowed plane and every closed interval
$K\subset I$ of length $0<h\le1/2$, we give exact
solutions showing that all three powers in D18a (1)–(2)
are optimal. The data are always at zero. Set
$\tau=\operatorname{mid}(K)$ and take dyadic
$h^{-1}\le\lambda=2^j<2h^{-1}$.

Let $P$ be the rescaled annular symbol of $P_j$. Fix
a nonnegative, nonzero smooth Fourier bump $\widehat g$
supported in a small open disk where $P>0$, disjoint
from its reflection. Such a disk exists near $(1,0)$
by the cutoff convention. In this part $g$ denotes the
fixed profile. For either $\iota=\pm1$ define the real
flat solution
$$
 f(t,x)=\operatorname{Re}\big(
    e^{i\iota\lambda(t-\tau)|D_x|}g\big)(\lambda x).
 \tag{1}
$$
Its two reflected supports are disjoint. Since the
phases have unit modulus, uniformly in $t$ and $\tau$,
$$
 \|f[t]\|_{\mathcal H^b}\simeq_b\lambda^{b-1},
 \qquad \|df(t)\|_{H^3}\lesssim\lambda^3 .
$$
Here $d\xi=\rho\,d\rho\,d\omega$ in dimension two, so a
fixed sector at frequency $\lambda$ fills area comparable
to $\lambda^2$. Plancherel gives the spatial factor
$\lambda^{-1}$ for $f$. The derivative of its time
phase contributes one power of $\lambda$.

Choose a fixed small $c_1>0$. Throughout
$$
        |x|\le c_1/\lambda,\qquad |t-\tau|\le c_1/\lambda
 \tag{2}
$$
both $f$ and $P_j f$ are bounded below by a positive
constant. Indeed the cosine on the original frequency
disk stays above $1/2$ for $c_1$ small and $P$ is real
and even. The time portion of (2) lies in $K$.
No estimate for a sum over angular patches is needed.

## 2. Realization by smooth graph differences

Take the plane as $\widetilde F=0$. For the other solution
take data $D=\delta f[0]$ with
$\delta=\kappa\lambda^{-8}$ and $\kappa>0$ fixed small.
Then $\mathfrak b(D)=\|q[D]\|_{H^{4/3}}\lesssim
\delta\lambda^{4/3}$. D14a (1) and D14c (10) give
a smooth exact graph on $I$ with the required margin
and $\sup_I\|q(t)\|_{H^3}\lesssim\delta\lambda^3$.

For $R=q-\delta\,df$ the solved system has zero data and
$$
 \partial_t R=\mathsf A^i(0)\partial_i R+
             (\mathsf A^i(q)-\mathsf A^i(0))\partial_i q .
$$
The first matrices are symmetric since $\mathsf S(0)$
is the identity. The last term has $H^2$ norm at most
$C\|q\|_{H^3}^2$. Indeed for two spatial derivatives
the terms with two derivatives on a coefficient use
$\|\partial_x q\|_\infty\lesssim\|q\|_{H^3}$, and the
coefficient without derivatives is $O(|q|)$ after
subtraction. Integrate the constant coefficient $H^2$
energy in either direction and recover the height by
time integration. Thus
$$
 \sup_I\|F(t)-\delta f(t)\|_{H^2}
     \lesssim\delta^2\lambda^6\le\kappa\lambda^{-2}\delta . \tag{3}
$$
Sobolev embedding and the uniform kernel bound for $P_j$
transfer the two lower bounds of §1 to $F$ and $P_j F$
at size $c_2\delta$ on (2). This comparison is uniform
even when $\lambda|\tau|$ is large.

For $O=L^p_K L^r_x$ equal to $S(K)$ or $S_0(K)$,
$$
\begin{aligned}
 \frac{\|F\|_O}{\|D\|_{\mathcal H^{1/2}}}
        &\gtrsim h^{1/p+2/r-1/2},\\
 \frac{\lambda^{b-5/6}\|P_j F\|_{L^4_K L^\infty_x}}
       {\|D\|_{\mathcal H^b}}&\gtrsim_b h^{1/12}.
\end{aligned} \tag{4}
$$
The first exponents are $1/20$ and $3/56$. Thus the sharp
powers persist for actual nonlinear differences, including
intervals that cross or avoid the initial slice. This
tests the uniform inequalities even arbitrarily close
to a plane.

## 3. If the observation set has gaps

D18a uses the length of a closed subinterval as in D14
and D17. For an arbitrary compact set $D_t\subset I$,
use a finite or countable cover by intervals
$K_\nu\subset I$ of lengths $0<h_\nu\le1$. In the bound
for $\|\Delta F\|_{L^p(D_t)L^r_x}$ replace the interval
gain $h^\alpha$ by
$$
                    \left(\sum_\nu h_\nu^{p\alpha}\right)^{1/p}.
$$
For $Y_{b-5/6}(D_t)$ replace $h^{1/12}$ by
$(\sum_\nu h_\nu^{1/3})^{1/4}$. For this bound choose $\delta>0$
so $b\pm\delta$ are both interior. On each fixed graph
apply D18c (7) to the linear variation with data $P_kD_*$
at these two orders. Take the smaller bound at output
$j$, using D18c (2). Sum the variations in $k$ by
linearity, then integrate along the original path.
This gives, simultaneously for every $K_\nu$, with
$d_j=C_b\sum_k2^{-\delta|j-k|}\|P_k D_*\|_{\mathcal H^b}$
and $\|d\|_{\ell^2}\lesssim_b\|D_*\|_{\mathcal H^b}$,
$$
 \mu_j^{b-5/6}\|P_j\Delta F\|_{L^4_{K_\nu}L^\infty}
 \le h_\nu^{1/12} d_j .
$$
Add fourth powers at each fixed $j$ and then sum squares.
Using only separate square sums for different intervals
would not justify this order of summation.
One may take the infimum over covers in each bound.

There is a limitation to using interval estimates alone.
Take $\lambda=2^{3l}$, $\lambda^{1/3}$ equally spaced times
in $[0,1]$, and disjoint closed pulses of length $\lambda^{-1}$
about them inside this interval. Their union has measure
$\lambda^{-2/3}$. A numerical output of height $\lambda^{1/2}$
on those pulses and zero elsewhere has weighted fourth
norm $\lambda^{-1/3}\|\cdot\|_{L^4}$ comparable to one
on the union. On every interval of length $h$ its fourth
power after weighting is at most
$$
 C\min(h\lambda^{2/3},\lambda^{-1/3}+h)
$$
by the number of pulses meeting the interval. This passes
even the weight in D18c (1). The example concerns numbers
alone. It leaves open the same gains in terms of Lebesgue
measure alone on arbitrary closed sets for the equation.
