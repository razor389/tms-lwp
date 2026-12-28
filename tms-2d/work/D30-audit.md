# D30 · Commuting the average with divergence and curl

23 December 2026 · [Question](D30.md) · [PDF](../review/D30.pdf#page=47) · [Reader](../review/D30.html#sec:formaverage) · [Expanded TeX](../review/D30.tex) · [Concentration tests](../review/D30-tests.pdf) · [Next](D31.md)

## Scope

[Proposition 14.1](../review/D30.pdf#page=47) uses a given smooth
exact graph satisfying (11.1), the compact plane family and the
fixed spatial cutoffs in the normalized chart. It needs no
smallness of the interval or $\mathcal I(J)$, no optical construction
and no spacetime estimate for one-forms. For $G$ assume local
$C^1$ regularity up to both faces, one finite $L^2_x$ trace anywhere
in $J$ and $\mathcal L G\in L^1_J L^2_x$. [Proposition 12.1](../review/D30.pdf#page=37)
supplies $G\in C(J,L^2_x)$ and finite $E_G$. No bound on all
first derivatives of $G$ is used. The results hold for either time
direction and nonzero curl. All constants are independent of
the trace, $r$, intervals and higher smooth norms. No new external
estimate is imported.

| Bound or identity | Derivation | Inputs |
|---|---|---|
| $Z_K$ and its zero mass (14.2) | [§14.1](../review/D30.pdf#page=47) | (13.17), (13.21), fixed box and fixed nonnegative unit bump |
| Adjoint and commutator (14.3)–(14.5) | [pp. 47–48](../review/D30.pdf#page=47) | §13.4, (13.6), (13.10), (13.21), (11.2) |
| Full derivative list (14.6)–(14.7) | [§14.2](../review/D30.pdf#page=48) | (12.6), signed trace, frame compatibility |
| Separate divergence and curl (14.8)–(14.10) | [p. 49](../review/D30.pdf#page=49) | (14.2)–(14.7), both endpoint connections |
| Translation and time subsets (14.11)–(14.12) | [pp. 49–50](../review/D30.pdf#page=49) | Positive component bounds, fixed translations, spatial marginal |
| Pointwise lower bounds on exact graphs | [D30 tests](D30-tests.md) | (11.5)–(11.9), (13.11), (13.21), (14.3)–(14.10), smooth local construction in [D02 §9](D02-01.md) |

## Adjoint and time faces

At fixed $r=2^{-j}$ use a fixed profile on one closed half
$J'$ at a time. Take the full graph volume
$dV_{\mathbf g}=\varrho\,dt'\,dy=n\,dt'\,d\mu_g$ in $R$.
The support obeys $\iota(t'-t)\ge cr/2$,
$|R-P|\le C_0r\le |J|/4$. Thus the distance of the input to
the two faces is bounded below by $cr/2$ on the near side and
$|J|/4$ on the far side, with sides reversed for $\iota=-1$.
All $R$ derivatives see a compactly supported kernel in the
open slab, including at an output face or the midpoint. Both
midpoint derivatives are one-sided. A joined profile could
instead produce a delta from the jump.

Write $\vartheta_b=\operatorname{div}_{\mathbf g}e_b$ and
$\alpha=m_K/m_{\kappa_0}$. The first incorrect shortcut would be
$[e_b,\mathcal T[K]]\sim (e_b^P+e_b^R)Z_K$ with no volume term.
In fact, at fixed $P$,
$$
 -\int Z_K e_b^R v\,\varrho\,dR
   =\int v\,\partial_{R^\mu}(\varrho e_b^\mu Z_K)\,dR .
$$
This adds $+\vartheta_b(R) Z_K$. Independently, the local flow of
$e_b$ pulls the graph volume back with first variation
$+\vartheta_b\,dV_{\mathbf g}$. Changing the integration variable
by that flow as the center moves reproduces (14.3) after the
transport of $v$ is subtracted. This check can be done in the
interior first and continued to each face. The kernel derivative
at $P$ includes $-(e_b\alpha)\mathcal K[\kappa_0]$ with
$e_b\alpha=(e_bm_K-\alpha e_bm_{\kappa_0})/m_{\kappa_0}$.
Its size follows from (13.21) since $m_{\kappa_0}\ge1/2$.
Dropping it generally spoils the zero integral. Together the
terms give [D08c (6)](D08-current.md), with (14.5) improving
D08c (7) by omitting the time average of $B^2$.

## Frame calculation

With the notation of §14.2, prior to either contraction we have
$$
\begin{aligned}
 (\mathbf D_{e_c}G_K)(e_a)
  ={}&\mathcal T[K]\big((\mathbf D_{e_c}G)(e_a)\big)
       +[e_c,\mathcal T[K]]w_a\\
    &+\mathcal T[K]\big(A_{ca}^{\,d}w_d\big)
       -A_{ca}^{\,d}(P)\mathcal T[K]w_d .
\end{aligned}
$$
Here the first term is only evaluated locally. Contract before
taking global norms so that the differentiated input occurs as
the given divergence or curl. The trace identity
$m^{ca} A_{ca}^{\,d}=-m^{db}\vartheta_b$ cancels the input
volume term, leaving $m^{ca}(D_{c,K}+\vartheta_c(P)Z_K)$
against $w_a(R)$. Equivalently write
$G^\sharp=m^{ca}w_a e_c$, take its coordinate divergence in
graph volume and apply the scalar adjoint. The curl retains
the input array $S_{ca}^{\,d}(R)$ and the output brackets
$-C_{ca}^{\,d}(P)$ of (14.9). Even though $A_c$ is skew after
lowering its first matrix index, $\sum_a S_{ca}^{\,a}=\vartheta_c$
in dimension three. This is an identity for the unweighted
array. It says nothing about dividing the kernel by a vanishing
$Z_K$. The formulas agree with [D08c (8)](D08-current.md).

Both $Z_K$ and $\mathcal C_{b,K}$ kill constants. In the connection
pair replacing $w(R)$ throughout by $w(R)-w(P)$ would also require
adding $(\mathcal T[K]\mathfrak C)(P)w(P)$. There is a different
identity involving only increments,
$$
 (\mathbf D_{e_c}G_K)(e_a)=\int
 \big((e_c^P Z_K)\delta_a^d-Z_K A_{ca}^{\,d}(P)\big)
                  (w_d(R)-w_d(P))\,dV_{\mathbf g}(R).
$$
Differentiate (14.2) at fixed $R$ to justify the subtraction.
By (13.10) and (13.21) the kernel here costs
$C\|K\|_{C^1}\beta_r(h)(r^{-1}+B_P^2)$. Estimating this
absolutely loses the factor $r^{-1}$ which is avoided in
(14.7) by moving a derivative onto the input.

## Time integration and pulses

Majorize in coordinates before translating at fixed
$h=(\tau,z)$. The input is on $J'\cap(J-\tau)$ and its
$L^2_x$ norm is invariant under the fixed shift by $z$.
Time integration of the two squares costs $2\mathcal I(J)$
at most, with either sign and either endpoint. The source
costs $\mathcal F_G$, and $\int\beta_r\,dh\lesssim1$.
This proves [D08c (9)](D08-current.md) with $\|K\|_\infty$
on the undifferentiated average and the source term.

The actual spatial integral of the majorant is
$$
 a_r(\tau)=\pi r^{-1}\big(C_0^2-(\tau/r)^2\big)
          \mathbf1_{\{cr/2\le\iota\tau\le C_0r\}} .
$$
For any measurable $S\subset J'$, the factor for fixed input
time $l$ is $\int_S a_r(l-t)\,dt\lesssim\min(1,|S|/r)$.
The output square instead contributes $\mathcal I(S)$. Thus
(14.12) allows arbitrary arrangements of short pulses. For
the divergence error, integrating $B_R D_R$ costs at most
$CD^2$ since $D_R\le D$ throughout the window. This refinement
does not require a pointwise bound of $B_R$ by the mean.

A flat graph tests the factor for the source. On it
$\mathcal C_{b,K}=0$. Choose a product profile
$K(\sigma,z)=a(\sigma)b(z)$ in the box, with $\int a=0$,
$a>0$ near an interior $\sigma_*$ and $\int b=1$. Then
$\alpha=0$. Choose $t_*$ inside the chosen half of a slab
of length $Lr$, with $L$ fixed sufficiently large. Put
$l_*=t_*+r\sigma_*$. Take $G=g(t)v(x)\,dt$, where $v$ is
smooth, compactly supported and one on the unit disk, and
$g'$ is a smooth nonnegative unit pulse of width $o(r)$
about $l_*$. Take $g$ to vanish on the side containing
$t_*$. Then $f=-g'v$ and $(dG)_{i0}=g\,\partial_i v$,
so $\mathcal F_G\simeq1$ and both possible face traces are finite.
The input vanishes on a sufficiently short interval around
$t_*$. On the disk of radius $1/2$ for $r$ small and
$|t-t_*|\le c_2r$ with $c_2>0$ small, we have
$$
 \big|\mathbf D^\alpha(G_K)_\alpha\big|
 =r^{-1}\left|\int a((l-t)/r)g'(l)\,dl\right|
 \gtrsim r^{-1}.
$$
The output integral on centered intervals therefore attains
the factor $\min(1,|S|/r)$ up to constants, even with arbitrarily
short input support for the divergence. Restricting the input
source to the output time set would fail. The example uses
nonzero curl, and works on either half.

## Pointwise obstruction and review

The [supplement](../review/D30-tests.pdf) tests the tempting
replacement of $B_R^2$ in (14.5) and the curl part of (14.10)
by the smaller coefficient of (14.4). At scale $\mu^{-1}\ll r$
the frame divergence of the exact solution at the input is of
size $\mu\eta^2$ while $B_P^2+D(B_P+B_R)+\mathcal A_r(B^2)(t)
+\varepsilon^2 r^{-1/3}=o(\mu\eta^2)$. See the
[tilted calculation](../review/D30-tests.pdf#page=3) and the
[exact boost check](../review/D30-tests.pdf#page=4).
Interchanging the two ends tests the $B_P^2$ term in both
rows of (14.10). The conclusion is confined to pointwise kernels.

Independent derivations checked the geometry, one-form system
and localized examples. Two fresh reviews examined the written
commutator and norm proofs and two further reviews tested the
concentration argument and the matrix calculation. No gap was
identified through (14.12) under the stated hypotheses. The text
specifies the unweighted array in the trace test and the order
of support choices for the next identity. The [local checks](../tools/check.py)
test a polynomial adjoint, 120 pairs of connections, 72
block sums, boost signs and discrete time supports. These are
internal checks. The two PDFs were printed from offline readers.
Native TeX compilation remains unchecked.

## Next calculation

[(14.13)](../review/D30.pdf#page=50) is the first pending manuscript
identity. Fix $\psi$ before the support radii. For instance, a
single fixed radius $H_*$ for all $\psi$ would fail already at
$A=I_3$, in unit variables. Give a flat wave data $(0,\psi)$
with a nonzero real even mean-zero test outside $|z|\le2H_*$.
By the shrinking-ball energy its gradient vanishes throughout
the box $|(\sigma,z)|\le H_*$ and has zero divergence and curl.
The temporal component on the left would be $\int\psi^2>0$.

[D31](D31.md) asks for the constant frame identity on both
closed sides and the time jump of its source kernel. Later
one must compare frames and recover the spatial projection.
If $\mathcal T[K_A]$ is differentiated at a variable $A(P)$,
the chain rule adds $\mathcal T[\partial_A K_A\cdot e_b A]$
at that center by linearity in the fixed profile. That term
is outside (14.3). The projected spacetime bound, the estimate
from initial data and the nonlinear theorem remain pending in
the manuscript.
