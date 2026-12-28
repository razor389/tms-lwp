# L55 · Interior consistency of physical smoothing

27 December 2026 · Independent derivation for [L55](L55.md), §16

## Slice estimate

Use $X=(\tau,z)$, $P=(v,w')=p+V$, $|p|\le A_1$, $Q_p\ge q_1>0$.
Write $w_i$ for the components of $w'$. In physical coordinates
$\mathbf g^{00}=-(1+|w'|^2)/Q$, $\mathbf g^{0i}=vw_i/Q$ and
$\mathbf g^{ik}=\delta_{ik}-w_iw_k/Q$. The trace equation and mixed
curls give $\partial_\tau P=\mathcal F(P)=\mathcal A^i(P)\partial_iP$ with
$$
 \mathcal F_0(P)=
 \frac{2vw_i\partial_i v+(Q\delta_{ik}-w_iw_k)\partial_iw_k}
      {1+|w'|^2},\qquad
 \mathcal F_k(P)=\partial_kv .
 \tag{1}
$$
All $\partial_i$ below act in $z$. Use positive component norms and $dz$.

Fix a real $K\in C_c^\infty(B_1)$ of integral one,
$S=K_\eta*$, $K_\eta(z)=\eta^{-3}K(z/\eta)$, $\eta=2^{-j}$, $j\ge2$.
For any $V\in H^{5/3}(\mathbb R^3)$ of norm $e\le\varepsilon_*$, put
$f_j=S\mathcal F(p+V)-\mathcal F(p+SV)$. Then $(f_j)_{\rm sp}=0$ and
$$
 \|f_j\|_2+\eta^{-1}\|f_j\|_{\dot H^{-1}}
       \lesssim (|p|+e)e^2\eta^{5/6}.
 \tag{2}
$$
The constants and threshold depend only on $A_1,q_1,K$ and the fixed
block cutoff. Indeed $V$, its translates and $SV$ have supremum at most
$C\max(1,\|K\|_1)e$. On the resulting ball about $p$ of radius $d$,
$2A_1d+d^2\le q_1/4$ suffices for $Q\ge3Q_p/4$. This includes every
Taylor segment even for signed $K$. The assertion is algebraic on each
slice. Compatibility enters when identifying the time derivative.

## Proof

First take smooth $V$. Fix $i$, set $A=\mathcal A^i(p+V)-\mathcal A^i(p)$,
$B=\partial_iV$, and suppress the sum over $i$. By (1),
$D\mathcal A^i(0)=0$, so $\|D\mathcal A^i(p+V)\|_\infty\lesssim |p|+e$
and $\|\partial_z D\mathcal A^i(p+V)\|_3\lesssim e$.
In particular
$$
 \|A\|_{H^{5/3}}\lesssim (|p|+e)e,\qquad \|B\|_{H^{2/3}}\lesssim e .
 \tag{3}
$$
For the first bound use the mean value estimate in $L^2$ and multiply
$\partial_z V\in H^{2/3}$ by $D\mathcal A^i(p+V)$. The multiplier norm
is bounded by $C(\|\cdot\|_\infty+\|\partial_z\cdot\|_3)$ by the $L^2,H^1$
bounds and interpolation. Here $\|\partial_z V\|_3\lesssim e$ by summing
the block bounds $C\mu_l^{-1/6} e$, including the ball. This controls
the full coefficient, including its low frequencies produced by high inputs.

Write $\delta_y U=U(\cdot-y)-U$, $\langle U_y\rangle=\int K_\eta(y)U_y\,dy$.
The residual splits as
$$
 \begin{aligned}
 f_j&=\mathcal C(A,B)+D\,SB,\\
 \mathcal C(A,B)&=S(AB)-SA\,SB
  =\langle\delta_y A\,\delta_y B\rangle
       -\langle\delta_y A\rangle\langle\delta_y B\rangle,\\
 D&=S\mathcal A^i(p+V)-\mathcal A^i(p+SV).
 \end{aligned} \tag{4}
$$
For $U_l=P_l U$, $\mu_l=2^l$ and $|y|\le\eta$ the difference costs
$m_{\mu_l}=\min(1,\eta\mu_l)$ in $L^2$, by the Fourier multiplier.
Bernstein adds $\mu_l^{3(1/2-1/d)}$ for $2\le d\le\infty$. Indeed on
a cap of aperture $\alpha\le1$ the unitary inverse transform and
$d\xi=\rho^2d\rho\,d\omega$ give $L^\infty$ cost
$C\mu_l^{3/2}\alpha$ per cap by Cauchy–Schwarz. Summing
$O(\alpha^{-2})$ caps costs $O(\alpha^{-1})$ against the square sum
of the $L^2$ inputs by finite overlap. Interpolate after this sum.
These are slice bounds with no half-wave representation or characteristic flux.

Mixed Hölder in space with $(\infty,2)$ already gives the $L^2$ bound
for $\mathcal C$ from the powers $1/6,2/3$ of $\eta$. For the negative
norm, direct $L^3 L^2$ multiplication into $L^{6/5}$ would require a
first difference of $A$ in $L^3$ of order $7/6$. Even smooth fixed
nonconstant inputs generally give only first order. Instead keep
both input scales until the output has been estimated.

For an ordered pair of blocks let $\lambda\le\nu$ be their sorted
scales, $\lambda,\nu\ge1$. Write $C_{\lambda,\nu}$ for this summand
of $\mathcal C$. With $M=(|p|+e)e^2$ and
$c_{\lambda,\nu}=m_\lambda m_\nu\lambda^{-1/6}\nu^{-2/3}$, (3)–(4)
give
$$
 \|C_{\lambda,\nu}\|_2+\nu\|C_{\lambda,\nu}\|_{\dot H^{-1}}
 \lesssim M c_{\lambda,\nu}
 \begin{cases}
  1 & \text{if }B\text{ is at }\nu,\\
  \lambda/\nu & \text{if }B\text{ is at }\lambda .
 \end{cases} \tag{5}
$$
Indeed put the lower block in $L^\infty$ and the higher in $L^2$.
For the differentiated lower input the powers become
$\lambda^{5/6}\nu^{-5/3}$. If $\nu\ge16\lambda$ the entire output
is at $|\xi|\simeq\nu$, since translations and convolution preserve
input supports. Otherwise the output lies in $|\xi|\le4\nu$, and
$L^2 L^2$ multiplication gives
$\|\widehat C_{\lambda,\nu}\|_\infty\lesssim M m_\nu^2\nu^{-7/3}$.
On each shell $\kappa\le|\xi|<2\kappa$ the negative norm thus costs
at most $CMm_\nu^2\nu^{-7/3}\kappa^{1/2}$. Sum all dyadic
$0<\kappa\le4\nu$ to obtain (5), including $\nu=1$. No cancellation
at zero or angular separation is required.

For $\nu\le\eta^{-1}$,
$$
 c_{\lambda,\nu}=\eta^{5/6}(\eta\nu)^{7/6}(\lambda/\nu)^{5/6}.
$$
For $\nu>\eta^{-1}$,
$$
 c_{\lambda,\nu}=\eta^{5/6}(\eta\nu)^{-2/3}
                 \min((\eta\lambda)^{5/6},(\eta\lambda)^{-1/6}).
$$
Sum first in $\lambda$ and then in $\nu$. For $c_{\lambda,\nu}/\nu$
the prefactor is $\eta^{11/6}$ and the exponents of $\eta\nu$ are
$1/6,-5/3$. All sums converge absolutely.

For $D$ expand about $p+SV$ inside the integral. The linear part
vanishes since $\langle V(\cdot-y)-SV\rangle=0$. Thus
$$
 |D|\lesssim\int |K_\eta(y)|\,|V(\cdot-y)-SV|^2\,dy.
$$
For $d=\infty,6,4$ the difference here has $L^d$ bound
$Ce\eta^{\sigma_d}$ with $\sigma_d=1/6+3/d$, respectively $1/6,2/3,11/12$.
Indeed subtract $V$ from both terms and sum
$\sum_{l\ge0}m_{\mu_l}\mu_l^{-\sigma_d}\lesssim\eta^{\sigma_d}$.
Since $\|SB\|_3\lesssim e$, Hölder with $(\infty,6,3)$ gives
$\|D\,SB\|_2\lesssim e^3\eta^{5/6}$, and $(4,4,3)$ gives
$\|D\,SB\|_{6/5}\lesssim e^3\eta^{11/6}$. The latter controls
$\dot H^{-1}$ by duality with $\|\psi\|_6\lesssim\|\partial_z\psi\|_2$,
using tests with Fourier support away from zero and then exhaustion.
This handles every frequency return from the Taylor term.
Smooth approximation in $H^{5/3}$ gives convergence of (4) in $L^2$
by uniform convergence of slopes and strong $L^2$ convergence of derivatives.
Lower semicontinuity on Fourier annuli and exhaustion prove (2).

## Interior use and limits

Take a distributional graph with slope locally in
$L^\infty_\tau H^{5/3}_z$ and locally uniform positive margin up to
included time faces. Lemma 3 gives the physical solved system with
$P\in C^1_\tau L^2_{z,\mathrm{loc}}$ and weak $H^{5/3}$ traces, including
one-sided derivatives. In particular the time row comes from the
momentum $-v/\sqrt Q$ before expanding the divergence. On $B_{R-\eta}$
inside a cylinder over $B_R$, $R>\eta$, spatial smoothing gives
$$
 SP=d_X S\phi,\qquad
 \partial_\tau SP-\mathcal F(SP)=f_j .
$$
The smoothed slope is locally $C^1$ in time into every spatial
$C^k$ there for fixed $\eta$. The identity holds in either time
direction. At each slice one may compute the right side using any
global extension $V$ of $P-p$ on $B_R$ satisfying the small bound.
No time derivative of the extension occurs. A common bound $e$
at all times yields (2) in the supremum of the restriction norms.
For the time integral multiply the bound by the duration.
In particular for smooth tests
compactly supported in $B_{R-\eta}$,
$$
 |\langle f_j,\psi\rangle_{dz}|
 \lesssim (|p|+e)e^2\eta^{11/6}\|\partial_z\psi\|_2 .
$$
This does not estimate a sharp zero extension in $\dot H^{-1}$.
Small extension size, compatibility of global launches and the
weighted reserve $R_j$ for short comparison require separate checks.
No flat multiplier region, first moment condition or time subdivision
was used. A bound for $V-SV$ of order better than $\eta$ in $L^2$
would in general require a vanishing first moment. Identification
with an exact flow and the localized first exit remain separate.

## Falsification test

For a family admitting $p=(0,a,0,0)$, $a\ne0$, take perturbation
height zero and initial velocity $v=\delta h(z/\eta)$,
$\delta=\epsilon\eta^{1/6}$, with real nonzero $h\in C_c^\infty$.
Take $h$ supported sufficiently tightly that
$\|K*h\|_2\le\|K\|_2\|h\|_1<\|h\|_2$. Then $e\asymp_h\epsilon$
by Fourier scaling and the margin holds for small $\epsilon$.
Equation (1) gives exactly
$$
 (f_j)_0=\frac{a}{1+a^2}\frac{\delta^2}{\eta}
   \left[\partial_1\big(K*(h^2)-(K*h)^2\big)\right](z/\eta).
$$
The compactly supported difference in parentheses has positive
integral, so its derivative is nonzero. The two norms are comparable
to $\epsilon^2\eta^{5/6}$ and $\epsilon^2\eta^{11/6}$ for fixed
$a,K,h$. Both powers are sharp on this family. These are traces
of smooth exact graphs by §13, Lemma 35, since $t=\tau$,
$q_*=(\delta h(D_p^{-1}x/\eta),0)$ is smooth and small in supremum.
The existence duration may shrink with $\eta$. An affine graph
alone has zero residual.

## Inputs and review

SHA256 prefixes for [edition 13](../review/2026-12-27-publication-13-final/main.tex)
of 27 December 2026, main.tex «d99275b59617b64b», and the
[assignment](L55.md) «3f8617a80903224a». Locators below are relative
to the edition's sections directory.

| File | SHA256 prefix | Lines used |
|---|---|---|
| theorem.tex | 7ba10fd038443a8b | 10–18, 28–37, 78–83, 94–98, conventions and class only |
| geometry.tex | 13622645d6242a74 | 21–49, 103–115, 219–246, physical inverse, chart and multiplier |
| traces.tex | 651a0d6ca8471441 | 7–56, Lemma 3 on the rough graph |
| comparison.tex | 19407752acb02435 | 10–13, 70–79, homogeneous norm and Sobolev inequality |
| smooth.tex | 98b7e6fd008c403c | 10–17, 270–306, exact realization of the test only |

The argument uses elementary analysis and these edition inputs.
The consistency estimate leaves no unsummed scales. Fresh review of
the integrated argument and comparison from the smoothed data remain pending.
