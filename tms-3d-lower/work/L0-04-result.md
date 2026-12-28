# L0-04 · Frame and Codazzi estimates in three space dimensions

24 December 2026 · [Question](L0.md) · [Conventions](../notes/notation.md)
· [Geometry](L0-01-geometry.md) · [Energy](L0-02-energy.md) · [Review](L0-03-audit.md)

## Result on a given graph

All three estimates in [L0](L0.md) hold. The original increments
also obey the scaled time derivative estimate with **no extra term**.
The quadratic contribution from the time tilt survives. Its largest
input gains a factor $\mu_m^{1/2-\gamma}$ in the $L^2_x$ product
estimate below.

Use $y=C_p X$, renamed $(t,x)$, with $|p|\le A_1$, $Q_p\ge q_1>0$.
Take $q=dF\in C(J,H^\infty)$ from a smooth exact minimal graph
on a closed interval $0<|J|\le1$. Put
$$
 E_t=\|q(t)\|_{H^{1+\gamma}},\qquad E=\sup_J E_t\le\varepsilon,
 \qquad \delta=\gamma-\tfrac12,\qquad 2/3\le\gamma\le3/4 .
$$
The lower equality is included. The smallness threshold and constants
are uniform on this range and in the plane family, times, truncations
and higher norms. They may depend on $A_1,q_1$, the fixed cutoffs
and $C_0$ for displacements. Use $dt,dx$, positive component norms
and one-sided time derivatives at both faces.

Use the projections, Gram normalization and $b_l$ of [L0](L0.md).
For a fixed column $b$ take $w_a=\Theta(e_a,e_b)$ and either
$F_{\rm src}=\mathcal S$ or $F_{\rm src}=\varrho_q\mathcal S$. Set
$$
 \alpha_l(t)=\mu_l\|q_l(t)\|_2,\quad
 \beta_l(t)=\alpha_l(t)+\sum_{\alpha=0}^3\|\partial_\alpha q_l(t)\|_2
 \le b_l,\qquad
 [V]_{l,r}=\|V(t)\|_r+\mu_l^{-1}\sum_{\alpha=0}^3
                                  \|\partial_\alpha V(t)\|_r .
$$
Use a superscript $x$ to omit $\partial_t$. We obtain
$$
 \begin{aligned}
 \|e-I_4\|_\infty+\sup_l\|e^{(l)}-I_4\|_\infty&\lesssim E,\\
 \|\mathbf D e(t)\|_\infty+\sup_l\|\mathbf D^{s_l} e^{(l)}(t)\|_\infty
   &\lesssim B(t)^2,\\
 [\Delta_l F]^x_{l,2}&\lesssim B(t)^2\alpha_l(t),\\
 [\Delta_l F]_{l,2}&\lesssim B(t)^2\beta_l(t).
 \end{aligned} \tag{1}
$$
Here $\Delta_l F=F_l-F_{l-1}$ refers to source increments. No step
requires $\mathcal I(J)\le1$.

## Check of the low output

Use the solved system $\partial_tq=A^i(q)\partial_iq$ with
$A^i_{00}=-2H^{0i}/H^{00}$, $A^i_{0j}=-H^{ij}/H^{00}$,
$A^i_{j0}=\delta^i_j$, $A^i_{jh}=0$, $H=H_q$.
Put $d_m=\|q_m(t)\|_\infty$, $c_m=\sqrt{\mu_m}d_m$,
$f_m=\mu_m^{1+\gamma}\|q_m(t)\|_2$. Finite overlap and Bernstein give
$\|f\|_{\ell^2}\lesssim E_t$, $d_m\lesssim \mu_m^{-\delta}f_m$,
$\sum d_m\lesssim E_t$. Thus $q,s_k$ stay in the smooth coefficient
ball with $Q\ge Q_p/2$, $-H^{00}\simeq1$.

For a smooth matrix $G$ with bounded derivatives and values there,
$$
 \|\mathsf S_k(G(q)\partial_i q)\|_\infty\lesssim
 \Lambda_k:=\sum_m\min(\mu_m,\mu_k)d_m,\qquad
 \mu_k^{-1/2}\Lambda_k=\sum_m2^{-|m-k|/2}c_m .                 \tag{2}
$$
For $m\le k$ differentiate the input. For $m>k$ transfer the derivative
to the output or to $G$. In the second case
$\|\partial_iG(q)\|_3\lesssim\sum_m\mu_m^{-\delta}f_m\lesssim E_t$
and the $L^{3/2}$ kernel costs $\mu_k$. An $L^2$ kernel here would
cost $\mu_k^{3/2}$, losing $\mu_k^{1/2}$. Thus
$\|\partial s_k\|_\infty\lesssim\Lambda_k$ and
$\sum_k d_k\Lambda_k\lesssim B^2$ by discrete convolution.

Differentiation before truncation gives
$$
 \partial_t^2 q=\partial_i(A^i A^j\partial_jq)+R,\qquad
 R=dA^i[\partial_tq]\partial_i q-dA^i[\partial_iq]\partial_t q .
                                                               \tag{3}
$$
Only $R_0$ can be nonzero. With $z_i=\partial_i q_0$,
$W_{ij}=\partial_i q_j$, $v=\partial_t q_0$ (subscripts on $q$
in this expansion denote components),
$$
 R_0=4\ell_0(|z|^2-v\operatorname{tr}W)
 +\ell_j(z_j\operatorname{tr}W-z_iW_{ij})
 +O(|q|\,|\partial_x q|^2).
$$
Indeed $dH_0[h]=-h^\sharp\otimes\ell^\sharp-\ell^\sharp\otimes h^\sharp$
with $\sharp=m^{-1}$, so
$dA^i_{00}(0)[h]=2\ell_0 h_i+2\ell_i h_0$ and
$dA^i_{0j}(0)[h]=-2\ell_0 h_0\delta_{ij}-\ell_i h_j-\ell_j h_i$.
Substitution into (3) uses $W=W^T$.

For a product of two spatial derivatives with any bounded
coefficient order the input indices $n\le m$. For either order,
before projecting, the sum of $L^2$ costs with $m\ge r$ is bounded by
$$
 C\sum_{m\ge r}\mu_m^{-\delta}f_m
     \sum_{n\le m}2^{-(m-n)/2}c_n
 \lesssim \mu_r^{-\delta}E_t B .                              \tag{4}
$$
Use $\|\partial_xq_n\|_\infty\lesssim\mu_n^{1/2}c_n$,
$\|\partial_xq_m\|_2\lesssim\mu_m^{-\gamma}f_m$, then Young and
Cauchy–Schwarz. This covers separated and comparable inputs at any
output. The solved equation puts all of $R$ in this class. At
$\mathsf S_k$ take $r=k+1$ and use the $L^2$ kernel of size
$C\mu_k^{3/2}$. When both inputs are at most $k$, the sums of
derivative norms in $L^\infty$ cost respectively $C\mu_k^{1/2}B$
and $C\mu_k^{1-\delta}E_t$. Thus
$$
 \|\mathsf S_k R\|_\infty\lesssim \mu_k^{3/2-\delta}E_t B,\qquad
 \|\partial^2 s_k\|_\infty\lesssim
       \mu_k\Lambda_k+\mu_k^{3/2-\delta}E_t B
       \lesssim\mu_k^{3/2}B .                                 \tag{5}
$$
For the divergence in (3) and mixed derivatives use (2) and spatial
output Bernstein. All kernel estimates include $k=0$.

## From the recurrence to (1)

The [geometry calculation](L0-01-geometry.md), (G6)–(G10),
derives the projection and Gram normalization. For $v=s_k$,
$v_-=s_{k-1}$ and $P=I_4-U_v\otimes q_k$ the derivative
$D_{\alpha,k}=\mathbf D^{v}_\alpha Y_k$ satisfies
$$
 D_{\alpha,k}=P D_{\alpha,k-1}
   +\big[a_{v_-}^2(H_v q_k)\otimes\partial_\alpha v_-
        -a_v^2(H_v\partial_\alpha v)\otimes q_k\big]Y_{k-1}.    \tag{6}
$$
The block is undifferentiated in both terms. Products of transitions
are bounded by $\exp(C\sum d_k)$. Thus
$\|D_k\|_\infty\lesssim\sum_{i\le k}d_i\Lambda_i\lesssim B^2$,
also $\lesssim E_t\Lambda_k$. Metric compatibility makes the Gram
derivative linear in $D_k$. The branch at $I_4$ of
$(m^{-1}G_k)^{-1/2}$ gives the same bounds for the full normalized
derivative. Smooth convergence on the given graph gives (L0.1).

The [energy calculation](L0-02-energy.md), (E7)–(E11), recovers
(6) in coordinates and specifies the two source slots. By (G16)
the trace is $-M_{00,b}+\sum_i M_{ii,b}$ and the curl is
$M_{ca,b}-M_{ac,b}$. Keep $\partial_t s_k=\mathsf S_k\partial_t q$
in (6), put $a_v A^i(v)\partial_i v$ in the time row of
$\Theta^{[k]}$, and include $1$ or $\varrho_v$ before differencing.
The exact density is $\varrho_q\,dt\,dx=n\,dt\,d\mu_g$.

For $k=l,l-1$, $\mu=\mu_l$, differentiating (6) once gives
$[D_k]_{l,\infty}\lesssim\min(B^2,E_t\sqrt\mu B)$ by (G14)
and its refinement. In particular the estimate can be used even
when $B$ is large. In the last step put $q_l$ in scaled $L^2$.
Its cost is $\beta_l(t)/\mu$, or $C\alpha_l(t)/\mu$ for spatial
derivatives alone. The factors $\partial s_k,D_{l-1}$ paired with it
cost $C\sqrt\mu B$ in scaled $L^\infty$ by (2), (5) and the refinement.
For the solved form one can also use $C\Lambda_l$ by spatial Bernstein
on $\partial s_k$. Differencing coefficient, connection and form costs
$$
 C\beta_l(t)\big(\mu^{-1}B^2\Lambda_l+
                       \mu^{-1}\sqrt\mu B\Lambda_l+B^2\big)
 \lesssim \beta_l(t) B^2 .
$$
Spatially the same calculation uses $\alpha_l(t)$ throughout, proving
(1). No spatial support assumption on the increments is used.

## Translations and the order of summation

For $I\subset J$, $|h|=|(\tau,z)|\le C_0 a$, $0<a\le1$, write
$I_\tau=I\cap(I-\tau)$, $\omega_l(a)=\min(1,a\mu_l)$.
For each increment use the segment $t+s\tau,x+sz$ when $a\mu_l\le1$
and both values otherwise. For either sign of $\tau$,
$I_\tau+s\tau\subset I$ with Jacobian one. Minkowski and (1) give
$$
 \sup_{|h|\le C_0a}\int_{I_\tau}\|\delta_h F_{\rm src}(t)\|_2\,dt
 \lesssim \int_I B(t)^2\sum_l\omega_l(a)\beta_l(t)\,dt
 \le \mathcal I(I)\sum_l\omega_l(a)b_l .                      \tag{7}
$$
The supremum stays outside the integral. Smooth convergence identifies
the series, also at either time face. An empty intersection costs zero.

For any nonnegative $v_l$, let $d_v(a)=\sum_l\omega_l(a)v_l$.
The kernel on $\mu_l^\gamma v_l$ for $\mu_j^\gamma d_v(\theta/\mu_j)$ is
$\min(\theta 2^{(1-\gamma)(l-j)},2^{-\gamma(l-j)})$. Its $\ell^1$
norm is $O(\theta^\gamma)$ by splitting at $\log_2(1/\theta)$.
Thus for $0<\theta\le1$,
$$
 \|(\mu_j^\gamma d_b(\theta/\mu_j))_{j\ge0}\|_{\ell^2}
 \lesssim\theta^\gamma\|(\mu_l^\gamma b_l)_{l\ge0}\|_{\ell^2}. \tag{8}
$$

There is also an estimate directly on the integrated differences.
On each slice $V_l=A^i(s_l)\partial_i s_l$ satisfies
$[V_l-V_{l-1}]^x_{l,2}\lesssim\alpha_l(t)$ by the same spatial
form estimate without $a_v$. Its limit is $\partial_t q$.
At spatial output $j\le l$ use the value, including the ball.
For $j>l$ invert one spatial derivative on the annulus.
The cost after weighting by $\mu_j^\gamma$ is
$$
 C\mu_l^\gamma \alpha_l(t)
 \min(2^{\gamma(j-l)},2^{-(1-\gamma)(j-l)}).
$$
The kernel is summable. Thus
$\|(\mu_l^\gamma\beta_l(t))_l\|_{\ell^2}\lesssim E_t$ by finite
overlap for $q$ and the same-slice bound for $\partial_tq$.
Apply Minkowski to the middle of (7), then (8) with $v_l=\beta_l(t)$,
to obtain
$$
 \left\|\left(\mu_j^\gamma
   \sup_{|h|\le C_0\theta/\mu_j}
   \int_{I_\tau}\|\delta_h F_{\rm src}(t)\|_2\,dt
   \right)_{j\ge0}\right\|_{\ell^2}
 \lesssim \theta^\gamma\int_I B(t)^2 E_t\,dt .                \tag{9}
$$
This uses a different order of operations from estimating the
separate time suprema in (8). It leaves the propagation of that
sequence open. The same output argument with (1) gives
$\|F_{\rm src}(t)\|_{H^\gamma}\lesssim B(t)^2 E_t$.
