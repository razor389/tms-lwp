# L14-01 · Codazzi contractions and derivatives of the projection

24 December 2026 · [Card](L14.md) · [Frame](../tex/frame.tex)
· [Notation](../notes/notation.md)

## Scope and statement

On the exact smooth graph of Lemma 1, (L14.1) and both bounds in
(L14.2) hold, including the ball and the two time faces. The full
source argument only needs $\|\partial^2s_j\|_\infty\lesssim
\mu_j^{3/2}B$. The estimate by $\mu_j\Lambda_j$ alone fails at
every fixed nonzero time tilt, as shown in (G8) below.

Work in the fixed chart $y=C_pX=(t,x)$ from eq:frame-chart, with
$|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$, $J$ closed,
$0<|J|\le1$. Take $2/3\le\gamma\le3/4$ and
$E_t=\|q(t)\|_{H^{1+\gamma}}$, $\sup_J E_t\le\varepsilon$ as in
Lemma 1. The smallness threshold and constants use only $A_1,q_1$
and the fixed cutoff. Use positive component norms with $dx,dt$
and the interior limits of coordinate derivatives at the faces.
All estimates below are on each slice. No mass bound is used.

## Immersion, orientation and signed trace

Write $P(v)=p+C_p^T v$, $\ell=C_p^{-T}p$, $a_v=Q(P(v))^{-1/2}$,
$\mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v$,
$H_v=\mathbf g_v^{-1}$ and $U_v=H_v(\ell+v)$. In the physical
ambient metric $\bar m=m+dw^2$, $Z=(0,1)$, fix the tangent map
and the upward normal by
$$
 \mathcal E_v h=(C_p^{-1}h,(\ell+v)(h)),\qquad
 \nu_v=a_v(-m^{-1}P(v),1),\qquad
 Z=\mathcal E_v U_v+a_v\nu_v .
$$
Use $\mathbf g=\mathbf g_q$, $T=-nH_q\,dt$, $n=(-H_q^{00})^{-1/2}$,
$\partial_t=nT+\beta_{\rm sh}$ and the oriented orthonormal frame
$e$ of Lemma 1 with $e_0$ future. The slice normal $T$ can differ
from $e_0$. On the future branch take $L'=H_q\,du$,
$L=bL'=T+N$, $b^{-1}=-T(u)$, $\underline L=T-N$. The volumes are
$$
 dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g
      =nb\,dt\,d\mu_\gamma\,du,\qquad
 \varrho_v=Q_p^{-1/2}/a_v ,
$$
where the last coarea identity applies on a regular optical patch.
The chart preserves the physical slices. All metric coefficients and
their fixed derivatives in $v$ are uniformly bounded on the common
small ball with $Q(P(v))\ge Q_p/2$, $-H_v^{00}\ge1/2$.

The derivative of $\mathcal E_q$ is $Z\otimes\partial_\alpha q$.
Its tangential and normal parts give
$\mathbf\Gamma^\sigma_{\alpha\beta}=U_q^\sigma\partial_\alpha q_\beta$
and $\Theta_{\alpha\beta}=a_q\partial_\alpha q_\beta$. Differentiating
orthogonality and the unit length of $\nu_q$ gives
$\partial_\lambda\nu_q=-a_q\mathcal E_q H_q\partial_\lambda q$.
Pairing with $Z$ gives
$\partial_\lambda a_q=-a_q(\partial_\lambda q)(U_q)$. Hence
$$
 \begin{aligned}
 a_q^{-1}(\mathbf D_\lambda\Theta)_{\alpha\beta}
  ={}&\partial_{\lambda\alpha}q_\beta
       -(\partial_\lambda q)(U_q)\partial_\alpha q_\beta\\
     &-(\partial_\alpha q)(U_q)\partial_\lambda q_\beta
       -(\partial_\beta q)(U_q)\partial_\lambda q_\alpha .
 \end{aligned}                                                     \tag{G1}
$$
All three slots are symmetric since $q=dF$. Thus
$H_q^{\lambda\alpha}(\mathbf D_\lambda\Theta)_{\alpha\beta}
=\partial_\beta(\operatorname{tr}_{\mathbf g}\Theta)=0$ by metric
compatibility and the exact equation. In a null frame the same trace
at a vector $V$ is
$$
 -\tfrac12\big((\mathbf D_L\Theta)(\underline L,V)
              +(\mathbf D_{\underline L}\Theta)(L,V)\big)
       +\sum_{A=1}^2(\mathbf D_{e_A}\Theta)(e_A,V).
$$

Now use $b$ as a fixed column label, $0\le b\le3$. Write
$w_a=\Theta(e_a,e_b)$ and
$M_{ca,b}=\Theta(\mathbf D_{e_c}e_a,e_b)+\Theta(e_a,\mathbf D_{e_c}e_b)$.
The scalar derivative equals
$e_c w_a=(\mathbf D_{e_c}\Theta)(e_a,e_b)+M_{ca,b}$, so
$$
 \mathcal S=(m^{ca}e_c w_a,\ e_c w_a-e_a w_c)
   =\left(-M_{00,b}+\sum_{i=1}^3M_{ii,b},\ M_{ca,b}-M_{ac,b}\right).
                                                                     \tag{G2}
$$
The first slots in the difference give $\Theta([e_c,e_a],e_b)$.
The other slots keep both derivatives of the chosen column with
opposite signs.

### Sign tests

For $q=0$, $u=x\cdot\omega-t$ has $L'=L=\partial_t+\omega\cdot\partial_x$
and $n=b=1$ in the chart. The projected frame is constant and
$\Theta=0$ at every tilt.

For a local null jet take $p=0$, $u=x^1-t$, $\xi=du$,
$F=f(u)$ for a small smooth compactly supported profile $f$,
$z=f'(u)$, $\xi^\sharp=m^{-1}\xi$. Then $Q=1$,
$H_q\xi=\xi^\sharp$, $\Theta=f''\xi^{\otimes2}$,
$\mathbf D\Theta=f'''\xi^{\otimes3}$. The columns of
$I_4-\frac12z^2\xi^\sharp\otimes\xi$ are parallel and orthonormal
by the connection formula. This is also the projected frame on this
profile. In fact for $s_j=z_j\xi$, put
$h_j=\sum_{k\le j}z_k(z_k-z_{k-1})$ with $z_{-1}=0$ and
$A=\xi^\sharp\otimes\xi$. Since $A^2=0$,
$Y_j=I_4-h_j A$, $m^{-1}G_j=I_4+(z_j^2-2h_j)A$, so normalization
gives $e^{(j)}=I_4-\tfrac12z_j^2 A$ and $K_j=0$.

To check the individual terms of (G2), rotate these parallel
columns $1,2$ through angle $\sigma x^1$ with positive rotation
toward column $2$. At the origin assume $f'(0)=0$,
$f''(0)=a\ne0$, $f'''(0)\ne0$. There
$\Theta_{\underline L\underline L}=4a$, and the only nonzero
frame derivatives are $\mathbf D_{e_1}e_1=\sigma e_2$,
$\mathbf D_{e_1}e_2=-\sigma e_1$. With $b=2$, direct differentiation
of $f''\xi(e_a)\xi(e_2)$ gives trace $-\sigma a$ and
$e_1w_0-e_0w_1=\sigma a$, agreeing with $M_{1a,2}=-\sigma a\xi_a$.
With $b=1$, $e_1w_2-e_2w_1=-\sigma a=M_{12,1}-M_{21,1}$.
The rotation tests the tensor identity only. These planar profiles
are local algebra checks outside the finite spatial norm hypothesis.

## Cutoff derivatives on one slice

Use the spatial multipliers $\mathsf S_j,P_j$ of Lemma 1, including
$P_0=\mathsf S_0$. Let $q_j=P_jq$, $s_j=\mathsf S_j q$,
$\mu_j=2^j$, $d_j=\|q_j\|_\infty$, $c_j=\sqrt{\mu_j}d_j$,
$f_j=\mu_j^{1+\gamma}\|q_j\|_2$, $B=\|c\|_{\ell^2}$ and
$\delta=\gamma-1/2$. By bounded overlap and spatial Bernstein,
$\|f\|_{\ell^2}\lesssim E_t$ and
$d_j+\|\partial_x q_j\|_3\lesssim\mu_j^{-\delta}f_j$.
In particular $\sum d_j+\|\partial_x q\|_3\lesssim E_t$.
From the first derivative bound in Lemma 1 and
$\mu_j^{-1/2}\Lambda_j=\sum_k2^{-|k-j|/2}c_k$,
$$
 \begin{gathered}
 \|\partial_{t,x}s_j\|_\infty+\|\partial_{t,x}q_j\|_\infty
 \lesssim\Lambda_j=\sum_k\min(\mu_j,\mu_k)d_k
 \lesssim\min(\mu_j E_t,\sqrt{\mu_j}B),\\
 \sum_{k\le j}d_k\Lambda_k\lesssim\min(B^2,E_t\Lambda_j).
 \end{gathered}                                                     \tag{G3}
$$
Use $s_{-1}=0$, $\Lambda_{-1}=0$. The solved rows of eq:frame-solved
are $\partial_t q=A^i(q)\partial_i q$ with first row
$(-2H_q^{0i}/H_q^{00},-H_q^{ij}/H_q^{00})$ and spatial rows
$(\delta_{hi},0)$. Differentiate on the exact graph and transfer the
spatial derivative to the product to obtain
$$
 \begin{aligned}
 \partial_t^2 q&=\partial_i(A^i A^h\partial_h q)+\mathcal R,\\
 \mathcal R&=dA^i[\partial_tq]\partial_iq-dA^i[\partial_iq]\partial_tq .
 \end{aligned}                                                     \tag{G4}
$$

For the divergence use
$\|\mathsf S_j(C(q)\partial_h q)\|_\infty\lesssim\Lambda_j$ for
$C=A^iA^h$. For $k\le j$, bound $\partial_h q_k$ by $C_*\mu_kd_k$.
For $k>j$, transfer $\partial_h$ onto the output or onto $C(q)$.
If $L_j$ is the cutoff kernel, its scaled three-dimensional norms
are
$$
 \|L_j\|_1\lesssim1,\qquad
 \|\partial_x L_j\|_1+\|L_j\|_{3/2}\lesssim\mu_j,\qquad
 \|L_j\|_2\lesssim\mu_j^{3/2}.
$$
Thus the two high terms together cost at most
$C_*\mu_j(1+\|\partial_x q\|_3)d_k$. The outer derivative costs
$O(\mu_j)$ by spatial support of the output.

After inserting the solved rows, $\mathcal R$ is a sum of products
of two spatial derivatives of $q$ with bounded coefficients. For
both inputs $\le j$, use the $L^1$ kernel and
$$
 \sum_{k\le j}\|\partial_x q_k\|_\infty
 \lesssim\min\left(\sum_{k\le j}\mu_k^{1/2}c_k,
                   \sum_{k\le j}\mu_k^{1-\delta}f_k\right)
 \lesssim\min(\sqrt{\mu_j}B,\mu_j^{1-\delta}E_t).
$$
Use one bound on each factor. Otherwise order the two inputs
$k\le r$, $r>j$, allowing either permutation and $k>j$ as well.
The $L^2$ kernel costs at most
$$
 C_*\mu_j^{3/2}\sum_{r>j}\mu_r^{-\gamma} f_r
                  \sum_{k\le r}\mu_k^{1/2}c_k
 \lesssim \mu_j^{3/2}B\sum_{r>j}\mu_r^{-\delta}f_r
 \lesssim \mu_j^{3/2-\delta}E_t B .
$$
The geometric sums are uniform for $1/6\le\delta\le1/4$.
The coefficients can have arbitrary spatial frequencies.
Spatial or mixed second derivatives cost $O(\mu_j\Lambda_j)$ by
spatial Bernstein applied to (G3), hence
$$
 \begin{aligned}
 \|\mathsf S_j\mathcal R\|_\infty&\lesssim\mu_j^{3/2-\delta}E_t B,\\
 \|\partial_{t,x}^2s_j\|_\infty&\lesssim
        \mu_j\Lambda_j+\mu_j^{3/2-\delta}E_t B
        \lesssim\mu_j^{3/2}B .
 \end{aligned}                                                     \tag{G5}
$$

### Tilt and the failed strengthening

Write $\ell=(\kappa,r)$, $q=(V,Z_{\rm sp})$, $h=\partial_x V$,
$W_{ij}=\partial_i(Z_{\rm sp})_j$, $D=\operatorname{tr}W$.
Here $W=W^T$. At zero slope the inverse derivative is
$dH_0[v]=-v^\sharp\otimes\ell^\sharp-\ell^\sharp\otimes v^\sharp$,
where $\sharp=m^{-1}$. Thus the varying row has derivatives
$$
 dA^i_{00}(0)[v]=2(\kappa v_i+r_i v_0),\qquad
 dA^i_{0j}(0)[v]=-2\kappa v_0\delta_{ij}-r_i v_j-v_i r_j .
$$
Insert these into the equation and (G4), using
$\partial_t q=(D,h)+O(|q||\partial_x q|)$ in the quadratic term.
The spatial remainder vanishes and
$$
 \begin{aligned}
 \partial_t V
  &= D+2\kappa(Z_{\rm sp}\cdot h-VD)
       +2r\cdot(Vh-W Z_{\rm sp})+O(|q|^2|\partial_x q|),\\
 \mathcal R_{\rm t}
  &=4\kappa(|h|^2-D^2)+r\cdot(Dh-Wh)+O(|q||\partial_x q|^2).
 \end{aligned}                                                     \tag{G6}
$$
On a face with $F=0$, $Z_{\rm sp}=W=0$,
$\partial_t Z_{\rm sp}=h$, $\partial_t D=\Delta_x V$.
Differentiate the first row of (G6) before restricting. For
$\|\partial_x^k V\|_\infty\lesssim d\lambda^k$, $k=0,1,2$,
$d\ll1$, this gives
$$
 \partial_t^2 V=\Delta_x V+
      2\kappa(|\partial_x V|^2-V\Delta_x V)+O(d^3\lambda^2).
                                                                     \tag{G7}
$$
Indeed $\partial_t V=O(d^2\lambda)$,
$\partial_t h=O(d^2\lambda^2)$ on the face, so the terms with $r$
are cubic. The remaining Taylor error has a smooth coefficient
times two slopes and a spatial derivative, so differentiation
costs at most $C_*d^3\lambda^2$ by the solved system.

Fix any admissible $\kappa\ne0$ and any $j\ge0$. Put $\mu=\mu_j$,
$\lambda\ge8\mu$, $d=\eta\mu^{3/2}\lambda^{-1-\gamma}$,
$V=d\,\psi(\mu x)\cos(\lambda x^1)$, with $\psi$ real Schwartz,
$\psi(0)=1$, $\operatorname{supp}\widehat\psi\subset\{|\xi|<1/8\}$.
Take $F(0)=0$, $\partial_t F(0)=V$. These compatible data have
$E_0\lesssim\eta$, $\Lambda_j(0)\simeq\mu d$ by bounded overlap,
uniform kernel bounds and reconstruction. The smooth graph on
either half of $|t|\le(\log 2)/(4\lambda)$ follows from the
realization in sec:frame-series with radius $2\lambda$ and fixed
small $\eta$. That proof uses symmetry at zero and the uniformly
convergent rational coefficient expansion on the common small
ball, so it applies also for mixed tilt. The linear term misses the
cutoff, and $|\partial_x V|^2-V\Delta_x V$ equals
$d^2\lambda^2\psi(\mu x)^2+O(d^2\mu^2)$. The mean passes unchanged.
Consequently, for fixed $\mu$ as $\lambda\to\infty$,
$$
 \frac{\|\partial_t^2 s_j(0)\|_\infty}{\mu\Lambda_j(0)}
   \gtrsim |\kappa|\eta\,\mu^{-1/2}\lambda^{1-\gamma}
   \longrightarrow\infty .                                       \tag{G8}
$$
For $\kappa=0$ this test gives no obstruction.

## Two time prescriptions and the projection

For $v=s_j$ define $\Theta^{[j]}$ by the spatial rows
$a_v\partial_i v$ and time row $a_v A^i(v)\partial_i v$.
The connection uses the closed slope $v$ with
$\partial_t v=\mathsf S_j\partial_t q$. Its actual second form
has time row $a_v\mathsf S_j(A^i(q)\partial_i q)$, which can differ
from the solved row even at $v=0$ on an entire face, as in
sec:frame-high. Only $\Theta^{[j]}$ uses the solved prescription.
In the right side of (G2) use $\Theta^{[j]}$, $e^{(j)}$, and the
$a$th column of $(e_c^{(j)})^\alpha K_{\alpha,j}$ for
$\mathbf D_{e_c}e_a$. For $F_{\rm src}=\mathcal S$ take $F_j$
equal to these contractions. For $F_{\rm src}=\varrho_q\mathcal S$
multiply them by $\varrho_{s_j}$ at that level to get $F_j$.
Set $F_{-1}=0$ and
$\Delta_j F_{\rm src}=F_j-F_{j-1}$. This definition requires no
Codazzi equation for the approximants.

With a minus for $j-1$, put $v_-=s_{j-1}$,
$R_j=I_4-U_v\otimes q_j$, $Y_j=R_jY_-$, $Y_{-1}=I_4$, and
$D_{\alpha,j}=\partial_\alpha Y_j+(U_v\otimes\partial_\alpha v)Y_j$.
In each of the four coordinate rows eq:frame-recurrence gives
$$
 D_{\alpha,j}=R_jD_{\alpha,-}
  +\big[a_{v_-}^2(H_vq_j)\otimes\partial_\alpha v_-
       -a_v^2(H_v\partial_\alpha v)\otimes q_j\big]Y_- .
                                                                    \tag{G9}
$$
In particular the term $-U_v\otimes\partial_\alpha q_j$ in
$\partial_\alpha R_j$ cancels the corresponding part of the
connection. This includes $\alpha=0$.

For $G_j=Y_j^T\mathbf g_vY_j$, $C(G)=(m^{-1}G)^{-1/2}$,
$e^{(j)}=Y_j C(G_j)$, metric compatibility gives
$$
 K_{\alpha,j}=D_{\alpha,j}C(G_j)+Y_j dC_{G_j}
 \big[D_{\alpha,j}^T\mathbf g_vY_j+Y_j^T\mathbf g_vD_{\alpha,j}\big].
$$
Thus $K_j$ is linear in the array $D_j$ with a smooth coefficient
of $(v,Y_j)$, including the change of Gram normalization.
The power series and all required coefficient derivatives are
bounded in a common neighborhood of $(0,I_4)$. In particular,
for each of the two density choices there is a smooth family of
bilinear maps $\mathfrak C$ such that
$$
 F_j=\mathfrak C(s_j,Y_j)[D_j,\partial_x s_j].
                                                                    \tag{G10}
$$
This also holds at $-1$ with $D_{-1}=0$.

## One further derivative and increments

Let $\mathcal A$ be the three spatial directions or all four
coordinate directions. Write
$$
 [V]_{j,p}^{\mathcal A}=\|V\|_p+
     \mu_j^{-1}\sum_{\beta\in\mathcal A}\|\partial_\beta V\|_p,\quad
 \alpha_j=\mu_j\|q_j\|_2,\qquad
 \beta_j=\alpha_j+\sum_{\beta=0}^3\|\partial_\beta q_j\|_2 .
$$
In the next estimates suppress $\mathcal A$ on brackets. Use
$(\tau_j,W_j^*)=(\alpha_j,\Lambda_j)$ for spatial brackets and
$(\tau_j,W_j^*)=(\beta_j,\Lambda_j+\mu_j^{1/2-\delta}E_t B)$ for full
brackets. Thus $W_j^*\lesssim\sqrt{\mu_j}B$. For $k=j-1,j$,
$$
 \begin{aligned}
 [\partial_{t,x}s_k]_{j,\infty}&\lesssim W_j^*,&
 [\partial_x s_k]_{j,\infty}&\lesssim\Lambda_j,\\
 [q_j]_{j,2}&\lesssim \tau_j/\mu_j,&
 [\partial_x q_j]_{j,2}&\lesssim \tau_j .
 \end{aligned}                                                     \tag{G11}
$$
Use (G3), (G5) and spatial Bernstein, also on $\partial_t s_k$
and $\partial_t q_j$. The spatial version needs only (G3).

From eq:frame-before and (G3),
$\|D_k\|_\infty\lesssim\min(B^2,E_t\Lambda_k)$.
In particular $\|\partial_{t,x}Y_k\|_\infty+
\|\partial_{t,x}R_k\|_\infty\lesssim\Lambda_k$ for $k\ge0$.
Differentiate (G9) at step $k$ in direction $\beta\in\mathcal A$.
For every $\alpha$, the new remainder satisfies
$$
 \begin{aligned}
 \|\partial_\beta D_{\alpha,k}-R_k\partial_\beta D_{\alpha,k-1}\|_\infty
 &\lesssim \Lambda_k\|D_{k-1}\|_\infty+
      (1+d_k)\Lambda_k^2 + d_k\mu_k W_k^*\\
 &\lesssim\mu_k B^2 .
 \end{aligned}                                                     \tag{G12}
$$
The first term differentiates $R_k$. The second differentiates
the coefficients, $Y_{k-1}$ or $q_k$. The last covers both
$q_k\partial_{\beta\alpha}s_{k-1}$ and
$(\partial_{\beta\alpha}s_k)q_k$ by (G11). It uses
$d_k\le B/\sqrt{\mu_k}$. The consecutive products of the $R_k$
are bounded by $\exp(C_*\sum d_k)$. Iteration from $D_{-1}=0$
and $\sum_{k\le j}\mu_k\le2\mu_j$ therefore give
$$
 [D_{j-1}]_{j,\infty}+[D_j]_{j,\infty}\lesssim B^2 .
                                                                    \tag{G13}
$$

Use the product rule with exactly one factor in the scaled
$L^2$ bracket. All smooth coefficients of $(s_k,Y_k)$ for
$k=j-1,j$ are bounded in the scaled supremum bracket by
$\Lambda_j/\mu_j\lesssim E_t$ for their differentiated part.
The identity $Y_j-Y_-=-U_v\otimes(q_j\circ Y_-)$ and (G11)
bound the increment of the pair by $C_*\tau_j/\mu_j$ in the
$L^2$ bracket. The same holds for every such coefficient by
integrating its derivative along the straight segment, including
the density. Subtract $D_{\alpha,-}$ in (G9). Place $q_j$ in
the $L^2$ bracket throughout. Equations (G11) and (G13) give
$$
 [D_j-D_-]_{j,2}
       \lesssim (\tau_j/\mu_j)(B^2+W_j^*).
                                                                    \tag{G14}
$$
The $B^2$ term pays for $(R_j-I_4)D_-$. If both derivatives land
on the newest input in the last term of (G9), use
$\mu_j^{-1}\|q_j\|_2\|\partial_{\beta\alpha}s_j\|_\infty$
or $\mu_j^{-1}\|\partial_\beta q_j\|_2
\|\partial_\alpha s_j\|_\infty$. This includes $\alpha=\beta=0$.
No $L^2$ bound for $\partial_t^2q_j$ is needed.

Telescope the coefficient, then $D$, then the spatial derivative
in (G10). The three costs are
$$
 [\Delta_j F_{\rm src}]_{j,2}
 \lesssim \tau_j\left(
   \frac{B^2\Lambda_j}{\mu_j}
   +\frac{(B^2+W_j^*)\Lambda_j}{\mu_j}+B^2\right)
 \lesssim B^2 \tau_j .                                              \tag{G15}
$$
Use $\Lambda_j/\mu_j\lesssim E_t$ with every $B^2$ term and
$W_j^*\Lambda_j/\mu_j\lesssim B^2$ with the remaining term.
This proves (L14.2) even for large $B$. No frequency support of
the source or its increments entered. All initial steps at
$j=0$ use the same bounds.

Lemma 1 gives smooth convergence of the frame and connection,
including one-sided derivatives at both faces. On this fixed
smooth graph, $\partial_x s_j\to\partial_x q$ with all fixed
derivatives in $C(J,L^2)$ by the solved rows and the high spatial
norms. Thus (G10) converges there to the corresponding exact
source, using $\partial_tq=A^i(q)\partial_i q$ in the form.
The differentiated series is also absolutely convergent at each
fixed order by rapid block decay and the smooth frame products.
For order one this follows directly from (G15) since
$\sup_J B<\infty$ and $\sum_j\mu_j\sup_J\beta_j<\infty$ on the
fixed smooth graph. Higher norms enter this convergence step
only. No estimate propagating the separate block suprema from
one trace follows here.

## References and scope of the check

The derivation uses Lemma 1 and its displayed identities.
Comparison with L0 and L13 followed the calculation. The coarser
term $B^2$ in (G14) suffices because the other input in (G10) has
scaled supremum $O(\Lambda_j)$, even under time differentiation.
The failed strengthening is (G8). No further implication of
(L14.1) or (L14.2) remains conditional in this derivation.
Independent review of the manuscript is separate.

| Local source | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L14.md) | (L14.1), (L14.2) | B1DC47916EF9 |
| [Notation](../notes/notation.md) | Physical and normalized slopes, Frames and signs | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | eq:frame-chart through eq:frame-solved, lem:frame, eq:frame-recurrence, eq:frame-before, eq:frame-normalization, sec:frame-series, sec:frame-high | B24472725A08 |
| [L13 verdict](L13-04-result.md) | (1), projection check | AB4A1953D3EB |
| [L0 geometry](L0-01-geometry.md) | (G14)–(G17) | C4F7A45D3F07 |
| [L0 energy](L0-02-energy.md) | (E5)–(E11), (E15)–(E17) | 69B891CCC577 |
| [L0 verdict](L0-04-result.md) | (1)–(5) | D3AA92EC7352 |
