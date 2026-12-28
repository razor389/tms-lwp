# L9-01 · From spatial cutoffs to a common smooth interval

24 December 2026 · Independent derivation for [L9](L9.md) · Review pending

**Claim.** (L9.1)–(L9.4) hold with the hypotheses on their
respective parts of the card. Use compatible smooth real data
$q^{\rm in}=(F_1,\partial_x F_0)\in H^\infty(\mathbb R^3)$.
Only the estimate of the height in $L^2$ and its inhomogeneous
norms requires $F_0\in L^2$. Uniqueness here is among smooth
timelike solutions with slopes continuous in every $H^k$ on
compact time intervals and with the same height and time trace.
The common interval uses [L7](L7-04-result.md) and
[L8](L8-04-result.md) on the exact solution.

## System on the original slices

Write $X=(\tau,z)$ in physical coordinates and
$(t,x)=C_p X=(n_p\tau,D_p(z+\beta_p\tau))$ as in the
[conventions](../notes/notation.md). Let $\phi=c_0+p\cdot X+f$,
$F=f\circ C_p^{-1}$, $q=dF$, $P=p+C_p^Tq$. For $|p|\le A_1$,
$Q_p\ge q_1>0$, both chart matrices $C_p^{\pm1}$ are uniformly
bounded. Direct multiplication gives $C_p^Tm C_p=m+p\otimes p$,
$\det C_p=\sqrt{Q_p}$. Thus with $\ell=C_p^{-T}p$,
$$
 \mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v,\qquad
 H_v=\mathbf g_v^{-1},\qquad
 \varrho_v=\sqrt{Q(p+C_p^Tv)/Q_p}.
$$
On the graph $dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$,
$T=-nH_q\,dt$ and $n^{-2}=-H_q^{00}$. The estimates here use
positive component norms with $dt,dx$. Differentiating the flux
$Q(P)^{-1/2}m^{-1}P$ in $P$ gives
$Q(P)^{-1/2}(m+P\otimes P)^{-1}$. Hence its physical divergence
is $Q(P)^{-1/2} H_q^{\alpha\beta}\partial_\alpha q_\beta$.
For an exact differential this vanishes precisely when the
following solved system holds, with $q_{\rm t}$ the time component,
$$
 \partial_t q=\mathsf A^i(q)\partial_i q,\qquad
 \mathsf A^i(v)=
 \begin{pmatrix}
 -2H_v^{0i}/H_v^{00}&-H_v^{ij}/H_v^{00}\\
 \delta_l^i&0
 \end{pmatrix}.
 \tag{C1}
$$
The factor two uses $\partial_t q_l^{\rm sp}=\partial_l q_{\rm t}$.
Set
$$
 \mathsf S=\operatorname{diag}(-H^{00},(H^{lj})),\qquad
 \mathsf B^i=\mathsf S\mathsf A^i
 =\begin{pmatrix}2H^{0i}&H^{ij}\\ H^{li}&0\end{pmatrix}.
$$
With the chosen time block and zero off-diagonal blocks, symmetry
fixes the spatial block. Replacing it by the
inverse slice metric would miss the term
$-n^{-2}\beta_{\rm sh}^l\beta_{\rm sh}^j$ in $H^{lj}$, where
$\partial_t=nT+\beta_{\rm sh}$. In physical variables the plane
spatial block $I-p_{\rm sp}p_{\rm sp}^T/Q_p$ has eigenvalue
$(1-p_0^2)/Q_p$ along nonzero $p_{\rm sp}$. For instance
$p=(2,2,0,0)$ gives $Q_p=1$ and eigenvalue $-3$.

Here $H_0=m^{-1}$ and $|Q(p+C_p^Tv)-Q_p|\le C(|v|+|v|^2)$.
By compactness choose $0<r<1$ so $|v|\le r$ gives
$Q\ge Q_p/2$, $\tfrac12 I\le\mathsf S\le2I$ and smooth
coefficients on a neighborhood with all fixed derivatives bounded.
Their first derivatives in $v$ cost $C(|p|+|v|)$ by
$dH_v[h]=-H_v((\ell+v)\otimes h+h\otimes(\ell+v))H_v$.
Constants below depend on the plane bounds and fixed profiles,
also on the indicated order, uniformly in the cutoffs, time
direction and higher data norms.

## Fixed cutoff and energy

Use $D_x=-i\partial_x$, $J_R=\chi(D_x/R)$ for $R\ge1$ with
the smooth real even profile in the conventions. Its kernel
$R^3 K(Rx)$ has $L^1$ norm $O(1)$ and absolute first moment
$O(R^{-1})$. Write $v=v_R$ for the solution of
$$
 \partial_t v=J_R(\mathsf A^i(v)\partial_i J_R v),\qquad
 v(0)=J_R q^{\rm in}.
 \tag{C2}
$$
At $\|q^{\rm in}\|_\infty\le r/2$, $M_3=\|q^{\rm in}\|_{H^3}$,
Fourier Cauchy–Schwarz gives
$\|(I-J_R)q^{\rm in}\|_\infty\le C R^{-3/2}M_3$
by integrating $|\xi|^{-6}$ on $|\xi|\ge R$.
Take $R\ge\max(1,(8CM_3/r)^{2/3})$ to start at most $5r/8$.

Use the real closed subspace of $L^2$ supported in Fourier
space in $|\xi|\le2R$. The vector field preserves this subspace.
For $\|v\|_2,\|w\|_2\le A$ in the coefficient ball it has
$L^2$ size at most $CRA$ and difference at most
$CR(1+R^{3/2}A)\|v-w\|_2$. Indeed the coefficient difference
costs $C\|v-w\|_\infty\lesssim R^{3/2}\|v-w\|_2$ and
$\partial_i J_R$ costs $CR$. Take a closed uniform path ball
about the constant path $v(0)$ small enough in $L^2$ to preserve
the strict margin by the same Fourier inequality. Time integration
maps it into itself and contracts by a factor at most $1/2$ for
short time by these two bounds. Iteration converges geometrically
to the unique solution. It is $C^1$ in every $H^k$ by the support
bound. At fixed $R$ the same argument continues it from any slice
with bounded $L^2$ and uniform interior margin.

Let $U=\|\partial_x v\|_\infty$, $\delta_v=|p|+\|v\|_\infty$.
The two kernels in (C2) give
$$
 \|\partial_t v\|_\infty\lesssim U,\qquad
 \|\partial_{t,x}\mathsf S\|_\infty+
 \|\partial_i\mathsf B^i\|_\infty\lesssim\delta_v U .
$$
For $w=\partial_x^\alpha v$, $a=|\alpha|$, put
$$
 G_\alpha=\sum_{0<\rho\le\alpha}\binom{\alpha}{\rho}
   (\partial_x^\rho\mathsf A^i(v))\partial_i J_R
                            \partial_x^{\alpha-\rho}v .
$$
Move the outer multiplier by self-adjointness and integrate
the symmetric term by parts. With real $L^2(dx)$ pairing,
$$
 \begin{aligned}
 \partial_t\langle w,\mathsf S w\rangle
 &=\langle w,(\partial_t\mathsf S)w\rangle
   -\langle J_R w,(\partial_i\mathsf B^i)J_R w\rangle\\
 &\quad +2\langle[J_R,\mathsf S]w,\mathsf A^i\partial_i J_R w\rangle
   +2\langle J_R(\mathsf S w),G_\alpha\rangle .
 \end{aligned}                                                     \tag{C3}
$$
The boundary error at spatial radius $R_0$ is
$O(R_0^{-1}\|J_R w\|_2^2)$. The third term is the one with
an extra derivative. For its first factor,
$$
 [J_R,\mathsf S]w(x)=\int R^3 K(Rh)
       (\mathsf S(x-h)-\mathsf S(x))w(x-h)\,dh .
$$
The norm is at most $CR^{-1}\delta_v U\|w\|_2$.
The pairing therefore costs at most
$$
 C\delta_v U\|w\|_2
   \sum_{\substack{j\ge0\\\mu_j\le4R}}\frac{\mu_j}{R}\|P_j w\|_2
 \lesssim\delta_v U\|w\|_2^2 .                                  \tag{C4}
$$
Only the differentiated input is split. The ball has weight
$1/R$, the transition annuli have bounded weight and higher
inputs vanish. Cauchy–Schwarz uses a geometric square sum and
Plancherel with finite overlap at fixed time. The first factor
allows every output, including large opposite inputs returning
to the ball. In particular its symbol difference
$\chi((\xi+\zeta)/R)-\chi(\xi/R)$ for coefficient frequency
$\zeta$ and field frequency $\xi$ can be order one there.

For completeness, put $D^j=\partial_x^j$ for the array of
spatial derivatives in the next estimates. For $d\ge1$,
$Z_j=\|D^j h\|_{2d/j}$, $Z_0=\|h\|_\infty$, we use
$$
 Z_j\lesssim_d Z_0^{1-j/d}Z_d^{j/d},\qquad 0\le j\le d .        \tag{C5}
$$
For a compact smooth array integrate one derivative by parts
against $|D^j h|^{2d/j-2}D^j h$. Hölder gives
$Z_j^2\le C_d Z_{j-1} Z_{j+1}$ for interior $j$. The sequence
$\log Z_j-\tfrac12 j(d-j)\log C_d$ is convex, so compare with
its endpoint chord. Zero arrays are immediate and a vanishing
derivative norm forces zero for $L^2$ inputs. Spatial truncation
and passage in sufficiently high Sobolev norms justify (C5) for
$H^\infty$ arrays.

For $a\ge1$ the chain rule and (C5) give
$\|D^a\mathsf A^i(v)\|_2\lesssim_a\delta_v\|D^a v\|_2$.
Each product of $b$ positive orders $r_i$ totaling $a$ uses
exponents $2a/r_i$, producing $\|v\|_\infty^{b-1}\|D^a v\|_2$.
When $b=1$ use the first coefficient derivative bound.
If $a>1$, apply (C5) at $d=a-1$ to $D\mathsf A^i$ and
$D J_R v$. With $\theta=(|\rho|-1)/(a-1)$ the two factors in
$G_\alpha$ have exponents $2/\theta,2/(1-\theta)$ and cost
$$
 C_a(\delta_v U)^{1-\theta}(\delta_v\|D^a v\|_2)^\theta
      U^\theta\|D^a v\|_2^{1-\theta}
   =C_a\delta_v U\|D^a v\|_2 .
$$
For $a=1$ use the first coefficient derivative in $L^\infty$,
and $G_0=0$. Summing (C3) gives the claimed (L9.2) and in fact
$$
 E_{k,R}=\sum_{|\alpha|\le k}
 \langle \partial_x^\alpha v,\mathsf S(v)\partial_x^\alpha v\rangle
 \simeq_k\|v\|_{H^k}^2,\qquad
 |E_{k,R}'|\lesssim_k\delta_v U E_{k,R}
 \quad(k=0,1,\ldots).                                           \tag{C6}
$$
The proof also applies to $J_\infty=I$ with zero outer commutator.

## Closed local interval

If $M_3=0$ take $v=0$. Otherwise bootstrap
$\|v\|_{H^3}\le A_* M_3$, $\|v\|_\infty\le7r/8$ from zero up
to $T_*=c_* /(1+M_3)$ in either direction. Fourier
Cauchy–Schwarz gives $U\lesssim\|v\|_{H^3}$ since
$|\xi|\langle\xi\rangle^{-3}\in L^2(\mathbb R^3)$.
Integration of (C6) and (C2) yields
$$
 \|v(t)\|_{H^3}\le C M_3 e^{C A_* c_*},\qquad
 \|v(t)\|_\infty\le5r/8+C A_* c_* .
$$
Fix $A_*>4C$, then choose $0<c_*\le1$ so the right sides
are at most $A_*M_3/2$ and $3r/4$. These improve both
assumptions strictly. Continuity and fixed-cutoff continuation
cover the closed interval $I_*=[-T_*,T_*]$. There
$\int_{I_*}U\,dt\lesssim1$ and (C6) proves
$$
 \sup_{I_*}\|v_R\|_{H^k}\lesssim_k
   \|J_R q^{\rm in}\|_{H^k}\lesssim_k\|q^{\rm in}\|_{H^k}.        \tag{C7}
$$
This interval and the constants require no control above $H^3$.

## Constraint, transition band and comparison

The spatial rows of (C2) give
$$
 \partial_t v_l^{\rm sp}=\partial_l J_R^2 v_{\rm t},\qquad
 F_R=J_R F_0+\int_0^t J_R^2 v_{\rm t}(s)\,ds,\qquad
 \partial_x F_R=v_{\rm sp}.
$$
The initial height grows at most linearly by its bounded gradient.
Thus the convolution exists and spatial curl stays zero. The mixed
defect is $\partial_l(J_R^2-I)v_{\rm t}$. The full system residual is
$$
 f_R=\partial_t v-\mathsf A^i(v)\partial_i v
 =(J_R-I)(\mathsf A^i(v)\partial_iJ_R v)
              +\mathsf A^i(v)\partial_i(J_R-I)v .
$$
By $|1-\chi(\xi/R)|\lesssim|\xi|^2/R^2$,
$$
 \|f_R\|_{C(I_*,L^2)}\lesssim R^{-2} M_3 .                      \tag{C8}
$$
Indeed in $D^2(\mathsf A^i(v)\partial_iJ_R v)$ apply (C5)
with $d=3$ to all positive orders $r_i$ on $v,J_Rv$, totaling
three. Hölder with $6/r_i$ gives $C\|D^3v\|_2$ since the
undifferentiated suprema are bounded. The second term only needs
the third derivative of $v$. This places the outer cutoff on product
output and gives linear dependence on $M_3$.

To test the power choose a nonzero real Schwartz $\psi$ whose
Fourier support lies in a symmetric pair of small balls with
$1<|\xi|<2$, $|\xi_1|>1/2$ and $1/4<\chi(\xi)<3/4$.
These exist by continuity along the first axis and evenness.
Set $F_0=0$, $F_1=R^{-3/2}\psi(Rx)$. Then $M_3\simeq1$,
$\|q^{\rm in}\|_\infty\to0$ and at zero
$$
 \|(f_R)_1^{\rm sp}\|_2
 =\|\partial_1(J_R^3-J_R)F_1\|_2
 =R^{-2}\|\partial_1(J_1^3-J_1)\psi\|_2>0 .
$$
Thus $J_R^2=I$ on the range of $J_R$ would give a false
mixed constraint. The exact graph estimates cannot yet enter.

For $v=v_R$, $\widetilde v=v_{R'}$, $z=v-\widetilde v$,
subtract the systems written with their residuals. This gives
$$
 \begin{aligned}
 \partial_t z&=\mathsf A^i(v)\partial_i z+G,\\
 G&=(\mathsf A^i(v)-\mathsf A^i(\widetilde v))
               \partial_i\widetilde v+f_R-f_{R'},\\
 \partial_t\langle z,\mathsf S(v)z\rangle
 &=\langle z,(\partial_t\mathsf S(v)-\partial_i\mathsf B^i(v))z\rangle
                   +2\langle\mathsf S(v)z,G\rangle .
 \end{aligned}                                                     \tag{C9}
$$
Here $\partial_t\mathsf S(v)$ still uses (C2). The first term
in $G$ costs $C U(\widetilde v)\|z\|_2$ in $L^2$.
Set $\mathcal U_I=\int_I(U(v)+U(\widetilde v))\,dt$.
Differentiate $\sqrt{\langle z,\mathsf S(v)z\rangle+\epsilon^2}$,
integrate with the exponential factor from either face or an
interior $t_0$, and send $\epsilon$ to zero. On a common
coefficient-ball interval $I$ one obtains
$$
 \|z\|_{C(I,L^2)}
 \lesssim e^{C\mathcal U_I}
     \big(\|z(t_0)\|_2+\|f_R-f_{R'}\|_{L^1_I L^2_x}\big).
 \tag{C10}
$$
On $I_*$ use (C7) at order three and (C8), starting at zero.
This proves (L9.3) with right side
$C(\|(J_R-J_{R'})q^{\rm in}\|_2+
 T_* (R^{-2}+{R'}^{-2})M_3)$.

## Strong limit and uniqueness

The initial difference tends to zero by dominated convergence.
For each $k>0$ interpolate the uniform-in-time $L^2$ difference
with (C7) at $k+1$ by Fourier Hölder. The family converges in
every $C(I_*,H^k)$ to one $q$. For fixed smooth data the product
rule gives convergence of the right side of (C2) to
$\mathsf A^i(q)\partial_i q$ in each such space. Indeed expand
up to $k$ spatial derivatives, put the differentiated field
from $\partial_i J_Rv$ in $L^2$ and use higher orders for the remaining $L^\infty$
bounds, with $\|(I-J_R)h\|_{H^k}\lesssim R^{-1}\|h\|_{H^{k+1}}$.
Pass in the integral equation and repeat after time differentiation,
since $J_R$ is time independent. This also gives convergence of
each fixed time derivative in each fixed spatial order, with the
higher bounds used here depending on the datum.

Now $q(0)=q^{\rm in}$, $\partial_t q_l^{\rm sp}=\partial_l q_{\rm t}$,
so
$$
 F(t,x)=F_0(x)+\int_0^t q_{\rm t}(s,x)\,ds,\qquad
 dF=q,\qquad H_q^{\alpha\beta}\partial_{\alpha\beta}F=0 .
$$
The first row of (C1) proves the last identity. This recovers
the original divergence equation and both traces. The limit in
(C7) and the strict supremum improvement prove (L9.1).
For two exact solutions (C10) holds with zero residuals while
both are in the ball. A competitor with the same traces starts
strictly inside by $H^3$ continuity. Equality holds up to any
first exit, where the constructed solution still has supremum
at most $3r/4$. This rules out exit on their common connected
interval and integration fixes the height. The same argument
applies from any matching interior slice.

## A tilted plane test for the coefficient of the energy

The integral in (C10) is a spatial Lipschitz integral. Even on
exact graphs an instantaneous substitution of $B^2$ in (C6)
fails in general. Take a fixed admissible temporal tilt
$p=(p_0,0,0,0)$, $0<|p_0|<1$, and put $\kappa=\ell_0\ne0$.
Write $q=(w,a)$ with spatial part $a$. Expansion of the inverse
at zero and (C1) give, to the orders needed,
$$
 \begin{aligned}
 \mathsf S&=I+2\kappa w\,\operatorname{diag}(1,0,0,0)+O(|q|^2),\\
 \partial_t w&=\operatorname{div}a+
  2\kappa(a\cdot\partial_x w-w\operatorname{div}a)
                 +O(|q|^2|\partial_x q|),\qquad
 \partial_t a=\partial_x w .
 \end{aligned}
$$
Use fixed smooth compact profiles $F_1=\epsilon h$, $F_0=\epsilon\psi_0$,
with $h\ne0$ and $\psi_0=|x|^2/2$ near its support. At zero the
coefficient of each cubic integral in $E_{1,\infty}'$ is $4\kappa$.
For $D=I,\partial_1,\partial_2,\partial_3$ its integrand is
$$
 (Dw)D(a\cdot\partial_x w-w\operatorname{div}a)
 +(Dw)wD\operatorname{div}a+\tfrac12(Dw)^2\operatorname{div}a .
$$
This follows by differentiating the energy, with the last term
from $\partial_t\mathsf S$. Constant-coefficient quadratic terms
integrate to zero. The $D=I$ integral vanishes by parts. For the
other three the transport integral cancels the last term, leaving
in sum $\int ((\partial_x w)^T(\partial_x a)\partial_x w
-|\partial_x w|^2\operatorname{div}a)\,dx$. Consequently
$$
 E_{1,\infty}'(0)=-8\kappa\epsilon^3\|\partial_x h\|_2^2
                  +O(\epsilon^4),\qquad
 B(0)^2 E_{1,\infty}(0)=O(\epsilon^4).
$$
The errors follow by smooth expansion on fixed profiles. This
tests this particular coordinate energy. The L8 current on exact
graphs uses $\|\mathbf D e_a\|_\infty\lesssim B^2$ from L0 for
every column in all slots, including time. For example
$d(\Theta(\cdot,e_a))_{\mu\nu}=\Theta_{\nu\lambda}\mathbf D_\mu e_a^\lambda
-\Theta_{\mu\lambda}\mathbf D_\nu e_a^\lambda$ by Codazzi.
A bound on the symmetric multiplier derivative alone leaves
these curl terms uncontrolled.

## Restart and translation

For $2/3<\gamma\le3/4$ take
$e=\|q^{\rm in}\|_{H^{1+\gamma}}$ sufficiently small. At
$\gamma=2/3$ additionally require small
$Z=\|(\sqrt{1+j}\,\mu_j^{5/3}\|P_jq^{\rm in}\|_2)_j\|_{\ell^6}$.
The smallness gives $\|q^{\rm in}\|_\infty<r/2$ since
$\langle\xi\rangle^{-5/3}\in L^2$. On each existing closed
interval $J$ from zero in one direction with $0<|J|\le1$,
[L7-04 (1), (7)–(8)](L7-04-result.md) at $\sigma=1/2$ gives
$$
 H_\gamma(J)+W_\gamma(J)\lesssim e,\quad
 Q(P)\ge3Q_p/4,\quad
 \mathcal I(K)\lesssim h^{2\gamma-1} e^2+
   \mathbf1_{\gamma=2/3}\,h Z^6,\qquad h=|K|,\quad K\subseteq J .
 \tag{C11}
$$
Omit the last term throughout the strict range. Here $H_\gamma$
and $W_\gamma$ use L7's separate block suprema including time
derivatives in $b_j$ and the full frame in $w_{ab}$. In particular
$\sup_J\|q\|_{H^{1+\gamma}}\lesssim H_\gamma(J)$ by finite
overlap and the block sum one. Decrease data thresholds to give
$\sup_J\|q\|_\infty<r/2$, $\mathcal I(J)\le1$ and the common
small slope threshold of [L8-04 (2)](L8-04-result.md).
It follows for every fixed integer $k\ge0$ that
$$
 \sup_J\|q\|_{\dot H^k}\lesssim_k\|q^{\rm in}\|_{\dot H^k},
 \qquad \sup_J\|q\|_{H^3}\le C_3 M_3 .
$$
This includes $k=0$. L7's unweighted mass constant and
smallness threshold may depend on the gap $\gamma-2/3$.
The local constants and L8 constants after this choice are
independent of that gap.

If a maximal end had distance at most one, take an existing
slice within $c_*/(2(1+C_3M_3))$ of it. Use its actual height
and slope as traces in (L9.1). The new solution matches by
(C10) and crosses the end, also for a past end. Thus both
closed halves exist and yield (L9.4). The restart radius may
shrink along a smooth sequence. The interval $[-1,1]$, margin,
(C11) and the constants in (L9.4) are uniform with the same
smallness assumptions. Each high norm is bounded relative to
its own initial value. Smooth data of height order $s>11/4$
can use the $\gamma=3/4$ hypothesis by the lower norm.

In physical variables let $f_0=f(0)$ and $f_1=\partial_\tau f(0)$.
Then
$$
 \begin{aligned}
 F_0&=f_0\circ D_p^{-1},\\
 q^{\rm in}
 &=\big(n_p^{-1}(f_1-\beta_p\cdot\partial_z f_0),
               D_p^{-T}\partial_z f_0\big)\circ D_p^{-1},\\
 f(\tau,z)&=F(n_p\tau,D_p(z+\beta_p\tau)),\\
 \partial_\tau f&=n_p q_{\rm t}\circ C_p+\beta_p\cdot\partial_z f,
 \qquad d_X f=C_p^T q\circ C_p .
 \end{aligned}
$$
The half lengths are $T_*/n_p$ and $1/n_p$, respectively,
with $n_p=\sqrt{Q_p}/\sqrt{1+|p_{\rm sp}|^2}\le1$ uniformly
bounded below. At another physical time origin $\tau_0$ use
$\tau-\tau_0$, add $p_0\tau_0$ to the exterior constant and
translate the old normalized spatial argument by
$D_p\beta_p\tau_0$. Spatial measure transforms by $\det D_p$
and time by $n_p$. Frequencies transform by
$\xi_z=D_p^T\xi_x$, with uniformly comparable lengths. Thus
fixed-order slope norms are equivalent. Each spatial output
block meets only a bounded number of input blocks with
$|j-l|\le C$, including the ball. Their smooth kernels have
uniform $L^1$ bounds. Summing this finite overlap transfers also
the block suprema, the weighted trace and the mass for the
perturbation slope, with $h=n_p|K_{\rm phys}|$.

When $F_0\in L^2$, integration and the order zero bound give
$\|F(t)\|_2\le\|F_0\|_2+C|t|\|q^{\rm in}\|_2$ and likewise
$\|f(\tau)\|_2\le\|f_0\|_2+C|\tau|\|(f_1,\partial_z f_0)\|_2$.
In the ball integrate $P_0 q_{\rm t}$ from $P_0 F_0$.
On $j\ge1$, $\mu_j\|P_j F\|_2\lesssim\|P_j q_{\rm sp}\|_2$
by the gradient. Thus (C11) gives on either half
$$
 \|F\|_{X_{2+\gamma}(J)}
    \lesssim \|P_0 F_0\|_2+e .
$$
For integer height order $k+1$ the corresponding ordinary
$C H^{k+1}$ bound uses $\|F_0\|_2+\|q^{\rm in}\|_{H^k}$.
An arbitrary additive constant explains the need for the height ball.

**Boundary.** The first missing uniform comparison for two
exact solutions at the same plane is
$$
 \sup_{|t|\le1}\|q(t)-\widetilde q(t)\|_2
 \stackrel{?}{\lesssim}\|q^{\rm in}-\widetilde q^{\rm in}\|_2
$$
under only the common small lower norms. Equation (C10) retains
$e^{C\mathcal U_I}$. A separate variation argument is needed.
Rough construction, uniqueness, continuous dependence, localization
and the unweighted mass at equality remain outside this calculation.

## Local versions

The two manuscripts were used for comparison after deriving the
estimates. No existence or interpolation theorem is imported.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L9.md) | A–C | 85F5DAB69D4A |
| [Conventions](../notes/notation.md) | Chart, spatial blocks | F19C3033D2F3 |
| [Frame](L0-01-geometry.md) | (G1)–(G3) | C4F7A45D3F07 |
| [Mass](L7-04-result.md) | (1), (7)–(8), strict improvement | 8BC8E2A85622 |
| [Higher energies](L8-04-result.md) | (1)–(2), (17)–(18), conditional continuation | 0100205AC34C |
| [Parent comparison](../../tex/evolution.tex) | ev:initial, ev:system, ev:regularized, ev:regenergy, ev:regestimate, ev:diffenergy | 8E3D0C10B86B |
| [Two-dimensional comparison](../../tms-2d/tex/smoothgraphs.tex) | eq:sgsystem, eq:sgidentity, eq:sgouter, eq:sglocal, eq:sgconstraint, eq:sgresidual, eq:sgdifference, eq:sglimit, eq:sgunique, eq:sgrestart, eq:sgheight | A222C90CA195 |
