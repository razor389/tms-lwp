# L30-04 · Smooth comparison on shrinking physical balls

26 December 2026 · [Card](L30.md) · [Manuscript](../tex/balls.tex)
· [Offline copy](../review/2026-12-26-balls.html)
· [Cones](L30-01-cones.md) · [Paths](L30-02-paths.md)
· [Fresh review](L30-03-audit.md) · [Next](L31.md)

## Verdict

Accept (L30.1)–(L30.2). On $X=(\tau,z)$ let
$\phi^i=c_i+p^i\cdot X+f^i$ be the smooth exact solutions
from the two compatible physical slope perturbations
$w^i=d_X f^i(0)\in H^\infty$. For $i=0,1$ take
$|p^i|\le A_1$, $Q(p^i)=1-(p^i_{\rm t})^2+|(p^i)'|^2\ge q_1>0$.
Fix $2/3\le\gamma\le3/4$, $\Delta=\gamma-2/3$ and impose
$$
 \begin{aligned}
 Z(w)&=\|(\sqrt{1+j}\,\mu_j^{5/3}\|P_jw\|_2)_j\|_{\ell^6},\\
 A_\gamma(w)&=\|w\|_{H^{1+\gamma}}+\mathbf1_{\Delta=0} Z(w),\\
 A_\gamma(w^i)&\le c\varepsilon_\gamma,\qquad
 \varepsilon_\gamma=\begin{cases}\sqrt\Delta&\Delta>0,\\1&\Delta=0.\end{cases}
 \end{aligned}
$$
Omit the $Z$ term entirely for positive gap. For
$\tau_0,\tau\in[-1,1]$, $d_*=|\tau-\tau_0|<R$ and
$B_R=B(z_*,R)$ arbitrary, put $W=\phi^1-\phi^0$. Then
$$
 \begin{aligned}
 \|d_X W(\tau)\|_{L^2(B_{R-d_*})}
   &\lesssim\|d_X W(\tau_0)\|_{L^2(B_R)},\\
 \|W(\tau)-W(\tau_0)\|_{L^2(B_{R-d_*})}
   &\lesssim d_*\|d_X W(\tau_0)\|_{L^2(B_R)} .
 \end{aligned}                                                     \tag{1}
$$
Use positive component norms, $dz,d\tau$ and the full
slope, including the two plane contributions. The constants
and one sufficiently small $c$ depend only on $A_1,q_1$ and
fixed profiles.

## What the cone proves

For any two $C^2$ timelike solutions through the closed cone
use $\mathbf g=\mathbf g_0$, $P=d_X\phi^0$,
$H_i=\mathbf g_i^{-1}$ and $T=-nH_0\,d\tau$.
Harmonic graph coordinates give
$\square_{\mathbf g}W=(H_0-H_1)^{\alpha\beta}\partial_{\alpha\beta}\phi^1$.
For the stress $S$ of $d_X W$ and
$\mathfrak j=-S^\sharp T$, the moving side at $\tau_0+\epsilon h$,
$\epsilon=\pm1$, contributes
$-\sqrt Q\,a(\mathfrak j)\,dS_z$ with $a=d\tau+\epsilon\,dr$,
$r=|z-z_*|$. With $A=a(T)$, $D=|\nabla r|_g$,
$N=-\epsilon\nabla r/D$, $L=T+N$, $\underline L=T-N$,
$$
 \begin{aligned}
 A&=(1-\epsilon\beta\cdot\partial_z r)/n>0,\qquad
 A^2-D^2=Q^{-1}(P_{\rm t}-\epsilon P'\cdot\partial_z r)^2,\\
 a(\mathfrak j)&=\tfrac{A+D}4|LW|^2+
 \tfrac{A-D}4|\underline L W|^2+\tfrac A2\sum_{i=1}^2 |E_iW|^2 .
 \end{aligned}                                                     \tag{2}
$$
Here $E_i$ are orthonormal section fields. The transversal
term vanishes in the null case. The time face is
$S(T,T)d\mu_g\simeq|d_XW|^2 dz$. The divergence is linear
in the difference source times $TW$ and in $S$ times
$\mathbf D T$. Thus equal slope traces give equal slopes
and one constant difference of heights throughout the cone,
without a decay assumption. Unequal traces incur an
exponential depending on the cone and the two Hessians.

Even using the **positive part of the signed divergence**
in a pointwise Grönwall argument fails. For positive spatial
tilt, Cones §5 and review (A5) realize $m_*$ separate exact
pulses of scale $\sigma=1/(2m_*)$ inside one cone. The
time integral of the spatial essential supremum of
$(\epsilon\,\partial_\alpha(\sqrt Q\,\mathfrak j^\alpha))_+/
(\sqrt Q\,\mathfrak j^0)$ where the denominator is positive
costs at least a constant times $m_*\delta$, with
$\delta=\eta\sqrt\Delta\,\sigma^\gamma$ in the strict case
or $\eta\sigma^{2/3}/\sqrt{1+|\log\sigma|}$ at equality.
The traces stay small at fixed small $\eta$ while this cost
diverges. The test concerns that coefficient alone.

## Uniform comparison

* L27 gives both physical directions of length one in the
  plane chart since $0<n_p\le1$. The chart maps annuli to
  bounded overlaps including the ball. L25 on each half
  propagates $Z^2$ by an $\ell^1$ kernel acting on $\ell^3$,
  using $(1+j)/(1+l)\le1+|j-l|$. Thus every shifted face
  allows the L29 comparison with a fixed reserve in the
  enlarged family $Q(p)\ge q_1/2$.
* If $h=|p^1-p^0|\ge\sqrt{2q_1}$, small perturbations
  give $h/2\le|d_XW|\le3h/2$ on every slice. Compare volumes.
  Otherwise $Q(p_\theta)\ge q_1-h^2/4$ along the physical
  segment, and the perturbation traces form a convex segment.
  Unrestricted interpolation fails for $(2,\pm2,0,0)$,
  with $Q=-3$ at the midpoint.
* For $d_*\le1$ extend $(V,w)=(W,\partial_\tau W)(\tau_0)$
  modulo a height constant by reflection and a smooth collar.
  The volume mean gives Poincaré at cost $\sqrt6 R$ by
  integrating over pairs of endpoints. The squared collar
  cost from blending is bounded by a constant times the
  gradient energy on the double collar by radial integration.
  Fix this extension with (L30.2) to accuracy $\eta$.
  Choose a finite subdivision so each extended slope increment
  fits the reserve. On the current plane apply L29 to that
  increment. By (2) the new solution agrees in slope on the
  cone with the next graph on the path. Sum the uniform
  costs before sending $\eta$ to zero. Paths (10) shows why
  fixing the mesh first can fail. For a velocity cutoff of
  thickness $\rho$ on the unit ball the $H^{1+\gamma}$ cost
  is of order $|b|\rho^{-1/2-\gamma}$ and the weighted cost
  of order $|b|\rho^{-7/6}\sqrt{1+|\log\rho|}$.
* For $d_*>1$ restart the original graphs at the midpoint on
  the intermediate ball. Integrate $\partial_\tau W$ on the
  fixed final ball for the second inequality in (1).

Paths §5 and review §3 also give the optimal extension bound
$$
 \|(\partial_z V_*,w_*)\|_2
 \le (3\|\partial_z V\|_{2,B_R}^2+\|w\|_{2,B_R}^2)^{1/2}+\eta .
$$
Subtract the **surface mean** for this improvement. Kelvin
extension costs the interior gradient energy plus $R$ times
the squared boundary norm on the unit sphere. The latter
term is at most the interior energy by the degree decomposition.
Affine heights attain the limiting ratio by exterior harmonic
minimization. The velocity must retain its entire interior norm.
A small exact wave transverse to a spatial tilt, cut off on
the initial face, defeats every smaller speed in (1).
Nonzero initial velocity shows sharpness of the time factor.

## First open step

For smooth approximants on a fixed plane with traces Cauchy
in $A_\gamma$, test in normalized coordinates
$$
 \sup_{K\subset[-1,1]} |K|^{1-2\gamma}
   \sum_{j\ge0}\mu_j\|P_j(q^{(n)}-q^{(l)})\|_{L^2_K L^\infty_x}^2
                  \stackrel{?}{\longrightarrow}0                  \tag{3}
$$
over positive length closed intervals. Review (A7) suggests
a uniform tail test. The rough construction, agreement with
arbitrary rough competitors and covering remain separate.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L30.md) | (L30.1)–(L30.2) | 810959CC36C1 |
| [Cones](L30-01-cones.md) | (C1)–(C10), §5 | 7981D0076186 |
| [Paths](L30-02-paths.md) | (1)–(10), §§2–6 | 4DCED9FAABEC |
| [Manuscript](../tex/balls.tex) | eq:ball-target, eq:ball-side, eq:ball-collar, eq:ball-step, §5 | 349BA2C1F077 |
| [Review](L30-03-audit.md) | §§1–5, (A1)–(A7) | 6B8EE44DBD1B |
| [L25](../tex/counting.tex) | eq:cnt-prop and weighted convolution | 4B6C648D4DDB |
| [L27](../tex/construction.tex) | eq:sm-chart, eq:sm-common | CF0679C22C1B |
| [L29](../tex/comparison.tex) | eq:cmp-energy, eq:cmp-weight, §4 | 55FF8359763C |
