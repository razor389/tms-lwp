# D18g · Which trace bounds can fail

23 December 2026 · [Summation](D18-endpoints.md) · [Smooth data](D18-segment.md)

## 1. A test of the four separate norms

On $0\le t\le1$, consider a bound for $\int U V y z\,dx\,dt$
by the two separate form norms of D18e §2 at $\sigma=1/3$
and the separate wave norms at $1/6,5/6$. Use square sums
in all four norms. For a wave at order $b$ use
$$
 \left\|\left(\mu_i^b\sup_K\|P_i z\|_2+
            \mu_i^{b-5/6}M_i^{-1}
                       \|P_i z\|_{L^4_K L^\infty}\right)_i\right\|_2 .
$$
Zero time derivatives suffice in this test. The bound fails
even for a signed integral of scalar products. The profiles
are independent functions with no geometric relation or
wave equation imposed.

Choose a nonnegative Schwartz function $\psi$ with Fourier
support in the unit disk and $\psi(0)>0$, for instance
the squared modulus of a Schwartz function with Fourier
support in the disk of radius $1/2$ and nonzero mean
in frequency.
Write $\psi_\nu=\psi(\nu^{5/6}x)$, $\lambda=2^{2N}$.
Take, independently of time,
$$
\begin{aligned}
 U=V&=\lambda^{1/2}\psi_\lambda\cos(\lambda x^1),\\
 y&=\lambda^{2/3}\psi_\lambda\cos(2\lambda x^1),\\
 z&=N^{-1/2}\sum_{k=k_0}^N\psi_{2^k}\cos(2^k x^1).
\end{aligned}
$$
For fixed large $k_0$ each summand lies on its stated
annulus up to bounded overlap. The $L^2$ cost of each
profile without its amplitude is $O(\nu^{-5/6})$.
All four norms are bounded, even uniformly on subintervals
since $M_i\ge h^{1/4}$. At the spatial scale of $U$,
$z/\sqrt N$ tends to $\psi(0)$. Thus
$$
 \lim_{N\to\infty} N^{-1/2}\int U V y z\,dx\,dt
             =\tfrac14\psi(0)\int\psi^3\,dx>0 .
$$
Indeed set $X=\lambda^{5/6}x$, replace $z/\sqrt N$ by
its limit by dominated convergence and expand the three
cosines. Nonconstant phases vanish by integration by parts.
Interchanging the two waves tests the opposite endpoint.

## 2. The other orders and the actual equation

For $1/3\le\sigma\le5/12$ take the amplitude of each
form to be $\lambda^{5/6-\sigma}$ and that of $y$ to be
$\lambda^{b-1/6}$ at order $1-b$. Take $z$ fixed, a
Schwartz function at low frequency with $z(0)>0$.
The same calculation now gives growth of order
$$
           \lambda^{b-1/6-2\sigma}
                 =\lambda^{b-1/2-d_\sigma}
$$
for $b>1/2+d_\sigma$. Interchanging roles covers
$b<1/2-d_\sigma$. This tests only a proof that uses
the separate norms. The signed contraction, evolution
and possible cancellation in the Jacobi equation all
remain available.

There is a wider necessary range for actual graphs.
Already for $p=0$, a uniform estimate
$$
 \sup_I\|\Delta F[t]\|_{\mathcal H^b}
           \le C\|D_*\|_{\mathcal H^b} \tag{1}
$$
with $E_{1/3}$ small and $E_\sigma$ bounded requires
$$
                       -\sigma\le b\le 1+\sigma . \tag{2}
$$
We prove necessity only. This leaves a gap on both
sides of D18f. In particular it does not decide (1)
at $1/6,5/6$ under the small slope hypothesis alone.

We use a spatial cutoff $\chi$ equal to one on $B_R$
and compactly supported. For D14a (4) choose $C$ so
$\pm\mathsf B^i\nu_i-C\mathsf S\le0$ throughout the
coefficient ball for every unit $\nu$. Fix $R>C+3$.
Two smooth solutions there with equal data on $B_R$
agree on $B_{R-C|t|}$ for $|t|\le1$. Indeed subtract
the slope equations as in D18a (6), use the order zero
energy of D18b (1) on the shrinking disks and discard
the nonpositive boundary term. Interior coefficients
are bounded on this compact cone for each solution pair.
Zero initial energy persists. Recover the height from
the velocity. This argument also works for a local
comparison solution. In the examples write
$a=\epsilon\lambda^{-1-\sigma}$ and choose $c_0,\epsilon>0$
sufficiently small after fixing $\chi$.

## 3. High output from a change in the slow velocity

With only one active spatial coordinate, the equation is
$$
 (1+F_x^2)F_{tt}=2F_tF_x F_{tx}+(1-F_t^2)F_{xx},
                  \qquad x=x^1 . \tag{3}
$$
For $d(c)=\sqrt{1-c^2}$ take the exact profiles
$$
        F_c=ct+\frac a\lambda\sin(\lambda(x^1-d(c)t)).
$$
Indeed on writing $X=F_x$, the two sides of (3) after
factoring $F_{xx}$ have respective coefficients
$d^2(1+X^2)$ and $-2d(c-dX)X+1-(c-dX)^2$.
They agree. All slopes are small and
$Q(dF_c)=(d(c)+cX)^2$.

Compare $c=c_0$ and $c=c_0+\lambda^{-1}$ for large
$\lambda$. Multiply the height and velocity data by
$\chi$ on the plane $\mathbb R^2$. D14a gives smooth
solutions on $I$ since
$$
 E_\sigma\lesssim_\chi c_0+\lambda^{-1}+a\lambda^{1+\sigma}.
$$
The cone comparison identifies them on $B_1$ for all
$t\in I$. The two initial heights agree. The initial
velocity difference is the sum of a low term of size
$\lambda^{-1}$ and a cutoff cosine of size
$O(a\lambda^{-1})$. Therefore
$$
        \|D_*\|_{\mathcal H^b}
              \lesssim_b\lambda^{-1}(1+a\lambda^{b-1}) .
$$
Here and below
$\|\chi e^{i\lambda x^1}\|_{H^r}\lesssim_{r,\chi}\lambda^r$
for each real $r$. Split the translated Fourier integral
at distance $\lambda/2$ from its center and use rapid
decay on the complement.

At $t=1/2$ the phase separation tends up to sign to
$d'(c_0)/2$, nonzero modulo $2\pi$. Test the height
difference against $\zeta(x)e^{-i\lambda x^1}$, with
$\zeta$ smooth, supported in $B_1$ and of integral one.
The constant difference and the reflected mode give
rapid decay. The other mode gives a pairing of size
comparable to $a/\lambda$. By the $H^{-b}$ test bound,
$$
              \|\Delta F(1/2)\|_{H^b}\gtrsim_{b,c_0} a\lambda^{b-1}.
$$
The ratio to the initial distance diverges for $b>1+\sigma$.

## 4. Low output from oscillatory velocities

Use common initial height and opposite velocity perturbations
$$
 D_0^\pm=\chi\,\frac a\lambda\sin(\lambda x^1),\qquad
 D_1^\pm=\chi\,(c_0\pm a\sin(\lambda x^1)).
$$
D14a applies as before and $\|D^+-D^-\|_{\mathcal H^b}
\lesssim_b a\lambda^{b-1}$. For the difference of velocities
on $B_1$ at $t=\tau/\lambda$, $0\le\tau\le1$, we claim
$$
\begin{aligned}
 \Delta F_t(\tau/\lambda,x)
    &=2a\sin(\lambda x^1)\cos(d(c_0)\tau)\\
    &\quad+\frac{4c_0 a^2\tau}{1+a^2\cos^2(\lambda x^1)}
                          +O(a^2\tau^2).
\end{aligned} \tag{4}
$$
A bound on the second derivative of the nonlinear
remainder is needed here since $a$ tends to zero.

Fix $x_0\in B_1$ and use $\lambda F^\pm(\tau/\lambda,
x_0+z/\lambda)$, which has the same slope equation.
On $|z|\le R$ its data for large $\lambda$ agree with
$$
       \chi(z)\big(a\sin(z^1+\lambda x_0^1),
                           c_0\pm a\sin(z^1+\lambda x_0^1)\big).
$$
Use these unit scale data on $\mathbb R^2$ and the cone
comparison of §2. For both signs apply D18a (4) with $m=6$
and step one from the base data to the data with amplitude $a$.
The squared norm on the right gives
$$
          q^\pm=q^0+a q^\pm_{\rm lin}+O_{C_\tau H^5_z}(a^2).
$$
Indeed all higher norms in the lemma are uniform for
these data, including the arbitrary phase. The linear
slopes are uniformly bounded by D18b (1) applied to
the unit direction. The expansion holds also for
$\partial_\tau^2 q^\pm$ with error $O_{L^\infty}(a^2)$.
To see this put $P(q)=\mathsf A^i(q)\partial_i q$.
The second derivative is
$$
 D\mathsf A^i(q)[P(q)]\partial_i q+\mathsf A^i(q)\partial_i P(q).
$$
Taylor expand this smooth function of the spatial jet
through order two, using $H^5\subset W^{2,\infty}$.
The linear term is the differentiated linear evolution.

## 5. The nonoscillatory term

In the inner cone the base solution is $c_0\tau$.
The linearized height equation is
$\partial_\tau^2 f=d(c_0)^2\Delta_z f$.
The two linearized heights have the same initial height
and velocity difference $2\sin(z^1+\lambda x_0^1)$
there. The same cone energy for the linear equation gives
at $z=0$ the velocity difference
$2\sin(\lambda x_0^1)\cos(d(c_0)\tau)$.

Subtract $a$ times this last expression from the exact
velocity difference. The result vanishes at zero and its
first derivative there is, by (3), with $\omega=\lambda x_0^1$,
$$
 \frac{4c_0a^2\cos^2\omega+4c_0a^2\sin^2\omega}
      {1+a^2\cos^2\omega}.
$$
The mixed derivative in (3) produces the cosine square
and the spatial second derivative the sine square.
The linear term has zero derivative there. The second
derivative of the remainder is $O(a^2)$ by §4.
Taylor's formula gives (4) uniformly on $B_1$.

Choose $\zeta\ge0$ as in §3 and fix $\tau>0$ sufficiently
small in terms of $c_0$ and the remainder constant.
Test (4) against $\zeta$. The linear term has rapid decay
in $\lambda$. The second term is positive and dominates
the integrated error. Hence for all large $\lambda$,
$$
 \|\Delta F_t(\tau/\lambda)\|_{H^{b-1}}\gtrsim_b a^2,\qquad
 \frac{\|\Delta F_t(\tau/\lambda)\|_{H^{b-1}}}
      {\|D^+-D^-\|_{\mathcal H^b}}
      \gtrsim_b \epsilon\lambda^{-b-\sigma}.
$$
This proves the lower restriction in (2). Both tests
concern uniform Lipschitz bounds on smooth data.

## 6. Uniform continuity at the regularity of the graph

Keep $p=0$, $s=2+\sigma$ with $1/3\le\sigma\le5/12$.
Let
$$
 \mathcal U_s=\{D\in\mathcal H^s:\|q[D]\|_{H^{4/3}}<c\}
$$
with $c$ as in D18a. Consider the height map
$\Phi(D)=F(1/2)$ on $\mathcal U_s\cap\bigcap_{m\ge1}\mathcal H^m$.
Here and below these are the smooth data.

**Corollary.** In every nonempty open subset of
$\mathcal U_s$, the restriction of $\Phi$ to smooth
data is not uniformly continuous from $\mathcal H^s$
to $H^s$. For $s-1<b<s$, any uniform Hölder estimate
there from $\mathcal H^s$ to $H^b$ has exponent at
most $s-b$.

Indeed choose compactly supported smooth data in
the open subset, by density. Such approximation follows
by smooth Fourier truncation, then spatial cutoff with
convergence in any prescribed integer Sobolev norm of
the truncated pair. Add the two data of §3 separately,
translated so the added cutoff is disjoint from the
chosen support. Both sums lie in the open subset for
$c_0,\epsilon$ small enough, since the added norms are
$O(c_0+\epsilon+\lambda^{-1})$ at order $s$. By cone
comparison the observation on the translated unit ball
is unchanged. The same test as in §3 gives
$$
 \|D_* \|_{\mathcal H^s}\lesssim\lambda^{-1},\qquad
 \|\Delta F(1/2)\|_{H^b}\gtrsim_{c_0,b}\epsilon\lambda^{b-s}
                 \quad(s-1<b\le s).
$$
Translation preserves all test norms. This proves both
assertions. They hold also for full traces in
$C(I,\mathcal H^b)$ since evaluation of the height
at $1/2$ is bounded there.

The data within each pair approach one another. They
need not converge to a single datum. This distinction
allows continuity of a constructed flow at every datum.

## 7. Differentiability in the top norm

**Corollary.** Any extension of $\Phi$ from the smooth
data in §6 to $\mathcal U_s$ with values in $H^s$ is
nowhere Fréchet differentiable.

Fix $D\in\mathcal U_s$, let $\delta=\lambda^{-1/2}$,
$a=\delta\lambda^{1-s}$, and choose smooth compactly
supported $D^\lambda$ within $\delta^2$ of $D$ in
$\mathcal H^s$. Use the same translation for four
additions to $D^\lambda$, disjoint from its support.
In local coordinates about the translated center set
$$
 D_{ij}=D^\lambda+\chi\left(
     j\frac a\lambda\sin(\lambda x^1),
     i\delta-j a d(i\delta)\cos(\lambda x^1)\right),
                    \qquad i,j\in\{0,1\}.
$$
All four are smooth in $\mathcal U_s$ for large
$\lambda$, within $O(\delta)$ of $D$. Write
$\mathfrak D W=W_{11}-W_{10}-W_{01}+W_{00}$. Then
$$
 \|\mathfrak D D_{ij}\|_{\mathcal H^s}
     \lesssim a\lambda^{s-1}(1-d(\delta))\lesssim\delta^3 .
$$
Only the cosine in the velocity survives. A bounded
Fréchet derivative at $D$ would therefore give
$\|\mathfrak D\Phi(D_{ij})\|_{H^s}=o(\delta)$ by the
four first order expansions there.

On the translated unit ball, however, §3 and cone
comparison give exactly
$$
 \mathfrak D\Phi(D_{ij})=\frac a\lambda
 \left[\sin\big(\lambda(x^1-d(\delta)/2)\big)
                    -\sin\big(\lambda(x^1-1/2)\big)\right].
$$
The phase difference is $\lambda(1-d(\delta))/2\to1/4$.
The translated test of §3 gives an $H^s$ lower bound
of order $a\lambda^{s-1}=\delta$, a contradiction.
This is consistent with D18a (4), whose quadratic
constant uses higher derivatives along each smooth
segment. No construction of a rough solution is used
in either corollary.
