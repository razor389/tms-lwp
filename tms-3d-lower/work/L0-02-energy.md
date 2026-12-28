# L0.02 · Differentiating the Codazzi source

24 December 2026 · [Card L0](L0.md) · [Graph conventions](../notes/notation.md)

## Claim and setting

On the smooth exact graph in L0, the original approximants satisfy
$$
 \begin{aligned}
 [\Delta_l F]_{l,2}&\lesssim B(t)^2\beta_l(t),&
 [\Delta_l w^{[\cdot]}]_{l,2}&\lesssim \beta_l(t),\\
 [V]_{l,r}&=\|V(t)\|_{L^r_x}
       +\mu_l^{-1}\sum_{\alpha=0}^3\|\partial_\alpha V(t)\|_{L^r_x},&
 \beta_l(t)&=\mu_l[q_l]_{l,2}\le b_l .
 \end{aligned} \tag{E1}
$$
Here $\Delta_l V=V_l-V_{l-1}$ and
$b_l=\mu_l\sup_J\|q_l\|_2+\sum_\alpha\sup_J\|\partial_\alpha q_l\|_2$.
This proves (L0.2) including a time derivative at the same cost.
It gives (L0.3) for either density. The second time derivative of a
cutoff slope has a high frequency contribution, estimated in (E6).

Use the slice-preserving plane chart of the conventions with
$|p|\le A_1$, $Q_p\ge q_1>0$. The physical equation is
$\partial_\alpha(Q(d\phi)^{-1/2}m^{\alpha\beta}\partial_\beta\phi)=0$.
Write $q=dF\in C(J,H^\infty)$ for the perturbation slope,
$0<|J|\le1$, $E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$.
The proof works for $1/2<\gamma<1$, uniformly for
$2/3\le\gamma\le3/4$. Take $\varepsilon$ small in terms of the
plane bounds, cutoffs and $\gamma$. All norms use positive component
sums, $dx$ and $dt$. Both time faces use inward limits of coordinate
derivatives. There is no smallness requirement on
$\mathcal I(J)=\int_J B(t)^2\,dt$.
No foliation change, modification of the exact equation or
paradifferential quantization enters the argument.

## First derivatives and the spatial commutator

Use the real even multipliers $\mathsf S_k=\chi(D_x/\mu_k)$,
$D_x=-i\partial_x$, $\mu_k=2^k$, $P_k=\mathsf S_k-\mathsf S_{k-1}$,
$\mathsf S_{-1}=0$. Here $\chi$ is smooth, equal to one for
$|\xi|\le1$ and zero for $|\xi|\ge2$. Let $s_k=\mathsf S_kq$, $q_k=P_kq$,
including the ball $k=0$. On one slice put
$$
 d_r=\|q_r\|_\infty,\quad c_r=\mu_r^{1/2}d_r,\quad
 f_r=\mu_r^{1+\gamma}\|q_r\|_2,\quad
 \Lambda_k=\sum_{r\ge0}\min(\mu_r,\mu_k)d_r .
$$
Thus $\|c\|_{\ell^2}=B(t)$, $\|f\|_{\ell^2}\lesssim E$ by finite
overlap, and $d_r\lesssim\mu_r^{1/2-\gamma}f_r$ by three-dimensional
Bernstein. In particular $\sum d_r\lesssim E$, keeping $q,s_k$
in a common small ball with $Q(p+C_p^T v)\ge q_1/2$,
$-H_v^{00}\simeq1$, $\mathbf g_v=m+O(E)$ and all coefficients smooth.
The convolution identity
$$
 \mu_k^{-1/2}\Lambda_k=\sum_{r\ge0}2^{-|r-k|/2}c_r
$$
gives
$$
 \Lambda_k\lesssim\min(\mu_k^{1/2}B,E\mu_k),\qquad
 \sum_{i\le k}d_i\Lambda_i\lesssim\min(B^2,E\Lambda_k).
 \tag{E2}
$$
For the second bound pair $c_i$ in $\ell^2$ with the convolution,
or use monotonicity of $\Lambda_i$. Set $\Lambda_{-1}=0$.

Use $q_{\mathrm t},q_{\mathrm{sp},i}$ for components where a subscript
could be confused with a block. In components,
$H_q^{\alpha\beta}\partial_\alpha q_\beta=0$
and compatibility give $\partial_t q=\mathsf A^i(q)\partial_i q$, where
$$
 \mathsf A^i_{00}=-2H^{0i}/H^{00},\qquad
 \mathsf A^i_{0j}=-H^{ij}/H^{00},\qquad
 \mathsf A^i_{j0}=\delta_{ij},\qquad \mathsf A^i_{jh}=0 .
 \tag{E3}
$$
All spatial indices run from 1 to 3. This retains the mixed time
terms, including any shift.

For any fixed smooth matrix $C(q)$ with bounded first derivatives
on this ball,
$\|\partial_i C(q)\|_3\lesssim\sum_r\mu_r^{1/2-\gamma}f_r\lesssim E$
by the same Bernstein estimate on $\partial_i q_r$. For $r>k$ expand
$$
 [\mathsf S_k,C]\partial_i q_r
 =\partial_i\mathsf S_k(Cq_r)-\mathsf S_k((\partial_i C)q_r)
      -C\partial_i\mathsf S_k q_r .
$$
The end terms cost $O(\mu_k d_r)$ in $L^\infty$. The middle term
costs $O(\mu_k E d_r)$ by the $L^{3/2}$ norm of the output kernel.
This includes every input to $\partial_i C$ above $k$. For $r\le k$
use $\|\partial_i q_r\|_\infty\lesssim\mu_r d_r$ and the $L^1$
kernel bound. Summation and the identical bounds on
$C\partial_i\mathsf S_k q_r$ give
$$
 \|\mathsf S_k(C(q)\partial_i q)\|_\infty\lesssim\Lambda_k,\qquad
 \|\partial s_k\|_\infty+\|\partial q_k\|_\infty\lesssim\Lambda_k .
 \tag{E4}
$$
Here and below $\partial$ includes time. In particular
$\partial_t s_k=\mathsf S_k\partial_t q$.

## Two time differentiations and low output

Differentiating (E3) on the exact graph gives the commutator
$$
 \begin{aligned}
 \partial_t^2 q
 &=\partial_i\big(\mathsf A^i(q)\mathsf A^j(q)\partial_j q\big)+R,\\
 R&=d\mathsf A^i(q)[\partial_t q]\partial_i q
       -d\mathsf A^i(q)[\partial_i q]\partial_t q .
 \end{aligned} \tag{E5}
$$
All spatial components of $R$ vanish. To check the time tilt, write
$U=m^{-1}\ell$, $\kappa=\ell_0=-U^0$, $z_i=\partial_i q_{\mathrm t}$,
$W_{ij}=\partial_i q_{\mathrm{sp},j}$ and
$d=\partial_t q_{\mathrm t}$. Since
$dH_0[h]=-(m^{-1}h)\otimes U-U\otimes(m^{-1}h)$, the variable row
at zero has derivatives
$$
 d\mathsf A^i_{00}(0)[h]=2U^i h_0-2U^0 h_i,\qquad
 d\mathsf A^i_{0j}(0)[h]=2U^0h_0\delta_{ij}-U^i h_j-U^j h_i .
$$
Using $\partial_t q_{\mathrm{sp},i}=z_i$ and symmetry of $W$, the time component is
$$
 R_0=4\kappa(|z|^2-d\,\operatorname{tr}W)
       +U^j(z_j\operatorname{tr}W-z_iW_{ij})
       +O(|q|\,|\partial_x q|^2).
$$
The second term equals
$U^j\partial_i(q_{\mathrm t}(\delta_{ij}\operatorname{tr}W-W_{ij}))$.
The first term can survive projection to the ball. We estimate the
entire $R$ directly using $|R|\lesssim|\partial_x q|^2$.

Write $\lambda=\mu_k$. Applying $\mathsf S_k$ to the divergence
in (E5) costs $O(\lambda\Lambda_k)$ by (E4) and output Bernstein.
For $R$ take absolute values with all smooth coefficients bounded.
Two derivatives on inputs $\le k$ together cost $O(\Lambda_k^2)$.
With one input $\le k$ and one $>k$ the $L^2$ output kernel bound
gives $O(\lambda^{3/2}\Lambda_k\sum_{m>k}\mu_m^{-\gamma}f_m)$.
Both costs are $O(E\lambda\Lambda_k)$ since $\gamma\ge1/2$.
For two inputs $k<r\le m$, and also in reverse order, put the
lower differentiated factor in $L^\infty$ and the upper in $L^2$.
The cost is at most
$$
 \begin{aligned}
 C\lambda^{3/2}\sum_{m>k}\sum_{k<r\le m}
             \mu_r^{1/2}c_r\,\mu_m^{-\gamma}f_m
 &=C\lambda^{3/2}\sum_{m>k}\mu_m^{1/2-\gamma} f_m
                \sum_{k<r\le m}2^{-(m-r)/2}c_r\\
 &\lesssim \lambda^{2-\gamma}
            \|f_{>k}\|_{\ell^2}\|c_{>k}\|_{\ell^2}.
 \end{aligned}
$$
This uses Cauchy–Schwarz and the summable one-sided kernel.
It covers comparable inputs and separated inputs, without any
support assertion for the coefficient multiplying their product.
Every other second derivative has a spatial index. Thus
$$
 \|\partial_{\alpha\beta}s_k\|_\infty
 \lesssim\lambda\Lambda_k+
  \mathbf 1_{\alpha=\beta=0}\lambda^{2-\gamma}
       \|f_{>k}\|_{\ell^2}\|c_{>k}\|_{\ell^2}
 \lesssim\lambda^{3/2}B .
 \tag{E6}
$$
All kernel bounds include $k=0$. An $L^\infty$ estimate using only
two $H^\gamma$ bounds on $\partial_x q$ would give
$\lambda^{3-2\gamma}E^2$ by Sobolev and convolution. Its power
exceeds $3/2$ below $\gamma=3/4$. The mixed estimate above avoids
that loss.

## The full connection and its increments

Use the frame in L0.A. We record the needed identities and estimates.
For $v=s_k$, $v_-=s_{k-1}$, let
$$
 \mathsf R_k=I_4-U_v\otimes q_k,\quad Y_k=\mathsf R_kY_{k-1},
 \quad D_{\alpha,k}=\partial_\alpha Y_k+(U_v\otimes\partial_\alpha v)Y_k,
 \quad Y_{-1}=I_4,\quad D_{\alpha,-1}=0 .
$$
Each $s_k$ is closed since the cutoff commutes with derivatives,
so this is the connection of $\mathbf g_v$. Products of consecutive
transitions are bounded by $\exp(C\sum d_k)$, hence $Y_k=I_4+O(E)$.
From $\mathbf g_v\mathsf R_k=\mathbf g_{v_-}+q_k\otimes(\ell+v_-)$
and $1-(\ell+v)(U_v)=a_v^2$ one gets
$U_v-\mathsf R_k U_{v_-}=a_{v_-}^2 H_vq_k$.
Indeed, for $P=p+C_p^Tv$ one has
$(\ell+v)(U_v)=P^T(m+P\otimes P)^{-1}P=1-Q(P)^{-1}$.
Differentiating $\mathbf g_v U_v=\ell+v$ gives
$\partial_\alpha U_v+(\partial_\alpha v)(U_v)U_v=a_v^2 H_v\partial_\alpha v$.
Insertion in $\partial_\alpha(\mathsf R_kY_{k-1})$ gives
$$
 \begin{aligned}
 D_{\alpha,k}={}&\mathsf R_kD_{\alpha,k-1}\\
 &+\left(a_{v_-}^2(H_vq_k)\otimes\partial_\alpha v_-
      -a_v^2(H_v\partial_\alpha v)\otimes q_k\right)Y_{k-1}.
 \end{aligned} \tag{E7}
$$
This cancellation leaves $q_k$ in both terms of every row.

Write $D_k=(D_{\alpha,k})_\alpha$.
By (E2), (E4) and (E7),
$$
 \|D_k\|_\infty\lesssim\min(B^2,E\Lambda_k),\qquad
 \|\partial Y_k\|_\infty\lesssim\Lambda_k .
$$
Set $G_k=Y_k^T\mathbf g_vY_k$, $C(G)=(m^{-1}G)^{-1/2}$,
$e^{(k)}=Y_k C(G_k)$. The series at the identity defines a smooth
matrix function. Self-adjointness of $m^{-1}G_k$ for $m$ gives
$C^T G_k C=m$. Thus the columns are orthonormal, and $dt(e_0^{(k)})>0$
by closeness to $I_4$. Metric compatibility gives the full matrix
$$
 K_{\alpha,k}=\mathbf D_\alpha^{s_k} e^{(k)}
 =D_{\alpha,k}C(G_k)+Y_k\,dC(G_k)
     [D_{\alpha,k}^T\mathbf g_v Y_k+Y_k^T\mathbf g_v D_{\alpha,k}].
 \tag{E8}
$$
This is linear in $D_{\alpha,k}$ with smooth coefficients depending
on $s_k,Y_k$. It controls every constant starting vector with its
Euclidean length as a factor. For a fixed smooth graph (E3)
gives all time derivatives in every spatial Sobolev norm including
the faces. Consequently $\mathsf R_k-I_4$ is summable with each
fixed derivative, yielding smooth convergence of $Y_k,e^{(k)}$.
Only convergence uses the higher norms. In particular
$$
 \|\mathbf D e\|_\infty+\sup_k\|\mathbf D^{s_k} e^{(k)}\|_\infty
 \lesssim B(t)^2,\qquad \|e-I_4\|_\infty\lesssim E .
$$

For comparison, if $Y=\varrho_q Z$ then
$$
 \varrho_q^{-1}\mathbf D_\alpha Y
 =\partial_\alpha Z+U_q\,[(\partial_\alpha q)(Z)]
       +(\partial_\alpha q)(U_q)Z
$$
by $\partial_\alpha\log\varrho_q=(\partial_\alpha q)(U_q)$.
A multiplier bound on
$\,{}^{(Y)}\pi_{\alpha\beta}=\mathbf D_\alpha Y_\beta+\mathbf D_\beta Y_\alpha$
controls only the symmetric part of this weighted derivative after
lowering the vector index. A skew matrix is invisible in the
quadratic contraction. Equations (E7)–(E8) give all entries of the
connection needed in the curl below.

Differentiate (E7) in any coordinate. Beyond
$\mathsf R_k\partial D_{k-1}$, the term with
$\partial\mathsf R_k$ costs $O(\Lambda_k\|D_{k-1}\|_\infty)$.
Differentiating coefficients, $Y_{k-1}$ or $q_k$ in the other terms
costs $O((1+d_k)\Lambda_k^2)$. Differentiating $\partial_\alpha v$
or $\partial_\alpha v_-$ costs $O(d_k\mu_k^{3/2}B)$ by (E6).
Summing with bounded transition products gives
$$
 \|\partial D_k\|_\infty\lesssim
   \sum_{i\le k}(\Lambda_i^2+d_i\mu_i^{3/2} B)
   \lesssim \mu_k^{1/2}B\Lambda_k .
$$
For the first sum bound one $\Lambda_i$ by $\Lambda_k$ and the
other by $C\mu_i^{1/2}B$. For the second use
$\sum_{i\le k}\mu_i d_i\le\Lambda_k$.

Fix $l$, put $\mu=\mu_l$ and take $k=l,l-1$.
The scaled norms in (E1) obey the product rule with one factor
in scaled $L^2$ and the others in scaled $L^\infty$.
The bounds above give
$$
 [D_k]_{l,\infty}\lesssim\min(B^2,E\mu^{1/2}B),\qquad
 [\partial s_k]_{l,\infty}\lesssim\mu^{1/2}B,\qquad
 [\partial_x s_k]_{l,\infty}\lesssim\Lambda_l .
$$
The last bound uses spatial Bernstein on $\partial_t s_k$.
Every smooth coefficient $\Psi_k=\Psi(s_k,Y_k)$ used here satisfies
$[\Psi_k]_{l,\infty}\lesssim1$ and
$[\Delta_l\Psi]_{l,2}\lesssim\beta_l(t)/\mu$.
Indeed the arguments have bounded scaled norms and their
increments are $q_l$ and $-(U_{s_l}\otimes q_l)Y_{l-1}$.
Apply the integral mean value formula in a common smoothness ball.
Finally subtract $D_{\alpha,l-1}$ from (E7). Each term retains
$q_l$ and a factor $D_{\alpha,l-1},\partial_\alpha s_{l-1}$
or $\partial_\alpha s_l$. Place $q_l$ in scaled $L^2$ to get
$$
 [\Delta_l D]_{l,2}\lesssim(\beta_l(t)/\mu)\mu^{1/2}B .
 \tag{E9}
$$

## Codazzi, the density and both slots

For fixed frame column $b$, let $w_a=\Theta(e_a,e_b)$ and define
$$
 M_{ca}=\Theta(\mathbf D_{e_c} e_a,e_b)
                   +\Theta(e_a,\mathbf D_{e_c}e_b).
$$
The exact identity $e_c w_a=(\mathbf D_{e_c}\Theta)(e_a,e_b)+M_{ca}$
has a fully symmetric derivative term. Indeed for
$R_{\alpha\beta}=\partial_\alpha q_\beta$ in this paragraph,
$\mathbf D_\lambda\Theta_{\alpha\beta}$ is $a_q$ times
$$
 \partial_\lambda R_{\alpha\beta}
 -U_q^\nu\big(R_{\lambda\nu}R_{\alpha\beta}
            +R_{\lambda\alpha}R_{\nu\beta}
            +R_{\lambda\beta}R_{\alpha\nu}\big),
$$
using $\partial_\lambda\log a_q=-(\partial_\lambda q)(U_q)$.
Its trace in the first two slots vanishes by metric compatibility
and $\operatorname{tr}_{\mathbf g}\Theta=0$. Consequently
$$
 \mathcal S=(m^{ca} e_c w_a,\ e_c w_a-e_a w_c)
    =\left(-M_{00}+\sum_{i=1}^3 M_{ii},\ M_{ca}-M_{ac}\right).
 \tag{E10}
$$
In the curl the first slots give $\Theta([e_c,e_a],e_b)$, and the
other two terms have signs $+\Theta(e_a,\mathbf D_{e_c}e_b)$ and
$-\Theta(e_c,\mathbf D_{e_a}e_b)$.

Use $dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$,
$\varrho_v=Q_p^{-1/2}/a_v$, $n=(-H_q^{00})^{-1/2}$.
Define $\Theta^{[k]}$ by the spatial rows $a_v\partial_i v$ and
the time row $a_v\mathsf A^i(v)\partial_i v$ with $v=s_k$.
Set $w^{[k]}_a=\Theta^{[k]}(e_a^{(k)},e_b^{(k)})$.
For $F_k$ use (E10) with $e^{(k)},\Theta^{[k]}$ and the
columns of $(e_c^{(k)})^\alpha K_{\alpha,k}$ in the differentiated
slots, and multiply by $1$ or $\varrho_v$ at this level. Thus
$$
 \Theta^{[k]}=\mathsf J^i(s_k)\partial_i s_k,\qquad
 F_k=\mathfrak A(s_k,Y_k)[D_k,\Theta^{[k]}],
 \tag{E11}
$$
with smooth coefficients and a bilinear map in the brackets.
Only the form uses the solved row at the cutoff. The connection
uses $\mathsf S_k\partial_t q$ and its actual derivatives.
Minimality of the truncated graph is unnecessary.
Take $F_{-1}=w^{[-1]}=\Theta^{[-1]}=0$.
By the convergence following (E8) and the exact solved equation,
$F_k\to F_{\rm src}$ and $w^{[k]}\to w$ in $C(J,L^2)$.

In scaled $L^\infty$ the form costs $O(\Lambda_l)$ for $k=l,l-1$.
For its increment use $[\partial_i q_l]_{l,2}\lesssim\beta_l(t)$
by spatial Bernstein, also on $\partial_t q_l$. The coefficient
difference costs $O(\beta_l(t)/\mu)$ and $\Lambda_l\lesssim E\mu$.
This proves the field bound in (E1) and
$[\Delta_l\Theta^{[\cdot]}]_{l,2}\lesssim\beta_l(t)$.
Telescope successively the coefficient (including the density),
connection and form in (E11). Their three respective costs give
$$
 [\Delta_l F]_{l,2}\lesssim
 \beta_l(t)\big(\mu^{-1}B^2\Lambda_l+
                \mu^{-1}\mu^{1/2}B\Lambda_l+B^2\big)
 \lesssim B^2\beta_l(t).
$$
This proves (E1) even for $l=0$. A source increment has no annular
support requirement. For a separate spatial output $j$ one obtains
$\|P_j\Delta_lF\|_2\lesssim \min(1,\mu_l/\mu_j) B^2\beta_l(t)$
using the spatial derivative for $j>l$ and $L^2$ boundedness for
$j\le l$, including $j=0$.

## Translations and the order of summation

Let $0<a\le1$, $h=(\tau,z)$ be fixed with $|h|\le C_0a$ and
$I_\tau=I\cap(I-\tau)$ for any closed interval $I\subset J$.
For $a\mu_l\le1$ write
$$
 \delta_h\Delta_l F(t,x)
   =\int_0^1(\tau\partial_t+z\cdot\partial_x)\Delta_l F(t+s\tau,x+sz)\,ds .
$$
For either sign $I_\tau+s\tau\subset I$ with Jacobian one.
For $a\mu_l>1$ use the two values and invariance of spatial $L^2$.
An empty intersection contributes zero. Set $\omega_l(a)=\min(1,a\mu_l)$.
Summing (E1) gives
$$
 \begin{aligned}
 \int_{I_\tau}\|\delta_hF_{\rm src}(t)\|_2\,dt
 &\le C(C_0)\sum_{l\ge0}\omega_l(a)\int_I B(t)^2\beta_l(t)\,dt\\
 &\le C(C_0)\mathcal I(I)\sum_{l\ge0}\omega_l(a)b_l .
 \end{aligned} \tag{E12}
$$
This is (L0.3). The argument applies first to finite telescoping
sums and passes by convergence. The same proof gives
$\sup_{I_\tau}\|\delta_h w\|_2\lesssim_{C_0}\sum_l\omega_l(a)b_l$
and for $\tau=0$ a slice bound on the translated source by
$C_{C_0}B(t)^2\sum_l\omega_l(a)\beta_l(t)$.

For $0<\theta\le1$ and $a=\theta/\mu_j$, the weight of
$\mu_l^\gamma b_l$ in $\mu_j^\gamma\sum_l\omega_l(a)b_l$
is $K(l-j)$ with
$$
 K(v)=\min(\theta 2^{(1-\gamma)v},2^{-\gamma v}),\qquad
 \sum_{v\in\mathbb Z}K(v)\lesssim_\gamma\theta^\gamma .
$$
Split at $v=\log_2(1/\theta)$, using $0<\gamma<1$.
Zero extension to negative indices and discrete Young give
$$
 \left\|\left(\mu_j^\gamma
    \sum_l\omega_l(\theta/\mu_j)b_l\right)_{j\ge0}\right\|_{\ell^2}
 \lesssim_\gamma\theta^\gamma\|(\mu_l^\gamma b_l)\|_{\ell^2}.
 \tag{E13}
$$
The right side is finite on the given smooth graph. There is no
exchange of time suprema and summation. All constants in (E1)–(E13)
are independent of higher graph norms, cutoff levels, truncations,
time faces and subintervals. This applies to smooth exact approximants
satisfying the stated bounds. It gives no propagation estimate for
$\|(\mu_l^\gamma b_l)\|_{\ell^2}$ from a single face.

## A stronger cutoff estimate and its failure under temporal tilt

This section tests a possible improvement of (E6). It is independent
of the proof of (E1)–(E13). Write $\lambda=\mu_k$. For
$2/3\le\gamma<1$ one can retain the explicit time tilt,
$$
 \|\partial_t^2 s_k\|_\infty\lesssim
 \lambda\Lambda_k+
 |\kappa|\lambda^{2-\gamma}\|f_{>k}\|_{\ell^2}\|c_{>k}\|_{\ell^2}.
 \tag{E14}
$$
In (E5) the spatial tilt is a divergence as computed above,
so (E4) applies. The term with $\kappa$ uses the same splitting
as (E6). For the cubic error, majorize the absolute kernel of
$\mathsf S_k$ by $W_\lambda(x)=C\lambda^3(1+\lambda|x|)^{-6}$.
In the norm $L^2(W_\lambda(y-\cdot)\,dx)$ uniformly in $y$, the
sum of the differentiated inputs at $m\le k$ costs $O(\Lambda_k)$.
The other inputs cost at most
$$
 \begin{aligned}
 C\sum_{m>k}\min(\mu_m d_m,\lambda^{3/2}\mu_m^{-\gamma} f_m)
 &\le C\sum_{m>k}\min(\mu_m\Lambda_k/\lambda,
                             \lambda^{3/2} E\mu_m^{-\gamma})\\
 &\lesssim (\Lambda_k/\lambda)^{\gamma/(1+\gamma)}
                  (\lambda^{3/2} E)^{1/(1+\gamma)} .
 \end{aligned}
$$
The first line uses the integral and supremum of $W_\lambda$.
For the second split the two geometric series at
$\mu_m^{1+\gamma}=\lambda^{5/2}E/\Lambda_k$, with the zero case
immediate. Multiply the square of the weighted bound by
$\|q\|_\infty\lesssim\min(E,\Lambda_k)$. The low part costs
$O(E\Lambda_k^2)$. For the high part use
$\min(E,\Lambda_k)\le E^{2\gamma/(1+\gamma)}\Lambda_k^{(1-\gamma)/(1+\gamma)}$ to obtain
$$
 C E^2\Lambda_k\lambda^{(3-2\gamma)/(1+\gamma)}
 \le C E^2\lambda\Lambda_k .
$$
The last power is exactly one at $\gamma=2/3$. This proves (E14).

### Smooth exact realization of the test data

Here is a short construction to avoid an existence assumption in
the tests. Let $r=1+\gamma>3/2$ and take compatible data supported
in $|\xi|\le 2M$, $M\ge1$, of $H^r$ size at most $\delta\ll1$.
In (E3) the constant system has symmetric matrices
$\mathsf A^i(0)$, hence unitary Fourier evolution. The higher
products of degree $m\ge2$ have one spatial derivative with total
coefficient bound $C^m$ by expansion of the rational matrices near
zero. The constants are uniform over the plane family. The space
$H^r$ is an algebra by putting the Fourier weight on either factor
in convolution and using $\|\widehat v\|_1\lesssim_r\|v\|_{H^r}$.

Write the solution as a sum of degrees $v_j$, $j\ge1$. Start with
the linear solution, then integrate the degree $j$ products of the
earlier terms from time zero using the linear evolution. Inductively
$$
 \operatorname{supp}\widehat v_j(t)\subset\{|\xi|\le 2Mj\},\qquad
 \|v_j(t)\|_{H^r}\le\delta\,2^{1-j}j^{-2}\exp(2Mj|t|).
 \tag{E15}
$$
In a term with $j_1+\cdots+j_m=j$ the derivative costs $2Mj$,
canceled by the integral of the exponential in either time direction.
The sum of $\prod_i j_i^{-2}$ over these positive indices is at most
$C_1^{m-1}j^{-2}$ by splitting the two-factor sum at $j/2$ and
iterating. After division by the right side of (E15), the nonlinear
bound is $\sum_{m\ge2}C^m(2C_1\delta)^{m-1}\le1$ for small $\delta$.
The series converges at every spatial order on $|t|\le c_*/M$
for $0<c_*<(\log 2)/2$, by the support bound. The integral equation
gives smoothness in time. The spatial rows of (E3) recover
$q=dF$ by integrating $q_{\mathrm t}$ from the initial height.
Thus these are exact graphs with $E\lesssim\delta$ and the same
timelike margin. Either half interval has zero as a time face.
For $1/2<\gamma<1$, (E15) and the support bound also give
$B(t)\lesssim\|q(t)\|_{H^2}\lesssim M^{1-\gamma}\delta$
by Bernstein. Hence $\mathcal I(J)\lesssim\delta^2 M^{1-2\gamma}$
on these intervals.

### A face identity for mixed tilt

Put $r_{\rm sp}=\ell_{\rm sp}$,
$c=1-|r_{\rm sp}|^2=(1+|p_{\rm sp}|^2)^{-1}>0$ and
$\kappa=p_0/(\sqrt{Q_p}\sqrt{1+|p_{\rm sp}|^2})$.
On the face $t=0$ prescribe $F=0$, $q_{\mathrm t}=V$. Let
$D=1-2\kappa V-cV^2$. Inverting the matrix with spatial block
$I_3$ and mixed row $V r_{\rm sp}^T$ gives
$$
 \mathsf A_{00}^i=2V r_{{\rm sp},i},\qquad
 \mathsf A_{0j}^i=D\delta_{ij}-V^2 r_{{\rm sp},i}r_{{\rm sp},j}.
$$
For the time derivative one needs the variation transverse to
this family. The identity
$\mathsf A_{00}=2(\mathbf g_{ij})^{-1}(\mathbf g_{0j})_j$
gives
$$
 d\mathsf A_{00}[h]=2\left(r_{\rm sp}h_0+(\kappa+cV)h_{\rm sp}
                  -V r_{\rm sp}(r_{\rm sp}\cdot h_{\rm sp})\right).
$$
In (E5) use $\partial_t q=(2V r_{\rm sp}\cdot z,z)$,
$z=\partial_x V$. The first term of $R_0$ is
$2V(r_{\rm sp}\cdot z)^2+2(\kappa+cV)|z|^2$.
The subtracted term is
$2V(r_{\rm sp}\cdot z)^2-2(\kappa+cV)|z|^2$.
The divergence has coefficient
$D I_3+3V^2 r_{\rm sp}\otimes r_{\rm sp}$ on $z$. Hence, with
$\Delta_x$ the Euclidean spatial Laplacian,
$$
 \partial_t^2 q_{\mathrm t}
 =\Delta_x(V-\kappa V^2-cV^3/3)
    +(r_{\rm sp}\cdot\partial_x)^2 V^3
    +4(\kappa+cV)|\partial_x V|^2 .
 \tag{E16}
$$
As a sign check, differentiate the time row in (E3) directly before
specializing to this face. The three surviving terms are
$d\mathsf A_{00}[\partial_t q]\cdot z$,
$2V r_{\rm sp}\cdot\partial_x(2V r_{\rm sp}\cdot z)$ and
$\mathsf A_{0j}^i\partial_{ij}V$. Their sum is
$$
 D\Delta_x V+3V^2(r_{\rm sp}\cdot\partial_x)^2 V
  +2(\kappa+cV)|z|^2+6V(r_{\rm sp}\cdot z)^2 ,
$$
the expansion of (E16).

### Two high inputs at any fixed nonzero time tilt

Take a real Schwartz function $\psi$ with $\psi(0)=1$ and smooth
nonnegative even Fourier transform supported in $|\xi|<1/8$. For $\lambda=2^k$
including one, $M\ge 8\lambda$ and fixed sufficiently small
$\eta>0$, put
$$
 V=d\,\psi(\lambda x)\cos(Mx^1),\qquad
 d=\eta\lambda^{3/2}M^{-1-\gamma}.
$$
The two bumps give $\|q(0)\|_{H^{1+\gamma}}\simeq\eta$,
$B(0)\simeq M^{1/2}d$ and $\Lambda_k(0)\simeq\lambda d$.
Indeed only boundedly many blocks meet the support, with
$\mu_m\simeq M$ and $\sum_m d_m\simeq d$ by reconstruction and
the uniform kernel bound. By (E15), $E\simeq\eta$ on either half
interval, with constants independent of both frequencies.

The linear and cubic terms in (E16) miss the cutoff. The doubled
harmonics also miss it, while every mean term passes unchanged.
Using $\mathsf S_k V^2=d^2\psi(\lambda x)^2/2$ gives exactly
$$
 \partial_t^2(s_k)_{\mathrm t}(0,x)
  =\kappa d^2
    \left[2M^2\psi^2+\lambda^2
       (|\partial_x\psi|^2-\psi\Delta_x\psi)\right](\lambda x).
 \tag{E17}
$$
For every fixed admissible plane with $p_0\ne0$,
$$
 \frac{\|\partial_t^2 s_k(0)\|_\infty}{\lambda\Lambda_k(0)}
 \gtrsim |\kappa|\eta\lambda^{-1/2}M^{1-\gamma}
 \longrightarrow\infty
 \qquad (M\to\infty,\ \lambda\text{ fixed}).
$$
Such planes occur exactly when $A_1>0$ and $q_1<1+A_1^2$,
since $Q_p\le1+A_1^2-2p_0^2$. Pure temporal examples are available
when also $q_1<1$. The ratio of the time component in (E17) to
$\lambda^{3/2}E B(0)$ has size $|\kappa| M^{1/2-\gamma}$, matching
the ordered input power in (E6) for this band. The failed line
$\|\partial_t^2s_k\|_\infty\lesssim\lambda\Lambda_k$ concerns the
cutoff slope. The source bound (E1) uses only (E6).

### Supplementary threshold test for zero time tilt

For $\kappa=0$, (E14) proves that same stronger bound throughout
the card range and at $2/3$. To test the exponent in (E14) alone,
consider separately $1/2<\gamma<2/3$ with the corresponding slope
norm. Take
$$
 V=\eta\psi(x)+d\,\psi(\lambda x)\cos(Mx^1),\qquad
 d=\eta/\lambda,\quad M=\lambda^{5/(2(1+\gamma))},
 \qquad\lambda\longrightarrow\infty .
$$
Now $E\simeq\eta$ by (E15) and
$\Lambda_k(0)\simeq\eta+\lambda d\simeq\eta$. In (E16) at the
origin the mean of $4c\eta\psi(x)|\partial_x(d\,\psi(\lambda x)\cos(Mx^1))|^2$
contributes $2c\eta d^2 M^2+O(\eta d^2\lambda^2)$.
Terms with an odd number of high factors miss the cutoff, and the
mean terms with two high factors are supported below $\lambda$.
The two divergences acting on the cubic with two high factors cost
$O(\eta d^2\lambda^2)$ because the derivatives hit the mean.
The mixed gradient term has mean of size $O(\eta d^2\lambda)$ by
writing the high factor times its derivative as half the derivative
of its square. The low terms cost $O(\eta+\eta^3)$. It follows that
$$
 \frac{\|\partial_t^2s_k(0)\|_\infty}{\lambda\Lambda_k(0)}
 \gtrsim c\eta^2\lambda^{(2-3\gamma)/(1+\gamma)}\to\infty .
$$
This threshold belongs only to the improved cutoff estimate.
The ordered input sum in (E6) and the source increment still work
for $1/2<\gamma<2/3$. At $\gamma=1/2$ the initial absolute estimate
$\sum_r d_r\lesssim E$ loses summability. The argument makes no
well-posedness assertion at any regularity.

## Read-only comparisons

These local SHA256 prefixes locate the drafts used for comparison.
All dimension-dependent estimates above were derived in three
spatial dimensions.

| File | Locator | SHA256 prefix |
|---|---|---|
| [Parent energy note](../../notes/energy.md) | F0, weighted derivative | A666B27E3CDD |
| [Frame](../../tms-2d/tex/frame.tex) | eq:projectstep, eq:framerecurrence, eq:gramframe, eq:tiltterm | A6BE4BEB595F |
| [Reconstruction](../../tms-2d/tex/reconstruction.tex) | eq:reconnorm, eq:reconseries | B12A67F8A48D |
| [Source](../../tms-2d/tex/source.tex) | eq:srcslots, eq:srck, eq:srcapprox, eq:srctail, eq:srcdata | EA594A34FD24 |
| [Translations](../../tms-2d/tex/translations.tex) | eq:trbounds, sec:trsum | 0423841D8334 |

