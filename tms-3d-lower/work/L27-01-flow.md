# L27-01 · Smooth flow on the original slices

25 December 2026 · [L27](L27.md) · Independent derivation and self-check

Both (L27.1) and (L27.2) hold. For the same compatible data the
$C_tL^2_x$ difference of two cutoffs gains a full derivative over
the residual estimate. Both rates are sharp. Only the continuation
step uses propagation estimates for given exact graphs.

## Equation and coefficient ball

Write $X=(\tau,z)$, $m_{\rm flat}=\operatorname{diag}(-1,1,1,1)$,
$Q(P)=1+m_{\rm flat}^{-1}(P,P)$, $\phi=c_0+p\cdot X+f$,
$|p|\le A_1$, $Q_p=Q(p)\ge q_1>0$. Put $p'=p_{\rm sp}$,
$D_p=(I_3+p'p'^T)^{1/2}$, $\beta_p=p_0D_p^{-2}p'$ and
$n_p=\sqrt{Q_p}/\det D_p$. Completing the square gives
$$
 y=C_pX=(n_p\tau,D_p(z+\beta_p\tau))=(t,x),\qquad
 C_p^Tm_{\rm flat} C_p=m_{\rm flat}+p\otimes p .
$$
The matrices $C_p^{\pm1}$ are uniformly bounded. The time slices
and their orientation are fixed. Take $F=f\circ C_p^{-1}$,
$q=d_yF$, $\ell=C_p^{-T}p$, $P(v)=p+C_p^Tv$ and
$$
 \mathbf g_v=m_{\rm flat}+\ell\otimes v+v\otimes\ell+v\otimes v,
 \quad H_v=\mathbf g_v^{-1},\qquad
 \varrho_v=\sqrt{Q(P(v))/Q_p}.
$$
The graph metric pulls back to $\mathbf g_q$, with determinant
$-\varrho_q^2$. With $T=-nH_qdt$, $n=(-H_q^{00})^{-1/2}$,
$\partial_t=nT+\beta_{\rm sh}$ one has
$\beta_{\rm sh}^i=n^2H_q^{0i}$,
$H_q^{ij}=g^{ij}-n^{-2}\beta_{\rm sh}^i\beta_{\rm sh}^j$ and
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$,
$d\mu_g=\sqrt{\det g}\,dx$. Use positive component norms in
$dx,dt$ below. Translating the face to zero, physical perturbation
traces $(f_0,f_1)$ give $F_0(x)=f_0(D_p^{-1}x)$,
$F_1(x)=n_p^{-1}(f_1-\beta_p\cdot\partial_z f_0)(D_p^{-1}x)$.

Differentiating $P\mapsto Q(P)^{-1/2}m_{\rm flat}^{-1}P$ gives
$Q(P)^{-1/2}(m_{\rm flat}+P\otimes P)^{-1}$ by the rank-one
inverse formula. Thus the physical divergence of this flux equals
$Q(P(q))^{-1/2}H_q^{\alpha\beta}\partial_\alpha q_\beta$.
Setting it to zero and using the mixed rows of $dq=0$ gives
$$
 \begin{aligned}
 \partial_t q&=\mathsf A^i(q)\partial_i q,\qquad
 \mathsf A^i(v)=
 \begin{pmatrix}
 -2H_v^{0i}/H_v^{00}&-H_v^{ij}/H_v^{00}\\
 \delta_l^i&0
 \end{pmatrix},\\
 \mathsf S(v)&=\operatorname{diag}(-H_v^{00},(H_v^{lj})),\quad
 \mathsf B^i(v)=\mathsf S(v)\mathsf A^i(v)=
 \begin{pmatrix}2H_v^{0i}&H_v^{ij}\\ H_v^{li}&0\end{pmatrix}.
 \end{aligned}                                                     \tag{1}
$$
Symmetry requires precisely the indicated spatial block given
the first diagonal entry and zero mixed entries of $\mathsf S$.
Using $g^{-1}$ there loses the shift square. Before normalization,
the physical spacetime inverse has spatial block $I-p'p'^T/Q_p$
at the plane, with eigenvalue $(1-p_0^2)/Q_p$ along $p'\ne0$.
For instance $(p_0,p')=(\sqrt 2,(2,0,0))$ gives $Q_p=3$ and
eigenvalue $-1/3$ when allowed by the plane bounds.

After normalization $H_0=m_{\rm flat}^{-1}$. Choose $0<r<1/2$
so on $|v|\le 2r$ we have $Q(P(v))\ge Q_p/2$ and
$I/2\le\mathsf S(v)\le2I$ uniformly by compactness. For
$C=H,\mathsf S,\mathsf A^i,\mathsf B^i$, all coefficient
derivatives of fixed orders are bounded there, and
$$
 |d_v C[h]|\lesssim (|p|+|v|)|h|,\qquad
 d_v H[h]=-H_v\big((\ell+v)\otimes h+h\otimes(\ell+v)\big)H_v .
 \tag{2}
$$
Constants allow $A_1,q_1$, fixed profiles and displayed orders.
Use real smooth data $F_0,F_1$ with
$q_*=(F_1,\partial_x F_0)\in H^\infty=\bigcap_{j\ge0} H^j$,
$\|q_*\|_\infty\le r/2$, $M_j=\|q_*\|_{H^j}$. A constant of
height is free. No $L^2$ height is assumed.

## Fixed cutoff first

Use $D_x=-{\rm i}\partial_x$, $J=J_R=\chi(D_x/R)$ for $R>0$,
with $\chi$ smooth, real, even, equal to one on the unit ball and
zero outside the ball of radius two. Its kernel $K_R=R^3K(Rx)$
is real with $\|K_R\|_1\lesssim1$,
$\||x|K_R\|_1\lesssim R^{-1}$. For $R\ge1$ the evolution is
$$
 v(0)=Jq_*,\qquad \partial_t v=J(\mathsf A^i(v)\partial_i Jv),
 \qquad v=v_R .                                                    \tag{3}
$$
For construction extend $\mathsf A^i$ smoothly and boundedly by
cutting off in $|v|<2r$ with multiplier one on $|v|\le r$.
Work in the closed real $L^2$ subspace supported in Fourier space
in $|\xi|\le2R$. The right side $\mathcal F_R$ lies there.
Fourier Cauchy–Schwarz gives $\|w\|_\infty\lesssim R^{3/2}\|w\|_2$
on this subspace. Hence
$$
 \|\mathcal F_R(v)\|_2\lesssim R\|v\|_2,\qquad
 \|\mathcal F_R(v)-\mathcal F_R(w)\|_2
 \lesssim R(1+R^{3/2}\|w\|_2)\|v-w\|_2 .
$$
On paths within distance one of the initial value in $C_tL^2_x$,
take the half-length times each resulting size and Lipschitz
bound at most $1/2$. Time integration plus the initial value
then iterates to a unique fixed point by geometric convergence.
The linear growth bound gives $\|v(t)\|_2\le e^{CR|t|}\|v(0)\|_2$,
so this extended system can restart uniformly on bounded times
at fixed $R$. Fourier support gives $C^1_t H^j$ for every $j$,
and differentiation of (3) gives all time derivatives. We show
below that the extension is inactive on the required interval.

## Integer products and the full energy derivative

Write $\partial_x^j$ for an array of spatial derivatives. For
$W$ an array in $H^\infty$, $d\ge1$, let
$Z_0=\|W\|_\infty$, $Z_j=\|\partial_x^j W\|_{2d/j}$ for
$1\le j\le d$. Then
$$
 Z_j\lesssim_d Z_0^{1-j/d}Z_d^{j/d}.                              \tag{4}
$$
Indeed for $0<j<d$, $b=2d/j$, integrate one derivative of
$\partial_x^jW$ by parts against $|\partial_x^j W|^{b-2}\partial_x^jW$.
The absolute bound for $Z_j^b$ is
$C_d\int|\partial_x^{j-1}W|\,|\partial_x^j W|^{b-2}
|\partial_x^{j+1}W|\,dx\le C_d Z_{j-1}Z_j^{b-2}Z_{j+1}$
by Hölder. Thus
$\log Z_j-\tfrac12j(d-j)\log C_d$ is convex in $j$ and lies
below its endpoint chord. Any zero norm forces $W=0$ by
Plancherel. Start with compact smooth arrays and multiply a
general array by smooth expanding spatial cutoffs. Convergence in
$H^{d+2}$ implies convergence of all displayed norms by Fourier
Cauchy–Schwarz and interpolation between $L^2$ and $L^\infty$.

On $|v|\le r$ put $V=\|v\|_\infty$, $G=\|\partial_xv\|_\infty$,
$D=|p|+V$. Equation (3) and the two $L^1$ kernels give
$$
 \|\partial_t v\|_\infty\lesssim G,\qquad
 \|\partial_{t,x}C(v)\|_\infty\lesssim DG,\qquad
 \|\partial_x^a C(v)\|_2\lesssim_a D\|\partial_x^a v\|_2
 \quad(a\ge1).                                                   \tag{5}
$$
For the last estimate, each chain term with $b$ factors of
orders $r_i\ge1$, $\sum r_i=a$, uses (4) with $d=a$
and Hölder exponents $2a/r_i$. The product costs
$V^{b-1}\|\partial_x^a v\|_2$. For $b=1$ use (2) and for
$b\ge2$ use $V^{b-1}\le V$.

Set $w=\partial_x^\alpha v$, $a=|\alpha|$. The commuted equation is
$\partial_t w=J(\mathsf A^i\partial_i Jw+G_\alpha)$ with
$$
 G_\alpha=\sum_{0<\rho\le\alpha}\binom{\alpha}{\rho}
   (\partial_x^\rho\mathsf A^i(v))\,
       \partial_i J\partial_x^{\alpha-\rho}v,\qquad
 \|G_\alpha\|_2\lesssim_a DG\|\partial_x^a v\|_2 .                 \tag{6}
$$
For $a>1$ use (4) on $\partial_x \mathsf A^i(v)$ and
$\partial_x Jv$ at $d=a-1$ with fractions
$\theta=(|\rho|-1)/(a-1)$ and $1-\theta$. Hölder and (5) cost
$$
 C_a (DG)^{1-\theta}(D\|\partial_x^a v\|_2)^\theta
          G^\theta\|\partial_x^a v\|_2^{1-\theta}.
$$
At $a=1$ use $L^\infty,L^2$ directly. At $a=0$ the sum is empty.

Self-adjointness and (1) give the exact identity with $dx$ pairing
$$
 \begin{aligned}
 \frac{d}{dt}\langle w,\mathsf S w\rangle
 &=\langle w,\partial_t\mathsf S\,w\rangle
  -\langle Jw,\partial_i\mathsf B^i\,Jw\rangle\\
 &\quad+2\langle[J,\mathsf S]w,\mathsf A^i\partial_iJw\rangle
       +2\langle J(\mathsf S w),G_\alpha\rangle .                  \tag{7}
 \end{aligned}
$$
Integration by parts with a spatial cutoff of radius $L$ costs
$O(L^{-1}\|Jw\|_2^2)$ at the boundary. In the third term
$$
 [J,\mathsf S]w(x)=\int K_R(h)(\mathsf S(x-h)-\mathsf S(x))
                             w(x-h)\,dh ,
$$
so the $L^2$ cost is $O(R^{-1}DG\|w\|_2)$. Split only the
differentiated input using $\mu_j=2^j$, $P_0=J_1$,
$P_j=J_{\mu_j}-J_{\mu_j/2}$ for $j>0$. The pairing costs
$$
 C DG\|w\|_2\!
 \sum_{\mu_j\le4R}\frac{\mu_j}{R}\|P_jw\|_2
 \lesssim DG\|w\|_2^2 .                                           \tag{8}
$$
This uses the geometric square sum and finite overlap in
Plancherel at fixed time. It includes the ball with weight $1/R$
and the whole transition annulus. Larger differentiated inputs
vanish. The other factor permits every output, including high
opposite frequencies returning to the ball. Its multiplier
difference $\chi((\xi+\zeta)/R)-\chi(\xi/R)$, field frequency
$\xi$ and coefficient frequency $\zeta$, need not be small there.

Thus for $k\ge0$ integer, with no time supremum inside a frequency sum,
$$
 E_{k,R}=\sum_{|\alpha|\le k}\langle\partial_x^\alpha v,
                \mathsf S(v)\partial_x^\alpha v\rangle
 \simeq_k\|v\|_{H^k}^2,\qquad
 |E_{k,R}'|\lesssim_k DG E_{k,R}.                                 \tag{9}
$$
The proof retains $D=V$ at $p=0$. It also works for (1) with
$J=I$ and zero outer commutator.

## A common local time and the residual

By Cauchy–Schwarz using $\int_{|\xi|>R}|\xi|^{-6}\,d\xi\lesssim R^{-3}$,
$\|(I-J)q_*\|_\infty\le C R^{-3/2}M_3$. Require
$R\ge\max(1,(8CM_3/r)^{2/3})$. Start with $V(0)\le5r/8$.
If $M_3=0$ the flow is zero. Otherwise bootstrap
$V\le7r/8$, $\|v\|_{H^3}\le A M_3$ from zero in either direction,
for $|t|\le T_*=c_* /(1+M_3)$. Fourier Cauchy–Schwarz gives
$G\lesssim\|v\|_{H^3}$ since $|\xi|\langle\xi\rangle^{-3}\in L^2$.
By (9) and (5)
$$
 \|v(t)\|_{H^3}\le C M_3 e^{CAc_*},\qquad V(t)\le5r/8+CAc_* .
$$
Fix $A>4C$, then $0<c_*\le1$ small for respective bounds
$AM_3/2$ and $3r/4$. Both improve strictly. Continuity covers
$I_*=[-T_*,T_*]$. Since $\int_{I_*}G\,dt\lesssim1$, (9) now gives
$$
 \|v_R\|_{C(I_*,H^k)}\lesssim_k M_k,\qquad k\ge0.                  \tag{10}
$$
This proves (L27.1). No time choice depends on $k$ or on
norms above $M_3$.

The lower rows are $\partial_t v_i^{\rm sp}=\partial_iJ^2v_{\rm t}$,
where $v_{\rm t}$ denotes the temporal component.
Spatial curl remains zero. In fact
$\partial_x(JF_0+\int_0^t J^2v_{\rm t}\,ds)=v_{\rm sp}$,
where the convolution with $F_0$ exists by its bounded gradient.
The mixed curl is $\partial_i(J^2-I)v_{\rm t}$.
For $m\ge1$ integer the residual satisfies
$$
 \begin{aligned}
 \mathcal R_R&=\partial_t v-\mathsf A^i(v)\partial_i v\\
 &=(J-I)(\mathsf A^i(v)\partial_i Jv)
                 +\mathsf A^i(v)\partial_i(J-I)v,\\
 \|\mathcal R_R\|_{C(I_*,L^2)}&\lesssim_m R^{1-m}M_m .           \tag{11}
 \end{aligned}
$$
Indeed $|1-\chi(\xi/R)|\lesssim_m (|\xi|/R)^{m-1}$.
For the outer multiplier differentiate the product $m-1$ times.
In each term positive orders $r_i$ on $v,Jv$ sum to $m$.
Using (4) with $d=m$ and exponents $2m/r_i$ costs at most
$C_m\|\partial_x^m v\|_2$ by bounded $V$ and the kernel estimates.
For the inner multiplier use $m$ derivatives on $v$ alone.
Taking $m=3$ proves (L27.2) with linear dependence on $M_3$.
In particular $H_v^{\alpha\beta}\partial_\alpha v_\beta
=H_v^{00}(\mathcal R_R)_{\rm t}+H_v^{0i}(\mathcal R_R)_i^{\rm sp}$.
Neither closedness nor the exact equation is available on (3).

## Comparison below both cutoffs

Write $v=v_R$, $\widetilde v=v_{R'}$, $L_0=\min(R,R')$,
$\Pi=J_{L_0/4}$, $w=v-\widetilde v$, $z=J_Rv-J_{R'}\widetilde v$
and $d=\Pi w=\Pi z$. Here $\Pi J_R=\Pi J_{R'}=\Pi$ because the two
larger symbols are one on the support of $\Pi$. For $m\ge1$ set
$\eta_m=L_0^{-m}M_m$. By (10) and support,
$$
 d(0)=0,\quad \|w-d\|_2+\|z-d\|_2\lesssim_m\eta_m .
$$
Taking the common low output before subtracting gives
$$
 \partial_t d-\mathsf A^i(v)\partial_i d
 =[\Pi,\mathsf A^i(v)]\partial_i z+
 \Pi\big((\mathsf A^i(v)-\mathsf A^i(\widetilde v))\partial_i J_{R'}\widetilde v\big).
 \tag{12}
$$
In the kernel of $[\Pi,C]\partial_i z$ move $\partial_i$ off
$z(x-h)$ by parts in $h$. The two absolute majorants use
$|\partial_i K_{L_0/4}(h)|\,|h|$ and $|K_{L_0/4}(h)|$ times
$\|\partial_x C\|_\infty |z(x-h)|$. Both kernels have bounded
$L^1$ norm independent of $L_0$. Thus all of the right side costs
$C_m (G(v)+G(\widetilde v))(\|d\|_2+\eta_m)$ in $L^2$.

For $\partial_t d=\mathsf A^i(v)\partial_i d+\mathcal F$,
(7) with no outer cutoff gives
$$
 \left|\frac{d}{dt}\sqrt{\langle d,\mathsf S(v)d\rangle+\epsilon^2}\right|
 \lesssim DG(v)\|d\|_2+\|\mathcal F\|_2 .                         \tag{13}
$$
Here $\partial_t\mathsf S(v)$ still uses (3). Integrating from zero
in either direction, using $\int_{I_*}(G(v)+G(\widetilde v))\,dt\lesssim1$
and sending $\epsilon\downarrow0$ gives
$$
 \|v_R-v_{R'}\|_{C(I_*,L^2)}\lesssim_m
             \min(R,R')^{-m}M_m .                                \tag{14}
$$
Applying (13) directly to $w$ with the two residuals in (11)
would leave $T_* L_0^{1-m} M_m$ in addition to the initial error.

For fixed data (14) and Fourier interpolation with (10) at
$k+1$ imply convergence to one $q$ in $C(I_*,H^k)$ for every
integer $k\ge0$. Since
$\|(I-J_R)h\|_{H^k}\lesssim R^{-1}\|h\|_{H^{k+1}}$, both cutoffs
in (3) pass to the identity. In the spatial product rule, put the
factor from $\partial_i J_Rv$ in $L^2$ and use convergence in
higher orders for all other factors in $L^\infty$. Passing in
the integral equation gives (1). Applying the same argument
inductively to each time derivative gives strong convergence
of every fixed mixed derivative in $C(I_*,H^k)$ since $J_R$
is independent of time. These passages allow data-dependent
higher norms.

The mixed rows now recover
$F=F_0+\int_0^t q_{\rm t}(s)\,ds$, $dF=q$, including both
traces and the original divergence equation. In particular
$\|F(t)-F_0\|_{H^k}\lesssim_k |t|M_k$ and the ball obeys
$P_0F(t)=P_0F_0+\int_0^t P_0q_{\rm t}(s)\,ds$. If $F_0\in L^2$,
then $\|F(t)\|_{H^{k+1}}\lesssim_k\|F_0\|_2+(1+|t|)M_k$
using the gradient at high frequencies. No $L^2$ bound on an
arbitrary constant is possible.

For exact solutions in the coefficient ball (13) on their
difference gives a comparison factor bounded by
$C\exp(C\int(G(q^1)+G(q^2))\,dt)$ on any compact interval,
using (2) on the difference of coefficients. This proves
uniqueness against smooth timelike solutions with perturbation
slopes continuous locally in every $H^k$, for identical data
including the height. Equality propagates from any matching
face by continuity in $H^3$, as the constructed solution stays
strictly inside $|q|\le r$. One can restart in either direction
at any compatible trace with $\|q\|_\infty\le r/2$, using
its own $H^3$ size.

## Continuation on exact graphs

Fix $\gamma=\min(s-2,3/4)>2/3$ for $s>8/3$, or separately
$\gamma=2/3$. Let $e=\|q_*\|_{H^{1+\gamma}}$,
$\Delta=\gamma-2/3$,
$Z=\|(\sqrt{1+j}\,\mu_j^{5/3}\|P_j q_*\|_2)_j\|_{\ell^6}$.
Take $e\le c\sqrt\Delta$ for $\Delta>0$, and $e+Z\le c$
at equality. On each existing closed half from zero of length
at most one apply L25 Lemma 3 with $\sigma=1/2$. For every
closed subinterval $K$ there of length $h>0$ it gives
$$
 \begin{aligned}
 \sup\|q(t)\|_{H^{1+\gamma}}&\lesssim e,\quad
 Q(P(q))\ge3Q_p/4,\\
 \mathcal I(K)=\int_K\sum_j\mu_j\|P_jq(t)\|_\infty^2\,dt
 &\lesssim h^{2\gamma-1}e^2+
 \begin{cases}
 \Delta^{-3}h^{1+6\Delta}e^6&\Delta>0,\\
 h Z^6&\Delta=0 .
 \end{cases}
 \end{aligned}                                                    \tag{15}
$$
The two terms give a uniform quadratic constant for
$e\le c\Delta^{3/4}$ in the strict case. At the larger strict
threshold the second term is still $O(c^6)$. Use $c$ small
enough for $\mathcal I\le1/2$, the L26 smallness threshold
and $\sup\|q\|_\infty\le r/4$ by the uniform embedding
$H^{5/3}\subset L^\infty$, also at the initial trace.
L26 then gives $\sup\|q(t)\|_{\dot H^k}\lesssim_k\|q_*\|_{\dot H^k}$
and $\sup\|q(t)\|_{H^k}\lesssim_k M_k$ for every integer
$k\ge0$ with $\dot H^0=L^2$. This is a single trace threshold.
The local construction now restarts at every existing face
for at least $c_* /(1+C_3 M_3)$, uniformly in the face.
By uniqueness the branches glue, including all derivatives
by (1). An open end within distance one is impossible. This
covers $[-1,1]$, or $|\tau|\le n_p^{-1}$ in physical time.
No extension of (15) to the cutoff solutions has been used.

## Stress tests and scope

The following plane-specific tests apply whenever the indicated
planes are admissible.

**Transition band.** Choose a nonzero real Schwartz $\psi$ with
Fourier support in opposite patches where $1<|\xi|<2$,
$|\xi_1|>1/2$, $1/4<\chi(\xi)<3/4$. Such patches exist by
continuity along the first axis. For $F_0=0$,
$F_1=\delta R^{-3/2}\psi(Rx)$, $M_m\simeq_m\delta R^{m-3}$.
At zero the $L^\infty$ trace error is comparable to
$R^{-3/2}M_3$. The first spatial residual is
$\partial_1(J_R^3-J_R)F_1$ with $L^2$ norm comparable to
$\delta R^{-2}\simeq_m R^{1-m}M_m$. The difference between
the $R$ and $2R$ traces has $L^2$ norm comparable to
$\delta R^{-3}$, attaining (14). The $H^3$ size remains bounded.

**Outer commutator.** Even the third term of (7) can have a
nonzero limit for bounded $M_3$. Take $p=0$, a low trace
$q^0=(f,0)$ with $f$ smooth compact and small, and an open
patch where $f$ depends only on $x^1$ and $f\partial_1 f>0$.
Choose a real nonzero smooth $\psi$ compactly supported there.
Take $1<\theta<2$ with $\chi_0=\chi(\theta e_1)>0$ and
$\chi_1=\partial_1\chi(\theta e_1)\ne0$ along the first frequency
axis. Use
$$
 F_1=f+R^{-3}\psi\cos(R\theta x^1),\qquad
 F_0=\theta^{-1}R^{-4}\psi\sin(R\theta x^1).
$$
At zero $w=\partial_1^3 v_R$ is the fixed low derivative
plus $\theta^3\chi_0\psi\sin(R\theta x^1)W+o_{L^2}(1)$,
$W=(1,1,0,0)^T$. The coefficients tend to those at $q^0$
in $W^{1,\infty}$. By (8) and the kernel estimate, replacing
both coefficients and $w$ by these leading expressions costs
$o(1)$ in the pairing. The fixed low input has commutator
$O(R^{-m})$ for every $m$ by smoothness, and its differentiated
input is bounded. For smooth compact $h$,
$$
 e^{-{\rm i} R\theta x^1}J_R(e^{{\rm i} R\theta x^1}h)
  =\chi_0 h-{\rm i}R^{-1}\partial_\xi\chi(\theta e_1)
       \cdot\partial_xh+O_{L^2}(R^{-2})
$$
by Taylor and Plancherel. The opposite sign gives the conjugate
for real $h$. Thus the third term of (7), including its factor
two, tends to
$$
 -\theta^7\chi_0^3\chi_1
 \int \psi^2 \big(\partial_1\mathsf S(q^0)W\big)
                    \cdot\mathsf A^1(q^0)W\,dx .
$$
Indeed the commutator sends the sine to a negative cosine with
coefficient $\chi_1\partial_1\mathsf S/R$ at leading order,
and the cosine square has mean $1/2$. Here
$\mathsf S_{00}=(1-f^2)^{-1}$,
$(\mathsf A^1W)_{\rm t}=1-f^2$ and the spatial block of
$\mathsf S$ is constant, so this is nonzero.

**Tilt and zero plane.** Test (9) with $J=I$ on exact initial
traces. First work in one periodic variable $x^1$. Write
$f=F_t$, $g_1=\partial_1F$, $\ell=(a,b,0,0)$ and use a prime
for $\partial_1$. Put $d=1+2bg_1+g_1^2$, $h=1-2af-f^2$,
$c=ag_1+bf+fg_1$. In the active slots
$$
 \partial_t f=(2cf'+h g_1')/d,\qquad
 \partial_t g_1=f',\qquad
 \mathsf S=\operatorname{diag}(d,h)/(dh+c^2).
$$
Denote the period mean of the derivative of the energy density
of order exactly $j$ by $Y_j$. Write $x=x^1$ in the table.

| Trace $(f,g_1)/\delta$ | Plane | Leading $Y_j$ |
|---|---|---|
| $(\sin x+\sin 2x,0)$ | $a=0$ | $b(4^j-1)\delta^3$ |
| $(\sin x,\sin 2x)$ | $b=0$ | $a(3-(-1)^j-2^{j+1})\delta^3$ |
| $(\cos x,\sin x)$ | $a=b=0$ | $(1/2+(-1)^j)\delta^4$ |

The remainders are $O_j(\delta^4)$ for the tilted tests and
$O_j(\delta^6)$ for the last. To check the table, write
$f_j=\partial_1^j f$. In the first row the cubic mean comes
from $4bf_j\partial_1^j(ff')$ and
$ff'/\delta^2=-\sin x/2+\sin 2x/2+3\sin 3x/2+\sin 4x$.
In the second, the cubic terms divided by $a$ are
$$
 4 f_j\partial_1^j(g_1 f'-f g_1')
   +2g_1'f_j^2+4f f_j\partial_1^{j+1}g_1 .
$$
Their respective means divided by $\delta^3$ are
$3,-(-1)^j,-2^{j+1}$. In the last test,
$\partial_t f=g_1'+\delta^3(-3\cos x+\cos 3x)/2+O(\delta^5)$
and $\mathsf S=I+\operatorname{diag}(f^2,-g_1^2)+O(\delta^4)$.
The nonlinear row contributes $-3/2$ at fourth order. The
coefficient and its time derivative contribute the mean of
$4(\cos^2 x\cos^2(x+j\pi/2)+\sin^2 x\sin^2(x+j\pi/2))$.
For $k\ge2$ none of the three sums over $0\le j\le k$ vanish
at their indicated orders for nonzero indicated tilts.

To realize the tests in three dimensions multiply the periodic
primitive of $g_1$ and the velocity by a common nonnegative
nonzero smooth compact cutoff $\zeta(x/L)$. The integrated
quadratic term is zero by the constant symmetric system.
At each indicated leading degree $d_0$, terms with a cutoff
derivative cost $O_k(L^2)$ in the coefficient. The remaining
integrals divided by $L^3$ tend to the displayed means times
$\int\zeta^{d_0}$ by integration by parts on nonconstant
harmonics. Fix $L$ large, then take $\delta$ small. This gives
$|E'_{k,\infty}(0)|/E_{k,\infty}(0)$ of order $\delta$ for
fixed tilts and $\delta^2$ at zero. Smooth convergence also
gives these tests at sufficiently large finite $R$ for each
datum. In particular $B(0)^2=O(\delta^2)$ cannot replace
$DG$ in (9) on tilted graphs, with $B^2$ the integrand in
(15). No optimal lifespan is asserted.

On exact graphs L13 Lemma 1 controls the full $\mathbf D e_a$
by $CB^2$ in every slot. The coordinate coefficients above have
the different estimate (5). A bound on the symmetric derivative
of a single multiplier would leave the curl
$d(\Theta(\cdot,e_a))_{\mu\nu}=\Theta_{\nu\lambda}\mathbf D_\mu e_a^\lambda
-\Theta_{\mu\lambda}\mathbf D_\nu e_a^\lambda$ by Codazzi.
For the strict manuscript the first comparison still unsupported
by this argument is
$$
 \sup_{[-1,1]}\|q^1-q^0\|_2
 \ \lesssim\ \|q^1(0)-q^0(0)\|_2
$$
uniformly in higher norms for two smooth traces in the common
class at the same plane. The exponential following (14) contains
their spatial Lipschitz integrals. Neither a uniform estimate
for that comparison nor rough existence, rough uniqueness,
real-order $X_a$ estimates or removal of the weight at equality
is deduced here.

## Versions and audit status

SHA-256 prefixes identify the local texts. [Conventions](../notes/notation.md)
F19C3033D2F3 and [L27](L27.md) 8A076E171F34 specify the chart,
cutoffs and claims. [L13](../tex/frame.tex) B24472725A08 §1
and Lemma 1 give the notation and full connection comparison.
[L25](../tex/counting.tex) 4B6C648D4DDB Lemma 3,
eq:cnt-trace and eq:cnt-gap, and [L26](../tex/higher.tex)
A0BFF4CCCF0C §1 eq:hi-goal and §7 are the only propagation
inputs. The earlier [construction](L9-01-construction.md)
97745D9A1C3D (C1)–(C10), [audit](L9-03-audit.md) 27CBEF976556
(R3)–(R4) and [scope](L9-04-result.md) D3BEFDE71535 (1)–(2)
were compared after deriving the local estimates. No external
theorem or L9 assertion is imported. Fresh manuscript review
is pending.
