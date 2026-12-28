# D63 · Energy flux on physical cones

24 December 2026 · [Question](D63.md) · [Manuscript](../review/D63.pdf#page=584) · [TeX](../tex/physicalcones.tex) · [Next](D64.md)

## What is proved in Section 47

The sharp side inequality [(46.45)](../review/D62.pdf#page=583)
and comparison for smooth strict graphs hold in both time
directions. For the larger distributional class of
[(46.2)](../review/D63.pdf#page=562), comparison at the first
graph's speed holds under the additional reference bound
[(47.56)](../review/D63.pdf#page=605). This bound fails
for some strict exact graphs at $7/3$. The proposed general
theorem is still open in this manuscript.

## Orientation, measures and optimal speed

Let $t=t_0+\iota l$ with $\iota=\pm1$ and let $\omega$ point
out of a section moving with signed inward speed $c$. In
[Theorem 47.1](../review/D63.pdf#page=584), $f=\phi-\widetilde\phi$,
$H=\mathbf g^{-1}$, $e=S(T,T)$,
$r^2=g^{-1}(\omega,\omega)$, $N=-\iota g^{-1}\omega/r$.
For $\zeta=c\,dt+\iota\omega_i dx^i$ the [balance](../review/D63.pdf#page=586)
uses $\sqrt Q J^0=\sqrt A e$ and
$$
 \sqrt Q\,\zeta(J_f)\,dS_x
  =\left(\frac n2((Lf)^2+(e_2 f)^2)+\frac{c-c_\iota}{r}e\right)
       d\mu_\gamma,\qquad
 c_\iota=\iota\beta\cdot\omega+nr.
$$
Here $dS_x$ is Euclidean length and
$d\mu_\gamma=\sqrt A\,r\,dS_x$. At equality raising $-\zeta$
gives $rL$. For $du=-\zeta$ at that point $b=1/r$.
Only the transversal derivative drops out. Lowering $c$ fails
on covectors annihilating $L,e_2$. The difference of the
two inverses in [(47.3)](../review/D63.pdf#page=585)
uses their product with the metric difference. Interpolating
slopes could cross $Q=0$. The smooth bulk bound uses spatial
derivatives of **both** slopes.

The support value of the elapsed velocity ellipse in
direction $-\omega$ gives the speed including possible
negative values. A fixed center and a transported center
generally give different [optimal radii](../review/D63.pdf#page=588).
[Exact characteristic fronts](../review/D63.pdf#page=589)
attain the threshold even with data agreeing on a ball.

## Interior of the domain of dependence

[Proposition 47.2](../review/D63.pdf#page=590) concerns one solution
for all times, tips and signs. Over a plane $\Phi$ choose
$(0,\epsilon\psi^{12})$, where $0\le\psi\le1$ is smooth
with compact support. Then $\iota(\phi-\Phi)(\iota l,x)>0$
exactly on $\{\psi>0\}+l\mathcal V_\iota(p)$ for $0<l\le1$.
At a given tip let $a$ be the maximum of $\psi$ on the closed
backward ellipse. The positive linear term costs at least
$c_\psi l\epsilon a^{14}$. A global quadratic error would
lose the assertion near the frontier as $a\downarrow0$.
Truncate the initial velocity in an $O(a)$ neighborhood of
the ellipse. Its $H^4$ norm is $O(\epsilon a^8)$, so that the
speed changes by at most $O(\epsilon a^8)$ for the truncated
solution. Use **that** solution first in smooth comparison
on [(47.22)](../review/D63.pdf#page=592). The recovered height
error is $O(l^2\epsilon^2 a^{16})$. The case $a=0$ follows
by comparison with the plane. The slope test
[(47.24)](../review/D63.pdf#page=593) uses a separate
perturbation for each chosen open part of the base.

The needed construction is [Theorem 32.1](../review/D63.pdf#page=261)
with the constant conversion [(2.3)](../review/D63.pdf#page=6),
[(44.3)](../review/D63.pdf#page=521) at order five and the
[trace norm](../review/D63.pdf#page=511). The disk multiplier is
derived directly. No rough physical comparison is used.

## Strictness from one time face

[Proposition 47.3](../review/D63.pdf#page=595) applies to a single
graph in the trace class. Use $h=\sqrt A$, $Y=z/h$, $w=v/h$.
The strict-region density $E=h/n$ solves
$\partial_t E=\operatorname{div}(\beta E)$. With
$m_+=\|(\iota w\operatorname{div}Y)_+\|_\infty$ on a shrinking
ball, put $\lambda=\min_{\overline B_0}n^2(t_0)\exp(-2\int m_+)$.
The positive part of $\lambda-n^2$ multiplied by $E$ satisfies
[(47.30)](../review/D63.pdf#page=595). This avoids any flow
of rough characteristics. Stop before first contact, then use
continuity of $n^2$. Integrability prevents contact from a
strict base. The argument never assumes an energy identity
across a contact measure.

The [interior example](../review/D63.pdf#page=580) attains the
lower bound up to first contact. The rate on the incoming side
is $m_0|t|^{m_0-1}\cot(|t|^{m_0})$ with maximum at $\sigma=0$.
It belongs to weak $L^1$ in time. The physical Jacobian
also permits every prescribed finite spatial exponent for a
suitable power $m_0$. Neither replacement suffices. The
[shift divergence criterion](../review/D63.pdf#page=597) controls
both $h$ and $1/n$. These are bounds on a given graph and
do not assert continuation of its Sobolev norms.

## Relative energy and the boundary sign

[Proposition 47.4](../review/D63.pdf#page=599) uses the two rows
$U=nB,V=wB$ with $B=(h^{-1},Y)$. The six entries of
$\mathsf U=E(U,V)$ are conserved on strict patches, with
fluxes from [(47.36)](../review/D63.pdf#page=598). The constant
entry matters for coercivity. With the reference coefficients
$S_*=\operatorname{sym}\partial^\circ V$, $d_U=\partial^\circ\cdot U$,
$d_V=\operatorname{tr}S_*$, $\partial^\circ=(0,\partial_x)$, put
$$
 \mathcal Q(X,Z)=X\cdot S_*X+Z\cdot S_*Z-d_V|X|^2+d_U X\cdot Z.
$$
The reference time derivatives are the gradient of this
form at $(U,V)$. The normalized spatial flux contracts to the
same form at the second pair. Subtraction gives the
[exact error](../review/D63.pdf#page=602)
$$
 D=\tfrac12\widetilde E(|\delta U|^2+|\delta V|^2),
 \qquad
 \partial_t D-\partial_iG_i=\widetilde E\mathcal Q(\delta U,\delta V).
$$
The growth coefficient involves only reference derivatives.
For this current the elapsed velocity
$-\iota G/D$ lies in the **second** velocity ellipse.
Replacing that speed directly by the first fails even
on pairs of close planes. At the first speed the negative
part of the side term is at most $C D^2/\widetilde E$.
The [two-plane test](../review/D63.pdf#page=604) gives an excess
asymptotic to $w^2s^4/(2n^2)$ for fixed $0<w<1$.

[Theorem 47.5](../review/D63.pdf#page=605) needs a strict
reference with $|S_*|+|d_U|\in L^1_lL^\infty_x$ on a fixed
collar. The comparison graph may start in the full trace
class without a prescribed lower margin. First obtain
$\partial_x w,\operatorname{div}Y$ in the same space from
curl and the auxiliary component $V_0$. At each center
freeze $D_zY$ once for all scales. Subtract consecutive
harmonic replacements for this same matrix. The summable
$r_j^\gamma$ in [(47.60)](../review/D63.pdf#page=607) gives
a logarithmic modulus with coefficient linear in the
integrable bound. The [displaced boundary](../review/D63.pdf#page=608)
gains a strict excess over the reference speed. Up to first
exit it also dominates the second speed. Zero initial
energy rules out exit and one exhausts the original tube.
No regularity of a characteristic foliation is required.

## Limits and review

The first unavailable implication for unrestricted comparison
by this argument is the reference bound
[(47.56)](../review/D63.pdf#page=605). [Exact null waves](../review/D63.pdf#page=610)
with $Q=1$ converge to a plane at order $7/3$ at rate
$N^{-1/12}$ while the positive relative growth ratio against a
fixed second plane costs $N^{1/12}$. A single cusp wave with
$5/6<\alpha<1$ has infinite spatial supremum on crossing
slices. These are tests of a pointwise method with different
initial data. They imply no loss of uniqueness.

Independent derivations checked the orientation, optimal plane
speed, smooth support argument, contact rate and relative current.
The comparison with [D21a](D21-flux.md) agrees after converting
the time orientation and boundary measure. Separate referee
passes checked the localized remainder, the strict stopping
argument, the exact row identity and fourth power, the frozen
matrix estimate, the absolutely continuous displacement and the
wave tests. The last review led to recording the fixed second
plane for the cusp and making the finite exponent explicit.
No external estimate is imported here. The arithmetic tests
include 126 directed and relative flux cases with rational data.
These tests and the agent reviews leave independent human
verification pending.

[D64](D64.md) starts with [(47.64)](../review/D63.pdf#page=612).
Transfer stability and restart to physical small perturbations,
then compare constructed extensions by smoothing on a common
smaller base. General local distributional comparison, gluing
and the proposed large data conclusions require separate steps.
