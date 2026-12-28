# D65 · Comparison on an open region

25 December 2026 · [Question](D65.md) · [Section 49](../review/D65.pdf#page=641) · [Source](../tex/interior.tex) · [Next step](D66.md)

## Result and scope

The direct estimate [(48.46)](../review/D64.pdf#page=640)
holds under the stated inputs from §§45 and 48. For the
final comparison it admits a stronger form. Fix one plane
$|p|\le A_1$, $Q(p)\ge q_1>0$, and global perturbation
pairs $G[t]$ weakly continuous in $\mathcal H^{7/3}$,
strongly continuous at each lower order. Take
$E=\sup\|dG\|_{H^{4/3}}\le d_0$ with $K_*d_0<c_0/2$ and
room for the common timelike slope ball. There is no
smallness assumption on the height in $L^2$.

Put $t_s=a+\iota s$, $\iota=\pm1$, $0\le s\le d\le\tau\le1$,
$X_s=G[t_s]$, $O_s=B(x_*,\rho-s)$ for $\rho>d$.
Use the physical density $dt\,dx$ and sum of the two global
restriction norms with weight
$\Lambda_\tau(\xi)=(\tau^{-2}+|\xi|^2)^{1/2}$.
For $0\le b\le1$ and $Y\in\mathcal U_{7/3}^p$,
[Theorem 49.1](../review/D65.pdf#page=641) gives
$$
\begin{aligned}
 \sup_{s\le d}\|X_s-\mathcal P^p_{\iota s}Y\|_{\mathcal H_\tau^b(O_s)}
 &\lesssim_b \|X_0-Y\|_{\mathcal H_\tau^b(O_0)}\\
 &\quad+\int_0^d\|R_s\|_{H_\tau^{b-1}(O_s)}\,ds .
\end{aligned}
$$
Only the divergence equation with source $R$ on the open
tube is used. Under the original hypotheses take $d=|t|$,
$\rho=2+d$, $Y=X_0$. The entire $E d^{7/3-b}$ term drops out.
Zero source gives agreement on $B_{2-|t|}$ from $a=0$, even
on $B_{4-|t|}$ if the equation holds on $B_4$.

## Physical calculation and fixed cutoffs

Write $P=(v,z)=p+dG$, $A=1+|z|^2$, $Q=A-v^2$,
$M=v/\sqrt Q$, $j=z/\sqrt Q$. The physical current is
$(-M,j)$. Its time component in the chart is $-M/\det D_p$
by [(48.4)](../review/D65.pdf#page=614). The shift at the
plane is $p_0 p_{\rm sp}/(1+|p_{\rm sp}|^2)$. For the difference
from a constructed restart in physical time, let
$Z=(\delta M,\delta z)$ and $F^i=(\delta j_i,\mathbf e_i\delta v)$.
Then [(49.6)](../review/D65.pdf#page=643) reads
$$
 d_s Z=\iota\partial_i F^i\,ds-\iota eR_s\,d\mu(s),
 \qquad
 \delta v=\frac{Z_0+\bar C^{0i}Z_i}{-\bar C^{00}} .
$$
Here $e=(1,0,0)$, $C=D\mathcal J=Q^{-1/2}\mathbf g^{-1}$ and
the bar averages along the actual slope segment.
The source may have any finite atomless time measure $\mu$
and must represent the entire distribution as in
[(49.3)](../review/D65.pdf#page=642). Take $\mu=ds$ in the
original question. The traces fix the constants of integration.

The spatial composition bound [(45.5)](../review/D65.pdf#page=540)
applies to the smooth functions of the two small perturbations.
In [(49.9)](../review/D65.pdf#page=644), the nonconstant part
even in $H^{7/6}$ multiplies all $H_\tau^\alpha$,
$|\alpha|\le1$. At order one use $L^{9/4}L^{18}$ for
the two spatial factors with derivative on the coefficient.
Approximation of coefficients respects the kernel of restriction
to any open set. The negative orders therefore cost no extension
constant depending on a collar.

A cutoff applied directly to the divergence creates
$-(\partial_i\eta)F^i$. Estimating this by $E$ at the wrong
order loses the summable time power. With $H=d$,
$A_k=\sup\|\eta_k Z\|_{H_\tau^b}$, use cutoffs equal to one
on $B_2,B_3$ and supported in $B_{5/2},B_{7/2}$, then
$\eta_2=1$. For $k=0,1$ the sharp spatial **output** split
at $c/H$ yields
$$
 A_k\lesssim c A_k+H A_{k+1}
          + H^{-1}\mathcal R_b + c^{-4/3}E H^{4/3-b}.
$$
Here $\mathcal R_b$ is the total source norm on $B_4$.
Only the main divergence costs $c/H$ on the low output.
On the high output $\tau^{-1}\le|\xi|/c$ even below one.
Absorb at fixed $c$ and iterate. The last term from the
cutoffs costs $H^2\tau^{-b}E$. Use one more integration
for the height and the momentum at order $b-1$, then invert
at the terminal time. This gives
[(49.13)](../review/D65.pdf#page=646), including $\tau=H$.

## The variation formula

On a partition cell $D=[r,r+h]$ of an arbitrary relatively
open tube $\mathscr O$, put $U_D=\bigcap_{s\in D} O_s$. This
intersection is open by compactness in time. Let $J_D$ be the
actual right pair minus the prediction from the left pair.
By [(48.2)](../review/D65.pdf#page=613) the restarted slope
has a time derivative in $H^{1/3}$ bounded by $CE$. Its
increments in $H^1$ thus cost $CEh^{1/3}$. With the $H^1$
modulus of the actual slope this gives
[(49.15)](../review/D65.pdf#page=647) globally on each step.
The flux integral has $L^2$ size $o(h)$. The height difference
has $H^1$ size $o(h)$. Neither requires any exterior equation.

Invert the momentum on the right face only. In the multiplier
norm one can replace the terminal reciprocal secant by
$\lambda_s=Q(P_s)^{3/2}/A(P_s)$ throughout the cell, by
interpolating the $H^1$ difference with the $H^{4/3}$ bound.
Thus in $\mathcal H_\tau^b(U_D)$ at fixed $\tau$,
$$
 J_D=\left(0,-\iota\int_D\lambda_s R_s\,d\mu(s)\right)
       +o(1)\big(h+\mathcal R_b(D)\big)
$$
with a modulus uniform over the cells of this path.
In particular [(49.19)](../review/D65.pdf#page=649) gives
$$
 \lim_{|\pi|\to0}\sum_{D\in\pi}\|J_D\|_{\mathcal H_\tau^b(U_D)}
   =\int_0^d\|\lambda_s R_s\|_{H_\tau^{b-1}(O_s)}\,d\mu(s).
$$
For the lower bound use first finitely many normalized
compactly supported tests present throughout a cell. Cell
averages converge in $L^1(d\mu)$ by continuous approximation.
Take the countable supremum only afterwards. This also works
for nonnested sections.

The [converse](../review/D65.pdf#page=650) starts from bounded
sums on one refining sequence without a source hypothesis.
A weak limit of the discrete masses controls the increments
of $M$ minus the integrated spatial divergence on each cylinder.
Continuity removes atoms. The [Hilbert space argument](../review/D65.pdf#page=651)
recovers compatible densities on rational cylinders with a uniform
bound, giving a measure representation on the open tube.
The [Cantor velocity](../review/D65.pdf#page=652) shows the failure
of replacing distributional divergence by its almost everywhere
classical value even far from contact.

## Propagation, tests and review

[Transport](../review/D65.pdf#page=653) uses
[(48.9)](../review/D65.pdf#page=617) and
[(48.34)](../review/D65.pdf#page=633) once per error to the
same terminal slice. Iterating a constant larger than one at
every node would not close. The bases for all interpolating
data fit the right ball by speed one, independently of radius.

[Theorem 49.2](../review/D65.pdf#page=654) uses, for each start
$s$, the causal bases of observations for the unforced solution
from $X_s$. Openness uses the [strict displacement](../review/D65.pdf#page=626)
on each constructed graph, keeping the final time fixed.
For compact observations every segment of jump data has bases
in $U_D$ for sufficiently fine partitions by
[(49.28)](../review/D65.pdf#page=656). The mixed bounds use the
[extension argument](../review/D65.pdf#page=634) simultaneously
for this compact set and [(48.43)](../review/D65.pdf#page=638)
on the remaining observation interval. The scale inequalities
use its length $k\le h\le\tau$. A changed initial pair requires
the [additional segment condition](../review/D65.pdf#page=659).

For exact agreement [Corollary 49.3](../review/D65.pdf#page=660)
uses just one prescribed constructed past, even at another plane.
Its compact family fits in a relative neighborhood of the
equation. Apply the ball theorem on each sufficiently short
step and [Theorem 48.2](../review/D65.pdf#page=622) on the
intermediate closed bases. This argument has no smooth
approximation hypothesis on the competitor.

The [scaling tests](../review/D65.pdf#page=661) show that
the source order $b-1$ and the two mixed time gains
$1/20,3/56$ are sharp uniformly in scale. The
[switched bump](../review/D65.pdf#page=662) uses
[Proposition 47.2](../review/D65.pdf#page=590) to test any
open omission in the causal past of a plane. This does not
establish minimality for an individual restarted family or
sharpness of $7/3$ for local well-posedness.

After independent derivation we compared with
[D21d §§2–5](D21-restart.md). The local restart and transport
agree. Keeping the divergence until the terminal inversion
covers both endpoints, general moving sets and time measures.
Separate derivations tested the nested cutoffs and the source
argument. A referee required the full time distribution.
Two further reviews of the written section checked the converse,
causal quantifiers, mixed norms and support test. We made
the time measure explicit and compared path velocities at
matched parameters. No new estimate from a paper was imported.
The arithmetic suite adds 280 oriented jet and frequency cases
plus exponent checks. The full argument awaits human review.

[D66](D66.md) starts at [(49.36)](../review/D65.pdf#page=663).
An arbitrary local competitor still needs a small extension
at each strict center. The local proof by itself supplies no
global construction for general data or forced equation.
