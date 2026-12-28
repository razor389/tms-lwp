# D35 · Spacetime estimates for one-forms

23 December 2026 · [Question](D35.md) · [PDF](../review/D35.pdf#page=73) · [Reader](../review/D35.html#sec:oneforms) · [TeX](../review/D35.tex) · [Next](D36.md)

## Result and hypotheses

[Theorem 19.1](../review/D35.pdf#page=73) gives the grid
bound of [D10a](D10-oneforms.md) and preserves the scalar
Lorentz exponent. In the normalized harmonic coordinates of
[§2](../review/D35.pdf#page=4), fix the plane bounds and
a smooth compactly supported annular symbol $Q_{\rm out}$.
The same spatial multiplier acts on each coordinate entry
of the output. Assume a smooth exact graph on a compact
interval $I$ of positive length, $q=dF\in C_I H^\infty$,
$\lambda=2^j\ge2$, $r=1/\lambda$ and (2.6). For every
closed interval $K\subset I$ of positive length, every
form of [Proposition 12.1](../review/D35.pdf#page=37)
on $K$ and every finite positive Borel measure $\mu$
supported on $K$,
$$
 \left\|\|Q_\lambda G(t)\|_\infty\right\|_{L^{4,2}(\mu)}
 \lesssim_Q\lambda m_r(\mu)^{1/4}
   \left(\sup_K\|G(t)\|_2+
          \|\mathcal LG\|_{L^1_KL^2_x}\right).
$$
Here $m_r(\mu)=\sup_s\mu([s,s+r])$. The constants are
uniform in the graph within these bounds, the higher norms,
scale, intervals, measure and grid origin. Positive component
norms use $dx$. The source uses $dt$ throughout $K$.
By (12.1) one may replace the supremum by the norm of
any one trace up to a uniform factor. For $d\mu=\mathbf1_Ddt$
we get the cost $\lambda\min(|D|,r)^{1/4}=W_\lambda(|D|)$,
or the smaller cost using the maximum local mass.

This proof uses the spatial recovery of §§15–17. The
alternative comparison listed in the [D24 dependency audit](D24-audit.md)
is unnecessary here. The result concerns a given graph
and coordinate output. Neither propagation of the graph norms
from data nor the separate estimates for projected frame
components follow just by changing notation.

## Residual and uniform constants

Start with [§18](../review/D35.pdf#page=68) and use either
closed half of $J$, $r\le c_*|J|$. The one-sided chord
kernels have locally uniform compact support away from
both input faces at fixed $r$. The mass denominator is
at least $1/2$. This gives the local $C^1$ assertion even
at the midpoint, separately for each sign. Both signed
scalar inputs are integrable after the annular cutoff.
The smoothness in [§7](../review/D35.pdf#page=21) justifies
two derivatives up to the faces. The $L^2$ trace bounds
come from (14.1) and (4.3), with the difference estimated
by (18.13).

For $R_*=G_*-d\psi_f$, $Y=e_0$ and
$(f_R,\Omega_R)=\mathcal L R_*$, one has
$$
 (f_R,\Omega_R)=
    (\mathbf D^\alpha(G_*)_\alpha-\square_{\mathbf g}\psi_f,dG_*).
$$
On a real residual the oriented mass difference from $s$
to $t$ is the integral of
$$
 -f_R R_*(Y)-R_*^\alpha(\Omega_R)_{\alpha\beta}Y^\beta
         -\tfrac12 S[R_*]^{\alpha\beta}{}^{(Y)}\pi_{\alpha\beta}
$$
against $\varrho\,dt\,dx=n\,dt\,d\mu_g$, by (12.2)–(12.4)
and the tail argument of §12. The mass density satisfies
$\varrho\mathfrak j^0\,dx=S[R_*]\big(T,Y\big)\,d\mu_g$ with
$T=n^{-1}(\partial_t-\beta^i\partial_i)$. Sum real currents
for complex data. Use the full unprojected (18.12) and the
fixed profile estimate (14.1) for (19.3). The factor
$e^{C\mathcal I(J')}$ is bounded by $e^C$ in either direction.
Adding the source term gives [(18.14)](../review/D35.pdf#page=72).
No spacetime estimate for one-forms enters this calculation.

Fixing the band ahead of the smallness is essential to this
argument. For instance [D34, (12)–(14)](../review/D34-tests.pdf#page=5)
test simultaneous matching at a fixed nonzero perturbation
size $a$ and then a fixed sufficiently small $r$. As $a_0$
tends to zero at fixed $A_0$, the matching input norm grows
like $a^2r^{-1}(1+\log(b_1r/a_0))^{1/2}$ in the indicated
range. In D35 the band is chosen once, followed by the
smallness in §18.3. The first constant of (18.14) has no
band loss, including the curl contribution.

## The failed exchange and its repair

The first invalid inference would be to use (17.9) and
exchange its fourth mean with the Lorentz sequence norm,
$$
 \left\|\left(\left(\int |v_k(b)|^4\,d\nu(b)
                   \right)^{1/4}\right)_k\right\|_{\ell^{4,2}}
 \ \lesssim\
 \left(\int\|v(b)\|_{\ell^{4,2}}^4\,d\nu(b)\right)^{1/4}.
$$
This fails for probability measures. The blocks in
[§19.3](../review/D35.pdf#page=75) give order $M^{1/4}$
on the left and a constant on the right. Smooth bumps on
disjoint strips of equal width give the same orders.
The analogous fourth power sum over time pieces fails
for continuous functions supported on cell interiors.
These are tests of the norm inequalities alone.

There is a stronger test. On a fixed unit cube in nine
variables with center $a_*$ consider the implication
$$
 \sup_{|\alpha|\le m}\sup_a
    \|(\partial_a^\alpha F_k(a))_k\|_{\ell^{4,2}}\le1
 \quad\Longrightarrow\quad
 \|(\sup_a|F_k(a)-F_k(a_*)|)_k\|_{\ell^{4,2}}\lesssim1 .
$$
Take $M\simeq n^9$ disjoint balls of radius $1/n$ away
from $a_*$, with centers $a_i$. On a block $B_i$ of
$16^i$ indices set
$$
 F_k(a)=c_m n^{-m}2^{-i}\varphi(n(a-a_i)),\qquad k\in B_i ,
$$
where $\varphi$ is smooth, supported inside the unit ball,
and has maximum modulus one at zero. At fixed $a$ at most
one block is active. Since its indicator has norm $2^i/\sqrt2$,
the premise holds for a sufficiently small fixed $c_m>0$.
Taking a separate peak for each block gives a norm comparable
to $n^{-m}\sqrt M\simeq n^{9/2-m}$. Thus even four derivatives
cannot prove this unrestricted implication uniformly in the
number of cells. This example does not impose the structure
of the graph profiles.

For $m=5$, (19.4)–(19.5) give the exchange of a square
mean and (19.10) costs $\int_0^1 s^{4-9/2}\,ds=2$.
The implication follows with that many derivatives.
In the application, before any parameter evaluation, the
derivatives act on $(\det a)K_a$ in a common box. Their
$C^1$ bounds follow from [§15.4](../review/D35.pdf#page=54).
The mass subtraction is linear and the actual chord is held
fixed. Each derivative form is therefore in the class of
(17.1) by (14.1). No additional graph derivative is taken.
This yields (19.11). The single-scale restriction of (17.8)
bounds the remaining error in $\ell^2$ and gives (19.12).
In particular the determinant is still evaluated after
projection, as required by the [density test](D33-tests.md).

## Absorption and observations

The numerator is measured on pieces of $K$. Every source
mass is divided by the original $E_*=\mathcal E_K(G)>0$.
A cut at a multiple of $\kappa E_*$ strictly between zero
and the total gives a positive length piece even with flat
parts of the cumulative function. Keep $K$ whole for zero
source. Both halves are used. There are at most
$N_*=2(1+\kappa^{-1})$ halves and
$\sum_{J}2\eta_J^p\le2\kappa^{p-1}$ for $p=2,4$.
Cutting against a new local denominator would not give
this count.

For the ordinary grid of [D10a](D10-oneforms.md), use
(17.12)–(17.13), (9.6), (18.12) and (18.14) to obtain
(19.13) with $\mathcal N,\mathfrak S$ in place of the
Lorentz quantities. A short piece costs only the count
and the spatial $L^2$ kernel norm. On a long piece take
the scalar input once per half with a common $t_*$ on $I$.
The $\ell^4$ sum of the maxima over the restricted pieces
is bounded by the sum of their fourth powers before taking
the fourth root. This recovers the coefficient in
[D10c §5](D10-comparison.md) with the partition of
[D10b §2](D10-profiles.md). In general the two coefficients
in the proof are
$$
 b_p=2^{1/p}C\kappa^{1-1/p}
    +N_*^{1/p}\big(C(a_0^2+A_0^{-2})
                  +C_{\rm band}(\varepsilon+\delta)\big).
$$
Use $p=4$ for the ordinary grid and $p=2$ for
[(19.14)](../review/D35.pdf#page=76). In the second case
use (19.7)–(19.9) and (19.12). Counting a union of
superlevel sets keeps all endpoint intersections.
Choose $\kappa$, then $a_0,A_0$, then $\chi$ and finally
$\varepsilon,\delta$. This gives $b_p<1/2$ on the finite
supremum at a fixed graph, scale and grid, before taking a
uniform bound. The second estimate implies the first by
embedding.

For the passage between grid and measure use
[(19.8)](../review/D35.pdf#page=74). Each closed window
meets at most three cells. Repeated point masses at a
shared endpoint retain their multiplicity. This explains
the factor $3^{-1/4}$ even though the source partition
itself is insensitive to values at a face. Restriction to
a disconnected observation set leaves the source on the
entire interval.

## Review and scope

Two independent derivations checked the current and
subdivision, and the Lorentz exchange and block test,
respectively. A fresh referee pass found no unsupported
step in (18.14) or (19.1)–(19.14) given the earlier
sections. The zero denominator case was made explicit.
The larger derivative test above is an auxiliary calculation
on abstract sequences. The [checks](../tools/check.py)
compare level sets with rearrangements, test block growth,
count endpoint multiplicities and integrate 972 source
partitions with rational cuts. Neither the review nor those
checks certify the nonlinear theorem.

The first remaining question in the manuscript is
[(19.15)](../review/D35.pdf#page=76). [D36](D36.md)
asks for the converse on homogeneous waves and a test
of the secondary Lorentz exponent. Graph propagation
[(1.7)](../review/D35.pdf#page=3) remains separate.
