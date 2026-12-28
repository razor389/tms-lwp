# D46 · Observation of the Codazzi field

24 December 2026 · [Question](D46.md) · [§30](../review/D46.pdf#page=225) · [TeX](../tex/codazzigrid.tex) · [Next calculation](D47.md)

## Result and hypotheses

[Theorem 30.1](../review/D46.pdf#page=225) gives
[(29.21)](../review/D46.pdf#page=224), including the stronger
$\ell^{4,2}$ norm. The graph is smooth, exact and timelike
in the [normalized harmonic chart](../review/D46.pdf#page=6).
Assume $|p|\le A_1$, $Q_p\ge q_1$, $0<|J|\le1$,
$q=dF\in C(J,H^\infty)$, $E=\sup_J\|q\|_{H^{4/3}}\le e_*$
and $\mathcal I(J)=\int_J B^2\,dt\le m_*$. Here
$B^2=\sum_l\mu_l\|q_l\|_\infty^2$. Use full frame components
$w_{ab}=\Theta(e_a,e_b)$, $V=(w,\Theta,\partial q)$ with
the time derivatives, and the same sequence on every subinterval,
$$
 b_l=\mu_l\sup_J\|q_l\|_2+\sum_{\gamma=0}^2
             \sup_J\|\partial_\gamma q_l\|_2,\qquad
 D_j=\sum_{l\ge0}\min(1,r\mu_l)b_l,\qquad r=\mu_j^{-1}.
$$
For $j\ge1$, $\lambda=\mu_j$, take $I\subset J$ closed,
$0<|I|$, $\max(|I|,\mathcal I(I))\le\delta r^{1/3}$.
With $U_j=(P_j V,\lambda q_j)$, closed cells of length $r$,
empty suprema zero, and any finite positive observation
measure $\mu$ on $I$, we obtain
$$
\begin{aligned}
 \left\|\left(\sup_{I\cap C_k}\|U_j(t)\|_\infty\right)_k
     \right\|_{\ell^{4,2}}&\lesssim\lambda D_j,\\
 \big\|\|U_j(t)\|_\infty\big\|_{L^{4,2}(\mu)}
      &\lesssim\lambda m_r(\mu)^{1/4}D_j,\\
 \|U_j\|_{L^4_I L^\infty_x}
      &\lesssim\lambda^{3/4}\min(1,(\lambda|I|)^{1/4})D_j .
\end{aligned}
$$
Here $m_r$ is the largest mass in a closed window of length
$r$. The source always uses $dt,dx$. The constants are
independent of the grid, higher norms, truncations and
$1/3\le\sigma\le7/8$. The threshold choices depend only
on the fixed plane family, cutoffs and profiles.

## Two derivations

| Step | Proof and dependency |
|---|---|
| Low and high inputs | [pp. 227–228](../review/D46.pdf#page=227) split the spatial derivative of the slope inside the full solved map [(21.3)](../review/D46.pdf#page=85). The ball costs the low input bound. The high part is estimated in $L^2_x$ even if it returns to low output. The partial frame uses [(11.8)](../review/D46.pdf#page=36) and the Gram derivative [(22.5)](../review/D46.pdf#page=95). |
| Average | [p. 229](../review/D46.pdf#page=229) uses [(29.13)](../review/D46.pdf#page=215), including both slots in [(27.2)](../review/D46.pdf#page=165) and one factor of $\varrho$ in $dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$. Use [(19.1)](../review/D46.pdf#page=75) with [(19.8)](../review/D46.pdf#page=76) for the projected coordinate output on each half. |
| Fixed profile | [pp. 230–234](../review/D46.pdf#page=230) project the full column in the conservative system and freeze the coefficients at $P=(t,x)$. The matrix $A=e(P)$ stays fixed for all spatial points of the comparison. The spatial flux and the chord errors retain $\alpha_k=(|p|+E)\gamma_k$ with a linearly growing spatial weight. Invert the multiplier of the average on the annulus before evaluating at $x$. |
| Spatial disk | [pp. 237–238](../review/D46.pdf#page=237) use the subtracted column of [§16](../review/D46.pdf#page=60) and the fixed displacement bounds [(23.2)](../review/D46.pdf#page=105). The source kernel annihilates constants at each original time. The two outward signs pair with the two traces to give the same positive disk term. |
| Coordinate outputs | [p. 235](../review/D46.pdf#page=235) estimates both inverse commutators by the same input split. Spatial annular inversion works on each entry of $q_j$, including $P_j\partial_t F$. For $r>c_*|I|$ the cell count is bounded and the spatial kernel estimate suffices. |

The conservative computation is especially sensitive to the
choice of column. In [(30.11)](../review/D46.pdf#page=230)
$J^0=I_3$ and $J^i=-E_{0i}-E_{i0}$. The equations give
the negative trace and the two $0i$ curls. Passing to
divergence form adds $\varrho\sum_a J^a(\mathrm{Div}_{\mathbf g}e_a)w$.
The added term is controlled directly by the full covariant
derivative bound and [(30.8)](../review/D46.pdf#page=227).
This avoids applying the translation theorem to an extra source
outside its statement. With $U=P_jw$ and
$Z=(M^0(P))^{-1}P_j(M^0w)$ the time remainder is $Z-U$ at the
two ends. The only derivative of a remainder in
[(30.13)](../review/D46.pdf#page=231) is spatial. At cell length
$r$ its $\lambda$ cost cancels under integration. Both time
directions and the stationary mode occur in
[(30.17)](../review/D46.pdf#page=233).

[D13d](D13-profile.md) uses a small fraction $\eta$ of the
cell and absorbs a neighboring supremum with coefficient
$C\eta+C_\eta E$. The present fixed profile reproduces all
three flat modes by [(29.11)](../review/D46.pdf#page=213).
Freezing the projected evolution with the same matrix as the
chord gives a smooth invertible perturbation on the output
annulus. No neighboring supremum remains. The disk proof
retains the parameter dependence of [D13b](D13-recovery.md).
Here the Taylor estimate [(19.10)](../review/D46.pdf#page=77)
uses five derivatives of the profile in nine real parameters.
The square mean is taken after moving the suprema inside
the positive integral. Only the profile is differentiated.

## Losses that would invalidate the argument

- After Bernstein and normalization by $r$, a slice error
  $\delta_pD_j$ from [(29.12)](../review/D46.pdf#page=214)
  could cost $\delta_p(2+|I|/r)^{1/4}D_j$, up to order
  $\delta_p r^{-1/6}D_j$. Equations
  [(30.5)–(30.6)](../review/D46.pdf#page=226) use
  $r\Lambda_j\lesssim Er^{1/3}$ and bounded overlap of
  the enlarged windows, leaving
  $(\delta_p r^{1/6}+\mathcal I(I))D_j$.
- Only after closing the estimate, [(30.21)](../review/D46.pdf#page=236)
  replaces $1/6$ by $1/3$. Coarser cells repeat
  $O(\lambda/\mu_l)$ times. Above $j$ the number of pieces
  is $O((\mu_l/\lambda)^{1/3})$. The union bound adds squares,
  giving the factor $(\mu_l/\lambda)^{1/6}$. The weights
  remaining on the two sides decay at rates $5/12$ and $1/6$.
- The ordinary fourth power estimate alone cannot give the
  claimed Lorentz index. For $v_k=k^{-1/4}$, $1\le k\le n$,
  the ratio of the two norms grows like $(\log n)^{1/4}$.
  The argument uses the measure estimate on each closed
  half and includes both midpoint values.

## Sharpness and review

[Proposition 30.2](../review/D46.pdf#page=239) realizes the
loss $(1+\log^+(\lambda |I|))^{1/\alpha-1/2}$ for
$1\le\alpha\le2$ in $L^{4,\alpha}(I,dt)$
and on every grid, for every scalar entry on a single exact
graph. One broad sector centered in a window of large mass
gives a separate example for each observation measure.
At $p=0$ the data size $E_{\sigma,0}$ can be fixed small.
The tilted examples use the reduced size
$\epsilon/\max(1,\lambda |I|)$.

The construction checks two issues beyond the flat test.
First, the radial oscillation of the earlier sectors costs a
summable relative $C c_0^{-2}R^{-3m/4}$ at separation $m$.
Keep the common coefficient $N^{-1/2}$ for the level intervals
even for the last sector. Its actual coefficient one supplies
the ordinary fourth norms. Second, the short existence interval
in [§21](../review/D46.pdf#page=89) alone would be insufficient.
The scaled degree expansion [(30.28)](../review/D46.pdf#page=242)
works because $D\beta^{m-1}$ is small, with $m=3$ horizontally
and $m=2$ otherwise. The error and time integral are checked
on [pp. 243–244](../review/D46.pdf#page=243) without using
the proposed Cauchy theorem.

Independent derivations covered the disk calculation, the
fixed profile and the exact graph tests. Three further
independent referee passes checked those arguments separately.
Their checks of the additional divergence term, the order of
projection and parameter evaluation, and the duration of the
exact examples are incorporated above. No unresolved objection
to this conditional step was found. No new external theorem
enters this calculation. The earlier estimates remain subject
to human review.

The [reader](../review/D46.html) and [linked PDF](../review/D46.pdf)
are rendered from the [expanded TeX](../review/D46.tex) with
local KaTeX and Chromium. The project checks test powers,
algebra and file consistency. They do not validate a proof.
Native TeX compilation and human verification remain pending.

## First open estimate

[D47](D47.md) asks for [(30.32)](../review/D46.pdf#page=246)
from small $E_{1/3,0}$ on a given smooth solution. In particular
one must obtain $\mathcal I(K)\lesssim |K|^{2/3}E_{1/3,0}^2$
without the two temporary bounds. Construction, stability,
uniqueness and continuous dependence are separate. The tests
above give no necessity result for $7/3$ in local well-posedness.
