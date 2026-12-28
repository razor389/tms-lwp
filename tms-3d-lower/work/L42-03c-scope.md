# L42-03c · Independent review of the strict theorem and outline

26 December 2026 · [Card](L42.md) · [Master](../publication/main.tex)
· [Statement](../publication/sections/theorem.tex)
· [Outline](../publication/sections/introduction.tex)

**Judgment.** The abstract and the strict Cauchy statement are supported
by the specified standalone results. The signs and powers in the
displays agree. The paper is explicitly partial. The first deferred
estimate is the propagation asserted at introduction.tex:99. I found
two descriptions of the argument to correct and one hypothesis to
make explicit. In particular, interpreting lines 137–138 as control
of the entire wave error by the second cost alone gives a false
estimate on exact graphs. The joint budget in the display is sound.
This review concerns mathematical scope, without judging attribution
or changing any claim status.

## Versions examined

SHA-256 prefixes for the readings used here follow.

| File | Prefix | Locator |
|---|---|---|
| publication/main.tex | 45A8A82259D9 | 17–42 |
| publication/sections/theorem.tex | 7BA10FD03844 | 1–99 |
| publication/sections/introduction.tex | 2491B439C684 | 42–54, 61–69, 71–196 |
| publication/sections/geometry.tex | 13622645D624 | eq:chart through eq:frame-control |
| publication/sections/traces.tex | 651A0D6CA847 | lem:trace |
| publication/sections/energy.tex | 64824FCC7B06 | prop:columns |
| tex/flow.tex | 7D2DE3FFE08C | Lemma 1, §§4, 7 |
| tex/overview.tex | 8081BFC7CF03 | Theorem 1, §2, Theorem 3 |
| work/L36-05-result.md | 896141FDB35D | (1)–(4), downstream calculation |
| work/L37-04-result.md | 93966C0790A5 | (1) |
| work/L39-04-result.md | 726BCDD62D81 | (1)–(3) |
| work/L40-04-result.md | 14B3B99AE109 | (1)–(3) |

## The physical claim

For each finite $s>8/3$ put $a=s-1$, $r=\min(a,7/4)$,
$\Delta=r-5/3>0$. The slope $G=(\phi_1,\partial_z\phi_0)$
belongs to $H^a$. Under the dilation in theorem.tex:19 each datum
has the stated homogeneous factor $R^{s-5/2}$, since the spatial
$L^2$ factor is $R^{-3/2}$ and the height has an extra $R^{-1}$.
The inhomogeneous low height must still be retained. For instance,
$\phi_0=L^{-3/2}\psi(z/L)$ with $\widehat\psi$ real even smooth supported in the
unit ball, $\|\psi\|_2=1$ and $\phi_1=0$ has $\|P_0\phi_0\|_2=1$
and $\|G\|_{H^a}=O_a(L^{-1})$ for $L\ge1$, with $Q(G)\ge1$.

Choose one dyadic $R=R_*\le1/2$ by eq:fl-scale and set $T_*=R/2$.
The condition $C_0R^{r-3/2}(M+1)\le c_0\Delta^{3/4}$ uses only the
lower parameters and fixed profiles. The plane family follows from
$H^r\subset C_0$ and $Q(G)\ge q_0$. At $p_i=G(Ri)$ the velocity in
chart variables is $n_{p_i}^{-1}(f_{i,1}-\beta_{p_i}\cdot\partial f_{i,0})$
composed with $D_{p_i}^{-1}$. Thus $dt=n_{p_i}d\tau/R$,
$0<n_{p_i}\le1$, the normalized density is $\sqrt{Q/Q_{p_i}}$,
and $Q\ge3Q_{p_i}/4\ge3q_0/4$ on returning to the physical graph
([assembly](../tex/assembly.tex) A0A8C1491A0F, §4).

For $\sigma=r,a$ in eq:fl-flow,
$D_\sigma\le(1+R^{-\sigma})\|G\|_{H^\sigma}$. Since $|J|=R\le1$,
$\mathcal I(V,J)^{1/2}\le R^{\min(2\sigma-3,1)/2}\mathcal M_\sigma(V;J)$
also for differences. This proves the claimed bounds and transfers
continuity. Equation eq:fl-height treats the ball by integration of
velocity and each annulus by $\mu_j\|P_j\phi\|_2\le2\|P_j\partial_z\phi\|_2$.
The order of the supremum and square sum is preserved. No uniform
continuity or Lipschitz estimate on a top-order data ball is asserted.

For a compact cutoff $\zeta$, the reference has the required extra
$\sup_j\sqrt{1+j}\,\mu_j^{5/3}\|P_j(\zeta P)\|_2$ bound by
$\sup_j\sqrt{1+j}\,2^{-j\Delta}<\infty$. Apply
[local](../tex/local.tex) 3336B178A42D, Lemma 7, on arbitrary compact
cones in either direction with physical speed one. The competing
slope needs only the local $L^\infty_\tau H^{5/3}_z$ bound and margin
through included faces. Lemma lem:trace gives the traces by inverting
$\pi=-v/\sqrt Q$ as $v=-\pi\sqrt{1+|w'|^2}/\sqrt{1+\pi^2}$.
The common initial height fixes the remaining constant on each cone.

At any finite maximal end, failure of the displayed limit gives a
sequence with bounded lower norm and common positive margin. Each
state has the full regularity there. The same positive restart radius
then crosses the end, and uniqueness joins the pieces. This proves a
limit even if the higher norms diverge along that sequence. Persistence
uses flow.tex:882–894 with the original lower threshold throughout a
finite mesh. Neither the fixed singular center of L37 nor the pair
estimates of L39 and L40, nor their proposed extension, enter the
claim. The remark on the equality weight asserts no endpoint theorem.

## What should be clarified in the outline

The mixed norm example at lines 44–50 works. On a box containing
$[-a,a]^4$ for $a>0$, choose $x_1=-t/\delta$ for
$|t|<a\min(1,\delta)$. The sheared norm has a fixed positive lower
bound while the unsheared norm is $O(\sqrt\epsilon)$.

1. At lines 77–79 use “a smooth exact graph as in
   \eqref{eq:smooth-class} on a closed slab $I$” and keep
   $\mathcal I(q,I)\le1$. In particular $q\in C(I,H^\infty)$.
   Local smoothness and a small $H^r$ bound alone do not state the
   global Sobolev hypotheses used for frame limits and propagation.
   The physical theorem needs no such extra hypothesis.
2. Lines 90–93 suggest a direct comparison of forms by projection
   between translated tangent planes. The actual projection in
   [chords](../tex/chords.tex) B8FFB05CA7B9, eq:ch-ambient, is of
   $\mathcal X(R)-\mathcal X(P)$ onto the tangent plane of the
   smoothed graph at the first event. The kernel has zero integral
   in graph volume. The translated quantities are scalar frame
   entries and their sources, with **time and space** displacements
   (eq:ch-translations, eq:ch-source). The trace and curl cancel
   $\mathbf D\Theta$ by Codazzi and minimality at each point.
   A precise replacement is “We compare spacetime translates of
   the frame components by averaging with a kernel built from the
   projected chord of the immersion. The immersion equations cancel
   the highest derivatives in the trace and curl.” The two half
   averages still need the midpoint norm comparison.
3. At lines 137–138 put $U=M_k^2|D|/\lambda$ and
   $\mathcal V=(\lambda/M_k)\mathcal J_k(D)$. Suggested wording is
   “The first two terms together bound the accumulated wave error
   at cost $O(\sqrt{U\mathcal V}+\mathcal V)$ for normalized input.
   The second also enters the angular estimate.” Indeed
   $U\mathcal V=M_k|D|\mathcal J_k(D)$ in
   [error](../tex/error.tex) 8433DCA10741, eq:err-wave.

### Test of the second cost in isolation

Use a purely spatial tilt $p=(0,p_1,0,0)$, $p_1\ne0$, so
$n_p=1$ and $\ell_1=p_1/\sqrt{1+p_1^2}$. Take $M_k=1$, fixed
dyadic $\lambda\ge2$ and $F(0)=\epsilon f$, $F_t(0)=0$ with $f$
real even Schwartz, Fourier support in $|\xi|<1/2$ and
$(f_{22}+f_{33})(0)\ne0$. A nonnegative nonzero radial Fourier bump
suffices. [Construction](../tex/construction.tex) CF0679C22C1B,
Lemma 4, supplies exact smooth perturbations with margin $3Q_p/4$
and $O_m(\epsilon)$ slope in every fixed $H^m$ on the common slab.
On a sufficiently short fixed symmetric piece about zero, zero is
an admissible anchor. In fact $\Lambda_0(0)\asymp\epsilon$ and
$|\Lambda_0(t)-\Lambda_0(0)|\lesssim\epsilon|t|$ by the solved time
row and Bernstein. Here $U$ is fixed small, $\mathcal V=O(\epsilon^2)$,
and $k=0$ is also the boundary choice for small $\epsilon$.

At the anchor $h=dh=0$ and $u=x\cdot\omega$. At $x=0$ we have
$q=v=0$, $V=(1,\omega)$, $c=\ell_{\rm sp}\cdot\omega$.
For $S=(\mathbf D^v)^2u$ we have $S_{ij}=-c\epsilon f_{ij}$
and $S(V,\cdot)=0$, whence
$$
 \square_{\mathbf g}\widetilde u(0,0,\omega)
 =-\epsilon c\big(\Delta_x f-\omega^T\partial_x^2 f\,\omega\big)(0).
$$
This has a fixed nonzero sign near $\omega=(1,0,0)$. Take a smooth
nonnegative unit $L^2_\xi$ input of the positive sign in that cap
inside the plateau of the annular cutoff of eq:err-waves.
The principal defect vanishes at the event. The imaginary part of
the normalized wave error there has magnitude $\gtrsim\epsilon$.
This persists on a fixed smaller spacetime box. Indeed, the solved
row bounds finitely many spacetime derivatives of $q$ by $O(\epsilon)$,
and at fixed cutoff the smooth ray ODE and its differentiated
equations give the same bound for derivatives of the phase difference
from the flat phase, through order three, by Gronwall from the
anchor. Thus the wave error has first derivatives $O_\lambda(\epsilon)$
there. Its $L^1_D L^2_x$ norm is at least $c_\lambda\epsilon$.
This defeats an $O(\mathcal V)$ bound alone and is consistent with
the displayed joint budget.

## Independent checks of the deferred implications

The first estimate needed beyond prop:columns, in the strength
used for observation, is
$$
 \mu_j^{r-1}D_j(I)\lesssim C_j,\qquad
 D_j(I)=\sum_{l\ge0}\min(1,\mu_l/\mu_j)
 \left(\mu_l\sup_I\|P_lq\|_2+
       \sum_{\alpha=0}^3\sup_I\|P_l\partial_\alpha q\|_2\right).
$$
Its diagonal term gives line 99. [Propagation](../tex/propagation.tex)
38C7D1A39BB5, Lemma 3, with $\omega_l=2^{-|l-j|/8}$ controls the
weighted square sum from either face. The two decay rates after
division by the weight are $2-r-1/8$ and $r-1-1/8$, both at least
$1/8$. Cauchy–Schwarz gives the display including the ball.
A bare uniform $H^r$ bound does not justify exchanging supremum and
summation. A different unit weighted block active at each of $m$
disjoint times costs $\sqrt m$ in the path norm.

For $V=H_vdu=b_v^{-1}L_v$, the ambient null tangent is
$\mathcal E_vV=\mathcal E_q V-ZVh$. Its pairing with
$\mathcal E_q W$ is $(du+c\,dh)(W)$ and with $\nu_q$ is $-a_q Vh$.
Subtracting the spacelike normal gives tangential square
$-a_q^2(Vh)^2$. Adding $h\,dc$ gives exactly eq:defect-outline.
For $\epsilon'=\pm1$, $\rho=|\xi|$, $\omega=\epsilon'\xi/\rho$,
the normalized wave row before integration in $\rho^2d\rho\,d\omega$
is
$$
 \lambda^{-1}\left(-\rho^2 H_q(d\widetilde u,d\widetilde u)
      +i\epsilon'\rho\,\square_{\mathbf g}\widetilde u\right),
 \qquad
 \square_{\mathbf g}\widetilde u
 = H_q^{\alpha\beta}(S_{\alpha\beta}
      +2\partial_\alpha h\,\partial_\beta c+h\,\partial_{\alpha\beta}c).
$$
The contraction of $c\,\partial^2F$ vanishes by the exact equation.
For a local parallel profile of $x\cdot\omega-t$ the corrected
phase is still a function of that null coordinate and both errors
vanish. This is a local identity, without a global integrability claim.

Use one anchor per piece and the same sign within each kernel.
The aperture $\min(1,(\lambda|D|)^{-1/2})$ gives transverse radius
$\max(\lambda^{-1},\sqrt{|D|/\lambda})\lesssim M_k^{-1}$.
[Dispersion](../tex/dispersion.tex) DB6E57711D97, eq:disp-kernel,
integrated in time gives $C\lambda^2\log(1+\lambda|D|)$ for the
squared norm. Opposite signs at opposite times about the anchor on
the plane would instead give $c\lambda^3$ at coincident spatial
points. They are separate inputs. [Transfer](../tex/transfer.tex)
CD946C94DD26, Lemmas 2–3, takes the observation supremum over all
admissible forms and subintervals before absorption. Apply it to
$\lambda q$, divide by $\lambda$, square, and sum by concavity.
The coefficient is $\lambda D_j(I)^2\lesssim\lambda^{3-2r}C_j^2$.
For a flat single packet, choose unit $L^2_\xi$ input constant on
a subannulus of width comparable to $\lambda$ in a cap of radius
$c\min(1,(\lambda|D|)^{-1/2})$. Along the central ray the phase
oscillation is $O(c^2)$, giving squared observation at least
$c'\lambda^3\min(|D|,\lambda^{-1})$. This checks the short-piece
power and leaves room for the logarithm on longer pieces.

Finally write $X=\mathcal I(q,K)$, $d=|K|$. The convolution kernel
for $M_k^{-1/2}\Lambda_k$ against $\mu_l^{1/2}\|P_lq\|_\infty$
is $2^{-|k-l|/2}$, so $\sum_k\mathcal J_k(K)\lesssim X$.
Cutting by equal increments of the additive budget handles arbitrary
bursts. For $X>0$, $2^{3k-2j}d/\mathcal J_k(K)$ increases by a
factor in $[4,16]$ per $k$. The last crossing below or at one
lies in $(1/16,1]$ and serves at most two $j$ since increasing $j$
divides the ratio by four. Both costs are then bounded by
$C\lambda^{1/3}R_j$ with $R_j=d^{1/3}\mathcal J_k(K)^{2/3}$.
For no crossing take $k=0$ or $k=j$, bounding the costs by
$d/\lambda$ or $\mathcal J_j(K)$ respectively, and put $R_j=0$.
Use $k=0$ also if $X=0$. This gives the asserted $\ell^{3/2}$ norm.

For $\theta=2r-3\in(1/3,1/2]$, $y^{-\theta}\log(1+y)$ is bounded.
The ball costs $O(d C_0^2)$. The excess count costs
$\lambda^{1/3-\theta}=\lambda^{-2\Delta}$ before the logarithm.
Hence by sequence Hölder and $\|C\|_6\le\|C\|_2\lesssim e$,
$$
 X\lesssim d^\theta e^2+
   \Delta^{-1}d^{1/3+2\Delta}X^{2/3}e^2 .
$$
Young's inequality cubes the second coefficient, giving precisely
lines 170–171. Taking $e\le c\sqrt\Delta$ improves both temporary
bounds by continuity from either face. A gap-uniform quadratic
estimate follows at $e\le c\Delta^{3/4}$. At equality the pairing
requires the stated weighted $\ell^6$ envelope. One high velocity
block of fixed $H^{5/3}$ size costs $\sqrt{1+j}$ times that size,
so this calculation supplies no unweighted endpoint. See
[counting](../tex/counting.tex) 4B6C648D4DDB, Lemmas 1–3. The
arithmetic check with the parent scales.py at $s=8/3,\sigma=1/2$
also gives $\alpha=1/3$, $\beta=2/3$ and zero excess power.
