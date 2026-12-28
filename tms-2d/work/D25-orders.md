# D25 · Number of derivatives of the paired amplitude

23 December 2026 · Supplement to [the fixed-time estimate](../tex/fixedtime.tex)

## Claim and scope

Keep the phase and tail hypotheses of Section 3 of the
[D25 manuscript](D25.md). Write $\lambda=2^j$, $j\ge1$,
$M=M_c=2^{\lfloor 2j/3\rfloor}$, $\Phi=U+h_c C_{\rm ph}$
and $z_x=M h_c(x)/\tau$ with the same zero convention.
For an amplitude supported in the fixed enlarged annulus
$\xi/\lambda\in\Omega^*$ the kernel is
$$
 \mathcal K[A] (x,y)=\frac{1}{(2\pi)^2}
 \int e^{i(\Phi(x,\xi)-\Phi(y,\xi))} A(x,y,z_x,z_y,\xi)\,d\xi .
$$
Take $[A]_k$ to be the maximum of the supremum norms through
total order $k$ in
$$
 M^{-1}\partial_x,\quad M^{-1}\partial_y,\quad
 \partial_z,\quad\partial_w,\quad M\partial_\xi
$$
on the full spatial plane in each variable and $|z|,|w|\le2$.
We claim the frequency-independent estimate
$$
 \|\mathcal K[A]\|_{L^2_x\to L^2_x}\lesssim [A]_5 .
$$
Five is optimal among integer total orders for smooth general
two-point amplitudes in these seminorms. This says nothing about
the minimal orders on the phases, symbols $G$ of $\xi/\lambda$
alone, factored columns or the Sobolev threshold for the PDE.
The draft uses the direct ten-derivative bound.

## Upper bound

Use the positive-weight estimate of Section 3.3 for the annular
operators on cubes $Q_i$ of side $M^{-1}$,
$$
 S_{Q_i} f(x)=\frac{\mathbf1_{Q_i}(x)}{2\pi}
   \int_{\lambda\Omega^*}e^{i\Phi(x,\xi)}f(\xi)\,d\xi,\qquad
 \|S_{Q_i}\|_{L^2_\xi\to L^2_x}\lesssim 1.
$$
Only their restrictions to smaller output sets will be needed.

Without changing the values
at $z=z_x,w=z_y$, multiply by fixed cutoffs equal to one on
$[-1,1]$ and supported in $(-2,2)$ in each of $z,w$. Extend by
zero. Decompose the amplitude in the six variables
$X=(Mx,My,z,w)$ by smooth dyadic Fourier cutoffs,
$A=\sum_{\mu=1,2,4,\ldots}A_\mu$. Use one low pass at $1$ and the
differences between consecutive low passes. The frequency $\xi$
is a parameter. Its support stays in $\lambda\Omega^*$.

For $D=M\omega\cdot\partial_\xi$ in any unit direction,
$$
 \|(\mu^{-1}\partial_X)^\alpha D^k A_\mu\|_\infty
       \lesssim [A]_5 \mu^{k-5},\qquad |\alpha|\le7,\quad 0\le k\le4 .
 \tag{1}
$$
Indeed for $\mu>1$ the rescaled convolution kernel, including
the derivatives on it, has all moments zero. Subtract the Taylor
polynomial of $D^k A$ through degree $4-k$ at the evaluation
point. The remainder costs $[A]_5$ times the displacement to
power $5-k$. The kernels at unit scale are Schwartz, giving (1).
For $\mu=1$ use the integrable differentiated low pass directly.
In particular the original sum converges uniformly and can be
used in every bounded spatial compression at fixed $\lambda$.

Subdivide each original cube $Q_i$ of side $M^{-1}$ into $\mu^2$
squares of side $(\mu M)^{-1}$. Since $|\partial_x z_x|\le M$ by
the tail bound, the values of $(Mx,z_x)$ on each square stay
within $C/\mu$ of the values at the center. For a pair of squares,
cut off in a box in the six independent variables $X$ of size
$C'/\mu$ about these two centers and their tail values. Take the
cutoff equal to one on all the substituted points of this pair.
The phase
$$
 \Psi=U(x,\xi)-U(y,\xi)+\frac{\tau}{M}
           (zC_{\rm ph}(x,\xi)-wC_{\rm ph}(y,\xi))
$$
is defined throughout these boxes, even for $\mu=1$, with $z,w$
uniformly bounded there.

Use $R=|i-j|$ for the separation of the original cubes. If
$R$ exceeds a fixed large constant, take $\omega$ along the
original center difference from $j$ to $i$. Then $v=D\Psi/R$
is at least $1/2$ and
$$
 |(\mu^{-1}\partial_X)^\alpha D^k v|\lesssim 1,\qquad
          |\alpha|\le7,\quad 0\le k\le4 .
$$
As in Section 3.4, for the $U$ terms use the segment when no
spatial derivative falls and pair the first spatial derivative
with $D$ otherwise. This uses at most $6+4=10$ derivatives
of $\partial_\xi\partial_x U$ and $7+4=11$ of
$\partial_\xi C_{\rm ph}$. Box rescaling only improves the
bounds. All constants are uniform in the two squares.

With no frequency integrations by parts, seven integrations
for the Fourier coefficients in the rescaled box give a bound
$C[A]_5 \mu^{-5}\langle n\rangle^{-7}$ for $n\in\mathbb Z^6$.
Alternatively for distant cubes apply $a\mapsto-D(a/(iRv))$
four times before the box expansion. By (1) the cost is
$C[A]_5 R^{-4}\mu^{-1}\langle n\rangle^{-7}$. Each mode evaluated
at the true endpoints factors through restrictions of
$S_{Q_i}, S_{Q_j}^*$ with unimodular multipliers. Consequently
the norm for a single pair of squares is at most
$$
 C[A]_5\min\{\mu^{-5},(1+R)^{-4}\mu^{-1}\}.
$$
For bounded $R$ the first estimate suffices by enlarging $C$.
For the block $Q_j\to Q_i$, the matrix of these bounds has
$\mu^2$ entries per row and per column. Schur's test on the
square norms costs $\mu^2$. Summing dyadically gives
$$
 \sum_\mu\min\{\mu^{-3},(1+R)^{-4}\mu\}\lesssim (1+R)^{-3}
$$
by splitting at $\mu=1+R$. This is summable on the original
two-dimensional cube lattice. Exhaustion proves the claim.

## Upper bound at order four

In fact with $\Lambda=\lambda/M$ the borderline bound is
$
 \|\mathcal K[A]\|_{L^2_x\to L^2_x}\lesssim
               [A]_4\log(2+\Lambda).
$
Repeat (1) with $[A]_4\mu^{k-4}$. For $k\le3$ subtract
through degree $3-k$. For $k=4$ use the integrable kernel
directly. After the square sum each original block costs at most
$
 C[A]_4\sum_\mu\min\{\mu^{-2},(1+R)^{-4}\mu^2\}
          \lesssim [A]_4(1+R)^{-2}.
$
There is also a bound $C[A]_4\Lambda^2(1+R)^{-4}$ per block.
Indeed use the original amplitude at the true endpoints and
integrate directly four times in frequency for distant cubes.
The denominator above and its four $D$ derivatives are controlled
independently of the tail derivatives. The pointwise kernel bound
is $C[A]_4\lambda^2(1+R)^{-4}$ by frequency support, also for
nearby cubes by absolute values. Multiplication by the area
$M^{-2}$ bounds the block norm. Sum the first block bound for
$R\le\Lambda$ and the second for $R>\Lambda$. The former costs
at most a logarithm in dimension two and the latter is summable
with an absolute bound.

## Failure at order four

Use $U=x\cdot\xi$ and zero correction. Unitary dilation to
$X=Mx$, $Y=My$, $\vartheta=\xi/M$ converts the kernel to the
usual flat kernel with measure $(2\pi)^{-2}d\vartheta$ and
ordinary amplitude derivatives in $X,Y,\vartheta$. Put
$\Lambda=\lambda/M$ and $\vartheta_0=\Lambda\zeta_*$ with
$\zeta_*$ in the interior of $\Omega$. Choose nonnegative
nonzero smooth bumps $\chi_1,\psi_1$ supported in
$1<|\cdot|<3/2$ and the open unit ball, respectively.
In the new variables take the amplitude
$$
 \sum_{1\le r\le c\Lambda,\ r\ {\rm dyadic}}
 r^{-4}\chi_1((X-Y)/r)
 e^{-i(X-Y)\cdot(\vartheta-\vartheta_0)}
 \psi_1((\vartheta-\vartheta_0)/r) .
$$
Take $c>0$ small enough to keep the frequency support inside
$\Lambda\Omega$. There is no dependence on $z,w$. The spatial
separation shells are disjoint. Each derivative costs at most
$O(r)$ on the support of a summand, including in mixed products,
so the order-four seminorm is uniformly bounded.

After conjugation by modulation at $\vartheta_0$ the kernel is
$$
 (2\pi)^{-2}\!\left(\int\psi_1\right)
    \sum_{1\le r\le c\Lambda,\ r\ {\rm dyadic}}
                      r^{-2}\chi_1((X-Y)/r).
$$
This positive convolution kernel has equal mass on each shell.
Its multiplier is continuous and attains its supremum in modulus
at zero. Thus the $L^2$ norm grows like $\log\Lambda$ as
$\lambda\to\infty$. This rules out a uniform bound by $[A]_4$.
