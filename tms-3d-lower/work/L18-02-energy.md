# L18-02 · Projected chords and the one-form energy

25 December 2026 · [Card](L18.md) · [Conventions](../notes/notation.md)

**Verdict.** Both (L18.1) and (L18.2) hold in the stated ranges on
each given smooth exact graph. The projection in (L18.1) is essential
for the estimate of the frame tails. A horizontal graph realizes the
quadratic scale even at a displacement in the support of the averaging
profile. The comparison of the two tests at the midpoint remains separate.

## Scope

Keep the original slices in the plane chart $y=C_p X=(t,x)$, with
$|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$,
$0<|J|\le1$ closed, $2/3\le\gamma\le3/4$ and
$E=\sup_J\|q\|_{H^{1+\gamma}}$ sufficiently small. Use
$\delta_p=E(|p|+E)$, $\ell=C_p^{-T}p$ and the graph tensors of the
[frame module](../tex/frame.tex), Section 1. Thus
$\mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v$,
$H_v=\mathbf g_v^{-1}$, $U_v=H_v(\ell+v)$,
$a_v=Q(p+C_p^Tv)^{-1/2}$, $\varrho_v=Q_p^{-1/2}/a_v$.
On the graph $Q(p+C_p^Tq)\ge Q_p/2$, $\mathbf g=\mathbf g_q$,
$\Theta=a_q\partial q$ and $H_q^{\alpha\beta}\partial_\alpha q_\beta=0$.
The shift is retained in $T=-nH_q\,dt$. All component norms are
positive, in $dx,dt$. Geometric integrals use
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$.

Use the real even spatial cutoff of the card, $\mu_l=2^l$,
$\mathsf S_l=\chi(-\mathrm i\partial_x/\mu_l)$, $\mathsf S_{-1}=0$,
$P_l=\mathsf S_l-\mathsf S_{l-1}$, $s_l=\mathsf S_l q$, $q_l=P_lq$,
$d_l(t)=\|q_l(t)\|_\infty$, $B^2=\sum_{l\ge0}\mu_l d_l^2$,
$\mathcal I(I)=\int_I B^2\,dt$. Fix $j\ge1$, $r=\mu_j^{-1}\le|J|$ and put
$$
 b_l=\mu_l\sup_J\|q_l\|_2+\sum_{\alpha=0}^3\sup_J\|\partial_\alpha q_l\|_2,
 \qquad D_j=\sum_{l\ge0}\min(1,r\mu_l)b_l .
$$
The constants below use only $A_1,q_1$, the fixed cutoffs and profiles
and, for the local chord estimate, $C_0$. They are uniform in the
other parameters and on smooth exact approximants obeying the same
hypotheses. No bound on $\mathcal I(J)$ is imposed. Smoothness justifies
differentiation and convergence on each graph. We do not assume
propagation of $b_l$ from a single trace.

## Projection in coordinates

For $P=(t,x)$, $R=(t',y')$, $h=R-P=(\tau,z)$ take
$v=s_j(P)$, $\widehat e=e^{(j)}(P)$. In the physical ambient metric
$\bar m=m+dw^2$ use the immersion
$\mathcal X(y)=(C_p^{-1}y,c_0+\ell(y)+F(y))$,
$\mathcal E_v h=(C_p^{-1}h,(\ell+v)(h))$ and vertical unit vector $Z_{\rm v}$.
Let $\Pi_v$ be orthogonal projection along the unit upward normal
$\nu_v$. Define $W_v=\mathcal E_v^{-1}\Pi_v$ on ambient vectors.
For any nearby slope $\sigma$,
$$
 \begin{aligned}
 W_v Z_{\rm v}&=U_v,\qquad W_v\nu_\sigma=a_\sigma H_v(v-\sigma),\\
 W_v\mathcal E_\sigma&=I+U_v\otimes(\sigma-v)=:\mathcal P_v(\sigma),\\
 U_v-\mathcal P_v(\sigma)U_\sigma&=a_\sigma^2 H_v(v-\sigma).
 \end{aligned}                                                     \tag{E1}
$$
The normal pairing follows by testing against $\mathcal E_v h$.
The last identity applies $W_v$ to
$Z_{\rm v}=\mathcal E_\sigma U_\sigma+a_\sigma\nu_\sigma$.
Here $\mathcal P_v(\sigma)$ maps tangent coordinates between the two planes.

Writing $\epsilon_F=F(R)-F(P)-v(h)$, the ambient chord is
$\mathcal E_v h+Z_{\rm v}\epsilon_F$. Its coordinates after projection
onto the normalized tangent frame are
$$
 r\vartheta=\widehat e^{-1}W_v(\mathcal X(R)-\mathcal X(P))
           =\widehat e^{-1}(h+U_v\epsilon_F).
$$
The frame product has factors $I-U_{s_k}\otimes q_k$,
$\sum d_k\lesssim E$ and $|U_{s_k}|\lesssim |p|+E$. Its deviation
from the identity is $O(\delta_p)$ uniformly in the stopping scale.
The Gram normalization costs $O(\sum_k d_k^2)=O(E^2)$ by the Gram
increment in the frame proof. Hence the same deviation holds for the
normalized frame and inverse, including the limit. Since
$|\epsilon_F|\lesssim E|h|$ along the segment inside $J$,
$$
 |r\vartheta-h|\lesssim\delta_p |h|                                  \tag{E2}
$$
globally for the pair of times.

Let $\mathscr E_c=e_c^P+e_c^R$ use the two **full** frame columns,
$\kappa_c=(e_c s_j)(P)$, $K_j=\mathbf D^{s_j}e^{(j)}$ and
$\mathcal B_\infty(Q')=\mathcal P_v(q(Q'))e(Q')$ for $Q'=P,R$.
The following computation keeps the derivative of the projection.
$$
 \begin{aligned}
 r\widehat e\,\mathscr E_c\vartheta
   ={}&(\mathcal B_\infty(R)-\mathcal B_\infty(P))_c
       -K_j(e_c)(P)\,r\vartheta+a_v^2 H_v\kappa_c\,\epsilon_F .
 \end{aligned}                                                     \tag{E3}
$$
Indeed $\mathscr E_c\epsilon_F=(q(R)-v)(e_c(R))-
(q(P)-v)(e_c(P))-\kappa_c(h)$.
In differentiating $\widehat e\,r\vartheta=h+U_v\epsilon_F$ use the connection formula
$e_c\widehat e=K_j(e_c)-(U_v\otimes\kappa_c)\widehat e$ at $P$.
The corresponding $U_v\kappa_c(h)$ cancels the term with opposite
sign in $U_v\mathscr E_c\epsilon_F$. Differentiating
$\mathbf g_v U_v=\ell+v$ gives
$dU_v[\kappa_c]+U_v\kappa_c(U_v)=a_v^2 H_v\kappa_c$.
These cancellations apply to every time component.

For $|h|\le C_0r$ let $I_*=[t,t']_*$ and set
$$
 S=\sqrt r\,(B(t)+B(t'))+\mathcal I(I_*)^{1/2}.
$$
By the frame estimate and Cauchy–Schwarz at each time,
$$
 \|\partial_{t,x}s_j\|_\infty\lesssim
 \sum_k\min(\mu_k,\mu_j)d_k\lesssim r^{-1/2}B,\qquad
 H_{>j}:=\sum_{k>j}d_k\lesssim\sqrt r B,\qquad
 \|K_j\|_\infty+\|\mathbf D e\|_\infty\lesssim B^2.                \tag{E4}
$$
Here $\partial_t s_j=\mathsf S_j(A^i(q)\partial_i q)$ is the actual
derivative from the exact solved rows. In particular
$\mathsf S_j(A^i(q)\partial_i q_k)$ for $k>j$ is a spatial divergence
of $\mathsf S_j(A^i(q)q_k)$ minus
$\mathsf S_j((\partial_iA^i(q))q_k)$. The cutoff kernel has derivative
$L^1$ norm and undifferentiated $L^{3/2}$ norm both $O(\mu_j)$.
With $\|\partial_x q\|_3\lesssim E$ this costs $O(\mu_j d_k)$
even for high inputs returning to the ball. Use of the solved equation
directly on $s_j$ would omit these terms.

Go first in space at $t$, then in time at $y'$. Along this path
$\int|\partial s_j|\,|dy|\lesssim_{C_0}S$,
$\sup|s_j-v|\lesssim_{C_0}S$ and $\int B^2\,|dy|\lesssim_{C_0}S^2$.
Also $\int H_{>j}\,|dy|\lesssim_{C_0}rS$ by (E4)
and Cauchy–Schwarz in time. Integrating $q-v$ gives
$|\epsilon_F|\lesssim_{C_0}rS$. Thus the last two terms in (E3)
cost at most $C_{C_0}S^2$.

To compare the two endpoints freeze $v$ and put
$\mathcal B_k=\mathcal P_v(s_k)e^{(k)}$. At the stopping scale (E1) gives
$$
 \partial_\alpha\mathcal B_j
  =\mathcal P_v(s_j)K_{j,\alpha}
    +a_{s_j}^2H_v(v-s_j)\otimes((\partial_\alpha s_j)\circ e^{(j)}).
$$
Integration on the same path costs $O_{C_0}(S^2)$.
For the tails write $e^{(k)}=Y_k C_k$ with
$C_k=(m^{-1}Y_k^T\mathbf g_{s_k}Y_k)^{-1/2}$. At either endpoint,
(E1) and the step for $Y_k$ give
$$
 \begin{aligned}
 \mathcal B_k-\mathcal B_{k-1}
   ={}&a_{s_k}^2 H_v(v-s_k)\otimes(q_k\circ Y_{k-1}C_{k-1})\\
      &+\mathcal P_v(s_k)Y_k(C_k-C_{k-1}).
 \end{aligned}                                                     \tag{E5}
$$
The Gram increment is $-a_{s_k}^2(q_k\circ Y_{k-1})^T
(q_k\circ Y_{k-1})$ in row notation, so $|C_k-C_{k-1}|\lesssim d_k^2$.
At each endpoint $|s_k-v|\le |s_j-v|+H_{>j}\lesssim_{C_0}S$
for every $k>j$. Summing (E5) costs $O_{C_0}(S^2)$ there.
Dividing (E3) by $r$ proves
$$
 |\mathscr E_c\vartheta|
 \lesssim_{C_0} B(t)^2+B(t')^2+r^{-1}\mathcal I(I_*) .             \tag{E6}
$$
This proof uses the full connection, including skew components,
in (E3) and the path derivative. The symmetric deformation tensor
alone controls its contraction against a symmetric stress and gives
no such component estimate.

## An exact scale test

Assume the admissible family contains $p=0$. Write $M=\mu_j$,
$A=\eta M^{1/2-\gamma}$ with fixed sufficiently small $\eta>0$.
Use $F(0)=0$, $\partial_t F(0,x)=A V_*(Mx)$ where $V_*$ is real
Schwartz with smooth even nonnegative Fourier transform supported
strictly in $2<|\xi|<4$, normalized by $V_*(0)=1$. Take the Fourier
density positive on an open set so $|V_*(z_0)|<1$ for every
$z_0\ne0$ by strict triangle inequality.

For an interval of the required size first solve in scaled variables
$(s,y')=(Mt,Mx)$ with initial slope $(A V_*,0)$. In the
[frame series](../tex/frame.tex), Section 3.1, replace the factor
$2^{1-n}$ by $\lambda_*^{1-n}$ with $\lambda_*=e^5$, frequency radius $4$ and
$\eta_0=\|(A V_*,0)\|_{H^{1+\gamma}}$. The same induction gives
$$
 \operatorname{supp}\widehat v_n\subset\{|\xi|\le4n\},\qquad
 \|v_n(s)\|_{H^{1+\gamma}}\le
 \eta_0 \lambda_*^{1-n} n^{-2} e^{4n|s|}.
$$
In fact the derivative factor $4n$ cancels upon time integration.
The composition sum of $\prod n_i^{-2}$ at length $m'$ is bounded
by $C_1^{m'-1}n^{-2}$ by iteration of the two-factor split at $n/2$.
The induction now needs $\sum_{m'\ge2}C^{m'}(\lambda_* C_1\eta_0)^{m'-1}\le1$.
Taking $\eta$ small achieves this uniformly. For $|s|\le1$ there
is geometric decay in $n$ even after any fixed number of spatial
derivatives. The limiting slope $\widetilde q$ is $O(A)$ at each
fixed spatial Sobolev order, smooth by the solved rows and compatible
by their mixed equations. Thus $F(t,x)=M^{-1}\widetilde F(Mt,Mx)$
is an exact solution on either $J=[0,r]$ or $J=[-r,0]$,
$E\lesssim M^{\gamma-1/2}A\lesssim\eta$. Using only the original
$2^{1-n}$ majorant at radius $4M$ would give too short an interval.

At the initial face $s_j=0$ and $\widehat e=I_4$ everywhere.
Here $\partial_t q_{\rm t}=0$ and $\partial_t q_{\rm sp}=\partial_x q_{\rm t}$,
so $\partial_t s_j=0$. The same holds at all lower cutoffs and
$K_j=0$. All steps are diagonal and preserve the spatial columns.
The normalized full time column is
$e_0=(1-A^2 V_*(Mx)^2)^{-1/2}\partial_t$. At $P=(0,0)$ the
unprojected ambient tail in column zero has $\nu_0$ coefficient
$A/\sqrt{1-A^2}$. Its projection has time coefficient
$(1-A^2)^{-1/2}-1\asymp A^2$ and zero normal component. Thus an
unprojected $O(r B(0)^2)$ estimate fails. Indeed only blocks
$j+1,j+2$ can contribute and $B(0)^2\asymp M A^2$ by reconstruction
and the uniform cutoff kernel bounds.

For $R=(0,z_0/M)$ with $0<|z_0|\le C_0$, (E3) gives
$$
 r\mathscr E_0\vartheta^0
 =(1-A^2 V_*(z_0)^2)^{-1/2}-(1-A^2)^{-1/2}.
$$
Its absolute value is comparable to $A^2$ for fixed $z_0$.
All spatial columns give zero here. Hence (E6) attains the
$M A^2$ scale even with $\mathcal I(I_*)=0$.

One can also put $R=(\iota\sigma/M,z_0/M)$ at a fixed point with
$\zeta(\sigma)\psi(z_0)\ne0$ in the profiles below, using the
corresponding interval. On the scaled graph the nonlinear part of
the solved system is $O(A^3)$ in $H^{1+\gamma}$ since at $p=0$
the change in its matrices is quadratic. The linear group is unitary
there, so
$q_{\rm t}(R)=A(\cos(\sigma|D|)V_*)(z_0)+O(A^3)$.
The Fourier integral has modulus at most $\cos(1/16)<1$ by the
support and positivity. At every time, the scaled $L^2$ and $H^3$
bounds give $d_l\lesssim A\min((\mu_l/M)^{3/2},(M/\mu_l)^{3/2})$
by Bernstein, using $H^3$ only above $M$. Consequently
$B^2\lesssim MA^2$ and $e-I_4=O(A^2)$ by the product and Gram
formulas. Orthonormality yields $e_0^0=1+q_{\rm t}^2/2+O(A^4)$.
Still $r\vartheta=h$ and $r\mathscr E_0\vartheta^0=e_0^0(R)-e_0^0(P)$
by the vanishing at $P$. Thus the same order is attained on the
support for both signs. This tests the simultaneous derivative only.

## Graph adjoint and mean correction

Use $\iota=+1$ on the first closed half $J^+$ and $\iota=-1$
on the second $J^-$. Both definitions apply independently at the
midpoint. Let $\zeta$ and $g_*$ be the smooth nonnegative unit
integral functions of the card, supported compactly in $(1/32,1/16)$
and $|z|<1/4$ respectively, with $g_*$ even.
Put $\psi=-\Delta g_*$, $K^\iota(\theta)=
\zeta(\iota\theta^0)\psi(\theta_{\rm sp})$, $K_*^\iota$ the same
with $g_*$, $Z=r^{-4}K^\iota(\vartheta)$ and
$Z_*=r^{-4}K_*^\iota(\vartheta)$. Write $Z^0,Z_*^0$ for the
corresponding flat kernels at $h/r$.

On the support of any of the four kernels or their derivatives,
$$
 |h|<r/3,\qquad r/64<\iota\tau<r/8.                               \tag{E7}
$$
In fact the profile radius is at most $\sqrt{17}/16$.
Apply (E2) with the distortion constant times $\delta_p$ at most
$1/32$ to bound $|h|/r$, then use the time component of (E2).
For the first half $t'$ lies at least $r/64$ past the lower face
and at least $|J|/2-r/8\ge3r/8$ short of the upper face.
For the second half these two margins interchange. This holds
through the output faces even when $r=|J|$. It is the full interval
$J$ that supplies the input.

For $dR=dt'\,dy'$ define
$$
 \mathcal N=\int Z\,dV_{\mathbf g}(R),\quad
 \mathcal N_*=\int Z_*\,dV_{\mathbf g}(R),\quad
 \alpha=\mathcal N/\mathcal N_*,\quad
 \mathcal K=Z-\alpha Z_*,\quad
 \mathcal T f(P)=\int\mathcal K(P,R) f(R)\,dV_{\mathbf g}(R).
$$
The integrations use all $R$ with $t'\in J$.
The flat integrals in $dR$ are zero and one by (E7) and
$\int\psi=0$. On the union of supports,
$|\vartheta-h/r|\lesssim\delta_p$ and
$\varrho_q(R)=1+O(\delta_p)$ by the current module.
The mean value theorem gives
$|\mathcal N|+|\mathcal N_*-1|\lesssim\delta_p$.
Hence $\mathcal N_*\ge1/2$, $|\alpha|\lesssim\delta_p$ and
$$
 \begin{aligned}
 \int\mathcal K\,dV_{\mathbf g}(R)&=0,\qquad
 \int(\varrho_q(R)\mathcal K-Z^0)\,dR=0,\\
 |\varrho_q(R)\mathcal K-Z^0|&\lesssim
       \delta_p r^{-4}\mathbf1_{|h|<r/3}.
 \end{aligned}                                                     \tag{E8}
$$

The formal adjoint on the input in graph volume is
$$
 e_c^\dagger=-e_c-\operatorname{div}_{\mathbf g}e_c,\qquad
 \operatorname{div}_{\mathbf g}e_c
   =\varrho_q^{-1}\partial_\alpha(\varrho_q e_c^\alpha)
   =\mathbf D_\alpha e_c^\alpha .
$$
Its zeroth order term costs $CB(t')^2$ by (E4). Separately
differentiating the density and estimating $\partial e_c$ would
lose this cancellation. For the real averaging kernel the adjoint
integrates $\mathcal K(P,R)$ against the test in $dV_{\mathbf g}(P)$
over the output half. We move only the input field $e_c^R$.
For any kernel $Z'$ used here let
$$
 \mathfrak C_c Z'=\mathscr E_c Z'
             +(\operatorname{div}_{\mathbf g}e_c)(R) Z'.
$$
No boundary arises in $R$ by (E7) and compact spatial support at
fixed $P$. Thus
$e_c^P\int Z' dV_{\mathbf g}(R)=\int\mathfrak C_c Z' dV_{\mathbf g}(R)$.
Derivatives in $P$ are in increasing coordinate time, one-sided
on each output half at its endpoints.

Define
$$
 A_r(t)=r^{-1}\int_{J\cap[t-r,t+r]} B(s)^2\,ds,\qquad
 \mathcal W(t,\tau)=B(t)^2+B(t+\tau)^2+A_r(t).
$$
For $Z,Z_*$ the bound (E6) on the support first gives the segment
cost $r^{-1}\mathcal I(I_*)$, now bounded by $A_r(t)$. Accordingly
$|\mathfrak C_c Z|+|\mathfrak C_c Z_*|\lesssim
r^{-4}\mathbf1_{|h|<r/3}\mathcal W(t,\tau)$ on $t,t+\tau\in J$.
Integrating the $B(t+\tau)^2$ term over the displacement costs
at most $C A_r(t)$ since the spatial volume is $O(r^3)$. Therefore
$$
 \begin{aligned}
 |e_c\mathcal N|+|e_c\mathcal N_*|&\lesssim B(t)^2+A_r(t),\\
 e_c\alpha&=(e_c\mathcal N-\alpha e_c\mathcal N_*)/\mathcal N_*,
 \qquad |e_c\alpha|\lesssim B(t)^2+A_r(t),\\
 \mathfrak C_c\mathcal K
   &=\mathfrak C_c Z-\alpha\mathfrak C_c Z_*-(e_c\alpha) Z_*,\\
 |\mathfrak C_c\mathcal K|&\lesssim
        r^{-4}\mathbf1_{|h|<r/3}\mathcal W(t,\tau).
 \end{aligned}                                                     \tag{E9}
$$
For the commutator order $[e_c,\mathcal T]=e_c\mathcal T-\mathcal T e_c$
integration by parts gives the **plus** divergence above. Since
$\mathcal T1=0$ on each closed half,
$\int\mathfrak C_c\mathcal K\,dV_{\mathbf g}(R)=0$ as well.
Testing constants uses only the compact input support for each $P$.
We obtain the two difference formulas
$$
 \mathcal T f=\int\mathcal K\,\delta_h f(P)\,dV_{\mathbf g}(R),
 \qquad
 [e_c,\mathcal T]f
   =\int\mathfrak C_c\mathcal K\,\delta_h f(P)\,dV_{\mathbf g}(R),
 \qquad \delta_h f(P)=f(P+h)-f(P).                                 \tag{E10}
$$

## Fixed translations and both equations

Let $w_{ab}=\Theta(e_a,e_b)$. The scalar source for column $b$ is
the undensitized pair
$$
 \begin{aligned}
 \mathcal S_b&=(m^{ca}e_c w_{ab},\,e_c w_{ab}-e_a w_{cb})
             =(m^{ca}M_{ca,b},\,M_{ca,b}-M_{ac,b}),\\
 M_{ca,b}&=\Theta(\mathbf D_{e_c}e_a,e_b)+\Theta(e_a,\mathbf D_{e_c}e_b).
 \end{aligned}
$$
This uses minimality and Codazzi as in the [source module](../tex/source.tex).
The frame derivatives in both slots require (E4).
Use the source increments there with density choice one and the field
increments of [translations](../tex/translations.tex). On each slice,
with $\beta_l(t)=\mu_l\|q_l\|_2+\sum_\alpha\|\partial_\alpha q_l\|_2$,
$$
 \begin{aligned}
 \|\Delta_l w\|_2+\mu_l^{-1}\|\partial_{t,x}\Delta_l w\|_2
      &\lesssim\beta_l(t),\\
 \|\Delta_l\mathcal S\|_2+\mu_l^{-1}\|\partial_{t,x}\Delta_l\mathcal S\|_2
      &\lesssim B(t)^2\beta_l(t).
 \end{aligned}                                                     \tag{E11}
$$
In the increments the form has its algebraic solved time row, while
the connection uses the actual cutoff time derivative. The differentiated
source estimate includes $\partial_t^2s_l$ and its low spatial outputs.
No additional evolution for $s_l$ or $w$ is assumed.

Fix $|h|\le r$ and set $J_\tau=J\cap(J-\tau)$. For $l\le j$
write $\delta_h\Delta_l f=\int_0^1 h^\alpha
(\partial_\alpha\Delta_l f)(P+\lambda h)\,d\lambda$.
Spatial shifts preserve $L^2$. For either sign of $\tau$,
$J_\tau+\lambda\tau\subseteq J$ with translation Jacobian one.
For $l>j$ use both values, including both endpoints for the source
time integral. Thus (E11) gives
$$
 \begin{aligned}
 \sup_{J_\tau}\|\delta_h w\|_2&\lesssim D_j,\\
 \int_{J_\tau}\|\delta_h\mathcal S(t)\|_2\,dt
 &\lesssim\sum_{l\ge0}\min(1,r\mu_l)
       \int_J B(t)^2\beta_l(t)\,dt
 \le\mathcal I(J)D_j .
 \end{aligned}                                                     \tag{E12}
$$
An empty integration set costs zero. This is an absolute sum in
the input steps. They can have arbitrarily low spatial outputs.
Only after these bounds do we integrate in $h$.

For $V=\mathcal T w$, (E8), (E10) and (E12) give by Minkowski
$$
 \begin{aligned}
 \sup_{J^\iota}\|V\|_2&\lesssim D_j,\qquad
 \|\mathcal T\mathcal S\|_{L^1_{J^\iota}L^2_x}\lesssim\mathcal I(J)D_j,\\
 \sup_{t\in J^\iota}
 \left\|V(t)-\int\zeta(s)\,\psi_r*w(t+\iota rs)\,ds\right\|_2
 &\lesssim\delta_p D_j,\qquad \psi_r(z)=r^{-3}\psi(z/r).
 \end{aligned}                                                     \tag{E13}
$$
The last assertion uses the zero integral of the difference in $dR$
and evenness of $\psi$. For $\iota=-1$ the reversed time limits
cancel the sign of the Jacobian. No density is inserted into
$\mathcal S$ a second time.

The commutator with the differentiated kernel satisfies
$$
 \begin{aligned}
 \|[e_c,\mathcal T]w\|_{L^1_{J^\iota}L^2_x}
 &\lesssim r^{-4}\int_{|h|<r/3}
  \int_{J^\iota\cap J_\tau}\mathcal W(t,\tau)
                    \|\delta_h w(t)\|_2\,dt\,dh\\
 &\lesssim \mathcal I(J)
     \left(\sum_{l\le j}2^{l-j}b_l+\sum_{l>j} b_l\right).
 \end{aligned}                                                     \tag{E14}
$$
Indeed at each fixed $\tau$ the three coefficients cost respectively
$\mathcal I(J),\mathcal I(J),2\mathcal I(J)$ by restriction, translation
and Fubini. The four-dimensional displacement volume pays $r^{-4}$.
Taking the displacement supremum inside the time integral for the
source would require more than (E12). There is no orthogonality
premise on $\mathcal T$. As a numerical check, conjugating the
coefficient sum of (E14) by $\mu_j^\gamma$ gives diagonals
$2^{-(1-\gamma)(j-l)}$ for $l\le j$ and $2^{-\gamma(l-j)}$ for
$l>j$ acting on $\mu_l^\gamma b_l$. They sum uniformly by shifts
in $\ell^2$, with the time suprema still inside $b_l$ and the ball
$l=0$ retained. This check controls the errors only.

Reassemble $G_b=V_{ab}(e^{-1})^a{}_\alpha\,dy^\alpha$ at $P$.
With $\mathcal S_b=(\mathcal S_{{\rm tr},b},\mathcal S_{{\rm curl},ca,b})$
the two commutations read
$$
 \begin{aligned}
 \mathbf D^\alpha G_{b,\alpha}
   &=\mathcal T\mathcal S_{{\rm tr},b}
        +m^{ca}\big([e_c,\mathcal T]w_{ab}-G_b(\mathbf D_{e_c}e_a)\big),\\
 dG_b(e_c,e_a)
   &=\mathcal T\mathcal S_{{\rm curl},ca,b}
      +[e_c,\mathcal T]w_{ab}-[e_a,\mathcal T]w_{cb}\\
   &\quad-G_b(\mathbf D_{e_c}e_a)+G_b(\mathbf D_{e_a}e_c).
 \end{aligned}                                                     \tag{E15}
$$
Here $\mathbf D_{e_c}G_b$ evaluated on $e_a$ subtracts
$G_b(\mathbf D_{e_c}e_a)$. The curl subtracts the bracket by
torsion freeness. Both coframe corrections cost $CB(t)^2\|V(t)\|_2$
in $L^2_x$. Coordinate and frame component norms are uniformly
equivalent. Thus for $\mathcal L G_b=(\mathbf D^\alpha G_{b,\alpha},dG_b)$,
$$
 \sum_b\|\mathcal L G_b\|_{L^1_{J^\iota}L^2_x}\lesssim\mathcal I(J)D_j. \tag{E16}
$$

## The two masses on one closed half

Fix the choice of $\iota$ throughout the half. For this graph and
fixed $j$ the averaged columns are smooth locally through the faces
with $G,\partial_{t,x}G$ continuous into $L^2_x$. Indeed the kernels
and any fixed finite number of derivatives are bounded there with
(E7), using the fixed graph's higher norms, the lower bound on
$\mathcal N_*$ and bounded slope differences on the support.
Derivatives in $P$ at fixed $R$ leave the input $w(R)$ unchanged.
Integrating these bounds against $|w(R)|$ on $J$ and a spatial
ball of radius $r$ about $x$ gives finite $L^2_x$ norms by Young.
The next derivative gives continuity through both ends.
No such higher norm enters the quantitative estimates.

For each column set
$S[G_b]=G_b\otimes G_b-\tfrac12\mathbf g H_q(G_b,G_b)$,
$\mathfrak j^\alpha=-\sum_b S[G_b]^\alpha{}_\beta e_0^\beta$,
$\mathcal M(t)=2\sum_b\int_{\Sigma_t}S[G_b](T,e_0)\,d\mu_g$.
From the [current identity](../tex/current.tex) with
$f_b=\mathbf D^\alpha G_{b,\alpha}$,
$$
 \begin{aligned}
 \varrho_q^{-1}\partial_\alpha(\varrho_q\mathfrak j^\alpha)
  &=-\sum_b\left(V_{0b} f_b+G_b^\alpha e_0^\beta(dG_b)_{\alpha\beta}
                    + S[G_b]^\alpha{}_\beta\mathbf D_\alpha e_0^\beta\right),\\
 2\varrho_q\mathfrak j^0
  &=\varrho_q\sum_b\left(e_0^0 |V_{\cdot b}|^2
                     -2V_{0b}\sum_i e_i^0 V_{ib}\right)
   =|V|^2+O(\delta_p)|V|^2 .
 \end{aligned}                                                     \tag{E17}
$$
Only the symmetric derivative contracts with the stress here.
Since $n\mathfrak j^0=\sum_b S[G_b](T,e_0)$, the second line
integrates in $dx$ to $\mathcal M$. The initial and terminal time
densities have opposite signs in the divergence formula. The
spatial cutoff error tends to zero by the finite $L^2$ bound.
Consequently, for $\eta'>0$,
$$
 \begin{aligned}
 |\sqrt{\mathcal M(t)}-\|V(t)\|_2|&\lesssim\delta_p\|V(t)\|_2,\\
 |\partial_t\sqrt{\mathcal M(t)+(\eta')^2}|
    &\lesssim B(t)^2\|V(t)\|_2+\sum_b\|\mathcal L G_b(t)\|_2 .
 \end{aligned}                                                     \tag{E18}
$$
The first line is immediate also when both terms vanish. For the
second line the divergence bounds $|\mathcal M'|$ by the right
side times $C\|V\|_2$, and $\sqrt{\mathcal M+(\eta')^2}\gtrsim\|V\|_2$.
Integrate the absolute derivative between either ordered pair of
times and take $\eta'\downarrow0$. This gives an absolutely continuous
square root through zero masses without division by them.

For clarity, if $\mathcal M(t_*)=0$ then $G(t_*)=0$ and all
its spatial derivatives vanish there. Thus for each column,
$\partial_t G_{b,i}=(dG_b)_{0i}$ and
$H_q^{00}\partial_tG_{b,0}+H_q^{0i}\partial_tG_{b,i}=f_b$ at $t_*$.
In particular $\|\partial_t G(t_*)\|_2\lesssim\sum_b\|\mathcal L G_b(t_*)\|_2$.
With $\mathcal M_{t_*}[\,\cdot\,]$ the frozen face quadratic form,
$L^2$ differentiability and continuity of its coefficients give
$$
 \sqrt{\mathcal M(t_*+s)}
    = |s|\left(\sqrt{\mathcal M_{t_*}[\partial_t G(t_*)]}+o(1)\right).
$$
The right derivative takes the positive sign and the left derivative
the negative sign, using only the available side at an endpoint.
A two-sided derivative at such a zero is unnecessary.

Now use (E13), (E16) and (E18) on the interval between $s,t\in J^\iota$.
Comparing each end separately gives
$$
 \big|\|V(t)\|_2-\|V(s)\|_2\big|
     \lesssim(\delta_p+\mathcal I(J))D_j .                         \tag{E19}
$$
In particular the coefficient of the starting norm is exactly one
in either direction. No frequency-dependent subdivision is used.

## Remaining step and checks

Equations (E13), (E16), (E19) give (L18.2). There are two one-sided
traces at the midpoint from the two kernels. The first missing
comparison after (E13), in the notation of [L2.C](L2.md), is
$$
 \left\|\int\zeta(s)\,\psi_r*
 \big(w(t+\iota rs)-e^{\iota rs\mathcal D}w(t)\big)\,ds\right\|_2
    \stackrel{?}{\lesssim}\delta_p D_j,\qquad
 \mathcal D f=(\operatorname{div}_x f_{\rm sp},\partial_x f_0)
$$
on each column. Matching the flat norms, annular inversion, the
output ball and $r>|J|$, then summation and propagation from a
trace remain for subsequent modules. The argument avoids the failed absolute spatial
commutator of the reconstruction module, eq:rec-failed. It proves no
general existence or low regularity limit theorem.

This is an independent derivation for later referee review. The
following versions were read, with SHA-256 prefixes. The two L2
files supplied claims to test only. No paper import was needed.

The local command `python -B tms-3d-lower/tools/check.py` passed from
the parent directory. As a separate arithmetic check, exact rational
matrix inversion verified the last identity in (E1) and the derivative
of $U_v$ used in (E3) with $\ell_i=\epsilon_i(i+1)/13$,
$v_i=(i-2)/41$, $\sigma_i=\epsilon_i(3-i)/37$ for $0\le i\le3$,
all 16 sign choices and each of the four coordinate derivative
covectors. These checks test consistency and algebra only.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L18.md) | (L18.1)–(L18.2) | 9308417FB391 |
| [Conventions](../notes/notation.md) | Plane chart and spatial blocks | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | Section 1, eq:frame-main, eq:frame-projection, eq:frame-recurrence, eq:frame-normalization, eq:frame-series | B24472725A08 |
| [Source](../tex/source.tex) | eq:src-solved, eq:src-slots, eq:src-form, eq:src-main | 002E316EA05A |
| [Translations](../tex/translations.tex) | eq:tr-increment, eq:tr-difference, eq:tr-average | 1738BD775796 |
| [Current](../tex/current.tex) | eq:cur-first, eq:cur-div, eq:cur-linear, eq:cur-comparison, eq:cur-one | 726E074326D3 |
| [Reconstruction](../tex/reconstruction.tex) | eq:rec-coeff, eq:rec-main, eq:rec-failed | A3C6ECB7473C |
| [L2](L2.md) | A–B and next comparison in C | 585378C78709 |
| [L2 synthesis](L2-04-result.md) | (2)–(6), half-interval comparison | D13B131FD99B |
