# D36 · Sharpness for exact waves

23 December 2026 · [Question](D36.md) · [PDF](../review/D36.pdf#page=77) · [Reader](../review/D36.html#sec:exactwaves) · [TeX](../review/D36.tex) · [Next](D37.md)

## Result under (2.6)

[Theorem 20.1](../review/D36.pdf#page=77) proves
[(19.15)](../review/D36.pdf#page=76) for each smooth exact
graph of [§2](../review/D36.pdf#page=4). Fix the plane bounds
and a nonzero smooth compactly supported annular spatial
symbol $Q_{\rm out}$, possibly complex. Use normalized
harmonic coordinates, $r=1/\lambda$, $K\subset I$ closed
of positive length $\tau$, and a finite positive Borel
measure $\mu$ supported on $K$. For smooth real solutions
$\square_{\mathbf g} z=0$ on $I$ of finite gradient energy,
write
$$
 \mathfrak A_p(\mu)=\sup_z
 \frac{\left\|\|Q_\lambda dz(t)\|_\infty\right\|_{L^{4,p}(\mu)}}
      {\sup_K\|dz(t)\|_2}
$$
over positive denominators. The norms use $dx$ and
the distribution convention of [§9.1](../review/D36.pdf#page=27).
The index $p=4$ changes the ordinary $L^4$ norm by $4^{-1/4}$.
We obtain
$$
\begin{aligned}
 \mathfrak A_4(\mu)&\simeq_Q\mathfrak A_2(\mu)
            \simeq_Q\lambda m_r(\mu)^{1/4},\\
 \mathfrak A_p(\mathbf1_K\,dt)&\simeq_Q W_\lambda(\tau)
            (1+\log^+(\lambda\tau))^{1/p-1/2},
               \qquad 1\le p\le2 .
\end{aligned}
$$
All constants and smallness thresholds are uniform in
the scale, graph within these hypotheses, higher smooth
norms, intervals and index in the indicated range.
A single real solution works for all $p$ in the second
line, including the grid bound (20.15) for all origins.
For other measures (20.3) is an upper bound when $p<2$.
No matching claim for that whole class is made there.

## From the smooth system to the window test

[Section 20.1](../review/D36.pdf#page=78) rechecks the
construction in [D10d §2](D10-sharpness.md).
For $H=H_q$, the spatial block in the symmetrizer is
$(H^{ij})$. In lapse and shift notation this is
$g^{ij}-n^{-2}\beta^i\beta^j$. Its positivity here uses
the normalized small perturbation. Multiplying the system
in (20.4) by $S$ gives
$$
 SA^i=\begin{pmatrix}2H^{0i}&H^{ij}\\ H^{ki}&0\end{pmatrix}.
$$
The factor two and the positive off-diagonal entries follow
by solving for $\partial_t^2 z$ with $H^{00}<0$.

For the regularized equation (20.5) use self-adjoint $J_R$
on both sides of $A^i\partial_i$. Differentiating the energy
of a spatial derivative $w$, the leading product contains
$J_R(Sw)=S J_Rw+[J_R,S]w$. The first kernel moment pays for
the derivative on $J_Rw$. The residual in the exact system
has two terms, with $J_R-1$ respectively outside and inside
the coefficient. The uniform $C_I H^2$ bound makes both
$O_q(R^{-1})$ in $C_I L^2$. The potential recovers the
spatial components from the lower rows **in the limit**.
No preservation of the gradient constraint by the
regularized evolution is required. All fixed-order bounds
here may depend on the chosen smooth graph. The quantitative
constant is supplied separately by [Proposition 12.1](../review/D36.pdf#page=37)
in either time direction. Its slice mass uses
$S[dz]\big(T,e_0\big)\,d\mu_g$ with
$T=n^{-1}(\partial_t-\beta^i\partial_i)$ and
$dV_{\mathbf g}=n\,dt\,d\mu_g=\varrho\,dt\,dx$.

For [§20.2](../review/D36.pdf#page=79) take the real
part of $k_Q(-x)$ if nonzero, otherwise its imaginary
part, and normalize. The corresponding component at zero
of the projected test is its original nonzero $L^2$ norm.
Center its dilation at the observation position at $s$.
This lets [D10d §1](D10-sharpness.md) work on any fixed
curve of Lipschitz constant at most two. Harmonicity removes
all coefficient derivatives from (20.6). The integrated
source on the intersected window costs $C_Q(2c+c^2)$
and the error after projection costs $C_Q c\lambda$.
Moving the observation by at most $2cr$ has the same cost.
The closed subwindow argument includes repeated endpoints,
atoms and observations on a time face. Zero measure gives
zero on both sides. For $d\mu=\mathbf1_Ddt$ the exact
cost for $p=2,4$ is
$\lambda\sup_s|D\cap[s,s+r]|^{1/4}$, including disconnected
sets. The energy is still measured on all of $K$.

## Projected packets and exact data

[Section 20.3](../review/D36.pdf#page=80) uses (4.1),
(2.7), (8.8) and (8.11). For the flat check of
[D10d §3](D10-sharpness.md) the half-wave phase is
$x\cdot\xi-\sigma(t-t_*)|\xi|$, and the amplitudes in
the time and spatial derivatives of (4.2) have equal
modulus $a=|\xi|/\lambda$ in Euclidean norm. This gives
$2\|a g_\gamma\|_2^2$ for the squared gradient norm.
D10d instead includes $1/(\sqrt2|\xi|)$ in the wave
amplitude for unit gradient energy. Both give size
$\lambda\sqrt\gamma$ in the projected velocity along the
central ray. The scale follows from
$d\xi=\lambda^2a\,da\,d\omega$ and angular length
comparable to $\gamma$.

On the graph the multiplier cannot be pulled through the
phase as an identity. By the full spatial convolution in
(20.8), $i\sigma\partial_t$ contributes
$-\sigma\Phi_t/\lambda=a+O_Q(\varepsilon+\delta)$ and
the phase increment differs from $-y\cdot\xi/\lambda$ by
$O_Q((\varepsilon+\delta)|y|)$. This uses both
$C_{{\rm ph},\sigma}\,dh_c$ and $h_c\,d C_{{\rm ph},\sigma}$.
The packet error is proportional to
$\|g_\gamma\|_1\simeq_Q\lambda\sqrt\gamma$.
An absolute $O_Q((\varepsilon+\delta)\lambda)$ error
would lose $\gamma^{-1/2}$. The output symbol phase is
removed on the input sector for either sign. The curve
is defined by the transport of the corrected label. It
need not be null. No propagation across slab boundaries
is needed.

In [§20.4](../review/D36.pdf#page=81), choose $t_0=\min K$
to modulate all sectors but keep the one optical initial
slice $t_*$ on $I$ for the phases and exact Cauchy data.
With $M_c=2^{\lfloor2j/3\rfloor}$, the transverse radii
are at most $C_Q\max(r,\sqrt{r\tau})\lesssim_Q M_c^{-1}$.
After removing $e^{ix\cdot\xi}$ at $t_*$, (4.5), (6.1)
and (6.3) express the remaining factors by smooth functions
of $v$, $h_c$ and the label. For the time row also use
$\partial_tY_{\rm sp}=\partial_xY_0$ and differentiate the
Hamiltonian equation. Bounds on all fixed derivatives
follow from (5.4) on the fixed smooth graph. The compactly
supported smooth modulated bumps therefore give Schwartz
data by frequency integration by parts. No uniform estimate
on their Schwartz seminorms is used.

The chosen unit input has both a trace bound (4.3) and
the full wave error [(7.5)](../review/D36.pdf#page=21).
Matching the two scalar data at $t_*$ gives exactly zero
trace for $d(z-\psi_f)$, including when $t_*$ lies outside
$K$. Its curl vanishes. Use (12.1) on $I$, then
[(19.2)](../review/D36.pdf#page=73) on $K$. This is the
only use of a spacetime estimate for the correction.

## Why the Lorentz estimate enters

In [§20.5](../review/D36.pdf#page=82) the time intervals
$J_i$ are nested and the integration intervals in the
level variable are disjoint. The two exact integrals are
$$
 \int_{\ell_i/4}^{\ell_i/2}a\,da
       =\frac{3}{32}\ell_i^2,\qquad
 \int_{\ell_i/8}^{\ell_i/4}a^{p-1}\,da
       =\frac{4^{-p}-8^{-p}}{p}\ell_i^p
       \ge\frac{3}{128}\ell_i^p .
$$
For the second inequality scale to $[1/8,1/4]$ and use
$x^{p-1}\ge x$. Thus (20.13) gives
$\sum_i h_i\le\sum_i\sqrt{h_i}\lesssim_Q\delta^2 N_0$.
The choice of $\delta$ is independent of $p$ and $N_0$.
Fix the symbol, sector and radial cutoff before imposing
the smallness thresholds for (19.1) and the phase estimates.

Trying to bound the lost fractions by the ordinary
fourth power gives
$$
 \sum_i h_i\lesssim_Q
    N_0^2 W^{-4}\|D\|_4^4\lesssim_Q\delta^4 N_0^2 ,
$$
by integration on disjoint levels. This bound need not
be smaller than $N_0/4$. To see the obstruction take
$D_*=\max_i\ell_i\mathbf1_{J_i}$
as in the draft. It makes every $h_i=1$ even though
$\|D_*\|_4\lesssim W N_0^{-1/4}$. The test concerns a
norm inequality after the signs have been chosen. It
does not preclude a different proof correcting each
sector separately.

The signs are chosen by summing successful **fractions**
of the windows. One choice works before $p$ is specified.
For a complex multiplier $Q_\lambda\Re z$ can differ from
$\Re(Q_\lambda z)$. Use linearity on $z_1+iz_2$ and choose
one real component by the sum of the retained fractions.
This gives $\sum_i g_i\ge N_0/8$ and
$\sum_i g_i^{p/4}\ge\sum_i g_i$. For $\tau<r$ the same
proof has $N_0=1$, $d_0=\tau$. In (20.15) the lower bound
uses only that each cell contributes at most $\min(\tau,r)$
to a time level set. Hence the same real wave works for
all grid origins. In the reverse direction the sampled
measure has $1\le m_r\le3$ and mass at most $2+\lambda\tau$.

## Review and scope

Independent derivations checked the linear system and
window test, and the sector calculation and level sums,
respectively. A fresh adversarial pass found no unsupported
step in Theorem 20.1 or the grid conclusion given §§1–19.
The [arithmetic checks](../tools/check.py) test positivity
of the symmetrizer for 27 slopes and the signs and symmetry
of the 54 resulting spatial matrices. They also test 30
scale endpoints, 2,401 level counts and selection of a real
wave with complex output.
Human review of the argument is pending.

These bounds concern the linear scalar equation on the
given graph. The next calculation [D37](D37.md) starts
the estimates for (1.7). With $w_{ab}=\Theta(e_a,e_b)$
the first target is
$$
 \|w(t_0)\|_{H^\sigma}+
 \sup_J(\|q\|_2+\|w\|_2)\lesssim\|q(t_0)\|_{H^{1+\sigma}},
 \qquad 1/3\le\sigma\le7/8 .
$$
The well-posedness theorem and sharpness of its regularity
threshold remain separate questions.
