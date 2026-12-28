# D40 · The chord on short time intervals

24 December 2026 · [Original question](D40.md) · [Section 24](../review/D40.pdf#page=117) · [TeX](../tex/thin.tex) · [Next question](D41.md)

## Estimate on every short window

[Proposition 24.1](../review/D40.pdf#page=117) proves (23.27)
with the two endpoint values alone. Work on the smooth exact
graph of [§21](../review/D40.pdf#page=84) in the normalized
harmonic chart, with $|p|\le A_1$, $Q_p\ge q_1>0$,
$0<|J|\le1$, $E=\sup_J\|q\|_{H^{4/3}}\le e_*$
and $\mathcal I(J)=\int_J B^2\le1$. Write $P=(t,x)$,
$R=(t',y)$, $B_P=B(t)$, $B_R=B(t')$, $t,t'\in J$,
$|R-P|\le C_0r$, $C_0\ge2$, $r=2^{-j}$, $j\ge1$.
The frame at each differentiated endpoint is the full frame
of [§11](../review/D40.pdf#page=33). Only the projection
at $P$ uses the frame through $j$.

For any closed interval $W\subset J$ containing $t,t'$ with
$|W|\le 2C_0r$, put $B_*=\min_W B$ and $D=r^{-1}\int_W B$.
Then for $c=0,1,2$, uniformly including singleton windows,
either time order and one-sided derivatives at a face,
$$
 |\Xi_c|=|(e_c^P+e_c^R)\vartheta|
 \lesssim\min\{E^2r^{-1/3}, B_P^2+B_R^2,
                    B_*^2+D(B_P+B_R)\}.
$$
On $W=[t,t']_*$ the stronger cost
$B_*^2+(|t'-t|/r)(B_P^2+B_R^2)$ is available. The argument
uses no lower bound for $|J|/r$.

### The length that matters

The use of $D_A\le D$ in [(13.6)](../review/D40.pdf#page=42)
would fail if a subwindow with radius $d>|W|$ were assigned
length at least $d$. Restrict the supremum to
$0<d\le\min(r,|W|)$, calling it $D'_A$, set to zero if
$|W|=0$. Then
$$
 D_A=\max(D'_A,B_*),\qquad
 D'_A\le\min\{D,\min(1,|W|/r)B_A\}.
$$
Thus $D_A\le D$ holds precisely for $B_*\le D$. In
particular it holds for $|W|\ge r$. For a shorter positive
window the true mean $|W|^{-1}\int_W B$ always suffices.

- Use [(13.2)](../review/D40.pdf#page=41) from any minimizer
  of $B$ on $W$ at levels $k\le j$. The ball comparison
  requires only $|s-\sigma|\le 2C_0/\mu_k$. The coefficient
  derivative in the true time row after integration by parts
  uses $\|\partial_x q\|_2\lesssim E$, including high inputs
  returning to the ball. The connection costs the square sum
  $\sum_{k\le j}\mu_k^{-1}\Lambda_k(\sigma)^2\lesssim B_*^2$
  before and after the differentiated Gram normalization.
- [Above the cutoff](../review/D40.pdf#page=118), use the
  same minimizer if $r_k>|W|$ and the minimum on the subwindow
  of radius $r_k$ otherwise. The slope tail costs
  $C\sqrt r(B_*+\sqrt{B_A D'_A})$. For the height tail
  the spatial inverse derivative costs $r_k$, giving
  $C r^{3/2}(B_*+D'_A)$ without a norm on the height.
- [Project before summing](../review/D40.pdf#page=119).
  The normal part of the tail acquires a second slope
  difference by (13.13). The moving projection contributes
  $-\mathsf A_j(e_c(P))r\vartheta$ and
  $+a_v^2m^{-1}\widehat e^T(\partial_{e_c(P)}s_j)^T\epsilon_F$.
  This gives (24.6) with opposite constant columns which
  cancel. The same calculation with the spatial $E$ bounds
  gives the first power in (24.2).

For $|W|>0$, [(24.8)](../review/D40.pdf#page=120) replaces
both endpoint values by $|W|^{-1}\|B\|_{L^{2,1}(W)}^2$.
The disjoint rearrangement intervals $(r_k/2,r_k)$ pay for
the high tail. Consequently $(|W|^{-1}\int_W B^p)^{2/p}$
suffices for each fixed $p>2$.

## Coverage, orientation and mass

[Proposition 24.2](../review/D40.pdf#page=121) uses
$0<\eta<1/16$, $8\eta r\le|J|$ and only
$E(|\kappa|+E)\le c\eta$ with $\kappa=\ell_0$.
The time row of the transition costs $C(|\kappa|+E)d_k(t)$
since $U_0^0=-\kappa$. Gram normalization adds $O(E^2)$.
The spatial rows only need $O(E)$ closeness. Contraction
on the actual displacement box gives
$\eta r/2\le\iota(t'-t)\le3\eta r$, $|y-x|\le r$.
Both orientations keep $R$ strictly inside the slab,
including at the midpoint. In particular $E^2\le c\eta$
suffices for any purely spatial tilt. A comparison using
all coordinate rows may still involve $E(|p|+E)$.

[The necessity test](../review/D40.pdf#page=124) at the outer
face uses compatible data supported in the unit frequency ball.
At $P$ the trace is null for $m^{-1}$, with
$v=\epsilon a(dt-\iota\omega\cdot dx)$, $\epsilon$ the sign
of $\kappa$ chosen positive at zero. Put $b_0=v(U_0)$.
The nilpotent Gram correction is exact. For a fixed nonzero
profile point $z_*=|z_*|\omega$,
$$
 \iota\widehat e^0{}_{\rm sp}z_*
   =-|z_*|a\left(\frac{|\kappa|}{1+b_0}+\frac{a_v^2}2 a\right).
$$
The height error is $O(ar^2)$ at any possible preimage.
For all sufficiently small $r$ this forces
$\eta\gtrsim a(|\kappa|+a)$ and $E\simeq a$. This is a
uniform necessity for coverage over the class of graphs
in this frame. Other projections and individual graphs
may have different requirements.

[The oriented density](../review/D40.pdf#page=122) uses
$dV_{\mathbf g}(R)=\varrho(R)\,dt'\,dy=n\,dt'\,d\mu_g$.
For $\zeta=q(R)-v$ the determinant gives
$\mathfrak J^2=1+a_v^2H_v(\zeta,\zeta)/(1+\zeta(U_v))^2$.
The determinant is positive and the contraction signed.
The time support has length $O(\eta r)$. Applying (13.5)
on each slice proves (24.13) for every $\sigma\in W_t
=J\cap[t-C_0r,t+C_0r]$. This cancels the factor $\eta^{-1}$
in the profiles. [Corollary 24.3](../review/D40.pdf#page=123)
gives
$$
 \mathcal M_j^\iota=|m_{\psi_0}-1|+|m_\psi|+|\alpha|
   \lesssim r^2\min_{\sigma\in W_t}\Lambda_j(\sigma)^2,
 \qquad
 \sum_{8\eta r_j\le |J|,\ j\ge1}r_j^{-1}
     \sup_x\mathcal M_j^\iota(t,x)\lesssim B(t)^2.
$$
For the sum choose $\sigma=t$ before using (11.3).
With $m_{\psi_0}\ge1/2$, $\alpha=m_\psi/m_{\psi_0}$
and $\mathcal T1=0$, [(24.32)](../review/D40.pdf#page=131)
follows by (23.26) on each half. Absorb $\varrho(R)$
once in the kernel. Integrate the source at fixed displacement
before integrating in the displacement box.

## Sharpness on exact smooth graphs

[Proposition 24.4](../review/D40.pdf#page=126) uses the velocity
$a f(x/r)$ on a zero height trace with $a=c_3\eta r^{1/3}$.
The fixed unit-scale series in §21.4 followed by dilation
gives $E\simeq ar^{-1/3}$ and $B\simeq ar^{-1/2}$ throughout
$|J|=8\eta r$. The Fourier support $2<|\xi|<3$ of $f$ kills
all initial cutoffs through $j$. The moving projection
contributes $O(a^3\eta)$ to $r\Xi_0$. The positive root in
(24.24) gives
$$
 r\Xi_0^0=\frac{a^2}{2Q_p}(f(z_*)^2-1)+O(a^2(a+\eta)).
$$
The two mass errors have leading coefficients
$-(2Q_p)^{-1}\int g f^2$ at order $a^2$ for $g=\psi_0,\psi$.
Both integrals are positive since the Fourier transform of
$f^2$ is nonnegative and $\cos(3/2)>0$. This attains both
powers of $r$ and the mass quotient. Here $W=J$ gives
$D(B_P+B_R)\lesssim\eta a^2/r$ against $|\Xi_0^0|\gtrsim a^2/r$.
Multiplying $D$ by $r/|W|$ on short windows is optimal in order
if the term $B_*^2$ is omitted.

[Proposition 24.5](../review/D40.pdf#page=129) fixes $r,\eta$
and uses a sum of $M$ disjoint pairs of blocks with coefficients
$a/n$, $1\le n\le M$. Choose $a$ **after** $M$ by §23.9 for
both signs of time. With $S_M=\sum_{n\le M} n^{-1}$,
$$
 r|\Xi_0^0|\gtrsim a^2 S_M^2,\qquad
 B_A^2+|J|^{-1}\int_J B^2\lesssim_{r,\eta} a^2 S_M .
$$
Take $A$ away from the focus and interchange the endpoints
for the other choice. The linear low cutoffs vanish at all
times, so the moving projection is $O_M(a^3)$ before dividing
by $r$. This rules out every ordinary mean through exponent
two, even with one prescribed endpoint retained. The optimal
Lorentz index is open. Neither example tests a threshold
for local well-posedness.

## Audit and remaining question

Three independent AI derivations covered the window, the
projection and volume, and the concentration tests. Three
fresh AI referee passes reviewed the upper estimates,
the volume and necessity test, and the two sharpness
families. All supported the implications under the named
inputs. The revised text spells out the exact relation
$D_A=\max(D'_A,B_*)$ and uses $d_l\lesssim a\mu_l r$ for
$l\le j$ in the scaled example. The uniform kernel estimate
$d_l\lesssim a$ by itself would lose $j+1$ in the unweighted sum.

The [finite checks](../tools/check.py) cover short and singleton
windows, both geometric sums, 64 rational null slopes and tilts,
the signs and the separated bands. The [PDF](../review/D40.pdf)
was printed from the [offline reader](../review/D40.html).
Its 131 pages retain the starting pages of §§1–23 in D39.
Native LaTeX compilation remains untested. The AI reviews
and consistency checks leave human verification open.

The next manuscript estimate is [(24.33)](../review/D40.pdf#page=131).
[D41](D41.md) separates sharpness at fixed cutoff from a possible
bound by the full $B(t)^2$. The thin commutator, propagation
from a face and the nonlinear theorem remain pending.
