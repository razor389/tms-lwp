# L36 · From one smooth trace to the interval bounds

26 December 2026 · [Card](L36.md) · [Conventions](../notes/notation.md)

**Claim.** (L36.1) follows from L13–25 on their smooth class.
Here $q=dF\in C(J,H^\infty)$ is an exact perturbation,
$0<|J|\le1$ in normalized time, $J$ closed, and $t_0$ either face.
Use $\sigma=1/2$, $r=1+\gamma\in[5/3,7/4]$,
$\Delta=r-5/3$, $\delta=r-3/2$, $\vartheta=2r-3$.
Use $E=\sup_J\|q\|_{H^r}$, $e=\|q(t_0)\|_{H^r}$,
$Z=\|(\sqrt{1+l}\,\mu_l^{5/3}\|P_lq(t_0)\|_2)_l\|_{\ell^6}$
and $H_\gamma,W_\gamma,\mathcal I$ of L25 eq:cnt-sizes.
For one uniform $c>0$, the hypothesis
$e\le c\sqrt\Delta$ for $\Delta>0$, or $e+Z\le c$ at equality,
gives $Q(p+C_p^Tq)\ge3Q_p/4$ and
$$
 \begin{aligned}
 E+H_\gamma(J)+W_\gamma(J)&\lesssim e,\\
 X=\mathcal I(K)&\lesssim h^\vartheta e^2+
 \begin{cases}
 \Delta^{-3}h^{1+6\Delta} e^6,&\Delta>0,\\
 hZ^6,&\Delta=0 ,
 \end{cases}
 \qquad h=|K|,\quad K\subseteq J,\quad h>0 .
 \end{aligned}                                                     \tag{1}
$$
Here and below $K$ is closed. For $e\le c\Delta^{3/4}$ the first
remainder is absorbed into $C h^\vartheta e^2$. At equality a further
bound is $C h^{1/3}Z^2/(1+\log_2(1/h))$. This is an estimate on a
given solution. The later construction and comparison are separate.

## Chart and time derivatives

Take $m=\operatorname{diag}(-1,1,1,1)$ and fix $|p|\le A_1$, $Q_p\ge q_1>0$, with $Q(P)=1+m^{-1}(P,P)$.
In L13 lines 51–138 and L25 eq:cnt-chart,
$y=C_p(\tau,z)=(n_p\tau,D_p(z+\beta_p\tau))=(t,x)$.
The identity $C_p^TmC_p=m+p\otimes p$ gives
$\det C_p=\sqrt{Q_p}$, $n_p>0$ and uniform bounds on both matrices
$C_p^{\pm1}$. This preserves the physical slices. Put
$\ell=C_p^{-T}p$, $\mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v$,
$H_v=\mathbf g_v^{-1}$, $U_v=H_v(\ell+v)$,
$a_v=Q(p+C_p^Tv)^{-1/2}$, $\varrho_v=a_0/a_v$.
On $\mathbf g=\mathbf g_q$ use $\Theta=a_q\partial q$ upward,
$\mathbf\Gamma^\nu_{\alpha\beta}=U_q^\nu\partial_\alpha q_\beta$,
$T=-nH_qdt$, $\partial_t=nT+\beta_{\rm sh}$ and
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$.
In particular, for $\phi=c_0+p\cdot X+F(C_p X)$ the chart divergence
$\partial_\alpha(\partial_{q_\alpha}\varrho_q)$ is the physical
divergence of $Q(d_X\phi)^{-1/2}m^{-1}d_X\phi$ divided by $\sqrt{Q_p}$,
by the constant chain rule. Both vanish. Positive component norms
use $dt,dx$. Under pullback, physical
spatial frequencies are $D_p^T\xi$, $dx=(\det D_p)\,dz$ on slices,
and the physical squared time norm costs $n_p^{-1}$. For the slope
perturbation insert $C_p^T$, and for $\partial_\tau$ use
$n_p\partial_t+D_p\beta_p\cdot\partial_x$. The cutoffs in the two
charts overlap within bounded index distance including the ball,
by the two matrix bounds. Uniform convolution in $L^1$ and the
bounded ratios of the powers and weights give the norm comparisons.
No equality of projected fields under a tilt is required.

Fix one real even smooth cutoff $\chi$ as in L25 §1,
$\mu_l=2^l$, $\mathsf S_l=\chi(D_x/\mu_l)$,
$P_l=\mathsf S_l-\mathsf S_{l-1}$ from $\mathsf S_{-1}=0$.
Write $q_l=P_lq$, $s_l=\mathsf S_lq$, $d_l=\|q_l\|_\infty$,
$B^2=\sum_l\mu_l d_l^2$ and $\Lambda_k=\sum_l\min(\mu_k,\mu_l)d_l$.
Until closure assume $E\le\varepsilon_0$, $\mathcal I(J)\le1$.
By Bernstein $d_l+\|\partial_x q_l\|_3\lesssim \mu_l^{-\delta}\mu_l^r\|q_l\|_2$. The sum costs $CE$ since
$\delta\ge1/6$. Compactness gives the stated margin for all slopes
used and $-H_v^{00}\ge1/2$, by decreasing $\varepsilon_0$.
Constants allow the family bounds and fixed profiles.

In L13 eq:frame-solved and L14 eq:src-solved, closedness and
$H_q^{\alpha\beta}\partial_\alpha q_\beta=0$ give
$$
 \partial_t q=A^i(q)\partial_iq,\qquad
 \partial_t q_{\rm sp}=\partial_x q_{\rm t},\qquad
 \partial_t q_{\rm t}=
 -\frac{2H_q^{0i}\partial_i q_{\rm t}+H_q^{ij}\partial_i(q_{\rm sp})_j}
        {H_q^{00}} .
$$
Apply the solved equation only to $q$. For $M=\mu_k$,
$\|\partial s_k\|_\infty\lesssim\Lambda_k$ uses the actual
$\partial_t s_k=\mathsf S_k\partial_tq$. Above $M$ integrate
$\mathsf S_k(A^i(q)\partial_iq_l)$ by parts. The kernel derivative
in $L^1$ costs $CM$, and the kernel in $L^{3/2}$ costs $CM$ against
$\|\partial A^i(q)\|_3\lesssim E$ for spatial differentiation.
Each high input thus costs $CMd_l$ even on return to $M=1$.

A second differentiation gives L14 eq:src-residual
$$
 \partial_t^2q=\partial_i(A^i A^l\partial_l q)
 +dA^i[\partial_tq]\partial_iq-dA^i[\partial_iq]\partial_tq .
$$
The divergence after cutoff costs $CM\Lambda_k$. For the residual,
order the two derivatives by $\mu_n\le\mu_l$. Above $M$ the $L^2$
kernel gives a total bounded by
$$
 C M^{3/2}\sum_{l>k}\mu_l^{-\delta}(\mu_l^r\|q_l\|_2)
       \sum_{n\le l}2^{-(l-n)/2}\sqrt{\mu_n}d_n
 \lesssim M^{3/2-\delta}EB .
$$
Below $M$ the product costs $C\sqrt M B\,M^{1-\delta}E$.
In particular $\|\partial^2 s_k\|_\infty\lesssim M^{3/2}B$.
The pure time row can contain
$4\ell_0(|\partial_x q_{\rm t}|^2-(\operatorname{div}_x q_{\rm sp})^2)$
(L14 eq:src-quadratic). We keep the extra term in the optical
estimate below.

## Frame, current and exact averages

To distinguish the frame matrix from the data size, write it as
$\mathsf e=(e_a)_a$. L13 eq:frame-definition, eq:frame-recurrence,
eq:frame-normalization use $Y_k=(I-U_{s_k}\otimes q_k)Y_{k-1}$ from
$I$, normalized by right multiplication by
$(m^{-1}Y_k^T\mathbf g_{s_k}Y_k)^{-1/2}$. For $v=s_k$,
$v_-=s_{k-1}$, $R_k=I-U_v\otimes q_k$, $D^Y_k=\mathbf D^v_\alpha Y_k$,
$$
 D^Y_k-R_kD^Y_{k-1}=
 \big[a_{v_-}^2 H_vq_k\otimes\partial_\alpha v_-
       -a_v^2H_v\partial_\alpha v\otimes q_k\big]Y_{k-1}.
$$
Projection kills the derivative on the normal coefficient.
Normalization is linear in $D^Y_k$ at the derivative level.
Consequently every connection increment costs $Cd_k\Lambda_k$.
For $\Lambda_k/\sqrt{\mu_k}$ the kernel on $\sqrt{\mu_l}d_l$ is $2^{-|k-l|/2}$, so the full
$\|\mathbf D\mathsf e\|_\infty\lesssim B^2$, including time and skew
entries. The tail costs $CB B_{>k}$ with the second factor restricted
above $k$. The frame and its approximants have future zeroth column
and positive determinant. The constant and linear parts give
$I-\ell^\sharp\otimes s_k$, $\ell^\sharp=m^{-1}\ell$, which cancels
the linear metric correction in the Gram matrix. Thus the frame,
metric, density, lapse and shift differ from their flat values by
$O(\delta_p)$, $\delta_p=(|p|+E)E$ (L16 eq:cur-first).

For a one-form $G$ let $\mathcal LG=(f_G,\Omega)=(\mathbf D^\alpha G_\alpha,dG)$. For each real component, with
$S=G\otimes G-\mathbf g H_q(G,G)/2$, $j^\alpha=-S^\alpha{}_\beta e_0^\beta$,
$$
 \varrho_q^{-1}\partial_\alpha(\varrho_q j^\alpha)
 =-G(e_0) f_G-G^\alpha e_0^\beta\Omega_{\alpha\beta}
   -S^\alpha{}_\beta\mathbf D_\alpha e_0^\beta,\qquad
 2\varrho_qj^0dx=2S(T,e_0)d\mu_g .
$$
The top face is positive. Sum the squares for real and imaginary
parts. In the $\mathsf e$ frame $2j=|z|^2e_0-2z_0 z_i e_i$ for
$z_a=G(e_a)$. Thus the face integral $\mathcal M$ differs from
$\|z\|_2^2$ by $O(\delta_p)\|G\|_2^2$ and $|j^{\rm sp}|\le2j^0$.
L16 Lemma 1, lines 228–285, exhausts space using contracting balls
of speed two in either time direction, then fixed cutoffs. It yields
$C e^{C\mathcal I}$ times one trace plus the integrated source in
$L^1_tL^2_x$. Integrate the derivative bound for
$\sqrt{\mathcal M+\epsilon^2}$ and let $\epsilon\downarrow0$ for
comparison with coefficient one on the starting frame norm.
For order zero L16 Lemma 2 uses
$R(q)=\varrho_q-1-m^{-1}(\ell,q)$, whose current
$\delta^\alpha_0 R-q_{\rm t}R_{q_\alpha}$ has zero coordinate divergence
and time density $|q|^2/(2Q_p)+O(\delta_p)|q|^2$.

Set $w_{ab}=\Theta(e_a,e_b)$. In L14 eq:src-slots the scalar trace
and curl $\mathcal S$ contract and antisymmetrize
$\Theta(\mathbf D_{e_c}e_a,e_b)+\Theta(e_a,\mathbf D_{e_c}e_b)$
in $c,a$, using $m^{ca}$ for the trace. This follows from Codazzi
and minimality. Both slots remain until reassembling a covector.
Use L25 eq:cnt-sizes
$$
 b_l(K)=\mu_l\sup_K\|q_l\|_2+\sum_{\alpha=0}^3
 \sup_K\|\partial_\alpha q_l\|_2,\qquad
 D_j(K)=\sum_l\min(1,\mu_l/\mu_j)b_l(K),\quad c_j(K)=\mu_j^\gamma D_j(K).
$$
In L14 Lemma 2 and L15 Lemma 1 the approximating form uses the
algebraic time row $a_v A^i(v)\partial_i v$, while the connection
uses $\partial_t s_k$. Differentiating the connection recurrence
costs $C(\Lambda_k^2+d_k M^{3/2} B)\lesssim M B^2$ per step.
In the last increment keep one $q_k$ in $L^2$, also when both
time derivatives hit $s_k$. L14 eqs:src-Ddiff, src-main then give
$$
 [\Delta_l w]_{l,2}\lesssim b_l(K),\qquad
 [\Delta_l(\omega\mathcal S)]_{l,2}\lesssim B^2 b_l(K),
 \qquad \omega=1,\varrho_q ,
$$
with $[V]_{l,2}=\|V\|_2+\mu_l^{-1}\sum_\alpha\|\partial_\alpha V\|_2$.
These are increments of the approximants. No Fourier support of
an increment is used. For each fixed displacement of size $O(\mu_j^{-1})$
integrate low increments on the segment and bound high increments
at both ends. The time translation has Jacobian one. The $w$
difference costs $CD_j(K)$ in $L^\infty_t L^2_x$ and the source
difference costs $C\mathcal I(K)D_j(K)$ in $L^1_tL^2_x$ where both
times lie in $K$. Take the source time integral before the
displacement supremum (L15 eq:tr-path).

Let $\varpi=\mu_j^{-1}\le|K|$, $j\ge1$, $P=(t,x)$, $R=P+\zeta$,
$v=s_j(P)$ and $\widehat e=\mathsf e^{(j)}(P)$. L18 Lemmas 1–2 use
$$
 \varpi\theta=\widehat e^{-1}
 \big(\zeta+U_v(F(R)-F(P)-v(\zeta))\big).
$$
This is the exact ambient chord projected at $P$. For
$|\zeta|\lesssim\varpi$ put $S_*=\sqrt\varpi(B(t)+B(t'))+ \mathcal I([t,t']_*)^{1/2}$, $t'=R^0$.
Along a spatial segment followed by the time segment the variation
of $s_j$ is $O(S_*)$ and the height remainder $O(\varpi S_*)$.
The moving projection pairs its normal derivative with that remainder.
The fixed projection annihilates $\nu_v$, leaving $O(S_*)$ on
nearby normals. Thus the projected tails cost
$C\sum_{l>j}(S_* d_l+d_l^2)\lesssim S_*^2$ at each end and
$|(e_c^P+e_c^R)\theta|\lesssim S_*^2/\varpi$
(L18 eqs:ch-ambient through ch-step).

With $\xi_*=q(R)-v$, the volume in $\theta$ is $\varpi^4 J_*\,d\theta$,
$J_*^2=1+a_v^2 H_v(\xi_*,\xi_*)/(1+\xi_*(U_v))^2$.
Use L18 eqs:ch-profiles, ch-average with time sign $\iota=+$ on
the earlier half and $-$ on the later half. Subtract the reference
kernel with the quotient that makes the integral zero in graph
volume. The denominator is at least $1/2$, and the inputs lie
strictly inside $K$ since $\varpi/64<\iota(t'-t)<\varpi/8$.
The commutator includes $+(\operatorname{div}_{\mathbf g}e_c)(R)$
times the kernel and annihilates constants. The three costs after
removing $\varpi^{-4}$ are $B(t)^2,B(t')^2$ and
$\varpi^{-1}\mathcal I([t,t+\iota\varpi/8]_*)$, each integrable
at fixed displacement at cost $C\mathcal I(K)$. L15 with $\omega=1$
now applies. For $V=\mathcal T_j^\iota w$, reassemble
$G_*=\mathsf e^{-T}V$ columnwise, subtracting the connection in the
trace and the bracket in the curl. L18 eqs:ch-source through ch-mass
give on each half
$$
 \sup\|G_*\|_2\lesssim D_j(K),\quad
 \|\mathcal L G_*\|_{L^1 L^2}\lesssim\mathcal I(K)D_j(K),\quad
 |\|V(t)\|_2-\|V(s)\|_2|\lesssim(\delta_p+\mathcal I(K))D_j(K).             \tag{2}
$$

## Propagation before optical subdivision

For $\nu_\pm\ge0$ and $\omega_l\le1$ positive with $\omega_j/\omega_l\le 2^{\nu_+(j-l)_++\nu_-(l-j)_+}$ write
$\kappa=\min(1-\gamma-\nu_+,\gamma-\nu_-)$.
Weight the summands of $H_\gamma,W_\gamma$ before squaring by
$\omega_l$ to obtain $H_{\gamma,\omega},W_{\gamma,\omega}$.
For $\kappa\ge0$ L17 Lemma 1 gives
$H_{\gamma,\omega}(K)\simeq \omega_0\|P_0q(s)\|_2+W_{\gamma,\omega}(K)$
for $s\in K$, and the single-slice comparison. Indeed the maps
between $w,\Theta,\partial q,\partial_xq$ in eq:rec-maps are bounded
on this weighted order $\gamma$. For separated blocks $l>j+3$
put coefficient and input in $L^2$ and pay $\mu_j^{3/2}$ at the
output. For $l<j-3$ pay $\mu_l^{3/2}$ on the input. The commutator
kernel of eq:rec-kernel after weighting retains decay rates at
least $1+\gamma,1/2$ respectively. Nearby use the $C^\delta$
coefficient bound. Integrate $P_0\partial_t q$ from $s$ for the
missing ball. The suprema are inside the sums.

On any propagation piece $K$, let
$\mathcal D(z_0,z')=(\operatorname{div}z',\partial_x z_0)$.
L19 Lemma 1 gives
$\|\Pi_j(\partial_t-\mathcal D)w\|_2\lesssim\delta_p\mu_jD_j(K)$
with $\Pi_j=P_j$ or the spatial chord convolution.
For a coefficient difference $C$ in eq:pr-coeff the high return
in eq:pr-move uses
$$
 \partial_\alpha(C\partial_i q_l)
 =\partial_i(C\partial_\alpha q_l)+
 (\partial_\alpha C)\partial_i q_l-(\partial_i C)\partial_\alpha q_l .
$$
Pay $\mu_j$ on the kernel for the divergence and use
$L^3 L^2\to L^{6/5}$ in space with the kernel in $L^{3/2}$ on the
other two terms. This includes $\alpha=0$. Thus for
$\mu_j|K|\le1$ use unitarity directly, in particular at $j=0$.
Otherwise compare (2) to the flat test of L19 eq:pr-test, at cost
$C\delta_pD_j(K)$ by the flat residual over shifts $O(\varpi)$
and the zero-mean kernel difference L18 eq:ch-flat.
On the annulus the spatial multiplier is at least
$(\varpi|\xi|)^2\cos(1/2)$, and the time multipliers on eigenvalues
$\pm|\xi|,0,0$ have real part at least $\cos(1/8)$. Their moduli
agree on reversing $\iota$. Join the two **norms** at the midpoint
before recovering the annulus (L19 Lemma 2).

For $\kappa>0$ initial leakage sums by the spatial multiplier bound
$C\min((\varpi|\xi|)^2,(\varpi|\xi|)^{-2})$. The $D_j$ error kernel
costs $C/\kappa$ by L19 eq:pr-error. Thus with
$A(K)=H_{\gamma,\omega}(K)+W_{\gamma,\omega}(K)$,
$$
 A(K)\le C_0\|(\omega_l\mu_l^r\|q_l(s)\|_2)_l\|_{\ell^2}
       +C_0\kappa^{-1}(\delta_p+\mathcal I(K))A(K)
$$
from either starting face $s$. Use weights $1$ and
$2^{-|l-j|/8}$ separately for each center $j$, so $\kappa\ge1/8$.
Take $\delta_p\le\kappa/(4C_0)$ and cut $J$ from $t_0$ at mass
increments $\kappa/(4C_0)$, at most $1+4C_0\mathcal I(J)/\kappa$
pieces. Rechoose the half tests on each, keeping the weights.
The next face costs at most $2C_0$ times the previous face.
Sum the piece bounds for each supremum and apply the triangle
inequality. The total costs $C\exp(C\mathcal I(J)/\kappa)$
(L19 Lemma 3). In particular, setting $a_l^0=\mu_l^r\|q_l(t_0)\|_2$,
$$
 \begin{aligned}
 E+H_\gamma(J)+W_\gamma(J)&\lesssim e,\\
 c_j(K)^2&\lesssim C_j^2:=\sum_l2^{-|j-l|/4}(a_l^0)^2,\qquad
 \|C\|_{\ell^2}\lesssim e .
 \end{aligned}                                                     \tag{3}
$$
For the second line divide the two tails $2^{-(1-\gamma)(j-l)}$
for $l\le j$, $2^{-\gamma(l-j)}$ otherwise, by the centered weight
and apply Cauchy–Schwarz against the weighted blocks on $J$.
This precedes any estimate for $Z$.

## Scalar waves on one optical interval

For $j\ge1$, $\lambda=\mu_j$, $M=\mu_k$, $0\le k\le j$,
cut $K$ by increments $c_*$ of the additive quantity
$$
 U(I)+\mathcal V(I)+\mathcal I(I),\quad
 U=M^2d/\lambda,\quad
 \mathcal V=(\lambda/M)\mathcal J,\quad
 \mathcal J=\mathcal J_k(I)=\int_I\Lambda_k^2/M\,dt,\quad d=|I|.
                                                                    \tag{4}
$$
A last shorter piece is allowed. Then $D=\sqrt{Md\mathcal J} =\sqrt{U\mathcal V}\le c_*$ and $MP_M\le2\lambda$ for
$P_M=1+Md$, $c_*\le1$. This meets L21 eq:ft-scales, L22 eq:err-size,
L23 eq:disp-size and L24 eq:trf-budget once $c_*,\varepsilon_0$
are chosen below. The aperture $\min(1,(\lambda d)^{-1/2})$
corresponds to radius $\max(\lambda^{-1},\sqrt{d/\lambda})\lesssim M^{-1}$.
Use $A=\mathsf S_k F$, $v=dA$, $H_*=F-A$, $\Lambda=\Lambda_k$,
and one interior anchor $d\Lambda(t_*)^2\le2M\mathcal J$ common to
all labels and restrictions. Here $d$ on fields denotes the differential.
For $K_*=\Lambda(t_*)+M\mathcal J$, $R=\Lambda+K_*$, L20 Lemma 1
and eq:ray-integrals give
$$
 M^2\|H_*\|_\infty+M\|dH_*\|_\infty+\|\partial^2 A\|_\infty\lesssim\Lambda,
 \quad d K_*+\int_I\Lambda\lesssim D,\quad
 \int_I R^2\lesssim M\mathcal J,\quad R/M\lesssim E M^{-\delta}.
$$
The height tail uses annular gradient inversion, independently
of an additive constant. In the pure time row retain L20 eq:ray-sharp
$\|\partial_t^3A\|_\infty\lesssim M(\Lambda+E^6)$ since
$2/(1-\gamma)\ge6$ and $(3-4\gamma)/(1-\gamma)\le1$.

For the future phase on $\mathbf g_v$, $u(t_*)=x\cdot\omega$,
$V=L'_v=H_vdu$, $b_v^{-1}=-T_vu$, $L_v=b_v V=T_v+N_v$.
Thus $V/V^0=n_v L_v$, $b_v=1+O(E+D)$, $n_v=1+O(E)$.
L20 Lemma 2 controls $S=(\mathbf D^v)^2u$ by $CK_*$ using
$\mathbf D^v_V S=-SH_vS-\mathbf R_v(\cdot,V,\cdot,V)$.
Gauss costs $C\Lambda^2$ including the Ricci trace and coarse mean
curvature. The position Jacobian improves from distance $1/2$ to
$1/4$ from identity by $\int_I R\lesssim D$, giving global inversion
in both directions. With $c_v=(\ell+v)(V)$,
$\widetilde u=u+H_*c_v$, $\rho=|\xi|$,
$(\Psi,C)=\epsilon\rho(u,c_v)(t,x,\epsilon\xi/\rho)$,
$\Phi_\epsilon=\Psi+H_*C$, use $\epsilon=\pm1$.
The plane phases are $x\cdot\xi-\epsilon\rho(t-t_*)$.
On fixed annuli in $\xi/\lambda$ L20 eqs:ray-mixed, ray-c and
L21 eq:ft-jets give through any fixed scaled order in
$M^{-1}\partial_x,(\lambda/P_M)\partial_\xi$
$$
 \partial_\xi\partial_x\Psi-I=O(D),\quad
 \partial_\xi C=O(1),\qquad \partial_\xi dC=O(P_M K_*+\Lambda).
$$
The first label derivative is unscaled. Further angular derivatives
are scaled by $P_M^{-1}$. In particular $\|d(H_*c_v)\|_{C^1_\omega} \lesssim\Lambda/M$ as $P_M K_*/M\lesssim E+D$.

The coarse ambient null tangent has exact graph normal component
$-a_q VH_*$. Its projected covector is $du+c_v dH_*$. Adding the
missing $H_*dc_v$ and using $dc_v(V)=a_v^2\partial^2A(V,V)$ gives
L22 eq:err-signed
$$
 \begin{aligned}
 H_q(d\widetilde u,d\widetilde u)
 &=-a_q^2(VH_*)^2+2H_*a_v^2\partial^2A(V,V)
   -2H_*(VH_*)dc_v(U_q)+H_*^2H_q(dc_v,dc_v),\\
 \square_{\mathbf g}\widetilde u
 &=H_q^{\alpha\beta}(S_{\alpha\beta}
   +2\partial_\alpha H_*\,\partial_\beta c_v+
     H_*\partial_{\alpha\beta}c_v).
 \end{aligned}
$$
The trace of $c_v\partial^2F$ vanishes on the exact graph.
The absolute bounds are $C\Lambda^2/M^2$ and
$C(K_*+\Lambda R/M+E^6\Lambda/M)$. They vanish identically on
the plane. For parallel null profiles on a horizontal chart the
identities vanish since $c_v=S=VH_*=0$ in that direction.

**Operator step.** Take a smooth radial plateau $\vartheta_0$
equal to one on $a\le|\xi|/\lambda\le b'$ with
$0<a<1/4$, $b'>4$, compactly supported away from zero. Use
$$
 \psi_f=\lambda^{-1}(2\pi)^{-3/2}\sum_{\epsilon=\pm1}\int
 e^{i\Phi_\epsilon}\vartheta_0(\xi/\lambda) f_\epsilon(\xi)\,d\xi,
 \qquad d\xi=\rho^2d\rho\,d\omega,\quad
 \|f\|_2^2=\sum_\epsilon\|f_\epsilon\|_{L^2_\xi}^2 .
$$
Keep the correction even at $t_*$. L21 Lemma 1 supplies the
$L^2_\xi\to L^2_x$ and paired operator bounds with nine derivatives
in $M^{-1}\partial_x,M\partial_\xi$ since $MP_M\le2\lambda$.
For a smooth label profile $G(\xi/\lambda)$ the paired kernel
differs from $G(D_x/\lambda)$ by $O((D+EM^{-\delta})\|G\|_{C^{10}})$
on full $L^2$. This uses the frequency divergence in eq:ft-piola,
$\int(M+|\zeta|)|\widehat H_*(\zeta)|\,d\zeta\lesssim EM^{-\delta}$,
the cube absorption eq:ft-local and separation decay
$(1+|i-l|)^{-4}$ after eq:ft-modes. The smooth profile is essential.

For $\square_{\mathbf g}\psi_f$ the amplitude acquires the factor
$-\rho^2 H_q(d\widetilde u,d\widetilde u)+i\epsilon\rho \square_{\mathbf g}\widetilde u$. Apply the column estimate to
coarse factors only, multiplying by $H_q,U_q,a_q,H_*,dH_*,\partial_t^3A$
on the output as required. L22 Lemma 2, lines 409–441, yields
$$
 \|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
 \lesssim_{\rm band}(D+\mathcal V)\|f\|_2
$$
since $\int_I\lambda\Lambda^2/M^2=\mathcal V$,
$\int_I\Lambda R/M\lesssim\mathcal J$ and
$\int_I E^6\Lambda/M\lesssim D$. All spatial outputs enter.

At any launch $s\in I$ put $\mathcal A_s f=(\lambda\psi_f,i\partial_t\psi_f)$,
$\mathcal B_s f=(\mathcal A_s f,\partial_x\psi_f)$ there.
Replacing the differentiated amplitudes by
$(1,\epsilon|\xi|/\lambda,i\xi/\lambda)^T$ costs
$\eta_*=C_{\rm band}(E+D)$ by L22 Lemma 1. Equal signs pair in
$\mathcal B_s\mathcal A_s^*$, so the signed cross rows cancel
in its flat multiplier. On the sharp spatial data band $\mathsf P$,
$S_s=\mathsf P\mathcal A_s\mathcal A_s^*\mathsf P= 2D_0^2+O(\eta_*)$ with $D_0=\operatorname{diag}(1,|D_x|/\lambda)$.
For $\eta_*\le a^2$ and projected $d_s=(\lambda w_0,iw_1)$ use
$f_s=\mathcal A_s^*\mathsf P S_s^{-1}d_s$ on that range.
Then $\|f_s\|_2\le a^{-1}\|d_s\|_2$, the projected rows match
$(d_s,\partial_xw_0)$, and the full error costs
$\eta_*\|D_0^{-2}d_s\|_2$ including leakage to the ball.
Sharp compression occurs after the smooth operator comparison.

L23 Lemma 1 applies because $(EM^{-\delta})^2\mathcal V\lesssim1$.
For $S_0=|t-s|+|x-y|>0$ the phase strip of width $\nu\ge\lambda^{-1}$
has area $O(\min(1,\nu/S_0))$. In the cone region the extra area
in eq:disp-sub is at most $C(EM^{-\delta})^2\mathcal J/(M S_0)$.
L23 uses the transported label and shifted pole of eq:disp-move,
then the meridian derivative on the strip. Two radial integrations
by parts after row differentiation give a whole-sphere kernel
$C\lambda^3/(1+\lambda S_0)$ for each equal-sign product.
Angular squares sum inside the kernel. L23 Lemma 2, eq:disp-set,
therefore gives costs per input norm on a measurable subset of
length $d'$ for $(\lambda\psi_f,d\psi_f)$
$$
 \lambda\sqrt{\log(1+\lambda d')},\qquad
 \lambda^{2/p_t}\min(1,(\lambda d')^{1/p_t})                          \tag{5}
$$
in $L^2_tL^\infty_x$ and $L^{p_t,2}_tL^{p_x}_x$ respectively,
$2<p_t<\infty$, $1/p_t+1/p_x=1/2$. Both signs cost a fixed factor.

## Transfer at fixed output

Use the smooth output $\Pi=\pi(D_x/\lambda)$ of L24 §1 supported
in $1/2\le|\xi|/\lambda\le2$, including $P_j$.
For closed $K'\subseteq I$ put
$\mathcal E_{K'}(G)=E_G(K')+\mathcal F_G(K')= \sup_{K'}\|G\|_2+\|\mathcal LG\|_{L^1_{K'}L^2_x}$.
L24 Lemmas 1–3 transfer (5) to $\Pi G$ with cost
$\mathcal E_{K'}(G)$ for arbitrary locally $C^1$ one-forms through
the faces, and to
$\Pi V_j=\Pi((\Theta(\cdot,e_b))_b,w,\Theta,\partial q,\lambda q)$
with cost $D_j(K')$. Here $d'=|K'|$. The following points check the
two different recoveries.

1. On a piece $P\subseteq K'$ with $a\lambda|P|\ge1$, form
   $G_*=\mathsf e^{-T}\mathcal T(\mathsf e^T G)$ on each half.
   Average and commute as for (2), now using absolute field and source
   bounds, giving $E_{G_*}\lesssim E_G(P)$,
   $\mathcal F_{G_*}\lesssim\mathcal F_G(P)+\mathcal I(P)E_G(P)$.
   Recovery uses $\varpi=\lambda^{-1}$ cells, enlarged within $P$
   to $W_b$ as in L24 eq:trf-local. Freeze the **entire** frame
   and slope at the minimizing time for $\Lambda_j$ in $W_b$,
   at resolution $j$ even when $k<j$. The local squared error uses
   $\omega_{jb}^2=(\varpi\min_{W_b}\Lambda_j)^2$ with
   $\sum_b\omega_{jb}^2\lesssim\int_P\varpi\Lambda_j^2\lesssim\mathcal I(P)$.
   Indeed L24 lines 158–221 apply the relative conserved density
   from $\varrho_q-\varrho_v-d\varrho_v[q-v]$ against the local
   weight, and sum by parts in the frame factors. This gives local
   root mean square errors $O(\omega_{jb})$ for the slope and
   $O((|p|+E)\omega_{jb})$ for the frame.
   In the equation $\partial_\alpha(D^\alpha(q)G)=(-\varrho_q f_G,\Omega_{0i})$
   L24 eq:trf-conservative evolves
   $\Pi G+D^0(v)^{-1}\Pi((D^0(q)-D^0(v))G)$.
   Thus no time derivative falls on a coefficient error.
   The frozen symbol eq:trf-inverse is invertible on the enlarged
   annulus by the same four-mode test as in propagation and small
   perturbation. The inverse has a uniform Schwartz majorant.
   This recovers $\Pi G$ from $\Pi G_*$ with the error in
   eq:trf-onepiece, summing squared cell costs by bounded overlap.

2. The complement of $\mathsf P$ on $G_*$ costs
   $C(a^2+(b')^{-2}+\delta_p)E_G(P)$ by the flat spatial factor
   and the chord comparison. On each half choose $s$ with spatial
   curl norm at most $4\mathcal F_{G_*}/|P|$. Set $w_1=\mathsf P G_{*,0}(s)$
   and $\partial_xw_0$ equal to the longitudinal part of
   $\mathsf P G_{*,{\rm sp}}(s)$. Both transverse components together
   cost $\le4\mathcal F_{G_*}/(a\lambda |P|)$ by the spatial curls.
   Apply the lift at $s$ with the original optical anchor and
   budget on $I$. For $R=G_*-d\psi_{f_s}$, L16 from $s$ in both
   directions gives L24 eq:trf-residual
$$
 \begin{aligned}
 \mathcal E_{P^\iota}(R)&\le C\mathcal F_G(P)+\beta_* E_G(P),\\
 \beta_*&=C(a^2+(b')^{-2}+\delta_p+\mathcal I(I))
             +C_{\rm band}(E+D+\mathcal V).
 \end{aligned}
$$
   The source coefficient is independent of the band since
   $a\lambda |P|\ge1$. Shorter pieces use Bernstein directly.
   The supremum $\mathfrak S$ of the normalized one-form observation
   over subintervals is initially finite by Bernstein for fixed
   $\lambda$. Cut $K'$ into $n_*$ equal source integrals (equal lengths
   at zero total). Squared observation is subadditive on this
   cover since $2/p_t\le1$. Apply the same supremum on the residual
   halves with (5) bounded by its whole $K'$ cost. This gives
   $\mathfrak S\le C_{\rm band}\sqrt{2n_*}+C(\sqrt{2/n_*}+\sqrt{2n_*}\beta_*)\mathfrak S$.
   Choose $n_*$ large, then $a$ small and $b'$ large, then
   $\varepsilon_0,c_*$ small so the coefficient is below $1/2$
   and $\eta_*\le a^2$. This uses no iteration of scalar propagators
   between launches. Dropping the spatial curls would fail already
   on stationary divergence-free annular data (L24 lines 777–790).

3. For $|K'|\ge\varpi$ recover the scalar columns $w$ on $K'$
   with $w^0=\mathsf S_{j-4}w(t)$ frozen in time, zero for $j<4$.
   With $w'=w-w^0$ we have $\|w'(s)\|_2+\varpi\|\partial_xw^0\|_2\lesssim D_j(K')$ for $|t-s|\le\varpi$.
   For $C^\alpha W=\varrho_q(-m^{ca}e_c^\alpha W_a, e_0^\alpha W_i-e_i^\alpha W_0)$, L24 eq:trf-w reads
$$
 \partial_\alpha(C^\alpha w')=\varrho_q\mathcal S'
     +(\partial_\alpha C^\alpha)w'-C^l\partial_l w^0
$$
   with negative trace and $0i$ curls in $\mathcal S'$.
   Here L14–15 use $\omega=\varrho_q$ **before** differencing.
   Invert one spatial derivative on low increments and sum higher
   ones directly. The projected first term costs $CB^2D_j(K')$.
   So does the second by the full frame divergence. The frozen last
   term projects to zero, and its variation costs the local frame
   error times the low derivative for time at most $\varpi$.
   The zero integrals of both averaging kernels likewise allow
   subtracting $w^0(y)$ from $w^0(y+z)$.
   For outside coefficients $C(q,\mathsf e)$ the low-low product
   has support below $\lambda/4$ or at its edge. The complementary
   coefficient has $L^2$ size $\lesssim (|p|+E)\varpi D_j(K')$
   by L17 eq:rec-increment with two scaled derivatives, and
   $\|w^0\|_\infty\lesssim\varpi^{-1}\omega_{jb}$ by integration by
   parts on the low convolution (L24 eqs:trf-tails, trf-low).
   Hence the error on each cell in $L^{p_x}$ costs
   $C\lambda^{3/p_t}((|p|+E)\omega_{jb}+\mathcal I(W_b))D_j(K')$.
   Sum its squared observation costs as above and apply the one-form
   bound to (2) on both halves. For $\lambda\Pi q$ invert the
   projected spatial derivative on the annulus. For $|K'|<\varpi$
   use $\|\Pi V_j\|_2\lesssim D_j(K')$ and Bernstein
   (L24 lines 642–657). At $j=0$ use the unit ball estimate
   $C|K'|^{1/p_t}D_0(K')$ in L24 §5.

## Counting and closure

For $K\subseteq J$ the actual number in (4) is at most
$1+c_*^{-1}(X+M^2h/\lambda+\lambda\mathcal J_k(K)/M)$
by continuity and additivity, including arbitrarily many disjoint
bursts. At $k=\lfloor2j/3\rfloor$ it costs
$C(1+\lambda^{1/3}(h+\mathcal J_k(K)))$.
For the optimized choice note $\sum_k\mathcal J_k(K)\lesssim X$
by the convolution for $\Lambda_k/\sqrt M$. If $X>0$ the ratio
$F_{jk}=2^{3k-2j}h/\mathcal J_k(K)$ grows by a factor in $[4,16]$
per step since $\Lambda_k\le\Lambda_{k+1}\le2\Lambda_k$.
If $F_{j0}>1$ take $k=0$, or if $F_{jj}\le1$ take $k=j$.
Both variable costs are bounded in these cases. Otherwise use
the last $k$ with $F_{jk}\le1$ so $1/16<F_{jk}\le1$.
At most two $j$ use this crossing at $k$ since increasing $j$
divides $F$ by four. Both costs are comparable to
$U^{1/3}\mathcal V^{2/3}=\lambda^{1/3}h^{1/3}\mathcal J_k(K)^{2/3}$
on $K$. With $R_j=h^{1/3}\mathcal J_k(K)^{2/3}$ at crossings,
zero otherwise (also for $X=0$, taking $k=0$), this gives
$$
 1\le N_j\lesssim1+\lambda^{1/3}R_j\lesssim1+(\lambda h)^{1/3},
 \qquad \|R\|_{\ell^{3/2}}\lesssim h^{1/3}X^{2/3}.                  \tag{6}
$$

Sum observations of the original fields only. At two sum squares
and use concavity of the logarithm. From the last row of $P_j V_j$
divide by $\lambda$ before squaring. L25 eq:cnt-block becomes
$$
 X_j=\lambda\|P_j q\|_{L^2_KL^\infty_x}^2
 \lesssim \lambda^{-\vartheta} c_j(K)^2 N_j\log(1+\lambda h/N_j),
 \qquad X_0\lesssim h b_0(K)^2 .                                   \tag{7}
$$
This uses $D_j(I)\le D_j(K)$ with no derivative of a time cutoff.
For $p_t>2$ take ordinary $p_t$ powers, using
$\sum_I\min(1,\lambda |I|)\le\min(N_j,\lambda h)$.
With $a'=1/p_t$ this gives
$$
 \|\Pi Y\|_{L^{p_t}_K L^{p_x}_x}
 \lesssim h^{a'/3}\min(1,(\lambda h)^{2a'/3})\lambda^{7a'/3}L_K ,
 \qquad (Y,L_K)=(V_j,D_j(K)),\ (G,\mathcal E_K(G)).                 \tag{8}
$$
This holds under the temporary bounds alone. Choose the common
threshold for $p_t=2$ and $a'=1/3$ or
$28a'\in\{7,8,9,11,12,13\}$ for (8), as needed in L26 eq:hi-observe
and L28 eqs:jac-block, jac-shift. For arrays of high derivatives
apply to individual one-forms with constants allowed to depend on
their number. For $G=dZ'$ divide by $\lambda$ after projection to
recover the scalar on annuli. Its ball requires the $L^6$ representative
in L28 lines 138–179. No estimate of an entire curvature factor
in $L^3_t L^6_x$ is assumed. L26 eq:hi-current and L28 eq:jac-frame
use the same current and frame. L32 eqs:path-envelope through
path-count can use (3) and the fixed count before requiring any
initial weight.

For an arbitrary set of outputs $U'$ set $z_j=\sqrt{1+j}\,\mu_j^{-\Delta}C_j$,
$g_\vartheta(y)=y^{-\vartheta}\log(1+y)$. By (3),
$$
 z_j^2\le\sum_l(1+|j-l|)2^{-|j-l|/12}
            (1+l)\mu_l^{-2\Delta}(a_l^0)^2,\qquad
 \|z\|_{\ell^6}\lesssim Z .
$$
Indeed $2\Delta\le1/6$, so the kernel is summable on $\ell^3$.
In (7) use $\log(1+\lambda h)$ for the constant count, and
$C(1+j)$ for the excess. Apply (6) and sequence Hölder to get
$$
 h^{-\vartheta}\sum_{j\in U'}X_j
 \lesssim\sum_{j\in U'}g_\vartheta(\mu_j h) C_j^2+
 h^{(1-\vartheta)/3}(h^{-\vartheta}X)^{2/3}
             \|z\|_{\ell^6(U')}^2 .                                  \tag{9}
$$
Here the ball uses $\log(1+h)\simeq h$. For all outputs
$g_\vartheta\lesssim1$ uniformly. At equality Young's inequality
gives $X\lesssim h^{1/3}e^2+h Z^6$. For $\Delta>0$ retain instead
$\lambda^{-2\Delta}\log(1+\lambda h)\lesssim \Delta^{-1}h^{2\Delta}$ on the excess. This follows by splitting
$\lambda h$ at one. By (3), (6) and $\|C\|_{\ell^6}\le\|C\|_{\ell^2}$,
$$
 X\le C h^\vartheta e^2+
 C\Delta^{-1} h^{1/3+2\Delta}X^{2/3}e^2
 \le C' h^\vartheta e^2+\tfrac12 X+
 C'\Delta^{-3}h^{1+6\Delta}e^6 .
$$
This proves (1) temporarily. The last coefficient relative to the
quadratic term is bounded by $C e^4/\Delta^3$. Thus the uniform
quadratic bound uses $c\Delta^{3/4}$. With $c\sqrt\Delta$ the
ratio bound can grow as $C c^4/\Delta$, while the remainder
itself is at most $C c^6$.

Take $c$ small enough for $E\le\varepsilon_0/2$ by (3) and
$\mathcal I(J)\le1/2$ by (1) on each existing segment from $t_0$
where the temporary bounds hold. On the starting singleton the
values are $e,0$. They vary continuously with the moving face by
$H^r$ continuity and uniform convergence of the series for $B^2$
on the smooth branch. This rules out first contact in either
direction. Apply (3) and (6)–(9) now to every $K$, retaining the
original face in (3). The higher norms entered only to justify
operations and continuity. All estimates allow finite output sets
with the same constants. The mass in the budgets is the full mass.
No projection of a nonlinear solution was assumed exact.

L27 eq:sm-common uses (1) on each existing half from zero. A crossing
interval adds two masses, each length at most $h$. L31 eq:lim-tail
is (9). Its two sequences have uniform tails on Cauchy families
in the data topology by (3) and convolution, with
$\|z\|_{\ell^6}\lesssim\Delta^{-1/2}e$ for fixed positive gap.
At equality $c_j(J)$ controls $\mu_j^r\sup_J\|q_j\|_2$,
so the weighted trace propagates. To get the sharp modulus in
L31 lines 492–504 and L35 eq:fl-weight, put $n_h=\log_2(1/h)$.
Then
$$
 \frac{1+n_h}{1+j}g_{1/3}(\mu_j h)
 \lesssim(1+|j-n_h|)^2 2^{-|j-n_h|/3}.
$$
The right side sums uniformly. In (9) the other coefficient after
multiplication by $1+n_h$ is bounded by
$C(1+n_h)h^{2/9}(h^{-1/3}X)^{2/3}\lesssim1$ by (1).
Hence $\sum_{U'}X_j\lesssim h^{1/3}\|z\|_{\ell^6(U')}^2/(1+n_h)$.
This requires the localized count in addition to the sixth-power
bound.

## Limit of the inference

No unsupported step remains in (1) on the specified smooth class.
At unweighted equality the first missing implication is
$\sum_j X_j\lesssim h^{1/3}e^2$ without $Z$ or a support condition.
A scalar test in L25 lines 623–698 also checks the distinction
between the two strict thresholds. For $A=3/2$, $L$ large, take
$\delta_*=L^{-1}A^{-L}$, $S_i=\delta_*64^{i-L}$,
$n_1=0$, $n_{i+1}=\lceil A n_i+\tfrac12\log_2(1/S_i)\rceil$,
$R_*=1+n_L\asymp LA^L$ and $\Delta=1/R_*$.
Assign $X_{n_i}(I)=|I|S_i$ and
$(a_{n_i}^0)^2=(\mu_{n_i}^\gamma b_{n_i})^2=S_i^{1/3}/(1+n_i)$,
zero elsewhere, on the unit interval. With $\lambda=2^{n_i}$
for $i>1$, the preceding input forces
$d\lesssim\lambda^{-1/3} S_{i-1}^{-2/3}$ by (4), using length
above its scale and wave cost below. Monotonicity of
$d/\log(1+\lambda d)$ gives (7) piecewise since
$S_i/S_{i-1}=64$ and $2^{2n_i\Delta}\le4$.
The trace square sum is comparable to $\delta_*^{1/3}/R_*$
by geometric summation. It is $o(\Delta)$, while the mass
$\asymp\delta_*$ divided by that sum tends to infinity.
These numbers test the positive estimates only. They give no
counterexample on a graph. Fresh review of this derivation is separate.

## Versions checked

Line numbers refer to the sources below. L26 and later rows locate
uses of the estimates. Only L13–25 enter the derivation of (1).

| Source | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L36.md) | L36.1 | C6002FF74329 |
| [Notation](../notes/notation.md) | Graph and frequency conventions | F19C3033D2F3 |
| [L13](../tex/frame.tex) | §1, Lemma 1 | B24472725A08 |
| [L14](../tex/source.tex) | §1, Lemmas 1–2 | 002E316EA05A |
| [L15](../tex/translations.tex) | §§1–2, Lemma 1 | 1738BD775796 |
| [L16](../tex/current.tex) | §1, Lemmas 1–2 | 726E074326D3 |
| [L17](../tex/reconstruction.tex) | Lemma 1, §2 | A3C6ECB7473C |
| [L18](../tex/chords.tex) | Lemmas 1–2 | B8FFB05CA7B9 |
| [L19](../tex/propagation.tex) | Lemmas 1–3 | 38C7D1A39BB5 |
| [L20](../tex/rays.tex) | Lemmas 1–2, §3 | 652A7846F055 |
| [L21](../tex/fixedtime.tex) | §1, Lemma 1 | D1B68587F49D |
| [L22](../tex/error.tex) | §§1–3, Lemmas 1–2 | 8433DCA10741 |
| [L23](../tex/dispersion.tex) | Lemmas 1–2 | DB6E57711D97 |
| [L24](../tex/transfer.tex) | Lemmas 1–3, §5 | CD946C94DD26 |
| [L25](../tex/counting.tex) | Lemmas 1–3, §6 | 4B6C648D4DDB |
| [L26](../tex/higher.tex) | 398–440, 561–648 | A0BFF4CCCF0C |
| [L27](../tex/construction.tex) | 582–647, 679–697 | CF0679C22C1B |
| [L28](../tex/jacobi.tex) | 94–215 | 6EC8BB96984C |
| [L31](../tex/completion.tex) | 206–290, 492–505 | 7E3A111AEA50 |
| [L32](../tex/uniqueness.tex) | 493–551 | 6963A4D21C4D |
| [L35](../tex/flow.tex) | 382–439 | 7D2DE3FFE08C |
