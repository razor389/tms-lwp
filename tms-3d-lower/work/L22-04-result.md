# L22-04 · Cauchy data and the wave error

25 December 2026 · [Card](L22.md) · [TeX](../tex/error.tex)
· [Offline copy](../review/2026-12-25-error.html)
· [Traces](L22-01-traces.md) · [Wave](L22-02-wave.md)
· [Fresh referee](L22-03-audit.md)

**Verdict.** (L22.1)–(L22.3) hold. Both traces match on the
sharp data band at an arbitrary launch time, with full complementary
energy control. The general input forcing satisfies the stronger
bound (4) below. A time tilt precludes dropping the anchor cost
even in a test with vanishing launch Hessian. This is the tenth
reviewed manuscript module for the strict theorem.

## Domain and normalization

Use exactly Section 1 of the [manuscript](../tex/error.tex).
On the original slices $y=C_p X=(t,x)$, $|p|\le A_1$,
$Q_p\ge q_1>0$, $\ell=C_p^{-T}p$, take a given smooth exact
$q=dF\in C(J,H^\infty)$ and closed $I\subseteq J$ with
$0<d=|I|\le |J|\le1$. Use $2/3\le\gamma\le3/4$,
$\delta=\gamma-1/2$, $E=\sup_J\|q\|_{H^{1+\gamma}}$,
$$
 \begin{aligned}
 &M=2^k\ge1,\quad A=\mathsf S_kF,\quad v=dA,\quad h=F-A,\qquad
 \lambda=2^j\ge\max(2,M),\qquad M(1+Md)\le C_0\lambda,\\
 &\Lambda=\sum_{l\ge0}\min(M,2^l)\|P_lq\|_\infty,\quad
 \mathcal J=\int_I\Lambda^2/M\,dt,\quad D=\sqrt{Md\mathcal J},\\
 &d\Lambda(t_*)^2\le2M\mathcal J,\quad
 K=\Lambda(t_*)+M\mathcal J,\quad R=\Lambda+K .
 \end{aligned}                                                     \tag{1}
$$
Take $E,D$ small, with constants and thresholds allowing the
plane bounds, $C_0$, cutoffs, annuli, indicated profiles and
derivative counts. Uniformity includes both time faces, all
such scales, signs, higher graph norms and launch times.
Keep one interior anchor $t_*$ and the phases even on restrictions.
No upper bound on $\lambda/M$ or smallness of $\lambda h$ or
$(\lambda/M)\mathcal J$ is required. Norms use positive components
in $dt,dx$ and unitary Fourier convention $d\xi=\rho^2\,d\rho\,d\omega$.

Write $H_v=\mathbf g_v^{-1}$, $U_v=H_v(\ell+v)$,
$a_v=Q(p+C_p^Tv)^{-1/2}$. For the future coarse optical $u$
from $x\cdot\omega$ use $V=L'_v=H_vdu=b_v^{-1}(T_v+N_v)$,
$b_v^{-1}=-T_vu$, $c=(\ell+v)(V)$, $\widetilde u=u+hc$.
Use the real smooth radial plateau $\vartheta$ on
$b_0\le|\zeta|\le b_1$, $0<b_0<b_1$, compactly supported
away from zero, $\zeta=\xi/\lambda$. Define
$$
 \begin{aligned}
 \psi_f(t,x)&=\frac{(2\pi)^{-3/2}}{\lambda}
 \sum_{\epsilon=\pm1}\int e^{\mathrm i\epsilon\rho
    \widetilde u(t,x,\epsilon\xi/\rho)}
 \vartheta(\zeta) f_\epsilon(\xi)\,d\xi,\\
 \mathcal A_t f&=(\lambda\psi_f,\mathrm i\partial_t\psi_f)(t),
 \qquad\mathcal B_t f=(\mathcal A_t f,\partial_x\psi_f(t)).
 \end{aligned}
$$
Use the direct sum input norm $\|f\|_2^2=\sum_\epsilon\|f_\epsilon\|_2^2$.

## Cauchy rows

With $\eta_*=C_\vartheta(E+D)$,
$$
 \begin{aligned}
 \|\mathcal B_t\|&\lesssim_\vartheta1,\qquad
 \|\mathcal B_t-\mathcal B_s\|\lesssim_\vartheta\min(1,\lambda|t-s|),\\
 \|\mathcal B_t\mathcal A_t^*-\mathcal M(D_x/\lambda)\|
 &\le\eta_*,\qquad
 \mathcal M(\zeta)=2\vartheta^2
 \begin{pmatrix}1&0\\0&|\zeta|^2\\\mathrm i\zeta&0\end{pmatrix}.
 \end{aligned}                                                     \tag{2}
$$
All operator norms are between the indicated $L^2$ spaces.
The exact exponential remains in both columns. Differentiate
first, then use [L21](L21-04-result.md) on the coarse factors with
nine scaled derivatives. Put $h,dh$ on the output. In the second
coordinate derivatives, $\|\partial^2 h\|_3\lesssim E$ pairs with
the $O_\vartheta(\lambda)$ operator into $L^6_x$ by interpolation.
The product pairs equal signs only and uses ten derivatives on
the smooth comparison profiles. [L22-01 (8)](L22-01-traces.md)
also allows $C_\vartheta((|\ell|+E)(E+D)+D^2)$ for $\eta_*$.
Its $E$ dependence is attained by real low returns on exact
graphs. Optimal dependence on $D$ separately is open.

Let $\Pi_l$ project sharply to the data band in $l$ components.
Put $\beta=\min(1,b_0)$ and $D_0=\operatorname{diag}(1,|D_x|/\lambda)$
on $\operatorname{ran}\Pi_2$. For any $s\in I$ and
$d_s=(\lambda w_0,\mathrm i w_1)=\Pi_2 d_s$, set
$S_s=\Pi_2\mathcal A_s\mathcal A_s^*\Pi_2$ on this range.
For $\kappa=\eta_*/\beta^2<2$ the minimum norm lift satisfies
$$
 \begin{aligned}
 f_s&=\mathcal A_s^*\Pi_2 S_s^{-1}d_s,\qquad
 \Pi_5\mathcal B_s f_s=(d_s,\partial_x w_0),\\
 \frac{\|D_0^{-1}d_s\|_2^2}{2+\kappa}
 &\le\|f_s\|_2^2\le\frac{\|D_0^{-1}d_s\|_2^2}{2-\kappa},\qquad
 \|(1-\Pi_5)\mathcal B_s f_s\|_2
 \le\frac{\eta_*\|D_0^{-2}d_s\|_2}{\sqrt{4-\kappa^2}} .
 \end{aligned}                                                     \tag{3}
$$
In particular $\kappa\le1$ suffices in the card. Left multiply
$S_s y=d_s$ by $D_0^{-2}$ and subtract the squared norm of the
compressed error before completing the square. The complementary
estimate includes the velocity and all spatial derivatives, at
the ball and arbitrarily high outputs. Real data give a real
wave by reflection in sign and frequency with conjugation.
One complex sign has rank one on the plane. Either coincident
sharp incoming edge defeats a uniform lift by the signed
dilation in Section 2.1, even with $(\lambda/M)\mathcal J\to0$.
[L22-01, cuts](L22-01-traces.md) records the projection restart
estimate and the loss in summing jumps.

## Forcing and comparison

For every input,
$$
 \begin{aligned}
 \|\square_{\mathbf g}\psi_f(t)\|_2
 &\lesssim_\vartheta (K+\lambda\Lambda^2/M^2)\|f\|_2,\\
 \|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
 &\lesssim_\vartheta (D+(\lambda/M)\mathcal J)\|f\|_2 .
 \end{aligned}                                                     \tag{4}
$$
Before the nine-derivative estimates, contract
$H_q(du+c\,dh)=V-(Vh)U_q$ with $dc$ using
$dc(V)=a_v^2\partial^2 A(V,V)$. The remaining three costs
besides $a_q^2(Vh)^2$ are
$|h|\Lambda,|h||dh|R,h^2R^2$. This gives
$C_\vartheta\lambda\Lambda^2/M^2$ for the principal operator.
For the wave row take the trace of
$(\mathbf D^v)^2 u+2\,dh\otimes dc+h\partial^2 c$ against
$H_q$. Keep rough factors outside. The exceptional term
$h a_v^2 V^0\partial_t^3 A$ in the time slot uses the
following two bounds in Section 3,
$$
 M^{-1}\|\partial_t^3 A\|_\infty\lesssim\Lambda+\min(1,\sqrt\Lambda),
 \qquad M\|h\|_\infty\lesssim K+\sqrt{(d+M^{-1})K\Lambda}.
$$
The first comes from splitting the time tilt pair. The second
uses the flat divergence equation from $t_*$, the spherical
mean formula and a split at $\sqrt{\Lambda/((d+M^{-1})K)}$
when this exceeds $M$. The cross term
$\sqrt{(d+M^{-1})K}\Lambda$ fits (4) by $M(1+Md)\le C_0\lambda$.
The [referee (R10)–(R11)](L22-03-audit.md) gives another
proof using a nondivergence source split.

The stronger **separate wave estimate** in
[L22-02 (1), (10)–(17)](L22-02-wave.md) also passes review.
It costs $C_\vartheta(K+\Lambda R/M)$ without the principal
term. For $K\lesssim1/M$ sufficiently small relative to
$1/M$ the auxiliary metric pulled back by
$y\mapsto y+m^{-1}\ell F$ leaves a cubic flux. The differentiated
kernel costs $1+L|t-s|$ at output cutoff $L$ and the residual
flux has time integral $O(K/M^2)$. The anchor density and both
orientations in (14)–(16) give
$M\|h\|_\infty\lesssim K+\sqrt{K\Lambda/M}$.
All estimates concern the original slices. The manuscript
uses only the shorter combined proof.

The exact operator test in Section 3.1 rules out
$C_\vartheta\Lambda R/M$ alone for the wave row even when
$(\mathbf D^v)^2u=0$ initially if $\ell_0\ne0$.
[L22-02 after (19)](L22-02-wave.md) also requires an anchor
contribution on every plane and attains the integrated
$(\lambda/M)\mathcal J$ order on smooth exact graphs.
Thus small $E,D$ alone do not give small general forcing.
The parallel profile identities have zero defects along the
common direction and make no finite transverse energy claim.

For a given locally $C^2$ scalar $w$ with traces $w_0,w_1$
and source $Z=\square_{\mathbf g}w\in L^1_I L^2_x$, (3)–(4)
and [L16 Lemma 1](../tex/current.tex) give, for $\kappa\le1$,
$$
 \begin{aligned}
 \sup_I\|d(w-\psi_{f_s})\|_2\lesssim_\vartheta e^{C\mathcal I(I)}
 \big(&\eta_*\|D_0^{-2}d_s\|_2+\|Z\|_{L^1_I L^2_x}\\
 &+\beta^{-1}(D+(\lambda/M)\mathcal J)\|d_s\|_2\big).
 \end{aligned}                                                     \tag{5}
$$
Use the full mass $\mathcal I(I)=\int_I\sum_l2^l\|P_lq\|_\infty^2dt$
and density $n\,dt\,d\mu_g=(a_0/a_q)\,dt\,dx$ on each side of $s$.
There is no spatial projection on the evolution.

## Next manuscript step

For $S_0=|t-s|+|x-y|>0$ the first distinct-time estimate is
$$
 \left|\{\omega\in\mathbb S^2:
 |\widetilde u(t,x,\omega)-\widetilde u(s,y,\omega)|\le\nu\}\right|
 \stackrel{?}{\lesssim}\min(1,\nu/S_0),\qquad \nu\ge1/\lambda .
$$
[L23](L23.md) rechecks the angular argument, observation and
the logarithm, allowing the additional optical budget.
One-form transfer and the sum over slabs follow separately.

The [offline copy](../review/2026-12-25-error.html) has 370
formula trees, 22 numbered equations and 31 labels. All formulas
round-trip to the TeX source. Native TeX layout remains unchecked.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L22.md) | (L22.1)–(L22.3) | 9806B1AA0853 |
| [Manuscript](../tex/error.tex) | eq:err-rows, eq:err-weight, eq:err-wave, eq:err-height, eq:err-energy | 8433DCA10741 |
| [Traces](L22-01-traces.md) | (1)–(8), tests and cuts | 263AC96B77A3 |
| [Wave](L22-02-wave.md) | (1)–(19) and sharpness | A95304402C15 |
| [Independent review](L22-03-audit.md) | (R1)–(R14) | BAE346E60547 |
