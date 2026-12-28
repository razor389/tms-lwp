# L16-04 · One finite slice, the Codazzi columns and the slope

25 December 2026 · [Card](L16.md) · [Manuscript](../tex/current.tex)
· [Offline copy](../review/2026-12-25-current.html)
· [Main review](L16-03-audit.md)

## Verdict

**(L16.1)–(L16.3) hold.** The first estimate needs only one
finite trace and integrability of divergence and curl on the
given smooth graph. The excess in the face comparison and the
excess above one in the slope estimate are both of optimal
order $E(|p|+E)$, uniformly through the horizontal plane.
The slope sharpness proof is a separate supplement.
The derivative-only estimate for the ball fails.

Take the slice-preserving chart $y=C_pX=(t,x)$ in Section 1
of the manuscript, $|p|\le A_1$, $Q_p\ge q_1>0$,
$2/3\le\gamma\le3/4$, $0<|J|\le1$ closed. Assume $q=dF\in
C(J,H^\infty(\mathbb R^3))$ from a smooth exact graph and
$E=\sup_J\|q(t)\|_{H^{1+\gamma}}$ small. Use $dx,dt$ and
positive component norms, retaining the signed metric $H=H_q$
for contractions. Write
$$
 \delta_p=E(|p|+E),\quad B^2=\sum_{j\ge0}2^j\|P_jq(t)\|_\infty^2,
 \qquad\mathcal I(I)=\int_I B^2\,dt.
$$
Constants allow $A_1,q_1$ and the fixed cutoff. They are
uniform in the exponent, interval, higher norms, plane and
direction of traversal. There is no smallness assumption
on $\mathcal I(J)$.

## Why a single trace suffices

Take any finite array of locally $C^1$ one-forms $G$ up to the
faces, $G(s)\in L^2_x$ at some $s\in J$ and
$\mathcal LG=(\mathbf D^\alpha G_\alpha,dG)\in L^1_J L^2_x$.
Use the full frame in [the frame estimate](../tex/frame.tex),
$T=-nHdt$, $\partial_t=nT+\beta_{\rm sh}$ and
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$.
For one real form let $z_a=G(e_a)$,
$S=G\otimes G-\mathbf g H(G,G)/2$ and
$\mathfrak j^\alpha=-S^\alpha{}_\beta e_0^\beta$.
Sum stresses of real and imaginary parts and columns first.
The [energy calculation (E3)–(E8)](L16-01-energy.md)
and [geometric calculation (G2)–(G5)](L16-02-geometry.md) give
$$
 \begin{aligned}
 d\,dx&=2\varrho_q\mathfrak j^0\,dx=2S(T,e_0)\,d\mu_g,
 &V&=2\varrho_q\mathfrak j^{\rm sp},\\
 |V|&\le (1+C\delta_p)d\le2d,
 &d&\simeq |G|^2,\\
 |\partial_t d+\partial_i V^i|
    &\lesssim B^2 d+\sqrt d\,|\mathcal LG| .
 \end{aligned}                                                    \tag{1}
$$
The divergence before estimation is $-2\varrho_q$ times the
sum of $z_0\mathbf D^\alpha G_\alpha$,
$G^\alpha e_0^\beta(dG)_{\alpha\beta}$ and
$S^\alpha{}_\beta\mathbf D_\alpha e_0^\beta$.
The upper face has positive sign and the lower negative.

The earlier fixed cutoff error $C R^{-1}\int_J\|G\|_2^2\,dt$
cannot yet be sent to zero. Traverse $t=s+\sigma r$,
$\sigma=\pm1$. For $R>3$ multiply by
$\vartheta(|x|-R+2r)$, where $\vartheta$ decreases smoothly from
one to zero on $[0,1]$. The differentiated cutoff contributes
$$
 \vartheta'(|x|-R+2r)
     (2d+\sigma(x/|x|)\cdot V)\le0.
$$
The regularized square root of the resulting compact mass
therefore admits an integrating factor with coefficient $CB^2$.
Send the regularizer to zero, then $R$ to infinity by monotone
convergence. On the interval $I$ between $s,t$,
$$
 \sqrt{\mathcal M(t)}
 \le e^{C\mathcal I(I)}
 \big(\sqrt{\mathcal M(s)}+C\|\mathcal LG\|_{L^1_I L^2_x}\big),
 \qquad \mathcal M(t)=\int d(t,x)\,dx.                            \tag{2}
$$
This gives finiteness at every time. Now the fixed cutoff yields
the exact mass difference in (2.10) of the manuscript. The
actual mass is absolutely continuous. Compactly supported
tests and (2) give weak continuity. Subtract the continuous
mass on a fixed ball from the continuous total mass to make
both spatial tails small near any given time. Local continuity
on that ball now gives $G\in C(J,L^2_x)$.

## Face accuracy and the columns

Expanding the frame product gives
$e=I_4-(m^{-1}\ell)\otimes q+O(E^2)$. Its Gram normalization
has zero linear part. By the exact frame formula
$2\mathfrak j=|z|^2e_0-2z_0\sum_i z_i e_i$ for each real form,
$$
 d-|z|^2=(\ell_{\rm sp}\cdot q_{\rm sp})|z|^2
                 -2\ell_0 z_0\,q_{\rm sp}\cdot z_{\rm sp}
                 +O(E^2)|z|^2 .                                  \tag{3}
$$
The exact one-block data of [G8](L16-02-geometry.md)
and Section 4.1 give a positive difference of order
$\delta_p\|G\|_2$ between the two norms for every plane.
For any array, (1) after spatial exhaustion gives
$$
 |\partial_t\sqrt{\mathcal M(t)+\zeta^2}|
 \lesssim B(t)^2\|G(t)\|_2+\|\mathcal L G(t)\|_2
 \quad\text{a.e.},\qquad\zeta\ge0.                               \tag{4}
$$
Integrate for $\zeta>0$ before taking $\zeta\downarrow0$.
The resulting increment bound supplies absolute continuity also
for the square root at zero mass. Comparing (3) at the two
ends gives the additive inequality with coefficient one,
$$
 \|\widehat G(t)\|_2\le\|\widehat G(s)\|_2
  + C(\delta_p+\mathcal I(I))\sup_I\|G\|_2
  + C\|\mathcal L G\|_{L^1_I L^2_x} .
$$

With $G^{(b)}=\Theta(\cdot,e_b)$, $w_{ab}=G^{(b)}(e_a)$, the
first frame slot of [the scalar sources (1.6)](../tex/source.tex)
is removed by the connection in the trace and by the Lie
bracket in the curl. In (3.3) of the manuscript only
$\Theta(\cdot,\mathbf D_\alpha e_b)$ contributes. The exact
sign test after [G9](L16-02-geometry.md) even gives opposite
signs for a scalar curl and the exterior derivative. Thus
$\sum_b|\mathcal LG^{(b)}|\lesssim B^2|\Theta|$ by the full
frame bound. Sum (1) over $b=0,\ldots,3$ before integration.
The summed mass satisfies $|\mathcal M_*'|\lesssim B^2\mathcal M_*$.
Solving the time row and comparing norms yields
$$
 \sup_J\|w\|_2\lesssim e^{C\mathcal I(J)}\|\partial_x q(s)\|_2.       \tag{5}
$$

## The separate conserved density

Let $R(v)=\varrho_v-1-m^{-1}(\ell,v)$. The physical equation
in the fixed chart gives $\partial_\alpha R_{v_\alpha}(q)=0$.
Closure of $q$ gives conservation relative to $dt\,dx$,
$$
 \mathfrak h^\alpha=\delta^\alpha_0 R(q)-q_{\rm t}R_{v_\alpha}(q),
 \qquad
 \partial_\alpha\mathfrak h^\alpha=0,\qquad
 \mathfrak h^0=\tfrac1{2Q_p}|q|^2+O(\delta_p)|q|^2 .
$$
The exact expression in (3.6) keeps $\ell^0=-\ell_0$.
The spatial flux is $O(|q|^2)$ and exhaustion uses the
assumed graph regularity. Hence
$$
 \sup_J\|q(t)\|_2\le(1+C\delta_p)\|q(s)\|_2 .                      \tag{6}
$$
This supplies the entire slope. On the exact graphs in
Section 4.2, $\|P_0q(0)\|_2=\alpha$ while
$\sup_J\|\partial_{t,x} q\|_2\lesssim\alpha r$ as $r\downarrow0$
on a common interval. This precludes discarding the ball trace.

## Sharpness of the slope factor

The [first calculation](L16-02b-slope.md), [second calculation
(R3)–(R6)](L16-03-audit.md) and [independent supplemental
review](L16-03b-slope.md) give the following precise result.
There are fixed $h_*,c_*,\alpha_*>0$ such that for every
admissible plane, every stated $\gamma$, each sign $\sigma$
and $0<\alpha\le\alpha_*$ some smooth exact graph on the
interval between $0$ and $\sigma(\log 2)/2$ has
$$
 E\simeq\|q(0)\|_2\simeq\alpha,\qquad
 \frac{\|q(\sigma h_*)\|_2}{\|q(0)\|_2}\ge1+c_*\delta_p .           \tag{7}
$$
Indeed for $\ell=(\kappa,r)$, $q=(z,v)$ in time and spatial
components, expand $\int z(\partial_t z-\operatorname{div} v)\,dx$.
At order three this gives $-3\kappa\int z^2\operatorname{div} v\,dx
+\int |v|^2 r\cdot\partial_x z\,dx$. At zero tilt order four
gives $-\frac53\int z^3\operatorname{div} v\,dx
-\int z\,v\cdot(\partial_x v)v\,dx$. For the test profiles the
remaining error is $O(\alpha^4(|p|+\alpha))$. The corrected
radial integrals are $\int \psi|\partial_x\psi|^2$ in the cubic
term and $\int\psi^2|\partial_x\psi|^2$ in the quartic term.

Alternatively the single Gaussian profile in the supplemental
review, before fixed Fourier truncation and dilation, has
positive coefficients $22/3,4/9,23/4$ after sign choice and
the corresponding Gaussian integrals are factored out. These
signs persist under truncation. Section 3.1 of the frame module
realizes the data uniformly. Differentiating the solved
equation bounds the rate of change of the integral above by
$C\alpha^3(|p|+\alpha)$ on that common interval. The positive
initial lower bound then persists for a fixed time in the
chosen direction. This proves (7). Sharpness of the exponential
in (5) is a different question.

## First subsequent estimate

[The reconstruction card](L17.md) asks first for the spatial
commutator of each geometric map $A(q,e)$, with
$\delta=\gamma-1/2$. In particular, in the unweighted case,
$$
 \left\|\left(\mu_j^{\gamma+\delta}\sup_J
       \|[P_j,A]v\|_2\right)_j\right\|_{\ell^2}
       \stackrel{?}{\lesssim}\delta_p\|v\|_{X_\gamma(J)} .
$$
Neither (2) nor (5) puts the time supremum inside a frequency
sum. L17 tests the inverse maps and the obstruction to a
direct differentiated commutator estimate. The older L1–L2
proofs remain inputs to check for the manuscript.

## Reviewed versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Conventions](../notes/notation.md) | Plane, frame, spatial blocks | F19C3033D2F3 |
| [Card](L16.md) | (L16.1)–(L16.3) | 13AADEB1C4D1 |
| [Frame](../tex/frame.tex) | lem:frame, eq:frame-slope, sec:frame-series | B24472725A08 |
| [Sources](../tex/source.tex) | eq:src-slots | 002E316EA05A |
| [Current](../tex/current.tex) | lem:cur-trace, eq:cur-moving, lem:cur-app, eq:cur-sharp | 726E074326D3 |
| [Offline copy](../review/2026-12-25-current.html) | 234 formulas, 21 numbered equations and 31 labels | 0BA5B5FA1001 |
| [Energy](L16-01-energy.md) | (E1)–(E12) | 685B3CA97BB0 |
| [Geometry](L16-02-geometry.md) | (G1)–(G10), exact sign and null tests | CA309517A754 |
| [Growth](L16-02b-slope.md) | (S1)–(S5) | 6ADD73D387C5 |
| [Review](L16-03-audit.md) | Full manuscript and additional growth test | 270ADCCBE03B |
| [Growth review](L16-03b-slope.md) | (1)–(3), corrected powers and uniformity | CF1CAA379D65 |

All 234 MathML annotations agree with the TeX. Native TeX
layout and overfull boxes remain unchecked because no compiler
was available. The estimates here concern a given smooth graph.
This module is independent of the unweighted endpoint problem.
