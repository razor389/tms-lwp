# L18-04 · Projected chords and the averaged current

25 December 2026 · [Card](L18.md) · [TeX](../tex/chords.tex)
· [Offline copy](../review/2026-12-25-chords.html)
· [Geometry](L18-01-geometry.md) · [Energy](L18-02-energy.md)
· [Fresh review](L18-03-audit.md)

## Verdict

**(L18.1) and (L18.2) hold.** The derivative bound also
holds for the ball and for $r>|J|$. The average uses $j\ge1$
and $r\le|J|$. No upper bound on $\mathcal I(J)$ is needed.
The mean correction in graph volume is quadratic, including
on tilted planes. Its order and the two-point derivative
order are attained by smooth exact graphs.

Use the fixed slices $y=C_p X=(t,x)$, $|p|\le A_1$,
$Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$ a smooth exact graph
on a closed interval $0<|J|\le1$. Take $2/3\le\gamma\le3/4$,
$E=\sup_J\|q\|_{H^{1+\gamma}}$ sufficiently small,
$\delta_p=E(|p|+E)$, $w_{ab}=\Theta(e_a,e_b)$ in the frame
of successive projections. All constants are uniform in these
ranges, frequency, interval, orientation and higher norms for
fixed plane bounds, profiles and cutoff. Use positive norms
in $dt,dx$ with the indicated changes of measure. Set
$$
 \begin{aligned}
 r&=\mu_j^{-1}=2^{-j},\qquad B(t)^2=\sum_l\mu_l\|P_lq(t)\|_\infty^2,
 &\mathcal I(I)&=\int_I B^2\,dt,\\
 b_l(I)&=\mu_l\sup_I\|P_lq\|_2+
      \sum_{\beta=0}^3\sup_I\|\partial_\beta P_lq\|_2,
 & D_j(I)&=\sum_l\min(1,r\mu_l)b_l(I).
 \end{aligned}
$$

## Projected increments

For $P=(t,x)$, $R=(t',y')$, $h=R-P$, write $v=s_j(P)$,
$\widehat e=e^{(j)}(P)$, $\ell=C_p^{-T}p$, $H_v=\mathbf g_v^{-1}$,
$U_v=H_v(\ell+v)$ and $a_v=Q(p+C_p^Tv)^{-1/2}$. With
$\epsilon_F=F(R)-F(P)-v(h)$ the projected chord and estimates are
$$
 \begin{aligned}
 r\vartheta&=\widehat e^{-1}(h+U_v\epsilon_F),\qquad
       |r\vartheta-h|\lesssim\delta_p |h|,\\
 |(e_c^P+e_c^R)\vartheta|&\lesssim_{C_0}
 B(t)^2+B(t')^2+r^{-1}\mathcal I([t,t']_*)\qquad(|h|\le C_0r).
 \end{aligned}                                                    \tag{1}
$$
Use the interval between the times, with zero mass at equality.
The first bound is global. All four simultaneous derivatives
use the full frame at each point, including the one-sided time
rows at a face.

In the ambient metric $\bar m$ let $\mathcal B_j$ be the
cutoff orthonormal columns, $\mathcal B$ their limit and
$\mathcal C_P=m^{-1}\mathcal B_j(P)^T\bar m$. Then $r\vartheta$
equals $\mathcal C_P$ applied to the immersion difference.
Differentiate both the projection and that difference.
Join the points in space first and then in time. For
$S=\sqrt r(B(t)+B(t'))+\sqrt{\mathcal I([t,t']_*)}$ this
gives $|\epsilon_F|\lesssim r S$. The moving normal therefore
costs $O(r^{-1/2} B(t)r S)=O(S^2)$. Acting on the other
normals along the path the fixed projection costs $O(S)$.
The cutoff variation and each projected tail cost $O(S^2)$
by the integrated slope derivative and the quadratic Gram
increments. Dividing by $r$ proves (1).

Use the high velocity $d f_1(x/r)$ of the manuscript with zero
initial height, $d=\alpha_0 r^{\gamma-1/2}$ and $\alpha_0$
sufficiently small. The series at frequency radius $4/r$
converges through $|t|=r$ by first estimating the degree $n$
terms at data enlarged by $L_0>2e^4$, then dividing by $L_0^n$.
This changes the summation ratio. A smaller prefactor alone in
the original majorant would leave the ratio unchanged.
The cutoff slopes vanish on the face through $j$. The temporal
column at velocity $W$ has normal component $a_0W/\sqrt{D(W)}$
and projected time component $(1-\ell_0W)/\sqrt{D(W)}$ with
$$
 D(W)=1-2\ell_0W-(1-|\ell_{\rm sp}|^2)W^2,\qquad
 (1-\ell_0W)^2-D(W)=a_0^2 W^2 .
$$
Thus the changes between $W=d$ and $W=0$ have sizes $d$
and $d^2$. The projected derivative attains $d^2/r\simeq B(0)^2$.
An absolute unprojected estimate loses a factor $1/d$.
The [geometry supplement](L18-01-geometry.md) also attains
the scale inside the profile supports on every plane and
isolates the moving term with low spatial height and zero
velocity. Separate necessity of the time integral remains open.

## Mean correction and the coordinate kernel

On the first and second closed halves take $\iota=+1,-1$,
respectively. Use the [card profiles](L18.md)
$K^\iota=\zeta(\iota\theta^0)\psi(\theta_{\rm sp})$
and $K_*^\iota$ with $g_*$ replacing $\psi=-\Delta g_*$.
Write $Z=r^{-4}K^\iota(\vartheta)$ and similarly $Z_*$.
In $dV_{\mathbf g}(R)=\varrho_q(R)\,dt'\,dy'=n\,dt'\,d\mu_g$
take the integrals $\mathcal N,\mathcal N_*$ and form
$\alpha=\mathcal N/\mathcal N_*$ and $\mathcal K=Z-\alpha Z_*$.

The map to $\vartheta$ is injective and covers the profile
supports by contraction. They lie in $|h|<r/3$,
$r/64<\iota(t'-t)<r/8$, even for $|J|=r$ at the midpoint.
With $\xi_*=q(R)-v$ and $d_*=1+\xi_*(U_v)$,
$$
 \begin{aligned}
 r\partial_R\vartheta&=\widehat e^{-1}(I_4+U_v\otimes\xi_*),&
 dV_{\mathbf g}(R)&=r^4 J_*\,d\vartheta,\\
 J_*&=\frac{\varrho_{q(R)}}{\varrho_v d_*},&
 J_*^2&=1+a_v^2 H_v(\xi_*,\xi_*)/d_*^2 .
 \end{aligned}                                                     \tag{2}
$$
The difference of the tangent map from its projection is
$a_v\nu_v\otimes\xi_*$. Its metric contribution is positive
rank one before the determinant. Contraction with the inverse
pulled back metric in that determinant is signed. Thus
$|J_*-1|\lesssim|\xi_*|^2$. Returning to coordinate measure
for the $r B(t')^2$ part of $S^2$ gives
$$
 |\mathcal N|+|\mathcal N_*-1|+|\alpha|
 \lesssim\min\big(E^2,rB(t)^2+\mathcal I([t,t+\iota r/8]_*)\big).
                                                                    \tag{3}
$$
In particular $\mathcal N_*\ge1/2$. For the velocity test
choose $f_1(y)=\psi_0(\epsilon y)\cos(5y_1/2)$ as in Section
3.1 of the manuscript. The two free waves in scaled coordinates
give $J_*-1$ equal at leading order to
$-a_0^2d^2(\cos(5\theta^1)+\cos(5\theta^0))/4$.
The time cosine integrates out against $K^\iota$ and
$\int\psi(z)\cos(5z_1)\,dz=25\int g_*(z)\cos(5z_1)\,dz>0$.
With $\epsilon$ fixed small and then $\alpha_0$ small, the
errors $O(\epsilon d^2)+O_\epsilon(d^3)$ preserve
$-\alpha(P)\simeq d^2\simeq rB(0)^2$ at the origin for both
signs. At fixed frequency this attains the $E^2$ order as well.

**Sharp distinction.** The coordinate difference
$\varrho_q(R)\mathcal K(P,R)-r^{-4}K^\iota(h/r)$ integrates
to zero and costs $O(\delta_p r^{-4})$ pointwise. To check
why (3) does not improve this estimate, take the low pure
velocity $d_0 V_0$ of [L18-01, Section 5](L18-01-geometry.md)
with $V_0(0)=1$ and $\ell_0d_0\ge0$, on a fixed short exact
interval. Let $P=0$, $h=r\theta$ and let $r$ decrease to zero.

At this point $v=q(P)$, $\widehat e=e(P)$, so $\epsilon_F/r\to0$
and (3) gives $\alpha(P)\to0$. Put
$u_*=(\sqrt{D(d_0)}-1,d_0\ell_{\rm sp})$.
The inverse frame acts by $\theta\mapsto\theta+\theta^0 u_*$.
The limiting difference after multiplication by $r^4$ is
$$
 (1+u_*^0)K^\iota(\theta+\theta^0u_*)-K^\iota(\theta)
 =u_*\cdot\partial_\theta(\theta^0K^\iota)+O(|u_*|^2).
$$
Every unit direction gives a nonzero derivative of the
nonzero compactly supported function $\theta^0K^\iota$.
Compactness bounds the supremum below uniformly on directions.
By the sign choice and $1-|\ell_{\rm sp}|^2=(1+|p_{\rm sp}|^2)^{-1}$,
$|u_*|\simeq |d_0|(|p|+|d_0|)\simeq\delta_p$. Thus the full
coordinate kernel has sharp order $\delta_p$ after scaling,
even though the local right side of (3) vanishes in the limit.
This test concerns pointwise kernels. It gives no lower bound
on the integral against $w$.

## Commutation and energy

Write $\mathcal T$ for the operator of $\mathcal K$ in graph
volume, $V=\mathcal T w$, $G_b(e_a)=V_{ab}$ and
$\mathcal L G_b=(\mathbf D^\alpha G_{b,\alpha},dG_b)$.
For closed $I\subseteq J^\iota$ with positive length let
$I^+=I+\iota[0,r/8]\subset J$. Then
$$
 \begin{aligned}
 \sup_I\|V\|_2 &\lesssim D_j(I^+),\\
 \sum_b\|\mathcal L G_b\|_{L^1_I L^2_x}
     &\lesssim\mathcal I(I^+)D_j(I^+),\\
 \big|\|V(t)\|_2-\|V(s)\|_2\big|
     &\lesssim(\delta_p+\mathcal I(I^+))D_j(I^+) \qquad(s,t\in I).
 \end{aligned}                                                     \tag{4}
$$
The flat kernel in coordinate measure replaces the corrected
one at cost $C\delta_p D_j(I^+)$ in the first norm.

The kernel of $[e_c,\mathcal T]$ is
$(e_c^P+e_c^R+\operatorname{div}_{\mathbf g} e_c(R))\mathcal K$.
The plus sign follows from the input adjoint. Applying the same
expression to $Z,Z_*$ and integrating bounds the derivatives
of numerator and denominator. This controls the quotient
term $-(e_c\alpha)Z_*$. The full commutator still annihilates
constants. At fixed displacement the three costs are $B(t)^2$,
$B(t+\tau)^2$, $r^{-1}\mathcal I([t,t+\iota r/8]_*)$.
Their integrals on $I$ cost at most $1,1,1/8$ times
$\mathcal I(I^+)$, respectively. Apply the [translation
lemma](../tex/translations.tex) at that same displacement to
the undensitized scalar trace and curl before integrating in $h$.
Taking a displacement supremum inside the source time integral
has no justification here.

Reassembly subtracts $m^{ca}G_b(\mathbf D_{e_c}e_a)$ and
$G_b([e_c,e_a])$. Both cost $O(B(t)^2 D_j(I^+))$ in $L^2_x$.
The [current comparison](../tex/current.tex) for twice the
sum of the $S[G_b](T,e_0)$ masses in $d\mu_g$ applies.
Integrate the regularized square root first and then send
the regularization to zero. The last line of (4) keeps
coefficient one on the starting norm, including zero mass,
with no subdivision.

The [fresh review](L18-03-audit.md) independently verifies
both derivations and the manuscript, including (2)–(3), the
sharpness checks and the localized estimates. Its (R6) gives a
second check of the coordinate kernel test above.

## First subsequent formula

The next [flat comparison](L19.md) begins with
$\mathcal D z=(\operatorname{div}_x z_{\rm sp},\partial_x z_0)$
on each column and $\Pi_j=\psi_r*$ or $P_j$. Test
$$
 \|\Pi_j(\partial_t-\mathcal D)w(t)\|_2
 \stackrel{?}{\lesssim}\delta_p\mu_jD_j(J).                       \tag{5}
$$
This would allow short flat propagation for the ball and
$r>|J|$ as well as matching the two midpoint norms. The
annular recovery, leakage sum and absorption remain for L19.
[L2](L2-04-result.md) already gives an internal proof through
propagation. The present module concerns a given graph and
does not control its mass from initial data.

## Reviewed versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L18.md) | (L18.1)–(L18.2) | 9308417FB391 |
| [Notation](../notes/notation.md) | Plane, slice, spatial blocks | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | eq:frame-solved, eq:frame-main, eq:frame-projection, eq:frame-series | B24472725A08 |
| [Source](../tex/source.tex) | eq:src-slots, eq:src-main | 002E316EA05A |
| [Translations](../tex/translations.tex) | eq:tr-difference, eq:tr-average | 1738BD775796 |
| [Current](../tex/current.tex) | eq:cur-comparison, eq:cur-one | 726E074326D3 |
| [Reconstruction](../tex/reconstruction.tex) | eq:rec-coeff, eq:rec-main | A3C6ECB7473C |
| [Manuscript](../tex/chords.tex) | eq:ch-ambient, eq:ch-test, eq:ch-jacobian, eq:ch-main, eq:ch-density-test | B8FFB05CA7B9 |
| [Offline copy](../review/2026-12-25-chords.html) | 361 formulas, 27 equations, 36 labels | C38017E49A1C |
| [Geometry](L18-01-geometry.md) | (1)–(21), interior and moving projection tests | AEC07125841E |
| [Energy](L18-02-energy.md) | (E1)–(E19), both signs | 683A3D65C1F6 |
| [Referee](L18-03-audit.md) | Proof, examples, kernel and scope | 0446377F0239 |

All 361 offline formula annotations match the source. Native
TeX compilation was unavailable. Page layout and overfull boxes
remain unchecked.
