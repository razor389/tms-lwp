# L33 · Local comparison against rough graphs on physical cones

26 December 2026 · [Card](L33.md) · [Manuscript](../tex/local.tex)
· [Offline copy](../review/2026-12-26-local.html)
· [Extension](L33-01-extension.md) · [Target](L33-02-target.md)
· [Local distance](L33-02b-localdual.md)
· [Fresh review](L33-03-audit.md) · [Dual review](L33-03b-dual.md)

**Verdict.** Accept (L33.1)–(L33.2), Lemmas 1–7 and the
sharpness statements in their stated classes. The first
referee checked §§1–5, including the final two clarifications
to the block test and launch threshold. The independent
dual review checked §§6–9 and the use of the preceding lemmas.

## Comparison and propagation of equality

Use physical $X=(\tau,z)$, $P^i=d_X\phi^i$, positive norms in
$dz,d\tau$ and the distributional equation
$\partial_\alpha(Q(P^i)^{-1/2}m^{\alpha\beta}P^i_\beta)=0$
with a uniform timelike margin $Q(P^i)\ge q_*>0$ on compact
subcylinders, up to included faces. For $5/3\le r\le7/4$,
$\rho=r-3/2$, use
$$
 A_r(V)=\|V\|_{H^r}+1_{\{r=5/3\}}Z(V),\qquad
 Z(V)=\|(\sqrt{1+l}\,2^{5l/3}\|P_lV\|_2)_{l\ge0}\|_{\ell^6}.
$$
Omit $Z$ at positive gap. For both solutions assume local
essential bounds on $A_r(\zeta P^i)$ with compact spatial
cutoffs. Take the representatives of Lemma 1. Then for
$W=\phi^1-\phi^0$, $d=|\tau_1-\tau_0|<R$,
$$
 \begin{aligned}
 \|d_X W(\tau_1)\|_{L^2(B_{R-d})}
     &\lesssim\|d_X W(\tau_0)\|_{L^2(B_R)},\\
 \|W(\tau_1)-W(\tau_0)\|_{L^2(B_{R-d})}
     &\lesssim d\,\|d_X W(\tau_0)\|_{L^2(B_R)} .
 \end{aligned}                                                     \tag{1}
$$
Use a common cutoff equal to one on $B_{4R}$, with bound
$M$ on the intervening cylinder, and
$C_{\rm ext} M R^\rho\le\varepsilon_r\min(c_{30}/C_0,c_{31}/C_1)$,
$R\le1/2$. See eq:loc-size for the propagation, chart and
threshold constants. Here $\varepsilon_r=\sqrt{r-5/3}$ for
$r>5/3$, one at equality. The comparison constant is uniform
in the radius, direction of time, plane separation and higher
norms. The top local slope topology improves to $C A_r$ and
$C^1 H^{r-1}$. The speed and height time power are sharp.

For **equal traces**, it suffices that both slopes are locally
essentially bounded in $H^{5/3}$ with the same margin hypothesis
and only the reference obeys
$$
 \operatorname{ess\,sup}_\tau\sup_{l\ge0}
      \sqrt{1+l}\,2^{5l/3}\|P_l(\zeta P^0)(\tau)\|_2<\infty .         \tag{2}
$$
Then agreement of the full slopes propagates on any physical
unit speed cone in their common domain, in either time direction.
The height difference is one constant on the cone, fixed by
the height trace. A strict $H^{s-1}$ reference for any $s>8/3$
or a weighted reference at equality supplies (2). No mass
or extra weighted bound on the other slope is required for
agreement. There is no unrestricted endpoint construction here.

## Calculation

The signed time flux is $-P_{\rm t}/\sqrt Q$. Its inverse
with the spatial slope fixed gives time traces by the mixed
curls, and the solved system follows in local $C L^2$.
Uniform $H^r$ bounds first give weak top continuity.
After subtracting the tangent height and velocity at each
launch, let $E$ be the rescaled compatible perturbation in
eq:loc-height. For $k=\lfloor\log_2(1/R)\rfloor$,
$$
 d_i^r(E)\lesssim R^\rho\sum_{l\ge0}2^{-|l-k-i|/6}d_l^r(\zeta P),
       \qquad d_l^r(V)=2^{rl}\|P_lV\|_2 .                           \tag{3}
$$
Use centering at low frequencies and two derivatives at high
output. The differentiated cutoff times the height remainder
is bounded in $H^2$ by radial integration and the gradient.
At equality the output sixth power norm with $\sqrt{1+k+i}$
still costs $R^{1/6}Z(\zeta P)$. Thus the Sobolev term gains
$(1+k)^{-1/6}$ and each fixed block gains $(1+k)^{-1/2}$.
The separated packet list of L33-01 §4 attains the Sobolev
factor. A single input at $2k$ prevents any extra logarithmic
gain for the full weighted norm.

For smooth spatial convolution $S$ at $\eta=2^{-j}$ with
compact kernel of integral one as in Lemma 3, the interior
residual is the restriction of
$f_j=S\mathcal F(p+V)-\mathcal F(p+SV)$ on a small global
extension. With $e=\|V\|_{H^r}$,
$$
 \|f_j\|_2\lesssim (|p|+e)e^2\eta^{2r-5/2},\qquad
 \|f_j\|_{\dot H^{-1}}\lesssim (|p|+e)e^2\eta^{11/6}.               \tag{4}
$$
The first estimate has the squared envelope refinement
of eq:loc-error. In the covariance move the derivative to the
lower input, estimating any total derivative by the product
in $L^2$. The remaining $L^{6/5}$ sum in eq:loc-return
includes all low outputs. A compact kernel has no assumed
flat multiplier neighborhood.

For (1) launch toward a fixed target at every intermediate
time with the full physical shear and one restart margin.
The restricted data are independent of the exterior.
Use L30 for the remaining duration after a signed advance
and the upper right derivative bound of eq:loc-step. The
comparison constant occurs once before convolution is
removed. L31 identifies each solution with the completed
flow locally and yields the asserted top continuity.

## Localizing the short comparison

Use one common plane at the initial center under (2).
On $1/2\le b\le1$ the distance $N_b$ in eq:loc-distance
measures the height modulo constants in $L^2(B_b)$ and
the velocity against compact tests of gradient norm one.
For radial distance $t>0$ outside the sphere reflect both
scalars to $b-it$ with coefficients $(-10,40,-45,16)$,
$i=1,2,3,4$, and cut off in a fixed collar. Then
$$
 \sum_i c_i(-i)^k=1\quad(k=-1,0,1,2).
$$
The nonnegative moments match two derivatives. The inverse
moment makes the adjoint velocity test vanish on the sphere.
Thus $N_b$ controls the global negative norm of a compatible
extension, which is also bounded on $L^2,H^2$ in the
respective norms. Summing the two block bounds gives
uniform boundedness on L32's $R_j$ in eq:loc-window.
Approximate the reflection smoothly, preserving the original
values on a small exterior collar. L32 Lemma 3 and L30
Lemma 1 now give eq:loc-short for smooth data on one plane.

In elapsed rescaled time $a$, compare the smoothed difference
in $D(a)=N_{1-\eta-a}(V_j^1(a)-V_j^0(a))$. Compact kernel
support gives $D(0)=0$ from agreement on the unit ball.
If $D(a)\le2^{-\theta j}$, $16/9<\theta<11/6$, the weighted
block differences of the reflections through $a_1j$ cost
$O(\sqrt{1+j}\,2^{(8a_1/3-\theta)j})$ for
$2/3<a_0<a_1<3\theta/8$.
The reference supplies (2) on the lower blocks, and
smoothing controls the high restart weight. The fixed
exterior collar covers the expanding base for negative
advances at each fixed $a,j$. Comparison as in (1) using
the second norm of (4) gives
$$
 D(t)\le C_4 D(s)+C_4(t-s)2^{-11j/6},
                     \quad 0\le t-s\le1/(1+j).
$$
Take $b_*\le1/4$ with $b_*\log_2 C_4<11/6-\theta$.
The count $1+(1+j)b_*$ gives a strict improvement.
After passing to the limit on interior balls, subdivide
a compact physical cone for equality only.

## Boundary and handoff

The exact lacunary null wave of §9 has continuous local
$H^{5/3}$ slope but no finite weighted block supremum
on any ball. The dual review shows how a uniform low
block bound on the smoothed launches would contradict this
example. It does not disprove uniqueness. With unequal traces
under (2) alone, (1) is still open.

For [L34](L34.md) take physical input slope $G$ at order
$a=s-1$, scale $R$ and local extensions $E_i$ about
$p_i=G(Ri)$. The next manuscript estimate is
$$
 R^{3-2a}\sum_{i\in\mathbb Z^3}
      (|p_i|^2+\|E_i\|_{H^a}^2)
      \stackrel{?}{\lesssim}_a\|G\|_{\dot H^a}^2+
                                 R^{-2a}\|G\|_2^2 .
$$
Retain the cell square sum inside the weighted frequency
norm. Patching, time suprema and normalized mass have
separate summation requirements.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L33.md) | (L33.1)–(L33.2) | BEB53F0AE701 |
| [Manuscript](../tex/local.tex) | §§1–9, Lemmas 1–7 | 3336B178A42D |
| [Extension](L33-01-extension.md) | (1)–(6) | 4867128DF40C |
| [Comparison](L33-02-target.md) | (1)–(9) and §6 | 11F2E23D0273 |
| [Local duality](L33-02b-localdual.md) | (1)–(11) | A55B711461D8 |
| [Audit](L33-03-audit.md) | §§1–5 | 43C2F9570411 |
| [Dual audit](L33-03b-dual.md) | Local distance, short comparison, (D1) | 01F6CEAE9632 |
| [Balls](../tex/balls.tex) | Lemmas 1, 3, eq:ball-room | 349BA2C1F077 |
| [Strong flow](../tex/completion.tex) | Lemma 1, eq:lim-regularity | 7E3A111AEA50 |
| [Short flow](../tex/uniqueness.tex) | Lemma 3, eq:path-window | 6963A4D21C4D |
