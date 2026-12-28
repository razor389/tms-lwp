# L62-01 · Moving directional projections and signed recovery

28 December 2026 · G-16, task 1 through the recovery estimate · Independent derivation and author checks for fresh review

[Companion §4](../endpoint/sections/projections.tex) raw SHA-256
**74CF2294697C763039C1CB7BF73C2F06100B4F1260AA095AB601592FB8F31598**.

## Scope and conclusions

Use the original time slices in the normalized plane chart $y=(t,x)=C_pX$.
Assume $|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$ on a smooth
exact graph, $0<|J|\le1$, $Q\ge Q_p/2$, $E=\sup_J\|q\|_{H^{5/3}}$
small and $x_J=\int_J B^2\le1$. The upward normal gives
$\Theta=a_q\partial q$, the chart volume is
$\varrho\,dt\,dx=n\,dt\,d\mu_g$ and $\det e=\varrho^{-1}$ for the
positively oriented orthonormal frame with future $e_0$.
All norm squares use positive components and $dt\,dx$.
Keep both closed original halves $S$ of $K\subset J$, $h=|K|>0$.
Use $a=2^l\ge2$, $r=1/a$ locally, $\lambda=2^j=\nu^3$, $m=1+j$,
with the notation of [§2](../endpoint/sections/inputs.tex) and
[§3](../endpoint/sections/grid.tex). Constants, including all polynomial
exponents, are independent of occupancies, high Sobolev norms and times.

- Lines 11–284 prove `pr:moving` for both individual shrinking caps and
  the two sums over a sign. Its input may be any smooth one-form with
  $\mathcal E_S(U)\lesssim A_U$ including every curl. The sum error
  has the spatial annulus **outside** the difference.
- Lines 286–end give `pr:lower`. The unsigned conclusion holds for all
  $ah\ge1$ without a grid or optical budget. The signed conclusion uses
  $l\in\mathcal B$ and the lower field of the same exact graph.
  It gives $\sum_I\int_I\sup_C z_{I,C}^2\lesssim m^C aD_l^2$.
  Only the separate change to $(\inf I,x_C)$ uses
  $\int_I\sup_C(z^*_{I,C})^2\lesssim m^C R^{1/3}x_I$ per interval.
  These bounds give the requested supremum over cubes without a
  spatial summation of the recovery errors.

## Audit of inputs

The sole mathematical source cited in §4 is the strict article I dated
27 December 2026, with the precise printed equation numbers below. Its
smooth range (2.10) includes $5/3$ for the slope. The projection and
recovery argument does not use I, (11.2) outside its optical hypothesis.
The earlier investigations in the table supplied tests and formulas.

1. In I, (2.7), (2.12)–(2.16), the **actual** time derivative of $s_l$
   is obtained by projecting the solved equation. A term above $a$
   in $\mathsf S_l(A^i(q)\partial_i q_k)$ costs $Ca d_k$, since the
   kernel derivative has $L^1$ cost $Ca$ and the kernel has $L^{3/2}$
   cost $Ca$ against $\partial_x A^i$ in $L^3$. The connection recurrence
   removes derivatives on the newest block, leaving $Cd_i\Lambda_i$.
   Thus $\|\mathbf D e\|_\infty\lesssim B^2$ and
   $\|\partial e^{(l)}\|_\infty\lesssim\Lambda_l$ by the truncated sum
   $\sum_{i\le l}d_i\Lambda_i\lesssim E\Lambda_l$ and the connection formula.
   The product tail is $O(\sum_{i>l}d_i)$. Splitting at inverse
   displacement proves both moduli in §2 directly.
2. In I, (4.4)–(4.10), the two differentiated slots remain in the trace
   and antisymmetry sources. The time slot of the connection uses
   the true derivative above while the approximate second form uses
   the algebraic time row. Differentiating the recurrence gives
   $O(\Lambda_i^2+d_i\mu_i^{3/2}B)\lesssim\mu_i B^2$ in supremum
   by (4.2). The latter follows by spatial divergence and the
   high return bounded by
   $C\mu_i^{3/2}\sum_{k>i}\mu_k^{-2/3}f_k\sum_{n\le k}\sqrt{\mu_n}c'_n$,
   where $f_k=\mu_k^{5/3}\|q_k\|_2$, $c'_n=\sqrt{\mu_n}d_n$.
   Removing $\mu_i^{-1/6}$ leaves convolution with $2^{-(k-n)/2}$.
   At the last difference an undifferentiated $q_i$ in (2.16) uses
   just its first derivative bracket in $L^2$. Multiplying by the
   spatial slope derivative costs
   $(\sqrt{\mu_i}B+B^2)\Lambda_i/\mu_i\lesssim B^2$.
   This verifies the allowance for both density choices in (4.7).
3. I, (5.3)–(5.6) follow by differencing the smooth functions of
   $(s_i,Y_i)$ through the projection step. Two scaled spatial
   derivatives of every partial product are bounded by expansion in
   the norm $\sum_{|\beta|\le2}\mu_i^{-|\beta|}
   \|\partial^\beta\cdot\|_\infty/\beta!$. One factor $q_i$ remains
   in $L^2$. Zero or two derivatives suffice for the high coefficient
   tail, even with no support restriction on a coefficient increment.
4. The first average uses I, (6.10)–(6.19) on all of $K$.
   For $v=s_l(y)$ its volume Jacobian satisfies
   $J_*^2=1+a_v^2 H_v(\Delta,\Delta)/(1+\Delta(U_v))^2$,
   $\Delta=q(y')-v$. This follows by the rank-one determinant for
   the tangent projection and the remaining normal square.
   The signed contraction gives $|J_*-1|\lesssim|\Delta|^2$.
   The quotient corrects the mean exactly. The kernel and its
   simultaneous commutator both annihilate constants, and the input
   times remain strictly inside $K$, including at $ah=1$.
   At each displacement subtract the field value at $y$.
   The field difference costs $D_l$ by (4.7), the source difference
   integrated at fixed displacement costs $x_KD_l$ by (4.12).
   The three commutator charges have integrals at most $x_K,x_K,x_K/8$.
   Restoring the first slot adds $O(B^2D_l)$ by (6.19).
   These are the bounds used in $\mathcal E_S(G_l)\lesssim D_l$.
   The time continuity used for a general input follows from I,
   (3.2) and its proof, by integrating the energy current first on
   shrinking balls and then exhausting space.

## New comparison and checks

The second convolution has neither compact support nor zero mean in
graph volume. In the projected variation I, (6.6) the two normal
terms have independent small factors. The differentiated frame normal
pairs with the height remainder. In the frame difference at the
endpoints the fixed tangent projection kills its base normal.
The Gram difference (6.9) is quadratic. With $D=1+|y'-y|/r$ these
terms cost $C D^2 b_r^2$ before division by $r$, where
$b_r=\sqrt r(B(t)+B(t'))+\sqrt{x_{[t,t']_*}}$. The cap seminorms
have polynomial cost at every fixed Schwartz order. The two temporal
faces contribute **minus** upper-minus-lower with input density
$\varrho e_c^0$. Extending the entire actual field past them would
require an estimate not supplied by the hypotheses. Only the frozen
homogeneous integral is extended. Each missing face tail is bounded
in $L^2_x$ by $C_Nm^C A_U(1+|t-t_f|/r)^{-N}$.

For an independent density check let $\phi_*$ be a backward test
for $M^\delta\partial_\delta$ with constant $M^\delta$.
Integrating the variable equation gives
$$
 \left[\int\phi_*^T(M^0 Z+R^0)\,dx\right]_{t_1}^{t_2}
  =\int_{t_1}^{t_2}\!\int
  \big(\phi_*^T\mathcal H+(\partial_\delta\phi_*)^T R^\delta\big)\,dx\,dt .
$$
The adjoint equation gives
$(\partial_t\phi_*)^T=-(\partial_k\phi_*)^T M^k(M^0)^{-1}$.
Substitution verifies both endpoint signs and the spatial divergence
in `pr:time`. This test works also with the time order reversed.

The new unsigned recovery freezes directly at $(t,x)$ using
$\delta_r(t)=\sqrt r B(t)+\sqrt{x_{K\cap[t-r,t+r]}}$.
The decisive estimate to reproduce is `pr:matrix` in spatial $L^2$.
At every intermediate displacement $s$ and after convolution at
scale $r$, a coefficient change costs
$C(1+|x-x'|/r)b_r(t,s)$. Positive translation majorants absorb the
spatial factor. Against the low subtraction $w^0$ the two zero
means supply a spatial difference of size $r\|\partial_xw^0\|_2$.
The projected derivative with constant coefficient vanishes.
Its variable part integrated in time is bounded by
$C D_l r^{-1}\int_{W_t} b_r(t,s)\,ds\lesssim D_l\delta_r(t)$.
The derivative-free outside product costs
$(rD_l)(r^{-1/2}B(t))$. The new low trace bound follows by integration
by parts on $q(x')-q(x)$ using the half moment of the differentiated
kernel in $L^1$ and of the kernel in $L^{3/2}$. Thus
$\int_S\delta_r^2\lesssim r x_K$ is sufficient and no minimizing
time or changed interval is required. The resulting unsigned
observation error is $CaD_l^2 x_K$, uniform without cap constants.

On the closed input space each of the two lines is preserved by the
frame group, because the null trace and mixed curl vanish on
$e^T\zeta_\epsilon$. The coordinate projection and the conjugated
inverse therefore commute there. A second angular bump would change
the recovered quantity. For general inputs the annular spatially
transverse part has integrated square at most $Cr A_U^2$ by multiplying
the uniform energy bound and the curl bound. After $\sqrt a$ times
inverse differentiation on the **second** coordinate slot, the
$L^2_x$ kernel costs $Ca$. Thus the integrated error square is
$m^C a D_l^2$. Taking the cube supremum inside this bound is legitimate.
Summing the errors over cubes directly would need another argument.

## Sign tests and open interface

At $q=0$, $u=x^1-t$, $L'=L=\partial_t+\partial_1$ and $n=b=1$.
The positive transform of the chord evaluates at $(-1,1,0,0)$ for
the positive sign and at its negative for the conjugate wave.
A stationary annular transverse spatial field on this plane has zero
mixed curl and divergence but spatial curl comparable to $a$ times
its norm. Omitting spatial curl would invalidate the annular return.

Take $p=(0,1/\sqrt3,0,0)$ so $\ell=(0,1/2,0,0)$ and put
$F=\delta u+\kappa u^2/2$, $y_1=\delta+\kappa u$ small, $\kappa\ne0$.
The metric block has entries $-1+y_1^2,-y_1/2-y_1^2,1+y_1+y_1^2$.
Its determinant is $-(1+y_1/2)^2$, so $\varrho=1+y_1/2$.
Here $Hdu=(1,1,0,0)/\varrho$, $b=\sqrt{1+y_1+y_1^2}$ and
$\Theta=a_q\kappa\,du^{\otimes2}$ has trace zero. The roots at
$\xi=(1,0,0)$ have time components $-1$ and
$(1-y_1^2)/(1+y_1+y_1^2)$. Exact rational arithmetic on $y_1=i/100$,
$-25\le i\le25$, checked the determinant, raised covector, both
null and mixed eigenvalue equations and decomposition (closed input
pairs $(3,4),(0,1),(0,0),(1,0)$ at each slope). This is a local
jet check. There is no finite-energy claim for this example.

No unsupported estimate remained in the assigned part on this author
pass. A fresh review of the frozen section is pending. In particular
check `pr:local-kernel` through `pr:matrix` for the new freezing
argument and the output ordering in the signed conclusion.
The next implication belongs to §5. After the lower observation,
source losses and the exceptional interval count one needs the
persistent lower mass $L^s_{l,\gamma}\gtrsim m^{-C}/(a\nu)$ at
every surviving witness. The relative velocity strip, long wave
construction and physical completion are separate. Structural checks
on the section found balanced environments, braces and math shifts,
and no unresolved references to the other existing sections.
Full project checks are with the coordinator.

## Raw input versions

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Question](M0.G-16-audit.md) | Task 1 | 66B4CD70D3DC |
| [Target](M0.G-05-optics.md) | §§1–3 through signed recovery | 2BF796B1A8E4 |
| [Earlier checks](M0.G-06-optics.md) | §2 | 142E215376AA |
| [Lower calculation](M0.G-14g-lower.md) | §§1–2 | 0E3BB834639A |
| [Projected chords](M0.D-137c-patches.md) | §3, (3) | B4D8D2C6C4D0 |
| [Normalized chart](../notes/notation.md) | Plane and spatial blocks | F19C3033D2F3 |
| [KRS conventions](../../notes/notation.md) | Frames, signs and measures | CC6E497A2751 |
| [Shared macros](../../tex/krs.sty) | Frame and statement environments | 96D39B73944D |
| [I](../publication/main.tex) | 27 December 2026 article and order | 49AAF1492E3A |
| [I geometry](../publication/sections/geometry.tex) | §§2.1–2.3, (2.2)–(2.16) | 13622645D624 |
| [I energy](../publication/sections/energy.tex) | §3.1, (3.2) and proof | 64824FCC7B06 |
| [I sources](../publication/sections/sources.tex) | §§4.1–4.3, (4.1)–(4.12) | F56409F9D2C0 |
| [I reconstruction](../publication/sections/reconstruction.tex) | §5.1, (5.3)–(5.6) | 49DC7541BDA3 |
| [I propagation](../publication/sections/propagation.tex) | §§6.1–6.3, (6.4)–(6.19) | 45392886B548 |
| [I recovery](../publication/sections/transfer.tex) | §§11.2, 11.4, (11.7)–(11.11), (11.19)–(11.22) | 81FD964BEF0F |
| [I offline 18](../review/2026-12-27-publication-18.html) | Printed equation numbers | F2B72932F2A1 |
| [Companion inputs](../endpoint/sections/inputs.tex) | §2 at time of writing | 0CCCDFEEE2F2 |
| [Companion grid](../endpoint/sections/grid.tex) | §3 at time of writing | 0B536DF14BE8 |
