# L20-04 · The coarse graph and its null rays

25 December 2026 · [Card](L20.md) · [Manuscript](../tex/rays.tex)
· [Offline copy](../review/2026-12-25-rays.html)
· [Ray variations](L20-01-rays.md) · [Cutoff and tilt](L20-02-cutoff.md)
· [Fresh audit](L20-03-audit.md)

**Verdict.** Both (L20.1) and (L20.2) hold on the stated smooth
graphs. Small slope and small $D$ suffice for the optical family.
There is a sharp extra term for the third time derivative on
every plane with $\ell_0\ne0$. It never enters the ray estimates.
The inhomogeneous ball prevents literal invariance under dilation
as checked in [the audit after (R4)](L20-03-audit.md). The
manuscript uses the interval inequality directly.

## A cutoff on the original foliation

Use [the fixed chart](../notes/notation.md) $y=C_p X=(t,x)$,
$|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$ on
a given smooth exact graph, $J$ closed, $0<|J|\le1$. Use
positive component norms in $dt,dx$ with inward limits at the
faces. Write $2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$,
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$ sufficiently
small. The thresholds and constants are uniform over the graphs,
higher norms, exponent range, frequencies, intervals, times and
signs for fixed plane bounds, cutoff and annulus. Derivative
bounds also allow constants depending on their fixed order.

Let $M=\mu_k=2^k$ including $k=0$, $A=\mathsf S_k F$,
$v=dA$, $h=F-A$, $d_l=\|P_lq\|_\infty$,
$\Lambda=\sum_l\min(M,\mu_l)d_l$, $B^2=\sum_l\mu_l d_l^2$.
For closed $I\subseteq J$ put $d=|I|>0$ and
$\mathcal J=\mathcal J_k(I)=\int_I\Lambda^2/M\,dt$.
By Lemma 1,
$$
 \begin{aligned}
 \|\partial^2 A\|_\infty+M^{-1}\|\partial_x\partial^2 A\|_\infty+
 M\|dh\|_\infty+M^2\|h\|_\infty
  &\lesssim\Lambda\lesssim EM^{1-\delta},\\
 \sum_k\mathcal J_k(I)&\simeq\int_I B^2\,dt .
 \end{aligned}                                                    \tag{1}
$$
Spatial convolution preserves the constant in $F$. Invert the
spatial gradient on the tail annuli. Use the solved equation
for $q$ before projection, shifting the one derivative on high
inputs to the kernel or the coefficient in $L^3_x$. The square
sum uses Young on $2^{-|k-l|/2}$ and the diagonal lower bound
on the positive sequence. The coarse terms in (1) and (2)
allow additional scaled spatial derivatives $M^{-1}\partial_x$.

With $e^2=\sum_{l>k}\mu_l^{2+2\gamma}\|P_lq\|_2^2$ at the
given time, the refined estimate is
$$
 \begin{aligned}
 \|\partial_t^3 A\|_\infty
 &\lesssim M\Lambda+
 |\ell_0|^{(1+\gamma)/(1-\gamma)}
 e^{2/(1-\gamma)}M^{(3-4\gamma)/(1-\gamma)}\\
 &\lesssim M\Lambda+E^6 M\lesssim M\Lambda+E^2M^{2-2\delta}.
 \end{aligned}                                                     \tag{2}
$$
After the divergence terms and cubic remainder of
[the source lemma](../tex/source.tex), only the projection of
$4\ell_0(|\partial_x q_{\rm t}|^2-
(\operatorname{div}_x q_{\rm sp})^2)$ can require the extra term.
When $\ell_0 e\ne0$ split the smaller differentiated input at
$L_*=(\sqrt M/(|\ell_0|e))^{1/(1-\gamma)}$.
The middle sum costs $CM^{1/2}\Lambda|\ell_0|e L_*^{1-\gamma}$.
Above $L_*$ use the kernel in $L^\infty$ and both derivatives
in $L^2$ for $C|\ell_0|M^3 e^2 L_*^{-2\gamma}$. This gives
(2). Alternatively use [the second bound (R2)](L20-03-audit.md)
with the $B$ tail only above $L_*$. Neither uses any time
derivative of the split.

For $\ell_0=0$ the term $CM\Lambda$ suffices. For every fixed
nonzero time tilt take initial height zero and velocity
$\alpha\psi(Mx)\cos(H x_1)$ with the L14 profile,
$\alpha=\sigma M^{3/2}H^{-1-\gamma}$ and small $\sigma$.
On the exact solutions of [L13, Section 3.1](../tex/frame.tex)
the third time derivative at the origin is
$2\ell_0\alpha^2 H^2$. Its ratio in absolute value to $M\Lambda$
is comparable to $|\ell_0|\sigma H^{1-\gamma}/\sqrt M$.
It grows without bound at fixed $M$. Taking dyadic $H$ near
a large multiple of $L_*$ with $e\simeq\sigma$ saturates (2)
after subtracting any fixed first term. See [the tilt calculation
(10)–(11)](L20-02-cutoff.md).

## Optical family

Take $D=\sqrt{Md\mathcal J}\le\eta_0$ small. Choose one interior
$t_*$ with $d\Lambda(t_*)^2\le2M\mathcal J$ and let
$K=\Lambda(t_*)+M\mathcal J$, $R=\Lambda+K$, $P_M=1+Md$.
Then
$$
 \int_I\Lambda\le D,\quad \mathcal J\lesssim E M^{-\delta} D,\quad
 dK\le\sqrt2D+D^2,\quad
 \int_I R^2\lesssim M\mathcal J,\quad
 P_M K/M\lesssim E M^{-\delta}+D .                                \tag{3}
$$
Here $\mathcal J\le(\sup_I\Lambda/M)\int_I\Lambda$ eliminates
a separate smallness hypothesis. At zero mass the phase is flat.

Launch $\mathcal U=x\cdot\eta$ at $t_*$ with future Hamiltonian
$n_v|\zeta|_{g_v^{-1}}-\beta_v\cdot\zeta$ on $\mathbf g_v$.
Put $V=H_v d\mathcal U$, $W=V/V^0$,
$S=(\mathbf D^v)^2\mathcal U$,
$\mathcal Z_{ij}=\partial_{\eta_i}\partial_{x_j}\mathcal U$,
$\mathcal C=(\ell+v)(V)$. At fixed time use $[\,\cdot\,]_l$
on $1/2\le|\eta|\le2$ through total order $l$ in
$M^{-1}\partial_x,P_M^{-1}\partial_\eta$. Lemma 2 gives
$$
 [S]_l\lesssim_l K,\qquad
 [\mathcal Z-I_3]_l\lesssim_l D,\qquad
 [\partial W]_l\lesssim_l R.                                     \tag{4}
$$
The upper bounds also control one unscaled label derivative
of $d\mathcal U,V,W,\mathcal C$ by $C_l$. The two approaches
give independent checks of the global position inverse.

* [Linear variation (4)–(7)](L20-01-rays.md) estimates the
  position variation and the covariant variation of $V$ before
  inversion. The rates in the two rows have sizes
  $(\Lambda,1)$ and $(\Lambda^2,\Lambda)$. Divide the position
  variation error and the second row by $D+D^2,K$ respectively
  for initial position derivatives. For label derivatives divide
  the first row by the traversed time on each fixed segment.
  All resulting rates have bounded integrals by (3).
* The [manuscript](../tex/rays.tex) uses
  $\mathbf D^v_V S=-S H_v S-\mathbf R_v(\cdot,V,\cdot,V)$.
  In the trace retain
  $\mathbf{Ric}_v(V,V)=(\operatorname{tr}_{\mathbf g_v}\Theta_v)
  \Theta_v(V,V)-H_v(\Theta_v(V,\cdot),\Theta_v(V,\cdot))$.
  With $\Theta_v=a_v\partial^2 A$, the curvature costs
  $C\Lambda^2$. Initial $S_{ij}=-\mathcal C A_{ij}$ and
  $S(V,\cdot)=0$ start a strict improvement of $2C K$ to
  $3C K/2$. The position Jacobian differs from identity by
  at most $\exp(C\int_I R)-1<1/4$. Contraction and continuation
  give the global inverse. Higher orders use the integrable
  commutator rate $C_l(R+M/P_M)$.

On the sphere $u=\mathcal U|_{\mathbb S^2}$, $V=L'_v$,
$b_v^{-1}=-T_vu=1+O(E+D)$, $L_v=b_v L'_v=T_v+N_v$,
$W=n_v L_v$. The volume is $n_v b_v\,dt\,du\,d\mu_\gamma$.
Both signed coarse phases $\epsilon\mathcal U(t,x,\epsilon\xi)$
start with $x\cdot\xi$. Restriction retains the old anchor and
bounds. A nonconstant low velocity on a horizontal plane gives
$\partial_t\mathcal Z\ne0$ somewhere at launch. Shrinking around
a later point where $\mathcal Z-I_3\ne0$ rules out replacing
$D$ in (4) by the new interval's $D$ for that same family.

## Where (2) enters

For $c=\mathcal C|_{\mathbb S^2}$,
$d\mathcal C=S(U_v,\cdot)+a_v^2\partial^2 A(V,\cdot)$ and
$[\partial_\eta d\mathcal C]_l\lesssim_l P_M K+\Lambda$.
Only $\partial_t^2 c$ has an exceptional summand
$a_v^2 V^0\partial_t^3 A$ beyond $O_l(MR)$. No such derivative
is used in (4). On the exact harmonic graph,
$$
 \square_{\mathbf g_q}(u+h c)=H_q^{\alpha\beta}
 (S_{\alpha\beta}+2\partial_\alpha h\,\partial_\beta c+
                              h\,\partial_{\alpha\beta} c).
$$
The additional cost is $C_l E^6\Lambda/M$ after multiplying
by $h$, hence $C_l E^6D/M$ after integration. Adding
$(\alpha/M)\psi(Mx)\cos(4Mx_1)$ to the earlier initial
height gives the [exact test (R6)](L20-03-audit.md). The
wave row can exceed any fixed multiple of $\Lambda R/M$
at the anchor. This leaves the extra $K$ bound and time
integration intact.

## First subsequent estimate

With $M P_M\le C_0\lambda$, $\lambda\ge\max(2,M)$, set
$\Phi_\epsilon=\epsilon|\xi|(u+hc)(t,x,\epsilon\xi/|\xi|)$.
For smooth annular amplitudes the [next card](L21.md) tests
$$
 \left\|(2\pi)^{-3/2}\int e^{\mathrm i\Phi_\epsilon(x,\xi)}
                 \sigma(x,\xi)f(\xi)\,d\xi\right\|_{2,x}
 \stackrel{?}{\lesssim}[\sigma]_{15}\|f\|_{2,\xi}
$$
with $M^{-1}\partial_x,M\partial_\xi$ on the amplitude.
The bound $\lambda\|h\|_\infty\ll1$ is unavailable. The
[internal proof](L4-04-result.md) is a lead for the manuscript.
The corrected inverse, dispersion, transfer, mass estimate and
unrestricted endpoint remain separate.

| Document | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L20.md) | (L20.1)–(L20.2) | CA1FBC96FBFC |
| [Manuscript](../tex/rays.tex) | Lemmas 1–2 and Section 3 | 652A7846F055 |
| [Offline copy](../review/2026-12-25-rays.html) | 326 formulas | 45443DF53B3B |
| [Rays](L20-01-rays.md) | (1)–(15) | E5A563CF26C6 |
| [Cutoff](L20-02-cutoff.md) | (1)–(15) and height test | 91EE1AA85452 |
| [Fresh review](L20-03-audit.md) | Both calculations and TeX | 45E35F14F303 |
