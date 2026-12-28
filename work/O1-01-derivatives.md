# O1-01 · Time derivatives and dependence on direction

21 December 2026 · [Phase](O1-01.md) · [Operator](O1-01-operator.md)

We use the constants and notation of [the phase calculation](O1-01.md).
All time derivatives in this file are graph-coordinate derivatives.
Bounds are uniform in the slab, with constants depending on the finite
derivative orders and fixed cutoffs. The argument uses the signed eikonal
equation. It never differentiates the positive part of the defect.

## Three derivatives of the coarse graph

Write $S_M$ in this file for $S_{j_*}$, or for convolution with the
compact spatial kernel in O1-01. Both satisfy, for $r=2,3$ and $k\ge0$,
$$
 \|\partial_x^k\partial_{t,x}^r a(t)\|_\infty
 \lesssim_k M^{k+r-2} A(t),\qquad
 A(t)=\min(M^{1/2}B(t),\epsilon M^{3/4}). \tag{D1}
$$
To see the low-output input explicitly, solve the original graph equation
for $q_t=H^i(q)\partial_i q$ as in [F0-01](F0-01.md). A spatial derivative
is already in this form. For each analytic coefficient used here, the
argument of F0-01 (3) applies to $R=H_1^i(q)\partial_i q$, giving
$\|P_j R\|_\infty\lesssim\min(2^{j/2}B,\epsilon 2^{3j/4})$,
where the second bound uses $\|R\|_{H^{3/4}}\lesssim\epsilon$.
For $S_M$ with a compact physical kernel, applying $\partial_x^k S_M$
to each such block costs at most
$C_{k,N}2^{jk}(1+2^j/M)^{-N}$ on $L^\infty$ for $j>0$, by a smooth
annular reproducer and Schwartz decay of the multiplier and its derivatives.
At the bottom use the ball kernel. The resulting geometric sums give
(D1) at $r=2$, and also $r=3$ if a spatial derivative is available.

For the remaining derivative use
$$
 q_{tt}=\partial_i(H^i(q)H^l(q)\partial_l q)
       +dH^i(q)[q_t]\,\partial_i q-dH^i(q)[\partial_i q]\,q_t .
$$
The divergence after smoothing costs $CM A$ as just shown.
The products are bounded in $L^2_x$ by
$C\min(\epsilon B,\epsilon^2)$. Indeed $H^{3/4}\hookrightarrow L^4$
gives the latter, and for two spatial derivatives of $q$ in separate
factors, ordered by input indices $l\le j$, sum
$$
 \sum_{l\le j}2^{l/2}B\, 2^{j}\|P_j q\|_2
 \lesssim B\sum_j 2^{-j/4}2^{7j/4}\|P_jq\|_2\lesssim\epsilon B .
$$
All remaining coefficients are bounded. The output
$\partial_x^k S_M:L^2\to L^\infty$ costs $C_k M^{k+3/2}$,
so the product is bounded by $C_k M^{k+1} A$ even for high inputs
with output at zero. This proves (D1).

The derivative formulas are also distributional identities for the
convolution. The slope and its first derivatives are uniformly in $L^2_x$.
The terms in $q_{tt}$ are a spatial divergence of an $L^2_x$ field and
products bounded in $L^2_x$ uniformly by the $\epsilon^2$ estimate.
After cutting off in space use local smoothness and then the uniform
Schwartz tail bounds to obtain time continuity after convolution, including
all spatial derivatives. The height has at most linear growth in $x$
uniformly on the compact time interval. Thus $a$ is $C^3$ in time locally
with all spatial derivatives. For the compact physical kernel all derivatives
are local on an enlarged compact, so $a$ is smooth.

For either smoothing, the tail estimate (3) of O1-01 follows for the
Fourier choice by summing $2^j\gtrsim M$ as there. For the compact
kernel use the bounds on $P_j q$ in [F0-01 (2)](F0-01.md).
On an annulus $r=2^j$ the cost of $1-S_M$ is
$C\min(1,(r/M)^2)$ for $dh$, by two moments, and one gains $r^{-1}$
for $h$ by inverting a spatial derivative.
At $j=0$ the difference on the height costs
$CM^{-2}\|\partial_x S_0 q\|_\infty$ by Taylor's formula.
Summing below and above $M$ against
$\min(r^{-1/2}B,\epsilon r^{-1/4})$ proves the claim.
In both cases $h$ obeys (P4) of the operator calculation.

## Joint derivative bounds

Extend homogeneously to a variable $p$ in a fixed annulus about unity.
In this file put
$$
 U(t,x,p)=|p|u(t,x,p/|p|),\quad Y=dU,\quad V=\mathbf g_a^{-1}Y,\quad
 S=\mathbf D_a^2 U,\quad C=V(a),\quad W=V/V^0=(1,w).
$$
Here $d$ acts in spacetime. The inverse ray map of the main proof is
denoted by $Y_t(x,\omega)$ only when its time and direction are explicit.
Write $\mathcal D^{k,j}$ for any product of $k$ derivatives
$M^{-1}\partial_x$ and $j$ derivatives $P^{-1}\partial_p$, $P=1+M\ell$.
For each fixed pair of orders we have
$$
\begin{aligned}
 |\mathcal D^{k,j}S|&\lesssim_{k,j} K_0,\\
 |\mathcal D^{k,0}(Y,V,W)|&\lesssim_k (K_0+\epsilon A)/M\quad(k\ge1),\\
 |\mathcal D^{k,j}(Y,V,W)|&\lesssim_{k,j} P^{-1}\quad(j\ge1).
\end{aligned} \tag{D2}
$$
In addition the undifferentiated fields $Y,V,W$ are bounded.

Use the scalar transport $\mathcal L=\partial_t+w\cdot\partial_x$
on coordinate components. In these coordinates
$$
 \partial_\alpha Y_\beta=S_{\alpha\beta}+\Gamma_a^\gamma{}_{\alpha\beta}Y_\gamma,
 \quad
 \mathcal L Y_\beta=W^\alpha\Gamma_a^\gamma{}_{\alpha\beta}Y_\gamma,
$$
and (5) of O1-01 gives
$$
 \mathcal L S_{\alpha\beta}=
 W^\rho(\Gamma_a^\gamma{}_{\rho\alpha}S_{\gamma\beta}
        +\Gamma_a^\gamma{}_{\rho\beta}S_{\alpha\gamma})
 -(V^0)^{-1}\big((S\mathbf g_a^{-1}S)_{\alpha\beta}
                         +(\mathbf R_a)_{\alpha V\beta V}\big).
$$
The initial $Y$ is $(-\mathcal H(t_*,x,p),p)$.
At the anchor, $S_{ij}=-C a_{ij}$, and the other entries are obtained
using $S(V,\cdot)=0$. All the initial bounds in (D2) follow by (D1),
the root formula and the angular smoothness of $p$ on the annulus.
For $K_0=0$ one has $X=0$ and a flat graph on $I$, so the formulas hold
directly.

For clarity the induction is on $k+j$. At each order first recover the
pure spatial derivatives of $Y$ from $\partial Y=S+\Gamma_a Y$ at one
lower order, then those of $V,W$ by smooth composition.
Set $F=K_0+\epsilon A$. Here $\int_I F\ll1$, $F\lesssim M$ and
$M\ell/P\le1$. Each nontrivial transport commutator has the form
$$
 M\,(\mathcal D^\beta w)\,(M^{-1}\partial_x)\mathcal D^{\alpha-\beta} G,
 \qquad 0<\beta\le\alpha,\quad G=Y\ \text{or}\ S,
$$
up to constant factors, with $\alpha$ the full derivative multi-index.
For derivatives containing $p$, solve first for $Y$. If $\beta$ has
only spatial derivatives the first differentiated factor costs $F/M$.
If it takes all momentum derivatives then the last factor is purely
spatial and costs $F/M$. If both factors contain momentum derivatives
the product before $M$ costs $O(P^{-2})$.
For the top derivatives the same reasoning leaves at most a linear
coefficient $C_{k,j}(F+M/P)$ on the maximum of the unknown derivatives
of $Y$ at this order. In particular the possible first order product
always has a known pure spatial derivative of $Y$.
The differentiated connection terms cost at most
$C_{k,j}\epsilon A$ times this maximum plus $C_{k,j}\epsilon A/P$.
Gronwall with $\int_I(F+M/P)\lesssim1$ gives the last line of (D2).
The derivatives of $V,W$ follow, since $V^0$ stays bounded below.

Now commute the $S$ equation, including the pure spatial case.
Every differentiated $w$ with positive order costs
$O_{k,j}(F/M+P^{-1})$. The already controlled lower derivatives of
$S$ cost $O(K_0)$. In the quadratic term, a derivative of top order
on one $S$ has coefficient $O(K_0)$. The differentiated curvature
costs $O_{k,j}(A^2)$ by (D1), the product rule on
$\Theta_a=Q_a^{-1/2}\partial^2a$, Gauss and (D2) for $V$.
Thus the maximum of the top $S$ derivatives along a ray has an integral
inequality with coefficient $C_{k,j}(F+M/P)$ and source bounded by
$$
 C_{k,j}\big((F+M/P)K_0+A^2\big).
$$
Its integral costs $C_{k,j}K_0$. This proves (D2) in both time directions
without requiring $\delta$ to decrease with the number of derivatives.

For the mixed derivative close to the identity there is a stronger
first order formula. The eikonal equation gives $V(\partial_p U)=0$,
so
$$
 \partial_p U(t,x,p)=Y_t(x,p/|p|),\quad
 \partial_x\partial_p U=I_3+O(\epsilon D+D^2),\quad
 \partial_t\partial_p U=-p/|p|+O(\epsilon^2+\epsilon D+D^2).
 \tag{D3}
$$
Use (6) of O1-01 and $\mathcal L(\partial_p U)=0$, with a transpose
as appropriate to the matrix convention. In particular
$\partial_p C=O(\epsilon)$. Also $w=\mathcal H_\xi(t,x,d_xu)$ satisfies
$\|w-\omega\|_{C^1_\omega}\lesssim\epsilon^2+\epsilon D+D^2$ by (D3),
and $\int_I\|\partial_x w\|_\infty\lesssim\epsilon D+D^2$.

## Transport and signed amplitudes

Equation (8) of O1-01 holds with $S,V,C$ in the new notation. It gives
$$
 |\mathcal D^{k,j} C|\lesssim_{k,j}\epsilon,\qquad
 |\mathcal D^{k,j} dC|\lesssim_{k,j} E(t).
$$
For the next derivative use the coordinate equation for $S$ to recover
$\partial_t S$ from $\partial_x S$ and the right side.
By (D2), (D1) and $E\lesssim M$,
$$
 |\mathcal D^{k,j}\partial_{t,x} S|
 \lesssim_{k,j} MK_0+\epsilon A K_0+K_0^2+A^2\lesssim_{k,j} M E .
$$
For $j\ge1$ the bound on $\mathcal D^{k,j} C$ improves to
$O_{k,j}(\epsilon/P)$ by (D2) since all momentum derivatives fall on $V$.
The formula $\partial V=\mathbf g_a^{-1} S-\Gamma_a V$ costs $O(E)$
with these scaled derivatives. Differentiating (8) now yields
$$
 |\mathcal D^{k,j}\partial^2 C|\lesssim_{k,j}M E,\qquad
 \|h\square_{\mathbf g}c\|_{L^1_I L^\infty_x}
 \lesssim M\|h\|_{L^2_I L^\infty_x}\|E\|_{L^2_I}\lesssim X . \tag{D4}
$$
The full contraction is in harmonic graph coordinates. The term with
two derivatives of $C$ uses only three derivatives of $a$.

In the frequency variable $\xi=\lambda p$, the homogeneous functions
on the actual input annulus are $\lambda U,\lambda C$.
Every derivative in $\xi$ costs $P/\lambda\lesssim M^{-1}$ on the
scaled estimates. With at least one such derivative, (D2) gives the
improvement by $P^{-1}$ used in (P2). The corrected mixed derivative
retains closeness to the identity. Indeed on the unit annulus
$$
 \partial_p d(h C)=(dh)\partial_p C+h\,d\partial_p C,\qquad
 |d\partial_p C|\lesssim M .
$$
For the last bound the spatial components follow from (D2) for $V$,
and the time component follows from
$\partial_t\partial_p V=-w\cdot\partial_x\partial_p V
-(\partial_p w)\cdot\partial_x V+\partial_p(\mathcal L V)$,
where $\mathcal L V$ is the geodesic connection term.
Thus $|\partial_p d(h C)|\lesssim\epsilon M^{-1/4}$.
Consequently $x\mapsto\partial_p(U+h C)$ at each fixed $t,p$ is globally
bi-Lipschitz by the same contraction argument as in (6) of O1-01.
For a unit direction $\omega$ this vector consists of $v$ in the radial
direction and $\nabla_{\mathbb S^2}v$ in the orthogonal plane.

Finally the product formulas (7) and (9) of O1-01 show that any fixed
$j$ angular derivatives of $p_{\mathbf g}(dv)$ and $\square_{\mathbf g}v$
cost at most $C_j P^j X/M$ and
$C_j P^j(\epsilon D+D^2+X)$, respectively, in $L^1_I L^\infty_{x,\omega}$.
The sign truncation $p_+$ is only needed for the flux inequality.
The full angular operator requires the distinct argument in
[the operator note](O1-01-operator.md).
