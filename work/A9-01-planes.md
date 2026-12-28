# A9-01 · Comparing different planes in a single positive norm

21 December 2026 · [Path](A9-01-path.md) · [Local energy](A9-01-local.md) · [Result](A9-01.md)

Write $\phi^a=p^a\cdot(t,x)+f^a$, $a=0,1$, as in (D1),
$e_a=\|r[D^a]\|_{H^{7/4}}$, $r^a=df^a$, and put
$$
 e=\max(e_0,e_1),\quad P=\max(|p^0|,|p^1|),\quad
 h=p^1-p^0,\quad \delta=|h|,\qquad \eta_{\rm err}=(P+e)e .
$$
For either reference $p_*=p^0$ or $p^1$, use the **same** matrix
$M_*=M_{p_*}=C_{p_*}^{-1}C_{p_*}^{-T}$ at both times. We prove
$$
 \boxed{\displaystyle
 \|d(\phi^1-\phi^0)(t)\|_{p_*,B_{R-|t|}}
 \le (1+C\eta_{\rm err})\,
      \|d(\phi^1-\phi^0)(0)\|_{p_*,B_R},
 \qquad |t|\le1,\quad |t|<R .} \tag{P1}
$$
Here $d$ on a function denotes the full differential. We also give
a global estimate on the perturbations in (P7). All constants use
only $A_1,q_1$ and profiles.

## Uniform choices

Use the family with $Q_p\ge q_1/2$, $|p|\le A_1$.
Let $K\ge1$ bound the $L^\infty_{t,x}$ slope of each perturbation
divided by its initial $H^{7/4}$ slope norm via A7 and Sobolev.
Let $K_C\ge1$ bound $C_p,C_p^{-1}$ in operator norm and $d_*$
be the coefficient radius of A6 on this family. Fix $\kappa>0$
and an upper threshold for $e$ so that
$$
 \kappa\le\sqrt{2q_1},\qquad K_C\kappa\le d_*/4,\qquad
 4K e\le\kappa,\qquad K_C K e\le d_*/4 . \tag{P2}
$$
Also impose the thresholds of (B1) and (L1), including the
enlarged family for all path solutions. These choices precede
all higher norm, time, center and radius choices.

Put $U=B_{R-|t|}$ and $U_0=B_R$. For $\delta\ge\kappa$ write
$D(t,x)=d(\phi^1-\phi^0)(t,x)=h+r^1(t,x)-r^0(t,x)$.
Then $|D(0,x)|\ge \delta/2$ and $|D(t,x)-D(0,x)|\le4Ke$.
Pointwise comparison in $M_*$ gives a factor $1+C e/\delta$,
which is bounded by $1+C_\kappa P e$ since $P\ge \delta/2$.
Inclusion of balls proves (P1) without interpolating the planes.

Suppose $\delta<\kappa$. By [the segment identity (B2)](A9-01-balls.md),
$Q(p^\theta)\ge q_1/2$. By (P2), the entire path satisfies the
fixed-chart hypothesis of [D1](A9-01-path.md) at $p_*$.
In particular parameter derivatives below are taken in the original
coordinates after (D5). Put
$$
 V_\theta=d(\partial_\theta\phi^\theta)=h+\partial_\theta r^\theta,
 \quad D(t)=\int_0^1 V_\theta(t)\,d\theta,\qquad
 V_\theta(0)=D(0).
$$
All fields are smooth on the compact cones and continuous in the
parameter there. For each $\theta$ apply [the local estimate
(L1)](A9-01-local.md) to (D6) on the graph $\phi^\theta$,
using its own normalized chart **only to measure the energy**.
Since $|p^\theta|\le P$ and the initial perturbation size is at
most $e$, for $M_\theta=M_{p^\theta}$ one has
$$
 \int_U V_\theta(t)^T M_\theta V_\theta(t)\,dx
   \le(1+C\eta_{\rm err})
                   \int_{U_0} D(0)^T M_\theta D(0)\,dx . \tag{P3}
$$
Here and below squaring a factor $1+C\eta_{\rm err}$ changes
the constant only. On this segment
$$
 \|M_\theta-M_*\|+\|\partial_\theta M_\theta\|\lesssim P\delta .
$$
Indeed $D_p=I+p_{\rm sp}p_{\rm sp}^T/(1+\sqrt{1+|p_{\rm sp}|^2})$,
$n_p^2=1-p_0^2/(1+|p_{\rm sp}|^2)$ and
$\beta_p=p_0p_{\rm sp}/(1+|p_{\rm sp}|^2)$ give $O(P\delta)$ derivatives
of $C_{p^\theta}$ along the segment. Use bounded inverses.

If $\delta\le4K e$, direct comparison of $M_\theta$ to $M_*$ loses
at most a factor $1+C P e$ in each direction by uniform positivity.
Integrate (P3) and use Jensen in $M_*$ to prove (P1). This includes
$\delta=0$. For $4K e<\delta<\kappa$ such a comparison alone would cost
$O(P\delta)$, which can exceed the desired error.

## Removing the metric error on the constant slope

For this remaining range normalize each positive matrix by a
constant scalar depending on the parameter,
$$
 A_\theta=\frac{h^T M_* h}{h^T M_\theta h}M_\theta,\qquad
 F_\theta=A_\theta-M_*,\qquad \overline F=\int_0^1F_\theta\,d\theta .
$$
The denominator is comparable to $\delta^2$. The quotient rule gives
$$
 h^T F_\theta h=0,\qquad
 \|F_\theta\|+\|\partial_\theta F_\theta\|\lesssim P\delta . \tag{P4}
$$
Equation (P3) remains true with $A_\theta$ since the scaling is
identical on both faces. At each point, $D=h+w$ with
$w=r^1-r^0$, $|w|\le2Ke$, so $|D|\ge \delta/2$.
By expansion,
$$
 |D^T\overline F D|\lesssim P\delta(\delta e+e^2)
             \lesssim P e\,D^T M_* D .
$$
For the evolved derivatives a further term must be controlled.
Even if $\partial_\theta r^\theta$ is large pointwise,
integration by parts in $\theta$ at fixed $(t,x)$ gives
$$
 \left|\int_0^1F_\theta\partial_\theta r^\theta\,d\theta\right|
  =\left|F_1 r^1-F_0 r^0-\int_0^1
                    (\partial_\theta F_\theta) r^\theta\,d\theta\right|
  \lesssim P\delta e . \tag{P5}
$$
This uses only $\sup_\theta\|r^\theta\|_\infty\le K e$.
Expand the nonnegative square with $V_\theta-D$ in $A_\theta$.
Pointwise at time $t$,
$$
 \begin{aligned}
 \int_0^1 V_\theta^TA_\theta V_\theta\,d\theta
 &\ge 2D^T\int_0^1 A_\theta V_\theta\,d\theta
                  -D^T(M_*+\overline F)D\\
 &=D^T M_*D-w^T\overline F w+
               2D^T\int_0^1 F_\theta\partial_\theta r^\theta\,d\theta\\
 &\ge (1-C P e)D^T M_*D .
 \end{aligned} \tag{P6}
$$
The middle line uses $h^T\overline F h=0$. In the last line
use (P4)–(P5), $e\lesssim\delta$ and $|D|\ge \delta/2$.
At initial time the parameter integral on the right of (P3)
uses $D(0)^T(M_*+\overline F)D(0)$ and so is at most
$(1+C P e)D(0)^T M_*D(0)$. Integrate in space on the respective
balls. Decrease the common threshold once to make the error
coefficient $C P e\le1/2$. Division and a square root now prove
(P1). This argument does not compare changing ellipsoids in $z$.
All parameter integrations are on fixed sets in $x$.

## Global variation of the perturbation with the plane

Write $e_-=\min(e_0,e_1)$. On the entire space one also has
$$
 \boxed{\displaystyle
 \|r^1(t)-r^0(t)\|_2\lesssim\|r[\Delta D]\|_2+
             |t|\,\delta\,(P+e_-)e_-,\qquad |t|\le1 .} \tag{P7}
$$
Exchange labels if necessary so $e_0\ge e_1$. Apply (D7) from
$(p^0,D^0)$ to $(p^0,D^1)$. The remaining plane change has the
same data $D^1$ of size $e_-$ at both ends.
For $\delta<\kappa$ use that data all along
the admissible segment. With $\dot f^\theta=\partial_\theta f^\theta$
as in (D5), the full variation is $h\cdot(t,x)+\dot f^\theta$.
Thus by (D6),
$$
 \mathcal L_x^{\phi^\theta}\dot f^\theta
   =-h_\beta\partial_\alpha(Q^{-1/2}\mathbf g_x^{\alpha\beta})
   =-2h_\beta\mathbf g_x^{\alpha\beta}\partial_\alpha(Q^{-1/2}),
   \qquad (\dot f^\theta,\partial_t\dot f^\theta)(0)=0 .
$$
The last identity for the source uses graph harmonicity
$\partial_\alpha(\sqrt Q\,\mathbf g_x^{\alpha\beta})=0$.
The $L^2$ norm of this source is at most
$C \delta(P+e_-)\|\partial_{t,x}r^\theta\|_2\lesssim \delta(P+e_-)e_-$.
Indeed A7 gives all spatial first derivatives at that cost and
the time row follows by [A6 (E1)](A6-01-energy.md) in the chart
of that plane and the bounded affine return. Apply [A8 (1)](A8-01.md)
to $\dot f^\theta$, now a global finite-energy variation, and
integrate in $\theta$. For $\delta\ge\kappa$ at common data use instead
$\|\partial_t r^a\|_2\lesssim e_-$ on the two actual solutions.
Their initial perturbation slopes coincide and $\delta P\ge\kappa^2/2$.
This proves (P7) in both ranges. Integration at fixed $x$ gives
$$
 \|(f^1-f^0)(t)-\Delta f_0\|_2\lesssim |t|\|r[\Delta D]\|_2+
                      |t|^2 \delta(P+e_-)e_- .
$$
These estimates concern global perturbations only. The full
slopes can differ by a nonzero constant at infinity.
