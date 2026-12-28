# L13-01 · Projection and convergence of the full graph frame

24 December 2026 · Independent geometry calculation for [L13](L13.md)

**Conclusion.** All four estimates on the card hold. With
$K_l=\mathbf D^{s_l}e^{(l)}$ in the common chart, $K_{-1}=0$ and
$B_{>l}^2=\sum_{j>l}\mu_j d_j^2$, the stronger assertion is
$$
 \sum_{j>l}\|K_j-K_{j-1}\|_\infty
 \lesssim B_{>l}^2+
       \left(\sum_{m\le l}\mu_m d_m\right)\left(\sum_{j>l}d_j\right)
 \lesssim B B_{>l}.                                             \tag{P1}
$$
The mixed term can be necessary even on smooth exact graphs with
two separated input bands. The proof below uses no mass bound.
The [reviewed physical target](L12-05-result.md) is local well-posedness
of the divergence equation for real $H^s\times H^{s-1}$ data,
$s>8/3$, with a uniform positive timelike margin. This calculation
treats a frame on a given graph.

## Chart and orientations

Use $m=\operatorname{diag}(-1,1,1,1)$, $X=(\tau,z)$,
$\phi=c_0+p\cdot X+f$, $P=d_X\phi$, $Q(P)=1+m^{-1}(P,P)$,
$|p|\le A_1$ and $Q_p=Q(p)\ge q_1>0$. The physical plane metric has
spatial block $D_p^2=I_3+p_{\rm sp}p_{\rm sp}^T$ with positive root
$D_p$, and mixed block $p_0 p_{\rm sp}$. Completing the square gives
$$
 \begin{aligned}
 \beta_p&=p_0D_p^{-2}p_{\rm sp},&
 n_p^2&=1-p_0^2+|D_p\beta_p|^2=Q_p/(1+|p_{\rm sp}|^2),\\
 y&=C_p X=(n_p\tau,D_p(z+\beta_p\tau)),&
 C_p^TmC_p&=m+p\otimes p,\qquad \det C_p=\sqrt{Q_p}.
 \end{aligned}                                                  \tag{P2}
$$
Take $n_p>0$. The slices and time orientation are unchanged. Write
$y=(t,x)$, $\ell=C_p^{-T}p$, $F=f\circ C_p^{-1}$, $q=d_y F$.
Set $h=C_p^{-T}m C_p^{-1}=m-\ell\otimes\ell$ and
$w_v=\ell+v$, $P_v=C_p^Tw_v=p+C_p^Tv$, so $P=P_q$.
In the ambient metric $\langle\ ,\ \rangle=m\oplus 1$ let
$$
 J_v X'=(C_p^{-1}X',w_v(X')),\quad Z=(0,1),\quad
 \nu_v=a_v(-m^{-1}P_v,1),\qquad a_v=Q(P_v)^{-1/2}.
$$
Thus $\nu_v$ is upward, unit spacelike and orthogonal to $J_v$.
Let $J_v^*W=\langle J_v(\cdot),W\rangle$ be a covector.
The induced metric and inverse, tangent component of $Z$ and
determinant follow by a rank-one update since
$1+h^{-1}(w_v,w_v)=Q(P_v)$,
$$
 \begin{aligned}
 \mathbf g_v&=J_v^*J_v=h+w_v\otimes w_v
          =m+\ell\otimes v+v\otimes\ell+v\otimes v,\\
 H_v&=\mathbf g_v^{-1}=h^{-1}-a_v^2(h^{-1}w_v)\otimes(h^{-1}w_v),\\
 U_v&=H_v w_v=a_v^2 h^{-1}w_v,\quad
 Z=J_v U_v+a_v\nu_v,\quad 1-w_v(U_v)=a_v^2,\\
 \det\mathbf g_v&=-Q(P_v)/Q_p=-\varrho_v^2,\qquad
 \varrho_v=Q_p^{-1/2}/a_v .
 \end{aligned}                                                  \tag{P3}
$$
Here and below a vector tensored with a covector acts on columns.
The spacetime connection is $\mathbf D^v$ when $v$ is closed.
Write $g_v$ for the spatial block, with inverse $g_v^{ij}$. Fix
$$
 n_v=(-H_v^{00})^{-1/2},\quad
 \beta_v^i=g_v^{ij}(\mathbf g_v)_{0j},\quad
 T_v=-n_v H_v dt=n_v^{-1}(\partial_t-\beta_v^i\partial_i),\quad
 d\mu_{g_v}=\sqrt{\det g_v}\,dx,\quad
 dV_{\mathbf g_v}=\varrho_v\,dt\,dx=n_v\,dt\,d\mu_{g_v}.
$$
Omit the subscript at $v=q$. In physical variables the volumes are
$\sqrt{1+|P_{\rm sp}|^2}\,dz$ and $\sqrt{Q(P)}\,d\tau\,dz$.
The oriented frame has columns $e_a$ with Gram $m$, positive determinant
and $dt(e_0)>0$. Its time axis may differ from $T$. On an optical
level use $L'=H_q\,du$, $b^{-1}=-T(u)>0$, $L=bL'=T+N$,
$\underline L=T-N$ and orthonormal section vectors $e_A$.
Then $\mathbf g(L,\underline L)=-2$, $|\nabla u|_g=b^{-1}$ and
$dV_{\mathbf g}=n b\,dt\,d\mu_\gamma\,du$ on regular levels.

The admissible plane set is compact, with uniformly bounded $C_p$
and $C_p^{-1}$. On a uniform small ball in $v$ we have
$Q(P_v)\ge Q_p/2$, $-H_v^{00}\simeq1$, $g_v\simeq I_3$,
$n_v,\varrho_v=1+O(|v|)$, $\beta_v=O(|v|)$. All coefficient
derivatives of each fixed order are uniformly bounded there.

## Graph equation and the cutoff with its actual time row

For each closed $v$, $\partial_\alpha J_v=Z\otimes\partial_\alpha v$
is symmetric in the two coordinate indices. Its tangential and upward
components in (P3) give
$\mathbf\Gamma^{v,\lambda}_{\alpha\beta}
   =U_v^\lambda\partial_\alpha v_\beta$ and
$\Theta^v_{\alpha\beta}=a_v\partial_\alpha v_\beta$. The physical row
and its transform by the constant chart are
$$
 \partial_{X^\alpha}(Q(P)^{-1/2}m^{\alpha\beta}P_\beta)=0,\qquad
 \partial_\alpha(a_q(h^{-1}w_q)^\alpha)=0 .
$$
The slope differential of $a_qh^{-1}w_q$ is $a_q H_q$ by (P3).
Hence $H_q^{\alpha\beta}\partial_\alpha q_\beta=0$, so the trace
of $\Theta$ and each contracted graph Christoffel symbol vanish.
Use $q_{\rm t}$ and $q_{{\rm sp},j}$ for components to distinguish
them from blocks. With spatial indices $1\le i,j\le3$, we obtain
$$
 \partial_t q_{{\rm sp},i}=\partial_i q_{\rm t},\qquad
 \partial_t q_{\rm t}=
 -\frac{2H_q^{0i}\partial_i q_{\rm t}
                  +H_q^{ij}\partial_i q_{{\rm sp},j}}{H_q^{00}},
 \qquad \partial_t q=A^i(q)\partial_i q.                         \tag{P4}
$$

Take a smooth exact graph with $q\in C(J,H^\infty)$ on a closed
interval $0<|J|\le1$, $2/3\le\gamma\le3/4$,
$E=\sup_J\|q(t)\|_{H^{1+\gamma}}\le\varepsilon$.
Use positive component norms in $dx,dt$ and either inward time face.
Constants in the estimates depend only on $A_1,q_1$ and fixed cutoffs.
At one time use $\mu_j=2^j$, $\mathsf S_j=\chi(-i\partial_x/\mu_j)$,
$\mathsf S_{-1}=0$, $P_j=\mathsf S_j-\mathsf S_{j-1}$,
$s_j=\mathsf S_j q$, $q_j=P_jq$, $j\ge0$, with the ball at zero.
The real even smooth cutoff $\chi$ is one on the unit ball and zero
outside the radius-two ball. Write
$$
 d_j=\|q_j\|_\infty,\quad c_j=\sqrt{\mu_j}d_j,\quad B^2=\sum_j c_j^2,
 \quad \Lambda_l=\sum_j\min(\mu_l,\mu_j)d_j,\quad \Lambda_{-1}=0 .
$$
For the kernel of $\mathsf S_l$, the $L^p$ norm with $r$ derivatives
costs $C_{p,r}\mu_l^{r+3(1-1/p)}$ by scaling. The same estimate
with a slightly wider multiplier equal to one on the input block
gives by convolution
$$
 d_j+\|\partial_x q_j\|_3\lesssim\mu_j^{3/2}\|q_j\|_2
     =\mu_j^{-(\gamma-1/2)} f_j,\qquad
 f_j=\mu_j^{1+\gamma}\|q_j\|_2 .
$$
The two kernel exponents use $(r,p)=(0,2),(1,6/5)$.
Plancherel and finite overlap give $\|f\|_{\ell^2}\lesssim E$.
Cauchy–Schwarz with $\gamma-1/2\ge1/6$ bounds
$\sum d_j+\|\partial_xq\|_3\lesssim E$.
For small $\varepsilon$ this keeps $q,s_l$ in the ball of (P3).

For $j\le l$, $\mathsf S_l(A^i(q)\partial_i q_j)$ costs
$C\mu_j d_j$ in $L^\infty$ using the $L^1$ kernels.
For $j>l$ write it as
$$
 \partial_i\mathsf S_l(A^i(q)q_j)
         -\mathsf S_l((\partial_i A^i(q))q_j).
$$
The two costs are $C\mu_l d_j$ and $C\mu_l E d_j$ by the
differentiated $L^1$ kernel, then the $L^{3/2}$ kernel and
$\|\partial_i A^i(q)\|_3\lesssim E$. This covers two high inputs
at every low output. An $L^2$ kernel in the second term would
lose $\mu_l^{1/2}$. We apply (P4) before truncation. Spatial
cutoffs commute with derivatives, so $s_l$ is closed even though
the minimal equation need not hold for $s_l$. With
$\partial=(\partial_t,\partial_x)$ we have
$$
 \|\partial s_l\|_\infty\lesssim\Lambda_l,\qquad
 \mu_l^{-1/2}\Lambda_l=\sum_j 2^{-|l-j|/2}c_j,\qquad
 \sum_{j\le l} d_j\Lambda_j\lesssim\min(B^2,E\Lambda_l).         \tag{P5}
$$
For the sum use the $\ell^1$ kernel acting on $\ell^2$ then pair
with $c$, or use monotonicity of $\Lambda_j$. This proves (L13.1).

## Tangent projections in all slots

Set $s_{-1}=0$, $Y_{-1}=I_4$. At level $l$ put
$v=s_l$, $w=s_{l-1}$, $r=v-w=q_l$, $M_l=I_4-U_v\otimes r$ and
$Y_l=M_lY_{l-1}$. Any consecutive product of the $M_j$ is bounded
by $\exp(C\sum d_j)$, so $\|Y_l-Y_{l-1}\|_\infty\lesssim d_l$,
$\|Y_l-I_4\|_\infty\lesssim E$. For the ambient orthogonal
projection $\Pi_v=J_v H_v J_v^*$ onto the tangent space, use
$J_w=J_v-Z\otimes r$ to see
$$
 \Pi_v J_w=J_v M_l=J_w+a_v\nu_v\otimes r,\qquad
 J_v^*\nu_w=a_w r,\qquad J_v^*\partial_\alpha\nu_v=-a_v\partial_\alpha v.
                                                                    \tag{P6}
$$
The last identity differentiates $J_v^*\nu_v=0$.
For any coordinate $\alpha$ set
$D_{\alpha,l}=\partial_\alpha Y_l+
              (U_v\otimes\partial_\alpha v)Y_l$, $D_{\alpha,-1}=0$.
Then
$$
 \partial_\alpha(J_vY_l)
    =J_vD_{\alpha,l}+a_v\nu_v\otimes((\partial_\alpha v)Y_l).
$$
Differentiate (P6) applied to $Y_{l-1}$ and apply $H_v J_v^*$.
All terms with an undifferentiated $\nu_v$ vanish. Thus
$$
 D_{\alpha,l}-M_lD_{\alpha,l-1}
  =\left[a_w^2 H_v r\otimes\partial_\alpha w
          -a_v^2 H_v\partial_\alpha v\otimes r\right]Y_{l-1}.      \tag{P7}
$$

For a coordinate verification, the product rule cancels the term
$-U_v\otimes\partial_\alpha r$ against the difference of the two
connection rows. The coefficients of $\partial_\alpha w$ and $-r$
in the resulting outer products are, respectively,
$$
 U_v-M_lU_w=a_w^2 H_v r,\qquad
 \partial_\alpha U_v+(\partial_\alpha v)(U_v)U_v
                    =a_v^2 H_v\partial_\alpha v .
$$
The first follows by multiplying by $\mathbf g_v$ and using
$\mathbf g_v M_l=\mathbf g_w+r\otimes w_w$ with $w_w=\ell+w$.
The second differentiates $\mathbf g_v U_v=w_v$ and uses
$1-w_v(U_v)=a_v^2$. This confirms both factors of (L13.2),
including $\alpha=0$.

Stack all $\alpha$ into $D_l$. Iterating (P7) using (P5), then
subtracting $D_{l-1}$ instead of its transport, gives
$$
 \|D_l\|_\infty\lesssim\sum_{j\le l}d_j\Lambda_j
     \lesssim\min(B^2,E\Lambda_l),\qquad
 \|D_l-D_{l-1}\|_\infty\lesssim d_l\Lambda_l .                  \tag{P8}
$$
Indeed the extra term costs $C d_l E\Lambda_l$.
No smallness of $B$ enters.

## Normalization, common arrays and both faces

Put $G_l=Y_l^T\mathbf g_vY_l$. Since the removed component is
spacelike, its Gram contributes a loss in the tangential projection,
$$
 G_l-G_{l-1}=-a_v^2(rY_{l-1})^T(rY_{l-1}),\qquad
 \|G_l-m\|_\infty\lesssim\sum d_j^2\lesssim E^2.                \tag{P9}
$$
Take $C_l=C(G_l)=(m^{-1}G_l)^{-1/2}$ by the binomial series on
$\|m^{-1}G_l-I_4\|\le1/2$. The first two derivatives of this map
are bounded by absolute convergence of the differentiated series.
Self-adjointness relative to $m$ gives $C_l^T m=m C_l$, and
$C_l$ commutes with $m^{-1}G_l$. Consequently $C_l^TG_l C_l=m$.
The columns of $e^{(l)}=Y_l C_l$ are orthonormal for $\mathbf g_v$
and $\|e^{(l)}-I_4\|_\infty\lesssim E$. Take $\varepsilon$ small
enough to ensure distance less than $1/2$ in operator norm.
The straight segment to $I_4$ is invertible, giving
$\det e^{(l)}=+\varrho_v^{-1}$ by determinants, and
$\mathbf g_v(e^{(l)}_0,T_v)=-n_v dt(e^{(l)}_0)<0$.

Metric compatibility and the product rule yield in every coordinate
$$
 \begin{aligned}
 \partial_\alpha G_l&=D_{\alpha,l}^T\mathbf g_vY_l+
                              Y_l^T\mathbf g_v D_{\alpha,l},\\
 K_{\alpha,l}&=\mathbf D^{s_l}_\alpha e^{(l)}
       =D_{\alpha,l}C_l+Y_l\,dC_{G_l}[\partial_\alpha G_l].
 \end{aligned}                                                  \tag{P10}
$$
This is a smooth linear map on $D_{\alpha,l}$ with parameters
$(v,Y_l)$ in a small ball around $(0,I_4)$. Their difference in
one step is $O(d_l)$, hence by (P8)
$$
 \|K_l\|_\infty\lesssim B^2,\qquad
 \|K_l-K_{l-1}\|_\infty
 \lesssim\|D_l-D_{l-1}\|_\infty+d_l\|D_{l-1}\|_\infty
 \lesssim d_l\Lambda_l .                                        \tag{P11}
$$
All arrays use the same coordinate derivative index, component index
and frame column. In the moving frame the entries are the columns of
$(e^{(l)})^{-1}(e^{(l)}_c)^\alpha K_{\alpha,l}$, again linear
with smooth coefficients in the same parameters. The bound controls
the entire $m$-skew matrix for each $c$ in positive component norms.
At a point the corresponding change of derivative directions to
$(L,\underline L,e_A)$ on the exact graph has uniformly bounded
coefficients by the spatial unit lengths and the bounds for $T$.

For $j>l$ split $\Lambda_j$ into $m\le l$ and $m>l$ inputs.
The first part gives the mixed term of (P1) exactly after summation
against $d_j$. The second uses the convolution of (P5) restricted
to $c\,1_{>l}$ and costs $C B_{>l}^2$. The mixed term equals
$\sum_{m\le l<j} 2^{-(j-m)/2}c_m c_j\lesssim B B_{>l}$.
This proves (P1) for the entire variation, including differences
between arbitrary finite truncations above $l$.

For identification of the limit, (P4) gives $\partial_t q\in C(J,H^k)$
for each integer $k\ge0$ by the product rule with one differentiated
factor in $L^2$ and the others in $L^\infty$. Iteration does the
same for higher time derivatives. The continuous extensions are the
inward derivatives at the faces by integration in time, with the same
coordinate sign on both faces. Thus for every fixed derivative order
the spatial blocks decay faster than every power of $\mu_j$ uniformly
on $J\times\mathbb R^3$, by spatial Bernstein and the higher norms.
The series of $M_j-I_4$ converges absolutely in each bounded $C^k$
norm since $s_j$ is uniformly bounded there and each summand
contains a block or its derivative. In the sum of derivative norms
weighted by inverse multi-index factorials the product rule gives a
submultiplicative norm. Consecutive tail products therefore differ
from $I_4$ by at most $\exp(\sum_{\rm tail}\|M_j-I_4\|)-1$
in that norm. It follows that $Y_l,e^{(l)}$ converge with all
derivatives up to the two faces. These qualitative convergence
arguments alone use higher norms in the frame proof.

As $s_l\to q$, the smooth limit $e$ has the stated orientation,
$\det e=\varrho_q^{-1}$, and $K_l\to\mathbf D e$ by the connection
formula. The uniform estimates and (P1) now prove (L13.3)–(L13.4).
In particular for
$\mathcal I_{>l}=\sum_{j>l}\mu_j\|q_j\|_{L^2_J L^\infty_x}^2$
we have
$$
 \|\mathbf D e-K_l\|_{L^1_JL^\infty_x}
 \le\sum_{j>l}\|K_j-K_{j-1}\|_{L^1_JL^\infty_x}
 \lesssim \mathcal I(J)^{1/2}\mathcal I_{>l}^{1/2}\longrightarrow0.
                                                                    \tag{P12}
$$
Here $\mathcal I(J)=\int_J B^2\,dt$ is finite for each smooth graph.
The inequality uses Cauchy–Schwarz in time and summation of positive
terms, with no separate time supremum in the block sum.

## Stress tests

**Plane and null jet.** For $q=0$ all $Y_l=e^{(l)}=I_4$, $K_l=0$,
$T=\partial_t$ and $\varrho=n=1$ in the chart. The phase
$u=x\cdot\omega-t$ gives $b=1$, $L'=L=\partial_t+\omega\cdot\partial_x$.
For a tilted check use $\ell=\kappa\,dt$, $\kappa\ne0$, from a pure
time tilt, $u=x^1-t$, $\xi=du$, $V=m^{-1}\xi$. Take small null
profiles $v=\lambda(u)\xi$, $w=\eta(u)\xi$ and
$\sigma_\lambda=1+\kappa\lambda$. In the $t,x^1$ block, direct
inversion gives
$$
 H_v\xi=V/\sigma_\lambda,\quad a_v^2=(1+\kappa^2)/\sigma_\lambda^2,
 \quad U_v=\sigma_\lambda^{-2}
       ((\lambda-\kappa)\partial_t+(1+\kappa^2)\lambda\partial_1).
$$
Thus $\Theta^v=a_v\lambda'\xi\otimes\xi$ has zero trace,
$n_v=\sigma_\lambda/\sqrt{1+\lambda^2}$ and
$b^{-1}=n_v/\sigma_\lambda$ for this graph.
Here $\Theta^v(L,\cdot)=0$ and $\mathbf{Ric}_{LL}=0$.
Using $\xi(U_v)=\kappa/\sigma_\lambda$, direct differentiation of
$M=I_4-(\lambda-\eta)U_v\otimes\xi$ gives
$$
 \partial_\alpha M+(U_v\otimes\partial_\alpha v)M
             -M(U_w\otimes\partial_\alpha w)
 = (1+\kappa^2)(\lambda-\eta)\xi_\alpha
 \left(\frac{\eta'}{\sigma_\eta^2\sigma_\lambda}
            -\frac{\lambda'}{\sigma_\lambda^3}\right)V\otimes\xi.
$$
This agrees with (P7) before applying $Y_{l-1}$ and distinguishes
the two normal factors when $\lambda\ne\eta$. This is a local sign
test. The profiles themselves have infinite transverse volume.

**Exact tests with compact Fourier support at the face.**
For clarity, the following local construction suffices for both
tests below. Suppose the compatible initial slope has Fourier
support $|\xi|\le R$ and small Fourier $L^1\cap L^2$ norm $a$.
The matrices in (P4) are analytic near the origin, with sums of
absolute coefficients at degree $n$ bounded by $C^{n+1}$, by
expanding the rational functions there. Expand $q=\sum_{k\ge0}t^k Q_k$
in (P4) recursively. Use the Fourier normalization with multiplication
giving convolution and set
$$
 \mathcal M(f)(z)=\sum_{m\ge0}\frac{z^m}{m!}
       \big\||\xi|^m\widehat f\big\|_{L^1\cap L^2}
$$
with sums over components and the sum of the two norms. Multiplication
is bounded coefficientwise by the product of majorants, by the
binomial inequality on frequencies and Young's convolution inequality.
A spatial derivative costs $\partial_z$. Constant scalar coefficients
act by their absolute values. Thus $\sum t^k\mathcal M(Q_k)(z)$
is majorized coefficientwise by
$$
 W_t=\frac{C}{1-CW}W_z,\qquad W(0,z)=a e^{Rz}.
$$
Indeed each time coefficient is obtained from the preceding right
side by dividing by $k+1$. The nonnegative scalar series converges
near $(0,0)$ since
$W=a\exp(R(z+t C/(1-CW)))$ has an analytic branch there by the
implicit function theorem, and differentiating verifies its equation.
For $Ca<1/2$ this also justifies the coefficient sums in the recursion
by absolute domination, including arbitrary powers of $Q_0$.
Consequently $q$ converges with all spatial Sobolev norms for small
$|t|$ and solves (P4) termwise. The mixed rows recover
$F(t)=F(0)+\int_0^t q_{\rm t}\,dt'$ with $dF=q$. For initial
$H^{1+\gamma}$ norm strictly below threshold, restrict to a closed
short interval on either side of zero to keep the required bound.
No uniform lifespan is needed for these examples.

**Two high inputs at the ball.** For the same pure tilt, the
Taylor expansion of (P4) is
$$
 \partial_t q_{\rm t}
 =\operatorname{div}_x q_{\rm sp}
  +2\kappa(q_{\rm sp}\cdot\partial_x q_{\rm t}
              -q_{\rm t}\operatorname{div}_x q_{\rm sp})
  +O(|q|^2|\partial_x q|).
$$
It uses $H^{00}=-1-2\kappa q_{\rm t}+O(|q|^2)$,
$H^{0i}=\kappa q_{{\rm sp},i}+O(|q|^2)$,
$H^{ij}=\delta^{ij}+O(|q|^2)$. Let $\psi$ be real nonzero Schwartz
with Fourier support in the radius-$1/4$ ball. At zero take
$q_{\rm t}=a_R\psi\sin(Rx^1)$, $F(0)=q_{\rm t}/R$,
$a_R=c R^{-1-\gamma}$ with $c$ small and $R\gg1$.
The initial slope has $H^{1+\gamma}$ cost $O(c)$.
Since $q_{\rm sp}=\partial_x q_{\rm t}/R$, the parenthesis equals
$R a_R^2\psi^2+O(a_R^2/R)$ by direct differentiation.
The linear term projects to zero, and $\mathsf S_0\psi^2=\psi^2$.
Thus $\mathsf S_0\partial_t q_{\rm t}
=2\kappa R a_R^2\psi^2+O(a_R^2/R+R a_R^3)$ in $L^\infty$.
This is nonzero at leading order even though $s_0=0$ on the face.
It is consistent with (P5) since $R a_R\lesssim c$.

**Necessity of the mixed term in (P1).** Take the horizontal plane,
$F(0)=A f$, $q_{\rm t}(0)=\epsilon h_R$ with real Schwartz profiles.
Choose $\widehat f$ supported in $|\xi|<1$, $\partial_x f(0)=0$,
$\partial_{11}f(0)=1$, for instance by rescaling an even bump in
Fourier space and normalizing. Take $h_R=\psi(x)\cos(Rx^1)$,
$\psi(0)=1$ with the support above, $R\ge4$. Fix $A>0$ small
and take $\epsilon>0$ sufficiently small that
$A+\epsilon R^{1+\gamma}$ is small. Then $s_0$ is purely spatial
and every $q_j$ with $j>0$ purely temporal at the initial face.
There $Y_0$ preserves the spatial subspace. Every later $M_j$ fixes
that subspace pointwise, so the spatial columns of $Y_j$ are exactly
those of $Y_0$. By (P9) each change of $G_j$ above zero is purely
temporal and $G_0$ is block diagonal. Hence every $C_j$ preserves
the splitting with the same spatial block as $C_0$. The spatial
columns of $e$ and $e^{(0)}$ coincide on that whole face, including
their spatial partial derivatives.

At $x=0$ the common first spatial column is $\partial_1$, while
$U_{s_0}=0$ and $U_q=-\epsilon(1-\epsilon^2)^{-1}\partial_t$.
The connection difference is exactly
$$
 \left.(\mathbf D_1 e_1-\mathbf D^{s_0}_1 e^{(0)}_1)\right|_{(0,0)}
    =-\frac{A\epsilon}{1-\epsilon^2}\,\partial_t .               \tag{P13}
$$
Only boundedly many high blocks with $\mu_j\simeq R$ occur there
on the face, with $\sum_{j>0} d_j\simeq\epsilon$ by reconstruction
and the uniform kernel bound. Thus $B_{>0}^2\simeq R\epsilon^2$.
For fixed $R$ the pure squared-tail bound fails as $\epsilon\to0$.
For $R\to\infty$, $\epsilon=A R^{-3}$ makes the squared tail
negligible compared with $A\epsilon$. The mixed term in (P1) is
then attained in order, including its $2^{-(j-m)/2}$ separation
factor on the $c_j c_m$ scale.

## Versioned inputs and scope

The derivation and tests above were calculated before comparing the
L0 files. The projection and coefficient factors agree with L0-01,
and the low output agrees with L0-02 and L0-04. The direct expansion
also gives the two coefficients in L0-03 (3). No paper is imported.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L13.md) | (L13.1)–(L13.4) | 41471C5BB48B |
| [Notation](../notes/notation.md) | Physical and normalized slopes, frames and signs, spatial blocks | F19C3033D2F3 |
| [Earlier geometry](L0-01-geometry.md) | (G1)–(G10) | C4F7A45D3F07 |
| [Earlier energy](L0-02-energy.md) | (E2)–(E4) | 69B891CCC577 |
| [Earlier review](L0-03-audit.md) | (1)–(4) | E27559661998 |
| [Earlier verdict](L0-04-result.md) | (1)–(2) | D3AA92EC7352 |
| [Physical scope](L12-05-result.md) | Verdict through (2) | 4FC0B284A006 |

Independent review of this calculation is pending. The next
manuscript step is separate. For the differentiated Codazzi sources
the estimate $\|\partial_t^2 s_l\|_\infty\lesssim\mu_l^{3/2}B$
requires a new argument beyond (P5). No such estimate enters (P1).
