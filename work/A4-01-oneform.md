# A4-01 · Absorption at a fixed spatial output

21 December 2026 · [Question](A4.md) · [Result](A4-01.md) · [Graph projections](A4-01-graph.md) · [Tests](A4-01-tests.md)

We audit [L1-01 (7)–(9)](L1-01.md). The energy is on a closed
**interval** $K$. We allow a separate measurable observation set
$D\subset K$, including sets with gaps.

## Statement and inputs

Let $|p|\le A_1$, $Q_p=1+m^{-1}(p,p)\ge q_1>0$,
$m=\operatorname{diag}(-1,1,1,1)$. Use the constant slice-preserving
normalization $y=C(t_{\rm orig},x_{\rm orig})=(t,x)$ of
[A2-01-frame (R1)](A2-01-frame.md), $\ell=C^{-T}p$,
$\phi=p\cdot(t_{\rm orig},x_{\rm orig})+F(y)$. Assume
$$
 q=dF\in C_I H^\infty_x,\quad
 \mathbf g=m+\ell\otimes q+q\otimes\ell+q\otimes q,\quad
 \mathbf g^{\alpha\beta}F_{\alpha\beta}=0,\qquad
 e=\sup_I\|q\|_{H^{7/4}}\ll1
$$
on a nondegenerate closed interval $I$. Here $P_k$ are the spatial
blocks of A2 with the ball at $k=0$. Set
$$
 B_\sigma^2=\sum_{k\ge0}2^{2\sigma k}\|P_kq\|_\infty^2,\qquad
 X_{\sigma,J}=\int_J B_\sigma^2\,dt,\qquad
 B=B_{1/2},\quad X_J=X_{1/2,J}.
$$
Fix $\lambda=2^j\ge2$, $1/2\le\sigma\le2/3$, $\alpha=(1-\sigma)/(1+\sigma)$.
Require the slab bounds
$$
 |I|,\ X_{\sigma,I}\le\delta\lambda^{-\alpha}. \tag{W1}
$$
In particular $X_I\le X_{\sigma,I}\le\delta$. For a locally $C^1$
one-form $G$ on $K\times\mathbb R^3$, with one-sided derivatives
at the ends, write
$$
 \mathcal L G=(\mathbf D^\beta G_\beta,dG),\qquad
 \mathcal E_K(G)=\sup_K\|G\|_2+\|\mathcal L G\|_{L^1_K L^2_x}.
$$
All component norms are positive with measures $dt,dx$.
For $(p_1,r_1)=(2,\infty),(3,6)$ define
$$
 W_2(d)=\lambda\sqrt{\log(1+\lambda d)},\qquad
 W_3(d)=\lambda^{2/3}\min(1,(\lambda d)^{1/3}).
$$
Let $Q_\lambda$ have symbol $Q_{\rm out}(\xi/\lambda)$, with a fixed
smooth compactly supported annular profile. For all closed subintervals
$K\subset I$, measurable $D\subset K$ and finite $\mathcal E_K(G)$,
we claim
$$
 \boxed{\displaystyle
 \|Q_\lambda G\|_{L^{p_1}_D L^{r_1}_x}
 \lesssim W_{p_1}(|D|)\mathcal E_K(G).} \tag{W2}
$$
The smallness thresholds on $e,\delta$ and the final constant allow
$A_1,q_1$, fixed cutoffs and the output profile. They are uniform
in the plane, $\lambda,\sigma$, all intervals, observation sets
and higher graph norms. A singleton or a null observation set gives
zero on the left.

## Two-sided energy independent of (W1)

Here only $X_K\le1$ and the small smooth graph assumptions are needed.
Use $\varrho=\sqrt{|\det\mathbf g|}=Q_p^{-1/2}/a_q$ with
$a_q=Q(p+C^T q)^{-1/2}$, $T=-n\mathbf g^{-1}dt$,
$n=(-\mathbf g^{00})^{-1/2}$, $\partial_t=nT+\beta_{\rm sh}$,
$\beta_{\rm sh}^i=n^2\mathbf g^{0i}$. Thus
$\varrho,n=1+O(e)$, $\beta_{\rm sh}=O(e)$ and
$dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$.
By [A2-01-frame (R10)](A2-01-frame.md) the full column
$Y_0=\partial_t+O(e)$ satisfies $\|\mathbf D Y_0\|_\infty\lesssim B^2$.
For a real form put
$$
 S_{\alpha\beta}=G_\alpha G_\beta-\tfrac12\mathbf g_{\alpha\beta}
            \mathbf g^{-1}(G,G),\qquad J^\alpha=-S^\alpha{}_\beta Y_0^\beta .
$$
The contraction is signed. Direct differentiation, using torsion
freeness to subtract $\mathbf D_\beta G_\alpha$, gives
$$
 \operatorname{div}_{\mathbf g}J
 =-\big((\mathbf D^\alpha G_\alpha)G_\beta+
       G^\alpha(dG)_{\alpha\beta}\big)Y_0^\beta
       -S^\alpha{}_\beta\mathbf D_\alpha Y_0^\beta .
$$
This uses the time-space curl as well. Since $T_\alpha=-n(dt)_\alpha$,
$nJ^0=S(T,Y_0)$. Write $Y_0=cT+V$ with $V$ spatial,
$c=1+O(e)$, $|V|_g=O(e)$. Then
$$
 S(T,Y_0)=\tfrac c2\big(G(T)^2+|G_{\rm sp}|_g^2\big)+G(T)G(V)
 \simeq |G|^2 .
$$
Here $G_{\rm sp}$ is the restriction to $\Sigma_t$. Sum the currents
of real and imaginary parts for complex forms.

The time flux $H(t)=\int\varrho J^0dx=\int S(T,Y_0)d\mu_g$ is
absolutely continuous. Indeed integrate the coordinate divergence
$\partial_\alpha(\varrho J^\alpha)$ between any two times against
a spatial cutoff at radius $R$. The differentiated cutoff costs
$C|K|R^{-1}\sup_K\|G\|_2^2$. The remaining integrands pass by
dominated convergence using
$$
 |H'(t)|\lesssim \|\mathcal LG(t)\|_2 H(t)^{1/2}+B(t)^2 H(t)
$$
as the bound on the absolute spatial integral of the volume source.
Thus the identity and inequality hold for the actual slice traces
and almost every derivative. For clarity, the positive matrix
defining $H$ in $dx$ and its inverse are uniformly bounded and
pointwise continuous in time. Multiplying $G$ by its positive square
root gives weak $L^2$ continuity by local continuity and density
of compact tests. Continuity of $H$ gives strong continuity, and
the inverse square root acts strongly continuously on each fixed
$L^2$ input by dominated convergence. In particular $G\in C_K L^2_x$.
Apply the inequality to $\sqrt{H+\epsilon^2}$ in both directions,
then let $\epsilon\downarrow0$. For every $s_1\in K$,
$$
 \mathcal E_K(G)\lesssim
 \|G(s_1)\|_2+\|\mathcal LG\|_{L^1_K L^2_x}. \tag{W3}
$$
The exponential factor is bounded by $\exp(C X_K)$.

## Reduction to one fixed spacetime profile

Fix the graph, slab, $\lambda,\sigma,Q_\lambda$ and one exponent pair.
Let $\mathfrak S$ be the supremum over the class in (W2) of the
ratio to $W_{p_1}(|D|)\mathcal E_K(G)$ when this is positive.
The spatial kernel gives for $d=|D|$
$$
 \|Q_\lambda G\|_{L^{p_1}_D L^{r_1}}
 \lesssim \lambda^{3/p_1}d^{1/p_1}\sup_K\|G\|_2 ,
$$
since $1/2-1/r_1=1/p_1$. Consequently
$\mathfrak S\lesssim (1+\lambda|I|)^{1/p_1}<\infty$ before any
improvement. We never change the output in this supremum.

Put $r=\lambda^{-1}$. Use
$P_r^\psi G(t,x)=\int \psi(z)G(t,x+rz)\,dz$ with $\psi$ smooth,
compactly supported, even and of integral zero. Choose it within $1/4$
in $L^1$ of the kernel, in this translation convention, of a smooth
radial annular multiplier one on the support of $Q_{\rm out}$.
This is possible by truncating the Schwartz kernel radially and subtracting
its remaining integral against an even unit bump. The multiplier reproduces
$Q_\lambda G$ exactly at scale $r$. Commuting the spatial convolutions,
on every observation set in either norm we have
$$
 \|Q_\lambda G\|\le\tfrac43\|Q_\lambda P_r^\psi G\| . \tag{W4}
$$

Take $E_*=\mathcal E_K(G)>0$ and $0<\kappa_0<1$.
Cut $K$ by successive masses $\kappa_0 E_*$ of the absolutely
continuous measure $\|\mathcal LG(t)\|_2dt$, leaving a final
smaller piece if needed. This gives at most $1+\kappa_0^{-1}$
closed pieces $J$ with disjoint interiors, each of mass at most
$\kappa_0E_*$. Zero mass needs no cuts. Split each piece into two
closed halves $J'$ and write $D'=D\cap J'$, $d'=|D'|$.
Null sets can be skipped. Fix $0<a_0<1<A_0$, to be chosen later.
If $\lambda|J|<\max(c_*^{-1},2/a_0)$ or $\lambda d'\le1$,
Bernstein directly costs $C_{\psi,a_0}W_{p_1}(d')E_*$ on $D'$.
Here $c_*$ is the support constant of [A3-01](A3-01.md) for $\psi$.
On every remaining half,
$$
 r\le c_*|J|,\qquad a_0\lambda|J'|\ge1,\qquad
 W_{p_1}(d')\gtrsim\lambda^{2/p_1}. \tag{W5}
$$
All averages for this half use the whole $J$. The forward profile
is used on the first half, the backward profile on the second.
There is no matching condition on their midpoint traces.

### Parameters and the commutators

On such a half write $\mathsf M=\mathcal Z^{(j)}$ and
$K_{\mathsf M}(\theta)=\Psi_{\mathsf M}(\mathsf M\theta)$ as in
[A3-01-transfer (T2), (T5)](A3-01-transfer.md). With the full
orthonormal frame $\mathcal Z_a$ and dual $\zeta^a$ use
$G_{K_1}=(\mathcal T_j[K_1]\,G(\mathcal Z_a))\zeta^a$ for a fixed
profile $K_1$. Here $\mathcal T_j[K_1]=B_{K_1}-(B_{K_1}1)B_\kappa/(B_\kappa1)$
is linear in $K_1$ with a common normalizing profile $\kappa$.
The integration is against $\varrho(R)dR$ at the lifted chord.
The [fixed-profile estimates (C8)](A3-01-chord.md) and the
[density transfer (T8)](A3-01-transfer.md) give
$$
 \begin{aligned}
 \sup_{J'}\|G_{K_1}\|_2&\lesssim\|K_1\|_{C^1}E_*,\\
 \|\mathcal LG_{K_1}\|_{L^1_{J'} L^2}
      &\lesssim\|K_1\|_{C^1}(\kappa_0+X_J)E_*,\\
 P_r^\psi G&=\varrho^{-1}G_{K_{\mathsf M}}+\mathcal R_G,\qquad
 \|\mathcal R_G\|_{L^2_{J'} L^2}
      \lesssim_\psi\sqrt r(\kappa_0+\sqrt{X_J})E_* .
 \end{aligned} \tag{W6}
$$
The last bound includes the full jump of the frozen time kernel.
There is no determinant in $K_{\mathsf M}$. The first two lines
use the full frame connection for mixed curl. Each $G_{K_1}$ is locally
$C^1$ on its closed half by differentiation on compact boxes. The
variable parameter in the third line is substituted only for values.

By [A2-01 (4)](A2-01.md) and (R10),
$$
 \begin{aligned}
 \|\mathsf M-I_4\|_\infty+\|\varrho^{-1}-1\|_\infty&\lesssim e,\\
 [\mathsf M]_{C^{1/2}_x}+[\varrho^{-1}]_{C^{1/2}_x}
       +[\mathcal Z]_{C^{1/2}_x}&\lesssim B.
 \end{aligned} \tag{W7}
$$
For $\mathsf M$ use $\|\partial_x\mathsf M\|_\infty\lesssim\sqrt\lambda B$
at distances $\le r$ and $\|\mathsf M-\mathcal Z\|_\infty\lesssim\sqrt r B$
at larger distances. In the sixteen entries of $Z_1=\mathsf M-I_4$
cut the family $K_{I_4+Z_1}$ off smoothly in a small cube, unchanged
near zero, and extend periodically. By (T2) the supports in $\theta$
remain in a common ball on the chosen side away from zero.
Fourier expand, with $c$ the reciprocal period times $2\pi$,
$$
 K_{\mathsf M}=\sum_{\nu\in\mathbb Z^{16}}z_\nu K_\nu,\qquad
 z_\nu=\exp(ic\nu\cdot Z_1),\qquad
 \|K_\nu\|_{C^1}\lesssim_\psi\langle\nu\rangle^{-22}. \tag{W8}
$$
Here $\langle\nu\rangle=(1+|\nu|^2)^{1/2}$. Eleven applications
of $1-\Delta_{Z_1}$ give this decay also after one profile derivative.
The series converges absolutely with one factor $\langle\nu\rangle$.
In particular $K_*=K_{I_4}=\sum_\nu K_\nu$. With $G_*=G_{K_*}$,
$$
 \varrho^{-1}G_{K_{\mathsf M}}
   =\varrho^{-1}G_*+\sum_\nu A_\nu G_{K_\nu},
 \qquad A_\nu=\varrho^{-1}(z_\nu-1).
$$
The series converges in $L^\infty_{J'}L^2_x$ by (W6), and agrees
pointwise by uniform convergence of the profiles on the integration
box. Thus $\|\mathcal R_G\|_{L^\infty_{J'}L^2}\lesssim_\psi E_*$
by the identity in (W6). We have
$\|A_\nu\|_\infty\lesssim\min(1,e\langle\nu\rangle)$ and
$[A_\nu]_{C^{1/2}_x}\lesssim\langle\nu\rangle B$.

For $A=A_\nu$ or $\varrho^{-1}$, $U$ any slice input, the kernel
$\mathcal K_\lambda(h)=\lambda^3\mathcal K(\lambda h)$ of $Q_\lambda$
gives
$$
 \begin{aligned}
 \|[Q_\lambda,A]U\|_\infty
 &\le \||h|^{1/2}\mathcal K_\lambda\|_2[A]_{C^{1/2}_x}\|U\|_2
 \lesssim\lambda [A]_{C^{1/2}_x}\|U\|_2,\\
 \|[Q_\lambda,A]U\|_2&\lesssim\|A\|_\infty\|U\|_2 .
 \end{aligned} \tag{W9}
$$
The first line is Cauchy–Schwarz on
$(A(x-h)-A(x))U(x-h)$. Equivalently a coefficient block of
frequency $\mu$ contributes at most
$C\lambda^{3/2}\min(1,\mu/\lambda)\mu^{-1/2}[A]_{C^{1/2}_x}\|U\|_2$
by cancellation and Bernstein. At the unit ball use the zero integral
of the differentiated kernel. Summing $\mu\le\lambda$ and $\mu>\lambda$
gives $C\lambda$ in front. Inputs far above the output scale can cancel
to the annulus in $Q_\lambda(AU)$. In $A Q_\lambda U$ comparable inputs at the annulus can return to zero.

Apply (W9) to the series and the leading coefficient. The sum of
commutator costs is $C_\psi\lambda\sqrt{X_J}E_*$ in $L^2_{J'}L^\infty_x$
and $C_\psi E_*$ in $L^\infty_{J'}L^2_x$. For $Q_\lambda\mathcal R_G$
these bounds are $C_\psi\lambda(\kappa_0+\sqrt{X_J})E_*$ and
$C_\psi E_*$ by (W6) and the spatial $L^2\to L^\infty$ cost
$C\lambda^{3/2}$. Use
$$
 \|U\|_{L^3 L^6}
 \le\|U\|_{L^2 L^\infty}^{2/3}\|U\|_{L^\infty L^2}^{1/3}
$$
on the errors, with all outputs retained. This gives
$C_\psi\lambda^{2/3} E_*$ at the finite pair.
For the remaining terms $A_\nu Q_\lambda G_{K_\nu}$ use the defining
supremum on $J',D'$ and (W6), at summed cost
$C_\psi e\,\mathfrak S W_{p_1}(d')E_*$. In view of (W5),
$$
 \|Q_\lambda P_r^\psi G\|_{L^{p_1}_{D'}L^{r_1}}
 \le C_\psi W_{p_1}(d')(1+e\mathfrak S)E_*+
          C\|Q_\lambda G_*\|_{L^{p_1}_{D'}L^{r_1}} . \tag{W10}
$$
Only $G_*$ still needs a small remainder in full energy.

## Removing the complementary frequencies

Define the flat average in the normalized coordinates by
$$
 G_{\rm fl}(t,x)=\int K_*(\tau,z)G(t+r\tau,x+rz)\,d\tau dz .
$$
Both this kernel and the chord kernel are supported in a fixed
scaled box with time in $J$. By [A3-01-chord (C1)–(C2)](A3-01-chord.md)
the chord argument differs from $(\tau,z)$ by $O(e)$ there,
$\varrho=1+O(e)$ and the mass $B_{K_*}1$ is $O_\psi(e^2)$
since $\int K_*=0$. Converting to frame components at $R$ and back
at $P$ costs matrices $I_4+O(e)$. Thus the difference of the
matrix kernels against $dR$ is at most
$C_\psi e r^{-4}{\bf1}_{|R-P|\le C_0 r}$.
Taking constant translations after this bound gives
$\sup_{J'}\|G_*-G_{\rm fl}\|_2\lesssim_\psi e E_*$.

The spatial multiplier at each scaled time obeys
$$
 \left|\int e^{iz\cdot\eta} K_*(\tau,z)\,dz\right|
 \lesssim_\psi \min(|\eta|^2,|\eta|^{-2}), \tag{W11}
$$
with value zero at zero. Indeed $K_*=\Psi_{I_4}$ has zero spatial
integral at each time by (T2). At $\mathsf M=I_4$ the shift vanishes,
and the sphere average of an even $\psi$ is even in $z$ by reflection
of $\omega$. The mixed coefficient $\Lambda^{0i}$ in (T2) vanishes,
so $K_*$ has zero first moments as well. Use Taylor's formula near
zero and integrate by parts twice at infinity. With just mean zero
the first power would be $|\eta|$ as in [L1-01 (9)](L1-01.md).

Let $\Pi$ be the sharp orthogonal projector onto
$\mathcal B=\{a_0\lambda\le|\xi|\le A_0\lambda\}$, acting componentwise.
Write $D_x=-i\partial_x$. Plancherel at each $\tau$, followed by
integration over its bounded support, gives
$$
 \begin{aligned}
 \sup_{J'}\|(1-\Pi)G_*\|_2
 &\lesssim_\psi(e+a_0^2+A_0^{-2})E_*,\\
 \sup_{J'}\|(\lambda/|D_x|)^m\Pi G_*\|_2
 &\lesssim_\psi (1+e/a_0^m)E_*,\qquad m=1,2 .
 \end{aligned} \tag{W12}
$$
For the flat term use (W11) with $\eta=\xi/\lambda$ and the
corresponding Fourier weight. For the graph difference use the
operator norm of the weight on the band. This handles all of the
low complement down to $\xi=0$ even when $a_0\lambda<1$.
No spatial mean property of $K_{\mathsf M}$ at a general matrix
was used.

## Comparison from one time

The second line of (W6) gives an interior time $s_1\in J'$ with
$$
 \|d_x G_{*,\rm sp}(s_1)\|_2\lesssim_\psi
        (\kappa_0+X_J)E_*/|J'|.
$$
Choose such a time by the integral mean bound, irrespective of $D'$.
For $H=G_*(s_1)$ prescribe
$$
 w_1=\Pi H_0,\qquad
 \widehat w_0(\xi)=-i{\bf1}_{\mathcal B}(\xi)
           |\xi|^{-2}\xi^i\widehat H_i(\xi)
$$
with zero extension off the band. Using Euclidean spatial indices
for this Fourier decomposition and unitary Fourier measure, we get
$$
 \|\Pi H_{\rm sp}-d_xw_0\|_2^2
 =\int_{\mathcal B}\frac{\sum_{i<l}
              |\widehat{(d_x H_{\rm sp})_{il}}(\xi)|^2}{|\xi|^2}\,d\xi .
 \tag{W13}
$$
This is the squared norm of the component perpendicular to $\xi$.
It is valid for distributional spatial derivatives by Plancherel
and the $L^2$ curl at the selected time. Thus the cost before squaring
is at most $C_\psi(\kappa_0+X_J)E_*/(a_0\lambda|J'|)$.
Using (W5) pays the denominator without a band-dependent constant
on $\kappa_0$.

Use [A0-01 (1)–(2)](A0-01.md) and [A1-01 (1)–(2)](A1-01.md) on
the original slab $I$. To specify the input, take a fixed smooth
real radial annular $\chi$ equal to one on $[a_0,A_0]$ in rescaled
radius. The optical cutoff is $M\simeq\lambda^{1/(1+\sigma)}$,
distinct from the frame cutoff $\lambda$. With $a=S_{\log_2 M}F$,
$h=F-a$, the coarse future phase $u$ starts as $x\cdot\omega$ at
a common good time for (W1). The comparison uses
$v=u+hc$ with $c=(\ell+da)(\mathbf g_{da}^{-1}du)$,
where the raised $du$ is the coarse affine generator $L'_a$.
The aperture is $\min(1,(\lambda|I|)^{-1/2})$ and the transverse
scale $\max(\lambda^{-1},\sqrt{|I|/\lambda})\lesssim M^{-1}$.
The two independent inputs $f_\epsilon$ enter through
$$
 \psi_f(t,x)=\frac{1}{(2\pi)^{3/2}\lambda}
 \sum_{\epsilon=\pm1}\int e^{i\epsilon|\xi|v(t,x,\epsilon\xi/|\xi|)}
             \chi(\xi/\lambda) f_\epsilon(\xi)\,d\xi .
$$
The dispersive bound uses the equal-sign kernels separately and
sums the two norms. The input cutoff remains smooth beyond the
data band, and there is no projection on the output of $d\psi_f$.

We give the band dependence of the inverse. Write
$\mathcal A f=(\lambda\psi_f,i\partial_t\psi_f)(s_1)$,
$\mathcal B_5 f=(\mathcal A f,\partial_x\psi_f(s_1))$ and let
$\Pi_k$ denote $\Pi$ on $k$ components. On $\operatorname{ran}\Pi_2$
let
$$
 S=\Pi_2\mathcal A\mathcal A^*\Pi_2,\qquad
 D_0=\operatorname{diag}(1,|D_x|/\lambda),\qquad
 d_0=(\lambda w_0,iw_1).
$$
By A0, with $\eta_*=C_\chi(e+\delta)$, $C_\chi\ge1$,
$$
 \|S-2D_0^2\|_{2\to2}+
 \|(1-\Pi_5)\mathcal B_5\mathcal A^*\Pi_2\|_{2\to2}
 \le\eta_*
$$
after enlarging $C_\chi$. Impose $\eta_*\le a_0^2$.
The exact choice $f=\mathcal A^*\Pi_2S^{-1}d_0$ has
$\Pi_2\mathcal A f=d_0$. In fact
$$
 \begin{aligned}
 \|S^{-1}d_0\|_2
 &\le\|D_0^{-2}d_0\|_2
 \lesssim_\psi(1+e/a_0^2)E_*\lesssim_\psi E_*,\\
 \|f\|_2^2&=\langle d_0,S^{-1}d_0\rangle\lesssim_\psi E_*^2 .
 \end{aligned} \tag{W14}
$$
Indeed $\|D_0^{-2}S-2I_2\|_{2\to2}\le a_0^{-2}\eta_*\le1$, so
$\|(D_0^{-2}S)^{-1}\|_{2\to2}\le1$. Use (W12) with $m=1$ on the spatial
data and $m=2$ on the time data to bound $D_0^{-2}d_0$.
The unweighted $\|d_0\|_2$ obeys the same bound by (W6), (W12).
No commutation of $S$ with the multiplier is required.
The cruder bound from A0 alone, using
$\|d_0\|_2\lesssim_\psi a_0^{-1}E_*$, would also suffice once
the band is fixed.

Spatial differentiation commutes with $\Pi$, so the projected
gradient agrees with $w_1dt+d_x w_0$. The other rows of A0 control
the entire leakage, including output near zero. Together with its
wave bound and the measurable-set version of A1,
$$
 \begin{aligned}
 \|d\psi_f(s_1)-(w_1dt+d_xw_0)\|_2+
 \|\square_{\mathbf g}\psi_f\|_{L^1_I L^2}
 &\lesssim_\psi C_\chi(e+\delta)E_*,\\
 \|d\psi_f\|_{L^{p_1}_{D'}L^{r_1}}
 &\lesssim_{\psi,\chi} W_{p_1}(d') E_* .
 \end{aligned} \tag{W15}
$$
A0 also gives $\sup_I\|d\psi_f\|_2\lesssim_{\psi,\chi} E_*$.
The compact input support and the smooth Sobolev graph give a
locally $C^2$ scalar by the construction in A0, up to the ends.
Consequently $R_*=G_*-d\psi_f$ belongs to the test class on $J'$,
with $\mathcal LR_*=\mathcal LG_*-(\square_{\mathbf g}\psi_f,0)$.
Use (W3) from the selected time in both directions, with (W6),
(W12)–(W15), to get
$$
 \mathcal E_{J'}(R_*)\le
 C_\psi\big(e+a_0^2+A_0^{-2}+\kappa_0+X_J+
                  C_\chi(e+\delta)\big)E_* . \tag{W16}
$$
In particular no band-dependent constant multiplies the forcing
fraction or the two discarded tails.

## Absorption

In (W10) split $Q_\lambda G_*=Q_\lambda d\psi_f+Q_\lambda R_*$.
The integrable kernel of $Q_\lambda$ and (W15) control the wave.
Apply the **same** $\mathfrak S$ on $J',D'$ to $R_*$, using (W16)
on that full form. There is no inversion of an output cutoff.
Use (W4) and include the short pieces. For
$$
 \epsilon_*=\kappa_0+a_0^2+A_0^{-2}+e+\delta+C_\chi(e+\delta)
$$
the cost of each observed piece is bounded by
$$
 W_{p_1}(d')E_*\big(C_{\psi,a_0,A_0,\chi}+C_\psi\epsilon_*\mathfrak S\big).
$$
Since all $D'$ have disjoint interiors in their containing halves
and overlap at most on finitely many endpoints, sum $p_1$-th
powers. Monotonicity gives $W_{p_1}(d')\le W_{p_1}(|D|)$.
After division by $W_{p_1}(|D|)E_*$ and taking the supremum,
$$
 \boxed{\displaystyle
 \mathfrak S\le C_{\psi,a_0,A_0,\chi}\kappa_0^{-1/p_1}
       +C_\psi\kappa_0^{-1/p_1}\epsilon_*\,\mathfrak S .} \tag{W17}
$$
Here the count is at most $2(1+\kappa_0^{-1})$. This proves the
coefficient test of [A4](A4.md), including the stronger $a_0^2$
in place of $a_0$. First fix the output and $\psi$. Choose
$\kappa_0$ small so $3C_\psi\kappa_0^{1/2}<1/4$ for both pairs.
Then choose $a_0^2,A_0^{-2}\le\kappa_0$ and fix $\chi$. Finally
decrease $e,\delta$ to meet (W1)'s smallness requirements, A0–A3,
$\eta_*\le a_0^2$ and
$C_\psi\kappa_0^{-1/2}(1+C_\chi)(e+\delta)<1/4$.
The coefficient is below $1/2$. Initial finiteness justifies
absorption and proves (W2). The logarithm uses the observed measure.
All comparisons use the single optical slab, with no composition
of approximate evolutions at the cut times.
