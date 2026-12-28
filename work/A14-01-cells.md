# A14-01 · The same increment in the unit charts

21 December 2026 · [Admissibility](A14-01-data.md) · [Variation](A14-01-variation.md) · [Tests](A14-01-tests.md) · [Result](A14-01.md)

We give a second proof of (D2) from the A10 chart estimates,
the A12 localization bounds and the chart identification in A13.
Only (D1) and the choices preceding (D2) enter from the physical
calculation. This proof also explains how to handle the loss of
Fourier support in the question.

## Common plane and admissible segment

For $i>J_0$ write $D^-=S_{i-1}D$, $D^+=S_iD$,
$G_i=P_i q[D]$, $h_i=\|G_i\|_2$,
$\Lambda=R2^i\ge1$. Use $\tau=t/R$, $z=x/R-a$, $x_a=Ra$,
$a\in\mathbb Z^3$. Denote by $p_a^\pm,h_a^\pm,F_a^\pm$ the
plane slopes, center heights and Taylor perturbation data of
[A13 (C3)](A13-01-charts.md) at $D^\pm$. Thus on $B_4$ the
normalized full heights at zero are the original heights divided
by $R$ and the velocities are unchanged. In particular
$\|F_a^\pm\|_{\mathcal H^s_z}\le\epsilon$ and
$|p_a^+-p_a^-|=|G_i(x_a)|<d_0$ by (D1). The point sample here
decides admissibility only.

Let $\eta$ be the cutoff of [A13 (B4)](A13-01-balls.md),
supported in $B_3$ and equal to one near $\overline B_{5/2}$.
Set
$$
 (H_a,w_a)(z)=(R^{-1}P_i\phi_0,P_i\phi_1)(x_a+Rz),\quad
 \bar H_a=|B_3|^{-1}\int_{B_3}H_a\,dz,\quad
 E_a=(\eta(H_a-\bar H_a),\eta w_a) .
 \tag{C1}
$$
Use the data $F_a^-+\theta E_a$, $0\le\theta\le1$, on the
**fixed** plane $p_a^-$, with exterior constant $h_a^-/R$.
On $B_3$ one has
$$
 H_a=(h_a^+-h_a^-)/R+(p_a^+-p_a^-)_{\rm sp}\cdot z
            +F_{a,0}^+-F_{a,0}^-,
 \qquad
 w_a=(p_a^+-p_a^-)_{0}+F_{a,1}^+-F_{a,1}^- .
$$
A13 (B1)–(B4) at zero therefore give with their constants
$$
 \|F_a^-+\theta E_a\|_{\mathcal H^s_z}
 \le K_{\rm loc}\epsilon+C_\eta(d_0+2K_{\rm loc}\epsilon)
     <\delta/2 . \tag{C2}
$$
Here $K_{\rm loc}$ is the A13 (B1) state constant. The first
term of $H_a$ cancels in the mean subtraction. This supplies
the A10 smallness for every cell, uniformly in all orders.

## The high background and the small difference

For any integer $H\ge2$,
$$
 \sup_{a,\theta}\|F_a^-+\theta E_a\|_{\mathcal H^H_z}
     \lesssim_H R^{1/4}A\,\Lambda^{H-s}. \tag{C3}
$$
To check this on $F^\pm$, split the rescaled slopes
$G^\pm(y)=q[D^\pm]\big(Ry\big)$ at $|\xi_y|=1$.
For the high part use [A12 (D3)](A12-01-data.md), then
$\operatorname{supp}\widehat G^\pm\subset\{|\xi_y|\le2\Lambda\}$.
The cell square sum costs $C_H\Lambda^{H-s}\|G^\pm\|_{\dot H^s}$
in norm. For the low part use [A12 (D4)–(D5)](A12-01-data.md)
with lattice exponent four and
$\|\partial_y G^\pm_-\|_4\lesssim\|G^\pm\|_{\dot H^s}$
as in A12 (1). Both dominate the supremum and
$\|G^\pm\|_{\dot H^s}\le R^{1/4}A$.
For $E_a$ use the expansion after (C1). The mean of the
perturbation difference is bounded by its $L^2(B_3)$ norm times
a fixed constant. Multiplication by the fixed cutoff is bounded
at these integer orders and (D1) gives
$|p_a^+-p_a^-|\lesssim A2^{-i/4}=A R^{1/4}\Lambda^{-1/4}$.
This proves (C3) without any support claim on the localized
perturbations. In particular a large value of the high constant
does not require a change in (C2).

For the small difference we need the sharper estimate
$$
 \boxed{\displaystyle
 \left\|\big(J_m(r[E_a])\big)_a\right\|_{\ell^2}
       \simeq_m R^{-3/2} h_i ,\qquad
 J_m(r[E_a])=\sum_{b=0}^m\Lambda^{-b}
                 \|\partial_z^b r[E_a]\|_{L^2_z}.} \tag{C4}
$$
In fact
$$
 r[E_a]=\eta G_i(x_a+Rz)+(0,(H_a-\bar H_a)\partial_z\eta).
$$
At every derivative order $b$ the terms with no derivative on
$H_a-\bar H_a$ cost $C_b\|\partial_z H_a\|_{L^2(B_3)}$ by
[A13 (B5)](A13-01-balls.md). Higher derivatives of $H_a$
are spatial derivatives of the spatial rows of the rescaled
$G_i$. Hence
$$
 \|\partial_z^b r[E_a]\|_2\lesssim_b
   \sum_{d=0}^b R^d
       \|(\partial_x^d G_i)(x_a+R\,\cdot)\|_{L^2(B_3)} .
$$
Each term on the right costs at most $C_d R^{-3/2}\Lambda^d h_i$
in $\ell_a^2$ by bounded overlap of $B(x_a,3R)$ and Plancherel.
Multiply by $\Lambda^{-b}$ before adding. For the reverse use
the zeroth term on $B_1$, where $r[E_a]=G_i(x_a+Rz)$,
and the covering by $B(x_a,R)$. This also explains why (C3)
alone cannot measure the increment.

## Evolving and summing

On the normalized segment (C2) gives A10 smooth solutions on
$[-1,1]$, with a uniform timelike margin. For [B2](A14-01-background.md)
use A10 (2) and (C3) at $H=200(m+1)$ for the high estimate,
and [A10 (B1)](A10-01-background.md) for the two low spacetime
sums. Indeed the weights leave
$\sqrt{1+j}\,2^{-(73/116-11/18)j}$ and $2^{-j/696}$ summable.
A10 (3) at the fixed plane is exactly (V4). Thus
[V5](A14-01-variation.md) bounds the scaled mixed slope difference
by $C_m J_m(r[E_a])$ on the entire unit interval. Its parameter
limit is taken in the single chart before summing over $a$.

The lower endpoint solution is the original minus chart.
The upper endpoint has the plus data on $B_{5/2}$ up to the
constant $-\bar H_a$. [A10 (4)](A10-01.md) gives equality of
the full slopes there on $B_{5/2-|\tau|}$ for both time signs,
including when the two planes differ. These balls contain
$B_{3/2}$. The common physical solutions agree with the two
original charts on this region by [A13 (C8)](A13-01-charts.md).
Thus all slope jets agree with the ones used in the calculation
on $B_1$, by smoothness and one-sided continuity at the ends.

Use the disjoint cubes $x_a+R[-1/2,1/2)^3\subset B(x_a,R)$.
There is no differentiated partition. A full slope is unchanged
in components at corresponding points, and each additional
derivative costs $R^{-1}$. For $0\le b\le m$,
$$
 \|\partial_{t,x}^b W_i\|_{C_I L^2_x}
   \lesssim_m R^{3/2-b}\Lambda^b
       \left\|\big(J_m(r[E_a])\big)_a\right\|_{\ell^2}
   \lesssim_m 2^{bi} h_i . \tag{C5}
$$
The supremum of the sum is bounded by the sum of the squared
cell suprema. This recovers (D2) on the original interval
without changing either the radius or the input cutoff.
