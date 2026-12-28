# L13-02 · The cutoff time row and the connection tail

24 December 2026 · [Question](L13.md) · [Conventions](../notes/notation.md)
· Independent calculation for review

**Conclusion.** (L13.1)–(L13.4) hold on the stated smooth exact
graphs. The time residual satisfies a stronger estimate in (T5).
The mixed term in the connection tail (T11) survives normalization
even in the time component on exact graphs, as shown in (T14).
The application is the first frame step of the [strict Cauchy
theorem](L12-05-result.md) for timelike data in $H^s\times H^{s-1}$
on $\mathbb R^3$, $s>8/3$. Only the examples use local existence.

## Graph coordinates and solved system

Let $m=\operatorname{diag}(-1,1,1,1)$, $X=(\tau,z)$,
$\phi=c_0+p\cdot X+f$, $P=d_X\phi$, $Q(P)=1+m^{-1}(P,P)$.
Assume $|p|\le A_1$, $Q_p=Q(p)\ge q_1>0$. Completing the square
in $m+p\otimes p$ gives
$$
 \begin{aligned}
 D_p^2&=I_3+p_{\rm sp}p_{\rm sp}^T,\qquad D_p>0,\qquad
 \beta_p=p_0D_p^{-2}p_{\rm sp},\\
 n_p^2&=1-p_0^2+|D_p\beta_p|^2=Q_p/(\det D_p)^2,\qquad n_p>0,\\
 y=C_pX&=(n_p\tau,D_p(z+\beta_p\tau))=(t,x),\qquad
 C_p^Tm C_p=m+p\otimes p,\quad \det C_p=\sqrt{Q_p}.
 \end{aligned}                                                     \tag{T1}
$$
The time slices and their orientation are unchanged. Both chart
matrices $C_p^{\pm1}$ are uniformly bounded. Set $F=f\circ C_p^{-1}$,
$q=dF$, $\ell=C_p^{-T}p$, $\mathfrak m=C_p^{-T}m C_p^{-1}=m-\ell\otimes\ell$.
For a covector $v$ let $r_v=\ell+v$, $P(v)=p+C_p^Tv$ so $P=P(q)$.
The tangent map and upward normal in the ambient metric
$\bar m=m+dz_4^2$ are
$$
 \mathcal E_v h=(C_p^{-1}h,r_v(h)),\qquad
 \nu_v=a_v(-m^{-1}P(v),1),\qquad a_v=Q(P(v))^{-1/2}.
$$
Indeed $\bar m(\nu_v,\nu_v)=1$, $\bar m(\mathcal E_v h,\nu_v)=0$.
Pairing tangent vectors, then applying the rank-one inverse and
determinant identities, gives
$$
 \begin{aligned}
 \mathbf g_v&=\mathfrak m+r_v\otimes r_v
  =m+\ell\otimes v+v\otimes\ell+v\otimes v,\qquad H_v=\mathbf g_v^{-1},\\
 U_v&=H_v r_v=a_v^2\mathfrak m^{-1}r_v,\qquad 1-r_v(U_v)=a_v^2,\\
 \varrho_v&=\sqrt{-\det\mathbf g_v}=Q_p^{-1/2}/a_v .
 \end{aligned}                                                     \tag{T2}
$$
On a fixed small ball in $v$, $Q(P(v))\ge Q_p/2$, $-H_v^{00}\simeq1$,
$\mathbf g_v=m+O(|v|)$, and coefficients and their needed derivatives
are uniformly bounded by compactness. For a closed slope field $v$
in this ball, split the vertical vector $(0,1)=\mathcal E_v U_v+a_v\nu_v$.
Differentiating $\mathcal E_v$ gives
$\mathbf\Gamma^v_\alpha=U_v\otimes\partial_\alpha v$ and
$\Theta^v_{\alpha\beta}=a_v\partial_\alpha v_\beta$. Closedness
gives symmetry in the lower coordinate slots. On the exact graph use
$\mathbf g=\mathbf g_q$, $g=(\mathbf g_{ij})$, $\Theta=\Theta^q$,
$n^{-2}=-H_q^{00}$, $T=-nH_q\,dt$, $\partial_t=nT+\beta_{\rm sh}$,
$\beta_{\rm sh}^i=n^2 H_q^{0i}=g^{ij}\mathbf g_{0j}$. Thus
$d\mu_g=\sqrt{\det g}\,dx$ and
$dV_{\mathbf g}=n\,dt\,d\mu_g=\varrho_q\,dt\,dx$. In particular
$n=1+O(|q|)$ and $\beta_{\rm sh}=O(|q|)$ in the chart.

Transforming the physical divergence by the constant $C_p$ gives
$$
 0=\partial_{X^\alpha}\big(Q(P)^{-1/2}m^{\alpha\beta}P_\beta\big)
  =\partial_\alpha(a_q\mathfrak m^{\alpha\beta}r_{q,\beta})
  =a_q H_q^{\alpha\beta}\partial_\alpha q_\beta ,
$$
where $\mathfrak m^{\alpha\beta}$ denotes the inverse.
The last equality follows by differentiating $a_v$ and using (T2).
Thus $H_q^{\alpha\beta}\mathbf\Gamma^\sigma_{\alpha\beta}=0$.
Writing $q_{\rm t}$ for the time component to distinguish it from
the ball $q_0$, the exact equation and $dq=0$ give
$$
 \partial_t q_{{\rm sp},i}=\partial_i q_{\rm t},\qquad
 \partial_t q_{\rm t}=
 -\frac{2H_q^{0i}\partial_i q_{\rm t}+H_q^{ij}\partial_i q_{{\rm sp},j}}
 {H_q^{00}},\qquad
 \partial_tq=\mathsf A^i(q)\partial_i q .                        \tag{T3}
$$
These formulas define the matrices $\mathsf A^i$. Time derivatives
at the two faces are one-sided in the increasing $t$ coordinate.

## A residual estimate with both input scales

Assume $q\in C(J,H^\infty)$ on the exact graph, $J$ closed,
$0<|J|\le1$, $\rho=\gamma-1/2$, $2/3\le\gamma\le3/4$,
$E_t=\|q(t)\|_{H^{1+\gamma}}$, $E=\sup_J E_t\le\varepsilon$.
Take $\varepsilon$ small depending on $A_1,q_1$ and the fixed
cutoff. Use positive component norms, $dx,dt$. The bounds hold
uniformly in the plane family, exponent, time, higher norms
and truncations. No integrated mass bound is assumed.

Use only spatial multipliers $D_x=-i\partial_x$,
$\mathsf S_l=\chi(D_x/\mu_l)$, $\mu_l=2^l$, $l\ge0$,
$\mathsf S_{-1}=0$, $P_l=\mathsf S_l-\mathsf S_{l-1}$ with
real even smooth $\chi$ equal to one on $|\xi|\le1$ and zero on
$|\xi|\ge2$. Products are ordinary pointwise products with the
indicated input or output projections. No paradifferential
quantization or modified evolution is used. Put $s_l=\mathsf S_lq$,
$q_j=P_jq$, $s_{-1}=0$, $d_j=\|q_j(t)\|_\infty$, $c_j=\mu_j^{1/2}d_j$,
$f_j=\mu_j^{1+\gamma}\|q_j(t)\|_2$, $B^2=\sum_j c_j^2$,
$\Lambda_l=\sum_j\min(\mu_l,\mu_j)d_j$, $\Lambda_{-1}=0$.
The frequency estimates through (T11) use a single slice.

By finite overlap, Plancherel and Bernstein,
$$
 \|f\|_{\ell^2}\lesssim E_t,\qquad
 d_j+\|\partial_xq_j\|_3\lesssim \mu_j^{-\rho}f_j,\qquad
 \sum_j d_j\lesssim E_t,\qquad
 \Lambda_l/\mu_l\lesssim\mu_l^{-\rho}E_t .                      \tag{T4}
$$
The last sum uses weights $(\mu_j/\mu_l)^{1-\rho}$ for $j\le l$
and $(\mu_l/\mu_j)^\rho$ for $j>l$ after extracting $\mu_l^{-\rho}$.
This puts $q$ and every $s_l$ in the coefficient ball. The
kernel $K_l(z)=\mu_l^3 K(\mu_l z)$ has
$\|\partial_x^a K_l\|_p\lesssim_a\mu_l^{a+3(1-1/p)}$,
with an extra $\mu_l^{-1}$ for the first absolute moment.
These powers also give the displayed Bernstein inequalities
using a reproducing cutoff on each input.

For the time row we get
$$
 \begin{aligned}
 \|\partial_t s_l-\mathsf A^i(s_l)\partial_i s_l\|_\infty
 &\lesssim \frac{\Lambda_l^2}{\mu_l}
   +\mu_l^{3/2}\left(\sum_{j>l}d_j\right)
                \left(\sum_{k>l}\mu_k^{-\gamma} f_k\right)\\
 &\lesssim E_t\mu_l^{-\rho}\Lambda_l .
 \end{aligned}                                                    \tag{T5}
$$
Indeed $\partial_t s_l=\mathsf S_l(\mathsf A^i(q)\partial_i q)$.
Fix $i$, set $A=\mathsf A^i(q)$ and
$\Delta_z A(x)=A(x-z)-A(x)$. The coefficient replacement
$(A-\mathsf A^i(s_l))\partial_i s_l$ costs
$C\Lambda_l\sum_{j>l}d_j\le C\Lambda_l^2/\mu_l$.
The remaining commutator has symbol difference
$\chi((\xi+\zeta)/\mu_l)-\chi(\xi/\mu_l)$ for frequencies
$\xi$ of $q_j$ and $\zeta$ of $A$. It can have size one at low
output. In physical space,
$$
 [\mathsf S_l,A]\partial_i q_j(x)=
   \int K_l(z)\Delta_z A(x)\partial_i q_j(x-z)\,dz .
$$
Since $\|\Delta_z A\|_\infty\lesssim
\sum_k\min(1,\mu_k|z|)d_k$, the cost for $j\le l$ is at most
$C\mu_j d_j\Lambda_l/\mu_l$. For $j>l$ integrate by parts to get
$$
 \int\partial_i K_l(z)\Delta_z A(x)q_j(x-z)\,dz
       -\mathsf S_l((\partial_i A)q_j)(x).
$$
The differentiated kernel costs $C d_j\Lambda_l$.
In $\partial_i A=\sum_k d\mathsf A^i(q)[\partial_i q_k]$ the part
$k\le l$ costs the same. For $k>l$ use
$\|K_l\|_2\lesssim\mu_l^{3/2}$ and
$\|\partial_iq_k\|_2\lesssim\mu_k^{-\gamma}f_k$.
This covers both input orders, all signs and arbitrarily low
outputs including $l=0$, without an output support assumption
on $d\mathsf A^i(q)$. Summing in $j$ gives the first line of
(T5). Use (T4) and $\sum_{k>l}\mu_k^{-\gamma}f_k
\lesssim\mu_l^{-\gamma}E_t$ for the second.

Using $\|K_l\|_2\|\partial_i A\|_2$ without splitting off
$k\le l$ would leave $\mu_l^{3/2}E_t$ against a desired $\mu_l$.
For the weaker estimate (L13.1) one can instead take
$\|K_l\|_{3/2}\|\partial_i A\|_3\lesssim\mu_l E_t$ by (T4).
The split in (T5) keeps the additional decay.

Since $\|\partial_x s_l\|_\infty\lesssim\Lambda_l$ we obtain
$$
 \|\partial_{t,x}s_l\|_\infty\lesssim\Lambda_l,\quad
 \mu_l^{-1/2}\Lambda_l=\sum_{k\ge0}2^{-|l-k|/2}c_k,\quad
 \sum_{j\le l}d_j\Lambda_j\lesssim\min(B^2,E_t\Lambda_l).
                                                                    \tag{T6}
$$
Extend $c$ by zero to negative indices and use discrete Young
and Cauchy–Schwarz for the first sum bound. Monotonicity of
$\Lambda_j$ and (T4) give the second. Letting $l\to\infty$
proves the remaining assertion in (L13.1).

## Direct differentiation and the projection check

At step $j\ge0$ write $v=s_j$, $w=s_{j-1}$, $h=q_j=v-w$,
$M=I_4-U_v\otimes h$. Both slopes are closed since the spatial
cutoff commutes with all derivatives. The coarse slope generally
has the residual (T5). Set $Y_{-1}=I_4$, $Y_j=M Y_{j-1}$. Write
a dot for any $\partial_\alpha$, including $\partial_t$, and set
$D_{\alpha,j}=\dot Y_j+(U_v\otimes\dot v)Y_j$. Then
$$
 \begin{aligned}
 \dot M+(U_v\otimes\dot v)M-M(U_w\otimes\dot w)
   &=(U_v-MU_w)\otimes\dot w
       -(\dot U_v+U_v\dot v(U_v))\otimes h,\\
 U_v-MU_w&=a_w^2 H_v h,\qquad
 \dot U_v+U_v\dot v(U_v)=a_v^2 H_v\dot v .
 \end{aligned}                                                     \tag{T7}
$$
The bare $\dot h$ cancels in the first line. For the second,
multiply by $\mathbf g_v$ and use
$\mathbf g_v M=\mathbf g_w+h\otimes r_w$ and
$\mathbf g_v U_v=r_v$ differentiated in the last identity.
Thus for every coordinate, as matrices on all constant seeds,
$$
 D_{\alpha,j}-M D_{\alpha,j-1}
 =\big[a_w^2 H_v h\otimes\dot w
       -a_v^2 H_v\dot v\otimes h\big]Y_{j-1}.                     \tag{T8}
$$

For an independent sign check let
$\Pi_v=I_5-\nu_v\otimes\nu_v^\flat$ with the signed ambient dual.
Then $\Pi_v\mathcal E_w=\mathcal E_v M$ and
$\mathcal E_v Y_j=\mathcal E_w Y_{j-1}
                 +a_v\nu_v\otimes(hY_{j-1})$ since
$\bar m(\nu_v,\mathcal E_w)=-a_v h$.
Differentiating orthogonality gives
$\dot\nu_v=-a_v\mathcal E_v H_v\dot v$.
Pairing with $\mathcal E_v$ gives $\Pi_v\nu_w=a_w\mathcal E_v H_v h$.
Project the differentiated identity for $\mathcal E_v Y_j$ by
$\Pi_v$. The normal part of the preceding derivative is
$a_w\nu_w\otimes(\dot w Y_{j-1})$ before projection. This
gives the first term in (T8). The derivative of $\nu_v$ gives
the second and derivatives of $a_v hY_{j-1}$ drop out.

## Normalization, difference bound and limit

Products over consecutive $M$ have norm at most
$\exp(C\sum_j d_j)$, and $\|Y_j-Y_{j-1}\|_\infty\lesssim d_j$.
Thus $\|Y_j-I_4\|_\infty\lesssim E_t$. With $D_j$ all four
arrays, $D_{-1}=0$, (T6) and (T8) give
$$
 \|D_j\|_\infty\lesssim\sum_{k\le j}d_k\Lambda_k
       \lesssim\min(B^2,E_t\Lambda_j),\qquad
 \|D_j-D_{j-1}\|_\infty\lesssim d_j\Lambda_j .                   \tag{T9}
$$
In the last estimate $(M-I_4)D_{j-1}$ costs $C d_j E_t\Lambda_j$.
Keeping only $B^2$ there would introduce an avoidable
$B^2\sum_{j>l}d_j$ in the tail.

Put $G_j=Y_j^T\mathbf g_vY_j$, $R(G)=(m^{-1}G)^{-1/2}$ and
$e^{(j)}=Y_j R(G_j)$. Here $G_j=m+O(E_t)$ and the binomial
series defines a real smooth matrix function with bounded first
and second derivatives near $m$. Since $m^{-1}G$ is self-adjoint
for $m$, $R(G)^Tm=m R(G)$ and $R(G)$ commutes with $m^{-1}G$.
Therefore $R(G)^TG R(G)=m$. We have
$\|e^{(j)}-I_4\|_\infty\lesssim E_t$ and
$\|e^{(j)}-e^{(j-1)}\|_\infty\lesssim d_j$.
In particular $\det e^{(j)}>0$ and $dt(e^{(j)}_0)>0$.
This is an oriented orthonormal frame on the existing foliation.
Its future column may differ from $T_v$.

Metric compatibility gives the exact formula
$$
 \begin{aligned}
 \mathcal C_{\alpha,j}
   &=\mathbf D^{s_j}_\alpha e^{(j)}
     =D_{\alpha,j}R(G_j)+Y_j\,dR(G_j)
       [D_{\alpha,j}^T\mathbf g_vY_j+Y_j^T\mathbf g_vD_{\alpha,j}],\\
 \|\mathcal C_j\|_\infty&\lesssim B^2,\qquad
 \|\mathcal C_j-\mathcal C_{j-1}\|_\infty\lesssim d_j\Lambda_j .
 \end{aligned}                                                     \tag{T10}
$$
In fact $\dot{\mathbf g}_v=(\mathbf\Gamma^v_\alpha)^T\mathbf g_v
+\mathbf g_v\mathbf\Gamma^v_\alpha$ yields the bracket as $\dot G_j$.
The first line is linear in $D_{\alpha,j}$ with smooth coefficients
in $(v,Y_j)$ differing by $O(d_j)$ across steps. Use both parts
of (T9) to conclude, with $\mathcal C_{-1}=0$.

For a fixed smooth graph, (T3) implies $\partial_t q\in C(J,H^m)$
for each integer $m\ge0$ by the chain rule and Sobolev embedding.
Consequently $s_j\to q$, $\partial s_j\to\partial q$ uniformly,
and $\sum_j\sup_J(d_j+\mu_jd_j)<\infty$ by Bernstein with any
sufficiently high fixed order. This use of higher norms is only
for convergence. The frame and $\mathcal C_j$ converge uniformly
by the difference bounds. Since
$\partial_\alpha e^{(j)}=\mathcal C_{\alpha,j}
   -(U_{s_j}\otimes\partial_\alpha s_j)e^{(j)}$,
the ordinary derivatives converge uniformly as well. Integration
along coordinate segments, including segments ending at either
time face, identifies the limit as a $C^1$ frame $e$ with
$\lim_j\mathcal C_j=\mathbf D e$. Orientation, orthonormality
and (L13.3) follow by passage to the limit.

Write $B_{>l}^2=\sum_{j>l} c_j^2$. In common chart components
(T10) refines (L13.4) to
$$
 \begin{aligned}
 \|\mathbf D e-\mathbf D^{s_l}e^{(l)}\|_\infty
 &\lesssim\sum_{j>l}d_j\Lambda_j\\
 &\lesssim B_{>l}^2+
      \left(\sum_{k\le l}\mu_k d_k\right)\left(\sum_{j>l}d_j\right)
 \lesssim B B_{>l}.
 \end{aligned}                                                     \tag{T11}
$$
For both $j,k>l$ use the convolution of (T6) on the restricted
sequence. For $k\le l<j$ the summand is exactly
$2^{-(j-k)/2}c_k c_j$. A second application of Young and
Cauchy–Schwarz gives the last estimate. Hence
$$
 \|\mathbf D e-\mathbf D^{s_l}e^{(l)}\|_{L^1_J L^\infty_x}
 \lesssim \mathcal I(J)^{1/2}
    \left(\sum_{j>l}\mu_j\|P_jq\|_{L^2_J L^\infty_x}^2\right)^{1/2},
 \qquad \mathcal I(J)=\int_J B^2\,dt .                           \tag{T12}
$$
The right side tends to zero for each graph of finite mass, in
particular for a fixed smooth graph. The estimates are uniform for
smooth exact approximants. Uniform convergence by (T12) uses
uniform mass and tails tending uniformly to zero. This argument
does not supply those family bounds from $E$ alone. No regularized
evolution with defective mixed constraint enters the proof.

**Multiplier comparison.** For any constant seed $b_*$ set
$Y=e b_*=\sqrt{Q(P)}\,Z$. Since $\partial_\beta\log\sqrt{Q(P)}
=(\partial_\beta q)(U_q)$,
$$
 a_q\mathbf D_\beta Y^\alpha
 =\partial_\beta Z^\alpha+
   U_q^\alpha(\partial_\beta q)(Z)+Z^\alpha(\partial_\beta q)(U_q).
$$
The full matrix is bounded by $CB^2|b_*|$, hence so is the
deformation tensor $\,{}^{(Y)}\pi_{\alpha\beta}
=\mathbf D_\alpha Y_\beta+\mathbf D_\beta Y_\alpha$.
A quadratic multiplier contraction tests only the symmetric
part. Even on the zero graph a spatial rotation has vanishing
deformation and nonzero derivative. The exterior derivative
of $\Theta(\cdot,Y)$ uses
$\Theta_{\beta\sigma}\mathbf D_\alpha Y^\sigma
 -\Theta_{\alpha\sigma}\mathbf D_\beta Y^\sigma$ by Codazzi,
which explains the componentwise requirement.

## Exact tests at a time face

Use real smooth compatible data $(F_0,F_1)$ at time zero throughout.
Take the initial $H^{1+\gamma}$ slope norm strictly below
$\varepsilon/2$ and the supremum small in the L9 ball. The local
part of [L9-04 (1)](L9-04-result.md) gives an exact smooth graph
for $|t|\le c_* /(1+\|q(0)\|_{H^3})$. Shorten by continuity to
obtain the hypotheses on $J$ with zero at either end. Only this
existence interval can depend on higher norms. The tests use
admissible purely temporal planes $p=(p_0,0,0,0)$, $|p_0|<1$.
Put $\ell=(\ell_0,0,0,0)$.

**Two high inputs at low output.** Fix $\ell_0\ne0$.
Write $q=(v,w)$ on the data face, $w=\partial_x F_0$.
From $dH_0[h]=-m^{-1}(\ell\otimes h+h\otimes\ell)m^{-1}$,
(T3) gives
$$
 \partial_t q_{\rm t}=\operatorname{div}w+
 2\ell_0(w\cdot\partial_x v-v\operatorname{div}w)
       +O(|q|^2|\partial_x q|).
$$
Take $M=\mu_l$, $\lambda$ dyadic with $\lambda/M$ sufficiently
large, and an even real Schwartz $h$ with $h(0)=1$ and
$\operatorname{supp}\widehat h\subset B(0,1/8)$. Use
$$
 v=F_1=\delta h(Mx)\cos(\lambda x^1),\qquad F_0=v/\lambda .
$$
Then $s_l=0$ on this face. Writing $a=h(Mx)$, the quadratic term
divided by $2\ell_0$ is exactly
$$
 \frac{|\partial_x v|^2-v\Delta_x v}{\lambda}
 =\delta^2\left[\lambda a^2+
   \lambda^{-1}(|\partial_xa|^2-a\Delta_xa)\cos^2(\lambda x^1)\right].
$$
The output $\mathsf S_l$ retains $a^2$ and erases the term
at twice the carrier. Its $L^1$ kernel bound therefore yields
$$
 \partial_t(s_l)_{\rm t}(0,0)=2\ell_0\lambda\delta^2
       +O(|\ell_0|M^2\delta^2/\lambda+\lambda\delta^3).              \tag{T13}
$$
Choose $\delta=\eta M^{3/2}\lambda^{-1-\gamma}$ with $\eta>0$
sufficiently small at fixed tilt. Then $E_0\simeq\eta$ and
$\Lambda_l\simeq M\delta$ since the data occupy boundedly many
blocks of size $\lambda$, and $v(0)=\delta$. The second cost
in (T5) is comparable to $\lambda\delta^2$ even as
$\lambda/M\to\infty$, while $\Lambda_l^2/M\simeq M\delta^2$
is too small in that limit. For fixed sufficiently large
$\lambda/M$, (T13) also attains the power $M^{-\rho}$ in
(T5) as $M\to\infty$. The proposed identity
$\partial_t s_l=\mathsf A^i(s_l)\partial_i s_l$ fails even
at $M=1$.

**An interaction with only one high input.** Allow also $p=0$.
Fix real Schwartz functions $f_*,h_*$ supported in Fourier space in
$1/2<|\xi|<1$, with $f_*$ odd, $df_*(0)=dx^1$, $h_*$ even,
$h_*(0)=1$. One may take an even radial annular bump in Fourier
space and normalize its inverse transform and the first spatial
derivative of that transform. Take dyadic $\kappa,\lambda$ with
$1\le\kappa\le\mu_l$, $\lambda\ge8\mu_l$, and use
$$
 F_0=0,\qquad F_1=\alpha f_*(\kappa x)+\delta h_*(\lambda x),
 \qquad 0<\alpha\kappa^\rho+\delta\lambda^\rho\ll1,\quad
 \alpha,\delta>0 .
$$
This suffices for the initial slope bound by scaling. Since
$w=0$, $H^{0i}=0$ on the face, so
$\partial_t q=(0,\partial_x F_1)$ exactly. The real even cutoffs
preserve both parities. At $x=0$ every low block vanishes as a
covector and (T8) yields $D_{t,l}=0$, $\mathcal C_{t,l}=0$,
$Y_l=I_4$. At every step $j>l$,
$$
 q_j(0,0)=\delta_j\,dt,\qquad
 \partial_t s_j(0,0)=\partial_t s_{j-1}(0,0)=\kappa\alpha\,dx^1,
 \qquad \sum_{j>l}\delta_j=\delta,\quad
 \sum_{j>l}|\delta_j|\lesssim\delta .
$$
There are only boundedly many nonzero high blocks. At this point
$Y_j=I_4+O(\delta)$, $H_{s_j}=m^{-1}+O(\delta)$,
$a_{s_j}^2=Q_p^{-1}+O(\delta)$. Expand (T8), using
$m^{-1}dt=-\partial_t$, and multiply by the subsequent factors
$I_4+O(\delta)$ in total. The leading matrix in the limit of
$D_{t,j}$ is $-Q_p^{-1}\kappa\alpha\delta\,K$, where
$K=\partial_t\otimes dx^1+\partial_1\otimes dt$.
It satisfies $K^Tm+mK=0$. Thus the bracket in (T10) contributes
only $O(\kappa\alpha\delta^2)$ and
$$
 (\mathbf D_t e-\mathbf D_t^{s_l}e^{(l)})(0,0)
   =-Q_p^{-1}\kappa\alpha\delta\,K+O(\kappa\alpha\delta^2).       \tag{T14}
$$
Here $\mathbf D_t$ denotes $\mathbf D_{\partial_t}$.
The costs $B_{\le l}\simeq\sqrt\kappa\alpha$ and
$B_{>l}\simeq\sqrt\lambda\delta$ follow from bounded overlap
and reconstruction of the two profiles separately, with
$B_{\le l}^2=B^2-B_{>l}^2$. Hence (T14) realizes
$(\kappa/\lambda)^{1/2}B_{\le l}B_{>l}$ for arbitrary separation.
At fixed separation let $\delta/\alpha\to0$. Replacing (T11)
by $C B_{>l}^2$, or gaining any positive power of $B_{>l}/B$
in (L13.4), fails. Conversely place the cutoff below both
bands, e.g. $\mu_{l'}\le\kappa/8$, with fixed $\lambda/\kappa$
and $\alpha=\delta$. The lower cutoff connection still vanishes
at the point, so (T14) attains the order $B_{>l'}^2$ as well.

**Boundary of the time estimate.** A second time derivative
of the slope is separate. With $F_0=0$ and the single high $v$
of (T13), differentiating (T3) gives on the face
$$
 \partial_t^2 q_{\rm t}
 =2(\ell_0+v)|\partial_x v|^2+(1-2\ell_0v-v^2)\Delta_x v .
$$
Indeed $\partial_t\beta_{\rm sh}=(\ell_0+v)\partial_x v$
there and $n^2=1-2\ell_0 v-v^2$. At fixed $\ell_0\ne0$,
$M=1$ and $\delta=\eta\lambda^{-1-\gamma}$ the projected
quadratic term has size comparable to $\lambda^2\delta^2$
by the same product identity. The linear projection is zero
and the cubic error costs $O(\lambda^2\delta^3)$. Consequently
$$
 \frac{|\partial_t^2(s_l)_{\rm t}(0,0)|}{M\Lambda_l}
 \simeq_{\ell_0}\eta\lambda^{1-\gamma}\longrightarrow\infty .
$$
This rules out differentiating the first bound of (T6) at a
cost of just the output frequency. The differentiated Codazzi
source requires its separate estimate. No such bound is used
to prove (T11).

## Inputs and cross-checks

All locators refer to the local files below at the indicated
SHA-256 prefixes. The proof of the frame uses only the definitions
and the exact equation. The L0 entries are comparisons. No paper
estimate is imported.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [L13](L13.md) | (L13.1)–(L13.4) | 41471C5BB48B |
| [Local conventions](../notes/notation.md) | Physical and normalized slopes, spatial blocks | F19C3033D2F3 |
| [KRS conventions](../../notes/notation.md) | Frames and indices, graph and slice | CC6E497A2751 |
| [Multiplier comparison](../../notes/energy.md) | F0, weighted identity | A666B27E3CDD |
| [Construction](L9-01-construction.md) | (C1), (C6)–(C10), strong limit | 97745D9A1C3D |
| [Local existence](L9-04-result.md) | (1) only for the tests | D3BEFDE71535 |
| [Geometry](L0-01-geometry.md) | (G1)–(G8) | C4F7A45D3F07 |
| [Time row](L0-02-energy.md) | (E2)–(E6) | 69B891CCC577 |
| [Review](L0-03-audit.md) | (1)–(4) | E27559661998 |
| [L0 verdict](L0-04-result.md) | (1)–(5) | D3AA92EC7352 |
| [Strict theorem](L12-05-result.md) | Verdict, (1)–(3) | 4FC0B284A006 |
