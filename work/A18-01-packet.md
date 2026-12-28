# A18-01 · A direct flux estimate fails on actual solutions

22 December 2026 · [Wave estimates](A18-01-waves.md) · [Signed identity](A18-01-identity.md) · [Result](A18-01.md)

For any $A>0$, $0<q_*\le1$ take the original data family
and interval of [A17](A17-01.md). We give smooth compact data
$D_\lambda$ and smooth directions $H_\lambda=E_\lambda$
bounded in $\mathcal H^s$, $s=7/4$, such that for the **actual**
vertical wave $z=Z_{D_\lambda}[H_\lambda]$,
$$
 R^a=D_q A^{ab}(q)[dz]\,\partial_b z,\qquad
 \|R^0\|_{L^1_I H^b}\gtrsim_b\lambda^{b-1/2},\qquad b>1/2 .
 \tag{P1}
$$
In particular the route (W4) cannot just use
$R\in L^1 H^{3/4}$ uniformly. We show why the example
retains the cancellation in (I1). All measures are $dt,dx$.

## A packet on a tilted plane

Fix a small tilt $d>0$, allowing variation in a small compact
interval around it. Let $p=d\,dx^1$, $c=c_d=(1+d^2)^{-1/2}$,
$\ell=d_{t,x}(x^1-ct)=(-c,1,0,0)$. The letter $d$ in
$d_{t,x}$ denotes differentiation. Let $\phi_d$ be the
exact solution of data $(d x^1\eta_0,0)$ for a compact smooth
cutoff equal to one near $\overline B_5$. It is $d x^1$
on $B_4$ throughout $I$ by [A13 (S4)](A13-01-stability.md).
Its tilt variation equals $x^1$ there by [A17 (D2)](A17-01-flow.md).
Both waves have bounded high norms on the fixed graph by
A13 (2) and [A15 (L4)](A15-01-linear.md).

For dyadic $\lambda\to\infty$ set
$$
 X=\lambda(x^1-ct),\quad y=\sqrt\lambda\,x^\perp,\quad
 \varepsilon=\lambda^{-1/2},\qquad
 \psi_{d,\lambda}(t,X,y)=\Re\!\int
  e^{\,\mathrm i(\rho X+\xi\cdot y-t\,p_\lambda)}
      a(\rho,\xi)\,d\rho\,d\xi,\qquad
 p_\lambda=\frac{|\xi|^2}
     {\sqrt{c^2\rho^2+\varepsilon^2|\xi|^2}+c\rho}.
$$
Use a fixed smooth nonnegative nonzero amplitude supported
in $1<\rho<2$, $|\xi|<1$ with $\xi\in\mathbb R^2$.
The profile and its fixed derivatives in $d,t$ at fixed
$X,y$ are uniformly Schwartz in $X,y$ by integration by parts.
They converge there uniformly on compact times to their
versions at $\varepsilon=0$. The real part includes both signs.
Since $c\lambda\rho+p_\lambda=
\lambda\sqrt{c^2\rho^2+\varepsilon^2|\xi|^2}$, the packet
before cutoff solves $G(p)^{ab}\partial_{ab}=0$ on the plane.

Add it to the actual compact plane solution,
$$
 \widetilde\phi=\phi_d+\kappa\lambda^{-7/4}
                   \chi(x)\psi_{d,\lambda}(t,X,y),\qquad
 \widetilde q=d_{t,x}\widetilde\phi ,
$$
where $\chi=1$ on $B_{3/2}$ and is supported in $B_2$.
The center stays in $B_1$. On the cutoff transition all
fixed derivatives of the packet are rapidly decreasing
in $\lambda$. The spatial volume element in the rescaled
variables is $\lambda^{-2}\,dX\,dy$. Each ordinary derivative
of the added height costs at most one $\lambda$.
At $t=0$ a tilt derivative costs no additional power,
even on the velocity, since the moving argument has
$\partial_d X=-t\lambda c'_d$.
Thus the data $D_\lambda$ of $\widetilde\phi$ and
their derivative $H_\lambda=\partial_d D_\lambda$
are bounded in $\mathcal H^s$, interpolating integer orders.
Choose $d$ and then $\kappa>0$ small enough to meet the original
bound. On the velocity support the spatial slope dominates
the velocity for large $\lambda$, hence $Q\ge1$ initially.
Denote the exact solution from $D_\lambda$ by $\phi$.
All fixed-time approximate states are uniformly bounded
in $\mathcal H^s$ with uniform margin since the added
gradient costs $O(\lambda^{-3/4})$ in supremum.

## Residual and comparison with the exact solution

Write $a_\lambda=\lambda^{-3/4}$ and
$\Delta G=G(\widetilde q)-G(p)$ on $B_2$.
The gradient increment there is $a_\lambda$ times a bounded
Schwartz combination of $\ell,\varepsilon dx^\perp,
\varepsilon^2dt$. Its Hessian is $\lambda a_\lambda$
times a combination of tensor products of the same list.
These descriptions hold up to rapidly decaying cutoff errors.
We have
$$
 \Delta G(\ell,\ell)=O(a_\lambda\varepsilon^2),\qquad
 \Delta G(\ell,dx^\perp)=O(a_\lambda\varepsilon),\qquad
 |\Delta G|=O(a_\lambda).
$$
Indeed $G(p+v\ell)(\ell,\ell)=0$ for every small $v$
by the graph inverse and $c^2(1+d^2)=1$. The transverse
increment enters that expression quadratically and the
mixed contraction vanishes without it. Taylor expansion
on the compact slope range gives the bounds also with
derivatives in $d$ at fixed profile variables, differentiating
the contractions including $\ell$. Thus the height residual
and its tilt derivative in the original coordinates satisfy
$$
 \begin{aligned}
 \mathcal G&=Q(\widetilde q)^{-1/2}
                    G(\widetilde q)^{ab}\partial_{ab}\widetilde\phi,\\
 \|\mathcal G\|_{C_I L^2}&\lesssim\lambda^{-5/2},\qquad
 \|\partial_d\mathcal G\|_{C_I L^2}\lesssim\lambda^{-3/2}.
 \end{aligned} \tag{P2}
$$
In fact the plane part of the operator kills the uncut packet.
The remaining contraction costs $\lambda a_\lambda^2\varepsilon^2$
pointwise with Schwartz decay, and $\lambda^{-1}$ from volume
in $L^2$. Differentiation of the moving center costs at most
$\lambda$. Outside $B_2$ the residual is identically zero.

Here is a justification of comparison for this approximate
solution using only the exact flow. Restrict to $J=[-T_*,T_*]$
inside $I$, with $T_*>0$ fixed small enough that each
approximate state $\widetilde D(\tau)$ can be restarted
for time $2T_*$ by A13. The resulting exact states have
uniform $\mathcal H^s$ bound and positive margin, so decrease
$T_*$ once to allow the same comparison at intermediate
states. For fixed $t\in J$ put
$W(\tau)=q[\mathcal S_{t-\tau}\widetilde D(\tau)]$ between
zero and $t$, using the state flow of [A13 (F1)](A13-01-flow.md).
At $\tau+h$ compare the data $\widetilde D(\tau+h)$ and
$\mathcal S_h\widetilde D(\tau)$ by [A13 (3)](A13-01.md)
and exhaustion. The slope difference divided by $h$
tends in $L^2$ to the difference of the time derivatives
at $\tau$. Only the acceleration differs, by
$\mathcal G(\tau)/A^{00}(\widetilde q(\tau))$.
Consequently
$$
 \limsup_{h\to0}\frac{\|W(\tau+h)-W(\tau)\|_2}{|h|}
    \lesssim \lambda^{-5/2}.
$$
This also gives continuity. Subtract a slightly larger
linear rate from $\|W(\tau)-W(0)\|_2$ in oriented elapsed
time. Its upper right derivative is negative before the
final endpoint, so its minimum is there. This proves
$\|q-\widetilde q\|_{C_J L^2}\lesssim\lambda^{-5/2}$.
By A13 (2) and the explicit packet both slopes have
$C_J H^4$ cost $O(\lambda^{9/4})$. Interpolation gives
$$
 \|q-\widetilde q\|_{C_J H^1}
     +\|\partial(q-\widetilde q)\|_{C_J L^2}
       \lesssim\lambda^{-21/16},\qquad
 \|q-\widetilde q\|_{C_J L^\infty}=o(1). \tag{P3}
$$
For time derivatives subtract the solved equations including
the residual. The additional cost is bounded by
$C(\|\mathcal G\|_2+\lambda^{1/4}\|q-\widetilde q\|_2)$
since $|\partial\widetilde q|\lesssim\lambda^{1/4}$.
For the supremum interpolate at $8/5>3/2$.

Let $\widetilde z$ be the vertical tilt variation of
$\phi_d$ plus the explicit tilt derivative of the packet.
Then $z-\widetilde z$ has zero data and
$$
 \mathcal L^\phi(z-\widetilde z)
 =-\partial_d\mathcal G+
     \partial_a\big((A(\widetilde q)-A(q))^{ab}
                                      \partial_b\widetilde z\big).
$$
Inside $B_2$ this is direct differentiation, and outside
the tilt wave solves the homogeneous equation of the base.
Use $|d_{t,x}\widetilde z|\lesssim\lambda^{1/4}$ and
$|\partial^2\widetilde z|\lesssim\lambda^{5/4}$.
The coefficient derivative difference costs at most
$C(|\partial(q-\widetilde q)|+
\lambda^{1/4}|q-\widetilde q|)$ by smooth extension.
By (P2)–(P3) the source in $C_J L^2$ costs
$C(\lambda^{-3/2}+\lambda^{1/4-21/16}+\lambda^{5/4-5/2})$.
[A15 (L5)](A15-01-linear.md) gives
$$
 \|d_{t,x}(z-\widetilde z)\|_{C_J L^2}
       \lesssim\lambda^{-17/16}. \tag{P4}
$$

## Test of the time component

In profile variables $\lambda^{-1/4}d_{t,x}z$ converges
in $L^2$ with any fixed rapidly decreasing positive weight to
$-\kappa t c'_d\,\ell\,\partial_X^2\psi_{d,\infty}$,
uniformly on $J$. Indeed the error in (P4) costs at most
$C\lambda^{3/4-17/16}$ even without a weight, the base
variation is bounded, and the claim for the packet follows
by direct differentiation. On compact profile sets
$q\to p$ by (P3). From (I1) or the graph inverse,
$$
 D_q A(p)[\ell]\,\ell=-2c\,\ell(U(p))\,G(p)\ell,\qquad
 (D_q A(p)[\ell]\,\ell)^0=-2dc^4 .
$$
Therefore $\lambda^{-1/2}R^0$ tends against Schwartz tests to
$-2dc^4\kappa^2t^2(c'_d)^2(\partial_X^2\psi_{d,\infty})^2$.
Uniformly bounded coefficients and the weighted convergence
justify the product and the tails of the tests.

At a sufficiently small fixed nonzero time this square is
nonzero and integrable in the profile variables. Choose a real
Schwartz test with Fourier support in a compact set bounded
away from longitudinal frequency zero and nonzero pairing.
Such tests exist by continuity of the transform near zero,
using both signs. The pairing stays bounded away from zero
on a fixed subinterval by continuity. In physical coordinates
the test has $H^{-b}$ norm at most $C_b\lambda^{-1-b}$
by Fourier scaling, and the pairing is at least
$c_0\lambda^{-3/2}$ in absolute value. This proves (P1),
on either time side. The leading vector flux is parallel
to $G(p)\ell$, annihilated by $\ell$. Taking a divergence
therefore cancels its leading longitudinal derivative.
The test gives no lower bound on $dY$ by that term.

More precisely let $\overline R$ denote $\lambda^{-1/2}R$
in the profile variables. Under the same substitution,
$$
 \lambda^{-3/2}\partial_aR^a
   =\lambda^{-1}\partial_t\overline R^0+
       \partial_X(\ell_a\overline R^a)+
       \lambda^{-1/2}\operatorname{div}_y\overline R^\perp
       \longrightarrow0
$$
in distributions there by the vector limit above.

The example even permits the fixed direction $(x^1\eta_0,0)$.
The change at time zero has zero height, since the profile
at time zero is independent of $d$. The velocity change
costs $O(\kappa\lambda^{-7/4})$ in $L^2$ by scaling, hence
the same in gradient energy by A15 (L5). It is negligible
in (P4). Furthermore taking $\kappa_\lambda=\kappa/\log(2+\lambda)$
gives backgrounds converging in $\mathcal H^s$ to the smooth
tilt datum. All upper bounds above hold uniformly as
$\kappa$ decreases. Divide the scaled gradient by
$\kappa_\lambda$ in the limit argument. Both
$\lambda^{-5/16}/\kappa_\lambda$ and
$\lambda^{-1/4}/\kappa_\lambda$ vanish. Thus the lower bound
becomes $c_b\lambda^{b-1/2}/\log^2(2+\lambda)$, still
divergent for every $b>1/2$.
