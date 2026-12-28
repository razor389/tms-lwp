# A8-01 · One-form current and strong traces

21 December 2026 · [Geometry](A8-01-geometry.md) · [Intervals](A8-01-intervals.md) · [Construction](A8-01-energy.md) · [Result](A8-01.md)

Fix the exact smooth background of (G1), and $I=n_pK$ with $K$
a nondegenerate closed subinterval of $[0,1]$. Work in $y=(\tau,z)$.
The metric, solved matrices $H^i=H^i(q)$ of [A6 (E1)](A6-01-energy.md)
and all their derivatives are bounded on this **fixed** background.
Indeed $q\in C H^\infty$, $\partial_\tau q=H^i(q)\partial_i q$
and the coefficients are smooth on the ball. These high bounds need
not be uniform over the family of backgrounds. By [A7 (2)](A7-01.md)
and its threshold choice, $\int_I B^2\le1$.

## Extension of the classical current

We first prove a trace assertion for any real one-form $G$ with
$$
 G\in L^1_I L^2_z,\qquad
 f_G=\mathbf D^\alpha G_\alpha\in L^1_I L^2_z,\qquad
 C_{\mu\nu}=(dG)_{\mu\nu}\in L^1_I L^2_z . \tag{W1}
$$
Both derivatives are distributional in the interior. The curl
components $C_{\mu\nu}$ here are unrelated to the constant affine
map $C$. Then $G$ has a unique representative in $C_I L^2_z$,
and [A4 (W3)](A4-01-oneform.md) holds on every closed subinterval
$J\subset I$ from every $s_0\in J$,
$$
 \sup_J\|G(\tau)\|_2
 \lesssim\|G(s_0)\|_2+\|f_G\|_{L^1_J L^2_z}
                         +\|dG\|_{L^1_J L^2_z}. \tag{W2}
$$
Only plane bounds and profiles enter this estimate.

By harmonicity $\mathbf g^{\alpha\beta}\mathbf\Gamma^\lambda_{\alpha\beta}=0$
also in the linearly transformed chart. Use
$\partial_\tau G_i=\partial_i G_0+C_{0i}$ in the divergence.
The resulting system is
$$
 \partial_\tau G=H^i\partial_iG+b_G,\qquad
 (b_G)_0=(f_G-\mathbf g^{0i}C_{0i})/\mathbf g^{00},
 \qquad (b_G)_i=C_{0i} . \tag{W3}
$$
Indeed the time row of $H^i$ is
$(-2\mathbf g^{0i}/\mathbf g^{00},-\mathbf g^{ij}/\mathbf g^{00})$
and the remaining rows are constant. The right side belongs to
$L^1_I H^{-1}_z$. For $J_R$ as in [A6 (E5)](A6-01-energy.md),
$G_R=J_R G$ therefore belongs to $W^{1,1}_I H^l$ for every finite
integer $l\ge0$ at fixed $R$. Spatial smoothing commutes with
the exterior derivative. Directly from (W3),
$$
 \begin{aligned}
 dG_R&=J_R dG,\\
 f_{G_R}&=\mathbf g^{00}\left(J_R(b_G)_0+
                ([J_R,H^i]\partial_i G)_0\right)
              +\mathbf g^{0i}J_R C_{0i}.
 \end{aligned} \tag{W4}
$$
Here $R$ regularizes the one-form only. The background stays exact.

For $H=H^i$ with $i$ fixed, the extra term satisfies
$$
 \begin{aligned}
 [J_R,H]\partial_iG
 &=\int(\partial_i K_R)(z')\big(H(z-z')-H(z)\big)G(z-z')\,dz'
      -J_R((\partial_i H)G),\\
 \|[J_R,H]\partial_iG\|_2&\lesssim
          \|\partial_z H\|_\infty\|G\|_2 .
 \end{aligned} \tag{W5}
$$
Integrate by parts in the spatial displacement, with
$K_R(z')=R^3 K_1(Rz')$ the kernel. The bound uses
$\||z'|\partial_i K_R\|_1+\|K_R\|_1\lesssim1$ as in
[A6 (L6)](A6-01-limit.md). To see strong convergence, multiply
$\|\partial_z H\|_\infty$ by the sharper bound
$$
 C\sum_{2^j\le4R}\frac{2^j}{R}\|P_j G\|_2+
 C\left(\sum_{2^j>4R}\|P_jG\|_2^2\right)^{1/2}.
$$
Indeed on the low and transition inputs, including the unit ball,
leave $\partial_i$ on the input and use the first kernel moment.
Apply (W5) to the whole high tail using finite overlap before
multiplication. This includes low outputs of two high factors.
The bracket tends to zero by splitting off finitely many terms
and using Cauchy–Schwarz on the rest. It is bounded by $C\|G\|_2$.
The fixed-background derivative bound gives dominated convergence
in $L^1_\tau$. Thus $(f_{G_R},dG_R)\to(f_G,dG)$ in $L^1_I L^2_z$.
There is no assertion of a uniform decay rate in (W5).

For each fixed $R$, extend the continuous representative of $G_R$
constantly past the endpoints and mollify in time. This converges
in $W^{1,1}_I H^l$ and $C_I H^l$. With $l\ge3$ the approximants are
locally $C^1$ on spacetime. Their divergence and curl converge in
$L^1_I L^2_z$ since the coefficients are fixed and bounded.
Apply the classical A4 estimate to differences of such approximants,
then pass the time smoothing limit to obtain (W2) for $G_R-G_{R'}$.
Choose $R=2^k$ and one interior time where all the smoothed traces
equal the spatial mollifications of the same $L^2$ value of $G$.
This is possible outside a countable union of null sets.
The difference traces there tend to zero, so the sequence is
Cauchy in $C_I L^2_z$. Its limit represents $G$ by $L^1_I L^2_z$
convergence. Passing (W2) on each $J$ now permits every choice of
$s_0$, including either endpoint. This proves the trace assertion.

## The scalar normal equation

Let $w\in L^1_I\dot H^1_z$ in its $L^6$ representative, with
$\partial_\tau w\in L^1_I L^2_z$, satisfy
$$
 \square_{\mathbf g} w+\mathcal V w=h^c,\qquad h^c\in L^1_I L^2_z .
$$
The same argument applies with the potential omitted. Initially
$\mathcal Vw\in L^1_I L^2_z$ by [the slice inequality
(P7)](A8-01-intervals.md) and the finite fixed-background
$\sup_I\|\Theta\|_6$. Consequently $G=d_yw$ satisfies (W1)
with $dG=0$ and $f_G=h^c-\mathcal Vw$. We get a strong $C L^2$
trace for $G$. The spatial gradient range of $\dot H^1$ in $L^2$
is closed by completeness, so the spatial rows give a continuous
$\dot H^1$ representative of $w$. Its distributional time derivative
has the continuous $L^2$ representative $G_0$. These are the
traces used for initial data, even at the ends of the interval.

For the uniform bound retain the current in the proof of A4 (W3),
with $Y_0$ its future timelike column, $S[G]=G\otimes G-
\tfrac12\mathbf g\,\mathbf g^{-1}(G,G)$ and
$J^\alpha=-S[G]^\alpha{}_\beta Y_0^\beta$.
The flux $\mathcal H$ and its derivative are
$$
 \begin{aligned}
 \mathcal H(\tau)&=\int\varrho J^0\,dz
    =\int_{\Sigma_\tau}S[G]\big(T,Y_0\big)\,d\mu_g\simeq\|G(\tau)\|_2^2,\\
 \mathcal H'(\tau)&=-\int\varrho\left(
     (h^c-\mathcal Vw)G(Y_0)+
       \tfrac12 S[G]^{\alpha\beta}{}^{(Y_0)}\pi_{\alpha\beta}
                                    \right)dz . \tag{W6}
 \end{aligned}
$$
Here $nJ^0=S[G]\big(T,Y_0\big)$, with the lapse and measures in (G1).
For $Y_0=cT+V$, $V$ spatial, the flux density is
$c(G(T)^2+|G_{\rm sp}|_g^2)/2+G(T)G(V)$ with $c=1+O(E_0)$ and
$|V|_g=O(E_0)$. The classical integrated identity includes
$G^\alpha(dG)_{\alpha\beta}Y_0^\beta$ inside the negative integral.
The spatial cutoff errors tend to zero as in A4. Pass first the
time smoothing limit and then the spatial smoothing limit above.
Divergence and curl converge in $L^1 L^2$, the forms in $C L^2$
and $\|\mathbf D Y_0\|_\infty\lesssim B^2\in L^1_I$ controls the
quadratic term. Hence $\mathcal H$ is absolutely continuous, the
curl term vanishes in the limit and (W6) holds almost everywhere.

For $Z_\varepsilon=(\mathcal H+\varepsilon^2)^{1/2}$, (P7) gives
$$
 |Z_\varepsilon'|\lesssim
 \|h^c\|_2+(B^2+\|\Theta\|_6^2)Z_\varepsilon .
$$
Integrate in either direction from $\sigma$ to $\tau$ and take
$\varepsilon\downarrow0$. Write $J$ for the closed interval
between those times. By [the interval bound (P1)](A8-01-intervals.md),
$$
 \boxed{\displaystyle
 \sqrt{\mathcal H(\tau)}
 \le e^{C E_0^2 |J|^{1/2}}
 \left(\sqrt{\mathcal H(\sigma)}+
 C\|h^c\|_{L^1_J L^2_z}\right) .} \tag{W7}
$$
This includes zero flux, and also holds with $h^c$ replaced by
any scalar normal source. In particular the weaker A7 bound
$\int_I(B^2+\|\Theta\|_6^2)\lesssim E_0^2$ alone suffices for
the original uniform energy claim. The extra short-time estimate
plays no role in existence or uniqueness.
