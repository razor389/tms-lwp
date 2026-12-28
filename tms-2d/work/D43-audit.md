# D43 · The equations for the thin averages

24 December 2026 · [Original question](D43.md) · [Section 27](../review/D43.pdf#page=163) · [TeX](../tex/thinforms.tex) · [Next comparison](D44.md)

## What has been proved

[Proposition 27.1](../review/D43.pdf#page=163) proves
[(26.28)](../review/D43.pdf#page=162).
[Proposition 27.2](../review/D43.pdf#page=166) gives a
bound independent of thickness for the absolute energy
integral and the total variation of the mass.
[Proposition 27.3](../review/D43.pdf#page=170) isolates
the source components that can lose a power.
[Proposition 27.4](../review/D43.pdf#page=174) tests the
full equations and stress on compatible data.

Fix a smooth exact graph as in [§21](../review/D43.pdf#page=84)
in normalized harmonic coordinates on $J$. Assume $|p|\le A_1$,
$Q_p\ge q_1>0$, $E=\sup_J\|q\|_{H^{4/3}}\le e_*$,
$0<|J|\le1$, $\mathcal I=\int_J B^2\le1$,
$0<\eta<1/16$ and $E(|\ell_0|+E)\le c\eta$.
For $j\in\mathcal A=\{j\ge1:8\eta r_j\le|J|\}$ take
$r=r_j=2^{-j}$, $d=\eta r$ and the normalized operator
$\mathcal T=\mathcal T_j^\iota$ of [§24.14](../review/D43.pdf#page=131).
Use each closed half with its inward sign, including the
two distinct choices at the common midpoint. All estimates
are uniform in $\sigma\in[1/3,7/8]$, the interval, scale,
thickness and higher norms for fixed profiles, cutoffs and
plane bounds.

Write $V_{ab}=\mathcal T w_{ab}$, $G_b=V_{ab}e^a$ and
$\mathcal E_j^\iota=\sum_b\int S[G_b]\big(T,e_0\big)\,d\mu_g$.
Use $D_j=\mathfrak d(r_j)$ from [(23.1)](../review/D43.pdf#page=104).
The following factors are optimal for uniform bounds under
these hypotheses, including when the amplitude is allowed
to depend on the parameters.

| Quantity on one half | At one radius | Over the eligible radii |
|---|---|---|
| $Z_j^\iota=\sum_b\|\mathcal L G_b\|_{L^1_tL^2_x}$ or $\operatorname{Var}\sqrt{\mathcal E_j^\iota}$ | $\eta^{-1/2}\mathcal I D_j$ | $\max(1,\eta^{\sigma-1/2})\mathcal I H_\sigma$ in $\ell^2$ with weight $\mu_j^\sigma$ |
| $\operatorname{Var}\mathcal E_j^\iota$ | $\mathcal I D_j^2$ | $\mathcal I H_\sigma^2$ in $\ell^1$ with weight $\mu_j^{2\sigma}$ |

The first row keeps the dependence linear in $\mathcal I$.
For example, the second row also bounds the **difference**
of the square roots between two traces by $C\sqrt{\mathcal I}D_j$.
That follows by taking a square root once. Taking square
roots separately on all intervals of an arbitrary partition
would leave the sum of the square roots of their mass changes.

## Derivation and failure of a direct energy bound

With $\mathbf D_{e_c}e_a=e_d A_{ca}^{\,d}$ and $\mathcal P$
the signed trace and antisymmetric difference in $c,a$,
[(27.2)–(27.3)](../review/D43.pdf#page=164) give
$$
 (\mathcal L G_b)_e=
 \mathcal T\mathcal P(A_{ca}^{\,d}w_{db}+A_{cb}^{\,d}w_{ad})
 +\mathcal P([e_c,\mathcal T]w_{ab})
 -\mathcal P(A_{ca}^{\,d}(P)V_{db}).
$$
The trace of the first input slot has the opposite sign
to the adjoint divergence at $R$ by [(14.6)](../review/D43.pdf#page=49).
The center corrects only the one-form slot.
The measure is $dV_{\mathbf g}(R)=\varrho(R)\,ds\,dy=n\,ds\,d\mu_g$ once.
The signed identity uses the full source in [(22.4)](../review/D43.pdf#page=94).
Its estimate uses the subtraction of a constant and fixed
displacements in [(24.32)](../review/D43.pdf#page=131).
Both terms outside the commutator cost $C\mathcal I D_j$.
The commutator uses [(26.14)](../review/D43.pdf#page=154)
before summation. Keeping $I_j I_l$ gives the stated
weights, including $\sigma=1/2$. The support in the input
time is strictly interior, the denominator is bounded below
and all traces are in $L^2_x$. Thus the closed halves
meet [Proposition 12.1](../review/D43.pdf#page=38).

The direct product estimate stops at
$$
 \int |V|\,|\mathcal L G|\,dt\,dx
      \lesssim D_j Z_j^\iota
      \lesssim\eta^{-1/2}\mathcal I D_j^2 .
$$
To recover the missing power, use [(27.7)](../review/D43.pdf#page=166).
In the $r\partial_s K$ term of [(26.12)](../review/D43.pdf#page=153)
put $\xi^+=\sum_{l>j}\xi_l$ as in [(26.7)](../review/D43.pdf#page=151).
At fixed displacement, after differentiating at fixed $P$,
$$
 r^{-1}\|\xi^+\|_2+\|\partial_R\xi^+\|_2+\|\xi^+\|_\infty
     \lesssim\Lambda_j(s)D_j .
$$
This uses two-dimensional Bernstein on the individual inputs
and $\sum_{l>j}b_l\le D_j$. Integrate in $s$ by parts
even above $1/d$. For $\partial_s w$ split at $j$ and
integrate the upper spatial divergence by parts in $y$
before setting $y=x+z$. The differentiated product
$\partial_y(K\xi^+\varrho)$ in $L^2_x$ pairs with
$\partial_s(q-s_j)$ in $L^2_x$. This step controls all
returns to low output. It gives an $L^2_tL^1_x$ bound
$C\sqrt r I_j D_j^2$ for this piece, paired with
$\|V\|_{L^2_tL^\infty_x}\lesssim r^{-1/2} I_j$.
The rest costs $C\mathcal I D_j$ in $L^1_tL^2_x$.
Use the spatial limit in [§12.2](../review/D43.pdf#page=39)
and the deformation bound in [(11.2)](../review/D43.pdf#page=33).

## Component cancellations

Let $f_b=\mathbf D^\alpha G_{b,\alpha}$ and
$\Omega_{ca,b}=dG_b(e_c,e_a)$. The frame trace gives
$f_0=-\sum_i\Omega_{0i,i}+O(B^2|V|)$.
In the differentiated time profile form the one-form
$\zeta=\Xi_c^0 e^c(R)$ and the symmetric tensor
$W_{ab}=w_{ab}(R)-w_{ab}(P)$ in the frame at $R$.
In [(27.12)](../review/D43.pdf#page=170) the leading
part of $r\mathbf D\zeta$ is $\gamma\Theta$, where
$\gamma=(\pi_P\nu_{q(R)})^0$. Its antisymmetrization
vanishes. For $\Omega_{12,b}$ apply exterior differentiation
to $\zeta\wedge(W_{ab}e^a)$ with $b$ fixed. For $f_i$
apply it to $\Xi_c^0 m^{ca}W_{ab}e^b$. The second
calculation leaves the alternating product in
[(27.16)](../review/D43.pdf#page=173).

The delicate term contains the upper part of $w(P)$.
Keep it outside the integral and integrate the signed
factor $\gamma w_{ka}(R)=r e_k^R\Xi_a^0+O(\mathcal W)$
by parts in graph volume. The trace and symmetry ensure
$k$ can be chosen spatial. The full frame has
$|e_k^0|\lesssim\eta$ by [(24.11)](../review/D43.pdf#page=121),
so $r|e_k^R K|\lesssim1$. This gives $C\mathcal I D_j$
for the spatial curl and the spatial-column divergence.
The trace and cyclic identities give the same bound
for $\Omega_{0i,0}$ and $\Omega_{0i,k}-\Omega_{0k,i}$.
No separate optimality assertion for these better components
is needed or made.

## Sharpness and the choice of data

Use [(27.18)](../review/D43.pdf#page=174) on $[-4d,4d]$.
With $M$ large dyadic and $0<\eta M\le c_0\le(\log 2)/16$,
take $\lambda=M/r$ and direction $v=(1,1)/\sqrt2$.
Choose $a$ small **after** $r,M,\eta$. The initial
slope and its flat evolution have support above $2/r$.
The exact slope has low blocks of size $O_{r,M,\eta}(a^2)$
with first derivatives, by [§21.4](../review/D43.pdf#page=88)
and [§25.10](../review/D43.pdf#page=142).
The resulting errors are small in the limits used in
[(27.20)](../review/D43.pdf#page=176). Translation and
Minkowski give convergence over the whole spatial slice.

The ordered mixed term $q^L_{\rm t}q^H_c$ survives.
After multiplying by $r^2/(a^3M)$ the leading entries are
$f_0=-A$ and $\Omega_{0i,k}=v_i v_k A$ up to antisymmetry
and $O_{L^2_X}(M^{-1/2})+o_{a\to0}(1)$, with $X=x/r$.
Here $A=a_0^3(\psi*(gG^2))(X)C^\iota(t)$ and
$C^\iota(t)\ge\cos(6c_0)>0$.
The solved trace row is essential for the sign of $f_0$.
With the original zero initial height the leading coefficient
of $V_{00}+\sum_{i,k}v_i v_k V_{ik}$ is zero.
That test alone cannot give the claimed stress lower bound.

Adding $F(0,x)=-ar g(x/r)$ leaves the leading sources
unchanged. The low pair can now be of order one, but
its derivative in $\lambda s$ costs $C/M$. The leading
current integral in [(27.24)](../review/D43.pdf#page=178)
contains
$$
 \langle\psi*(gG^2),\ \psi*((-\Delta-\partial_v^2)g)\rangle>0 .
$$
This follows from positivity in Fourier space on a common
open set. The derivative of the mass in increasing time
is at least $c a^4 M/r$ on each half almost everywhere.
The mass itself is comparable to $a^2$. Thus both the
source and the variation of the square root cost at least
$c\eta M a^3$, while mass variation costs at least
$c\eta M a^4$. Use $M\simeq1/\eta$ for the growing
weights and keep $M$ large and fixed as $\eta\to0$ to
rule out a vanishing factor for the other weights.
See [(27.25)](../review/D43.pdf#page=179).
The test uses one radius. Signed cancellation across radii
and sharpness of nonlinear regularity remain separate questions.

## Review and next dependency

Three independent AI derivations treated the frame equations,
the component tests and the stress contraction. Three fresh
AI referee passes separately checked the source and energy
estimates, the spatial component identities and the full
sharpness test. All supported the arguments under the
stated local inputs. The final text distinguishes the linear
frequency gap from the low nonlinear error, clarifies the
Hessian identity and records the interior support. No
external estimate was added.

The [finite checks](../tools/check.py) test signed contractions,
both differentiated slots, the alternating product, the
carrier and powers. The [180-page PDF](../review/D43.pdf)
was printed from the [offline reader](../review/D43.html).
The section and subsection starts through §26 match D42.
The 27 new equation locations were checked. Native LaTeX
compilation remains untested. The mathematical argument
still awaits human verification.

[D44](D44.md) begins with [(27.27)](../review/D43.pdf#page=180).
The present estimate controls variation **within** each half.
The mismatch between the two midpoint traces, propagation
of $W_\sigma$ and the nonlinear steps of the manuscript
are still pending.
