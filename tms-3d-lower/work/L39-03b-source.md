# L39-03b · Independent review of the stability supplement

26 December 2026 · [Card](L39.md) · [Frozen manuscript](../tex/stability.tex)

**Assessment.** I find Theorem 1, Lemma 2, the grouped estimates
and the sharpness and modulus assertions supported under the local
inputs below. I found no unsupported implication in the asserted
bounds of version `8EB95FB7CF9D`. This review concerns the source and
the mathematics. It uses no external import or claim of native layout.

Theorem 1 (69–96) uses the two constructed physical graphs with
finite $s\ge8/3$, $r=\min(s-1,7/4)$, $\gamma=r-1$,
$\Delta=\gamma-2/3$, common $M,q_0$ and a fixed sufficiently small
dyadic $R=R(M,q_0,r)$. The time supremum precedes the sums on
$J=[-R/2,R/2]$. At $\Delta=0$ both backgrounds retain the weighted
sixth norm even for the unweighted conclusions at $0<a<2/3$.
Finite Fourier overlap and partition of unity identify the square
part of $Y_r$ with $H^r$ up to uniform constants. Use L35 with
the correspondingly enlarged bound. No estimate here requires
a bound on higher norms or changes the maximal interval theorem.

## One plane

Lines 106–174 agree with [L38-04](L38-04-result.md) (1). Use
$I=[-1,1]$, one closed half $K$ at a time, $|p|\le A_1$,
$Q_p\ge q_1$, $\|q(0)\|_{Y_r}\le c\epsilon_r$. At strict order
$\epsilon_r=\sqrt\Delta$ and $\Delta^{-3}(c\sqrt\Delta)^6=c^6$.
At equality $\epsilon_r=1$. For the weighted time row in line 166
use the $l=j$ summand of L31 (eq:lim-count) and (eq:lim-weight)
in the proof of Lemma 1. This also fixes the order of suprema.

For lines 178–249, contraction of the covector commutator gives
$-H^{\alpha\eta}\mathbf R^\mu{}_{\alpha\eta\beta}\partial_\mu y
=\mathbf{Ric}_\beta{}^\mu\partial_\mu y$. The curl retains the
minus sign. Gauss gives $\mathbf{Ric}=-\Theta H\Theta$.
The $L^3$ error in recovering spatial rows absorbs against
$\|dy\|_6\lesssim\|\partial_xdy\|_2$. The full frame derivative
costs $CB^2$. For the inverted frame error the minimum in
line 227 costs at most $(b_*^2/\lambda)^\theta$ in time,
leaving $2\theta-1\le7\theta/3-1$. The unshifted three powers
are $(-\Delta,-\Delta,0)$. Transferring $1/28$ from the highest
to the lowest index saves $2^{-(\max-\min)/12}$. Summing in the
scalar index leaves at most $C(1+|i-l|)2^{-|i-l|/12}$.

Lines 253–332 apply L24 to unrestricted forms. L25 with
$\sigma=1/2$, $\beta=2/3$, $|K|=1$ gives
$\|R'\|_{3/2}\lesssim b_*^{4/3}$. The frame commutator costs
$\lambda^{3/2-1/2}BU$ and the high returns cost
$C\lambda^{3/2}BU\sum_{l>j+5}2^{-l/2}$. After inversion,
the observation factor is $\varpi_j\lambda^{1/2-\gamma}\sqrt{N_j}$,
as in lines 297–299. At equality pair $\sqrt{R'}\in\ell^3$
with the weighted $\ell^6$ bound. Both time directions use
velocity impulse $f$ because $A^{00}=1$. The entire homogeneous
bound precedes the restriction and Minkowski.

Lines 334–594 reproduce [L38-02b](L38-02b-normal.md) (7)–(12).
With $\nu=a_q(-m^{-1}P,1)$ and signed ambient pairing,
$D\nu=-V\nu$, $\nu_j\cdot D\nu_j=-A(d\nu_j,d\nu_j)$ and
$c'_j=-(\nu-\nu_j)^2/2$. Thus $(D+V)h_j=\mathcal B_j$
with precisely the mixed coefficient two in line 447.
The commutator $-\partial_tR_j^0$ in line 425 is retained
by this conversion. On an affine plane $\mathcal R=0$.
For a horizontal local wave $F=f(x_1-t)$, $\Theta$ has null
rank one and the normal differences have zero signed square.
These are sign checks only. In the general estimates the
comparable return at line 525 needs $\sum B_k^2$, and the low
products at 564–568 need the output kernel before summation.
The commutators are summable since $\gamma-1/2\ge1/6$ and
$\rho_0\ge1/12$. The two absorption costs are $O(c^2)$
including $E b_*/\epsilon_r$.

Lines 598–701 agree with [L38-03](L38-03-audit.md) §5 (A)–(B)
and [L38-02b](L38-02b-normal.md) §6. The order zero bound at
line 600 is exactly L28 (eq:jac-increment) following Lemma 3,
using also Lemma 2. Lower output groups incur the exponent
$(2^{i+1}-2)-(2^m-1)$, with a bounded adjacent term. On batches
of $N=\lceil1/\delta\rceil$ groups, the opposite direction costs
$CN^{1/3}2^{-\delta(k-h)N}$ for $k\ge h$. The source is integrated
after its slice bound. Smooth $H^8$ control on a fixed segment
allows L29 through four spatial derivatives, giving two factors
of $\eta$ in $L^1_IH^2$ after the full flux divergence. Summing
before the rough limit eliminates the pair-dependent constant.

## Physical comparison and tests

Lines 705–927 agree with [L39-01](L39-01-physical.md) (1)–(8).
Fourier splitting only decides the tolerance. The common plane
cancels from the compatible trace difference. At $l<n$ the
divergence primitive costs $2^{-n}$ and the derivative costs
$O(2^l)$ including $l=0$. At $l>n$ two derivatives give
$2^{-2(l-n)}$. Thus both maps have the stated $K_b$. The
scaled high inputs cost $R^{r-3/2}M$ for every grouping.
The low $H^2$ charges on zero planes sum in squares to
$O(R^{-3}M^2)$, while nonzero planes consume at least
$c\tau_0^2$ each by overlap. These give line 817.

At 826–857 the minus shift in the velocity cancels the returned
plus shift. The weak factor is $R^3/\det C_p=R^3/\sqrt{Q_p}$.
The density in the chart is $\sqrt{Q/Q_p}$ and in physical
coordinates $\sqrt Q$. The physical flow supplies L33's local
weighted supremum by the sixth norm or the positive gap.
Both time directions retain $B_{2R}(Ri)$ within the cones.
Reconstruction uses $\ell_l^6\ell_{D'}^2$ before passing to
$\ell_{D'}^2\ell_l^6$ on the output. Returning on input costs
$N_*^{1/3}$, also within each $B_m^*$. Block translations cost
at most $C(1+|h|)^{1/2}(1+\log(1+|h|))$ on $G_\alpha$.
The separated bumps force a ratio $\gtrsim_R N^{1/3}$ for
the invalid reverse exchange over individual cells. The
initial ball of the height is necessary by lines 904–907.

Lines 931–1137 give the bounds of [L39-02](L39-02-sharp.md)
(1)–(7) for $M>0$, $0<q_0\le1$, fixed $0<|\tau_*|\le R/2$.
In $(\tau,u_h)$ the metric determinant is $-D_h^2$ and
$H(d\tau,du_h)=1/D_h>0$, so $b^{-1}=n/D_h$. On $B_4$ the
spatial slope has size at least $3c/4$, outside it both
velocities vanish. The energy flux has outward term
$\pm\nu_i\mathcal A^{i\beta}e_\beta e_0-2\mathcal E\le0$.
For the variation, $\omega'=E_0/(2D_0)$ cancels the $F''$
terms and $B/D_0$ constant cancels the $F'$ terms. Physical
initial velocity is one since $V_u(0,u)=0$. L35 exhaustion
bounds the global quotient before using kernel tails.
Choose $h$ last on each finite set. The lower square norm
divided by $|h|$ is at least $c_*\varepsilon
D_K^{1/3}(1+K^2)^{-\delta}$, so the $\delta^{-1/3}$ cost
is sharp and the endpoint fails. For clarity, the output
formula at 621–622 extends verbatim to $\alpha=1/6$ for this
failure test, while the upper estimate requires $\alpha<1/6$.

At 1104–1137 the split at $j=\lfloor\log_2(1/D_*')\rfloor$
gives the stated geometric weight for $\gamma<b<r$.
At $b=r$ the tail has cost $L_*^{\alpha-1/6}$ by Hölder.
On $[K,5K/4]\cap4\mathbb Z$ all half phase sines have
magnitude $\sqrt3/2$. The mismatch relative to the smallest
main term is $O_*(K^{2/3}2^{-(1-r/4)K})=o(1)$, and the
square sum gains $K^{1/2}$ on $K^{\alpha-2/3}$. The spatial
derivative transfers these lower tests to annular heights.

**First missing strengthening.** At lines 1147–1161 one cannot
drop the variation weight at $\Delta=0$ by using line 304.
Take $d_j=1$, $R'_j=\eta>0$ at just one arbitrarily large $j$.
The majorant grows like $\sqrt{(1+j)\eta}$ at bounded input
norms. This numerical test leaves the graph question open.
The falsifiable repair is the signed sum estimate in lines
1151–1155, uniformly on each half for smooth gradients and
the same weighted backgrounds, as in L38-04 (3).

## Source record

The 55 distinct labels comprise 35 equations, 18 section or
subsection labels and two statements sharing the lemma counter.
All 51 equation references resolve. The 24 local links target
the 13 manuscript modules below. Section and lemma numbers
agree. The weighted derivative and the vertical order zero
bound use the proof and corollary locators specified above.

| Local input | Locator | SHA-256 prefix |
|---|---|---|
| [Conventions](../notes/notation.md) | Chart, orientation, blocks | F19C3033D2F3 |
| [L39](L39.md) | (L39.1) | BB7328C85D19 |
| [L38-02b](L38-02b-normal.md) | (1)–(13) | AAE96CADC374 |
| [L38-03](L38-03-audit.md) | §§1–6, (A)–(B) | 1FF5A6107DF6 |
| [L38-04](L38-04-result.md) | (1)–(3), trace norms | 4306F178054A |
| [L39-01](L39-01-physical.md) | (1)–(8), §6 | 6A88ABE208D0 |
| [L39-02](L39-02-sharp.md) | (1)–(7), §5 | A1A40C4FF444 |
| [L39-03](L39-03-audit.md) | §§1–6 | 37D17F24EB07 |
| [L39-03a](L39-03a-sharp.md) | §§1–3 | 4CB8A045E57B |
| [L13](../tex/frame.tex) | 174–209 | B24472725A08 |
| [L16](../tex/current.tex) | 123–147 | 726E074326D3 |
| [L24](../tex/transfer.tex) | 76–125, 381–384 | CD946C94DD26 |
| [L25](../tex/counting.tex) | 75–111, 174–188, 246–262, 335–347, 382–427 | 4B6C648D4DDB |
| [L26](../tex/higher.tex) | 129–154, 454–518 | A0BFF4CCCF0C |
| [L27](../tex/construction.tex) | 121–147, 582–607 | CF0679C22C1B |
| [L28](../tex/jacobi.tex) | 66–111, 153–185, 226–310, 314–330, 394–402 | 6EC8BB96984C |
| [L29](../tex/comparison.tex) | 129–201 | 55FF8359763C |
| [L31](../tex/completion.tex) | 75–113, 208–235 | 7E3A111AEA50 |
| [L33](../tex/local.tex) | 26–74, 686–700 | 3336B178A42D |
| [L34](../tex/assembly.tex) | 344–403 | A0A8C1491A0F |
| [L35](../tex/flow.tex) | 28–166, 842–894 | 7D2DE3FFE08C |
| [L37](../tex/overview.tex) | 45–135 | 8081BFC7CF03 |
