# L3-04 · Two coefficient bounds for the comparison phase

24 December 2026 · [Card](L3.md) · [Conventions](../notes/notation.md)
· [Cutoff proof](L3-01-jets.md) · [Ray proof](L3-02-rays.md)
· [Independent audit](L3-03-audit.md)

## Result on one interval

The bounds (L3.1)–(L3.3) hold. There is a distinction between the
third time derivative of the coarse height and its contribution to
the wave error. Only the former needs an extra high frequency term.
The same distinction holds for $\partial_t^2 c$ and $h\partial_t^2 c$
in the integrated error. We give precise variants below.

Use the normalized chart $y=C_pX$, renamed $(t,x)$, with
$|p|\le A_1$, $Q_p\ge q_1>0$ on the original physical slices.
Let $q=dF\in C(J,H^\infty)$ on a given smooth exact minimal graph,
$J$ closed, $0<|J|\le1$, $2/3\le\gamma\le3/4$,
$\delta=\gamma-1/2$, $E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$.
Use $dt,dx$, positive component norms and inward limits at the
two faces. The constants and smallness thresholds are uniform in
this range, the plane family, frequencies, interval lengths and
higher norms. They may depend on the given plane bounds, cutoffs,
fixed annuli and scale comparison constant. Derivative estimates
also allow constants depending on the fixed derivative order.

For dyadic $M=\mu_k$, $k\ge0$, write
$a=\mathsf S_k F$, $v=da$, $h=F-a$,
$d_l(t)=\|P_lq(t)\|_\infty$, $c_l=\sqrt{\mu_l}\,d_l$ and
$B=\|(c_l)_l\|_{\ell^2}$. Put
$$
 \Lambda=\Lambda_k=\sum_l\min(\mu_l,M)d_l,\qquad
 b_M^0=M^{-1/2}\Lambda,\qquad
 b_M^1=\mathfrak b_M=b_M^0+E M^{-\delta}B .
$$
The superscripts distinguish two coefficient norms. The null lapse
will be denoted by $b_v$. Define
$$
 A^0=\Lambda,\qquad A^1=A_M=\min(\sqrt M\,b_M^1,E M^{1-\delta}),
 \quad \mathcal J^i=\mathcal J_M^i(I)=\int_I (b_M^i)^2dt .
$$
Both choices satisfy $\sum_M\mathcal J_M^i(I)\lesssim\mathcal I(I)$.
The following estimates include the ball and any fixed number of
additional scaled spatial derivatives $M^{-1}\partial_x$ on **coarse**
terms only. Here $\partial$ denotes any spacetime coordinate derivative.
$$
 \begin{aligned}
 \|\partial^2 a\|_\infty+M^{-1}\|\partial_x\partial^2 a\|_\infty
       +M\|dh\|_\infty+M^2\|h\|_\infty
       &\lesssim\Lambda\lesssim A^1,\\
 \|\partial_t^3 a\|_\infty
       &\lesssim M A^1,\qquad
 \|\partial_t^3 a\|_\infty
       \lesssim M\Lambda+E^2 M^{2-2\delta}.
 \end{aligned}                                                   \tag{1}
$$

Fix $i=0$ or $1$, and suppress this superscript on $A,\mathcal J$.
On a closed subinterval $I\subset J$ of length $d_I>0$ take
$\lambda=2^j\ge2$, $M\le\lambda$, $P_M=1+Md_I$ with
$$
 MP_M\le C_0\lambda,\qquad D=\sqrt{M d_I\mathcal J}\le\eta_0,
 \qquad (\lambda/M)\mathcal J\le\eta_0 .
$$
Take a common interior $t_*$ with $(b_M^i(t_*))^2\le2\mathcal J/d_I$
for the chosen norm. Define $K=A(t_*)+M\mathcal J$,
$R=A+K$. For sufficiently small $\varepsilon,\eta_0$ the following
hold.

* For either choice, (L3.2) holds with these $D,K,R$. The
  positively homogeneous phase $\mathcal U$ is launched from
  $x\cdot\eta$ at $t_*$ on $\mathbf g_v$. Its future branch and
  the correction $c$ are specified below.
* For either choice, the integrated estimates on the **exact**
  graph for $\widetilde u=u+hc$ are
  $$
   \begin{aligned}
    \lambda\int_I\sup_{x,\omega}|H_q(d\widetilde u,d\widetilde u)|\,dt
       &\lesssim (\lambda/M)\mathcal J,\\
    \int_I\sup_{x,\omega}|\square_{\mathbf g}\widetilde u|\,dt
       &\lesssim D+D^2+\mathcal J .
   \end{aligned}                                                 \tag{2}
  $$
* With $i=1$ the full bound on $\partial^2 c$ in L3.C holds.
  With $i=0$ use (7) below. A uniform bound by $CMR$ for
  $\partial_t^2 c$ in this second case fails for every fixed
  admissible $\ell_0\ne0$.

An anchor for one norm need not be taken from a different argument.
If both choices are wanted on the same interval, each exceptional
set where the squared norm exceeds twice its mean has measure
strictly below $d_I/2$ or is empty. Thus a common anchor exists.
Neither case assumes a data bound for $\mathcal I$.

## The cutoff calculation and a sharp exponent

By three-dimensional Bernstein and finite overlap,
$f_l=\mu_l^{1+\gamma}\|q_l(t)\|_2$ has $\ell^2$ norm $O(E)$ and
$d_l\lesssim\mu_l^{-\delta}f_l$. Sum below and above $M$ to obtain
$\Lambda\lesssim E M^{1-\delta}$. The exact kernel for $b_M^0$
is $2^{-|l-k|/2}$ on $c_l$. Young and
$\sum_k 2^{-2\delta k}\lesssim1$ prove the two square sums.
Inverting one spatial derivative on each annulus above $M$ gives
the height tail in (1). Its time row comes from $q_{\rm t}$.
See the [cutoff proof](L3-01-jets.md) for the constant in the
height and the Fourier estimates.

The equation solved for $\partial_t q$ and the output cutoff yield
$\|\partial v\|_\infty\lesssim\Lambda$ by [L0, (2)](L0-04-result.md).
This suffices for every third derivative with a spatial derivative.
For the remaining one use the identity
$\partial_t^2q=\partial_i(A^i A^j\partial_j q)+R_{\rm eq}$
from L0, (3). The divergence costs $CM\Lambda$.
For the product of two differentiated slopes in $R_{\rm eq}$ use
bounded coefficients. For both inputs at most $M$ the cost is
$C\Lambda^2$. With just one above $M$, use
$\|\partial_x q_{>k}\|_2\lesssim E M^{-\gamma}$
and the $L^2$ output kernel to get $CE M^{1-\delta}\Lambda$.
With both above $M$ combine the same $L^2$ input bound with
$\|\partial_x q_{>k}\|_3\lesssim E M^{-\delta}$ and the $L^6$
kernel of size $CM^{5/2}$. This costs $CE^2 M^{2-2\delta}$.
For the other branch use [L0, (4)–(5)](L0-04-result.md), which
bounds the high product also by $CE M^{3/2-\delta}B$.
All additional scaled spatial derivatives can act on the output.
This proves (1).

A sharper replacement for $E M^{-\delta}B$ in $b_M^1$ is
$$
 (|\ell_0| E M^{-\delta})^{p_\gamma} B,\qquad
 p_\gamma=\frac1{1-2\delta}.                                    \tag{3}
$$
Indeed [L0 energy, (E5), (E14)](L0-02-energy.md) bounds the
spatial divergence and cubic part by $CM\Lambda$ for
$\gamma\ge2/3$. The latter uses $(3-2\gamma)/(1+\gamma)\le1$.
Keep the frequency weight on the remaining time-tilt product.
For ordered high inputs $k<n\le m$ its cost divided by $M^{3/2}$
is bounded after summation by
$$
 C|\ell_0|\sum_{k<n\le m}2^{-(m-n)/2}\mu_m^{-\delta}c_n f_m
 \lesssim |\ell_0| E
           \|(\mu_n^{-\delta}c_n)_{n>k}\|_{\ell^2}.
$$
Here $\mu_m^{-\delta}\le\mu_n^{-\delta}$. Put $x=\sqrt{M/\mu_n}$,
$z=|\ell_0| E M^{-\delta}$. The scalar inequality
$z x^{2\delta}\le x+z^{p_\gamma}$ follows by splitting at
$x=z^{p_\gamma}$. The $x$ part sums with cost $b_M^0$, proving
(3). The new term vanishes when $\ell_0=0$. For small $E$ it is
bounded by a constant times the original term. The example below
tests sharpness with a prescribed upper bound on $E$.

## Rays and the choice of coefficient

Here is a derivation in the final spatial variables, complementing
the [ray proof](L3-02-rays.md). In either case $\Lambda\lesssim A$,
$A\lesssim E M^{1-\delta}$ and $A\le\sqrt M\,b_M^i$. We have
$$
 \int_I A\le D,\qquad \int_I A^2\le M\mathcal J,\qquad
 d_I K\le\sqrt2 D+D^2,\qquad
 \|R\|_{L^2(I)}\lesssim\sqrt{M\mathcal J},\qquad
 R/M\lesssim E M^{-\delta}+\mathcal J .                         \tag{4}
$$
Use the anchor for the third inequality and
$\sqrt{d_I} M\mathcal J=D\sqrt{M\mathcal J}$ for the fourth.
If $\mathcal J=0$ then $q=0$ on $I$ and the formulas reduce to
the affine case. The packet aperture and transverse radius are
$\min(1,(\lambda d_I)^{-1/2})$ and
$\max(\lambda^{-1},\sqrt{d_I/\lambda})\lesssim_{C_0}M^{-1}$.
There is no lower bound on $d_I$.

Put $Y=d\mathcal U$, $V=H_vY$, $W=V/V^0=(1,w)$ with $w$ here
the spatial ray velocity. For $T_v=n_v^{-1}(\partial_t-\beta_v)$,
$n_v^{-2}=-H_v^{00}$ and the induced slice metric $g_v$, the
future Hamiltonian and lapse relations are
$$
 \mathcal H(t,x,\zeta)=n_v|\zeta|_{g_v^{-1}}-\beta_v\cdot\zeta,\quad
 Y_0=-\mathcal H(t,x,Y_{\rm sp}),\quad
 V^0=|Y_{\rm sp}|_{g_v^{-1}}/n_v .
$$
In particular $n_v=1+O(E)$, $\beta_v=O(E)$. Hamilton's equations
$\dot x=\mathcal H_\zeta$, $\dot\zeta=-\mathcal H_x$ start at
$(x_*,\eta)$, $1/2\le|\eta|\le2$. Since
$|\mathcal H_x|\lesssim A|\zeta|$, (4) gives
$|\zeta-\eta|\lesssim D$ in both directions. While the position
map is invertible, transport $x_*\cdot\eta$. Homogeneity implies
$\frac d{dt}(\zeta\cdot\delta x)=0$ for variations of $x_*$.
Thus $Y_{\rm sp}=\zeta$ and $w=\mathcal H_\zeta$.
On the unit sphere $u=\mathcal U|_{\mathbb S^2}$,
$V=L'_v$, $b_v^{-1}=-T_v(u)=|Y_{\rm sp}|_{g_v^{-1}}=1+O(E+D)$,
$L_v=b_vV=T_v+N_v$ with $N_v$ the normalized spatial gradient.

For $S=(\mathbf D^v)^2\mathcal U$, $S(V,\cdot)=0$, and in the
curvature convention of the project
$$
 \partial_\mu Y_\nu=S_{\mu\nu}+\mathbf\Gamma^\rho_{v,\mu\nu}Y_\rho,
 \qquad
 \mathbf D^v_V S=-S H_v S-\mathbf R_v(\cdot,V,\cdot,V).
                                                                    \tag{5}
$$
The covector commutator on $Y_\nu$ contributes
$-V^\rho(\mathbf R_v)^\sigma{}_{\nu\rho\mu}Y_\sigma$.
The graph formulas $\mathbf\Gamma_v=U_v\otimes\partial^2a$,
$\Theta_v=a_v\partial^2a$ and Gauss bound $\mathbf\Gamma_v$ by
$CA$ and $\mathbf R_v$ by $CA^2$, also with scaled spatial
derivatives. In particular
$\mathbf{Ric}_v(V,V)=(\operatorname{tr}_{\mathbf g_v}\Theta_v)
\Theta_v(V,V)-H_v(\Theta_v(V,\cdot),\Theta_v(V,\cdot))$.
The coarse graph need not be minimal.

Write $\mathcal C=(\ell+v)(V)$. At launch the spatial entries are
$S_{ij}=-\mathcal C\partial_{ij}a$, the other entries determined
by $S(V,\cdot)=0$. After dividing (5) by $V^0\simeq1$,
$$
 |S|\le C K+C\int_{\text{ray}}(A|S|+|S|^2)\,dt
$$
on the unoriented segment. The bound $2CK$ improves to $3CK/2$
for small $D$ by (4), with $K=0$ covered by the affine case.
Consequently $|\partial_x w|\lesssim R$. The position Jacobian
differs from identity by at most $\exp(C\int_I R)-1<1/2$.
Subtracting the identity therefore leaves a strict contraction
in the inversion equation on $\mathbb R^3$. At fixed cutoff the
Hamiltonian has uniformly bounded derivatives on the momentum
annulus, and the speed is bounded. The Jacobian varies uniformly
continuously there in time. The strict margin thus excludes a
first loss of the global inverse, through both faces.

For mixed derivatives let $[\,\cdot\,]_l$ denote the supremum
through total order $l$ in $M^{-1}\partial_x,P_M^{-1}\partial_\eta$
at fixed $t$, on the indicated annulus. For label rows
$Z=\partial_\eta\mathcal U$, $\mathcal Z_{ij}=\partial_{x^j}Z_i$,
$\mathcal L=\partial_t+w\cdot\partial_x$,
$$
 \mathcal L Z=0,\quad
 \mathcal L\mathcal Z=-\mathcal Z\partial_x w,\qquad
 \mathcal Z(t_*)=I_3 .
$$
This yields order zero in
$$
 [S]_l\lesssim_l K,\quad [\mathcal Z-I_3]_l\lesssim_l D+D^2,
 \qquad [\partial_x W]_l\lesssim_l R.                           \tag{6}
$$
At positive order $l$ first bound order $l$ products of scaled
derivatives on $Y_{\rm sp}$. If a label derivative occurs, remove
one to use $\mathcal Z$ at order $l-1$, at cost $C_l/P_M$.
Otherwise use (5) at order $l-1$ at cost $C_l R/M$.
Composition gives the same bounds for $Y_0,V,W,\mathcal C$.
In a commutator with transport on a field $G$, one factor is
$M$ times a positive-order scaled derivative of $w$. It costs
$C_l(R+M/P_M)$, and the derivative on $G$ has order between
one and $l$. This coefficient has bounded integral by (4) and
$Md_I/P_M\le1$.

In the equation for the order $l$ components of $S$ the same
linear rate applies. The lower order source costs
$C_l((R+M/P_M)K+A^2)$ by (5) and the initial components cost
$C_l A(t_*)$ by the launch identities. Gronwall gives the first
bound in (6), then (5) gives the third. Commuting the equation
for $\mathcal Z-I_3$ uses the same rate with zero initial derivatives
and source $C_l(R+(R+M/P_M)(D+D^2))$. This gives the second bound
and closes induction. In particular no third time derivative of $a$
entered (6).

## The correction and the exceptional time component

Because $Y_{\rm sp}=\mathcal Z^T\eta$ and
$\partial_\eta Y_0=-\mathcal Z w$, (6) controls the unscaled
first label derivatives of $Y,V,W,\mathcal C$ in every $[\,\cdot\,]_l$.
The velocity on the sphere obeys
$\|w-\omega\|_{L^\infty_x C^1_\omega}\lesssim E+D+D^2$
by the formula $\mathcal H_\zeta$.
Since $1-(\ell+v)(U_v)=a_v^2$, the Hessian in $\mathbf g_v$ of
$\ell\cdot y+a$ equals $a_v^2\partial^2a$. Hence
$$
 \begin{aligned}
 d\mathcal C&=S(U_v,\cdot)+a_v^2\partial^2a(V,\cdot),\\
 [d\mathcal C]_l&\lesssim_l R,\qquad
 [\partial_\eta d\mathcal C]_l\lesssim_l P_M K+A,\\
 [\partial_{\alpha\beta}\mathcal C
    -{\bf1}_{\alpha=\beta=0}\,a_v^2 V^0\partial_t^3 a]_l
       &\lesssim_l M R .
 \end{aligned}                                                   \tag{7}
$$
For the second line, only $S,V$ in the first line use labels and
$P_M K/M=K/M+d_I K\lesssim E M^{-\delta}+\mathcal J+D+D^2$.
The estimate $P_M R$ instead would require controlling $d_I A(t)$
on each slice. For the last line use (5) and a scaled spatial
derivative at one higher order to get
$[\partial_t S]_l\lesssim_l MK+R^2$.
A derivative on the coefficients or on $V$ costs $C_l R$,
and $R^2\lesssim MR$ by (4). All remaining third derivatives
have a spatial index, so (1) applies.
Thus $[\partial^2\mathcal C]_l\lesssim_l M R$ for $i=1$ and
$[\partial^2\mathcal C]_l\lesssim_l MR+ C_l E^2 M^{2-2\delta}$
for $i=0$. In either case, on the sphere,
$c=\mathcal C|_{\mathbb S^2}$ satisfies
$\|d(hc)\|_{L^\infty_x C^1_\omega}\lesssim\Lambda/M$
by (1), (4) and (7).

## Signed defects and the factor of height

Let $\mathcal E_s$ be the tangent map at slope $s$ and $Z_{\rm ht}$
the ambient unit vertical of [L0 geometry, (G1)](L0-01-geometry.md).
On $|\eta|=1$ the ambient vector $\mathcal E_v V$ is null.
Its pairing with the exact upward normal is $-a_q Vh$ because
$\mathcal E_v V=\mathcal E_q V-Z_{\rm ht}Vh$.
Its metric dual on the exact graph is $du+c\,dh$.
Thus the squared length of the tangent projection is
$-a_q^2(Vh)^2$. Adding the remaining term gives
$$
 \begin{aligned}
 H_q(d\widetilde u,d\widetilde u)
    &=-a_q^2(Vh)^2+2h H_q(du+c\,dh,dc)+h^2 H_q(dc,dc),\\
 \square_{\mathbf g}\widetilde u
    &=H_q^{\alpha\beta}
      (S_{\alpha\beta}+2\partial_\alpha c\,\partial_\beta h
                           +h\partial_{\alpha\beta} c).
 \end{aligned}                                                   \tag{8}
$$
Indeed $\partial^2 u=S+c\partial^2a$ by (5).
The exact coordinates are harmonic and
$cH_q^{\alpha\beta}\partial_{\alpha\beta}(a+h)=0$.
Neither identity requires harmonicity for $\mathbf g_v$.

To estimate (8), keep all rough scalar factors $H_q^{\alpha\beta}$,
$a_q,h,dh$ outside the scaled derivative norms and take their
ordinary $L^\infty_x$ sizes. On each coarse direction-dependent
factor take $[\,\cdot\,]_l$ on an annulus, restricting afterward
to the sphere. Sum the products of these sizes. Since
$\Lambda\lesssim A$, $A/M\lesssim E$, $R/M\lesssim E+\mathcal J$,
the two costs in this order are bounded by
$$
 C_l\frac{A^2+AR}{M^2},\qquad
 C_l\left(K+\frac{AR}{M}+E^2 M^{-2\delta}A\right).              \tag{9}
$$
In the last term we used
$\|h\|_\infty E^2 M^{2-2\delta}\lesssim E^2 M^{-2\delta}A$.
This is why (2) holds also for $i=0$. Integrate by (4), using
$\int_I AR\lesssim M\mathcal J$ and $\int_I A\le D$.
The first expression costs $C_l(\lambda/M)\mathcal J$ after
multiplication by $\lambda$. The second costs
$C_l(D+D^2+\mathcal J)$. These estimates are on coefficients,
before any integration in frequency.

### Signs and derivatives in actual frequency

For $\epsilon=\pm1$ put $U_\epsilon=\epsilon\mathcal U(t,x,\epsilon\xi)$,
$C_\epsilon=\epsilon\mathcal C(t,x,\epsilon\xi)$,
$\Phi_\epsilon=U_\epsilon+h C_\epsilon$. At
$\omega=\epsilon\xi/|\xi|$ the two defects acquire the factors
$|\xi|^2$ and $\epsilon|\xi|$. Both signs have spatial value
$x\cdot\xi$ for $U_\epsilon$ at $t_*$. The correction may change
that value for $\Phi_\epsilon$. At $q=0$ one has
$\Phi_\epsilon=x\cdot\xi-\epsilon(t-t_*)|\xi|$ and
$\mathcal C=\ell(|\eta|,\eta)$. For $F=f(x\cdot\omega_0-t)$ the
cutoff keeps the profile form. Writing $z=x\cdot\omega_0-t$,
$V_*=m^{-1}dz$, one gets $u=z+t_*$,
$V=V_*/(1+\ell(V_*)a'(z))$ in direction $\omega_0$. Thus
$\widetilde u$ is a function of $z$ and both defects vanish.
This is a sign check on a local model with infinite transverse volume.

On $|\xi|\simeq\lambda$ set $m_*=\lambda/P_M$.
All the coarse symbol bounds above convert to derivatives in
$M^{-1}\partial_x,m_*\partial_\xi$ for the degree-one fields
divided by $\lambda$. Indeed at $\eta=\epsilon\xi/\lambda$ the
second operator becomes $\epsilon P_M^{-1}\partial_\eta$.
Positive homogeneity allows any fixed compact annulus away from zero.
The first unscaled frequency derivative of a degree-one field
uses the corresponding unscaled first label derivative.
In particular in these scaled seminorms, at every fixed order,
$$
 \partial_\xi\partial_x U_\epsilon-I_3=O(D+D^2),\quad
 \partial_\xi C_\epsilon=O(1),\qquad
 \lambda^{-1}(dU_\epsilon-(-\epsilon|\xi|,\xi))=O(E+D+D^2).
                                                                    \tag{10}
$$
The two signs in the mixed matrix multiply to $+1$.
Since $M\le C_0m_*$ this includes $M\partial_\xi$.
The mixed matrix for the full phase has a pointwise error
$O(E+D+D^2)$ by differentiating $h C_\epsilon$ once in space.
No control of arbitrarily many scaled spatial derivatives of
$h$ is used. The size of $\lambda h$ need not be small.

## Exact test for the exceptional derivative

Fix an admissible plane with $\kappa=\ell_0\ne0$.
Prescribe any sufficiently small upper bound $e>0$ on $E$.
At $t_*=0$ take
$$
 F=0,\quad q_{\rm t}=f=d\,\psi(Mx)\cos(\lambda_h x^1),\qquad
 d=\tau M^{3/2} {\lambda_h}^{-1-\gamma},\qquad \lambda_h\ge 8M ,
$$
where $\tau$ is a sufficiently small fixed multiple of $e$.
Use a real Schwartz function $\psi$ with $\psi(0)=1$ and
nonnegative even smooth Fourier transform supported in
$|\xi|<1/8$. By [L0, (E15)–(E17)](L0-02-energy.md) the series
solution is smooth and exact on $|t|\le c_*/\lambda_h$ with
$0<c_*<(\log 2)/2$, $E\le e$, $Q\ge Q_p/2$ after reducing $\tau$
by the fixed factor. On the central slice $\Lambda\simeq Md$,
$B\simeq\sqrt{\lambda_h}\,d$, $v=0$ and
$$
 \partial_t^3a(0,x)=\kappa d^2
 \big[2\lambda_h^2\psi^2+M^2(|\partial_x\psi|^2-\psi\Delta_x\psi)\big]\!(Mx).
                                                                    \tag{11}
$$
In particular its absolute value at $x=0$ is at least
$2|\kappa|d^2 {\lambda_h}^2$. This uses the mean of two opposite
modulations in the differentiated time row.

Choose $\lambda$ a fixed dyadic multiple of $M$, at least $2$
and large enough for the given $C_0$. At each fixed $M,\lambda_h,\tau$
shrink $I=J$ symmetrically about zero. By continuity of the
block norms on this smooth solution, $B$ and $\Lambda$ stay
within a factor $5/4$ of their positive central values in both
directions. Thus zero is a permissible anchor for either norm,
both budgets are met and $M\mathcal J^0\le\Lambda(0)$ can be
imposed. No lower bound on the length is used.

On the central slice $\partial^2 a$ has only a $00$ component,
$\partial_t^2 a=\mathsf S_k(\ell_{\rm sp}\cdot\partial_x(f^2))$
by the solved time row. Its size is $O(Md^2)$.
The coarse curvature vanishes there by Gauss and $S$ is zero
on the entire slice. Hence $\partial_t S=0$ by (5).
In (7) one has $a_v^2=Q_p^{-1}$ and $V=(1,\omega)$ there.
Differentiating the first line gives
$$
 \partial_t^2 c(0,x,\omega)=Q_p^{-1}
   \big(\partial_t^3 a+\omega\cdot\partial_x\partial_t^2 a\big)(0,x)
           +O(M^2 d^4).                                        \tag{12}
$$
The mixed term is $O(M^2d^2)$ by output Bernstein. The error
uses $|\partial_t a_v|+|\partial_t V|\lesssim Md^2$ from (5).
For $\lambda_h/M$ large enough depending on the plane, (12) at the origin
therefore has size at least $c_p|\kappa|d^2\lambda_h^2$, uniformly in $\omega$.
Its ratio to $M(\Lambda(0)+K^0)$, where $K^0$ is the anchor
constant for $i=0$, grows at least as
$c_p|\kappa|\tau M^{-1/2}{\lambda_h}^{1-\gamma}$. Taking $\lambda_h\to\infty$
even at $M=1$ refutes the pure pointwise bound.

For sharpness of (3), suppose a uniform bound on $E\le e$ has
the form
$$
 \|\partial_t^3a\|_\infty\le C M^{3/2}
                       (b_M^0+g(e,M)B).
$$
At zero divide by $M^{3/2}B$. Equation (11) gives
$c|\kappa|\tau {\lambda_h}^{-\delta}\le C'((M/\lambda_h)^{1/2}+g(e,M))$.
Choose dyadic $\lambda_h$ comparable within a factor two to
$$
 T_0\left(\frac{\sqrt M}{|\kappa|\tau}\right)^{1/(1-\gamma)} .
$$
With $T_0$ fixed sufficiently large in terms of the constants,
the first term on the right is at most half the left side since
$1/2-\delta=1-\gamma$. It follows that
$g(e,M)\gtrsim (|\kappa|e M^{-\delta})^{p_\gamma}$.
This is optimality for an additive multiple of the full $B$
uniform over that class. The test does not force that term into
(2) or exclude finer frequency weights.

## First missing implication

At a fixed time and sign put
$$
 T_\epsilon[\sigma]f(x)=(2\pi)^{-3/2}\int
         e^{\mathrm i\Phi_\epsilon(x,\xi)}\sigma(x,\xi)f(\xi)\,d\xi .
$$
For smooth annular amplitudes the next test is
$\|T_\epsilon[\sigma]\|_{L^2_\xi\to L^2_x}
\stackrel{?}{\lesssim}[\sigma]_{15}$, now with derivatives
$M^{-1}\partial_x,M\partial_\xi$ in the amplitude. In particular
(9) gives only the coefficient costs for applying this estimate
to the two wave errors. Initialization requires a separate comparison
of the paired kernels at each time. No spacetime gain, Cauchy
construction or comparison of rough solutions follows here.

## Read-only starting points

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L3.md) | A–C | 58AE306DDD2A |
| [Conventions](../notes/notation.md) | Plane chart, frames and spatial blocks | F19C3033D2F3 |
| [L0 geometry](L0-01-geometry.md) | (G1)–(G5) | C4F7A45D3F07 |
| [L0 energy](L0-02-energy.md) | (E3)–(E6), (E14)–(E17) | 69B891CCC577 |
| [L0 result](L0-04-result.md) | (1)–(5) | D3AA92EC7352 |
| [Parent optics](../../tex/optics.tex) | opt:cutoffs, opt:riccati, opt:foot, opt:mixed, opt:cdiff, opt:symbol, opt:defect, opt:opnorm | E42C6EC3A7F5 |
| [Correction](../../tms-2d/tex/error.tex) | eq:dercorrection, eq:twoc, eq:angularfirst | 23BAFCF6E995 |
