# A13-01 · Exact graph tests for stability and persistence

21 December 2026 · [Comparison](A13-01-balls.md) · [Cones](A13-01-stability.md) · [Moduli](A13-01-moduli.md) · [Result](A13-01.md)

Use the common interval $[-R,R]$ from (C2) on the bounded
family $\|D\|_{\mathcal H^s}\le A$, $Q(q[D])\ge q_*$, with
$A>0$ and $0<q_*\le1$. The following examples have smooth compact
data and use only local comparison (S4) to identify exact parts
of the resulting graphs. Use positive component norms.

## Strong dependence at a fixed nonzero time

Fix real $l\ge s=7/4$ and $0<|t_*|\le R$. For $d>0$, put
$c_d=(1+d^2)^{-1/2}$ and use the exact local graph
$$
 u=x^1-c_dt,\quad \phi=d x^1+F(u),\quad w=d+F'(u),\quad
 q=(-c_d F',w,0,0),\qquad \sqrt Q=c_d(1+dw).
 \tag{T1}
$$
Take $1+dw>0$. Directly from (C5),
$$
 L'=\mathbf g^{-1}du=\frac{c_d^{-1}\partial_t+\partial_1}{1+dw},
 \qquad b=\sqrt{1+w^2},\quad L=bL'=T+N,\qquad
 \Theta=Q^{-1/2}F''(u)\,du\otimes du .
$$
Indeed $du(L')=0$, $n L'^0=1/b$ and $N=bL'-T$ is the
unit section normal on the slice. The exact null gradient is
affine by symmetry of its covariant derivative. Hence
$\operatorname{tr}_{\mathbf g}\Theta=0$, equivalently the
divergence equation since its left side is
$Q^{-1/2}\mathbf g^{\alpha\beta}\partial_{\alpha\beta}\phi$.

Take real smooth cutoffs $\chi,\eta$ between zero and one,
$\chi=1$ near $\overline B_4$, supported in $B_5$, and $\eta=1$
near $\overline B_5$, supported in $B_6$. Use
$$
 \begin{aligned}
 F_\lambda(u)&=\kappa\lambda^{-l-1}\sin(\lambda u),\\
 D_\lambda^d&=(d x^1\eta+\chi F_\lambda(x^1),
                      -c_d\chi F'_\lambda(x^1)),\\
 d_0&=a,\qquad d_1=a+\frac{\pi}{|t_*|\,|c'_a|\lambda}.
 \end{aligned} \tag{T2}
$$
Here $a,\kappa>0$ are fixed sufficiently small, $c'_a=-a c_a^3$,
and $\lambda$ tends to infinity through dyadic values. For any
fixed smooth compact $\zeta$ and real $r$,
$\|\zeta e^{\mathrm i\lambda x^1}\|_{H^r}\le C_{\zeta,r}\lambda^r$.
Shift the Fourier variable and use comparability to $\lambda$
for the Japanese bracket on the part within $\lambda/2$ of the
carrier. On the complement rapid decay pays any fixed polynomial.
Thus the two $\mathcal H^l$ norms are bounded by $C_l(a+\kappa)$
for all sufficiently large $\lambda$, and
$$
 \|D_\lambda^{d_1}-D_\lambda^{d_0}\|_{\mathcal H^l}
          \le C_{l,a,\kappa,t_*}\lambda^{-1}.
$$
On the velocity support the spatial gradient has size at least
$a/2$ and the velocity tends uniformly to zero. Elsewhere the
velocity vanishes. Hence $Q\ge1$ initially even through both
cutoffs. These data fit arbitrarily small positive $A$.

By (S4) the exact graphs (T1) describe the solutions on
$B_{4-|t|}$. At $t_*$ the two phases differ by
$-\lambda t_*(c_{d_1}-c_{d_0})\to\operatorname{sgn}(t_*)\pi$.
With $\Delta$ denoting the second solution minus the first,
$$
 \liminf_{\lambda\to\infty}
 \min\big\{\|\Delta q(t_*)\|_{H^l},
      \|\Delta\partial q(t_*)\|_{H^{l-1}},
      \|\Delta\Theta(t_*)\|_{H^{l-1}}\big\}>0 . \tag{T3}
$$
To see this, fix a nonnegative nonzero $\zeta\in C_c^\infty(B_2)$
and write $\omega=\lambda(x^1-c_a t_*)$. Pair the spatial slope
difference in slot 1 with $\zeta\cos\omega$, and both differentiated
differences in slot 11 with $\zeta\sin\omega$. After multiplication
by $\lambda^l,\lambda^{l-1},\lambda^{l-1}$ respectively, the pairings
converge to
$$
 -\kappa\int\zeta,\qquad \kappa\int\zeta,\qquad
             c_a\kappa\int\zeta .
$$
The constant tilt difference pairs to rapid decay, the squared
trigonometric means tend to $1/2$, and both $Q^{-1/2}$ factors
tend uniformly to $c_a$. Apply the negative-order test bounds
above. This proves (T3) and rules out uniform continuity on
these balls at the asserted top orders, including in the
corresponding $X$ norms. It is compatible with continuity at
every fixed datum in (E3)–(E6).

A single graph with $d=a$ gives half the absolute leading
pairings at time zero with $\omega=\lambda x^1$. Testing now at
order $l-1+\varepsilon$ gives a lower bound
$c\kappa\lambda^\varepsilon$ for each differentiated field
$\partial q,\Theta$ in that stronger Sobolev norm, for every
$\varepsilon>0$. Thus (E3) cannot gain a positive order uniformly.
For $l=s$, comparing the wave instead with the same cutoff tilt
and zero oscillation gives $B$ comparable to a positive constant
and $z\asymp\lambda^{-s}$ at zero in (M5), by the cosine test and
the direct $L^2$ bound. The output there costs at least
$c\lambda^{r-s}$ in $H^r$. This forces the power $1-r/s$ in
(M5) for control by the single-time $L^2$ slope distance.

For the other exponent of (M5) compare zero with
$D_\lambda=(\epsilon\lambda^{-5/4}\chi(\lambda x),0)$.
These data have $Q\ge1$ and fit the family at fixed small
$\epsilon>0$. At time zero $B\asymp\epsilon$ by dilation of the
homogeneous slope norm and $z\asymp\lambda^{-7/4}$. The
$C^{1/8}$ slope seminorm is a fixed positive constant times
$\epsilon\lambda^{-1/8}$ by rescaling two spatial points.
Thus the power $1/14$ is also sharp.

## Cone width and the domain of comparison

No universal speed $0\le c<1$ suffices in (S1) or (S4).
Fix $0<t\le R$ and $\rho>t$. Take $F$ smooth supported in
$(-\rho-(1-c)t,-\rho)$, with $F'$ nonzero somewhere. Use
the exact wave $F(x^1-t)$ from (T1) at $d=0$.
Cut its initial height and velocity off by compact smooth
$\eta$ and $\chi$ respectively, both one near
$\overline B_{\rho+2R}$, with $0\le\chi\le1$ and $\eta=1$
near $\operatorname{supp}\chi$. Again $Q\ge1$ initially.
A sufficiently small positive amplitude fits the common family.
It agrees with zero on $B_\rho$ at zero. At time $t$ the wave
has nonzero slope at points on the first axis inside
$B_{\rho-ct}$, where (S4) still identifies the exact wave from
its larger base. Time reversal gives the opposite direction.

Even smooth local uniqueness from the entire slice at zero
can fail on open domains with incoming boundary. For $0<a<R$
take the union of $(-R,a)\times\mathbb R^3$ with
$(-R,R)\times\{x^1>0,\ |x|<1\}$. Use zero on the first part
and $F(t-a-x^1)$ on the second, with nonzero smooth $F$
compactly supported in $(0,(R-a)/2)$. The two expressions agree
on their overlap, $Q=1$ and the solution is nonzero later.
The required backward balls are missing.

## Pitfalls in the chart comparison

For planes $(v,\pm W)$ with $v=|W|>1$ the endpoints have $Q=1$
and their midpoint has $Q=1-v^2<0$. Interpolation of arbitrary
full slopes would leave the timelike region. Also, for two
parallel planes with a nonzero height offset $H$ the right side
of (B3) is zero. Cutting off the height difference directly
produces $H\partial_z\eta$ on any ball containing the cutoff
transition. The mean subtraction in (B4) removes exactly this
error. Neither example needs an assumption about focusing.
