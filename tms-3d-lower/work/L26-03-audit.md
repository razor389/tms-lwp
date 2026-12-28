# L26-03 · Independent review of the higher energy and cubic sources

25 December 2026 · [Card](L26.md) · [Current](L26-01-current.md)
· [Products](L26-02-products.md) · [Manuscript](../tex/higher.tex)

I derived the signed commutator, the sorted slice and spacetime
powers, a test for the inverse estimate and order-four jets from
the statement and permitted inputs before reading the drafts.
I then checked both derivations and all seven manuscript sections.
The coordinate calculation below gives a separate check on (R8).

| Claim | Referee finding |
|---|---|
| (L26.1), Lemma 1 | Supported with the full cubic sum. The extreme terms alone fail at $m=4$. |
| Comparison, slice line of (L26.2), Lemmas 2–3 | Supported for arbitrary finite mass. The common threshold survives the inverse estimate. |
| Projected estimate, Lemma 4 | Supported at the three requested reciprocals and $1/3$, including the derivative in the ball. |
| Mixed line of (L26.2), Lemma 5 | Supported for every listed triple. Both exponent choices sum. The time power is sharp for this positive product. |
| All integer orders and continuation | Supported on an existing smooth branch. Extension requires smooth local existence at its limiting trace. |

## Quantifiers and graph

Use the plane chart of L25 §1 preserving the original time slices,
$|p|\le A_1$, $Q_p\ge q_1>0$, $Q=Q(p+C_p^Tq)\ge Q_p/2$.
Take an exact smooth slope $q=dF\in C(J,H^\infty)$ on a closed
interval $0<|J|\le1$, $2/3\le\gamma\le3/4$ and
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$.
As in the manuscript, $K\subseteq J$ means a closed **interval**
of length $h>0$, $s_0\in K$ arbitrary. The spacetime and projection
claims assume $\mathcal I(J)\le1$ at $\sigma=1/2$.
Use $dt,dx$ and positive norms on all entries. One $\varepsilon$
depending on the plane bounds, fixed cutoffs and finite observation
profiles and exponents works for all integers $m$. Constants may
depend on $m$, uniformly in $\gamma$, higher norms, frequency
truncations and interval choices. Data smallness in the strict
trace implication has a separate dependence on $\gamma-2/3$.

Write $H=\mathbf g^{-1}$, $a_q=Q^{-1/2}$ and
$U_q=H(\ell+q)$. Tangential projection gives
$\mathbf\Gamma^\rho_{\alpha\beta}=U_q^\rho\partial_\alpha q_\beta$,
normal projection gives $\Theta=a_q\partial q$ with upward normal.
L13 controls the full $\mathbf D e$ in supremum by $CB^2$.
The lapse $n=(-H^{00})^{-1/2}$ gives $T=-nH\,dt$ and
$\partial_t=nT+\beta_{\rm sh}$. By L16,
$|n-1|+|\beta_{\rm sh}|+|e-I_4|+|\varrho-1|\lesssim E(|p|+E)$,
where $\varrho=\sqrt{Q/Q_p}$ and
$dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$.

## Signed calculation

For the KRS slots
$\mathbf R_{\rho i\mu a}=\Theta_{\rho\mu}\Theta_{ia}
-\Theta_{\rho a}\Theta_{i\mu}$, commuting on a covariant
slot $i$ contributes $-\mathbf R^\rho{}_{i\mu a}$. Apply
Codazzi to the inner derivative in $\square_{\mathbf g}\Theta$
and commute once, using $\mathbf D^\nu\Theta_{\nu b}=0$.
The first slot gives $\mathbf{Ric}^\rho{}_a\Theta_{\rho b}$
and the second gives
$-(\Theta:\Theta)\Theta_{ab}+(\Theta H\Theta H\Theta)_{ab}$.
The matrix cubes cancel since $\mathbf{Ric}=-\Theta H\Theta$.
Here $\Theta:\Theta=\operatorname{tr}(H\Theta H\Theta)$.
An affine graph has zero source. On a local horizontal null wave
$F=f(t-x^1)$ one has $Q=1$ and rank-one null $\Theta$ with zero
signed square even where its positive norm is large. This is a
local sign test only.

For any covariant $Z_I$ write $I_b^\rho$ for replacement of slot
$i_b$ by $\rho$. Expanding the commutator first on $Z$ and then
on $\mathbf D Z$ gives
$$
 \begin{aligned}
 (\square_{\mathbf g}\mathbf D Z)_{aI}
 -(\mathbf D_a\square_{\mathbf g}Z)_I
 &=\mathbf{Ric}^\rho{}_a\mathbf D_\rho Z_I\\
 &\quad-\sum_b\left(
 2\mathbf R^\rho{}_{i_b\mu a}\mathbf D^\mu Z_{I_b^\rho}
 +(\mathbf D^\mu\mathbf R^\rho{}_{i_b\mu a})Z_{I_b^\rho}\right).
 \end{aligned}                                                     \tag{A1}
$$
The derivative slot uses $H^{\mu\nu}\mathbf R^\rho{}_{\nu\mu a}
=-\mathbf{Ric}^\rho{}_a$. For $V_r=\mathbf D^{r-1}\Theta$
the new products in passing from $r$ to $r+1$ have indices
$(1,1,r+1)$ and $(1,2,r)$. Metric compatibility increments one
index on the previous cubics. Thus $\square_{\mathbf g}V_{m-1}$
has total index $m+1$. For $W=V_{m-1}$ the exterior derivative of
$G_{A,\nu}=(\mathbf D_\nu W)(e_A)$ has the curvature action on
$W$ of indices $(1,1,m-1)$, plus the antisymmetrization of
$(\mathbf D_\nu W)(\mathbf D_\mu e_A)$ over $\mu,\nu$.
The divergence adds the trace of the same frame expression.
Every column occurs and the outer covector slot stays free.
This gives (L26.1) by L13 with $|V_m|\simeq_m |G|$.

## Independent order-four test

For the jets of L8-03 (R8) and manuscript §6.1 use real
bandlimited Schwartz displacement and velocity both equal to
$\delta(x^1)^2\psi/2$ with $\psi=1+O(|x|^4)$ even. L13 §3.1
constructs the exact graph for $R d_*\le(\log 2)/2$ with fixed
data radius $R\ge1$. The Fourier support of term $j$ is bounded
by $Rj$ and its norm at a fixed sufficiently small amplitude
decays geometrically. This gives the Taylor expansion in amplitude
with remainders in every fixed Sobolev order, including time rows
by the solved system. The flat linearization and uniform analytic
coefficient bounds apply on the whole plane family. Thus
$E+\sup B=O(\delta)$ and the timelike margin holds.

Here is a direct coordinate check on the horizontal plane. Write
$x=x^1$ just in this calculation. The linear height has jet
$$
 f=(x^2+t^2)/2+tx^2/2+t^3/6+O(|(t,\mathbf x)|^6).
$$
By parity the slope is $\delta\,df+O(\delta^3)$.
Raise indices of $f$ with the flat dual. Set
$P=f^\mu f^\nu f_{\mu\nu}$, $R_f=f^\mu f_\mu$,
$U=f^\mu f_{00}f_{\mu0}$, $W_f=f^\mu f_{00}f_{\mu00}$.
Then $\square_{\rm flat}F=\delta^3P+O(\delta^5)$ by the graph
equation. Expanding the two covariant time derivatives directly,
$$
 (V_3)_{0000}=\partial_t^4F-\delta^3
 \left(\tfrac12\partial_t^2(R_f f_{00})+2\partial_t U+3W_f\right)
 +O(\delta^5).
$$
At the origin $q=0$, $\mathbf\Gamma=0$, $\partial\mathbf\Gamma
=O(\delta^2)$ and $V_3=O(\delta^3)$, so the cubic coefficient
of the rough wave there equals that of the flat wave. With
$f_t=t+(t^2+x^2)/2$, $f_x=(1+t)x$ to the needed orders I get
$$
 \left(\partial_t^4P,\ -\tfrac12\square_{\rm flat}\partial_t^2(R_f f_{00}),
 -2\square_{\rm flat}\partial_t U,\ -3\square_{\rm flat}W_f\right)(0)
 =(30,-18,-28,-6).
$$
Their sum is $-22$. This calculation avoids commuting the wave.

On any tilt $q(0)=0$, so $H(0)=m_{\rm flat}^{-1}$. For
$r=z=a_0\delta$ the leading diagonal of $\Theta$ is $(r,r,0,0)$
and $S=\mathbf D\Theta$ has $S_{000}=S_{011}=z$ up to permutation
at linear order. The linear fourth and fifth height jets vanish.
Also $\partial_1\log a_q=-\ell_1\delta$ and the two lower slots
contribute $-2a_0\ell_1\delta^2$, giving
$S_{111}=-3a_0\ell_1\delta^2$ exactly. In (A1) for $\Theta$,
the derivative of the signed wave contributes $-6r^2z$,
the Ricci row $-r^2z$ and the other curvature rows $-4r^2z$.
The curvature derivative selects the antisymmetric pair $00$.
Differentiating this tensor cubic in direction zero replaces
either leading $\Theta$ by its pattern with $r$ replaced by $z$.
Terms with $\mathbf D S$ are $O(\delta^4)$, and the curvature
derivative in (A1) on $S$ also selects the pair $00$.
The frame error is $O(\delta^4)$ since $V_4=O(\delta^2)$.
Consequently the divergence component is
$-22rz^2+O(\delta^4)$ while $B^2|G|+|\Theta|^2|V_3|=O(\delta^4)$.
This disproves that truncation. Retaining $|\Theta||V_2|^2$
repairs the missing size.

## Positive norms and one slope threshold

Set $D^{[m]}=\|\partial_x^m q\|_2$ with all ordered derivatives.
The exact time rows $\partial_tq_i^{\rm sp}=\partial_iq_{\rm t}$
and
$H^{00}\partial_tq_{\rm t}=-2H^{0i}\partial_i q_{\rm t}
-H^{ij}\partial_iq_j^{\rm sp}$ have $-H^{00}\ge1/2$.
They reduce every $V_r$ to bounded coefficients times
$R_s=\prod_{b=1}^d\partial_x^{s_b}q$, $s_b\ge1$, $\sum s_b=r$.
Every derivative either adds one to an order or inserts a new
first derivative. Applying these rows before projection retains
the terms $\partial_i A^i(q)$ in a low return of $A^i(q)\partial_iq$.
The top spatial rows start with $a_q\partial_x^r q$ in all four
last components.

Extend the annular differences to $k\in\mathbb Z$ and set
$d_k=\|\dot P_kq\|_\infty$, $x_k=\mu_k^{1/2}d_k$.
Then $\sum d_k\lesssim E$, $\|x\|_{\ell^2}\lesssim B$.
For $k\le0$ use $\dot P_k(q_0+q_1)$ with $\mu_k^{3/2}$
from $L^2$ or bounded kernels from $L^\infty$. For $d\ge2$
sort $k\ge l\ge\cdots$ and retain one derivative on $l$.
The bound $\mu_k^r\|\dot P_k q\|_2\lesssim_r D^{[r]}$
leaves $2^{l-k}d_l$ and $d-2$ summable factors. This proves
$\|R_s\|_2\lesssim_r E^{d-1}D^{[r]}$ and the upper comparison.
Use the same estimate on $\partial_x W$ before contraction with
the frame for $\|w\|_6\lesssim_m D^{[m]}$ by the spatial
Sobolev inequality. In L26-02 the alternative log convexity
step has the right sign since $l(r-l)$ has second difference
$-2$ and $Z_l^2\le C_r Z_{l-1}Z_{l+1}$.

For the reverse direction $C_m E<1$ would lose uniformity.
I checked the ray estimate after the slice dilation setting
$D^{[m]}=1$ for $D^{[m]}>0$. The three quantities
$\|q\|_{\dot H^{3/2}}$, $\|\partial_xq\|_3$ and
$\sup_x\int |x-y|^{-2}|\partial_xq(y)|\,dy$
are invariant. The last costs $CE$ using $L^2$ outside unit
distance and $L^{10/3}$ inside before dilation, since
$8/5<5/3$ and $20/7<3$. Only scale invariant bounds and
homogeneous relations persist. For $p_r=2m/r$ and $r<m$,
$\|V_r\|_{z_r}\lesssim_m1$ with $z_1=3$, $z_r=2$ otherwise,
using the solved rows then interpolation of orders $3/2,m$.
The different choice $z_r=(2m-1/2)/r$ in L26-01 also works.
Its Bernstein order $3/2+r(1-3/(2m-1/2))$ lies strictly
between $3/2$ and $m$ for $1\le r<m$.

At each center, at least half the rays have bounded integral
of $|\partial_xq|$ by the potential bound. Gronwall on them
costs $C_m$ for the spatial derivative of the whole array,
including its time slots. Averaging the distant value over
$R<d<2R$ and the positive source over $0<s<2R$ gives kernels
$C_m R^{-3}$ and $C_m |x|^{-2}$ on the ball of radius $2R$,
respectively. In Young's inequality the second kernel needs
exponent $2m/(2m-1)<3/2$. Thus for $Y_r=\|V_r\|_{p_r}$,
$$
 Y_r\lesssim_m R^{-3(1/z_r-1/p_r)}
                 +R^{1-3/(2m)}Y_{r+1}.
$$
Even at $m=2$ both powers before inserting the minus sign are
positive. If $Y_m\to0$, first take an upper limit then $R\to\infty$
successively, obtaining $Y_r\to0$ for every $r$.
Differentiating $\partial_iq_\nu=a_q^{-1}(V_1)_{i\nu}$
spatially gives products of $V_s$ of total index $m$.
Hölder would give $1=D^{[m]}\to0$. This proves the uniform
reverse comparison for each $m$ on the same ball. The zero
case follows directly from the upper estimate.

For a cubic from (L26.1) there are $d\ge3$ differentiated
factors of total order $m+1$. At ordered frequencies $k\ge l\ge i$
and all remaining indices $\le i$, keep one derivative on each
of $l,i$ and transfer the rest to $k$. Even for negative indices
the cost is at most $\mu_k^{m-1}\mu_l\mu_i$. Placing $L^2$ at
$k$ leaves the majorant
$$
 C_m D^{[m]} E^{d-3}
 \sum_k\left(\sum_{l\le k}2^{-(k-l)/2}x_l\right)^2
 \lesssim_m D^{[m]}B^2 .                                         \tag{A2}
$$
This includes all high returns to the ball. The first bound
of (L26.2) follows without any time count.

## Projection and exact time powers

Take $Y(a)=L^{1/a}_K L^z_x$, $1/z=1/2-a$. From L25 at
$\sigma=1/2$, both signs and stationary modes already included,
the ordinary cost at output $P_j$, $j\ge1$, is
$$
 \lambda^{2a}\min(N_j,\lambda h)^a
 \lesssim \lambda\psi_j(a),\qquad
 \psi_j(a)=h^{a/3}\lambda^{7a/3-1}
                \min(1,(\lambda h)^{2a/3}).
$$
Here $N_j\lesssim1+(\lambda h)^{1/3}$. The input sizes are
$\mathcal E_K(G)$ for each unrestricted one-form and $D_j(K)$
for $\lambda q$. Smoothness gives finite input before using the
estimate. No frequency support of $G$ is needed. The ancillary
cap calculation in L26-02 agrees with L22–23, with
$d\xi=\rho^2d\rho\,d\omega$ and cap squares summed inside the
same-sign kernel. There is no new orthogonality assumption.

The spatial equation for $w$ includes $C_iw$ with $C_i$
inserting $e^{-1}\mathbf D_i e$ in each slot.
The L13 product gives $\|C_i\|_3\lesssim_m E$ since
$\sum_l(\|\partial_xq_l\|_3+\|q_l\|_\infty
\|\partial_x\mathsf S_lq\|_3)\lesssim E$, and the connection
adds $O_m(|\partial_x q|)$ in the spatial row. Also
$\|C_i\|_\infty\lesssim_m B^2$. After inverse gradient and
projection these give $\lambda^{3a-1}$ and
$\lambda^{3a-2}B^2$ times $C_mD^{[m]}$ using $w\in L^6$,
since $a\ge1/3$ in this step. L26-02 gets the first cost by
subtracting the projected $G_i$ term, another valid bound.
With $\eta_j=\min(1,\lambda^{-1/2}B)$, $1/a>2$ gives
$$
 \|\eta_j^2\|_{L^{1/a}_K}\le\|\eta_j\|_{L^{1/a}_K}
 \le\min(h^a,\lambda^{-a}\mathcal I(K)^a),\qquad
 \lambda^{3a-1}\min(h^a,\lambda^{-a})\le\psi_j(a).
$$
The last inequality is equality for $\lambda h\le1$, with
slack $(\lambda h)^{-a/3}$ in the ratio otherwise. It permits
arbitrarily many disjoint bursts subject to the mass bound.

For $\partial_x^{m-1}q$ undo the frame in the spatial rows at
order $m$. Project $A(q,e)G_i$ and $A_s(q)R_s$ with $d\ge2$,
$\sum s_b=m$. Telescoping the L13 factors bounds coefficient
increments by $C_m\min(1,|y|^{1/2}B)$ using
$\sum_l\min(1,\mu_l |y|)^2/\mu_l\lesssim |y|$ for $l\ge0$.
Young with kernel exponent $1/(1-a)$ gives
$$
 \|[P_j,A]Z\|_z\lesssim_m\lambda^{3a}\eta_jD^{[m]},
 \qquad Z=G_i\ \text{or}\ R_s .
$$
The commutator can have arbitrary output. The enlarged inverse
is bounded on all $L^z$ inputs at cost $C/\lambda$.
For $P_jR_s$ alone the top input frequency $M$ obeys
$2mM\ge\lambda/2$ by support, and a second normalized input
costs $\sum_{\mu_l\le M}(\mu_l/M)^{s_2}d_l\lesssim M^{-1/2}B$.
The sum over larger $M$ converges even for complete cancellation
of the high inputs. Together with the undifferenced bound
$\|R_s\|_2\lesssim_m D^{[m]}$ this gives the same projected cost.
In L26-02 (9) one may also sum increments since
$\sum_M\min(1,M|y|)M^{-1/2}\lesssim|y|^{1/2}$.

This proves the requested projection at $28a=11,12,13$ and
$a=1/3$. The inhomogeneous ball uses $L^6$ and $h^a$.
For $j\le0$ the homogeneous top input
$\mu_j^{m-1}\dot q_j$ costs $C_m h^a\mu_j^{3a-1}\mathcal E_K(G)$
by Bernstein. The lower input $\mu_j\dot q_j$ costs
$Ch^a\mu_j^{1+3a}(b_0+b_1)$. This agrees with
$\psi_j(a)\mu_j^{1-\gamma}\widetilde c_j$ for
$\widetilde c_j=\mu_j^{1+\gamma}(b_0+b_1)$ there and
$\widetilde c_j=c_j$ for $j\ge1$. L25 gives
$\|\widetilde c\|_{\ell^2}\lesssim H_\gamma(K)$.

## Ordered sum and concentration

As in (A2), order the indices breaking ties by slot. Apply
spatial Hölder before time Hölder, summing every extra factor
at that time by $\sum d_l\lesssim E$. For the three largest,
the time reciprocals add to one and the spatial reciprocals
add to $1/2$. For $\Delta=\gamma-2/3$ the following powers
come directly from the projected bounds.

| Time reciprocals on $k\ge l\ge i$ | Top | Middle | Third |
|---|---|---|---|
| $(11,8,9)/28$ | $-1/12$ | $-\Delta$ | $1/12-\Delta$ |
| $(1,1,1)/3$ | $-2/9$ | $1/9-\Delta$ | $1/9-\Delta$ |

For each of the last two columns,
$\mu^{-\Delta}\min(1,(\mu h)^{2a/3})\le h^\Delta$ on both
sides of $\mu h=1$ since $0\le\Delta\le1/12<2a/3$.
The geometric remainders are $2^{-(k-i)/12}$ and
$2^{-(k-l)/9-(k-i)/9}$, respectively. Either is bounded by
the first. Summing $k\ge l$ leaves $C2^{-(l-i)/12}$.
Young on $\widetilde c_l,\widetilde c_i$ gives precisely
$C_m h^{1/3+2\Delta}H_\gamma(K)^2\mathcal E_K(G)$.
The unshifted neutral choice $(3,2,2)/7$ alone would leave
an infinite $k$ sum with $l=i$ fixed at $\Delta=0$.
This is a failure of that majorant only.

In the tests of §6.2, the conjugate pair of bumps has nonzero
first-axis derivatives of every order at zero before and after
unit annular projection by $\Re(\mathrm i^r e^{\mathrm i\pi/4})\ne0$.
On $[0,d_*/\lambda]$, scaling the exact slope as
$q^\delta(\lambda t,\lambda x)$ with
$\delta=\eta\lambda^{1/2-\gamma}$ gives
$E\simeq H_\gamma(K)\simeq\eta$ and $B^2\lesssim\lambda\delta^2$
by the scaled $L^2,H^4$ bounds and L19. The mass is $O(\delta^2)$.
The unscaled limit of $V_r/(\delta\lambda^r)$ follows in
$C_t(L^2\cap L^\infty)$ from the slope series. Summing the same
dyadic bounds gives $e-I_4=O(\delta)$. A common open set for
the finitely many nonzero leading components supplies the lower
bounds. The fixed annular multiplier preserves the convergence.
For L26-01 the corresponding open set exists by analyticity
on the axis and nontriviality of each specified derivative.
The three scales are
$$
 \mathcal E_K(G)\simeq_m\delta\lambda^{m-3/2},\quad
 \|P_jw\|_{Y(a)}\simeq_m\delta\lambda^{m-5/2+2a},\quad
 \left\|\prod_b|V_{r_b}|\right\|_{L^1_K L^2_x}
 \simeq_m\delta^3\lambda^{m-3/2}.
$$
This saturates the stated time power. At equality the example
uses the mass hypothesis directly. The weighted trace can grow
like $\eta\sqrt{1+j}$. In the reverse dilation of L26-02,
$R\downarrow0$ and $\alpha=\delta R^{3/2}$ on $[0,1]$ give
$\|P_0 q\|_{Y(a)}/\mathcal E_K(G)\gtrsim_m R^{3a-m}\to\infty$,
confirming the need for the derivative in the ball.

## Current and continuation boundary

Use L16 for $Z=G_A$, stress $S=Z\otimes Z-\mathbf g H(Z,Z)/2$
and $\mathfrak j=-S^\sharp(e_0)$. The upper face contributes
$\varrho\mathfrak j^0dx=S(T,e_0)d\mu_g\simeq |Z|^2dx$.
The signed divergence is
$-Z(e_0)\mathbf D^\nu Z_\nu-Z^\alpha e_0^\beta(dZ)_{\alpha\beta}
-S^{\alpha\beta}\mathbf D_\alpha(e_0)_\beta$.
Summing and using (A2) bounds the absolute mass derivative by
$C_mB^2$ times the mass. Integrate in either direction and
absorb the extra source factor $1+C_m\mathcal I(K)$ in the
exponential. L16 Lemma 2 supplies order zero by conservation
and order one by the Codazzi columns. These also recover every
inhomogeneous norm.

Independently, L19 with unit weights has margin
$1-\gamma\ge1/4$, so $H_\gamma(I)\lesssim E$ under mass at
most one. This step keeps the time supremum inside the square
sum. For a numerical test, disjoint unit peaks at distinct
indices give a square sum of suprema growing linearly in the
number of peaks even though the instantaneous square sum is
one. After substitution in eq:hi-absorb the coefficient of
the source norm is at most $C_m(\tau+\tau^{1/3})$ on
$|I|+\mathcal I(I)\le\tau$. Choose this at most $1/2$.
The common cuts in both directions number at most
$2+(h+\mathcal I(K))/\tau$. Hence the alternative proof also
avoids an order-dependent smallness condition.

L25 Lemma 3 on each existing interval from either face gives
$E+H_\gamma(J)\lesssim e_{\rm in}$, $Q\ge3Q_p/4$ and mass at
most one for $e_{\rm in}\le c\sqrt\Delta$ when $\Delta>0$.
Indeed its gap loss is $C\Delta^{-3}h^{1+6\Delta}e_{\rm in}^6$.
At equality it requires small $e_{\rm in}$ and the weighted
$\ell^6$ norm in manuscript §7. The integer bounds and solved
rows now give a Cauchy slope in every spatial $H^k$ at an
open end, with the limiting height obtained by integrating
$q_{\rm t}$. All time derivatives match on gluing.

I found no unsupported inference inside the a priori claims.
The first missing implication beyond them is, for general
compatible smooth limiting data inside the coefficient ball,
$$
 \exists\,\tau>0,\quad q\in C([-\tau,\tau],H^\infty),\quad
 q(0)=q_*,\quad \partial_t q=A^i(q)\partial_i q,\quad dq=0 .
$$
A concrete test for a construction is a common positive time
and uniform $H^3$ bound for symmetric regularizations with
compatible initial slopes, followed by convergence and recovery
of the curl constraint. The special series has time tied to its
Fourier radius in L13. There is no conclusion here on rough
uniqueness, comparison of distinct graphs, or unweighted
endpoint mass from the trace.

## Versions and locators

| File | Checked scope | SHA-256 prefix |
|---|---|---|
| [Card](L26.md) | (L26.1)–(L26.2) and return to graph | 2AE752F6CB97 |
| [Conventions](../notes/notation.md) | Plane chart, KRS slots and norms | F19C3033D2F3 |
| [Current draft](L26-01-current.md) | (1)–(12) and continuation | B3373FAC76FD |
| [Product draft](L26-02-products.md) | (1)–(13) and ball test | 1EE92BB4E90C |
| [Manuscript](../tex/higher.tex) | §§1–7, Lemmas 1–5 and both exact tests | A0BFF4CCCF0C |
| [L13](../tex/frame.tex) | §1.2, Lemma 1, eq:frame-slope, §3.1 | B24472725A08 |
| [L14](../tex/source.tex) | eq:src-solved, §1.2 | 002E316EA05A |
| [L16](../tex/current.tex) | §1.1, Lemmas 1–2, eq:cur-div | 726E074326D3 |
| [L19](../tex/propagation.tex) | eq:pr-weights, Lemma 3 eq:pr-after | 38C7D1A39BB5 |
| [L22](../tex/error.tex) | eq:err-phase, eq:err-waves, eq:err-rows | 8433DCA10741 |
| [L23](../tex/dispersion.tex) | §2 eq:disp-kernel and eq:disp-set | DB6E57711D97 |
| [L24](../tex/transfer.tex) | eq:trf-goal, Lemmas 2–3 | CD946C94DD26 |
| [L25](../tex/counting.tex) | §§1–4, eq:cnt-opt, eq:cnt-fields, eq:cnt-times, eq:cnt-envelope, eq:cnt-finite, eq:cnt-trace, eq:cnt-gap | 4B6C648D4DDB |
| [Earlier audit](L8-03-audit.md) | (R8) as a test | 91B95F5D37CD |
| [Earlier synthesis](L8-04-result.md) | (3)–(4), (12), (17) as leads | 0100205AC34C |
| [Jacobi](M0-09-result.md) | (2)–(4) as leads | 7400816B4E6F |
