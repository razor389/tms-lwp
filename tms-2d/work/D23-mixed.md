# D23c · Mixed norms and sharp powers

23 December 2026 · [Physical estimate](D23-stability.md) · [Frequency sum](D23-blocks.md) · [Concentration](D18-sharpness.md)

## 1. From the fourth norm to mixed norms

Let $1\le p\le\infty$, $2\le q\le\infty$ and set
$$
 d=1-2/q,\quad \theta=\min(d,4/p),\qquad
 b\ge d-\theta/6,\qquad \kappa=1/p-(d-b)_+ .
$$
Use $b$ for the trace order and $u$ for the sequence
exponent in D23b (1). Then
$$
 R^{1-1/p-2/q}\|\Delta\phi\|_{L^p_J L^q_x}
  \lesssim h^\kappa
       \|(A^R_{j,b}(\Delta D))_j\|_{\ell^u} . \tag{1}
$$
Here $h=|J|/R\le1$ and the bound holds in the following
cases whenever D23b (1) holds, including its extensions
in D23d–e. Constants may depend on the exponents.

For $b>d$ or $d-\theta/6<b<d$, any $u$ works.
At $b=d$ or $b=d-\theta/6$ use $u\le2$ for finite $q$,
and $u=1$ for $q=\infty$.

At unit scale the bound on a single block relative to
$V_{j,b}(\Delta U)$ is
$$
 h^{1/p-\theta/4}\mu_j^{d-b-\theta/6} M_j(h)^\theta .
 \tag{2}
$$
Indeed interpolate the two norms of the height using
weight $\theta$ on the fourth norm. This gives
$L^{4/\theta}L^{2/(1-\theta)}$. Increase the spatial
exponent by Bernstein at cost $\mu_j^{d-\theta}$ and
apply time Hölder. For $b>d$ use just the trace with
cost $h^{1/p}\mu_j^{d-b}$.

For $d-\theta/6\le b\le d$ divide (2) by $h^\kappa$.
Use the first branch of $M_j$ below $h\mu_j=1$ and
$M_j\lesssim h^{1/12}$ above. The remaining factors are
$$
 \begin{cases}
     (h\mu_j)^{d-b},& h\mu_j\le1,\\
     (h\mu_j)^{d-b-\theta/6},& h\mu_j>1.
 \end{cases} \tag{3}
$$

## 2. Summing and testing the physical powers

Strict inequalities give two summable geometric tails.
At equality and finite $q$ sum by D16b (1) with time
exponent $4/\theta\ge4$ before the last time Hölder step.
Minkowski puts the square sum outside the time norm.
For $\theta=0$ use the supremum. At $q=\infty$ the
$\ell^1$ bound suffices. Returning by D23a (4) gives (1).

At $b=1/2$ the two block factors (2) in D23a (1) are
$M_j^{3/5}$ and $\mu_j^{-1/84}M_j^{1/2}$. In the second
case $d=4/7$, $\theta=1/2$ and (3) has exponents
$1/14,-1/84$. The first case needs the square sum at
high frequency. The gains are exactly $1/20,3/56$.
The same estimates apply to either time direction.

To test a power of $R$, fix a nonnegative smooth compact
$G$ equal to one on $B_2$. Use unit data $(aG,0)$
against zero with $a>0$ small. In physical variables the
data are $(R a G(x/R),0)$ with $Q\ge1$. Their slope
norm is $R^{-1/3}a\|\partial G\|_{\dot H^{4/3}}$.
For $R=c(1+M)^{-3}$, $M\ge1$, choose $a$ small enough
to meet this bound by $M$ and any fixed $A>0$. This
works for every $0<q_*\le1$.

On $B_1$ the unit solution still equals $a$ for $|\tau|\le1$
by comparison with the constant graph, D21a (2).
Thus the physical norm on a time half costs at least
$c_{p,q}aR^{1+1/p+2/q}$ while the input norm in (1)
is $C aR^2$. As $R\downarrow0$ no smaller power of
$R$ works in (1) with this input normalization.
For a bound asserted at all positive homogeneous scales
$R=cM^{-3}$ the same test with $M\downarrow0$ excludes
a larger power.

## 3. Sharpness of the gain on short intervals

Fix one allowed scale $R$ with $M>0$. Use dyadic
$0<h<1$ in the unit variables. The data
$$
          (a h^{4/3}G(y/h),0)
$$
have uniform homogeneous slope norm $C_G a$ and
supremum slope norm $O(a h^{1/3})$. They meet the same
physical bounds for $a$ sufficiently small. The input
norm of D23b at order $b>0$ is at most
$C a h^{4/3+1-b}$ for every sequence exponent. Indeed
below frequency $1/h$ use the $L^2$ norm and sum
$\mu_j^b$. Above it apply any integer derivative of
order greater than $b$ before summation.

By D21a the solution equals $a h^{4/3}$ for
$|y|<h$, $|\tau|\le h$. On either interval from zero
of length $h$ the ratio of mixed norm to input is
therefore at least
$$
            c h^{1/p+2/q+b-1}=c h^{1/p+b-d}.
$$
When $b\le d$ this forces the exponent in (1). When
$b>d$ the fixed profile of §2 gives $c h^{1/p}$.
In particular neither short gain in D23a can be
increased even for smooth data with zero initial
velocity. If D23e (2) is imposed, take
$a=a_0(1+|\log h|)^{-1/4}$ with $a_0$ small. Splitting
at $h^{-1}$ as above bounds the weighted slope norm by
$C a(1+|\log h|)^{1/4}$. The amplitude cancels in the
ratio. This test needs only an interval at zero.
D18d §§1–2 also treats concentration at prescribed
times in the normalized chart.

At half order the power of $R$ in (1) plus the short
gain equals $1/2$ for both pairs. Thus one may equally
write their weights as $R^{1/2}|J|^{-\kappa}$.
These tests of the powers keep the indicated norm on
the right. They imply no sharpness of $7/3$ for existence.

## 4. The point sample at half order

There is a sharp refinement of D23a (2). On each
cell with $b=1/2$ one has
$$
     |\Delta p_i|\lesssim d_i+\epsilon^{9/11} d_i^{2/11}.
     \tag{4}
$$
Indeed inside $B_2$ the perturbation slopes have
$C^{1/3}$ seminorm $O(\epsilon)$ by the cutoff data
bound in D23a §2. For a displacement $z$ apply Fourier
Cauchy–Schwarz, using
$\int |e^{iz\cdot\xi}-1|^2|\xi|^{-8/3}\,d\xi=C|z|^{2/3}$.
Test against the rescaled unit mass bump of radius
$0<l\le1$. Its $H^{1/2}$ norm and the $H^{-1/2}$ norms
of its derivatives are at most $C l^{-3/2}$.
Thus the sample costs at most
$C(l^{-3/2} d_i+\epsilon l^{1/3})$. For positive
$d_i,\epsilon$ choose $l=\min(1,(d_i/\epsilon)^{6/11})$.
The limiting cases follow directly.

Take $G_1$ smooth in $B_{1/4}$, compactly supported
with $\partial_1G_1(0)=1$. Against zero use
$$
       f=a\lambda^{-4/3}G_1(\lambda y),\qquad
       v=\partial_1 f,\qquad \lambda\to\infty .
$$
Here $Q=1+|\partial_2 f|^2\ge1$ and the homogeneous
slope norm is a fixed multiple of $a$. Take $a$
sufficiently small at one fixed scale. Then
$\epsilon\lesssim a$, $|\Delta p_0|\simeq a\lambda^{-1/3}$
and $d_0\simeq a\lambda^{-11/6}$ by spatial scaling.
For the velocity use $\dot H^{-1/2}$ as an upper bound,
finite since $|\xi|^{-1}$ is locally integrable on the
plane. The height supplies the lower bound. This excludes
a linear sample estimate and any larger exponent of $d_i$
in (4) at fixed $\epsilon$. The averaging argument in
D23a avoids summing this fractional modulus over cells.
