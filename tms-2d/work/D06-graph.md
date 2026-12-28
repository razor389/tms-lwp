# D06a · Derivatives of the smoothed graph

22 December 2026 · [Question](D06.md) · [Conventions](../notes/notation.md) · [Original calculation](D01-waves.md)

## 1. The short interval

Work in the normalized graph coordinates in the conventions at the end.
The base plane has $|p|\le A_1$, $Q(p)\ge q_1>0$. Write $F$ for the
height perturbation, $q=dF$ and $\mathbf g=\mathbf g_q$. Assume on a
closed interval $I$ of length $d_I>0$ that $q\in C_I H^\infty$ is
the slope of a smooth solution of $H_q^{\mu\nu}\partial_{\mu\nu}F=0$.
Let $B^2=\sum_{l\ge0}2^l\|P_l q\|_\infty^2$, with the spatial ball
at $l=0$. At height order $7/3$ the assumptions are
$$
\begin{aligned}
 \sup_I\|q\|_{H^{4/3}(\mathbb R^2)}&\le\varepsilon,\qquad
 \max\left(d_I,\int_I B^2\,dt\right)\le\delta\lambda^{-1/3},\\
 \lambda&=2^j,\quad j\ge1,\qquad M=2^{\lfloor2j/3\rfloor}.
\end{aligned} \tag{1}
$$
All constants are uniform in $I,j$, the trace time and higher norms,
with dependence allowed on the plane family, fixed annuli, smooth
cutoffs and the indicated derivative order. Take $\varepsilon,\delta$
sufficiently small. All spatial norms are on the full plane with measure
$dx$. Use the positive component norm on tensors.

Set $S_{\le M}=S_{\log_2 M}$, $a=S_{\le M}F$ and $h=F-a$.
The optical equation will use $\mathbf g_{da}$. The angular aperture
for waves of frequency $\lambda$ is $\min(1,(\lambda d_I)^{-1/2})$
and the transverse radius $\max(\lambda^{-1},\sqrt{d_I/\lambda})$
is at most $C/M$. Define $h$ by inverting a spatial derivative away
from zero on $(1-S_{\le M})\partial_xF$. Then $dh=(1-S_{\le M})q$
by compatibility. This removes any need for a bound on the constant
part of $F$. Time differentiation of the slope in Sobolev spaces
follows by iterating the solved equation in §2.

**Claim.** Put $\widetilde B=B+\varepsilon$ and
$A(t)=\min(M^{1/2}\widetilde B(t),\varepsilon M^{2/3})$.
For $\partial$ any spacetime derivative and all fixed integers $k\ge0$,
$$
\begin{aligned}
 \|(M^{-1}\partial_x)^k\partial^l a\|_\infty
    &\lesssim_k M^{l-2}A,\qquad l=2,3,\\
 \|dh\|_\infty+M\|h\|_\infty
    &\lesssim\min(M^{-1/2}B,\varepsilon M^{-1/3}),\\
 \||\xi|^{7/3}\widehat h\|_2+
 M^{1/3}\|(M+|\xi|)\widehat h\|_1&\lesssim\varepsilon .
\end{aligned} \tag{2}
$$
The estimates hold at each time. The first includes
$\partial_t^3 a$, without a time cutoff or an equation for $a$.

## 2. Spatial derivatives and one time derivative of the slope

Write $\mu=2^l$. By the definition of $B$ and spatial Bernstein,
$$
 \|P_l q\|_\infty\lesssim
 \min(\mu^{-1/2}B,\varepsilon\mu^{-1/3}).
$$
Summing above $M$ gives the second line of (2), with an extra
$\mu^{-1}$ for $h$. For the last line use the spatial gradient
and Cauchy–Schwarz on $|\xi|\ge M$ with
$\int_{|\xi|\ge M}|\xi|^{-8/3}d\xi=3\pi M^{-2/3}$.
In particular $\|da\|_\infty+\|q\|_\infty\lesssim\varepsilon$.
Thus the graphs are uniformly timelike and the normalized metrics
are close to $m$.

Write $q_0=\partial_t F$ for the time component here. The equations
$$
 \partial_t q_i=\partial_i q_0,\qquad
 \partial_t q_0=-\frac{2H_q^{0i}\partial_i q_0+
                         H_q^{ik}\partial_i q_k}{H_q^{00}}
$$
give $q_t=J^i(q)\partial_i q$ with analytic matrices near zero.
For any coefficient $J$ used below, including products of these
matrices, we claim
$$
 \|S_{\le M}(J(q)\partial_i q)\|_\infty\lesssim A . \tag{3}
$$
Put $q^-=S_{\le M}q$, $q^+=q-q^-$. The geometric sums above give
$\|\partial_x q^-\|_\infty+M\|q^+\|_\infty
\lesssim\min(M^{1/2}B,\varepsilon M^{2/3})$.
For the lower input use the integrable kernel of $S_{\le M}$.
For the entire upper input use
$$
 S_{\le M}(J\partial_i q^+)=
 \partial_i S_{\le M}(Jq^+)-S_{\le M}((\partial_i J)q^+).
$$
The first term costs $CM\|q^+\|_\infty$. For the second, the
$L^2$ kernel norm is $CM$ and $\|\partial_i J\|_2\lesssim\varepsilon$.
This proves (3), including all returns to low output.

For comparison, the sharper upper tail estimate in D01a §2 follows
from $\|J(q)-J(0)\|_{H^{4/3}}\lesssim\varepsilon$. Indeed
$\|\widehat q\|_1\lesssim\|q\|_{H^{4/3}}$. In Fourier convolution
the weight of order $4/3$ is bounded by a constant times the sum of
the input weights. Young's inequality gives the algebra bound
and the analytic series converges for small $\varepsilon$.
At each $\mu>16M$, only coefficient frequencies $\gtrsim\mu$
can return with the differentiated block to $|\xi|\le 2M$.
Putting the coefficient in $L^2$, the output costs $CM$ from
$L^2$ to $L^\infty$. Summing both branches separately gives
$$
 CM\sum_{\mu>16M}\varepsilon\mu^{-4/3}
       \min(\mu^{1/2}B,\varepsilon\mu^{2/3})
 \lesssim\varepsilon M^{-1/3}A .
$$
This checks the original estimate. Equation (3) suffices here.
Every additional spatial differentiation after projection costs $CM$.

## 3. Two time derivatives of the slope

Differentiate the solved equation and put the second derivatives
of $q$ in divergence form. In the order of matrix multiplication,
$$
 q_{tt}=\partial_i(J^iJ^k\partial_k q)
        +dJ^i[q_t]\partial_iq-dJ^i[\partial_iq]q_t . \tag{4}
$$
The divergence after projection costs $CMA$ by (3).
Substitute the solved equation into the other two terms. Each
component is a sum of bounded coefficients times two spatial
derivatives of the slope, each of order one.

For $v=\partial_iq$ or $\partial_kq$ split at $M$. We have
$$
 \|v_{\rm lo}\|_\infty\lesssim\varepsilon M^{2/3},\qquad
 \|v_{\rm hi}\|_2\lesssim\varepsilon M^{-1/3}.
$$
For zero, one or two upper factors, apply the output projection
from $L^\infty,L^2,L^1$ respectively. The costs are
$$
 C\varepsilon^2\big(M^{4/3}+M M^{2/3} M^{-1/3}
                         +M^2 M^{-2/3}\big)
 \lesssim\varepsilon^2 M^{4/3}\lesssim M A . \tag{5}
$$
The last step uses $A\ge\varepsilon M^{1/2}$.
The coefficient stays inside the projection. This also checks
the exponent obtained in D01a (3) from two $L^3$ factors. Pairing
one differentiated upper block in $L^2$ with a comparable block
in $L^\infty$ using $B$ would instead leave the increasing factor
$\mu^{1/2-1/3}$. The estimate (5) avoids this divergent sum.
Since $\partial_t^3 a=S_{\le M}(q_{tt})_0$, this proves the
last case of (2). Mixed third derivatives already follow by a
spatial differentiation in §2.

## 4. One anchor for the entire interval

Use the following quantities from D01a throughout D06,
$$
\begin{aligned}
 X_I&=\int_I\widetilde B^2\,dt,\qquad
 \widetilde B(t_*)^2\le 2X_I/d_I,\quad t_*\in\operatorname{int}I,\\
 K&=A(t_*)+M X_I,\qquad E_1(t)=A(t)+K,\\
 P&=1+Md_I,\qquad D_1=(M d_I X_I)^{1/2},\qquad
 \Delta_1=D_1+D_1^2 .
\end{aligned} \tag{6}
$$
Averaging gives this choice even for arbitrarily small $d_I$.
For $X_I=0$ take any interior time. The anchor depends on the
interval and graph and is common to all labels, signs and traces.
In particular
$$
\begin{aligned}
 X_I&\lesssim\delta\lambda^{-1/3},\qquad D_1\lesssim\delta,\qquad
 \int_I A^2\,dt\le M X_I,\\
 d_I K+\int_I A\,dt&\lesssim\Delta_1,\qquad
 \int_I E_1^2\,dt\lesssim M X_I,\\
 E_1/M&\lesssim\varepsilon M^{-1/3}+\delta M^{-1/2},\qquad
 \frac{Md_I}{P}\le1,\quad MP\lesssim\lambda .
\end{aligned} \tag{7}
$$
Indeed $X_I\le2\int_I B^2\,dt+2\varepsilon^2 d_I$ and
$M\le\lambda^{2/3}$. The anchor gives $d_I A(t_*)^2\le2 M X_I$,
so $d_I K\le\sqrt2 D_1+D_1^2$ and
$d_I K^2\lesssim M X_I(1+D_1^2)$. Use the other branch of $A$
for the pointwise estimate, including at the anchor.
Finally $MP=M+M^2 d_I\le M+\delta\lambda$.
These inequalities allow concentration on any number of shorter
subintervals. The derivative estimates (2) hold at any dyadic
cutoff. The bounds for $D_1$ and $MP$ use its relation to $\lambda$.
