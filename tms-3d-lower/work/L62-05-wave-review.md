# L62-05 · Independent review of the comparison waves

28 December 2026

I reviewed [§6](../endpoint/sections/optics.tex) at raw SHA256
`A51524C4FC83BF1A7125743AB658402B7B3353599406F079071F4A0D12651FA0`
and checked its use in [§7](../endpoint/sections/observation.tex) at
`1032D1E4A57DFC4FB8F6F8500FBA739418042E5CFB1B90DD01BEFA91D253174A`.
I took the stated inputs of §§2–5 as hypotheses. For the companion
I used the source of the 27 December 2026 research draft, edition 18,
with the numbering from its master. No research notes or earlier
reviews enter the argument.

**Verdict.** I find Proposition 7 supported under the stated inputs.
The use in §7 supports Proposition 3 and then Proposition 8 under
those inputs. I found no unsupported inference in that scope. The
two places where a stronger reading would fail are the angular
domain of (6.11) and the choice of cap profiles, discussed below.
This review does not independently establish the earlier hypotheses,
the construction of solutions or uniqueness.

| Result | Verdict and decisive check |
|---|---|
| (6.2)–(6.6) | Supported. One launch works for both signs and all cubes, with the strict optical hypotheses at that launch. |
| (6.8)–(6.10), (6.7) | Supported. The displaced pole reduces the cap area cost to $G^2\mathcal V$, uniformly including short time separations. |
| (6.11)–(6.12) | Supported on the enlarged cap with the rescaled partition of §4.1. The time entry requires the high input estimate below. |
| (6.13)–(6.15) | Supported. All rough factors multiply the output, and the small forcing norm is local in space. |
| (6.16)–(6.18), (6.1) | Supported. The signed projection has rank at most one and the paired correction at launch is controlled without a small absolute phase. |
| (7.1), (3.1), (7.2) | Supported. The moving field source is charged once on $S$. The new source and the matched trace are charged once per $I$. |

## Inputs and locators

The last column gives the first twelve uppercase digits of each
raw SHA256. The master and style determine the section, equation
and shared theorem counters. The table includes the strict
dispersion result to mark the limit of its hypotheses.

| Source | Locator or use | SHA256 prefix |
|---|---|---|
| [Endpoint master](../endpoint/main.tex) | Section order and counters | B018873F35A7 |
| [Shared style](../../tex/krs.sty) | Shared lemma and proposition counter, wave operator | 96D39B73944D |
| [Endpoint references](../endpoint/references.tex) | Entry I, companion date | AB6B7164A4AC |
| [Endpoint introduction](../endpoint/sections/introduction.tex) | §1, Theorem 1 numbering and scope | 59F618C7924E |
| [Endpoint inputs](../endpoint/sections/inputs.tex) | (2.1)–(2.4), Proposition 2, (2.6)–(2.8) | 0CCCDFEEE2F2 |
| [Endpoint grid](../endpoint/sections/grid.tex) | Proposition 3, (3.1)–(3.4) and heavy count | 0B536DF14BE8 |
| [Endpoint projections](../endpoint/sections/projections.tex) | §4.1 lines 22–80, Lemma 4 (4.4)–(4.5), Lemma 5 (4.11) | 74CF2294697C |
| [Endpoint currents](../endpoint/sections/currents.tex) | (5.1), Proposition 6, (5.2)–(5.4) | AF6957AACB21 |
| [Endpoint optics](../endpoint/sections/optics.tex) | Proposition 7, (6.1)–(6.18) | A51524C4FC83 |
| [Endpoint observation](../endpoint/sections/observation.tex) | §§7.1–7.2, Proposition 8, (7.1)–(7.2) | 1032D1E4A57D |
| [I master](../publication/main.tex) | 27 December draft and section order | 49AAF1492E3A |
| [I theorem](../publication/sections/theorem.tex) | (1.2), unitary transform and spatial blocks | A8DBA564D826 |
| [I geometry](../publication/sections/geometry.tex) | (2.2)–(2.7), (2.10)–(2.11) | 13622645D624 |
| [I energy](../publication/sections/energy.tex) | §3.1, stress, divergence and speed in (3.1)–(3.5) | 64824FCC7B06 |
| [I rays](../publication/sections/rays.tex) | §7.1 Lemma 18 (7.2), (7.4)–(7.6), §7.2 Proposition 19 (7.11)–(7.17), §7.3 (7.19)–(7.21), §7.4 Lemma 20 (7.23)–(7.27) | 36363F623BD7 |
| [I operators](../publication/sections/operators.tex) | §8.1 (8.1)–(8.6), Proposition 21, §§8.3–8.4 (8.16)–(8.18) | DFD0B9C1B80E |
| [I waves](../publication/sections/waves.tex) | (9.1), §9.1 Proposition 22 (9.2), (9.5)–(9.7) | 5A7BA2934920 |
| [I dispersion](../publication/sections/dispersion.tex) | (10.1), §10.1 Lemma 24 (10.2), §10.2 (10.6)–(10.8) | 6EC186B24448 |
| [I transfer](../publication/sections/transfer.tex) | Proposition 26 (11.1)–(11.2), first row | 81FD964BEF0F |

## Launch and imports

Fix any admissible plane, a smooth exact graph in the slice preserving
chart (2.1) satisfying (2.4), either original half $S$ of $K$, and any
smooth finite energy one-form $W$ through its faces. Work at sufficiently
large $j$ on any nonheavy $I$ of length $d\in[R/2,R]$. The constants
below allow the plane bounds and the fixed profiles. All spatial norms
are in $dx$, time in $dt$, and all component norms are positive.

The nonnegative functions to average are $\Lambda^2$ and the sum of
all squared global $L^2_x$ discrepancies in (6.2), including the
two whole signs. Their exceptional sets have combined length at most
$3d/4$. For the second use (4.4) first on $S$ and then divide by
$d$. No count of cubes enters this common choice of $s$.

The cutoff and slope class agree with I (1.2), (2.10)–(2.11) at
$r=5/3$. In particular the lower end is included in the smooth
estimates. Direct substitution gives
$$
 \mathcal J\le3X_0,\qquad
 D^2\lesssim MdX_0\lesssim m^{-5},\qquad
 M(1+Md)/\lambda\lesssim m^{-19},\qquad
 \mathcal V\lesssim m^{14}.
$$
Thus I (7.4)–(7.5), (8.1) hold. The radius $\sqrt{d/\lambda}$ in
units of $M^{-1}$ is $O(m^{-19/2})$, and $(\lambda d)^{-1/2}\ll\alpha$.
The bounds in (6.4)–(6.5) are supplied by the cited lines of I
with $h,K,R(t),t_*$ there equal to $h',K_0,R_1(t),s$ here.
In particular $dK_0^2\lesssim M\mathcal J$. The affine generator is
$V=H_vdu$, its time normalized version $V/V^0=n_v(T_v+N_v)$.
The smoothed Hessian uses $\mathbf D^v$ and has the full curvature
term of I (7.13)–(7.15), including the trace term for a nonminimal
graph. No null measure is substituted for Cartesian volume.

I (10.1) can fail as a numerical implication of these budgets.
One cannot charge $\lambda S_0(e')^2=O(\mathcal V)$ as a uniform
constant by that route. Neither Proposition 25 nor the small
forcing part of Proposition 26 is used on the entire long interval.

## Strip and both propagation signs

I recomputed the displacement in (6.9). At fixed $\eta$,
$\partial_t Z_0=-\mathcal Z\mathsf w$ by differentiating the
Hamiltonian. Thus $C_1=\partial_\eta\mathcal C=\mathcal Z B_v$.
The material derivative of $\mathcal Z$ is
$-\mathcal Z\partial_x\mathsf w$, so the ray part of the change
in $C_1$ costs $\int_{t'}^t R_1\lesssim\tau(Me'+K_0)$.
The straight part at $t'$ costs $(MD+R_1(t'))|Q_0|$. Writing
$\Delta(h'C_1)=(\Delta h')C_{1,-}+h'_+\Delta C_1$ and subtracting
$Q_c$ gives
$$
 |\Delta Z_c-Q_c|\lesssim
 D|Q_c|+G(D+G)|Q_0|+G\tau(e'+K_0/M).
$$
Here $M(|\Delta h'|+|h'_+|)\lesssim G$. The bound
$|Q_0|\lesssim |Q_c|+S_0e'$ proves (6.10). Estimating
$\Delta(h'C_1)$ before changing the pole would lose this factor $G$.

At $r\ge\tau/2$, $P=Q_c+\tau\omega$ differs from $x-y$ in
$C^1_\omega$ by $O((E+D)S_0)$. Normalizing $P$ therefore gives a
contraction. Homogeneity gives the two identities for $F_0,F_0'$
at fixed events without taking another label derivative. In the
comparable case $\tau/2\le r<2\tau$, the discarded cap costs
$$
 O((\zeta/S_0)^2+(a')^2),\qquad
 \lambda S_0(a')^2\lesssim G^2\mathcal V
 \lesssim E^2\nu^{-2/3}m^{52/3}.
$$
This is uniform down to $\zeta=\lambda^{-1}$. At $r\ge2\tau$,
including equal times, the strip stays away from both poles for
small $\zeta/S_0$. At $r<\tau/2$ it is empty in that regime.
Clipping along the retained meridian bounds its weighted length by
$2\zeta/(cS_0)$ since the derivative is strictly negative on the
retained strip. This argument also covers disconnected level sets.

For each sign $\xi=\epsilon\lambda z\omega$ has positive volume
$\lambda^3 z^2\,dz\,d\omega$. Two radial integrations and (6.8)
give the kernel majorant $C\lambda^3/(1+\lambda S_0)$ for a
gradient row paired with itself. The measurable sample argument
costs $C\lambda^2\log(1+\lambda d)$ in square, hence (6.7).
On $q=0$ even at a tilted plane the phases are
$x\cdot\xi-\epsilon(t-s)|\xi|$. Pairing opposite signs at equal
positions and times reflected about $s$ would remove oscillation.
The separate sign bounds avoid that false test.

## Cap contractions and the operator error

Along a coarse ray, $\dot V=-U_v\dot v(V)$. Integration by parts
against $v-q_*$ costs at most $C\delta_0(1+\int_I\Lambda)$.
At launch the signed label gives $\epsilon H_*\zeta_{\epsilon,*}/\rho$
up to $O(\delta_0)$, so $V-V_*=O(\delta_0+\alpha)$ on the enlarged
cap. For positive scaled derivative order the first spatial derivative
costs $R_1/M$ and the first frequency derivative $M/\lambda$.
Subsequent label derivatives cost a bounded factor by (6.3).
The cutoff derivatives cost $(MR)^{-1}$ and $M/(\lambda\alpha)$
per derivative. Both tend to zero. Inserting these cutoffs after
differentiating the wave gives the global amplitude bound from (6.11).

In the time entry of $\partial^2 A$ set $b=q-v$. The error before
freezing at $q_*$ is convolution against
$(A^i(q(y))-A^i(v(x)))\partial_i(v+b)(y)$. Integrating the
$\partial_i b$ term by parts gives the bound
$$
 C\big(\Lambda^2/M+\Lambda\|b\|_\infty+
     M^{3/2}\|\partial_x b\|_2\|b\|_\infty\big)
 \lesssim G\Lambda .
$$
The last term uses $\|\partial_x b\|_2\lesssim EM^{-2/3}$.
It permits two high inputs returning to a low output. Freezing adds
$O(\delta_0\Lambda)$. For the two linear maps in §6.3 the off-band
sum of $w_l^2/(M\mu_l)$ is $O(m^{-80})$ including the ball. This
allows masses concentrated at either band edge. For the failed
witnesses in the band the bound in $L^2_I$ is
$$
 C m^{80-500}\sum_l w_l/\sqrt{\nu\mu_l}\lesssim m^{-420}\sqrt{M/\nu}.
$$
Here one uses the ordinary reproducer
after projection, so its exterior decay uses $\mu_l R$.

On each nearby lower line the null identity gives
$$
 \zeta_{\epsilon,*}(V_*)=-\epsilon r_\epsilon r_*
 |\omega_{\epsilon,*}-\omega_\kappa|^2/2.
$$
Completing the $00$
entry with the frozen shift gives
$\mathcal D_*(b'\zeta_{\epsilon,*})=\mathrm i b'\zeta_{\epsilon,*}^{\otimes2}$
at symbol level. In coordinates $(r,\alpha z)$ in units of $\mu_l$
about the inverse image of the cap center, the direction at $(r,0)$
is constant in $r$. Taylor expansion in $\alpha z$ controls every
fixed rescaled derivative of the direction difference divided by
$\alpha$. This proves the $\alpha^2,\alpha^4$ gains in kernel mass
by four integrations by parts in three dimensions. Only boundedly
many centers enter here. In the absence of witnesses all lower
labels use the failed test. These computations give (6.12).

The projected coarse ambient null vector has squared tangential
length $-a_q^2(Vh')^2$. Adding $h'dc$ and using
$dc(V)=a_v^2\partial^2 A(V,V)$ gives (6.13) with the stated
signs. The exact trace cancels $c\partial^2F$ in the scalar row.
For the algebraic test $p=0$, $A,h'$ depending on
$x\cdot\omega-t$, both contractions vanish in this direction.
This test imposes no finite energy assertion on a plane profile.

I (8.6) applies to each smooth amplitude in (6.14) with no
$\mathcal V$ assumption. The tail in I (8.3) is at most $CG$
by Cauchy–Schwarz with $\int_M^\infty r^{-4/3}\,dr$. The absorption
in I (8.16) and the four frequency and five box derivatives in I
(8.17)–(8.18) apply before any substitution of rough factors.
In particular $\partial^2 A(V_*,V_*)$ and each component of
$\partial^2 A$ in the expanded difference may multiply the
output. This avoids differentiating the local smallness bound.
The first two principal terms integrate to at most
$$
 C\lambda M^{-2}\big(\|Z\|_{L^2_I}^2+
       \|\Lambda\|_{L^2_I}\|Z\|_{L^2_I}\big)
 \lesssim (\lambda/M)X_0 m^{-40}.
$$
The remaining two cost $C(\lambda/M)X_0(G+G^2)$. The global
linear row costs $C(D+\mathcal J+E^6D/M)$ by I (7.23), (9.6)
after taking $\partial_t^3 A$ outside. The resulting $m^{-5/2}$
bound is in $L^1_I L^2(B_{20})$. The global gradient energy is
the one-sign case of I (9.2). All output frequencies survive.

## Trace, leakage and summation

The inverse column on the frozen line is
$-\mathrm i\lambda\zeta_{\epsilon,*}^{T}/|\zeta_{\epsilon,*}|^2$
in Euclidean lengths. Its product with $p_\kappa^*$ defines the
bounded row in (6.17). The fixed plateau adjoint of (6.14) acts
before this multiplier. Thus the input norms sum with no angular
loss by bounded multiplicity and overlap of $B_{16}$. For (6.16)
both the parameter error $ER^{1/6}$ and the exterior error
$(\lambda R)^{-10}$ multiply the same integrable majorant
$C m^C\lambda^3(1+\lambda |x|)^{-6}$ convolved with $|W(s)|$.
Overlap is taken on the output. This remains valid with all cubes
and arbitrarily concentrated inputs.

At launch, $S_{v,ij}=-c\partial_{ij}A$ and $S_v(V,\cdot)=0$
give ten unscaled label derivatives of $dc$ at cost $C\Lambda(s)$.
The signed time root includes the shift. Thus (6.18) follows,
and the phase interpolation derivative costs
$CG\lambda |x-y|$ through ten derivatives. Seven integrations by
parts leave six powers of decay, sufficient for Schur on both
sides of the restricted kernel. A direct estimate of the phase
at one endpoint would allow $\lambda G/M$ to grow. The paired
estimate gives $m^C\delta_0^2 A_0^2$ in square, hence (6.1)
with (6.16) and $\delta_0^2\lesssim R^{1/3}+M^{-1/3}$.

For the residual use the current in §5.1 in each time orientation.
The face measure is $2\mathbb S(T,e_0)d\mu_g$, equivalent to
$|Z|^2dx$. The speed bound two allows $B_{12}$ to shrink to
$B_{10}$, and both cutoff sources cost $O(d/R)$ times that
local energy norm. The fixed $V_\kappa$ source sums by
$\ell^2_C L^1_I\le L^1_I\ell^2_C$ in norm and disjoint interiors
of $I$. This proves (7.1). For (3.2) the strict import I (11.1)
is valid on its small pieces with $C_0=2$, all six curls and
$p_t=2$. The two optical charges multiply to $D^2$ and the last
charge controls $\mathcal I$. This gives $C\lambda^2 m^4$ per
unit squared residual on a nonheavy $I$. The omitted exterior
projection uses the lattice estimate (5.4) for a common field
and the squared kernel tail $C_N\lambda^3(\lambda R)^{-N}$ times
the summed wave energies for individual waves.

In units $\lambda^2 A_0^2$ the residual costs at most
$$
 C m^4\big((m^{-5}+m^C\nu^{-1/3})h/R+m^C\big)
 \lesssim m h/R
$$
since $h/R\ge\nu m^{-11/2}$. The principal cost is $Cm h/R$.
Heavy, removed and separated costs add $O(\nu x_K+m^C\nu^{1/3})$.
This yields (3.1) with the small $h$ and bounded $j$ cases of §3.
For (7.2) use (4.11) and $\lambda\nu D_j^2=c_j(K)^2$.
When $\lambda h\le1$ the ball is included in
$\lambda^2 hD_j^2\le h^{1/3}c_j(K)^2$. Summing (2.6) after
these estimates allows absorption with $C e_{\rm in}^2\le1/2$.
No improved bound on $x_K$ occurs in the launch or observation.

## Editorial points and falsifiable limits

1. In §4.1 lines 53–58 explicitly choose normalized translates
   of fixed rescaled bumps with
   $\|\partial_\omega^r\chi_\gamma\|_\infty\le C_r(a_0\alpha)^{-r}$.
   The reference to rescaled bumps at line 77 indicates this choice.
   Radius, separation and bounded overlap alone would permit rapid
   oscillation within an overlap and would not justify §6 lines
   439–444. Normalizing a bounded overlap sum of fixed rescaled
   bumps on a separated net gives the required derivative bounds.
2. At §6 lines 336–340 specify the supremum in (6.11) over
   $B_{30}$ and the fixed enlargement of the input cap,
   evaluating $V$ at $\omega=\epsilon\xi/\rho$. The adjacent text
   gives this domain. A whole-annulus reading fails already on
   $q=0$ at the antipode. The cutoff version on lines 345–349
   supplies precisely the needed global operator estimate.
3. At §6 lines 376–378 a reference to I (2.7) would make the
   first use of $A^i(q)$ and its time component easier to check.
   It also distinguishes these matrices from the smoothed height $A$.

I found no incorrect printed strict locator in §6. The comments
require no new graph estimate or data norm.
