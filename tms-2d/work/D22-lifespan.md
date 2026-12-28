# D22c · Continuation and the power of the lifespan

23 December 2026 · [Construction](D22-assembly.md) · [Physical comparison](D21-flux.md) · [Contact](D21-contact.md)

## 1. The homogeneous timescale

Let $M=\|P\|_{\dot H^{4/3}}$. The argument of D22a–b
gives the alternative choice
$$
          R=c(A,q_*) M^{-3},\qquad M>0 . \tag{1}
$$
Indeed (3) of D22a suffices for any $R>0$, and (6) of
D22b provides room for nearby data at the same scale.
When $M=0$ the $L^2$ slope vanishes, then so does the
$L^2$ height, and the zero solution is global. Below
we show the exponent in (1) is attained for families
of smooth compact data with prescribed fixed bounds.

Consider the maximal open time interval of strict
solutions with continuous global ordinary traces in
$\mathcal H^{7/3}$. It exists by D22b and uniqueness
on overlaps. Each slope tends to zero at spatial infinity
by Sobolev embedding and approximation. On compact
time intervals this decay is uniform by compactness of
the trace range. Thus pointwise strictness gives a
positive uniform margin there. Every order $s\ge7/3$
present in the data persists throughout this interval.
Indeed on a compact segment containing zero the three
bounds of D22a §1 for the lowest solution are uniform.
Restart with its higher order traces as far as constructed,
using one common positive step and uniqueness at $7/3$.
A finite number of steps covers the segment.

The same finite iteration and D22b §4 give existence
on this segment and continuous dependence there for
nearby data in the stated norm. At each successive
start use the open neighborhood at the current limiting
trace, then take its preimage under the preceding
continuous map. This argument applies to both time
orientations.

## 2. A continuation test

Write $V=d\phi=(v,z)$, $B=1+|z|^2$, $Q=B-v^2$.
In physical coordinates the density and flux satisfy
$$
 e=\frac{B}{\sqrt Q}-1
   =\frac{B|z|^2+v^2}{\sqrt Q(B+\sqrt Q)},\qquad
 \partial_t e=\operatorname{div}\frac{vz}{\sqrt Q}. \tag{2}
$$
Use $e=v(v/\sqrt Q)+\sqrt Q-1$, the current equation
and $\partial_t z=\partial_x v$. On compact time
segments the products are justified by D21c and the
strict margin, or by smooth approximation as in §1.
Here $e\simeq |V|^2$ and the flux is $O(|V|^2)$ with
constants depending on the slope and margin. Spatial
exhaustion with a cutoff at radius $L$ costs at most
$C L^{-1}\int\|V(t)\|_2^2\,dt$. Hence
$E=\int e(t,x)\,dx$ is constant. On the original interval
this gives $\sup_{I_R}\|d\phi(t)\|_2\lesssim_{A,q_*}\|P\|_2$.

Regardless of the size of the current margin,
$|V|\le\sqrt2(1+e)$. Average on the unit ball about each
point and use the homogeneous spatial estimate
$$
 [V]_{C^{1/3}}\lesssim\|V\|_{\dot H^{4/3}},\qquad
 \|V\|_\infty\lesssim 1+E+\|V\|_{\dot H^{4/3}} .
$$
For the first bound use Fourier Cauchy–Schwarz on a
difference. The squared kernel integral is
$\int |e^{ih\cdot\xi}-1|^2|\xi|^{-8/3}\,d\xi=C|h|^{2/3}$.
Consequently at any finite endpoint $T$ of the maximal
strict interval,
$$
 \lim_{t\to T}
 \left(\|d\phi(t)\|_{\dot H^{4/3}}+
            \frac1{\inf_x Q(d\phi(t,x))}\right)=\infty . \tag{3}
$$
Otherwise a sequence of slices tending to $T$ would
have uniform values of all three restart bounds and give
an extension across $T$. The statement is conditional
on D22a. The conserved density alone supplies no positive
lower bound for $Q$.

## 3. Concentration if the slope and margin remain controlled

Suppose in addition that $|V|\le A$ and $Q(V)\ge q_*>0$
near a finite endpoint $T$. For each such $t$ let
$r=2|T-t|$. The local version of D22b gives
$$
        \mathcal A_r(V(t))>\epsilon_0(A,q_*) . \tag{4}
$$
Otherwise the same construction from this trace with
radius $r$ would extend the solution past $T$. Thus on
some ball $B=B(x_t,6r)$,
$$
 \|\partial_x V(t)\|_{L^2(B)}^2+
      r^{2/3}[\partial_xV(t)]_{1/3,B}^2>\epsilon_0^2 .
$$
The center may depend on $t$. In particular
$\|V(t)\|_{\dot H^{4/3}}\gtrsim_{A,q_*}|T-t|^{-1/3}$.

One can require a high frequency tail in the last bound.
Let $S_{\le L}$ be a smooth spatial cutoff at $L=\kappa/r$
for $0<\kappa\le1$. The convolution bounds for one
and two derivatives on $V_{\rm lo}=S_{\le L}V(t)$ are
$C A L$ and $C A L^2$ in $L^\infty$. On each rescaled
ball the gradient and Hessian then cost $C A\kappa$
and $C A\kappa^2$. In the local fractional integral
use the Hessian times the displacement for the
gradient difference. This gives
$\mathcal A_r(V_{\rm lo})\lesssim A(\kappa+\kappa^2)$.
Choose $\kappa=\kappa(A,q_*)$ small enough to make it
at most $\epsilon_0/2$. By (4), subadditivity, and
D22a (3) applied to the remainder,
$$
  \left(\int_{|\xi|>\kappa/r}|\xi|^{8/3}
                       |\widehat V(t,\xi)|^2\,d\xi\right)^{1/2}
                \gtrsim_{A,q_*} r^{-1/3} .
$$
The cutoff is one below $L$. These tests leave open
whether such a purely regularity-driven breakdown
actually occurs.

## 4. Smooth pulses with prescribed initial bounds

Fix $0<q_*\le1$ and $A\ge\sqrt{1+q_*}$. Put $b_*=\sqrt{q_*}$,
$\theta_b=2\arctan b_*\le\pi/2$. Choose a smooth even
$\theta$ with $0\le\theta\le\theta_b$, equal to $r^6$
near zero, positive off zero and equal to $\theta_b$
for $|r|\ge1/4$. Use primitives $F'=\sin\theta$,
$G'=\cos\theta$ and the D21f parametrization
$$
\begin{aligned}
 X&=\tfrac12(F(\sigma+t)+F(\sigma-t)),\\
 Z&=\tfrac12(G(\sigma+t)-G(\sigma-t)),\\
 a&=\tfrac12(\theta(\sigma+t)+\theta(\sigma-t)),\\
 d&=\tfrac12(\theta(\sigma+t)-\theta(\sigma-t)).
\end{aligned}
$$
For $-1\le t<0$ we have $X_\sigma=\sin a\cos d>0$,
constant positive for large $|\sigma|$. Thus
$\phi(t,X,x^2)=Z$ is smooth on the whole plane for
these times. D21f (2)–(4) apply directly. In particular
$v=\cos a/\cos d$, $z=(-\tan d,0)$, $\sqrt Q=\sin a/\cos d$
and the tested equation reduces to $Z_{tt}=Z_{\sigma\sigma}$.

At $t=-1$ at least one angle equals $\theta_b$.
Writing $\delta=|d|$ we have $a=\theta_b-\delta$,
$0\le\delta\le\theta_b/2$, so
$$
 |z|\le b_*,\qquad 0\le v\le1,\qquad
 \sqrt Q=\sin\theta_b-\cos\theta_b\tan\delta\ge b_* .
$$
The last equality at the minimum uses
$\sin\theta_b-\cos\theta_b\tan(\theta_b/2)=b_*$.
Thus $|P|\le\sqrt{1+q_*}$. By evenness $X(t,0)=0$
when $F(0)=0$. At that point $Q=\sin^2\theta(t)\to0$
as $t\uparrow0$. The uncut comparison graph is used
only locally.

## 5. Sharpness for a uniform strictly timelike lifespan

Take the data at $t=-1$ from §4 and translate that
slice to initial time zero. Multiply the velocity by
a smooth cutoff in $[0,1]$ equal to one on $B_2$,
supported in $B_3$. This preserves the slope bound
and can only increase $Q$. Cut the height off at a
much larger radius $L$ while keeping it unchanged on
$B_L$. Since $|G'|\le1$, the absolute height at the
initial time is at most one. In the transition region
the velocity is zero and the gradient has magnitude
at most $b_*+C/L\le\sqrt{1+q_*}$ by choice of $L$.
There $Q\ge1$. The resulting datum $D^*$ is smooth
and compactly supported with both required bounds.
Its slope $P^*$ is nonzero and
$M_*=\|P^*\|_{\dot H^{4/3}}>0$.

For any $M>0$ choose $\lambda=(M/M_*)^3$ and set
$$
 D_\lambda(x)=
     (\lambda^{-1}D^*_0(\lambda x),D^*_1(\lambda x)).
$$
Its slope is $P^*(\lambda x)$, with the same range and
homogeneous norm $\lambda^{1/3}M_*=M$. Compare a candidate
solution with $\lambda^{-1}\phi(-1+\lambda t,\lambda x)$
on the cone of initial radius $2/\lambda$. For each
$t<1/\lambda$ the explicit first graph is strict.
D21a (2) gives agreement around zero. In particular
the candidate has $Q(t,0)\to0$ as $t\uparrow1/\lambda$.
Its slopes cannot remain continuous and strictly timelike
through that time. For smooth candidates the smooth part
of D21a suffices.

Together with (1), the infimum of forward maximal strict
lifespans over smooth compact data with the indicated
bounds and homogeneous norm $M$ is therefore between
$$
              c(A,q_*)M^{-3}\quad\text{and}\quad M_*^3 M^{-3}.
 \tag{5}
$$
Time reversal gives the backward statement. Earlier loss
elsewhere for the extension would only strengthen the
upper bound. This proves optimality of the uniform
power in this range of $A,q_*$. We draw no conclusion
for every smaller $A$, for continuation through contact
or for the optimal regularity of the Cauchy problem.
