# A5-01 · Return to the initial slice

21 December 2026 · [Card](A5.md) · [First absorption](A5-01-slabs.md) · [Result](A5-01.md)

Use the hypotheses of [the slab calculation](A5-01-slabs.md).
At this point $X_J=\int_J B^2dt\le2C_1 e^2\le1$ by (S4).
Write $\mathcal Z_a$ for the full orthonormal frame of
[A2-01-frame (R10)](A2-01-frame.md), $\zeta^a$ for its dual and
$\mathsf f=(\Theta(\mathcal Z_a,\mathcal Z_b))_{ab}$.
For $s=3/4$ define
$$
 \begin{gathered}
 d_j^*=2^{sj}\sup_J\|P_j\mathsf f\|_2,\qquad
 D_f=\|(d_j^*)_{j\ge0}\|_{\ell^2},\\
 D_q=\left(\sum_{j\ge0}2^{7j/2}\sup_J\|P_j q\|_2^2\right)^{1/2}.
 \end{gathered}
$$
We will show $D_f+D_q+\sqrt{X_J}\lesssim e_0$.
The order of the square sum and supremum is part of the claim.

## Finiteness and the initial estimates

Write $q_{\rm t}=\partial_t F$ for the time component, to distinguish
it from the unit block. We have
$$
 \partial_t q_i=\partial_i q_{\rm t},\qquad
 \partial_t q_{\rm t}=
 -\frac{2\mathbf g^{0i}\partial_i q_{\rm t}
           +\mathbf g^{il}\partial_i q_l}{\mathbf g^{00}}.
$$
Here $q_i,q_l$ with spatial coordinate indices are components.
Thus $\Theta$ and $\mathsf f$ are bounded analytic coefficients
of the slope and frame applied to spatial derivatives of $q$.
The slice $H^{7/4}$ bounds on the coefficients after subtraction
of their constants and the multiplier bound in A2 give
$\sup_J\|\mathsf f\|_{H^1}\lesssim\sup_J\|q\|_{H^2}$.
Consequently $d_j^*\lesssim2^{-j/4}\sup_J\|\mathsf f\|_{H^1}$
for $j\ge1$ and $D_f$ is finite. This use of a higher norm is
only to justify absorption. On the initial slice the same formulas
at order $s$, with uniformly bounded multipliers, give
$$
 \|\Theta(t_0)\|_{H^s}+\|\mathsf f(t_0)\|_{H^s}\lesssim e_0 . \tag{R1}
$$
By [A2-01 (6) and its derivative estimate](A2-01.md) we also have
$$
 \begin{aligned}
 a_j^*&=\sum_{|l-j|\le6}d_l^*+e^2 2^{-j/4},\qquad
 \Omega_j=\sum_{k\ge0}2^{-|k-j|/4}a_k^*,\\
 \|a^*\|_{\ell^2}+\|\Omega\|_{\ell^2}&\lesssim D_f+e^2,\qquad
 \sup_J\|P_j\partial\mathsf f\|_2\lesssim 2^{j/4}a_j^* .
 \end{aligned} \tag{R2}
$$
All block indices are nonnegative. The derivative includes time.

## Bottom frequencies

Use the interval current of [A4-01-oneform (W3)](A4-01-oneform.md)
on $J$, independently of optical budgets. Its hypotheses hold for
the smooth frame columns and forms below by (R10) of A2, the solved
equations and $X_J\le1$. The normalized lapse satisfies
$n^{-2}=-\mathbf g^{00}$, $T=-n\mathbf g^{-1}dt$ and
$dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$, $\varrho=\sqrt{|\det\mathbf g|}$.
First $dq=0$ and
$$
 \mathbf D^\alpha q_\alpha=(1-q(U_q))\mathbf g^{\alpha\beta}
                \partial_\alpha q_\beta=0,\qquad
 U_q=\mathbf g^{-1}(\ell+q),
$$
since $\mathbf\Gamma^\mu_{\alpha\beta}=U_q^\mu\partial_\alpha q_\beta$.
In particular $\sup_J\|q\|_2\lesssim\|q(t_0)\|_2$.

For $G_b=\Theta(\cdot,\mathcal Z_b)$, Codazzi and minimality give
$$
 \begin{aligned}
 \mathbf D^\alpha G_{b,\alpha}
    &=\Theta_{\alpha\beta}\mathbf D^\alpha\mathcal Z_b^\beta,\\
 (dG_b)_{\alpha\gamma}
    &=\Theta_{\gamma\beta}\mathbf D_\alpha\mathcal Z_b^\beta-
      \Theta_{\alpha\beta}\mathbf D_\gamma\mathcal Z_b^\beta .
 \end{aligned}
$$
Each source is bounded by $CB^2|\Theta|$ in positive component norms.
With $Y_0$ the full future multiplier of (W3), sum
$J_b^\alpha=-S[G_b]^\alpha{}_\beta Y_0^\beta$ over $b$, where
$S[G]=G\otimes G-\tfrac12\mathbf g\,\mathbf g^{-1}(G,G)$.
The signed divergence is
$$
 -\sum_b\left[
 \big((\mathbf D^\alpha G_{b,\alpha})G_{b,\beta}
      +G_b^\alpha(dG_b)_{\alpha\beta}\big)Y_0^\beta
 +S[G_b]^\alpha{}_\beta\mathbf D_\alpha Y_0^\beta\right].
$$
The time flux $H(t)=\sum_b\int S[G_b]\big(T,Y_0\big)d\mu_g$
is comparable to $\|\Theta(t)\|_2^2$ by uniform frame bounds.
As in (W3), spatial exhaustion gives
$H(t)-H(t_0)=\int_{[t_0,t]}\int\sum_b\operatorname{div}_{\mathbf g}J_b
\,\varrho\,dxdt'$ with $|H'|\lesssim B^2 H$.
Thus $H(t)\le e^{C X_J}H(t_0)$, where the exponential is bounded.
We have proved
$$
 \sup_J\|P_0q\|_2+d_0^*\lesssim e_0. \tag{R3}
$$
In particular the unit block requires no inverse derivative.

## Spatial averages and two time directions

Fix a nonnegative smooth even unit mass bump $\kappa_{\rm sp}$
in $|z|<1/4$ and $\psi=-\Delta\kappa_{\rm sp}$.
Its symbol $m_\psi(\xi)=\int e^{iz\cdot\xi}\psi(z)\,dz$ is bounded
below by $|\xi|^2\cos(1/2)$ on $1/2\le|\xi|\le2$.
It obeys $|m_\psi(\xi)|\lesssim\min(|\xi|^2,1)$. For $r=2^{-j}$ write
$U_j=P_r^\psi\mathsf f$ with translations by $rz$ against $\psi(z)dz$.
For $j\ge1$,
$$
 \|P_j\mathsf f(t)\|_2\lesssim\|U_j(t)\|_2,\qquad
 \sum_{j\ge1}2^{2sj}\|U_j(t_0)\|_2^2\lesssim e_0^2 . \tag{R4}
$$
The first follows by division on the annulus. For the second
apply Plancherel and split at $2^j=|\xi|$. Below the split sum
$C2^{2sj}$, above it sum $C|\xi|^4 2^{(2s-4)j}$. The total is
bounded by $C(1+|\xi|^2)^s$. Use (R1). The profile stays fixed
while the time support shrinks.

Take $0<\eta<1/16$ and $Ce\ll\eta$ as in
[A3-01-chord (C9)](A3-01-chord.md). Put
$t_m=(t_0+t_1)/2$, $J^+=[t_0,t_m]$, $J^-=[t_m,t_1]$.
On $\mathcal I_\eta=\{j\ge1:8\eta r\le |J|\}$ use the profiles
$$
 K_\eta^\pm(\theta)=\eta^{-1}k(\pm\theta^0/\eta)\psi(\theta_{\rm sp}),
 \quad F_j^\pm=\mathcal T_j[K_\eta^\pm]\mathsf f,\qquad
 H_{j,b}^\pm=(F_j^\pm)_{ab}\zeta^a .
$$
The nonnegative smooth time bump $k$ has integral one and support in $(1,2)$.
Use the same time bump and $\kappa_{\rm sp}$ for the normalizer
of $\mathcal T_j$. The averaging is in the whole $J$. By (C9)
the full chord support satisfies $\eta r/2\le\pm(t'-t)\le3\eta r$
on the respective half. This gives two traces at the midpoint.

Write $\mathcal L H=(\mathbf D^\alpha H_\alpha,dH)$, and let
$$
 R_j^\pm=\sup_{J^\pm}\|F_j^\pm-U_j\|_2,\qquad
 Z_j^\pm=\sum_b\|\mathcal L H_{j,b}^\pm\|_{L^1_{J^\pm}L^2}.
$$
By (C9) and the thin-support assertion of
[A3-01-sums (S1)](A3-01-sums.md) we have for each sign
$$
 \begin{aligned}
 \|(2^{sj}R_j^\pm)_{j\in\mathcal I_\eta}\|_{\ell^2}
    &\le C(\eta^s+e/\eta)(D_f+e^2),\\
 \|(2^{sj}Z_j^\pm)_{j\in\mathcal I_\eta}\|_{\ell^2}
    &\le C\eta^{-1}e X_J .
 \end{aligned} \tag{R5}
$$
For the first bound the time translation kernel on the sequence
$a_l^*$ is $2^{s(j-l)}\min(1,\eta 2^{l-j})$, of sum $O(\eta^s)$.
The change of chord and density costs $Ce/\eta$ on $\Omega_j$.
For the second bound (S1) uses a time derivative of size $O(\eta^{-2})$
on scaled width $O(\eta)$, and the thin average of $B^2$ normalized
by $\eta r$ has $L^1$ norm $O(X_J)$. The weighted differences in
the commutator are summed at the slice of that weight by (S4)–(S5)
of A3. This is why the second line needs no bound on $D_f$.
The constants displayed as $C$ in (R4)–(R5) are independent of $\eta$.

## Joining the estimates

For $j\in\mathcal I_\eta$ write $E_j^\pm=\sup_{J^\pm}\|F_j^\pm\|_2$.
Apply (W3) on $J^+$ with starting point $t_0$ and on $J^-$ with
starting point $t_m$. Each form is locally $C^1$ with finite energy
by (C8). Both frame conversions have bounded pointwise norms,
independent of $\eta$ and $j$. Thus
$$
 \begin{aligned}
 E_j^+&\lesssim \|U_j(t_0)\|_2+R_j^++Z_j^+,\\
 E_j^-&\lesssim E_j^++R_j^++R_j^-+Z_j^- .
 \end{aligned}
$$
Indeed insert $U_j(t_m)$ between $F_j^-(t_m)$ and $F_j^+(t_m)$.
One must pay both errors. We never differentiate the pair across
$t_m$. Compare to $U_j$ on the two halves once more and apply (R4),
$$
 \sup_J\|P_j\mathsf f\|_2\lesssim
   \|U_j(t_0)\|_2+R_j^++R_j^-+Z_j^++Z_j^- . \tag{R6}
$$
There are exactly two current estimates per such block.

For every remaining $j\ge1$, $|J|2^j<8\eta$. By (R2) the fundamental
theorem of calculus gives
$$
 2^{sj}\sup_J\|P_j(\mathsf f-\mathsf f(t_0))\|_2
 \lesssim |J|2^j a_j^*\le 8\eta a_j^* .
$$
Sum the initial terms by (R1) and finite overlap. Since $\eta\le\eta^s$,
taking square sums of (R3)–(R6) and this last estimate yields
$$
 \boxed{\displaystyle
 D_f\le C e_0+C(\eta^{3/4}+e/\eta)(D_f+e^2)+C\eta^{-1}eX_J .} \tag{R7}
$$
This gives the strengthened form of [L1-01 (14)](L1-01.md). As
a separate check, the thin version of (C8) and [A2-01 (9)](A2-01.md)
give $C\eta^{-1}X_J(e+D_f+e^2)$ on the second line of (R5).
The extra $C\eta^{-1}X_J(D_f+e^2)$ can also be included in the
middle term of (R7) once (S4) is known.

## Reconstructing all slope blocks

The full derivative satisfies
$\partial_\alpha q_\beta=A_{\alpha\beta}^{ab} f_{ab}$ with
$A_{\alpha\beta}^{ab}=a_q^{-1}\zeta^a_\alpha\zeta^b_\beta$.
By [A2-01 (4)](A2-01.md),
$\|A\|_\infty\lesssim1$, $\|\partial_x A\|_4\lesssim e$.
Also $\sup_J\|\mathsf f\|_4\lesssim\sup_J\|\mathsf f\|_{H^s}
\lesssim D_f$ by Plancherel and $H^{3/4}\subset L^4$.
For the convolution kernel $k_j$ of $P_j$,
$$
 \|[P_j,A]\mathsf f\|_2
 \le \||z| k_j\|_1\|\partial_x A\|_4\|\mathsf f\|_4
 \lesssim 2^{-j}e D_f .
$$
Integrate the coefficient difference along a spatial segment,
then use Hölder after translations. This includes arbitrary
cancellation to low output. It follows that
$$
 2^{sj}\sup_J\|P_j\partial q\|_2
 \lesssim d_j^*+2^{-j/4}e D_f .
$$
This argument also applies to $\Theta$ with the factor $a_q^{-1}$
omitted. For $j\ge1$ invert a spatial derivative as in (S2),
now in $L^2_x$. Use (R3) at zero, and sum the squares using
$\sum_{j\ge1}2^{-j/2}<\infty$. We obtain
$$
 e\lesssim D_q\lesssim e_0+(1+e)D_f . \tag{R8}
$$

First choose $\eta$ so the coefficient $C\eta^{3/4}$ in (R7)
is at most $1/8$. Then decrease the allowed $e$ to ensure (S4),
the support condition, $e\le\eta$ and $Ce/\eta\le1/8$.
Absorption in (R7) gives $D_f\lesssim e_0+e^2+e^3/\eta
\lesssim e_0+e^2$. Now (R8) gives $e\le C_2(e_0+e^2)$.
Decrease the threshold once more so $C_2 e\le1/2$. Consequently
$$
 \boxed{D_f+D_q+\sqrt{X_J}\lesssim e_0.} \tag{R9}
$$
No division by $e_0$ occurs. In particular zero slope data give
zero perturbation slope on the whole interval. The initial value
of the height itself is irrelevant to the estimates.
