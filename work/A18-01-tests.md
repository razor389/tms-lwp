# A18-01 · Sharpness of the second differential and the moduli

22 December 2026 · [Limit](A18-01-limit.md) · [Earlier tilt tests](A17-01-tests.md) · [Flux test](A18-01-packet.md) · [Result](A18-01.md)

Let $A>0$, $0<q_*\le1$, $0<|t_*|\le R$, $s=7/4$, $r=3/4$,
$\alpha=-1/4$. Retain [A17 (Q1)–(Q3)](A17-01-tests.md)
with the same cutoffs and the cone of [A13 (S4)](A13-01-stability.md).
In particular
$$
 D^d(F)=(\eta(d x^1+F(x^1)),-c_d\chi F'(x^1)),\quad
 c_d=(1+d^2)^{-1/2},\quad u_d=x^1-c_d t .
$$
Use $d$ near a fixed small $d_0>0$. On $B_2$ at $t_*$
the spatial slope in slot 1 is $d+F'(u_d)$.
For smooth profiles or the series in A17, put
$V_d=(\eta x^1,-c'_d\chi F')$ and $V'_d=(0,-c''_d\chi F')$.
With $\mathcal T_D=D\Phi(D)$ and $\mathcal Y_D=D^2\Phi(D)$
the chain rule in $X_\alpha$ gives in slot 1 there
$$
 \begin{aligned}
 (\mathcal T_{D^d(F)}V_d)_1
     &=1-t_* c'_d F''(u_d),\\
 (\mathcal Y_{D^d(F)}[V_d,V_d]+\mathcal T_{D^d(F)}V'_d)_1
     &=-t_*c''_d F''(u_d)+t_*^2(c'_d)^2 F'''(u_d).
 \end{aligned} \tag{Q1}
$$
Evaluation into the slice space is bounded by Plancherel.
For the rough series take the scalar derivatives on the
right in distributions. All these data fit the original
family with $\kappa$ small compared with $d_0$ and $A$,
as verified in A17. Both time signs work.

## Smooth bounded data

Take $F=\kappa\lambda^{-s-1}\sin(\lambda u)$, with a real
one-variable argument $u$. For $h=\pi/(|t_*||c'_{d_0}|\lambda)$
compare $D_0=D^{d_0}(F)$ and $D_1=D^{d_0+h}(F)$.
Both $\|D_1-D_0\|_{\mathcal H^s}$ and
$\rho=\|q[D_1]-q[D_0]\|_{H^r}$ are comparable to $h$.
The straight segment stays in $\mathcal U$ by the uniform
original margin for large $\lambda$. The phase difference
in the two trigonometric functions is
$\operatorname{sgn}(t_*)\pi+O(\lambda^{-1})$.

Use the fixed direction $V=(\eta x^1,0)$.
In $\mathcal H^r$ we have
$\|V_d-V\|+\|V'_d\|=O(\kappa/\lambda)$.
Thus (L3) changes the second differential by $O(\lambda^{-1})$
in $X_\alpha$ on replacing both tangents with $V$, and
the term $\mathcal T V'_d$ has that bound even in $X_r$.
Pair the second row in (Q1) with $\zeta\cos(\lambda u_{d_0})$
for fixed nonzero nonnegative $\zeta\in C_c^\infty(B_2)$.
After weighting by $\lambda^\alpha$ the limit at $d_0$
is $-\kappa t_*^2(c'_{d_0})^2\int\zeta/2$, and the other
limit has the opposite sign. This uses
$\|\zeta e^{\mathrm i\lambda x^1}\|_{H^{-a}}\lesssim_a\lambda^{-a}$
from [A13 (T2)](A13-01-tests.md). The $\mathcal T V'_d$
term and the replacements therefore have vanishing weighted
pairings. Consequently the second differential has no
uniform continuity at order $\alpha$ over the bounded family,
even on the fixed pair $V,V$. Removing any fixed lower set
of outputs preserves these pairings by rapid Fourier decay
near the set and (L3). Thus (L2) fails if extended to this full ball.
On a single such background the same test costs
$\gtrsim\lambda^{a-\alpha}$ in $H^a$ for every $a>\alpha$,
excluding a higher uniform smooth estimate.

For $-1/4\le a<3/4$ the first row paired with
$\zeta\sin(\lambda u_{d_0})$ gives
$$
 \begin{aligned}
 \|(\mathcal T_{D_1}-\mathcal T_{D_0})V\|_{X_a}
       &\gtrsim \lambda^{a-r}\simeq\rho^{r-a},\\
 \|\Phi(D_1)-\Phi(D_0)-\mathcal T_{D_0}(D_1-D_0)\|_{X_a}
       &\gtrsim h\lambda^{a-r}\simeq\rho^{1+r-a}.
 \end{aligned} \tag{Q2}
$$
Indeed in the pairing weighted by $\lambda^r$ the derivative
has opposite nonzero limits at the two endpoints. The slope
secant divided by $h$ has zero limit against this sine,
since the oscillatory part is the difference of two cosines
at phase shift tending to a half-period and
$(\lambda h)^{-1}$ is bounded. The data secant differs
from $V_{d_0}$ by $O(h)$ in $\mathcal H^s$. These errors
vanish in the pairing weighted by $\lambda^r$ before using
the $H^{-a}$ cost of the test. This proves sharpness of
(L5)–(L6), including their Lipschitz and quadratic ends.

## At a fixed datum

Use the one rough profile
$F=\kappa\sum_{j\ge1}j^{-2}2^{-(s+1)j}\sin(2^j u)$
of A17 (Q2)–(Q3). At $D^{d_0}(F)$ the second row of (Q1)
fails local $H^a$ for every $a>\alpha$, even after subtracting
$\mathcal T V'_{d_0}$. Indeed the leading cosine pairing
at $\lambda=2^j$ has size comparable to
$j^{-2}\lambda^{-\alpha}$, whereas the subtracted term
costs $O(\lambda^{-r})$. All other carriers have rapid
decay by separation as in A17. This is a failure for
one fixed direction pair.

The same displacement $h$ as above at $\lambda=2^j$ gives
a derivative difference with weighted cosine pairing of
size $\gtrsim j^{-2}$ in the second row. The two propagated
second tangents cost $O(\lambda^{\alpha-r})$ after weighting
and the first tangents differ by $O(h)$ in $\mathcal H^s$.
Thus (L3) allows the common fixed direction $V_{d_0}$ on
both inputs. No positive Hölder exponent at this point
holds for the second differential into $X_\alpha$.

## The extension to weaker directions

One cannot assert continuity everywhere in bilinear operator
norm even if just **one** input order drops to $r$ and the
other stays at $s$. Take the smooth tilt bases $D^d(0)$,
$d=d_0,d_0+h$, now converging to the same datum as
$\lambda\to\infty$. Use the two-parameter family
$D^d(bG_\lambda)$, $G_\lambda(u)=\lambda^{-r-1}\sin(\lambda u)$.
For each fixed $\lambda$, openness allows small $b$.
Its two tangents at $b=0$ are $V$ and
$W_d=(\eta G_\lambda,-c_d\chi G'_\lambda)$.
Differentiate the oscillatory slope first in $b$ and then
in $d$. At $t_*$ on $B_2$,
$$
 \left(\mathcal Y_{D^d(0)}[V,W_d]
      +\mathcal T_{D^d(0)}(0,-c'_d\chi G'_\lambda)\right)_1
     =t_*c'_d\lambda^{1-r}\sin(\lambda u_d). \tag{Q3}
$$
The first-order term is uniformly in $X_r$ by A17 (R1),
so its sine pairing weighted by $\lambda^\alpha$ vanishes
as $\lambda\to\infty$. The $W_d$ are bounded in $\mathcal H^r$
and change by $O(h)$ there, so (L3) allows the common $W_{d_0}$.
The two leading pairings have opposite nonzero limits.
This distinguishes the bounded extension in (L3) from
operator continuity on higher input balls.
