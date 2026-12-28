# L3-03 · Independent review of the coarse graph and optical phase

24 December 2026 · [Card](L3.md) · [Conventions](../notes/notation.md)

## Verdicts

| Question | Verdict and checked locators |
|---|---|
| (L3.1) and square sum | Supported, including the ball and both endpoints, by [jets](L3-01-jets.md) (J1), (J3)–(J10), (J14) and [result](L3-04-result.md) (1). |
| Sharper correction | Supported and sharp for an additive multiple of $B$ uniform on $E\le e$, by jets (J2), (J11)–(J13) and result (3), (11). The weighted variant (J15) holds through $\nu_-=\delta$. |
| (L3.2) | Supported with either coefficient norm by [rays](L3-02-rays.md) (R1)–(R11) and result (4)–(6). The estimates use the anchor condition for the selected norm. |
| Differentiation of $c$ | Supported as stated in L3.C by rays (R12)–(R13). With $A^0=\Lambda$ the unmodified pointwise bound for $\partial_t^2 c$ is false at each fixed nonzero time tilt, by result (7), (11)–(12) and the test below. |
| (L3.3) and scaled symbols | Supported with either coefficient norm by rays (R14)–(R18) and result (2), (7)–(10), keeping the exact high factors outside scaled spatial differentiation. |
| Operators | The absolute bounds in rays (R19)–(R20) and affine inverse hold. The uniform fixed-time estimate (R21) is unresolved here. |

## Independent calculation

I derived the estimates and the tilt test from the card and L0 before
reading the L3 proofs. Use the slice-preserving chart $y=C_p X$,
renamed $(t,x)$, with $|p|\le A_1$, $Q_p\ge q_1>0$. Assume a smooth
exact minimal graph, $q=dF\in C(J,H^\infty(\mathbb R^3))$,
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$, $J$ closed,
$0<|J|\le1$, $2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$.
Use $dt,dx$, positive component norms, spatial cutoffs and both time
faces. Constants and smallness are uniform over these parameters,
frequency levels and higher norms. They may depend on the plane bounds,
cutoff, the fixed $C_0$ of the card and derivative orders. The sharpness
test fixes a plane, profile and proposed inequality constant.

### Cutoff and the price of time tilt

For $M=\mu_k\ge1$ write $d_m=\|q_m(t)\|_\infty$,
$f_m=\mu_m^{1+\gamma}\|q_m(t)\|_2$,
$\Lambda=\sum_m\min(\mu_m,M)d_m$, $a=\mathsf S_k F$, $v=da$,
$h=F-a$. The height has at most linear spatial growth. Inverting the
spatial gradient on each annulus $m>k$ gives
$\|P_m F\|_\infty\lesssim\mu_m^{-1}d_m$. The series sums uniformly
to $h$ by distributional telescoping and removes the constant.
Since $\partial_t F=q_{\rm t}$, both parts of $dh$ are slope tails.
Thus
$$
 M^2\|h\|_\infty+M\|dh\|_\infty+
 \|\partial v\|_\infty+M^{-1}\|\partial_x\partial v\|_\infty
 \lesssim \Lambda\lesssim EM^{1-\delta}.                       \tag{R1}
$$
Here [L0-04, (2)](L0-04-result.md) gives the time row. The last
bound sums $d_m\lesssim\mu_m^{-\delta}f_m$ with
$\|f\|_{\ell^2}\lesssim E$. Every further scaled spatial derivative
on the cutoff follows by output Bernstein.

For $\partial_t^2 v$ the divergence in L0-04, (3), costs $CM\Lambda$.
In $L^2(W_M(y-\cdot)\,dx)$, where
$W_M(x)=CM^3(1+M|x|)^{-6}$ majorizes the absolute cutoff kernel,
the differentiated inputs together cost at most
$$
 C\Lambda+CM^{3/2}\sum_{m>k}\mu_m^{-\gamma}f_m
 \lesssim EM^{1-\delta}.
$$
By Cauchy–Schwarz the quadratic remainder costs $CE^2M^{2-2\delta}$.
This also checks the alternative $L^2,L^3,L^6$ calculation in
(J9), where $5/2-\gamma-\delta=2-2\delta$.
This proves the second cap. The first follows directly from L0-04, (5).
Both arguments include $k=0$. Young's inequality on
$\Lambda/\sqrt M=\sum_m2^{-|m-k|/2}c_m$ and the summable series
$\sum_k2^{-2k\delta}$ give $\sum_M\mathcal J_M(I)\lesssim\mathcal I(I)$
after time integration. Distinct peaks of different blocks cause no
loss in this order. For comparison, disjoint time bumps of unit
height on $n$ blocks have pointwise sequence norm at most one and
sequence norm of the suprema $\sqrt n$.

For the sharper estimate let $E\le e\le\varepsilon$,
$\kappa=\ell_0$, $\alpha=|\kappa|eM^{-\delta}$ and
$\theta=1/(1-2\delta)$. The spatial tilt in L0-04, (3), is
$\partial_i[q_{\rm t}(\ell_i\operatorname{tr}W-\ell_jW_{ij})]$,
$W_{ij}=\partial_{ij}F$, so costs $CM\Lambda$. The cubic term costs
$Ce^2\Lambda M^{(3-2\gamma)/(1+\gamma)}\lesssim e^2M\Lambda$
by [L0-02, proof of (E14)](L0-02-energy.md), with equality of
the powers at $\gamma=2/3$. For the remaining time tilt put
$s=\alpha^{-1/(1-\gamma)}$ if $\alpha>0$. The low pair costs
$C|\kappa|\Lambda^2$. Order the other differentiated inputs $n\le m$
and put $m$ in $L^2$, the output kernel in $L^2$ and $n$ in $L^\infty$.
For $M<\mu_m\le Ms$ use
$\sum_{n\le m}\mu_n d_n\le (\mu_m/M)\Lambda$.
For $\mu_m>Ms$ use the convolution in L0-04, (4).
The respective bounds, including both orders, are
$$
 C M\Lambda\alpha s^{1-\gamma}=CM\Lambda,\qquad
 C M^{3/2}B\alpha s^{-\delta}=CM^{3/2}B\alpha^\theta .         \tag{R2}
$$
If $\alpha=0$ this tilt term vanishes. The replacement by
$\alpha^\theta B$ thus works, including $e=E$, and retains square
summability since $\delta\theta\ge1/4$.

Two additional sums in the cutoff proof admit direct tests.
In (J5) the Fourier $L^1$ price of a weighted tail block before
multiplication by $M^\delta$ is at most
$C\mu_l^{3/2}\|q_l\|_2=C\mu_l^{-\delta}f_l$. Thus Young applies
to the second line, whereas the first majorant squared and summed
in $k$ costs $\sum_l l f_l^2$ by finite counting of $0\le k<l$.
In (J15) the first kernel loses $\nu_+$ or $\nu_-$ from the
exponent $1/2$. For the second term interchange the nonnegative
sums. The factor left on $w_n^2 c_n^2$ is bounded by
$C_w^2\mu_n^{-2\delta}\sum_{k<n}2^{2\delta(n-k)}=O(C_w^2)$.
This calculation includes equality $\nu_-=\delta$.

### Ray flow and scaled derivatives

Use either the pair $(\mathfrak b,A)=(\mathfrak b_M,A_M)$ in L3.A
or $(\mathfrak b,A)=(b^0_M,A^0)=(\Lambda/\sqrt M,\Lambda)$, and form
$\mathcal J=\int_I\mathfrak b^2$, $D=\sqrt{Md_I\mathcal J}$,
$K=A(t_*)+M\mathcal J$, $R=A+K$ from that same pair. Take $I\subset J$
closed, $d_I=|I|>0$, $P=1+Md_I$, $\lambda=2^j\ge2$, $M\le\lambda$,
$MP\le C_0\lambda$, $D,\lambda\mathcal J/M\le\eta_0$ sufficiently
small. The interior anchor $\mathfrak b(t_*)^2\le2\mathcal J/d_I$
exists by continuity, also for zero mass. In both cases
$$
 \Lambda\lesssim A,\quad \int_I A\le D,\quad
 d_I K\le\sqrt2 D+D^2,\quad \int_I R^2\lesssim M\mathcal J,\quad
 R/M\lesssim EM^{-\delta}+\mathcal J .                        \tag{R3}
$$
If both choices are required, the exceptional set for either
squared norm has measure strictly less than $d_I/2$. Indeed
on a set of positive measure above twice the mean its integral
strictly exceeds twice the mean times the measure of that set.
The complement of their union therefore contains an interior point.

Write $z=\partial_x\mathcal U$ and $|z|_g^2=g_v^{ij}z_i z_j$
with the inverse **slice** metric. Then
$$
 -\mathcal U_t=\mathcal H=n_v|z|_g-\beta_{\rm sh,v}\cdot z,\quad
 V^0=|z|_g/n_v,\quad W=(1,\mathcal H_z),\quad
 \mathcal H_z=n_v g_v^{-1}z/|z|_g-\beta_{\rm sh,v}.
$$
The Hamiltonian trajectories start at $(y_*,\eta)$,
$1/2\le|\eta|\le2$, at $t_*$. Along them
$|\dot z|\lesssim A|z|$, so $|z-\eta|\lesssim D$ in both directions.
Homogeneity makes $\mathcal U$ constant along a ray. While the
spatial inverse exists, $S=(\mathbf D^v)^2\mathcal U$ has
$S(V,\cdot)=0$ and $S_{ij}(t_*)=-(\ell+v)(V)\partial_{ij}a(t_*)$.
Commuting the two covariant derivatives on $d\mathcal U$ gives
$$
 (\mathbf D^v_V S)_{\alpha\beta}
 =-(S H_v S)_{\alpha\beta}-\mathbf R^v_{\alpha V\beta V},\qquad
 \mathbf{Ric}_v(V,V)
 =(\operatorname{tr}_{H_v}\Theta_v)\Theta_v(V,V)
    -H_v(\Theta_v(V,\cdot),\Theta_v(V,\cdot)).                 \tag{R4}
$$
Here $\Theta_v=a_v\partial v$. The curvature is $O(A^2)$ by Gauss
even when the trace is nonzero. The coordinate transport gives
$|S|\lesssim A(t_*)+\int_I(A^2+A|S|+|S|^2)$ on the portion reached.
Taking a sufficiently large fixed bootstrap constant times $K$,
(R3) improves it strictly for small $\eta_0$. For $K=0$ the zero
solution follows by uniqueness. Thus $|\partial_x z|+|\partial_x W|
\lesssim R$. The spatial derivative of the ray map differs from
$I_3$ by $O(D+D^2)$ by the variational equation. This closes
continuation uniformly in $y_*,\eta$ since the Hamiltonian equations
have bounded derivatives on the reached annulus for each smooth
graph. The displacement has Lipschitz constant below one, giving
global inversion by contraction on every slice. Differentiating
the Hamilton–Jacobi equation in $\eta$ transports $\partial_\eta
\mathcal U$ from $y_*$, hence $\mathcal Z$ is the derivative of the
inverse map up to index order. On the sphere $V=L'_v$,
$b_v=|z|_g^{-1}$, $L_v=b_vV=T_v+N_v=n_v^{-1}W$. We have
$n_v=1+O(E)$ and $b_v=1+O(E+D)$. Coarea on the slices gives
$dV_{\mathbf g_v}=n_v b_v\,dt\,du\,d\mu_{\gamma_v}$.

For products $\mathcal D^l$ of $M^{-1}\partial_x,P^{-1}\partial_\eta$,
the order $l-1$ estimates of $\partial_x z,\mathcal Z$ bound
$\mathcal D^l z$, $l\ge1$, by $C_l(R/M+1/P)$. All scaled positive
orders of $W$ through $l$ have this same bound. In commuting the
coordinate transport of $S$ and then that of $\mathcal Z-I_3$,
each commutator term has the form
$(\mathcal D^iW)\partial_x\mathcal D^{l-i}$, $1\le i\le l$.
For $i=1$ this acts at the same total order. Sum over all words
of length $l$ and include $C_l(R+M/P)$ in the Gronwall coefficient,
which is integrable since $Md_I/P\le1$. For $i>1$ use lower orders
with the same coefficient. The differentiated Gauss term
costs $C_l A^2$ and the initial scaled Hessian costs $C_l A(t_*)$.
Gronwall gives $|\mathcal D^l S|\lesssim_l K$, then
$|\mathcal D^l\partial_x W|+|\mathcal D^l\partial_x z|\lesssim_l R$.
The source in the equation for $\mathcal Z-I_3$ now costs $C_l R$
apart from the commutators. The initial difference vanishes,
so $|\mathcal D^l(\mathcal Z-I_3)|\lesssim_l D+D^2$ by induction.
This argument needs no smallness depending on $l$ after the
undifferentiated continuation.

I also checked the induction in initial variables in the ray proof.
Its convention $\mathcal Z_{ij}=\partial_{\eta_i}z_j$ makes the
source in (R8) there $\mathcal H_{zz}\mathcal Z^T$ along a ray,
where $z$ in this audit denotes the momentum. The inverse change
of variables costs $M\|\mathcal Z\|\|\partial_\eta\mathcal X\|/P
\lesssim Md_I/P$ for the position term. The same holds after
scaled initial derivatives by (R9) there. For the time derivative
of $W$, use $\partial_\alpha V=H_v S_{\alpha\cdot}
-U_v(\partial_\alpha v)(V)$ and $V^0\simeq1$.

### Projection, correction and the two defects

For $c=(\ell+v)(V)$ on the homogeneous annulus, use
$1-(\ell+v)(U_v)=a_v^2$, obtained by splitting the unit vertical
vector into its tangent and normal parts. Metric compatibility gives
$$
 \partial_\alpha c
 =a_v^2(\partial_\alpha v_\beta)V^\beta+S_{\alpha\beta}U_v^\beta .
                                                                    \tag{R5}
$$
Consequently $|\mathcal D^l dc|\lesssim_l R$. Since
$\partial_\eta z$ is $\mathcal Z$ up to transpose,
$|\mathcal D^l\partial_\eta c|\lesssim_l1$ and
$|\mathcal D^l\partial_\eta dc|\lesssim_l A+PK$. The last term
is allowed since $PK/M=K/M+d_I K\lesssim1$. Thus (R1) gives
$\|d(hc)\|_{L^\infty_x C^1_\omega}\lesssim\Lambda/M$.
For a second derivative, (R4) and the first scaled spatial estimate
bound $|\mathcal D^l\partial_t S|\lesssim_l MK+R^2$. All other
products obtained by differentiating (R5) cost $C_l MR$ except
possibly $a_v^2 V^0\partial_t^2v_0$. This costs $C_l MA_M$ in the
card regime and $C_l(M\Lambda+E^2M^{2-2\delta})$ using the
divergence and the quadratic remainder separately.

Let $\mathcal E_v Y=(C_p^{-1}Y,(\ell+v)(Y))$ be the ambient tangent
map. On the sphere, $\mathcal E_v V$ is null and its inner products
with the exact tangent columns give $du+c\,dh$. Its normal component
is $-a_q dh(V)$. Thus before adding $h\,dc$,
$$
 H_q(du+c\,dh)=V-dh(V)U_q,\qquad
 H_q(du+c\,dh,du+c\,dh)=-a_q^2 dh(V)^2.
$$
The first identity uses $H_q$ as a map from covectors to vectors.
For $\widetilde u=u+hc$, using $\square_{\mathbf g}=H_q^{\alpha\beta}
\partial_{\alpha\beta}$ and $H_q^{\alpha\beta}\partial_{\alpha\beta}F=0$
only on the exact graph gives
$$
 \begin{aligned}
 H_q(d\widetilde u,d\widetilde u)
 &=-a_q^2 dh(V)^2+2h\,dc(V-dh(V)U_q)+h^2H_q(dc,dc),\\
 \square_{\mathbf g}\widetilde u
 &=H_q^{\alpha\beta} S_{\alpha\beta}
   +2H_q(dh,dc)+hH_q^{\alpha\beta}\partial_{\alpha\beta}c .
 \end{aligned}                                                       \tag{R6}
$$
Indeed $S=\partial^2u-c\partial^2a$. The pointwise costs in order
are $C AR/M^2$ and $C(K+AR/M+E^2M^{-2\delta}A)$. The last summand
is needed here only for the separate quadratic remainder, since
$\|h\|_\infty E^2M^{2-2\delta}\lesssim E^2M^{-2\delta}A$.
Integrating by (R3) gives $\lambda\mathcal J/M$ for the first
after multiplying by $\lambda$, and $D+D^2+\mathcal J$ for the
second, up to constants. This argument applies also to every fixed
number of scaled label derivatives.

For $\epsilon=\pm1$, $\lambda/2\le|\xi|\le2\lambda$, the phase
is $\Phi_\epsilon=\epsilon\lambda(\mathcal U+hc)(t,x,\epsilon\xi/\lambda)$.
It has anchor value $x\cdot\xi+\epsilon\lambda h c$ there.
Each $(\lambda/P)\partial_\xi$ acts inside as
$\epsilon P^{-1}\partial_\eta$. The quadratic and linear defects
acquire factors $\lambda^2$ and $\epsilon\lambda$, respectively.
One unscaled $\partial_\xi$ cancels the exterior factor
$\epsilon\lambda$, giving $\mathcal Z$ as the uncorrected
mixed matrix. The correction changes it by $O(\Lambda/M)$.
Both mixed maps have global inverses by contraction, extending
$\partial_x\Phi_\epsilon$ by zero at zero frequency and splitting
any segment through zero there. For the coarse fields the scaled
seminorms with $M\partial_\xi$ follow from $MP/\lambda\le C_0$.
With aperture $\vartheta=\min(1,(\lambda d_I)^{-1/2})$,
$MP\le C_0\lambda$ gives $P\vartheta\lesssim_{C_0}1$ and
$M/(\lambda\vartheta)\lesssim_{C_0}1$. These scaled spatial
estimates apply to the coarse factors. They do not bound repeated
$M^{-1}\partial_x$ derivatives of the exact high tail.

At $q=0$ all defects vanish even if the physical plane has shift.
For the algebraic parallel test $F=f(\sigma)$,
$\sigma=x\cdot\omega-t$, put $Z=m^{-1}d\sigma$, $a=g_*(\sigma)$,
$b_*=1+\ell(Z)g_*'$. Then $\mathbf g_v Z=b_* d\sigma$,
$u=\sigma+t_*$, $V=Z/b_*$, $c=\ell(Z)/b_*$ for small slope.
The exact metric has the same identity with $f'$ in place of
$g_*'$. Hence $F$ solves the exact trace equation, and
$\widetilde u$ is a function of $\sigma$ with both defects zero.
This is a pointwise check outside the global $H^\infty$ slope class.

### Exact concentration test

Fix any admissible $\kappa=\ell_0\ne0$ and choose $\psi$ as in
[L0-02, (E17)](L0-02-energy.md), with $\psi(0)=1$.
Let $r\ge8$, $M=2^k\ge1$, $0<e\le\varepsilon$ and prescribe
$$
 F(0)=0,\qquad q_{\rm t}(0,x)=w(x)=d\,\psi(Mx)\cos(Mr x^1),
 \qquad d=c_* e M^{-\delta}r^{-1-\gamma}.
$$
The Fourier support lies in two balls of radius $M/8$ about
$\pm Mr(1,0,0)$. The trace norm is comparable to $c_*e$ by
Plancherel. For a fixed sufficiently small $c_*>0$, (E15) yields
global-in-space smooth exact graphs with $E\le e$, $E\simeq e$,
$Q\ge Q_p/2$ on a symmetric interval of length comparable to
$(Mr)^{-1}$. Either half is also admissible. Thus there is no
boundary cutoff or domain of dependence assumption. At zero
$\Lambda\simeq Md$, $B\simeq\sqrt{Mr}\,d$ by finite overlap, and
$v=0$ there. Equations (E16)–(E17) give
$$
 \partial_t v_0=(\ell_{\rm sp}\cdot\partial_x)\mathsf S_k(w^2),
 \qquad
 \partial_t^2v_0(0,0)=\kappa M^2d^2(2r^2+O_\psi(1)).           \tag{R7}
$$
In the second identity the odd harmonics miss the cutoff, while
the mean of $|\partial_x w|^2$ passes unchanged. Suppose the
bound $C(M\Lambda+M^{3/2}B\,\varpi)$ held for all $E\le e$,
with nonnegative $\varpi$ depending only on the cap, $M$ and the
fixed parameters. The ratio of (R7) to $M\Lambda$ is comparable
to $c_*\alpha r^{1-\gamma}$. Choose
$r=T_*\,\alpha^{-1/(1-\gamma)}$ with $T_*$ a sufficiently large
constant depending on $C,c_*$ and the profile. The first summand
then pays at most half. Division by $M^{3/2}B$ forces
$\varpi\gtrsim_C\alpha r^{-\delta}\simeq_C\alpha^\theta$.
This tests optimality in that class of uniform pointwise bounds.

To test the stronger $|\partial_t^2c|\lesssim M(\Lambda+K^0)$,
keep $M$ fixed and let $r$ grow. Take $t_*=0$ and shrink $I$
symmetrically inside this slab. Continuity at positive
$b^0_M(0)$ makes the anchor admissible and gives
$\mathcal J^0\lesssim d_I Md^2$, $K^0\lesssim Md$. Choose a
dyadic $\lambda\ge\max(2,M,2M/C_0)$ and shrink $I$ further for
all the card conditions. At the anchor $V=(1,\omega)$,
$S=0$ identically in space and $\partial^2a$ has only a $00$
entry of size $O(Md^2)$. Gauss and (R4) give $\partial_t S=0$.
Differentiation of (R5) gives at $(0,0)$
$$
 \partial_t^2 c
 =Q_p^{-1}\big(\partial_t^2 v_0+
              \omega^i\partial_i\partial_t v_0\big)
              +O(M^2d^4).                                      \tag{R8}
$$
The mixed term costs $O(M^2d^2)$ by (R7). The ratio to
$M(\Lambda+K^0)$ grows at least as $c|\kappa|eM^{-\delta}
r^{1-\gamma}$ for large $r$. The unsupported step would be
replacing $M^{-1}\partial_t^2v_0$ in (R5) after differentiation
by $O(\Lambda+K^0)$. The separate product estimate following (R6)
avoids this step. The test concerns a pointwise derivative on one
interval and gives no failure of an integrated wave estimate.

## First missing implication

The pointwise estimates, even with the mixed maps invertible,
leave the following fixed-time question for either sign. For
$\sigma$ supported in the same $\xi$ annulus, uniformly in the
parameters above, is
$$
 \left\|(2\pi)^{-3/2}\int e^{i\Phi_\epsilon(t,x,\xi)}
                       \sigma(t,x,\xi)f(\xi)\,d\xi\right\|_{L^2_x}
 \stackrel{?}{\lesssim}
 \sum_{|\alpha|+|\beta|\le15}
 \|(M^{-1}\partial_x)^\alpha(M\partial_\xi)^\beta\sigma\|_\infty
 \|f\|_{L^2_\xi}
$$
valid? Absolute values give the $L^\infty_x$ estimate of the ray
proof with $L^1_\xi$ input, costing up to $\lambda^{3/2}$ on
$L^2_\xi$ by the annulus volume. The paired affine data matrix
has determinant $-2|\xi|/\lambda$ after the phase factors are
removed. Its pointwise analogue on the graph says nothing by
itself about inversion of the paired operators, since $h C_\epsilon$
can persist at launch. Wave forcing in $L^1_I L^2_x$, dispersion,
interval counting, stability and a strict improvement for
$\mathcal I$ remain separate. No M0 estimate enters this review.

## Checked versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L3.md) | A–C | 58AE306DDD2A |
| [Conventions](../notes/notation.md) | Plane chart, frames and spatial blocks | F19C3033D2F3 |
| [Parent conventions](../../notes/notation.md) | Curvature, null directions and coarea | CC6E497A2751 |
| [L0 result](L0-04-result.md) | (2)–(5) | D3AA92EC7352 |
| [L0 energy](L0-02-energy.md) | (E14)–(E17) | 69B891CCC577 |
| [Jets](L3-01-jets.md) | (J1)–(J15) | 382B28970234 |
| [Rays](L3-02-rays.md) | (R1)–(R21), signs, affine inverse | FE54294C0B8B |
| [Result](L3-04-result.md) | (1)–(12), common anchor and sharpness | 47582C77F0D3 |
