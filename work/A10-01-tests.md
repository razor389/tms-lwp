# A10-01 · Sharpness and limitations of the limit argument

21 December 2026 · [Tail](A10-01-tail.md) · [Spacetime](A10-01-spacetime.md) · [Result](A10-01.md)

Use $s=7/4$, $l\ge s$, $I=[-1,1]$ and the cutoffs of (T1).

## The two scalar bounds alone

We test the implication from (T2) to (T5). For a large integer
$i$ let $b_0,b_i,b_{2i}$ be real Schwartz functions of unit
spatial $L^2$ norm. Use disjoint Fourier supports near radii
$1/4,2^i,2^{2i}$ respectively. At the two high radii choose thin
annuli just inside the indicated sphere where $S_j$ is one and
$|S_{j-1}|\le1/4$ in multiplier value, $j=i,2i$. Such annuli
exist by continuity at radius two. With $\kappa=2^{-i^2}$,
$\lambda=2^{2i}$ and small fixed $\varepsilon>0$, put
$$
 b=\varepsilon(b_0+\kappa b_i),\qquad
 f^{(j)}=\frac{\sin(t|D_x|)}{|D_x|}S_j b+
 \mathbf1_{j\ge i}\varepsilon^2\kappa
       \lambda^{-1}(1-\cos(\lambda t)) b_{2i}. \tag{E1}
$$
These are smooth gradient paths with the correct truncated data
$(0,S_j b)$, including zero at $j=-1$. For the first term the
positive slope $L^2$ norm is exactly $\|S_j b\|_2$ by Plancherel,
also for differences. The extra slope at $j=i$ costs at most
$C\varepsilon^2\kappa$ versus
$\|P_i b\|_2\ge 3\varepsilon\kappa/4$. For $j>i$ it cancels
in consecutive differences. At each fixed integer order $M$ its
cost is at most $C_M\varepsilon^2 2^{2Mi-i^2}$, uniformly
$O_M(\varepsilon^2)$, and each nonzero input contains the low
block of size $\varepsilon$. Thus (T2) holds for all increments
at all such orders, as do separate integer bounds. Smallness in
$H^s$ gives timelikeness at the zero plane.

At $J=i-1,n=i$ and $t=\pi/(2\lambda)$ the additional velocity is
$\varepsilon^2\kappa b_{2i}$. Hence the ratio of the output $X_l$
difference to $c_i$ is at least $c_l\varepsilon 2^{li}$. This
disproves the stronger bound from (T2) alone. The paths fail
(G2) already at zero, where zero initial height requires
$\partial_t^2 f=0$ but the addition gives
$\varepsilon^2\kappa\lambda b_{2i}$. This is exactly the distinction
between the sequence estimate and [the exact comparison](A10-01-path.md).

## Norm order and low frequencies

* Take $d$ well separated large integers $j$, disjoint smooth
  time bumps $g_j$ of height one and a nonzero annular Schwartz
  function $\psi$. The sum of $g_j(t)2^{(3/2-s)j}\psi(2^jx)$
  has $C_I H^s$ norm comparable to one and $X_s$ norm comparable
  to $\sqrt d$ by finite overlap and evaluation at each peak.
  One cannot exchange the square sum and supremum for general
  paths.
* With $f_1=0$, $f_0=\varepsilon R^{-1/2}\chi(x/R)$, $R\ge1$,
  $\chi$ smooth compact and nonzero, the $H^s$ slope norm is
  comparable to $\varepsilon$ while $\|f_0\|_2$ is
  $\varepsilon R\|\chi\|_2$. This requires the free height term
  in [G5](A10-01-graph.md).
* A smooth velocity of $L^2$ size $\varepsilon 2^{-li}$ supported
  at frequency $2^i$, with zero height, gives actual small data
  with $\mathcal H^l$ norm comparable to $\varepsilon$. Any
  cutoff below its support misses this size in $X_l$ already
  at time zero. Strongly convergent sequences have uniformly
  vanishing tails by (T7). Bounded sets need not have this property.

## Local signs in the higher difference proof

For a bounded smooth wave $\phi=P u+h(u)$, $u=x^1-t$, one has
$Q=1$, $\Theta=h''du^{\otimes2}$ and
$R=(m^{-1}du)\otimes du$ satisfies $R^2=0$.
Write $a_j=S_j h'$ and $d_j=P_jh'$. In [B6](A10-01-background.md)
the frame is $(I_4-\sum_{k=0}^j(P+a_k)d_k R)Y_{-1}$.
Using $2a_k d_k=a_k^2-a_{k-1}^2+d_k^2$ gives
$$
 D_{\alpha,j}=-\tfrac12\partial_\alpha\!\left(
                      \sum_{k=0}^j d_k^2\right)R Y_{-1}.
$$
The linear tilt cancels even for $\alpha=0$. This is a test of
the identity only, since the wave lacks transverse decay.

On the zero plane use data $f_0=0$, $f_1=\varepsilon\psi$ with
real odd Schwartz $\psi$ supported in Fourier space in the unit
ball and $\partial_x\psi(0)\ne0$. By (G2) the Hessian at the
origin has only mixed entries $\varepsilon\partial_i\psi(0)$.
Consequently $\mathcal V=-2\varepsilon^2|\partial_x\psi(0)|^2$
and $\mathbf{Ric}^0{}_0=-\mathcal V/2$. This checks the signs
in [V2–V3](A10-01-variation.md).

## Failure of uniform continuity at the top order

Here the examples are actual solutions. For a local plane $p'$
let $\xi$ satisfy $\mathbf g_{p'}^{-1}(\xi,\xi)=0$,
$\mathbf g_{p'}=m+p'\otimes p'$. For $d=m^{-1}(p',\xi)$,
$m^{-1}(\xi,\xi)=d^2/Q_{p'}$. Thus
$$
 Q(p'+a\xi)=Q_{p'}(1+ad/Q_{p'})^2,\qquad
 \mathbf g_{p'+a\xi}^{-1}(\xi,\xi)=0 \tag{E2}
$$
as long as the bracket is nonzero, by the rank-one inverse.
Consequently $p'\cdot(t,x)+F_\lambda(\xi\cdot(t,x))$,
$F_\lambda(y)=\varepsilon\lambda^{-l-1}\sin(\lambda y)$,
is exact by its rank-one Hessian. Use large dyadic $\lambda$
and unit spatial direction $\omega$, $\xi=(-c,\omega)$.
Take a smooth compact $\chi=1$ near $\overline B_4$ at zero.
Cut off the perturbation data relative to the prescribed plane
by $\chi$. By [A9 compact-cone agreement](A9-01-cones.md)
the exact smooth solutions agree with the models on $B_3$ at
time one. All local slopes used below remain in a compact
timelike set.

At **any fixed admissible plane** $p=(p_0,w)$ choose
$\omega\perp w$. Use $p'=(a,w)$ with nonzero $a$ arbitrarily
close to $p_0$ and $c(a)=\sqrt{1-a^2/(1+|w|^2)}$, so (E2)
applies and $c'(a)\ne0$. Compare this choice to
$a_\lambda=a+\pi/(\lambda|c'(a)|)$, with its own speed.
At parameter $b=a,a_\lambda$ the perturbation data are
$$
 \left(\chi F_\lambda(\omega\cdot x),\
       \chi(b-p_0-c(b)F_\lambda'(\omega\cdot x))\right).
$$
The $\mathcal H^l$ size is at most $C_l(|b-p_0|+\varepsilon)$
by Fourier translation and the input distance is $O_{l,a,p}(\lambda^{-1})$.
Take first $a$ and $\varepsilon$ to fit any positive data ball
about zero, then $\lambda$ large. The phase difference at time
one tends to $\pm\pi$.

Even when the perturbation inputs are **identical**, a change
of plane suffices for any nonempty family with $A_1>0$.
Take $p(\theta)=(0,w(\theta))$,
$w(\theta)=A_1(\cos\theta,\sin\theta,0)$,
$\omega=(1,1,0)/\sqrt2$. All these planes have
$Q_p=1+A_1^2\ge q_1$. Now
$$
 c(\theta)=\sqrt{1-(w(\theta)\cdot\omega)^2/(1+A_1^2)},\qquad
 c'(0)=-A_1^2/(2(1+A_1^2)c(0)) .
$$
Compare $\theta=0,\pi/(\lambda|c'(0)|)$. Use the same cutoff
height as above and velocity $-\chi c(0) F_\lambda'(\omega\cdot x)$
at both planes. To reach the exact model for the second, change
$c(0)$ to $c(\theta)$ in this velocity. The evolved $L^2$
slope cost at fixed plane is $O(\varepsilon\lambda^{-l-1})$
by [A9 (2)](A9-01.md). Again the phase difference tends to
a half period. This includes the limiting family $q_1=1+A_1^2$.

In either construction, pair $\omega\cdot\partial_x\Delta f(1)$
against $\zeta(x)\cos(\lambda(\omega\cdot x-c_{\rm first}))$
for nonzero $\zeta\ge0$ smooth compact in $B_3$.
The absolute pairing divided by $\varepsilon\lambda^{-l}$
tends to $\int\zeta\,dx$ by the cosine product formula and
integration by parts. The velocity correction is negligible.
The test has $H^{-l}$ norm $O_l(\lambda^{-l})$ by the translated
Schwartz tails below $|\xi|=\lambda/2$ and the weight above.
Thus $\|\Delta r(1)\|_{H^l}\gtrsim_l\varepsilon$ in both cases.
These bounded inputs do not converge strongly to a common limit.
This tests the uniformity of (T7), without challenging continuity.

## A concentration test for the spacetime powers

For fixed admissible $p$, $\lambda=2^j$ take
$f_0=0$, $f_1=\varepsilon\lambda^{-1/4}\psi(\lambda x)$ with
real annular Schwartz $\psi$ chosen so the scaled $P_j$ profile
acts nontrivially on $\partial_1\psi$. Compare to the plane.
Then $E\asymp\varepsilon$, $h_0/E\asymp\lambda^{-s}$ in
[the spacetime estimate (S2)](A10-01-spacetime.md).
By (G2) and A7 at order one,
$\sup_I\|\partial_{t,x}r\|_2\lesssim\varepsilon\lambda^{-3/4}$.
For $0\le t\le c/\lambda$ with $c>0$ small, Bernstein gives
$$
 \begin{aligned}
 \|P_j(r(t)-r(0))\|_\infty
      &\lesssim c\varepsilon\lambda^{-1/4},\\
 \|P_j\Theta_{10}(t)-Q_p^{-1/2}P_j\partial_1 f_1\|_6
      &\lesssim (c+\varepsilon)\varepsilon\lambda^{1/4}.
 \end{aligned}
$$
For the second line use $\Theta_{10}=Q^{-1/2}\partial_1 r_0$,
$\|Q^{-1/2}-Q_p^{-1/2}\|_\infty\lesssim\varepsilon$ and the
order-one estimate before the outer projection. The constant
coefficient difference costs $\lambda^2\|r(t)-r(0)\|_2$.
The two initial leading terms have sizes comparable to
$\varepsilon\lambda^{-1/4}$ and $\varepsilon\lambda^{1/4}$
respectively. Thus for sufficiently small fixed $c,\varepsilon$,
$$
 \|r\|_{\mathcal Z}\gtrsim\varepsilon\lambda^{-5/36},
 \qquad \|\Theta\|_{\mathcal Y}\gtrsim\varepsilon\lambda^{-1/12}.
 \tag{E3}
$$
Consequently any uniform powers on $h_0/E$ with prefactor $E$
in (S2) must be at most $5/63$ and $1/21$ respectively.
These upper limits leave a gap to the sufficient exponents.
