# L1-03 · Independent audit of the current and reconstruction

24 December 2026 · [Question](L1.md) · [Conventions](../notes/notation.md)
· [Allowed L0 results](L0-04-result.md)

## Scope and verdicts

The independent calculations for (L1.1)–(L1.3) preceded inspection of
the new proofs. Use the normalized, slice-preserving graph chart
$y=C_p X$, renamed $(t,x)$, on a closed $0<|J|\le1$. Take
$|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$ from a smooth
exact minimal graph, $E_t=\|q(t)\|_{H^{1+\gamma}}$, $E=\sup_J E_t\le\varepsilon$
and $2/3\le\gamma\le3/4$. Take **either** time face $t_0$.
All component norms are positive with $dx,dt$ unless indicated.
Use $b_l$ from [L0.B](L0.md), $H_\gamma,W_\gamma,E_{\gamma,0}$
from the card, $\delta_p=E(|p|+E)$ and
$D_j=\sum_l\min(1,\mu_l/\mu_j)b_l$.
Upper bounds are uniform over these exponents, planes, times, higher norms
and auxiliary truncations. They may depend on $A_1,q_1$, the fixed
cutoffs and the indicated smooth coefficient bounds. No upper bound on
$\mathcal I(J)$ enters.

| Statement | Verdict under these inputs | Decisive check |
|---|---|---|
| (L1.1) | Supported for every smooth real coordinate one-form $G\in C(J,L^2_x)$ with $\mathcal LG\in L^1_JL^2_x$ | Both faces have the same coercive integrand and opposite signs. The curl contributes to the divergence. |
| $q$ and $G^{(b)}$ in L1.A | Supported with one exponential | Use the differential inequality for the sum over the four columns before exponentiating. |
| (L1.2) | Supported for every $v\in X_\gamma(J)$ and fixed smooth $A(q,e)$ as on the card, also on one slice | The separated kernels have exponents $3/2-\gamma$ and $1+2\gamma$ in the two directions. |
| (L1.3) | Supported, with $H_\gamma+\|\Theta\|_{X_\gamma}\lesssim\|P_0q(t_0)\|_2+W_\gamma$ | Integrate the time derivative only for the undifferentiated ball. |

## Divergence and the time faces

Write $f=\mathbf D^\alpha G_\alpha$, $K_{\alpha\beta}=(dG)_{\alpha\beta}$,
$H=H_q$ and $Y=e_0$. Metric compatibility cancels one product in the
divergence of $S$, leaving
$$
 \mathbf D_\alpha\mathfrak j^\alpha
 =-G(Y)f-G^\alpha K_{\alpha\beta}Y^\beta
   -S^{\alpha\beta}\mathbf D_\alpha Y_\beta ,
 \qquad G^\alpha=H^{\alpha\beta}G_\beta .                       \tag{R1}
$$
Indeed the differentiated trace contributes $-G^\alpha\mathbf D_\beta G_\alpha$
to $\mathbf D^\alpha S_{\alpha\beta}$. The last term in (R1) is
$-\tfrac12 S^{\alpha\beta}{}^{(Y)}\pi_{\alpha\beta}$ for the deformation
without the half. The full [L0 derivative](L0-01-geometry.md) (G10)
controls it by $CB^2|G|^2$.

Use $T=-nHdt$, $\partial_t=nT+\beta_{\rm sh}$,
$\beta_{\rm sh}^i=g^{ij}\mathbf g_{0j}$ and $Y=\tau T+V$ with $V$
spatial. Then $\tau^2-|V|_g^2=1$, $\tau>0$, $\tau+|V|_g\lesssim1$.
For $a=G(T)=n^{-1}(G(\partial_t)-G(\beta_{\rm sh}))$ and $z=G|_{\Sigma_t}$
one gets
$$
 \varrho_q\mathfrak j^0\,dx
 =S(T,Y)\,d\mu_g
 =\left[\tfrac{\tau}{2}(a^2+|z|_g^2)+a\,z(V)\right]d\mu_g .     \tag{R2}
$$
Here $H^{0\alpha}=-T^\alpha/n$ and $\varrho_q\,dt\,dx=n\,dt\,d\mu_g$.
The smallest eigenvalue is $(\tau-|V|_g)/2=1/(2(\tau+|V|_g))$.
The graph and frame bounds in L0 give uniform equivalence of (R2)
to $|G|^2dx$.

Let $m_G(t)$ be the integral of (R2). Integrate
$\partial_\alpha(\varrho_q\mathfrak j^\alpha)$ against a spatial
cutoff $\chi_R(x)=\chi_*(x/R)$, smooth and compactly supported, equal
to one near zero. The upper face enters with $+$ and the lower with
$-$. The additional volume integrand $+\mathfrak j^i\partial_i\chi_R$
in $dV_{\mathbf g}$ costs $CR^{-1}\int_J\|G(t)\|_2^2dt$.
The right side of (R1) is absolutely integrable by the hypotheses and
L0. Passing to the limit therefore gives an absolutely continuous
$m_G$ with
$$
 |m_G'|\lesssim B^2m_G+\sqrt{m_G}\|\mathcal LG(t)\|_2 .
$$
Estimate $\sqrt{m_G(t_0\pm r)+h^2}$ for $r\ge0$, choosing the sign
into $J$. Its derivative is bounded above by $CB^2$ times itself
plus $C\|\mathcal LG\|_2$. Integrate and take $h\downarrow0$.
This proves (L1.1) even if the initial mass vanishes.

The curl term is indispensable. On the exact plane $q=0$ choose
$G=(t-t_0)Z_i(x)dx^i$ with $Z$ a nonzero smooth compactly supported
divergence-free vector field. Then $f=0$, $K_{0i}=Z_i$ and
$m_G'=(t-t_0)\|Z\|_2^2$. Omitting $K$ would give zero solution
from zero data in either time direction.

For $q$, $dq=0$ and $\mathbf D^\alpha q_\alpha=(1-q(U_q))
H^{\alpha\beta}\partial_\alpha q_\beta=0$. For each
$G^{(b)}=\Theta(\cdot,e_b)$, the trace and antisymmetrization
of $\mathbf D\Theta$ vanish by the calculation preceding (G16).
Thus $\mathcal L G^{(b)}$ consists of the $H$-trace and the difference
$R_{\alpha\beta}-R_{\beta\alpha}$ of
$$
 R_{\alpha\beta}=\Theta(\partial_\beta,\mathbf D_\alpha e_b).
$$
In the frame, subtracting $\Theta([e_c,e_a],e_b)$ from
$e_c w_{ab}-e_a w_{cb}$ removes the entire first-slot difference
of (G16). The trace removes the first-slot trace as well.
Summing the differential inequalities for the four $G^{(b)}$ and $q$
gives $|m_*'|\lesssim B^2m_*$, since $\sum_b|G^{(b)}|^2\simeq
|\Theta|^2\simeq|w|^2$ and $\sum_b|\mathcal LG^{(b)}|\lesssim B^2|\Theta|$.
The solved time row (G2) gives $m_*(t_0)^{1/2}\lesssim E_{\gamma,0}$
and the required continuity follows from the smooth graph and frame.
This proves the one-exponential estimate for $\|q\|_2+\|w\|_2$.
Applying the already exponentiated estimate to the coupled sources
before Gronwall would introduce an extra exponential.

## Spatial coefficients and the commutator

Here is a direct bound on the actual spatial output of $A-A(0,I_4)$.
On one slice put $d_l=\|q_l\|_\infty$, $f_l=\mu_l^{1+\gamma}\|q_l\|_2$
and $\delta=\gamma-1/2$. Then $d_l\lesssim\mu_l^{-\delta} f_l$,
$\|f\|_{\ell^2}+\sum_l d_l\lesssim E_t$ by three-dimensional Bernstein
and finite overlap. Use $A_l=A(s_l,e^{(l)})$, $A_{-1}=A(0,I_4)$.
For $0\le r\le2$,
$$
 \|\partial_x^r(A_l-A_{l-1})\|_2
       \lesssim \mu_l^r\|q_l\|_2 .                             \tag{R3}
$$
To check this, measure spatial derivatives through order two in
$L^\infty$ with weights $\mu_l^{-|\nu|}/\nu!$ in the sum over multi-indices.
The product norm is submultiplicative by Leibniz. For $i\le l$ the
norm of $U_{s_i}\otimes q_i$ is $\lesssim d_i$ by Bernstein and bounded
derivatives of $U$. Thus all partial products $Y_i$ have bounded norm
by $\exp(C\sum d_i)$ using the matrix operator norm.
The Gram branch in L0 is smooth in $(s_i,Y_i)$. The difference of
these arguments at step $l$ is
$(q_l,-(U_{s_l}\otimes q_l)Y_{l-1})$.
Use the mean value formula and place that block in scaled $L^2$
to obtain (R3). This argument uses only spatial derivatives.

For $j>l$ gain two derivatives on the output annulus. For $j\le l$
use the value, including $j=0$. The kernel from $f_l$ to
$\mu_j^{1+\gamma}\|P_j(A_l-A_{l-1})\|_2$ is bounded by
$$
 C\min\{2^{(1+\gamma)(j-l)},2^{-(1-\gamma)(j-l)}\}.
$$
It is uniformly summable. Hence $\|A-A(0,I_4)\|_{H^{1+\gamma}}
\lesssim E_t$ by almost orthogonality of the output blocks, giving
the required individual estimates. The increments themselves need
no annular support. For displacement $z$ the sum of output
differences in $L^\infty$ is bounded by
$CE_t\sum_{j\ge0}\mu_j^{-\delta}\min(1,\mu_j|z|)\lesssim E_t|z|^\delta$.
The split at $\mu_j|z|=1$ is uniform for $1/6\le\delta\le1/4$.

Put $v_k=P_k v$. For $|k-j|\le3$ the kernel formula for the commutator
costs $CE_t\mu_j^{-\delta}\|v_k\|_2$ by its absolute $\delta$-moment,
also for the ball. In either separated range $P_jv_k=0$. To
contribute to $P_j(A v_k)$ the coefficient frequency must lie between
$3\mu_{\max(j,k)}/8$ and $17\mu_{\max(j,k)}/8$. Only blocks with
$|d-\max(j,k)|\le2$ of $A-A(0,I_4)$ enter by the support convention.
Thus
$$
 \|[P_j,A]v_k\|_2
 \lesssim E_t\|v_k\|_2
 \begin{cases}
 \mu_j^{-1-\gamma}\mu_k^{3/2},&k\le j-4,\\
 \mu_j^{-\delta},&|k-j|\le3,\\
 \mu_j^{3/2}\mu_k^{-1-\gamma},&k\ge j+4 .
 \end{cases}                                                    \tag{R4}
$$
In the first range apply Bernstein to the input $v_k$.
In the last range the product has an $L^1_x$ bound by Cauchy–Schwarz
and the $L^2$ norm of the output kernel costs $C\mu_j^{3/2}$ even
at $j=0$. After multiplication by $\mu_j^{\gamma+\delta}\mu_k^{-\gamma}$
the separated kernels are $2^{-(3/2-\gamma)(j-k)}$ for $k<j$
and $2^{-(1+2\gamma)(k-j)}$ for $k>j$. The middle kernel has bounded
support and size. Take the supremum on the left for each $j$,
majorize each input by its **own** supremum and apply discrete Young.
This proves (L1.2). The same argument on one slice uses $E_t$.
The sum over $v_k$ converges in $L^2$ uniformly by Cauchy–Schwarz
and $\gamma>0$. All bounds also apply to finite partial sums.

## Reconstruction

The identity $P_j(Av)=A P_jv+[P_j,A]v$ proves bounded multiplication
in $X_\gamma$, and on one slice in $H^\gamma$ for bounded $A$.
With the time row solved using (G2), $w=e^T(a_q\partial q)e$ is
a smooth matrix applied to $\partial_xq$. The inverse is
$\partial q=a_q^{-1}(e^{-1})^T w e^{-1}$. Applying the multiplication
bounds in the two directions gives
$$
 \|w(t_0)\|_{H^\gamma}\lesssim E_{\gamma,0},\qquad
 \|\partial_xq\|_{X_\gamma}\simeq W_\gamma
       \simeq\|\partial q\|_{X_\gamma}\simeq\|\Theta\|_{X_\gamma}.
$$
For $l\ge1$ use $\mu_l\|q_l\|_2\le2\|\partial_x q_l\|_2$ pointwise
in time. For $l=0$ integrate in either direction to get
$$
 \sup_J\|P_0q\|_2\le\|P_0q(t_0)\|_2+|J|\sup_J\|P_0\partial_t q\|_2.
$$
The finite sum over the four derivative slots in $b_l$ costs a
constant even with separate suprema. This gives the strengthened
(L1.3) above, since $|J|\le1$. The mass estimate gives another
bound for the ball.

## Exact graph tests

Use the construction in [L0-02, (E15)](L0-02-energy.md).
Compatible slope data of size $O(\eta)$ in $H^{1+\gamma}$
supported in frequency in $|\xi|\le2M$, $M\ge1$, give smooth exact
graphs on either $[0,c_*/M]$ or $[-c_*/M,0]$, with $E\lesssim\eta$.
The degree-$d$ term has Fourier support $|\xi|\le2Md$. Its one
spatial derivative costs $2Md$, canceled by integrating $\exp(2Md|t|)$
in either direction. The convolution of $d^{-2}$ on positive integers
with itself is bounded by $C d^{-2}$ by splitting at $d/2$.
The power series for the solved equation therefore gives the summable
majorant $C\eta\,2^{1-d}d^{-2}\exp(2Md|t|)$ for small $\eta$ and
$2c_*<\log 2$. The spatial rows preserve $q=dF$ and the L0 embedding
gives $Q\ge Q_p/2$. These tests need no localization of a plane wave.

**Tilt, shift and curl together.** For any admissible
$\kappa=\ell_0\ne0$ prescribe $F(0,x)=\eta x^1 h(x)$ and
$q_{\rm t}(0,x)=0$ with $h$ real Schwartz, $h(0)=1$ and smooth
Fourier support in $|\xi|<1/2$. Use $M=1$. On this face every
transition fixes the temporal unit column. Moreover each Gram
decrement $-a_{s_l}^2(q_lY_{l-1})^T(q_lY_{l-1})$ has vanishing
time row and column, so $e_0=\partial_t$ exactly. At $x=0$,
$\mathbf g_{01}=\kappa\eta$, $\beta_{\rm sh}^1=\kappa\eta+O(\eta^2)$
and $n=1+O(\eta^2)$. Hence $T\ne e_0$.
For $G=(1+t)\psi(x)dx^1$, with $\psi$ smooth compactly supported
and one near the origin, $G(Y)=0$ there at $t=0$ and $K_{01}=1$.
The curl term of (R1) equals $H^{11}>0$ at that point, and the
deformation term is $O(\eta^2)$ by L0. This also tests the shift
in $G(T)=-\beta_{\rm sh}^1/n$ on exact data with spatial gradient.

**The missing low derivative.** Take $M=1$ in (E15) for data
$F(0)=0$, $q_{\rm t}(0)=\eta\lambda^{3/2}h$ with the fixed $h$
above and $0<\lambda<1$. For the resulting slope $\widetilde q$,
$\sup_{|t|\le c_*}\|\widetilde q(t)\|_{H^3}\lesssim\eta\lambda^{3/2}$
by the same exponential majorant with polynomial weights.
Use the scaled exact $q(t,x)=\widetilde q(\lambda t,\lambda x)$
from height $\lambda^{-1}\widetilde F(\lambda t,\lambda x)$.
On either fixed half interval $E\lesssim\eta$ and
$\sup_J\|\partial_x q\|_{H^2}\lesssim\eta\lambda$.
Blockwise decay $\mu_l^{-2}$ and the forward multiplication bound
give $W_\gamma\lesssim\eta\lambda$ while
$H_\gamma\ge\|P_0q(0)\|_2=\eta\|h\|_2$. Thus $H_\gamma\lesssim W_\gamma$
without the trace is false even for smooth exact graphs.

**Tests of all three powers in (R4).** Let
$\pi(\xi)=\chi(\xi)-\chi(2\xi)$ and choose a unit $\xi_*$. Both
$\chi$ and $\pi$ equal one at $\pm\xi_*$. Use fixed real Schwartz $f$
with nonzero even nonnegative smooth Fourier transform supported in
tiny balls about $\pm\xi_*$ where both multipliers exceed $1/2$.
For dyadic $M\gg1$ prescribe
$$
 F(0,x)=0,\qquad q_{\rm t}(0,x)=\eta M^{-\delta}f(Mx),\qquad
 A(q,e)=q_{\rm t}.
$$
These data work for every admissible tilt and have $E\simeq\eta$.
Use time-independent $v=K^{3/2-\gamma} f(Kx)$ with $K=\mu_k$.
Then $\|v\|_{X_\gamma}\simeq1$ and $\|v_k\|_2\simeq K^{-\gamma}$.
Write $v_k=K^{3/2-\gamma}g_k(Kx)$, where $\widehat g_k$ is
$\pi\widehat f$ for $k\ge1$, $\chi\widehat f$ for $k=0$.

* Take $M=\mu_j\gg K$. In variables $Mx$ the projected product
  has profile $\pi(D_x)(f\,g_k((K/M)\cdot))$. It converges in $L^2$
  to $g_k(0)\pi(D_x)f\ne0$ by bounded convergence against $|f|^2$
  for the two possible profiles. Since $P_jv_k=0$, the commutator
  has size $\simeq\eta M^{-1-\gamma}K^{3/2-\gamma}$.
* Take $K=M=\mu_j$. At output $|\xi|<M/4$, $P_j(A v_k)$ vanishes
  and $A P_jv_k$ has a rescaled profile with Fourier transform
  nonzero at zero, by the overlap of $\widehat f$ and
  $\pi^2\widehat f$ at opposite frequencies. The cost is
  $\gtrsim\eta M^{-\gamma-\delta}$. The same test on $v$ itself
  uses $\pi\widehat f$, so increasing the gain $\delta$ in (L1.2)
  by any positive power fails.
* Take $K=M\gg\mu_j$. The Fourier transform of $A v_k$ is a fixed
  nonzero normalization times
  $\eta M^{-1-2\gamma}\widehat{f g_k}(\xi/M)$.
  Its profile is positive near zero. Since $P_jv_k=0$, the
  commutator has size $\simeq\eta M^{-1-2\gamma}\mu_j^{3/2}$
  by Plancherel on the output support, also when $j=0$.

These lower bounds concern a general smooth coefficient and free
input $v$. They do not preclude cancellations for a contracted
geometric source.

## Review of the additional statements

### Current, (C1)–(C12), and synthesis, (1), (3)

**Supported.** Equations (R1)–(R2) check (C1)–(C7) including the
orientation and the sign of the curl. For (C8)–(C11), a separate
derivation uses $d\varrho_v[h]=\varrho_v h(U_v)$ and
$dU_v[h]=a_v^2 H_vh-h(U_v)U_v$ from the metric formula.
For $R(v)=\varrho_v-1-m^{-1}(\ell,v)$ these give $dR(0)=0$ and
$d^2R(v)=\varrho_v a_v^2 H_v$. The trace equation annihilates
$\partial_\alpha R_{v_\alpha}(q)$, so by closure
$\delta^\alpha_0 R(q)-q_{\rm t} R_{v_\alpha}(q)$ is divergence free
in $dt\,dx$. The time entry is $|q|^2/(2Q_p)+O(|q|^3)$ by the Hessian
at zero. Its spatial entries are $O(|q|^2)$, justifying the cutoff.
This proves the uniform slope mass in (1) for either face. The exact
expression (C9) follows by inserting
$R_{v_0}=( -Q_p^{-1}q_{\rm t}-\ell^0 R)/\varrho_q$ and
$R=Q_p^{-1}m^{-1}(q,q)/(\varrho_q+1+m^{-1}(\ell,q))$.

For (C12), with the phase symbols of that display,
$Hdv=\rho L+(\lambda-\rho)T$ and
$\lambda-\rho=-p_{\mathbf g}(dv)/(\lambda+\rho)$.
Expanding $2 S(L,Y)$ gives
$(\tau+r)G_L^2+(\tau-r)|z|^2+2G_L V^{\rm tan}\cdot z$.
The completed square uses $(\tau-r)(\tau+r)-|V^{\rm tan}|^2=1$.
The possible negative part of $-\mathfrak j(v)$ therefore involves
$(p_{\mathbf g}(dv))_+$, with the stated bound when $\sigma\zeta'\ge0$.
On the lower optical face of $\{u\ge u_*\}$, $\rho=1/b$ cancels
the coarea $b$, leaving $n S(L,Y)\,dt\,d\mu_\gamma$.
This is an algebraic flux check. It supplies no optical construction.

The plane and null-wave point checks agree. In particular for
$G=h(t)(dx^1-dt)$ on the horizontal null wave, the two source terms
in (R1) are each $hh'$ and the parallel multiplier has zero deformation.
The plane-wave statements are local. The globally finite-energy
tilted test above uses different data. For the mixed example
$p=(1,3/4,0,0)$ the chart gives $C_p^T(dx^1-dt)=(0,5/4,0,0)$.
I also repeated the integer check of (C9). For $q=(a,b,c,d)/80$
with integer entries from $-3$ through $3$, set
$A=1200-16a+9b$, $S=b^2+c^2+d^2$, $P=1600+12(a+b)$ and
$z=1200\varrho_q$. The two expressions for $z^2$,
$A^2+400(S-a^2)$ and
$1600^2-P^2+(1200+25b)^2+400(c^2+d^2)$, agreed in all $2401$ cases.
For the $85$ integer roots, the identity
$$
 ((z-1200-9b)z+12aP)(z+A)
 =400((z-16a)S+(1200+9b)a^2)
$$
held in each case. This checks the arithmetic independently of
the analytic proof.

### Spatial calculation, (B1)–(B8), and synthesis, (2), (4)

**Supported.** In (R3), for the listed geometric maps the coefficient
of the new block improves by $|p|+E_t$. Indeed $U_{s_l}$ already
has this size in the scaled supremum norm. At fixed frame product
$Y_l$, all direct
slope variations go through $\mathbf g_v,H_v,a_v$ with first
derivative $O(|p|+E_t)$, also for the solved time row.
A derivative on that first variation brings a scaled slope or frame
derivative of size $O(E_t)$. This checks (B3)–(B4) for the full map,
including $p=0$. Using (R4) proves (B5)–(B7) with this improvement.
For (B8) and (2), the reverse estimates follow from
$\|\partial q\|_{X_\gamma}\lesssim H_\gamma$ and
$\|P_0q(t_0)\|_2\le b_0$. The first line of (2) also follows
directly from the single-slice forward map.

The positive weights in (4) cancel in the entrywise identity
$\omega_j=(\omega_j/\omega_k)\omega_k$. For the stated moderate
growth the two separated exponents become
$3/2-\gamma-\nu$ and $1+2\gamma-\nu$, both positive. The middle
cost grows by at most $2^{3\nu}$. Thus the weighted $\ell^2$ estimates
hold with constants depending on the stated gap, using the unweighted
input convergence as specified. The inverse argument multiplies
the ball inequality by $\omega_0$. The same proof makes no
uniform assertion as that gap goes to zero.

### Short intervals, (B9)–(B13), and synthesis, (10)–(11)

**Supported.** From $\|\partial_x q_l\|_3\lesssim\mu_l^{-\delta}f_l$
and the solved row, $\|\partial q\|_3\lesssim E_t$. Each source
of the L0 frame recurrence costs $Cd_l E_t$ in $L^3$, so
$\|\mathbf D e\|_3\lesssim E_t^2$ by the bounded transition products
and Gram derivative. The Christoffel term supplies
$C(|p|+E_t)E_t$ in $\|\partial e\|_3$. This includes the time
derivative, giving (B10) for $\varrho_q$ and the solved map as well.

For (B11), at $l\le j$ the costs in
$(\partial_\alpha C)\partial_i q_l+C\partial_i\partial_\alpha q_l$
come from $L^3\cdot L^6\subset L^2$ for the product and Bernstein
on the differentiated input. Both cost $Cd_C\mu_l b_l$.
At $l>j$ move only $\partial_i$ from the last factor. The products
involving $\partial C$ or $\beta C$ are in $L^{6/5}$ and the kernel
$H_r$ has $\|H_r\|_{3/2}\lesssim r^{-1}=\mu_j$. The remaining
derivative of the kernel uses $\|H_r\|_1\lesssim1$ with explicit
$r^{-1}$. This proves the $\mu_j b_l$ cost even for high inputs
to the ball. For (B12) the constant-coefficient matrix $w_*/a_0$ has
entries $\operatorname{div}_x q_{\rm sp}, \partial_i q_{\rm t}$ and
$\partial_i q_{{\rm sp},h}$. Closure gives the two mixed residuals
$\partial_i(\partial_t q_{\rm t}-\operatorname{div}_x q_{\rm sp})$
and zero in all other slots. The parenthesis uses the difference
of the solved coefficients, of size $O(\delta_p)$ in (B11).

For (B13), the difference kernel for $[e_c,P_j]$ has size
$C\delta_p\mu_j^{-\delta}H_r$ by spatial Hölder regularity and
Schwartz decay. On differentiating the coefficient in the input,
the low part costs $C\delta_p\sum_{m\le j}\mu_m^{1-\delta}$
in $L^\infty$, the high part $C\delta_p\sum_{m>j}\mu_m^{-\delta}$
in $L^3$. These are precisely the two terms of the differentiated
kernel condition in (B11), after dividing by the size factor.
The case $\delta_p=0$ is trivial. Applying (B12) gives
$C\delta_p\mu_j^{1-\delta}D_j$.

The projected scalar source and field cost $CB^2D_j$ and $CD_j$
by (E1) and spatial annular inversion on each increment.
In the coframe the divergence and curl corrections use $\mathbf D e$
and cost $CB^2D_j$. Evaluating the face coefficients at
$(q,e)=(0,I_4)$ gives $|P_jw|^2$ for twice the summed density.
The relative error is $O(\delta_p)$ by the improved coefficient
bounds, including the shift and $\sqrt{\det g}$. Therefore the
two face comparisons cost $C\delta_p D_j$ together. Integrating
(R1) after regularizing the square root gives (B9) and (10).
The supremum in (11) is taken separately in each eligible block
before summing, using L0 (8) with $\theta=1$. No time partition
enters these bounds.

### Sharpness on geometric inputs, (B14)–(B15)

**Supported for all three maps.** At the low step $q^L=\rho\,dt$
the spatial columns equal their coordinate values. With
$Z=(0,\omega)$ and $h=q-q^L$, the high steps have total scaled
size $O(\eta)$ in $L^\infty$ and $O(\eta\mu^{-3/2})$ in $L^2$,
with $\eta=\alpha\mu^{-\delta}$. Each Gram change is quadratic
in a high block. The linear term in $eZ-Z$ is consequently
$-U_L h(Z)=-U_L V$. The linear term in $a_q-a_L$ is
$-a_L h(U_L)=-a_L c_\omega V$. The identities for $h$ here use
$U_L^{\rm sp}=(1-\rho U_L^0)\ell_{\rm sp}$, parallel to $\omega$
when nonzero. Orientation can make
$|c_\omega(0)|=|U_L^0(0)|+|U_L^{\rm sp}(0)|$.
The sign of $\rho(0)$ ensures
$|\ell+q^L(0)|\simeq |p|+\alpha=:r_p$. Since $H_{q^L}$ and its
inverse are uniformly bounded, $|c_\omega(0)|\gtrsim r_p$
even for the horizontal plane. These computations verify (B15).

Now $R=\partial q$ gives
$R(Z,U_L)=c_\omega\partial_\omega V+U_L^0\partial_\omega\rho$.
Factoring out $V\partial_\omega V$, one scalar variation and two
frame variations give coefficient $-3a_Lc_\omega$ in $w_{ZZ}$.
Only $-a_Lc_\omega$ occurs in $\Theta_{ZZ}$. All coefficients here
can be frozen at the origin at the stated cost. The first moment
of $\partial_\omega V$ contributes $O(\eta\mu^{-3/2})$,
that of $V\partial_\omega V$ contributes $O(\eta^2\mu^{-3/2})$.
After division by $d_\mu=r_p\eta^2\mu^{-1/2}$ the bounds for the
remainders use
$$
 \eta/r_p\le\mu^{-\delta},\qquad
 \alpha/(\mu\eta)=\mu^{-1+\delta}\le\mu^{-\delta},\qquad
 \alpha/(\mu r_p)\le\mu^{-1}.
$$
The constant linear terms miss $P_j$ by the support inside
$|\xi|<\mu/2$. The doubled positive bump survives since
$\pi=1$ at unit radius and
$(\partial_\omega f)(\partial_\omega^2 f)
=\tfrac12\partial_\omega((\partial_\omega f)^2)$
has a fixed nonzero Fourier phase on a subset of the doubled bump.
All orientations work by continuity on the compact sphere.

In the inverse commutators, $(e^{-1})Z=Z+O(r_p\eta)$ follows
by applying $e^{-1}$ to $Z-eZ$. All entries of $P_jw$ are
$O_{L^2}(d_\mu)$ by (B6) since $P_j\partial_xq=0$.
Therefore $[P_j,\mathsf G]w$ and $[P_j,\mathsf T]w$ have $ZZ$
coefficients $3c_\omega(0)$ and $2a_L(0)c_\omega(0)$ on
$\mathcal V$, up to relative errors tending to zero uniformly.
This proves the simultaneous lower bounds (B14). On either half
interval of length $c/\mu$, (E15) gives
$\sup_J\|q\|_{H^{2+\gamma}}\lesssim\alpha\mu$ by its support.
The solved system and the $H^{1+\gamma}$ algebra give the same
bound on $\|\partial_t q\|_{H^{1+\gamma}}$. Integrating per block
and using Minkowski gives $\|q\|_{X_{1+\gamma}}\lesssim\alpha$
as required. Bernstein gives $B^2\lesssim\alpha^2\mu^{2-2\gamma}$
and hence $\mathcal I(J)\lesssim\alpha^2\mu^{1-2\gamma}$.

The disjoint time windows at the end of the addendum also give the
claimed norm-order test. Only one term is active at any time.
Each contributes $O(\alpha^2\mu_j^{-2\delta})$ to $\mathcal I$,
but its own weighted block supremum is $\gtrsim\alpha$.
Consequently $m$ windows cost at least $c\alpha\sqrt m$
in $X_{1+\gamma}$. This refutes a norm interchange alone. The
family has no demonstrated minimality.

### Projected scalar divergence, synthesis (5)–(9)

**(5) is false for every fixed nonzero admissible plane. The
counterexample and its integrated version are supported.**
On the prescribed face with $q=V\,dt$, each spatial column stays
fixed, including normalization. In the notation of (6),
$\beta_{\rm sh}=Vr$, $n^2=D$, $\varrho_q=\sqrt D$ and
$a_q=a_*/\sqrt D$. Thus $e_0=T$ here,
$w_{0h}=a_* D^{-1}\partial_h V$, $w_{ih}=0$ and $w_{00}=0$.
The time derivative of the last identity must be computed using
$w_{00}=\sum_i w_{ii}$ on the **slab**. Coefficient derivatives
are $O(d\lambda)$ by L0 and the solved row, so they cost
$O_{L^2}(d^2\lambda^{1/2})$ when paired with $\partial q$.
The principal derivative in $\partial_t w_{00}$ is
$a_q\Delta V$, while for $\partial_t w_{0h}$ it is a combination
of $\partial_h(2Vr\cdot\partial_x V)$ and $V r^i\partial_i\partial_h V$.
This checks (7) including the error powers.

Only $- [P_j,e_0^\alpha]\partial_\alpha w_{0b}$ survives in $C_{j,b}$.
Since $P_jV=0$, the principal terms are
$-a_*\kappa P_j(V\Delta V)$ and
$+a_*P_j(V(r\cdot\partial_x)\partial_h V)$.
The extra coefficient in the remainder of the commutator is $O(d)$,
giving $O_{L^2}(d^3\lambda^{1/2})$. In $y=\lambda x$, products
with one differentiated carrier and one undifferentiated carrier
are proportional to $\sin(2Ry^i)$ and miss the output. The two
derivatives on the carrier produce the mean terms
$-R^2\Pi(\psi^2)/2$ and $-r_iR^2\Pi(\psi^2)/2$.
The terms with derivatives only on the profile are bounded independently
of $R$. Positivity of $\widehat{\psi^2}$ near the unit sphere
ensures $\|\Pi(\psi^2)\|_2>0$ for both output symbols. Taking $R$
large and then $\eta$ small at fixed $p\ne0$ tests both pure temporal
and pure spatial tilt, as well as mixed tilt. This includes $j=0$.

With $\lambda=\mu_j$ the weighted lower bound is
$c_p\eta^2\lambda^{1-\delta}$, versus
$CB^2 H_\gamma\lesssim\eta^3\lambda^{1-2\delta}$.
The ratio grows at least like $c_p\eta^{-1}\lambda^\delta$.
For each fixed pair $(\eta,\lambda)$ the smooth solution has a
summable tail for its weighted squared block suprema by the higher
norms and the solved time row. On shrinking either half interval
$H_\gamma$ therefore converges to its single-slice value,
$O(\eta)$. Continuity preserves the stated lower and upper
bounds up to constants on such a slab. Integrating cancels the
same interval length from the ratio and rules out the claimed
integrated absolute estimate. This tests neither horizontal
$p=0$ nor a lower bound on the change of a projected mass.

## First missing implication

The estimates under review yield (11) on
$|J|\mu_j^{1-\delta}\le1$. Beyond that range the absolute majorant
from (10) has weighted tail
$\delta_p|J|\mu_j^{\gamma+1-\delta}D_j$.
For a single $b_l>0$ and $j\ge l$, this is at least
$\delta_p|J|\mu_j^{1/2}\mu_l b_l$, which fails square summation.
The exact example above excludes replacing the commutator by the
proposed bound (5). Also [L0-04, (9)](L0-04-result.md) controls integrated
source differences with fixed shifts. It gives no estimate of separate
time suprema of projected fields.

A precise remaining test, for $\mathcal I(J)\le1$, is whether
$$
 \left(\sum_{|J|\mu_j^{1-\delta}>1}\mu_j^{2\gamma}
                \sup_J\|P_jw\|_2^2\right)^{1/2}
 \lesssim E_{\gamma,0}+(\delta_p+\mathcal I(J))H_\gamma .       \tag{R5}
$$
One falsifiable sufficient repair uses the mass $\mathcal M_j$ of
(B9). Split $\mathcal M_j'=A_j+R_j$ by taking $A_j$ to be just the
terms in (R1) containing $[e_c,P_j]w$ in the projected scalar
divergence and curl, including the density and factor two in the mass.
The other terms obey $|R_j|\lesssim B^2 D_j\sqrt{\mathcal M_j}$
by the reviewed estimates. A sufficient signed comparison is
$$
 \sup_{h>0}
 \left\|\left(\mu_j^\gamma\sup_{t\in J}
 \left|\int_{t_0}^t\frac{A_j(s)}{2\sqrt{\mathcal M_j(s)+h^2}}\,ds\right|
 \right)_{|J|\mu_j^{1-\delta}>1}\right\|_{\ell^2}
 \lesssim (\delta_p+\mathcal I(J))H_\gamma .                   \tag{R6}
$$
Indeed integrate the regularized square root and pass $h\downarrow0$
first on finite sets of indices. The face comparisons cost
$C\delta_pD_j$ and the remainder costs $C\mathcal I(J)D_j$.
L0 (8) and the trace bound then give (R5). Neither (R6) nor
(R5) is proved here. A test of (R6) must retain the pairing with
$P_jw$ and the sign of the time integral. The large absolute
commutator in (9) by itself does not resolve it. No statement on
construction, rough comparison, uniqueness or continuity follows.

## Versions reviewed

SHA-256 prefixes refer to the local files consulted. The independent
derivation used the card, conventions and audited L0 inputs. I used
no external theorem or comparative manuscript.

| File | Locator | Version |
|---|---|---|
| [L1](L1.md) | A, B, Handoff | 39C853AFA145 |
| [Local notation](../notes/notation.md) | Physical and normalized slopes, frames and signs, spatial blocks | F19C3033D2F3 |
| [L0](L0.md) | A, B | 134432C285CE |
| [L0 geometry](L0-01-geometry.md) | (G1)–(G3), (G6)–(G10), (G16) | C4F7A45D3F07 |
| [L0 energy](L0-02-energy.md) | (E1), (E15), (E16) | 69B891CCC577 |
| [L0 result](L0-04-result.md) | (1), (6), (8)–(9) | D3AA92EC7352 |
| [L1 current](L1-01-current.md) | (C1)–(C12), point checks | 5E965E162F25 |
| [L1 reconstruction](L1-02-reconstruction.md) | (B1)–(B15), both addenda and the norm-order example | 3A8E1E07937E |
| [L1 synthesis](L1-04-result.md) | (1)–(11) | C6F2E0B6C6CA |
