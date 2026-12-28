# L24-03 · Independent audit of projected one-forms

25 December 2026 · [Card](L24.md) · [Conventions](../notes/notation.md)
· [Recovery](L24-01-recovery.md) · [Transfer](L24-02-transfer.md)
· [Manuscript](../tex/transfer.tex)

**Verdicts.** I support (L24.1), its simultaneous error sum,
(L24.2) and both bounds for (L24.3) in TeX CD946C94DD26.
The manuscript and the two constant subtractions work through
$p_t>3$. The stronger curl gain at a prescribed face fails.
Dropping the spatial curls invalidates both observations. The
D3 implication and L24-02 (17) are conditional as detailed below.

I derived the relative current, frame comparison, projection,
source partition and frame subtraction before reading the drafts.
L6 was compared afterward. The results apply on a given smooth
graph and use no Jacobi estimate or new foliation.

Use the card's closed $K\subseteq I\subseteq J$, $0<|K|\le|J|\le1$,
$y=C_pX=(t,x)$, $|p|\le A_1$, $Q_p\ge q_1>0$,
$Q(p+C_p^Tq)\ge Q_p/2$, $q=dF\in C(J,H^\infty)$ exact and
$2/3\le\gamma\le3/4$. Write $\delta_p=L_p E$.
Use positive norms in $dx$, source measure $dt$ and
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$,
$\varrho_q=a_0/a_q$, $T=-nH_qdt$ with shift retained.
Observation assumes TeX (1.3), including small $E,D$,
$\mathcal V=(\lambda/M)\mathcal J,\mathcal I(I)$,
$\lambda=2^j\ge\max(2,M)$, $r=\lambda^{-1}$, $M=2^k$,
$M(1+M|I|)\le C_0\lambda$. Recovery uses small $E$, $r\le|K|$.
The constants allow the plane bounds, $C_0$, fixed cutoffs,
profiles and exponents. They are independent of the scales, upper
norms, truncations, faces, signs, measures, launch times and grids.

## Recovery

Fix $v=s_j(\bar s,x)$, $A=e^{(j)}(\bar s,x)$ at the minimizing
time. For $z=q-v$, $R=\varrho_q-\varrho_v-d\varrho_v[z]$,
$$
 \partial_\alpha(\delta^\alpha_0 R-z_0 R_{q_\alpha})=0,\qquad
 R-z_0R_{q_0}=(2Q_p)^{-1}|z|^2+O(\delta_p |z|^2).
$$
Indeed $d^2\varrho_w=\varrho_w a_w^2 H_w$ by twice differentiating
the physical square root, $dq=0$ and $\partial_\alpha
(\partial_{q_\alpha}\varrho_q)=0$. The spatial flux costs $C|z|^2$.
The weight in $\mathcal A_r^2$ has logarithmic derivative bounded
by $12/r$. Remove a large cutoff by boundedness and integrability
of the weight. At $\bar s$, $|z(y)|\lesssim\omega_{jb}(1+|x-y|/r)$
by low Bernstein and the high tail. Two-sided Gronwall through
$9r$ gives $\sup_{W_b}\mathcal A_r(q-v)(x)\lesssim\omega_{jb}$.

For the time difference $\Delta q=q(s)-q(\bar s)$ take the
supremum of this norm over all centers. Translation invariance
then gives the same bound on every $\mathsf S_l\Delta q$.
In the difference of products $Y_n$, hitting $U_{s_l}$ costs
$CE\omega_{jb}$ summed against $d_l$. The other terms have
the form $\sum_l A_l\Delta q_l$ with $\|A_n\|_\infty\lesssim L_p$
and $\sum_{l<n}\|A_{l+1}-A_l\|_\infty\lesssim E$.
Changing a product endpoint costs $C L_p^2 d_l$ and changing
$U$ costs $C d_l$ with the appropriate indices on each slice.
Sum by parts on $\Delta q_l=\Delta s_l-\Delta s_{l-1}$.
Gram normalization costs $O(L_p)$ in the slope argument.
At $\bar s$ use L17's scaled increments $C L_p d_l$. This
gives the $C L_p\omega_{jb}$ comparison for all columns at $j$
and in the limit. L24-01 (3)–(4) also works. At $R'=\mu_i^{-1}
\ge r$ the differentiated kernel in weighted $L^2$ and the
ordinary kernel in weighted $L^6$ each cost $C/R'$. The second
pairs with $\partial_x A^h(q)$ in $L^3$ for the actual time row.

For $h=(\tau,z')$ on the supports, $r/64<\iota\tau<r/8$ and
$|h|<r/3$. Integrating along the chord bounds the height remainder
by $Cr\omega_{jb}$ in local $L^2$. The scalar kernel and the
one with $e(t,y)^{-T}e(t+\tau,y+z')^T$ then have freezing error
$Cr^{-4}L_p\omega_{jb}$ in this norm. Here $\det A=1/\varrho_v$,
the frozen numerator vanishes and the actual denominator is at
least $1/2$. Pair with the translated input by Cauchy–Schwarz
before integrating the displacement. Projection and translations
of size $O(r)$ preserve the local $L^1$ cost.

For the matrices of TeX lines 302–307 define
$R^\alpha=\Pi((D^\alpha(q)-D^\alpha(v))G)$,
$U=\Pi G$, $Z=U+(D^0(v))^{-1}R^0$. The frozen equation is
$$
 D^0\partial_tZ+D^i\partial_i Z
 =\Pi(-\varrho_q f,\Omega_{0i})+\partial_i(D^i(Z-U)-R^i).
$$
This uses the negative divergence density and
$\partial_t G_i-\partial_i G_0$. L16 gives continuous traces.
The projected density is absolutely continuous. Restoring $U$
at both ends gives opposite signs on the temporal errors, also
for signed negative time integration. The running endpoint is
averaged with density $C/r$. A spatial derivative costs $C/r$
on projected products by multiplying the symbol by $\mathrm i\xi$.
No input frequency restriction on $G$ occurs.

The flat group matrix before $-\mathrm i\tau$ acts by
$-(\xi\cdot W_{\rm sp},\xi W_0)$, with eigenvalues
$\pm|\xi|,0,0$. On $1/4\le r|\xi|\le3$ the spatial factor is
at least $|r\xi|^2\cos(3/4)$ and each time factor has real part
at least $\cos(3/16)$. The inverse persists by small perturbation.
Hold $x$ fixed through the smooth enlarged inverse and evaluate
last. This gives (L24.1), including $\Pi$ on the entire source.
Overlap at most ten and $|W_b|\ge r$ give
$$
 \sum_{j,b}\omega_{jb}^2
 \le 10\int_K\sum_j\Big(\sum_l2^{-|j-l|/2}\sqrt{\mu_l}d_l\Big)^2dt
 \lesssim\mathcal I(K).
$$
For one common $K,G$ the source sum in L24-01 (9) uses Minkowski
in $\ell^2_{j,b}$ inside $dt$ and bounded annular overlap.

## Observation and the face test

For $H=G_*^\iota$ on a closed half of a source piece $P$,
L18's commutator proof applies to arbitrary forms. Input divergence
and both coframe corrections cost $C B^2$ at the respective times.
Integrate the segment term first at fixed displacement for at most
$C\mathcal I(P)$. This gives L24-02 (3) including all six curls.
The flat convolution replacement costs $C\delta_p E_G(P)$ at
every time. Its spatial symbol costs
$C\min(|r\xi|^2,|r\xi|^{-2})$, so both omitted tails cost
$C(a^2+(b')^{-2}+\delta_p)E_G(P)$ independently of the band.

On $a\lambda|P|\ge1$ choose $s$ on each half with spatial curl
at most $4\mathcal F_H/|P|$. For the sharp band projection
$\mathsf P$ take $w_1=\mathsf P H_0(s)$,
$\widehat w_0=-\mathrm i|\xi|^{-2}\xi\cdot
\widehat{\mathsf P H_{\rm sp}}(s)$ on the band and zero outside.
The sum of squares of the three spatial curls is $|\xi|^2$
times the squared transverse norm. The two omitted directions
therefore cost at most $4\mathcal F_H/(a\lambda|P|)\le4\mathcal F_H$.

Keep the original interior anchor and $V=L'_v=H_vdu$,
$b_v V=T_v+N_v$ here with $v=d\mathsf S_k F$. The corrected
phase is $\epsilon\rho(u+hc)(t,x,\epsilon\xi/\rho)$,
$h=F-\mathsf S_k F$, $c=(\ell+v)(V)$, both signs in the unitary
transform with $d\xi=\rho^2d\rho\,d\omega$. L22 uses
$d_s=(\lambda w_0,\mathrm i w_1)$, a smooth plateau and
$\eta_*\le a^2$. The compression is at least $D_{\rm band}^2$,
so $\|f_s\|_2\le\|D_{\rm band}^{-1}d_s\|_2\lesssim a^{-1} E_G(P)$.
Full leakage including the ball is at most
$\eta_*\|D_{\rm band}^{-2}d_s\|_2\lesssim\eta_*a^{-2}E_G(P)$.
L23 applies at full aperture. In $H-d\psi$ the wave forcing
has negative sign and all of $dH$ remains. L16 in both directions
costs $Ce^{C\mathcal I(I)}$. Thus the coefficient of $\mathcal F_G(P)$
is independent of the band and plateau.

For every finite positive sampling measure the squared Lorentz
quantity is subadditive on covers because $2/p_t\le1$. For two
summands halve the level. Shared atoms are permitted.
$W_\sigma$ decreases under restriction since
$\log(1+x)\ge x/(1+x)$. Short pieces $a\lambda|P|<1$ use
Bernstein and $m_T/m_r\le1+1/a$ there. The supremum
$\mathfrak S$ is finite first by the same argument with
$1+\lambda|I|$. Equal source cuts exist by absolute continuity
in $dt$. Squares on the $2N$ halves cost $2\mathcal F_G(K)^2/N$
for repeated piece sources and at most $2N E_G(K)^2$ for the
energies. Thus the coefficient of $\mathfrak S$ is bounded by
$$
 C\left(\sqrt{2/N}+\sqrt{2N}
 [C'(a^2+(b')^{-2}+\delta_p+\mathcal I(I))
       +C_{\rm band}(E+D+\mathcal V)]\right).
$$
Choose $N$, then band and plateau, then $\eta$ to make the
three contributions each less than $1/6$.

On $[0,1]$ with $q=0$ the transverse bump in TeX §5 has cost
$O(1)$ if spatial curls are omitted yet observations of orders
$\lambda^{3/2}$ and $\lambda^{3/p_t}$. The cutoff through $r/4$
leaves order one transverse energy after averaging at the face
with full source $O(1)$, defeating $4/(a\lambda|P|)$ there.
A weaker prescribed trace bound still suffices for absorption.
Indeed $\partial_t(\mathsf P H_{\rm sp}^\perp)
=\mathsf P((dH)_{0i})^\perp$ in the fixed spatial splitting.
L16 and integration from the good trace give coefficient
$1+4/(a\lambda|P|)$ everywhere on that half.

## Actual fields and low output

Direct Bernstein loses $(\lambda/\mu_l)^{1-3/p_t}$ on low
inputs when $p_t>3$. L24-01's fixed smooth low velocity witnesses
this loss since $D_j=O(r)$ while the full local mean stays positive.
For TeX §4 set $w^0=\mathsf S_{j-4} w(t)$ held constant in time,
zero if $j<4$. Apply L15 to the reconstructed increments using
the smaller of value and derivative times $r$ for the time
difference, spatial high pass and scaled low derivative. This gives
$\|g(s)\|_2+r\|\partial_xw^0\|_2\lesssim D_j(K)$ for $g=w-w^0$
and $|s-t|\le r$. No spectral support for an increment is needed.

With the matrices $C^\alpha$ at TeX lines 662–666,
$$
 \partial_\alpha(C^\alpha g)=
 \varrho_q\mathcal S'+(\partial_\alpha C^\alpha)g-C^i\partial_i w^0.
$$
$\mathcal S'$ negates the signed trace and keeps the mixed frame
curls. Both $\Theta(\mathbf D_{e_c}e_a,e_b)$ and
$\Theta(e_a,\mathbf D_{e_c}e_b)$ enter before the contraction.
L14 uses the solved time row for the form and the actual
$\partial_t s_l$ for the connection. Project the densitized
increments, inverting one spatial derivative below $j$ and
summing the values above, including every high return. This costs
$CB^2D_j$ as does the divergence term by L13. The frozen coefficient
kills the projected last term by support. The variation costs
$C L_p\omega_{jb}r\mathcal A_r(\partial_xw^0)$ after integration.
Both zero masses insert $w^0(y+z')-w^0(y)$ in the chord error,
giving exactly the same cost. The group for $C^\alpha$ is a small
perturbation of the four flat modes, so the inversion applies.

For the exterior coefficients $C$, L17 gives
$$
 \|(1-\mathsf S_{j-4})C\|_2
 \lesssim L_p\sum_l\min(1,(r\mu_l)^2)\|q_l\|_2
 \lesssim L_p rD_j .
$$
Two derivatives are needed below $j$. The low product is supported
in $|\xi|\le\lambda/4$. Integrating by parts against the low
kernel in $\mathsf F\partial_x(q-v)$ as above gives
$\|w^0\|_\infty\lesssim\omega_{jb}/r$. Apply Bernstein to the
projected product. Freeze the exterior coefficients on $g$ and
the frame on $G_{a',*}$ under the projection. The total error in
$L^z_x$ is $C\lambda^{3(1/2-1/z)}(L_p\omega_{jb}+\mathcal I(W_b))D_j$.
Apply L18 Lemma 2 then (L24.2) on each whole half. Sum squares
only on errors. Invert the projected spatial derivatives by the
smooth enlargement of $-\mathrm i\xi'_i/|\xi'|^2$ for $\xi'=r\xi$.
Short intervals use the slice estimate and $m_r=m_T$. The ball
uses $D_0$ including $\|q_0\|_2$, without inversion.

For both notes' constant subtractions, $c(x)=w^{[j]}(\bar s,x)$
or $\mathsf S_j w^{[j]}(\bar s,x)$ is held constant in the input
variables. L15 gives $\|w(s)-c\|_2+r\|\partial_xc\|_2\lesssim D_j$
through $9r$. In the first version differentiate the products
to bound $\|\partial_x c\|_\infty\lesssim\sum_{l\le j}\mu_l^2d_l
\lesssim\lambda^{5/2}D_j$. The second uses Bernstein. The weight's
second moment handles $c(y)-c(x)$ and interpolation covers all $z$.
Cut off the constant at radius $R$ and pass by dominated convergence
in the local norms, with cutoff derivative $O(1/R)$. Reassembly
charges $B^2|w-c|$ plus the converted frame source. For each source
increment $U_l$ the conversion costs
$\|\partial_x C\|_3\|U_l\|_6\lesssim\|\partial_x U_l\|_2$ in the
derivative estimate. The return $(\Pi C)c(x)$ uses
$\|\Pi C\|_2\lesssim L_p rD_j$ and $\|c\|_\infty\lesssim\omega_{jb}/r$.
Thus both variants give the same observation.

## Sharpness and first open line

L24-01 lines 505–609 pass the exact-graph tests. L13's degree
bound with the extra amplitude ratio to power $n$ allows fixed
finite intervals at each frequency. At the radial focus the
linear slopes cost $C\alpha/(1+\mu|t-s_f|)$ by the sphere integral
and radial integration by parts. A $C H^4$ error $\alpha\mu^{-2}$
is negligible in $B$. Thus the mass costs $O(\alpha^2)$ whereas
maxima charge $\gtrsim\alpha^2$ at each $j_0\le j\le h$.
The single high cell attains this order for minima. The focused
value also defeats pointwise freezing.

For the constant covector test the cutoff limit is valid locally.
On the collinear limit with null covector $\xi_0$ the frame's
first correction is $-\ell^\sharp\otimes Q_*$ under tilt.
Horizontally the quadratic term is
$-\sum_l s_{l,1}^\sharp\otimes q_{l,1}
+\tfrac12\sum_l q_{l,1}^\sharp\otimes q_{l,1}
=-\tfrac12 Q_*^\sharp\otimes Q_*$ by telescoping collinear
blocks. The scalar average kills the constant before reassembly.
The remaining flat profile solves the flat system and the inverse
returns the projected first or second harmonic. The uniform
Fourier $L^1$ bound on the linear bump and Schwartz inverse envelope
justify taking the amplitude limit first, then the width limit.
This tests the stated inverse at fixed scale. L24-02's flat
logarithm test divides by $-\mathrm i(\rho/\lambda)\pi$ on a
smaller nonzero patch as required for the positive time derivative.
For $F=f(x\cdot\omega-t)$ and $\xi_0=(-1,\omega)$ the parallel
coarse generator is $\xi_0^\sharp/(1+A'\ell(\xi_0^\sharp))$,
so the tilt correction is a function of that same null coordinate.
This last plane-wave check is algebraic.

For ordinary time the factor squared at two is bounded by
$C\lambda^2\log(1+\lambda|K|)$. Applying it to $\lambda q$ gives
TeX (5.1). The next manuscript step is a positive sum of
$\lambda\log(1+\lambda |I|)D_j(I)^2$ over admissible pieces and
scales. L24-02's strict whole-interval count works under the
unit mass bootstrap. The kernel for $\lambda^\gamma D_j$ has
decay $1-\gamma$ below and $\gamma$ above. L19 with unit weights
controls its square sum from one face. With $\nu=\lambda^{1/3}$
the $O(1+\nu)$ count leaves a bounded factor
$(1+j)\lambda^{-2(\gamma-2/3)}$ for $\gamma>2/3$. This argument
alone loses the logarithm at equality and gives no sharp local
power.

On the D3 grid $m=1+j$, $M\asymp\nu^2/m^2$, the count is
$O(1+\nu/m)$. L22's signed expansion gives the first unresolved
sufficient estimate, for every fixed widened band, small prescribed
$\delta_*$, then sufficiently small $E,c_0$ and sufficiently large $j$,
$$
 \sup_{s\in I,\ \|d_s\|_2=1}
 \left\|\sum_{\epsilon=\pm1}T_\epsilon\left[
 \vartheta(\xi/\lambda)\frac{\rho^2}{\lambda}
 \big(a_q^2(Vh)^2-2h a_v^2\partial^2 A(V,V)\big)
 \right] f_{s,\epsilon}\right\|_{L^1_I L^2_x}
 \stackrel{?}{\le}\delta_* .
$$
Here $A=\mathsf S_k F$, $Vh=b_v^{-1}L_vh$ and $f_s$ is the L22
matched pair. With $\Gamma=EM^{-1/6}$ the remainder costs
$C_{\rm band}(D+\mathcal J+(\Gamma+\Gamma^2)\mathcal V)$ per
unit label. This follows from L22's four real costs and wave
row, keeping the time tilt times $h$. Although $\mathcal V$
can be bounded only by $6c_0m^3$ in this count, $\Gamma\mathcal V=o(1)$.
The hypothetical estimate contributes $C\delta_*/a$ to absorption.

L24-02 (17) is valid for the common all-label operator. Condition
on one sign on its own piece and use Jensen for the other signs,
then the Hilbert second moment of the input. Dualizing in the
nonnegative weights gives $\sum_a A_I(P_a)^2\le A_I^2$.
L22's integrable operator majorant ensures continuous cut costs.
Thus $\sum_I A_I^2\lesssim1+\nu/m$ would suffice by the stated
greedy subdivision. The random signs alone do not put sums back
in varying matched ranges. Neither input bound is established here.

## Versions checked

The first TeX draft (05988929C213) has its scaled derivative wording
repaired in the second (B96B9302CCBC), along with the closed intervals, interior anchor,
level variable and explicit L22 threshold and leakage. The final
file differs from the second only by restoring the aligned line
break after the observation integral, verified by hashing the
single reverse substitution in memory. I support the final
mathematical text. Project checks are with the coordinator.

| File | SHA-256 prefix | Locator |
|---|---|---|
| [Card](L24.md) | B2EFD5DCE86C | All three displays |
| [TeX](../tex/transfer.tex) | CD946C94DD26 | §§1–5, final lines 49–125, 127–377, 379–563, 565–773, 775–814 |
| [Recovery](L24-01-recovery.md) | 64A3688901DD | (1)–(16), tests |
| [Transfer](L24-02-transfer.md) | 51CD80B0AD54 | (1)–(17) |
| [Frame](../tex/frame.tex) | B24472725A08 | Lemma 1, §3.1 |
| [Source](../tex/source.tex) | 002E316EA05A | §1.2 and Lemma 2 |
| [Translations](../tex/translations.tex) | 1738BD775796 | Lemma 1 |
| [Current](../tex/current.tex) | 726E074326D3 | §§1.1–3 |
| [Reconstruction](../tex/reconstruction.tex) | A3C6ECB7473C | Lemma 1, §2 scaled increments |
| [Chords](../tex/chords.tex) | B8FFB05CA7B9 | §3, Lemma 2 and commutator proof |
| [Propagation](../tex/propagation.tex) | 38C7D1A39BB5 | §§2–4 |
| [Cauchy](../tex/error.tex) | 8433DCA10741 | §§1–3, signed identity and costs |
| [Observation](../tex/dispersion.tex) | DB6E57711D97 | Lemmas 1–2 and §3 |
| [Comparison only](L6-04-result.md) | 314073B00788 | (1)–(19) |
| [D3 target](M0.D-22-grid.md) | E0A3E91E59F0 | (1)–(5) |
