# L15-03 · Independent review of translations and frequency summation

24 December 2026 · [Card](L15.md) · [Manuscript](../tex/translations.tex)
· [Energy](L15-01-energy.md) · [Weights](L15-02-weights.md)

**Verdict.** I find support for all of (L15.1)–(L15.2), the projected
field in Lemma 2 and the sharpness claims of §4 under the stated inputs.
The chord application
is conditional on its kernel bounds and cancellation. The weighted
slice estimates are proved here with positive gaps. The obstruction at
zero gaps in §4 concerns integrated differences and the positive matrix.
The supplement after (13) of L15-02 is reserved for separate review.

I first derived the estimates from the card, the frame and source
modules and elementary Fourier calculus. I then checked the TeX and
the two independent calculations. In the initial TeX at 3BB03714F3CE
the zero initial value at lines 102–103 could be read as applying to
every array. This would break the first coefficient difference since
$Y_{-1}=I_4$ and $C_{-1}^i=C^i(0,I_4)$. Also a closed set as in
line 118 need not contain the segment used in line 198. The revision
1738BD775796 specifies the initial zeros and a closed subinterval at
lines 102–105 and 119. These resolve both issues. I found no missing
inference in the revised lemmas.

## Inputs and indices

Use the slice-preserving chart $y=C_p X=(t,x)$ of frame (1.2),
$|p|\le A_1$, $Q_p\ge q_1>0$, $\phi=c_0+p\cdot X+F(C_p X)$.
The given smooth exact graph has $q=dF\in C(J,H^\infty)$ on a closed
interval $J$ with $0<|J|\le1$, $2/3\le\gamma\le3/4$ and
$\sup_J E_t=\sup_J\|q(t)\|_{H^{1+\gamma}}$ small as in both inputs.
The small coefficient ball gives $Q(p+C_p^Tv)\ge Q_p/2$ and
$-H_v^{00}\ge1/2$. Use the upward normal, $\Theta=a_q\partial q$,
$e_0$ future with no identification with $T$, and
$\varrho_q\,dt\,dx=n\,dt\,d\mu_g$. Apply positive component norms in
$dx,dt$ to each column, with $F_{\rm src}=\mathcal S$ or
$\varrho_q\mathcal S$. Keep the Lorentzian sign in the trace.

Take all spatial frequency indices $j,l\ge0$ of the partition
before (1.2) in translations, including the ball.
All upper estimates are uniform over the preceding range,
both faces, both time directions, every positive length closed
subinterval $I\subseteq J$ and all truncations, with the dependencies
in the manuscript. There is no integrated mass bound or propagation
input. Source (1.2), (1.6)–(1.7), (2.4), (3.2), (3.6) and frame
(2.8), (2.10) have the stated numbering and give the respective
solved row, contractions, size bounds, recurrence and normalization.

## Increments and translations

Set $M=\mu_l$, $r_l=\beta_l$ for the full bracket and $r_l=\alpha_l$
for the spatial one. For $Z_l=w^{[l]}$ or
$V_l=A^i(s_l)\partial_i s_l$ one has $Z_l=C_l^i\partial_i s_l$.
Both frames in the first expression are undifferentiated smooth
functions of $(s_l,Y_l)$. The actual connection in the source
uses $\mathsf S_l\partial_t q$. The form uses $V_l$.
The identity $\Delta_lY=-(U_{s_l}\otimes q_l)Y_{l-1}$ and
source (3.6) give $[\Delta_lY]_{l,2}\lesssim r_l/M$.
In the integral of $dC^i$ on the segment of the two arguments,
an exterior derivative of $dC^i$ costs at most $CM$ in supremum.
Thus $[\Delta_l C^i]_{l,2}\lesssim r_l/M$ and
$$
 [\Delta_l Z]_{l,2}
 \lesssim [\partial_x q_l]_{l,2}
   + (r_l/M)[\partial_x s_{l-1}]_{l,\infty}
 \lesssim r_l(1+\Lambda_l/M)\lesssim r_l .                     \tag{R1}
$$
Brackets on this line use the chosen derivative set. In particular
$\|\partial_i\partial_t q_l\|_2\lesssim M\|\partial_t q_l\|_2$
by spatial support. With $s_{-1}=0$ the second term vanishes at
the ball. Smooth frame convergence and the rapid decay of
$\sup_J\beta_l$ on each fixed smooth solution identify the series
through one derivative in $C(J,L^2)$.

The time input is necessary in the full bracket. On the pure time
tilt of frame §3.2, $s_0=0$ on the face and
$\partial_t(s_0)_{\rm t}$ is a nonzero $L^2$ function by the
displayed ball output there. Thus for some $i$,
$\partial_t w^{[0]}_{i0}=Q_p^{-1/2}\partial_i\partial_t(s_0)_{\rm t}$
is nonzero despite $\alpha_0=0$. This verifies the additional
test after L15-01 (E3) whenever that tilt is admissible.

For fixed $h=(\tau,z)$, $|h|\le C_0a$, $0<a\le1$, set
$I_\tau=I\cap(I-\tau)$. For $aM\le1$ the segment formula and
translation in $x$ cost $C_0aM$ times the bracket integrated in
the segment parameter. At fixed parameter $s$ the time variable
$t+s\tau$ ranges over a subset of $I$ with unit Jacobian.
For $aM>1$ use the same substitution at $s=0,1$ separately.
This covers either sign and singleton intersections, with zero
cost for the empty intersection. By (R1) and source (3.2),
$$
 \begin{aligned}
 \sup_{I_\tau}\|\delta_h\Delta_l w\|_2
    &\lesssim_{C_0}\min(1,aM)b_l(I),\\
 \int_{I_\tau}\|\delta_h\Delta_l F_{\rm src}\|_2\,dt
    &\lesssim_{C_0}\min(1,aM)\int_I B^2\beta_l\,dt .
 \end{aligned}                                                    \tag{R2}
$$
Summing and then taking the displacement supremum gives (L15.1).
The inequality $\beta_l(t)\le b_l(I)$ yields its last bound.
For (2.6) integrate the fixed displacement estimate against
$a^{-4}\mathbf1_{|h|\le C_0a}\,dh$. The two endpoint weights
each cost $\mathcal I(I)$ and Fubini gives $2\mathcal I(I)$
for the additional time average, or $2C_0\mathcal I(I)$ when
using the window of L15-01 (E5). This matches the order in
L2-04 (5)–(6) once the kernels annihilate constants and satisfy
the required bounds.

The first unsupported change of order would select $\tau$ separately
at each $t$ inside the integral. For a smooth bump equal to one at
zero supported in $(-1,1)$, the abstract increment
$U(t,x)=\psi(M(t-1/2))f(x)$ on $[0,1]$ with $f$ fixed Schwartz
of unit $L^2$ norm has integrated bracket $O(M^{-1})$.
Choosing $\tau=1/2-t$ gives a difference of norm one on
$M^{-1}<|t-1/2|<C_0a<1/4$. This verifies the scalar obstruction
in L15-01. The fixed displacement calculation avoids it.

## Projections and weights

For $j\le l$ use the value in the spatial bracket. For $j>l$,
$|\xi|\ge\mu_j/2$ on the output, so Plancherel gives the factor
$C\mu_j^{-1}\|\partial_x\Delta_l Z\|_2$. No localization or
orthogonality of increments is assumed. Since
$\partial_t q_j=P_j\sum_l\Delta_l V$, this gives
$$
 \beta_j+\|P_jw\|_2\lesssim d_{\alpha(t)}(\mu_j^{-1}),\qquad
 \|P_jF_{\rm src}\|_2\lesssim B^2 d_{\alpha(t)}(\mu_j^{-1}).       \tag{R3}
$$
This includes all low outputs. With $A_l(I)=\sup_I\alpha_l(t)$
one may also infer $b_j(I)\lesssim d_{A(I)}(\mu_j^{-1})$ by
taking the separate suprema of the five terms in $\beta_j$.

For $0<\theta\le1$ conjugate by $m_j^*=\omega_j\mu_j^\gamma$
with the ratios (3.1). Put $\sigma=1-\gamma-\nu_+$,
$r=\gamma-\nu_-$, $\kappa=\min(\sigma,r)>0$. On $j-l=d\ge0$
the coefficient is at most $\theta2^{-\sigma d}$.
On $l-j=d>0$ it is at most $\min(1,\theta2^d)2^{-rd}$.
For $D=\lfloor\log_2(1/\theta)\rfloor$ the latter sums to at most
$$
 C\theta 2^{(1-r)D}
       +\frac{2^{-r(D+1)}}{1-2^{-r}}\lesssim\theta^r/r ,
$$
since $1-r\ge1/4$. Summing the shift norms proves (3.2).
At $\theta=1$ this applies to (R3). For (R2) apply Minkowski
in the weighted sequence norm to the source integral, then use
(3.2) on $\beta(t)$ at each time. This proves (3.3) and (L15.2).
Finite overlap and the partition of unity give the equivalence
with $E_t$ for unit weights. No $\inf_j\omega_j$ enters.

The norm over the admissible weights of this **positive matrix**
is comparable to $\theta/\sigma+\theta^r/r$. Use conjugated inputs
$(L+1)^{-1/2}$ on $[0,L]$ and zero elsewhere. For
$\omega_j=2^{-\nu_+(L-j)_+}$ the first diagonal bound is exact
within the block and the last half of the outputs sees differences
through $\lfloor L/2\rfloor$. With $\omega_j=2^{-\nu_-j}$ the
first half sees that much of the second sum. Let $L$ grow at fixed
$\theta$. The two lower bounds give their maximum and hence half
their sum. Either zero gap gives unbounded partial sums. At the
upper end the weight family matters, especially if $\nu_-=0$.
This agrees with L15-01 (E8)–(E11) and L15-02 (5)–(7).

## Signed trace and exact examples

For (4.1) let $M=2^N$, $N\ge1$, $A=\eta M^{1/2-\gamma}$.
The compatible temporal slope $AV(Mx)\,dt$ has size
$O_V(A M^{1+\gamma-3/2})=O_V(\eta)$ with Fourier radius
$2M$. Frame §3.1 gives an exact timelike graph at any fixed
admissible plane through either face for $|t|\le(\log 2)/(4M)$
after choosing $\eta$ small. Write $V_{N-1}=0$, $V_N=Z$,
$V_{N+1}=V$ as in the manuscript and $v_l=V_l-V_{l-1}$.
The actual mixed rows are $AM\partial_y V_l$ and the time
component of $\partial_t s_l$ is $O_V(A^2 M)$ by the solved
equation and the bounded cutoff kernels. Even when other
$\partial_t q_l$ are nonzero, their steps have $R_l=I_4$ and
zero inhomogeneous term in frame (2.8) if $q_l=0$.

Set $a_0=Q_p^{-1/2}$. Retaining the two steps in that recurrence
gives, up to $O_V(A^3M)$ in supremum,
$$
 (D_0)^i{}_0=-a_0^2 A^2M\sum_l v_l\partial_{y_i}V_l,\qquad
 (D_0)^0{}_i=-a_0^2 A^2M\sum_l v_l\partial_{y_i}V_{l-1}.          \tag{R4}
$$
The second minus sign is from $m^{-1}dt=-\partial_t$.
All coefficient errors of size $O_V(A)$ multiply quadratic
terms. Frame (2.10) gives
$K_\alpha=(D_\alpha-m^{-1}D_\alpha^T m)/2+O_V(A^3M)$.
Thus the entries in (R4) add before halving, and the leading
spatial matrices, multiples of $(dt)^\sharp\otimes dt$, cancel.
Source (1.6) for $b=0$ consequently gives the signed trace
$$
 -2\Theta(\mathbf D_{e_0}e_0,e_0)+O_V(A^4M^2)
 = a_0^3 A^3 M^2
    \partial_y V\cdot(V\partial_y V+V\partial_y Z-Z\partial_y V)
      +O_V(A^4M^2).
$$
This checks (4.2)–(4.3) including the density, since
$\varrho_q=1+O_V(A)$. On the two translated Fourier bumps of
the manuscript, after scaling the integration variable the
integrable majorant for convergence through one derivative is
$C(1+|\xi|)|\widehat\psi(\xi)|$. Evenness of $\chi$ gives the same
multiplier limit on both. The resulting profile tends locally
to $v|\partial_y v|^2$, nonzero at $y_1=\pi/6$.

Fix the profile before taking $\eta$ small. A nonzero Schwartz
function has no nonzero period. For a fixed $0<|\zeta|\le C_0$
the translated profile difference is bounded away from zero on
some fixed ball. Restricting to this ball pays $M^{-3/2}$ in
$L^2_x$ and suffices with the supremum error above. Thus the
difference costs at least $c A^3 M^{1/2}$, while
$B^2 E_{\gamma,\omega}\lesssim_V A^3 M^{1/2}m_N^*$ on the face
by the two adjacent blocks. For each finite output set, restrict
to the chosen spatial shifts, divide by $|I|$ and shrink to the
face by continuity. This avoids any limit of displacement
suprema or of an infinite sum.

* The decreasing weight at $\theta=M^{-1}$ and $j=0$ gives
  ratio at least $c\theta^r$. At $r=0$, $\theta=1$ the same
  shift works for $0\le j\le N$, giving at least $c\sqrt{N+1}$.
* For $\sigma=0$ fix one graph with that nonzero difference.
  A spatial derivative is nonzero in $L^2$. Difference quotients
  with shift $c2^{-j}$ along that axis give a lower bound
  $c'2^{-j}$ for large $j$. With the increasing weights above,
  $m_j^*=2^{-(1-\gamma)L}2^j$ through $L$. The common factor
  cancels against the fixed input on the face, leaving growth
  at least of order $\sqrt L$.

These are graph tests of the last line of (3.3). They use column
zero and work for either density. No failure of (R3) follows.

## Independent checks of the other examples and scope

For L15-01 (E12)–(E17), the four profile supports lie near the
unit sphere. The middle multiplier equals one there and the
neighbors vanish there. The uniform Fourier $L^1$ bounds give
the stated $O(\epsilon A)$ error through one profile derivative.
At $0,\pi\mathbf u_1$ write $r_f=\partial_{y'} f$ and use
$r_f=\pm\mathbf u_1$ and
$W=\mathbf u_2\otimes\mathbf u_2$ to leading order. Frame (2.8)
gives $D_i=-a_0^2\lambda A^2W_i\otimes r_f$ to this order.
Normalization gives $K_1=0$ and
$(K_2)_1=\mp a_0^2\lambda A^2\mathbf u_2/2$ at leading order,
with column $(K_2)_2$ parallel to $\mathbf u_1$. The change of derivative
direction costs $O(A B^2)$. Hence $M_{12,2}-M_{21,2}$ has the
signs and size in (E14). Uniform profile bounds preserve the
lower bound on the two balls, proving (E15). The choices of
$c_*=\max(1,\pi/C_0)$ and
$m_j^*\le2^{-(1-\gamma)L}\mu_j$ at $\sigma=0$ give (E16)–(E17)
by using the fixed graph $H^2$ bound in the last test.

For L15-02 (9)–(13) the horizontal plane gives
$\partial_t q_{\rm t}=0$ on the face, $Y_l=I_4+O(A^2)$ and
$\mathbf D_i e=0$ by direct cancellation in
$e_0=(1-A^2 V^2)^{-1/2}\partial_t$. The errors in (R4)
improve to $O(A^4\lambda)$, since the metric and Gram errors
are quadratic. The two steps have fixed Schwartz profiles, so
the expansion through a profile derivative gives the asserted
$H^1_y$ remainder in (11). Translation of that remainder by
$d\mathbf e_1$ costs $O(d A^2)$ in profile $L^2$, yielding
(12)–(13) including $k=0$. Squaring one column of the matrix
gives the stated lower bounds $\theta/\sqrt{\sigma}$ and
$\theta^r/\sqrt r$ for the two families. A fixed weight with
successive decreasing and increasing portions respects the
ratios by multiplication of the adjacent bounds when $\nu_->0$.

As sign checks, $q=0$ makes both fields vanish for every plane.
At $p=0$ the formal null wave $q=f'(x_1-t)\xi$,
$\xi=dx^1-dt$, has $Q=1$. For $s_l=c_l\xi$ the projection
and Gram series give $e^{(l)}=I_4-c_l^2\xi^\sharp\otimes\xi/2$
because $(\xi^\sharp\otimes\xi)^2=0$. The actual connection
cancels its derivative. This wave has infinite transverse
energy and is only an algebraic check.

The first unsupported inference towards propagation would be
$$
 \|b(I)\|_{\gamma,\omega}\stackrel{?}{\lesssim}
        \sup_{t\in I}E_{\gamma,\omega}(t).
$$
Disjoint unit bumps in $L$ weighted coordinates cost $\sqrt L$
on the left and one on the right as a sequence test. A separate
graph estimate must control the individual block suprema from
a trace. A testable next step is to estimate those suprema on
small mass intervals by a trace term plus a strictly absorbable
multiple of the same sequence norm, including the ball.
Neither this step nor control of $\mathcal I$ from data follows
from the integrated estimate.

## Versions checked

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L15.md) | (L15.1)–(L15.2) | 6F7706F66371 |
| [Conventions](../notes/notation.md) | Slopes, frame, spatial blocks | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | (1.1)–(1.6), Lemma 1, (2.8), (2.10), §§3.1–3.2 | B24472725A08 |
| [Source](../tex/source.tex) | §1, (2.4), (3.1)–(3.2), (3.6) | 002E316EA05A |
| [Translations](../tex/translations.tex) | Revised §§1–4, (1.1)–(4.4) | 1738BD775796 |
| [Energy](L15-01-energy.md) | (E1)–(E17) | B5CA3B99F95E |
| [Weights](L15-02-weights.md) | Main argument through (13) and its tests | DF9151E8A2C3 |
| [Comparison](L0-02-energy.md) | (E1), (E11)–(E13) | 69B891CCC577 |
| [Comparison](L0-04-result.md) | (7)–(9) | D3AA92EC7352 |
| [Comparison](L2-04-result.md) | (5)–(6), weights before (9) | D13B131FD99B |
